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
          `gh release create|publish`. In a repo with .github/workflows, one
          `gh run list` for the branch both resolves recorded pending runs and
          yields the remote head's CI verdict (the commits this push would
          land on top of):
            red     -> deny once per (session, repo, remote head sha); the
                       reason names the failing workflows, the log command,
                       and who broke the remote head.
            green / pending / unknown -> allow silently. A CI run that hasn't
                       started yet (path-filtered workflows, registration lag)
                       is never a reason to block.
          Repos without .github/workflows exit before any network call.
  record  PostToolUse(Bash) — after a push in a CI repo, appends a pending
          (repo, branch, sha) to the state file for the next gate fire to
          resolve. Push failure isn't observable in the PostToolUse payload,
          so a spurious pending is possible; it expires harmlessly (a sha
          that never gets a run cannot resolve red).

Cost contract (why this does not burden GitHub or burn tokens): one gh call
per push attempt, one per pending resolution, nothing on a timer — every
fetch is bound to an agent action that needs the answer. Verdicts are cached
per (repo, sha) with a short TTL to absorb rapid retries (a sibling workflow
may still flip a green verdict; red is sticky within the TTL only). Pending
entries that never see a run expire after 24h / 5 resolution tries.

Fails OPEN on every error (no gh, no network, no origin, bad JSON): a broken
gate must never trap the agent. State: $CI_GATE_STATE or
~/.local/state/ci-push-gate/state.json. CI_GATE_DEBUG=1 adds stderr traces.
"""
import hashlib
import json
import os
import re
import subprocess
import sys
import tempfile
import time

# `git` optionally followed by flags (possibly with values), then `push`.
# Matches `git push`, `git -C ~/x push origin main`, `git --no-verify push`;
# deliberately NOT `docker push` / `git log push`.
GIT_PUSH_RE = re.compile(r"\bgit\s+(?:-{1,2}[\w=-]+(?:\s+\"[^\"]*\"|\s+'[^']*'|\s+\S+)?\s+)*push\b")
# Deploy-class shell acts that trigger remote work without `git push`.
DEPLOY_RE = re.compile(r"\bgh\s+(?:workflow\s+run|release\s+(?:create|publish))\b")
REMOTE_RE = re.compile(r"github\.com[/:]([^/\s]+)/([^/\s]+?)(?:\.git)?/?$")
RED_CONCLUSIONS = {"failure", "timed_out", "startup_failure"}
CACHE_TTL = 300          # seconds a fetched verdict answers re-checks
PENDING_MAX_TRIES = 5
PENDING_MAX_AGE = 24 * 3600
STATE_DEFAULT = os.path.join(os.path.expanduser("~"), ".local", "state", "ci-push-gate", "state.json")
DEBUG = os.environ.get("CI_GATE_DEBUG") == "1"


def trace(msg):
    if DEBUG:
        print(f"[ci-push-gate] {msg}", file=sys.stderr)


def run(cmd, cwd=None, timeout=20):
    r = subprocess.run(cmd, cwd=cwd, capture_output=True, text=True, timeout=timeout)
    trace(f"{' '.join(cmd[:3])}… -> {r.returncode}")
    return r


def load_state(path):
    try:
        with open(path) as f:
            data = json.load(f)
        if isinstance(data, dict):
            return data
    except Exception:
        pass
    return {"cache": {}, "pending": []}


def save_state(path, data):
    try:
        os.makedirs(os.path.dirname(path), exist_ok=True)
        fd, tmp = tempfile.mkstemp(dir=os.path.dirname(path))
        with os.fdopen(fd, "w") as f:
            json.dump(data, f)
        os.replace(tmp, path)
    except Exception as e:
        trace(f"state write failed: {e}")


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


def repo_context(payload):
    """(root, owner/repo, branch, remote_sha) or None when not determinable."""
    cwd = str(payload.get("cwd") or os.getcwd())
    r = run(["git", "rev-parse", "--show-toplevel"], cwd=cwd, timeout=10)
    if r.returncode != 0:
        return None
    root = r.stdout.strip()
    wf_dir = os.path.join(root, ".github", "workflows")
    if not os.path.isdir(wf_dir) or not any(n.endswith((".yml", ".yaml")) for n in os.listdir(wf_dir)):
        trace("no .github/workflows yml — CI-less repo, skipping")
        return None
    r = run(["git", "remote", "get-url", "origin"], cwd=root, timeout=10)
    m = REMOTE_RE.search(r.stdout.strip()) if r.returncode == 0 else None
    if not m:
        return None
    repo = f"{m.group(1)}/{m.group(2)}"
    r = run(["git", "symbolic-ref", "--quiet", "--short", "HEAD"], cwd=root, timeout=10)
    if r.returncode != 0:
        return None  # detached HEAD — not our call to gate
    branch = r.stdout.strip()
    r = run(["git", "rev-parse", "--verify", "--quiet", "@{push}"], cwd=root, timeout=10)
    if r.returncode == 0 and r.stdout.strip():
        remote_sha = r.stdout.strip()
    else:
        r = run(["git", "ls-remote", "origin", f"refs/heads/{branch}"], cwd=root, timeout=25)
        parts = r.stdout.split() if r.returncode == 0 else []
        remote_sha = parts[0] if parts else ""
    if not remote_sha:
        return None
    return root, repo, branch, remote_sha


def gh_runs(repo, branch):
    r = run(["gh", "run", "list", "-R", repo, "--branch", branch, "--limit", "20", "--json",
             "databaseId,status,conclusion,headSha,workflowName"], timeout=25)
    if r.returncode != 0:
        trace(f"gh failed: {r.stderr.strip()[:200]}")
        return None
    try:
        runs = json.loads(r.stdout)
        return runs if isinstance(runs, list) else None
    except Exception:
        return None


def verdict_for(runs, sha):
    """(verdict, failing_workflows) for one sha from a run list; verdict in
    failure|success|pending|unknown."""
    mine = [x for x in runs if x.get("headSha") == sha]
    if not mine:
        return "unknown", []
    completed = [x for x in mine if x.get("status") == "completed"]
    if len(completed) < len(mine):
        return "pending", [x.get("workflowName", "?") for x in mine if x.get("conclusion") in RED_CONCLUSIONS]
    failing = [x.get("workflowName", "?") for x in completed if x.get("conclusion") in RED_CONCLUSIONS]
    if failing:
        return "failure", failing
    if all(x.get("conclusion") == "success" for x in completed):
        return "success", []
    return "unknown", []


def resolve_and_fetch(state, repo, branch, remote_sha):
    """One gh call: refresh cache entries past TTL for the remote head and
    this repo's pendings, resolve/drop pendings, return the remote-head
    verdict (or None on gh failure — caller fails open)."""
    pend = [p for p in state.get("pending", []) if p.get("repo") == repo]
    want = {remote_sha} | {p.get("sha") for p in pend if p.get("sha")}
    now = time.time()
    cache = state.get("cache", {})
    missing = {s for s in want if not cache.get(f"{repo}@{s}", {}).get("t", 0) > now - CACHE_TTL}
    runs = gh_runs(repo, branch) if missing else []
    if missing and runs is None:
        return None  # gh unreachable — fail open, pendings untouched
    if runs:
        for sha in missing:
            v, wf = verdict_for(runs, sha)
            if v != "unknown":
                cache[f"{repo}@{sha}"] = {"v": v, "wf": wf, "t": now}
    kept = []
    for p in state.get("pending", []):
        if p.get("repo") != repo:
            kept.append(p)
            continue
        entry = cache.get(f"{repo}@{p.get('sha')}")
        if entry and entry.get("v") in ("failure", "success"):
            trace(f"pending resolved {repo}@{str(p.get('sha'))[:8]} -> {entry['v']}")
            continue  # resolved — no longer pending
        if now - p.get("t", 0) > PENDING_MAX_AGE or p.get("n", 0) >= PENDING_MAX_TRIES:
            trace("pending expired")
            continue
        p["n"] = p.get("n", 0) + 1
        kept.append(p)
    state["pending"] = kept
    state["cache"] = dict(sorted(cache.items(), key=lambda kv: -kv[1].get("t", 0))[:200])
    head = cache.get(f"{repo}@{remote_sha}")
    return head.get("v", "unknown") if head else "unknown"


def gate(payload):
    ctx = repo_context(payload)
    if not ctx:
        return 0
    root, repo, branch, remote_sha = ctx
    state_path = os.environ.get("CI_GATE_STATE") or STATE_DEFAULT
    state = load_state(state_path)
    verdict = resolve_and_fetch(state, repo, branch, remote_sha)
    save_state(state_path, state)  # persist resolutions even when failing open
    if verdict != "failure":
        return 0
    wf = state["cache"].get(f"{repo}@{remote_sha}", {}).get("wf") or ["CI"]
    author = ""
    r = run(["git", "log", "-1", "--format=%an", remote_sha], cwd=root, timeout=10)
    if r.returncode == 0 and r.stdout.strip():
        author = f" (remote head last touched by {r.stdout.strip()})"
    ahead = ""
    local = run(["git", "rev-parse", "HEAD"], cwd=root, timeout=10)
    if local.returncode == 0 and local.stdout.strip() != remote_sha:
        ahead = " Your local HEAD differs from the red remote head — if these commits FIX it, retry this push to proceed."
    reason = (
        f"ci-push-gate: CI is RED on {branch}@{remote_sha[:8]} ({repo}) — failing: {', '.join(sorted(set(wf)))}."
        f"{author} Inspect with: gh run list -R {repo} --branch {branch} (then gh run view <id> --log-failed)."
        f" Fix CI before stacking more work.{ahead}"
    )
    session = str(payload.get("session_id") or "")
    if not session:
        return deny(reason)  # no session identity — surface the reason; nothing to key a retry on
    key = hashlib.sha1(f"{session}|{repo}|{remote_sha}".encode()).hexdigest()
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
    return 0


def record(payload):
    ctx = repo_context(payload)
    if not ctx:
        return 0
    root, repo, branch, remote_sha = ctx
    r = run(["git", "rev-parse", "HEAD"], cwd=root, timeout=10)
    sha = r.stdout.strip() if r.returncode == 0 else ""
    if not sha:
        return 0
    state_path = os.environ.get("CI_GATE_STATE") or STATE_DEFAULT
    state = load_state(state_path)
    pend = state.get("pending", [])
    if not any(p.get("repo") == repo and p.get("sha") == sha for p in pend):
        pend.append({"repo": repo, "branch": branch, "sha": sha, "t": time.time(), "n": 0})
        state["pending"] = pend
        save_state(state_path, state)
        trace(f"recorded pending {repo}@{sha[:8]}")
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
    if not (GIT_PUSH_RE.search(cmd) or DEPLOY_RE.search(cmd)):
        return 0  # not a push/deploy-class act — allow silently (the common case)
    try:
        return record(payload) if mode == "record" else gate(payload)
    except Exception as e:
        trace(f"fail-open: {e}")
        return 0


if __name__ == "__main__":
    sys.exit(main())
