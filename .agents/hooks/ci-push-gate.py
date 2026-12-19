#!/usr/bin/env python3
"""ci-push-gate — push gate + pending-run recorder for repos with GitHub Actions.

Closes the loop agents kept missing (2026-12-19): a push starts CI
asynchronously, the session ends, the failure is never observed, and further
work keeps landing (and deploying) on a red branch. The durable fix is
two-layer: deploy workflows gate on CI in repo config (needs:/workflow_run),
and this hook makes the agent LOOK — once per red commit — before stacking
more. It deliberately does NOT hard-block: a fix push lands on the same red
remote head, so the first deny is a forced read and the retry is an explicit
attestation that these commits address the failure.

Modes (argv[1], default "gate"):
  gate    PreToolUse(Bash) — fires on `git push` / `gh workflow run` /
          `gh release create|publish`. The COMMAND decides what is checked:
          `git -C <path>` retargets the repo; a refspec naming a branch other
          than the current one, or `gh … -R <other-repo>` / `--ref <other>`
          is ambiguous and fails OPEN (never check the wrong target). Quoted
          text is not a command (`echo 'git push'` does not fire) and
          `--dry-run` never fires. In a repo with .github/workflows, one
          `gh run list` for the branch resolves recorded pending runs and
          yields the remote head's CI verdict:
            red     -> deny once per (session, repo, red sha) — the remote
                       head's failure, or a previously recorded pending that
                       resolved red (surfaced even if the head has since
                       moved). Reason names failing workflows + inspect
                       command.
            green / pending / unknown -> allow silently. A completed failure
                       decides even while sibling workflows still run; a run
                       that has not started (path filters, lag) never blocks.
          Repos without .github/workflows exit before any network call.
  record  PostToolUse(Bash) — after a `git push` in a CI repo, appends a
          pending (repo, branch, sha) to the state file for the next gate
          fire on that branch to resolve. Push failure isn't observable in
          the PostToolUse payload, so a spurious pending is possible; it
          expires harmlessly (a sha that never gets a run cannot resolve red).

Cost contract (why this does not burden GitHub or burn tokens): one gh call
per push attempt, one per pending resolution, nothing on a timer — every
fetch is bound to an agent action that needs the answer. Verdicts are cached
per (repo, sha) with a short TTL and are invalidated (not reused) when a
refresh is inconclusive; only the NEWEST run per workflow counts, so a green
re-run supersedes an old failure. Pending entries that never see a run
expire after 24h; resolution tries are counted only for pendings on the
branch actually queried.

Fails OPEN on every error (no gh, no network, no origin, bad JSON, detached
HEAD, ambiguous command target, missing session identity): a broken gate
must never trap the agent. State: $CI_GATE_STATE or
~/.local/state/ci-push-gate/state.json; read-modify-write serialized via a
flock sidecar so concurrent sessions cannot erase each other's pendings.
CI_GATE_DEBUG=1 adds stderr traces.
"""
import fcntl
import hashlib
import json
import os
import re
import shlex
import subprocess
import sys
import tempfile
import time

# `git` optionally followed by flags (possibly with values), then `push`.
# Matches `git push`, `git -C ~/x push origin main`, `git --no-verify push`;
# deliberately NOT `docker push` / `git log push`. Applied to QUOTE-SCRUBBED
# text so prose inside quotes never fires.
GIT_PUSH_RE = re.compile(r"\bgit\s+(?:-{1,2}[\w=-]+(?:\s+\"[^\"]*\"|\s+'[^']*'|\s+\S+)?\s+)*push\b")
# Deploy-class shell acts that trigger remote work without `git push`.
DEPLOY_RE = re.compile(r"\bgh\s+(?:workflow\s+run|release\s+(?:create|publish))\b")
REMOTE_RE = re.compile(r"github\.com[/:]([^/\s]+)/([^/\s]+?)(?:\.git)?/?$")
RED_CONCLUSIONS = {"failure", "timed_out", "startup_failure"}
CACHE_TTL = 300          # seconds a fetched verdict answers re-checks
PENDING_MAX_TRIES = 5
PENDING_MAX_AGE = 24 * 3600
PREFLIGHT_MAX_TIMEOUT = 60  # seconds a repo-declared local preflight may run
STATE_DEFAULT = os.path.join(os.path.expanduser("~"), ".local", "state", "ci-push-gate", "state.json")
DEBUG = os.environ.get("CI_GATE_DEBUG") == "1"


def trace(msg):
    if DEBUG:
        print(f"[ci-push-gate] {msg}", file=sys.stderr)


def run(cmd, cwd=None, timeout=20):
    r = subprocess.run(cmd, cwd=cwd, capture_output=True, text=True, timeout=timeout)
    trace(f"{' '.join(cmd[:3])}… -> {r.returncode}")
    return r


def scrub(cmd):
    """Blank out quoted spans so prose ('echo 'git push'') is not a command."""
    return re.sub(r'"[^"]*"|\'[^\']*\'', '""', cmd)


def classify(cmd):
    """('push'|'deploy', segment) for the executable command position, else (None, None)."""
    if "--dry-run" in scrub(cmd):
        return None, None
    for seg in re.split(r"&&|;|\|\||\n", cmd):
        s = scrub(seg)
        if GIT_PUSH_RE.search(s):
            return "push", seg
        if DEPLOY_RE.search(s):
            return "deploy", seg
    return None, None


def load_state(path):
    try:
        with open(path) as f:
            data = json.load(f)
        if isinstance(data, dict):
            return data
    except Exception:
        pass
    return {"cache": {}, "pending": []}


def update_state(path, mutate):
    """Serialized read-modify-write: flock sidecar, reload fresh, apply delta,
    atomic replace. The network fetch stays OUTSIDE this lock; callers pass
    only the computed delta, so a slow gh call cannot erase a concurrent
    session's pending record."""
    try:
        os.makedirs(os.path.dirname(path), exist_ok=True)
        with open(path + ".lock", "w") as lf:
            fcntl.flock(lf, fcntl.LOCK_EX)
            try:
                st = load_state(path)
                if not isinstance(st.get("cache"), dict):
                    st["cache"] = {}
                if not isinstance(st.get("pending"), list):
                    st["pending"] = []
                mutate(st)
                fd, tmp = tempfile.mkstemp(dir=os.path.dirname(path))
                with os.fdopen(fd, "w") as f:
                    json.dump(st, f)
                os.replace(tmp, path)
            finally:
                fcntl.flock(lf, fcntl.LOCK_UN)
    except Exception as e:
        trace(f"state update failed: {e}")


def deny(reason):
    json.dump(
        {
            "decision": "block",  # legacy/bridge schema shape
            "reason": reason,
            "hookSpecificOutput": {  # current Claude Code schema
                "hookEventName": "PreToolUse",
                "permissionDecision": "deny",
                "permissionDecisionReason": reason,
            },
        },
        sys.stdout,
    )
    return 0


def git_repo_for(cwd):
    r = run(["git", "rev-parse", "--show-toplevel"], cwd=cwd, timeout=10)
    if r.returncode != 0:
        return None
    root = r.stdout.strip()
    wf_dir = os.path.join(root, ".github", "workflows")
    if not os.path.isdir(wf_dir) or not any(n.endswith((".yml", ".yaml")) for n in os.listdir(wf_dir)):
        trace("no .github/workflows yml — CI-less repo, skipping")
        return None
    return root


def origin_repo(root):
    # `git remote get-url` applies url.<base>.insteadOf rewriting, which can
    # hide the github.com spelling (SSH↔HTTPS maps do this routinely) — read
    # the raw configured URL first, fall back to get-url.
    r = run(["git", "config", "--get", "remote.origin.url"], cwd=root, timeout=10)
    url = r.stdout.strip() if r.returncode == 0 else ""
    if not url:
        r = run(["git", "remote", "get-url", "origin"], cwd=root, timeout=10)
        url = r.stdout.strip() if r.returncode == 0 else ""
    m = REMOTE_RE.search(url)
    return f"{m.group(1)}/{m.group(2)}" if m else None


def current_branch(root):
    r = run(["git", "symbolic-ref", "--quiet", "--short", "HEAD"], cwd=root, timeout=10)
    return r.stdout.strip() if r.returncode == 0 else None  # None on detached HEAD


def remote_head(root, branch):
    """Authoritative remote head: ls-remote first (the local tracking ref can
    be stale when someone else pushed since our last fetch); @{push} as an
    offline fallback."""
    r = run(["git", "ls-remote", "origin", f"refs/heads/{branch}"], cwd=root, timeout=25)
    parts = r.stdout.split() if r.returncode == 0 else []
    if parts:
        return parts[0]
    r = run(["git", "rev-parse", "--verify", "--quiet", "@{push}"], cwd=root, timeout=10)
    if r.returncode == 0:
        return r.stdout.strip()
    return None


def resolve_target(payload, kind, seg):
    """(root, repo, branch) the COMMAND acts on, or None when ambiguous —
    never check a different target than the one being pushed to."""
    cwd = str(payload.get("cwd") or os.getcwd())
    if kind == "deploy":
        root = git_repo_for(cwd)
        if not root:
            return None
        repo = origin_repo(root)
        if not repo:
            return None
        try:
            toks = shlex.split(seg)
        except ValueError:
            return None
        if "-R" in toks:
            i = toks.index("-R")
            val = toks[i + 1] if i + 1 < len(toks) else ""
            m = REMOTE_RE.search(val) if "github.com" in val else None
            named = f"{m.group(1)}/{m.group(2)}" if m else val.rstrip("/")
            if named and named != repo:
                trace(f"gh -R {named} targets another repo — failing open")
                return None
        if "--ref" in toks:
            i = toks.index("--ref")
            ref = toks[i + 1] if i + 1 < len(toks) else ""
            branch = current_branch(root)
            if ref and branch and ref != branch:
                trace("gh --ref targets another branch — failing open")
                return None
        return root, repo, current_branch(root)
    # git push: honor -C <path>, refuse to guess across refspecs
    try:
        toks = shlex.split(seg)
    except ValueError:
        return None
    cwd2 = cwd
    if "-C" in toks:
        i = toks.index("-C")
        val = toks[i + 1] if i + 1 < len(toks) else ""
        if not val or val.startswith("-"):
            return None
        cwd2 = val if os.path.isabs(val) else os.path.join(cwd, val)
    root = git_repo_for(cwd2)
    if not root:
        return None
    repo = origin_repo(root)
    branch = current_branch(root)
    if not repo or not branch:
        return None
    push_i = next((i for i, t in enumerate(toks) if t == "push"), None)
    positionals = [t for t in toks[push_i + 1:] if not t.startswith("-")] if push_i is not None else []
    if positionals:
        positionals.pop(0)  # remote name — not ours to validate
    for spec in positionals:  # refspecs naming another branch are ambiguous
        for part in spec.split(":", 1):
            if part and part not in ("HEAD", branch, "refs/heads/" + branch):
                trace(f"refspec {spec!r} names another branch — failing open")
                return None
    return root, repo, branch


def repo_context(payload, kind, seg, need_remote=True):
    tgt = resolve_target(payload, kind, seg)
    if not tgt:
        return None
    root, repo, branch = tgt
    if not branch:
        return None  # detached HEAD — not our call to gate
    if not need_remote:
        return root, repo, branch, None
    sha = remote_head(root, branch)
    if not sha:
        return None
    return root, repo, branch, sha


def gh_runs(repo, branch):
    r = run(["gh", "run", "list", "-R", repo, "--branch", branch, "--limit", "20", "--json",
             "databaseId,status,conclusion,headSha,workflowName,createdAt"], timeout=25)
    if r.returncode != 0:
        trace(f"gh failed: {r.stderr.strip()[:200]}")
        return None
    try:
        runs = json.loads(r.stdout)
        return runs if isinstance(runs, list) else None
    except Exception:
        return None


def verdict_for(runs, sha):
    """(verdict, failing_workflows); verdict in failure|success|pending|unknown.
    Only the NEWEST run per workflow counts (a green re-run supersedes an old
    failure); a COMPLETED failure decides even while sibling workflows run."""
    mine = [x for x in runs if x.get("headSha") == sha]
    if not mine:
        return "unknown", []
    newest = {}
    for x in mine:
        wf = x.get("workflowName", "?")
        key = (x.get("createdAt") or "", x.get("databaseId") or 0)
        if wf not in newest or key > newest[wf][0]:
            newest[wf] = (key, x)
    mine = [v[1] for v in newest.values()]
    completed = [x for x in mine if x.get("status") == "completed"]
    failing = [x.get("workflowName", "?") for x in completed if x.get("conclusion") in RED_CONCLUSIONS]
    if failing:
        return "failure", failing
    if len(completed) < len(mine):
        return "pending", []
    if completed and all(x.get("conclusion") == "success" for x in completed):
        return "success", []
    return "unknown", []


def resolve_and_fetch(snapshot, repo, branch, remote_sha):
    """Phase 1 (NO state lock): decide what to fetch, fetch once, compute
    verdicts. Returns (head_verdict, fresh {key: entry}, resolved {sha: wf});
    head_verdict None means gh unreachable — caller fails open."""
    pend = [p for p in snapshot.get("pending", [])
            if p.get("repo") == repo and p.get("branch") == branch]
    want = {remote_sha} | {p.get("sha") for p in pend if p.get("sha")}
    now = time.time()
    cache = snapshot.get("cache", {})
    head_key = f"{repo}@{remote_sha}"
    head_cached = cache.get(head_key, {}).get("t", 0) > now - CACHE_TTL
    missing = {s for s in want if not cache.get(f"{repo}@{s}", {}).get("t", 0) > now - CACHE_TTL}
    runs = gh_runs(repo, branch) if missing else []
    if missing and runs is None:
        return None, {}, {}, set()
    fresh, terminal = {}, {}
    if runs is not None:  # an EMPTY list is still a fetch — it invalidates expired entries
        for sha in missing:
            v, wf = verdict_for(runs, sha)
            if v != "unknown":
                fresh[f"{repo}@{sha}"] = {"v": v, "wf": wf, "t": now}
                terminal[sha] = v
    # An inconclusive refresh INVALIDATES an expired entry (fresh carries no
    # key for it, and the caller pops `missing` keys) — a stale red verdict is
    # never reused to deny.
    head_v = cache[head_key].get("v") if head_cached else fresh.get(head_key, {}).get("v")
    if head_v == "failure":
        terminal.setdefault(remote_sha, "failure")
    for p in pend:
        sha = p.get("sha")
        if not sha or sha == remote_sha or sha in terminal:
            continue
        entry = fresh.get(f"{repo}@{sha}") or (cache.get(f"{repo}@{sha}") if sha not in missing else None)
        if entry and entry.get("v") == "failure":
            terminal[sha] = "failure"  # still-fresh cached failure on a pending
    return head_v or "unknown", fresh, terminal, missing


def apply_resolution(path, repo, branch, fresh, terminal, missing):
    """Phase 2 (UNDER the state lock): reload current state, apply the delta —
    fresh verdicts overwrite, expired keys are popped (never reused), resolved-
    terminal pendings drop (success OR failure), ONLY pendings on the queried
    branch spend a resolution try; age-prune."""

    def mutate(st):
        now = time.time()
        c = st.setdefault("cache", {})
        for s in missing:
            c.pop(f"{repo}@{s}", None)
        c.update(fresh)
        kept = []
        for p in st.get("pending", []):
            if not isinstance(p, dict):
                continue
            same = p.get("repo") == repo and p.get("branch") == branch
            if same and p.get("sha") in terminal:
                trace(f"pending resolved {repo}@{str(p.get('sha'))[:8]}")
                continue
            if now - p.get("t", 0) > PENDING_MAX_AGE:
                trace("pending expired (age)")
                continue
            if same:
                p["n"] = p.get("n", 0) + 1
                if p.get("n", 0) > PENDING_MAX_TRIES:
                    trace("pending expired (tries)")
                    continue
            kept.append(p)
        st["pending"] = kept
        st["cache"] = dict(sorted(st.get("cache", {}).items(), key=lambda kv: -kv[1].get("t", 0))[:200])

    update_state(path, mutate)


def preflight_config(root):
    """Optional repo-declared local gate (.ci-gate.json at repo root):
    {"preflight": "npm run lint && npm run typecheck", "timeout": 60}.
    Origins: the indy "Fix flaky CI" session (2026-12-19) found 8 of 13 red
    runs were broken commits pushed onto GREEN main with no local gate run —
    remote-CI verdicts cannot catch the FIRST broken push, only the repo's
    own fast checks can. Absent/malformed config costs nothing."""
    try:
        with open(os.path.join(root, ".ci-gate.json")) as f:
            cfg = json.load(f)
        cmd = cfg.get("preflight")
        if isinstance(cmd, str) and cmd.strip():
            t = cfg.get("timeout", PREFLIGHT_MAX_TIMEOUT)
            return cmd.strip(), max(5, min(int(t), PREFLIGHT_MAX_TIMEOUT))
    except Exception:
        pass
    return None, None


def preflight_check(payload, root, repo, remote_sha):
    """Run the repo's preflight against outgoing commits; deny once on
    failure with the output tail (retry attests — the check may itself be
    flaky, and a fix push must not deadlock). No config, no session
    identity, or no outgoing commits → silent allow."""
    cmd, tmo = preflight_config(root)
    if not cmd:
        return 0
    r = run(["git", "rev-parse", "HEAD"], cwd=root, timeout=10)
    head = r.stdout.strip() if r.returncode == 0 else ""
    if not head or head == remote_sha:
        return 0  # nothing outgoing to vet
    session = str(payload.get("session_id") or "")
    if not session:
        return 0
    pr = run(["bash", "-c", cmd], cwd=root, timeout=tmo)
    if pr.returncode == 0:
        return 0
    tail = "\n".join((pr.stdout + "\n" + pr.stderr).strip().splitlines()[-12:])
    reason = (
        f"ci-push-gate preflight FAILED locally: `{cmd}` — these commits repeat the "
        "broken-mid-edit-push pattern that kept CI red (8 of 13 recent red runs on the "
        "repo this mechanism was born from). Fix before pushing; a retry attests you "
        f"have assessed the failure.\n--- last lines ---\n{tail}"
    )
    key = hashlib.sha1(f"{session}|{repo}|preflight|{head}".encode()).hexdigest()
    marker = os.path.join(tempfile.gettempdir(), f"ci-push-gate-{key}")
    try:
        fd = os.open(marker, os.O_CREAT | os.O_EXCL | os.O_WRONLY)
        os.write(fd, reason.encode())
        os.close(fd)
        return deny(reason)
    except FileExistsError:
        trace("preflight attested retry — allowing")
    except Exception:
        pass  # cannot establish once-only state — fail open
    return 0


def gate(payload, seg, kind="push"):
    ctx = repo_context(payload, "gate", seg)
    if not ctx:
        return 0
    root, repo, branch, remote_sha = ctx
    state_path = os.environ.get("CI_GATE_STATE") or STATE_DEFAULT
    snapshot = load_state(state_path)
    try:
        head_v, fresh, terminal, missing = resolve_and_fetch(snapshot, repo, branch, remote_sha)
    except Exception as e:
        trace(f"resolve failed (fail open): {e}")
        return 0
    if head_v is None:
        return 0  # gh unreachable — fail open, pendings untouched
    apply_resolution(state_path, repo, branch, fresh, terminal, missing)
    red_here = head_v == "failure"
    red_pendings = []
    for sha, v in terminal.items():
        if v == "failure" and sha != remote_sha:
            entry = fresh.get(f"{repo}@{sha}") or snapshot.get("cache", {}).get(f"{repo}@{sha}") or {}
            red_pendings.append((sha, entry.get("wf") or ["CI"]))
    if not red_here and not red_pendings:
        return preflight_check(payload, root, repo, remote_sha) if kind == "push" else 0
    parts = []
    if red_here:
        entry = fresh.get(f"{repo}@{remote_sha}") or snapshot.get("cache", {}).get(f"{repo}@{remote_sha}") or {}
        parts.append(f"CI is RED on {branch}@{remote_sha[:8]} ({repo}) — failing: "
                     f"{', '.join(sorted(set(entry.get('wf') or ['CI'])))}")
    for sha, w in red_pendings:
        parts.append(f"previously pushed {sha[:8]} FAILED CI ({', '.join(sorted(set(w)))}) — never surfaced until now")
    author = ""
    r = run(["git", "log", "-1", "--format=%an", remote_sha], cwd=root, timeout=10)
    if r.returncode == 0 and r.stdout.strip():
        author = f" (remote head last touched by {r.stdout.strip()})"
    reason = (
        "ci-push-gate: " + ". ".join(parts) + f".{author} "
        f"Inspect with: gh run list -R {repo} --branch {branch} (then gh run view <id> --log-failed). "
        f"Fix CI before stacking more work. If these commits FIX it, retry this push to proceed."
    )
    session = str(payload.get("session_id") or "")
    if not session:
        trace("no session identity — failing open (cannot key an attestation marker)")
        return 0
    red_key = remote_sha if red_here else red_pendings[0][0]
    key = hashlib.sha1(f"{session}|{repo}|{red_key}".encode()).hexdigest()
    marker = os.path.join(tempfile.gettempdir(), f"ci-push-gate-{key}")
    try:
        fd = os.open(marker, os.O_CREAT | os.O_EXCL | os.O_WRONLY)  # atomic once-only claim
        os.write(fd, reason.encode())
        os.close(fd)
        return deny(reason)  # first sight this session — force the read
    except FileExistsError:
        trace("attested retry — allowing")
    except Exception:
        pass  # cannot establish once-only state — fail open
    if kind == "push":
        return preflight_check(payload, root, repo, remote_sha)
    return 0


def record(payload, seg):
    ctx = repo_context(payload, "push", seg, need_remote=False)
    if not ctx:
        return 0
    root, repo, branch, _ = ctx
    r = run(["git", "rev-parse", "HEAD"], cwd=root, timeout=10)
    sha = r.stdout.strip() if r.returncode == 0 else ""
    if not sha:
        return 0
    state_path = os.environ.get("CI_GATE_STATE") or STATE_DEFAULT

    def mutate(st):
        if not any(isinstance(p, dict) and p.get("repo") == repo and p.get("sha") == sha
                   for p in st.get("pending", [])):
            st.setdefault("pending", []).append(
                {"repo": repo, "branch": branch, "sha": sha, "t": time.time(), "n": 0})
            trace(f"recorded pending {repo}@{sha[:8]}")

    update_state(state_path, mutate)
    return 0


def main():
    mode = sys.argv[1] if len(sys.argv) > 1 else "gate"
    try:
        payload = json.load(sys.stdin)
    except Exception:
        return 0  # unparseable input — allow silently
    if not isinstance(payload, dict):
        return 0
    cmd = str((payload.get("tool_input") or {}).get("command") or "")
    kind, seg = classify(cmd)
    if not kind:
        return 0  # not a push/deploy-class act — allow silently (the common case)
    try:
        if mode == "record":
            return record(payload, seg) if kind == "push" else 0  # only real pushes create pendings
        return gate(payload, seg, kind)
    except Exception as e:
        trace(f"fail-open: {e}")
        return 0


if __name__ == "__main__":
    sys.exit(main())
