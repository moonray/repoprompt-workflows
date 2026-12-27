#!/usr/bin/env python3
"""tw — deterministic track-work CLI adapter (issue #1; spec S-033–S-040, docs/spec/track-work.md).

Contract (S-033): every command invocation prints exactly ONE machine-readable JSON
envelope on stdout — {"ok": true|false, "command": <name>, ...} plus a typed
{"error": {"code", "message"}} on failure. Exit codes: 0 success, 2 usage errors,
1 every other failure. --help prints human text instead (documented exception).

Noninteractive (--noninteractive or TW_NONINTERACTIVE=1, S-039): any operation that
would require a confirmation or hits a failed capability probe returns error.code
"blocked" — never a prompt.

Test seam: --gh <path> overrides the gh executable (used by the adversarial suite;
identity never derives from probe outcomes, S-034).

Status: T6 — all six commands implemented (migrate last: journaled, resumable,
retirement-gated). Conformance flip lands in T7 (docs/plans/track-work-cli.md).
"""
import json
import os
import re
import subprocess
import sys
import tempfile
import time

COMMANDS = ("resolve", "list", "create", "status", "close", "migrate")

ERROR_CODES = (
    "usage", "origin-rejected", "capability", "blocked", "unknown-label",
    "cardinality", "invalid-transition", "not-found", "wrong-repository",
    "landed-evidence", "conflict",
)

_GITHUB_OWNER_REPO = re.compile(r"^[A-Za-z0-9_.-]+/[A-Za-z0-9_.-]+$")
_VALID_BACKENDS = ("auto", "github", "file")


class TwError(Exception):
    def __init__(self, code, message):
        super().__init__(message)
        self.code = code
        self.message = message


class UsageError(TwError):
    def __init__(self, message):
        super().__init__("usage", message)


class Context:
    """One command invocation: parsed global flags + the command's own args."""

    def __init__(self, command, args, noninteractive, gh):
        self.command = command
        self.args = args
        self.noninteractive = noninteractive
        self.gh = gh


def split_global_flags(argv):
    """Pull global flags (--noninteractive, --gh PATH) from anywhere; keep the rest in order."""
    noninteractive = os.environ.get("TW_NONINTERACTIVE", "") == "1"
    gh = "gh"
    rest = []
    i = 0
    while i < len(argv):
        a = argv[i]
        if a == "--noninteractive":
            noninteractive = True
        elif a == "--gh":
            i += 1
            if i >= len(argv):
                raise UsageError("--gh requires a path")
            gh = argv[i]
        else:
            rest.append(a)
        i += 1
    return noninteractive, gh, rest


def envelope(ok, command, payload=None, error=None, **extra):
    env = {"ok": ok, "command": command}
    env.update(extra)
    if payload:
        env.update(payload)
    if error is not None:
        env["error"] = {"code": error.code, "message": error.message}
    return env


# ---------------------------------------------------------------- T3: resolve

def _git(args, cwd=None):
    r = subprocess.run(["git", *args], capture_output=True, text=True, cwd=cwd)
    return r.returncode, r.stdout.strip()


def _run_quiet(argv):
    """Run a probe command; an unexecutable/missing binary is rc 127, never a crash
    (S-002: a missing gh is a reported capability failure, not a traceback)."""
    try:
        r = subprocess.run(argv, capture_output=True, text=True)
        return r.returncode, r.stdout
    except (FileNotFoundError, OSError):
        return 127, ""


def _repo_root():
    rc, out = _git(["rev-parse", "--show-toplevel"])
    if rc != 0:
        raise UsageError("tw must run inside a git repository (resolve needs repo identity)")
    return out


def _origin_urls(root):
    """All push URLs for origin, else all fetch URLs; None if no origin.

    Reads git config directly (`--get-all`): `git remote get-url --push` prints only
    the FIRST pushurl, which would hide multi-push ambiguity (S-015)."""
    rc, out = _git(["config", "--get-all", "remote.origin.pushurl"], cwd=root)
    if rc != 0 or not out:
        rc, out = _git(["config", "--get-all", "remote.origin.url"], cwd=root)
    if rc != 0 or not out:
        return None
    return [u for u in out.splitlines() if u] or None


def _parse_origin(urls):
    """Classify origin per the exact-forms rule (S-001/S-015).

    Returns ("github", "owner/repo") | ("non-github", host) | ("rejected", reason).
    A GitHub-shaped origin that fails strict parsing (userinfo, lookalike host,
    multiple push URLs, unaccepted form) is REJECTED — never treated as non-GitHub,
    never silently selecting the file backend (the second-ledger failure).
    """
    if len(urls) > 1:
        return "rejected", "multiple push URLs for origin are ambiguous — keep exactly one push URL"
    url = urls[0]
    m = re.match(r"^https://github\.com/([^/]+)/([^/]+?)(?:\.git)?/?$", url)
    if not m:
        m = re.match(r"^git@github\.com:([^/]+)/([^/]+?)(?:\.git)?$", url)
    if m:
        repo = "%s/%s" % (m.group(1), m.group(2))
        if _GITHUB_OWNER_REPO.match(repo):
            return "github", repo
        return "rejected", "owner/repo has unsupported characters: %s" % repo
    # Not an accepted form — classify the failure before ever calling it non-GitHub.
    host, had_userinfo = None, False
    m = re.match(r"^[A-Za-z][A-Za-z0-9+.-]*://([^/@]*@)?([^/:]+)", url)
    if m:
        # `git@` is the standard ssh user, not credentials: only real userinfo
        # (anything else, incl. user:pass@) marks the URL as credential-bearing.
        had_userinfo = m.group(1) is not None and m.group(1) != "git@"
        host = m.group(2).lower()
    elif ":" in url.split("/", 1)[0]:  # scp-like git@host:owner/repo
        hostpart = url.split(":", 1)[0]
        had_userinfo = "@" in hostpart
        host = hostpart.rsplit("@", 1)[-1].lower()
    if host == "github.com":
        if had_userinfo:
            return ("rejected",
                    "userinfo in the GitHub origin URL is not accepted — strip it from the remote URL, "
                    "or pin backend: github + github.repo in .agents/track-work.config.md")
        return ("rejected",
                "GitHub origin is not one of the two accepted forms "
                "(https://github.com/OWNER/REPO[.git] | git@github.com:OWNER/REPO[.git]) — "
                "normalize the remote URL, or pin backend: github + github.repo in config")
    if host and "github" in host:
        return ("rejected",
                "lookalike host '%s' is not github.com — if this really is your GitHub remote, pin "
                "backend: github + github.repo in .agents/track-work.config.md" % host)
    return "non-github", (host or "unparsed-remote")


def _parse_flow_list(value):
    """`[a, b]` -> ['a', 'b']; returns None when the value is not a flow list."""
    value = value.strip()
    if not (value.startswith("[") and value.endswith("]")):
        return None
    inner = value[1:-1].strip()
    if not inner:
        return []
    return [x.strip().strip("'\"") for x in inner.split(",") if x.strip()]


def _read_config(root):
    """Trusted-base config subset the CLI needs, from the first ```yaml fence of
    .agents/track-work.config.md: backend, issues_dir, github.repo (T3) plus
    labels.dimensions, close_gate.exempt_labels, redaction.{repo_visibility,
    secrets, redact_absolute_paths} (T4). A bounded yaml subset — fixed key
    shapes at fixed indentation; unknown keys and unparseable lines are skipped."""
    cfg = {}
    path = os.path.join(root, ".agents", "track-work.config.md")
    try:
        with open(path, encoding="utf-8") as f:
            text = f.read()
    except OSError:
        return cfg
    m = re.search(r"```yaml\n(.*?)```", text, re.DOTALL)
    if not m:
        return cfg
    section = None      # top-level block key: github:, labels:, close_gate:, redaction:
    subsection = None   # labels.dimensions
    for line in m.group(1).splitlines():
        if not line.strip() or line.lstrip().startswith("#"):
            continue
        indent = len(line) - len(line.lstrip(" "))
        stripped = line.strip()
        if indent == 0:
            key, _, value = stripped.partition(":")
            value = value.strip()
            section = key if not value else None
            subsection = None
            if key in ("backend", "issues_dir") and value:
                cfg[key] = value
            continue
        key, _, value = stripped.partition(":")
        value = value.strip()
        if section == "github" and indent == 2:
            if key == "repo" and value:
                cfg["github_repo"] = value
            continue
        if section == "labels":
            if indent == 2 and key == "dimensions" and not value:
                subsection = "dimensions"
            elif subsection == "dimensions" and stripped.startswith("-"):
                dm = re.match(r"-\s*\{\s*prefix:\s*([A-Za-z0-9_-]+)\s*,\s*count:\s*([A-Za-z0-9_]+)\s*\}",
                              stripped)
                if dm:
                    cfg.setdefault("dimensions", []).append((dm.group(1), dm.group(2)))
            continue
        if section == "close_gate" and indent == 2 and key == "exempt_labels":
            parsed = _parse_flow_list(value)
            if parsed is not None:
                cfg["exempt_labels"] = parsed
            continue
        if section == "redaction" and indent == 2:
            red = cfg.setdefault("redaction", {})
            if key == "repo_visibility" and value in ("public", "private"):
                red["repo_visibility"] = value
            elif key == "secrets":
                parsed = _parse_flow_list(value)
                if parsed is not None:
                    red["secrets"] = parsed
            elif key == "redact_absolute_paths":
                red["redact_absolute_paths"] = value.lower() != "false"
            continue
    return cfg


def _resolve_identity(ctx):
    """The identity ladder (S-001/S-034): env override > config override > origin > file.
    Capability never participates (S-002): probes run after identity is fixed."""
    root = _repo_root()
    cfg = _read_config(root)

    env_backend = os.environ.get("TRACK_WORK_BACKEND", "").strip()
    if env_backend and env_backend not in _VALID_BACKENDS:
        raise UsageError("TRACK_WORK_BACKEND must be one of auto|github|file, got: %s" % env_backend)
    cfg_backend = cfg.get("backend", "")
    if cfg_backend and cfg_backend not in _VALID_BACKENDS:
        raise UsageError("config backend must be one of auto|github|file, got: %s" % cfg_backend)

    urls = _origin_urls(root)
    origin_kind, origin_val = None, None
    if urls:
        origin_kind, origin_val = _parse_origin(urls)

    backend = selected_by = repo = None
    if env_backend in ("github", "file"):
        backend, selected_by = env_backend, "env-override"
    elif cfg_backend in ("github", "file"):
        backend, selected_by = cfg_backend, "config-override"
    elif origin_kind == "rejected":
        # Rejected is neither absent nor confirmed non-GitHub — only fatal when the
        # origin is actually the selector (S-001/S-034: env > config > origin > file).
        raise TwError("origin-rejected", origin_val)
    elif origin_kind == "github":
        backend, selected_by, repo = "github", "origin", origin_val
    else:
        backend = "file"
        selected_by = "no-origin" if origin_kind is None else "non-github-origin"

    if backend == "github" and repo is None:
        pinned = cfg.get("github_repo", "")
        if origin_kind == "github":
            repo = origin_val
        elif pinned and _GITHUB_OWNER_REPO.match(pinned):
            repo = pinned
        elif pinned:
            raise UsageError("github.repo in config is not owner/repo: %s" % pinned)
        else:
            raise UsageError("backend 'github' selected without a GitHub origin and without "
                             "github.repo: owner/repo in .agents/track-work.config.md")

    return {
        "root": root,
        "backend": backend,
        "selected_by": selected_by,
        "repo": repo,
        "issues_dir": cfg.get("issues_dir", ".agents/issues") if backend == "file" else None,
    }


def _probe_capability(ctx, repo):
    """Capability probes (S-002/S-003) — reported, never identity-changing. Every
    repo-scoped call is bound to the normalized repo (S-015)."""
    checked = []
    rc, _out = _run_quiet([ctx.gh, "--version"])
    checked.append("gh-present")
    if rc != 0:
        return {"ok": False, "failed": "gh-present", "error_class": "gh-missing"}
    rc, _out = _run_quiet([ctx.gh, "auth", "status"])
    checked.append("gh-auth")
    if rc != 0:
        return {"ok": False, "failed": "gh-auth", "error_class": "gh-auth"}
    rc, out = _run_quiet(
        [ctx.gh, "repo", "view", repo, "--json", "nameWithOwner,hasIssuesEnabled"])
    checked.append("gh-repo-view")
    if rc != 0:
        return {"ok": False, "failed": "gh-repo-view", "error_class": "gh-api"}
    try:
        data = json.loads(out)
    except ValueError:
        return {"ok": False, "failed": "gh-repo-view", "error_class": "gh-api",
                "note": "unparseable repo view output"}
    if data.get("nameWithOwner") != repo:
        return {"ok": False, "failed": "gh-repo-view", "error_class": "wrong-repository",
                "note": "repo view resolved to %r" % data.get("nameWithOwner")}
    if not data.get("hasIssuesEnabled"):
        return {"ok": False, "failed": "gh-issues-enabled", "error_class": "issues-disabled"}
    return {"ok": True, "checked": checked}


def cmd_resolve(ctx):
    ident = _resolve_identity(ctx)
    return {
        "backend": ident["backend"],
        "selected_by": ident["selected_by"],
        "repo": ident["repo"],
        "issues_dir": ident["issues_dir"],
        "capability": _probe_capability(ctx, ident["repo"]) if ident["backend"] == "github" else None,
    }


def dispatch(ctx):
    """Execute one command; return its payload dict (success) or raise TwError."""
    if ctx.command == "resolve":
        return cmd_resolve(ctx)
    if ctx.command == "migrate":
        return cmd_migrate(ctx)
    ident = _resolve_identity(ctx)
    handlers = {"file": {"list": cmd_list_file, "create": cmd_create_file,
                         "status": cmd_status_file, "close": cmd_close_file},
                "github": {"list": cmd_list_github, "create": cmd_create_github,
                           "status": cmd_status_github, "close": cmd_close_github}}
    return handlers[ident["backend"]][ctx.command](ctx, ident)


def main(argv):
    try:
        noninteractive, gh, rest = split_global_flags(argv)
        if rest and rest[0] in ("-h", "--help"):
            print(__doc__)
            return 0
        if not rest:
            raise UsageError("missing command; one of: %s" % ", ".join(COMMANDS))
        command = rest[0]
        if command not in COMMANDS:
            raise UsageError("unknown command: %s (one of: %s)" % (command, ", ".join(COMMANDS)))
        ctx = Context(command, rest[1:], noninteractive, gh)
        payload = dispatch(ctx)
        env = envelope(True, command, payload, noninteractive=noninteractive)
        code = 0
    except UsageError as e:
        attempted = rest[0] if rest else None
        env = envelope(False, attempted, error=e)
        code = 2
    except TwError as e:
        env = envelope(False, command, error=e, noninteractive=noninteractive)
        code = 1
    except Exception as e:  # never break the one-envelope contract (S-033)
        import traceback
        traceback.print_exc()
        env = envelope(False, command,
                       error=TwError("blocked", "internal error: %s: %s"
                                     % (type(e).__name__, e)),
                       noninteractive=noninteractive)
        code = 1
    print(json.dumps(env))
    return code

# ---------------------------------------------------------------- T4: file backend
# The file backend WRAPS issue.sh (locking, ID allocation, atomic writes stay in the
# engine); the CLI adds the typed contract, redaction, label validation, read-backs,
# and landed-evidence. Real file items are referenced in commit messages as
# ISSUE-NNN (padded) or ISSUE-N (unpadded) — both accepted, digit-bounded.

ISSUE_SH = os.path.join(os.path.dirname(os.path.abspath(__file__)), "issue.sh")

_FILE_STATES = ("draft", "backlog", "in-progress", "review", "blocked", "closed")
_DEFAULT_LABEL_VALUES = {
    "type": ("bug", "feature", "enhancement", "decision"),
    "priority": ("p0", "p1", "p2", "p3"),
    "status": ("draft", "backlog", "in-progress", "review", "blocked"),
}
_DEFAULT_DIMENSIONS = (("type", "exactly1"), ("priority", "exactly1"))
_DEFAULT_EXEMPT_LABELS = ("wontfix", "duplicate", "invalid", "type:decision", "type:question")
_ITEM_REF = re.compile(r"^ISSUE-[0-9]{3,}$")
_ABS_PATH = re.compile(r"(?<![\w:./-])/(?:[A-Za-z0-9_.@+-]+/)*[A-Za-z0-9_.@+-]+")
_LOCK_ATTEMPTS = 60
_LOCK_SLEEP = 0.05


def _issue_env(ident):
    """issue.sh reads TW_ISSUES_DIR from its environment: an ambient value wins
    (explicit runtime override, like TRACK_WORK_BACKEND), else the config value."""
    env = dict(os.environ)
    env.setdefault("TW_ISSUES_DIR", ident["issues_dir"] or ".agents/issues")
    return env


def _map_issue_failure(message):
    """issue.sh failures carry no codes — classify by their pinned messages.
    The #40 ledger failures carry their own pinned prefixes and are checked
    FIRST: a nested git diagnostic inside them (e.g. a hook printing
    "refusing symlink") must not reclassify a commit failure."""
    if message.startswith("ledger dirty:"):
        # #40: a raw edit / pre-existing dirt is never swept into the engine's commit.
        raise TwError("conflict", message)
    if message.startswith(("ledger commit failed:", "ledger restore failed:",
                           "ledger not clean after commit:",
                           "ledger commit includes unexpected paths:",
                           "ledger commit is incomplete:")):
        # #40: the both-or-neither commit guarantee failed loudly; the engine
        # has already restored the pre-mutation files (or the commit landed
        # and the residue is reported, never silently left). Prefix matching,
        # not substring: a hook's nested diagnostics cannot reclassify these.
        raise TwError("blocked", message)
    if "must be a repo-relative path" in message:
        raise UsageError("TW_ISSUES_DIR rejected by the file engine: %s" % message)
    if "refusing symlink" in message or "must not contain symlinks" in message:
        raise TwError("conflict", message)
    if "issues path component is not a directory" in message:
        raise TwError("not-found", "bad issues-dir scope: %s" % message)
    if "not found:" in message:
        raise TwError("not-found", message)
    if ("another track-work mutation" in message or "issue already exists" in message
            or "missing frontmatter field" in message or "could not write" in message
            or "could not create" in message):
        raise TwError("conflict", message)
    if ("invalid " in message or "unknown argument" in message or "missing value" in message
            or "unsupported" in message or "usage:" in message):
        raise UsageError(message)
    raise TwError("blocked", "file engine failed: %s" % message)


def _run_issue(ident, args, retry_lock=True):
    """Run issue.sh in the repo root; map failures onto the typed taxonomy.
    Lock contention is the one transient failure class — bounded retry (the same
    convention as the engine's own test suite); everything else is deterministic
    and never retried unchanged."""
    cmd = ["sh", ISSUE_SH, *args]
    for attempt in range(_LOCK_ATTEMPTS + 1):
        r = subprocess.run(cmd, capture_output=True, text=True,
                           cwd=ident["root"], env=_issue_env(ident))
        if r.returncode == 0:
            return r.stdout
        message = r.stderr.strip() or r.stdout.strip()
        if (message.startswith("another track-work mutation")
                and retry_lock and attempt < _LOCK_ATTEMPTS):
            time.sleep(_LOCK_SLEEP)
            continue
        _map_issue_failure(message.splitlines()[-1] if message else "")
    raise TwError("conflict", "issues-dir lock did not clear after %d retries" % _LOCK_ATTEMPTS)


def _show_item(ident, ref):
    """Read one item through the engine (format- and symlink-refusing); parse
    frontmatter fields plus the body below it."""
    text = _run_issue(ident, ["show", ref])
    lines = text.splitlines()
    if not lines or lines[0] != "---" or "---" not in lines[1:]:
        raise TwError("conflict", "unreadable frontmatter for %s" % ref)
    end = lines.index("---", 1)
    fields = {}
    for line in lines[1:end]:
        key, _, value = line.partition(":")
        fields[key.strip()] = value.strip()
    fields["title"] = fields.get("title", "").strip('"')
    raw_labels = fields.get("labels", "").strip().strip("[]")
    fields["labels"] = [x.strip() for x in raw_labels.split(",") if x.strip()]
    fields["_body"] = "\n".join(lines[end + 1:])
    return fields


def _validate_file_labels(labels, cfg):
    """S-037 (file half): labels come from the repo's discovered set (defaults,
    config dimensions, exempt labels) and honor configured cardinality. A label
    outside the set fails unknown-label with the valid set shown; no label is
    ever created implicitly."""
    dimensions = cfg.get("dimensions") or list(_DEFAULT_DIMENSIONS)
    exempt = cfg.get("exempt_labels") or list(_DEFAULT_EXEMPT_LABELS)
    custom = [p for p, _ in dimensions if p not in _DEFAULT_LABEL_VALUES]
    for label in labels:
        if label in exempt:
            continue
        prefix, sep, value = label.partition(":")
        if sep and prefix in _DEFAULT_LABEL_VALUES:
            if value in _DEFAULT_LABEL_VALUES[prefix]:
                continue
            raise TwError("unknown-label",
                          "label '%s' is not in the repo's set; valid %s:* labels: %s"
                          % (label, prefix, ", ".join(_DEFAULT_LABEL_VALUES[prefix])))
        if sep and prefix in custom:
            continue
        known = sorted(set(list(_DEFAULT_LABEL_VALUES) + custom))
        raise TwError("unknown-label",
                      "label '%s' is not in the repo's set; known prefixes: %s; exempt labels: %s"
                      % (label, ", ".join(known), ", ".join(exempt)))
    for prefix, count in dimensions:
        have = [l for l in labels if l.partition(":")[0] == prefix]
        if count == "exactly1" and len(have) != 1:
            raise TwError("cardinality",
                          "prefix '%s' requires exactly1 label, got %d (%s)"
                          % (prefix, len(have), ", ".join(have) or "none"))
        if count == "at_least1" and len(have) < 1:
            raise TwError("cardinality",
                          "prefix '%s' requires at_least1 label, got none" % prefix)


def _redact(text, red, root):
    """S-036: mechanical, deterministic redaction — configured secret values
    (resolved from the environment, never printed), then absolute paths: private
    repos keep meaning by stripping the repo-root prefix (repo-relative); public
    visibility tightens to placeholders for every absolute path."""
    summary = {"classes": [], "secrets_redacted": [], "absolute_paths_redacted": 0}
    for name in red.get("secrets", []):
        value = os.environ.get(name, "")
        if value and value in text:
            text = text.replace(value, "[redacted:%s]" % name)
            summary["secrets_redacted"].append(name)
    if summary["secrets_redacted"]:
        summary["classes"].append("secrets")
        summary["secrets_redacted"].sort()
    if red.get("redact_absolute_paths", True):
        stripped = 0
        if red.get("repo_visibility", "private") != "public" and root + "/" in text:
            stripped = text.count(root + "/")
            text = text.replace(root + "/", "")
        remaining = len(_ABS_PATH.findall(text))
        if remaining:
            text = _ABS_PATH.sub("[redacted:absolute-path]", text)
        if stripped + remaining:
            summary["classes"].append("absolute-paths")
            summary["absolute_paths_redacted"] = stripped + remaining
    return text, summary


def _merge_redaction(a, b):
    return {
        "classes": list(dict.fromkeys(a["classes"] + b["classes"])),
        "secrets_redacted": sorted(set(a["secrets_redacted"]) | set(b["secrets_redacted"])),
        "absolute_paths_redacted": a["absolute_paths_redacted"] + b["absolute_paths_redacted"],
    }


def _stage_body(content):
    """S-018: private (0600) uniquely named temporary body; the caller must unlink."""
    fd, path = tempfile.mkstemp(prefix="tw-body.", suffix=".md",
                                dir=os.environ.get("TMPDIR") or None)
    with os.fdopen(fd, "w", encoding="utf-8") as f:
        f.write(content)
    return path


def _item_envelope(ident, item_id, **extra):
    issues_dir = _effective_issues_dir(ident)
    payload = {
        "backend": "file",
        "issues_dir": issues_dir,
        "item": {"id": item_id,
                 "path": os.path.join(issues_dir, item_id + ".md")},
    }
    payload.update(extra)
    return payload


def _parse_create_args(args):
    title = type_ = priority = body_file = None
    labels = []
    i = 0
    while i < len(args):
        a = args[i]
        if a in ("--title", "--type", "--priority", "--label", "--body-file"):
            if i + 1 >= len(args):
                raise UsageError("missing value for %s" % a)
            value = args[i + 1]
            if a == "--title":
                title = value
            elif a == "--type":
                type_ = value
            elif a == "--priority":
                priority = value
            elif a == "--label":
                labels.extend(l.strip() for l in value.split(",") if l.strip())
            else:
                body_file = value
            i += 2
        else:
            raise UsageError("unknown argument for create: %s" % a)
    if not title:
        raise UsageError("create requires --title")
    if not type_:
        raise UsageError("create requires --type (bug|feature|enhancement|decision)")
    if not priority:
        raise UsageError("create requires --priority (p0|p1|p2|p3)")
    if type_ not in _DEFAULT_LABEL_VALUES["type"]:
        raise UsageError("invalid type: %s (one of %s)"
                         % (type_, "|".join(_DEFAULT_LABEL_VALUES["type"])))
    if priority not in _DEFAULT_LABEL_VALUES["priority"]:
        raise UsageError("invalid priority: %s (one of %s)"
                         % (priority, "|".join(_DEFAULT_LABEL_VALUES["priority"])))
    return title, type_, priority, labels, body_file


def cmd_create_file(ctx, ident):
    title, type_, priority, extra_labels, body_file = _parse_create_args(ctx.args)
    cfg = _read_config(ident["root"])
    labels = ["type:%s" % type_, "priority:%s" % priority] + extra_labels
    _validate_file_labels(labels, cfg)
    red = cfg.get("redaction") or {}
    body_path = None
    try:
        r_title, summary = _redact(title, red, ident["root"])
        body_args = []
        if body_file is not None:
            try:
                with open(body_file, encoding="utf-8") as f:
                    content = f.read()
            except OSError as e:
                raise UsageError("cannot read --body-file: %s" % e)
            content, body_summary = _redact(content, red, ident["root"])
            summary = _merge_redaction(summary, body_summary)
            body_path = _stage_body(content)
            body_args = ["--body-file", body_path]
        out = _run_issue(ident,
                         ["new", r_title, "--type", type_, "--priority", priority,
                          "--label", ",".join(labels), *body_args])
        m = re.search(r"ISSUE-[0-9]+", out)
        if not m:
            raise TwError("conflict", "engine output did not name the new item: %r" % out.strip())
        item_id = m.group(0)
        item = _show_item(ident, item_id)  # read-back before reporting success
        for key, expected in (("title", r_title), ("status", "draft"),
                              ("type", type_), ("priority", priority)):
            if item.get(key) != expected:
                raise TwError("conflict", "read-back mismatch on %s: expected %r, got %r"
                              % (key, expected, item.get(key)))
        if sorted(item.get("labels", [])) != sorted(labels):
            raise TwError("conflict", "read-back mismatch on labels: expected %r, got %r"
                          % (labels, item.get("labels")))
        return _item_envelope(ident, item_id, labels=labels, redaction=summary)
    finally:
        if body_path is not None:
            try:
                os.unlink(body_path)
            except OSError:
                pass


def _parse_list_args(args):
    """Shared --status/--label parsing for list on both backends."""
    status_filter = None
    label_filters = []
    i = 0
    while i < len(args):
        a = args[i]
        if a == "--status":
            if i + 1 >= len(args):
                raise UsageError("--status requires a value")
            status_filter = args[i + 1]
            i += 2
        elif a == "--label":
            if i + 1 >= len(args):
                raise UsageError("--label requires a value")
            label_filters.append(args[i + 1])
            i += 2
        else:
            raise UsageError("unknown argument for list: %s" % a)
    return status_filter, label_filters


def cmd_list_file(ctx, ident):
    status_filter, label_filters = _parse_list_args(ctx.args)
    valid = ("open",) + _FILE_STATES
    if status_filter is not None and status_filter not in valid:
        raise UsageError("--status must be one of %s, got: %s" % ("|".join(valid), status_filter))
    out = _run_issue(ident, ["list"] + (["--status", status_filter] if status_filter else []))
    items = []
    for line in out.splitlines():
        if not line:
            continue
        parts = line.split("\t", 2)  # titles may contain tabs — maxsplit keeps them intact
        if len(parts) != 3:
            continue
        item_id, status, title = parts
        labels = _show_item(ident, item_id).get("labels", [])
        if label_filters and not all(l in labels for l in label_filters):
            continue
        items.append({"id": item_id, "title": title, "status": status,
                      "labels": labels, "repo": os.path.basename(ident["root"])})
    return {"backend": "file", "issues_dir": _effective_issues_dir(ident), "items": items}


def cmd_status_file(ctx, ident):
    if len(ctx.args) != 2:
        raise UsageError("usage: tw status <ISSUE-NNN> <draft|backlog|in-progress|review|blocked>")
    ref, state = ctx.args
    if not _ITEM_REF.match(ref):
        raise UsageError("malformed file item ref: %s (expected ISSUE-NNN)" % ref)
    if state not in _FILE_STATES:
        raise UsageError("invalid state: %s (one of %s)" % (state, "|".join(_FILE_STATES)))
    if state == "closed":
        raise TwError("invalid-transition",
                      "status cannot set closed — use close, which verifies landed evidence first")
    before = _show_item(ident, ref)  # re-read at the commitment boundary (S-021)
    _run_issue(ident, ["status", ref, state])
    after = _show_item(ident, ref)
    if after.get("status") != state:
        raise TwError("conflict", "read-back mismatch: status expected %r, got %r"
                      % (state, after.get("status")))
    return _item_envelope(ident, ref, **{"from": before.get("status"), "to": state,
                                         "labels": after.get("labels", [])})


def _effective_issues_dir(ident):
    """The ledger dir exactly as the engine resolves it (#40): a NONEMPTY
    ambient TW_ISSUES_DIR wins; an UNSET one means _issue_env injected the
    config value; a present-but-EMPTY one falls to the engine's hard default
    (sh's :- treats empty as unset). Canonicalized (no empty or "." path
    components) so evidence exclusion matches the paths git reports."""
    raw = os.environ.get("TW_ISSUES_DIR")
    if raw:
        d = raw
    elif raw is None:
        d = ident["issues_dir"] or ".agents/issues"
    else:
        d = ".agents/issues"
    return "/".join(seg for seg in d.split("/") if seg not in ("", ".")) or "."


def _referencing_commit(root, item_id, issues_dir=".agents/issues"):
    """The landed-evidence commit (S-038 file half): a commit whose message
    references the item — padded or unpadded numeric form, digit-bounded so
    ISSUE-001 never matches an ISSUE-0010 reference. HEAD is the file backend's
    trunk (non-GitHub repos are trunk-based; the skill commits before closing).
    Referencing commits whose changed paths are ALL inside the ledger dir are
    housekeeping — the engine's own item+index syncs (#40) — and never satisfy
    this check. So are commits whose SUBJECT carries the engine-owned
    "track-work: " prefix (a hook-widened engine commit the engine itself
    rejected must not authorize close later, whatever a hook stuffed into
    it). A mixed commit (real work plus a ledger sync, the pre-#0 manual
    convention) without the prefix still counts, and a referencing commit
    that changed nothing (an empty anchor commit) does too."""
    base, _, num = item_id.partition("-")
    num = num.lstrip("0") or "0"
    grep = []
    for pattern in (item_id, "%s-%s" % (base, num)):
        grep += ["--grep", pattern]
    rc, out = _git(["log", *grep, "--format=%H%x1f%B%x1e"], cwd=root)
    if rc != 0:
        return None
    ledger = (issues_dir if issues_dir else ".agents/issues").strip("/")
    # A repo-root ledger ("." - canonical, never conflated with unspecified)
    # contains every path: excluding all of them makes close refuse without
    # exempt labels - loud, never permissive.
    ledger = "" if ledger in (".", "") else ledger + "/"
    rx = re.compile(r"(?<![0-9])%s-0*%s(?![0-9])" % (re.escape(base), num))
    for record in out.split("\x1e"):
        if not record.strip():
            continue
        sha, _, message = record.partition("\x1f")
        if not rx.search(message):
            continue
        subject = message.splitlines()[0] if message.strip() else ""
        if subject.startswith("track-work: "):
            continue          # engine-owned housekeeping namespace (#40)
        # -z: NUL-delimited names, immune to git's path quoting;
        # --diff-merges=first-parent: a merge is judged by what it actually
        # brought in, so a ledger-only merge cannot pass as an empty anchor.
        # --no-renames: a rename INTO the ledger must list the non-ledger
        # source path too, or a genuinely mixed commit would read as
        # ledger-only and lose its evidence value. Names are consumed RAW
        # from NUL-delimited output - no whole-output strip, which could eat
        # significant leading whitespace of the first filename.
        r = subprocess.run(["git", "show", "-z", "--name-only", "--format=",
                            "--no-renames", "--diff-merges=first-parent",
                            sha.strip()], capture_output=True, text=True,
                           cwd=root)
        if r.returncode != 0:
            continue
        changed = [n for n in r.stdout.split("\0") if n]
        if changed and all(n.startswith(ledger) for n in changed):
            continue                      # ledger-only housekeeping, not landed work
        return sha.strip()
    return None


def _parse_close_args(args):
    """Shared <ref> [--reason ..] parsing for close on both backends."""
    ref = None
    reason = None
    i = 0
    while i < len(args):
        a = args[i]
        if a == "--reason":
            if i + 1 >= len(args):
                raise UsageError("--reason requires a value")
            reason = args[i + 1]
            i += 2
        elif ref is None and not a.startswith("--"):
            ref = a
            i += 1
        else:
            raise UsageError("close takes one item ref and optional --reason; got: %s" % a)
    if ref is None:
        raise UsageError("close requires an item ref")
    return ref, reason


def cmd_close_file(ctx, ident):
    ref, reason = _parse_close_args(ctx.args)
    if not _ITEM_REF.match(ref):
        raise UsageError("malformed file item ref: %s (expected ISSUE-NNN)" % ref)
    cfg = _read_config(ident["root"])
    item = _show_item(ident, ref)  # not-found / symlink refusal surface here
    exempt = cfg.get("exempt_labels") or list(_DEFAULT_EXEMPT_LABELS)
    matching = [l for l in exempt if l in item.get("labels", [])]
    if matching:
        evidence = {"check": "exempt-label", "label": matching[0]}
    else:
        sha = _referencing_commit(ident["root"], ref, _effective_issues_dir(ident))
        if sha is None:
            raise TwError("landed-evidence",
                          "no commit referencing %s found in the log and the item carries no "
                          "exempt label (%s) — land the change with a commit message referencing "
                          "%s, or apply an exempt label" % (ref, ", ".join(exempt), ref))
        evidence = {"check": "commit", "commit": sha}
    _run_issue(ident, ["close", ref])
    after = _show_item(ident, ref)
    if after.get("status") != "closed":
        raise TwError("conflict", "read-back mismatch: status expected 'closed', got %r"
                      % after.get("status"))
    result = _item_envelope(ident, ref, evidence=evidence)
    if reason is not None:
        result["reason"], _ = _redact(reason, cfg.get("redaction") or {}, ident["root"])
    return result

# ---------------------------------------------------------------- T5: GitHub backend
# Every repo-scoped call carries an explicit -R <owner/repo> (S-015/S-035);
# mutations are read back and the read-back URL's owner/repo must equal the
# resolved repository or the operation fails wrong-repository. Ambient GH_REPO
# cannot redirect anything: -R wins wherever gh applies it.

_GH_REF_URL = re.compile(
    r"^https://github\.com/([A-Za-z0-9_.-]+)/([A-Za-z0-9_.-]+)/issues/([0-9]+)$")
_GH_REF_SHORT = re.compile(r"^([A-Za-z0-9_.-]+)/([A-Za-z0-9_.-]+)#([0-9]+)$")


def _gh(ctx, argv):
    """Run gh; a missing/unexecutable binary is rc 127, never a crash."""
    try:
        r = subprocess.run([ctx.gh, *argv], capture_output=True, text=True)
        return r.returncode, r.stdout, r.stderr
    except (FileNotFoundError, OSError):
        return 127, "", ""


def _capability_stop(ctx, cap):
    """S-002/S-039: a failed probe stops the operation — probe named, error class
    preserved, remediation offered, and never a file-ledger fallback. In
    noninteractive mode the code is blocked (S-039); otherwise capability."""
    code = "blocked" if ctx.noninteractive else "capability"
    raise TwError(code,
                  "capability probe failed: %s (%s) — no file fallback; retry/authenticate/"
                  "repair permissions, or explicitly confirm a file-backend override"
                  % (cap["failed"], cap["error_class"]))


def _require_github(ctx, ident):
    cap = _probe_capability(ctx, ident["repo"])
    if not cap["ok"]:
        _capability_stop(ctx, cap)


def _gh_fail(ctx, what, rc, output):
    lines = [l for l in (output or "").strip().splitlines() if l.strip()]
    message = lines[-1] if lines else "rc=%d" % rc
    lowered = message.lower()
    if "not found" in lowered or "could not resolve" in lowered:
        raise TwError("not-found", "%s: %s" % (what, message))
    code = "blocked" if ctx.noninteractive else "capability"
    raise TwError(code, "%s failed: %s" % (what, message))


def _gh_json(ctx, what, argv):
    rc, out, err = _gh(ctx, argv)
    if rc != 0:
        _gh_fail(ctx, what, rc, out + err)
    try:
        return json.loads(out)
    except ValueError:
        raise TwError("conflict", "%s: unparseable gh output" % what)


def _gh_url_repo(url):
    m = re.match(r"^https://github\.com/([A-Za-z0-9_.-]+)/([A-Za-z0-9_.-]+)/", url or "")
    return "%s/%s" % (m.group(1), m.group(2)) if m else None


def _gh_labels(ctx, repo):
    data = _gh_json(ctx, "label list",
                    ["label", "list", "-R", repo, "--limit", "200", "--json", "name"])
    return [x.get("name", "") for x in data if x.get("name")]


def _check_cardinality(labels, cfg):
    dimensions = cfg.get("dimensions") or list(_DEFAULT_DIMENSIONS)
    for prefix, count in dimensions:
        have = [l for l in labels if l.partition(":")[0] == prefix]
        if count == "exactly1" and len(have) != 1:
            raise TwError("cardinality", "prefix '%s' requires exactly1 label, got %d (%s)"
                          % (prefix, len(have), ", ".join(have) or "none"))
        if count == "at_least1" and len(have) < 1:
            raise TwError("cardinality", "prefix '%s' requires at_least1 label, got none" % prefix)


def _validate_gh_labels(labels, repo_labels, cfg):
    """S-037 GitHub half: the repo's actual labels (gh label list) are the only
    valid set — anything else fails unknown-label with the proposal shown."""
    known = set(repo_labels)
    for label in labels:
        if label not in known:
            prefix = label.partition(":")[0]
            proposal = sorted(l for l in repo_labels if l.partition(":")[0] == prefix)
            if not proposal:
                proposal = sorted(repo_labels)
            raise TwError("unknown-label",
                          "label '%s' is not in the repo's label set; candidates: %s"
                          % (label, ", ".join(proposal) if proposal else "(repo has no labels)"))
    _check_cardinality(labels, cfg)


def _derive_gh_status(state, label_names):
    if (state or "").upper() == "CLOSED":
        return "closed"
    values = [l.partition(":")[2] for l in label_names if l.startswith("status:")]
    return values[0] if len(values) == 1 else "open"


def _parse_gh_ref(ref, repo):
    """Accept a full issue URL or OWNER/REPO#N; the named repository must equal
    the resolved one or the ref is a redirect attempt (wrong-repository)."""
    for pattern in (_GH_REF_URL, _GH_REF_SHORT):
        m = pattern.match(ref)
        if m:
            found = "%s/%s" % (m.group(1), m.group(2))
            if found != repo:
                raise TwError("wrong-repository",
                              "ref %s targets %s, but this repository resolves to %s"
                              % (ref, found, repo))
            return int(m.group(3))
    raise UsageError("malformed GitHub ref: %s (expected https://github.com/OWNER/REPO/issues/N "
                     "or OWNER/REPO#N)" % ref)


def _gh_view_issue(ctx, repo, number):
    item = _gh_json(ctx, "issue view",
                    ["issue", "view", str(number), "-R", repo,
                     "--json", "number,url,title,state,labels"])
    read_repo = _gh_url_repo(item.get("url"))
    if read_repo != repo:
        raise TwError("wrong-repository",
                      "read-back resolved to %r, expected %r" % (read_repo, repo))
    return item


def _gh_label_names(item):
    return [l.get("name", "") for l in item.get("labels", []) if l.get("name")]


def cmd_list_github(ctx, ident):
    status_filter, label_filters = _parse_list_args(ctx.args)
    valid = ("open",) + _FILE_STATES
    if status_filter is not None and status_filter not in valid:
        raise UsageError("--status must be one of %s, got: %s" % ("|".join(valid), status_filter))
    _require_github(ctx, ident)
    repo = ident["repo"]
    data = _gh_json(ctx, "issue list",
                    ["issue", "list", "-R", repo, "--state", "all", "--limit", "200",
                     "--json", "number,title,state,labels"])
    items = []
    for issue in data:
        labels = _gh_label_names(issue)
        status = _derive_gh_status(issue.get("state"), labels)
        if status_filter is not None:
            if status_filter == "open":
                if status == "closed":
                    continue
            elif status != status_filter:
                continue
        if label_filters and not all(l in labels for l in label_filters):
            continue
        items.append({"id": issue.get("number"), "title": issue.get("title", ""),
                      "status": status, "labels": labels, "repo": repo})
    return {"backend": "github", "repo": repo, "items": items}


def cmd_create_github(ctx, ident):
    title, type_, priority, extra, body_file = _parse_create_args(ctx.args)
    cfg = _read_config(ident["root"])
    repo = ident["repo"]
    _require_github(ctx, ident)
    labels = ["type:%s" % type_, "priority:%s" % priority] + extra
    _validate_gh_labels(labels, _gh_labels(ctx, repo), cfg)
    red = cfg.get("redaction") or {}
    body_path = None
    try:
        r_title, summary = _redact(title, red, ident["root"])
        argv = ["issue", "create", "-R", repo, "--title", r_title]
        if body_file is not None:
            try:
                with open(body_file, encoding="utf-8") as f:
                    content = f.read()
            except OSError as e:
                raise UsageError("cannot read --body-file: %s" % e)
            content, body_summary = _redact(content, red, ident["root"])
            summary = _merge_redaction(summary, body_summary)
            body_path = _stage_body(content)
            argv += ["--body-file", body_path]
        for label in labels:
            argv += ["--label", label]
        rc, out, err = _gh(ctx, argv)
        if rc != 0:
            _gh_fail(ctx, "issue create", rc, out + err)
        url_lines = [l.strip() for l in out.strip().splitlines() if l.strip()]
        m = re.search(r"/issues/([0-9]+)$", url_lines[-1]) if url_lines else None
        if not m:
            raise TwError("conflict", "gh issue create did not return an issue url: %r" % out.strip())
        number = int(m.group(1))
        item = _gh_view_issue(ctx, repo, number)  # read-back before reporting success
        if item.get("title") != r_title:
            raise TwError("conflict", "read-back mismatch on title: expected %r, got %r"
                          % (r_title, item.get("title")))
        read_labels = sorted(_gh_label_names(item))
        if read_labels != sorted(labels):
            raise TwError("conflict", "read-back mismatch on labels: expected %r, got %r"
                          % (sorted(labels), read_labels))
        return {"backend": "github", "repo": repo,
                "item": {"number": number, "url": item.get("url")},
                "labels": labels, "redaction": summary}
    finally:
        if body_path is not None:
            try:
                os.unlink(body_path)
            except OSError:
                pass


def cmd_status_github(ctx, ident):
    if len(ctx.args) != 2:
        raise UsageError("usage: tw status <OWNER/REPO#N|issue-url> "
                         "<draft|backlog|in-progress|review|blocked>")
    ref, state = ctx.args
    if state not in _FILE_STATES:
        raise UsageError("invalid state: %s (one of %s)" % (state, "|".join(_FILE_STATES)))
    if state == "closed":
        raise TwError("invalid-transition",
                      "status cannot set closed — use close, which verifies landed evidence first")
    repo = ident["repo"]
    _require_github(ctx, ident)
    number = _parse_gh_ref(ref, repo)  # wrong-repository before any mutation
    item = _gh_view_issue(ctx, repo, number)
    labels = _gh_label_names(item)
    if (item.get("state") or "").upper() == "CLOSED":
        raise TwError("invalid-transition",
                      "issue %d is closed — reopen lives outside the CLI surface "
                      "(gh issue reopen is skill-owned)" % number)
    target = "status:%s" % state
    repo_labels = _gh_labels(ctx, repo)
    if target not in repo_labels:
        candidates = sorted(l for l in repo_labels if l.startswith("status:"))
        raise TwError("unknown-label",
                      "label '%s' is not in the repo's label set; candidates: %s"
                      % (target, ", ".join(candidates) or "none"))
    from_status = _derive_gh_status(item.get("state"), labels)
    removals = [l for l in labels if l.startswith("status:") and l != target]
    argv = ["issue", "edit", str(number), "-R", repo]
    if removals:
        argv += ["--remove-label", ",".join(removals)]
    argv += ["--add-label", target]
    rc, out, err = _gh(ctx, argv)  # conflicting labels out + target in, one operation
    if rc != 0:
        _gh_fail(ctx, "issue edit", rc, out + err)
    after = _gh_view_issue(ctx, repo, number)
    after_labels = _gh_label_names(after)
    status_labels = [l for l in after_labels if l.startswith("status:")]
    if status_labels != [target]:
        raise TwError("conflict", "read-back mismatch: status labels %r, expected [%r]"
                      % (status_labels, target))
    return {"backend": "github", "repo": repo,
            "item": {"number": number, "url": after.get("url")},
            "from": from_status, "to": state, "labels": after_labels}


def _referencing_default_branch_commit(ctx, repo, number):
    """A commit on the default branch whose message references #N (digit-bounded,
    so #1 never matches a #12 reference). Bounded walk: 10 pages x 100 commits."""
    # gh repo view takes the repository positionally — it rejects -R (unlike
    # issue/label/pr); pinned live against real gh (found by the #1 dogfood close).
    rc, out, err = _gh(ctx, ["repo", "view", repo, "--json", "defaultBranchRef"])
    if rc != 0:
        _gh_fail(ctx, "repo view (default branch)", rc, out + err)
    try:
        branch = json.loads(out).get("defaultBranchRef", {}).get("name")
    except ValueError:
        branch = None
    if not branch:
        raise TwError("blocked", "could not determine the default branch of %s" % repo)
    rx = re.compile(r"(?<![0-9#])#%d(?![0-9])" % number)
    for page in range(1, 11):
        data = _gh_json(ctx, "api commits",
                        ["api", "repos/%s/commits?sha=%s&per_page=100&page=%d"
                         % (repo, branch, page)])
        for commit in data:
            if rx.search((commit.get("commit") or {}).get("message", "")):
                return commit.get("sha")
        if len(data) < 100:
            break
    return None


def _referencing_merged_pr(ctx, repo, number):
    data = _gh_json(ctx, "pr list",
                    ["pr", "list", "-R", repo, "--state", "merged", "--limit", "100",
                     "--json", "number,title,body"])
    rx = re.compile(r"(?<![0-9#])#%d(?![0-9])" % number)
    for pr in data:
        if rx.search(pr.get("title") or "") or rx.search(pr.get("body") or ""):
            return pr.get("number")
    return None


def cmd_close_github(ctx, ident):
    ref, reason = _parse_close_args(ctx.args)
    repo = ident["repo"]
    _require_github(ctx, ident)
    number = _parse_gh_ref(ref, repo)
    cfg = _read_config(ident["root"])
    item = _gh_view_issue(ctx, repo, number)
    labels = _gh_label_names(item)
    if (item.get("state") or "").upper() == "CLOSED":
        evidence = {"check": "already-closed"}  # nothing to gate; no new mutation
    else:
        exempt = cfg.get("exempt_labels") or list(_DEFAULT_EXEMPT_LABELS)
        matching = [l for l in exempt if l in labels]
        if matching:
            evidence = {"check": "exempt-label", "label": matching[0]}
        else:
            sha = _referencing_default_branch_commit(ctx, repo, number)
            if sha:
                evidence = {"check": "commit", "commit": sha}
            else:
                pr = _referencing_merged_pr(ctx, repo, number)
                if pr is not None:
                    evidence = {"check": "merged-pr", "pr": pr}
                else:
                    raise TwError("landed-evidence",
                                  "no default-branch commit or merged PR references #%d in %s, "
                                  "and the item carries no exempt label (%s)"
                                  % (number, repo, ", ".join(exempt)))
        argv = ["issue", "close", str(number), "-R", repo]
        if reason is not None:
            argv += ["--comment",
                     _redact(reason, cfg.get("redaction") or {}, ident["root"])[0]]
        rc, out, err = _gh(ctx, argv)
        if rc != 0:
            _gh_fail(ctx, "issue close", rc, out + err)
        after = _gh_view_issue(ctx, repo, number)
        if (after.get("state") or "").upper() != "CLOSED":
            raise TwError("conflict", "read-back mismatch: issue %d still %r"
                          % (number, after.get("state")))
    return {"backend": "github", "repo": repo,
            "item": {"number": number, "url": item.get("url")},
            "evidence": evidence}

# ---------------------------------------------------------------- T6: migrate
# S-014/S-040: a committed journal outside both ledgers precedes any mutation;
# rows advance pending -> created -> verified only on destination read-back;
# Migrated-from markers make every create idempotent; retirement is a separate
# confirmed step and never rides an incomplete migration. Destination items are
# born draft (S-026) — source status labels never migrate; source status is
# recorded in the row note instead.

_JOURNAL_DIR = os.path.join("docs", "track-work-migrations")
_MIGRATED_FROM = "Migrated-from: %s:%s"


def _marker(source_backend, source_id):
    return _MIGRATED_FROM % (source_backend, source_id)


def _journal_files(root):
    directory = os.path.join(root, _JOURNAL_DIR)
    if not os.path.isdir(directory):
        return []
    return sorted(f for f in os.listdir(directory) if f.endswith(".md"))


def _parse_journal(path):
    """Parse a journal file into (header dict, rows list of dicts)."""
    with open(path, encoding="utf-8") as f:
        lines = f.read().splitlines()
    header = {}
    rows = []
    in_table = False
    for line in lines:
        if line.startswith("| ") and not line.startswith("| source"):
            cells = [c.strip() for c in line.strip("|").split("|")]
            if len(cells) == 4:
                rows.append({"source": cells[0], "state": cells[1],
                             "destination": cells[2], "note": cells[3]})
                in_table = True
            continue
        if not in_table:
            key, sep, value = line.partition(":")
            if sep and not line.startswith("#"):
                header.setdefault(key.strip(), value.strip())
    return header, rows


def _write_journal(path, header, rows):
    lines = ["# Track-work migration journal",
             "",
             "created: %(created)s" % header,
             "source: %(source)s" % header,
             "source_revision: %(source_revision)s" % header,
             "destination: %(destination)s" % header,
             "status: %(status)s" % header,
             "",
             "## Rows",
             "",
             "| source | state | destination | note |",
             "|----|-------|-------------|------|"]
    for row in rows:
        lines.append("| %s | %s | %s | %s |" % (
            row["source"], row["state"], row.get("destination", ""),
            row.get("note", "").replace("|", "\\|")))
    tmp = path + ".tmp"
    with open(tmp, "w", encoding="utf-8") as f:
        f.write("\n".join(lines) + "\n")
    os.replace(tmp, path)


def _commit_path(root, rel_path, message):
    rc, _ = _git(["add", "--", rel_path], cwd=root)
    if rc != 0:
        raise TwError("blocked", "journal write failed: git add %s" % rel_path)
    rc, out = _git(["commit", "-m", message, "--", rel_path], cwd=root)
    if rc != 0:
        raise TwError("blocked", "journal commit failed: %s" % out)


def _migrate_source_items_file(ctx, ident):
    """Open file-backend items: (id, title, status, labels, body)."""
    out = _run_issue(ident, ["list", "--status", "open"])
    items = []
    for line in out.splitlines():
        if not line:
            continue
        parts = line.split("\t", 2)
        if len(parts) != 3:
            continue
        item = _show_item(ident, parts[0])
        items.append({"id": parts[0], "title": parts[2], "status": parts[1],
                      "labels": item.get("labels", []), "body": item.get("_body", "")})
    return items


def _migrate_source_items_github(ctx, ident):
    """Open GitHub items with bodies: (number, title, status, labels, body)."""
    repo = ident["repo"]
    data = _gh_json(ctx, "issue list",
                    ["issue", "list", "-R", repo, "--state", "open", "--limit", "200",
                     "--json", "number,title,state,labels,body"])
    items = []
    for issue in data:
        items.append({"id": issue.get("number"), "title": issue.get("title", ""),
                      "status": _derive_gh_status(issue.get("state"),
                                                  _gh_label_names(issue)),
                      "labels": _gh_label_names(issue),
                      "body": issue.get("body", "") or ""})
    return items


def _migrate_dest_search_file(ctx, ident, marker):
    """Existing destination item already carrying the marker, else None."""
    out = _run_issue(ident, ["list"])
    for line in out.splitlines():
        if not line:
            continue
        item_id = line.split("\t", 2)[0]
        if marker in _show_item(ident, item_id).get("_body", ""):
            return item_id
    return None


def _migrate_dest_search_github(ctx, repo, marker):
    data = _gh_json(ctx, "issue list",
                    ["issue", "list", "-R", repo, "--state", "all", "--limit", "200",
                     "--json", "number,title,body"])
    for issue in data:
        if marker in (issue.get("body") or ""):
            return issue.get("number")
    return None


def _migrate_create_file(ctx, ident, item, marker, cfg):
    """Create one destination file item; returns (dest_id, skipped_labels)."""
    labels = [l for l in item["labels"]
              if not l.startswith("status:") and not l.startswith("wontfix")]
    keep = []
    skipped = []
    for label in labels:
        try:
            _validate_file_labels([label] + keep, cfg)
        except TwError:
            skipped.append(label)
            continue
        keep.append(label)
    type_ = next((l.partition(":")[2] for l in keep if l.startswith("type:")), "bug")
    priority = next((l.partition(":")[2] for l in keep if l.startswith("priority:")), "p2")
    extra = [l for l in keep if not l.startswith("type:") and not l.startswith("priority:")]
    red = cfg.get("redaction") or {}
    body, _ = _redact("%s\n%s\n" % (item["body"], marker), red, ident["root"])
    title, _ = _redact(item["title"], red, ident["root"])
    body_path = _stage_body(body)
    try:
        out = _run_issue(ident, ["new", title, "--type", type_, "--priority", priority,
                                 "--label", ",".join(extra) if extra else "",
                                 "--body-file", body_path])
    finally:
        try:
            os.unlink(body_path)
        except OSError:
            pass
    m = re.search(r"ISSUE-[0-9]+", out)
    if not m:
        raise TwError("conflict", "engine output did not name the migrated item: %r" % out.strip())
    return m.group(0), skipped


def _migrate_create_github(ctx, root, repo, item, marker, cfg, repo_labels):
    """Create one destination GitHub issue; returns (number, skipped_labels)."""
    wanted = [l for l in item["labels"]
              if not l.startswith("status:") and l in repo_labels]
    skipped = [l for l in item["labels"]
               if not l.startswith("status:") and l not in repo_labels]
    red = cfg.get("redaction") or {}
    body, _ = _redact("%s\n%s\n" % (item["body"], marker), red, root)
    title, _ = _redact(item["title"], red, root)
    body_path = _stage_body(body)
    try:
        argv = ["issue", "create", "-R", repo, "--title", title,
                "--body-file", body_path]
        for label in wanted:
            argv += ["--label", label]
        rc, out, err = _gh(ctx, argv)
    finally:
        try:
            os.unlink(body_path)
        except OSError:
            pass
    if rc != 0:
        _gh_fail(ctx, "issue create", rc, out + err)
    url_lines = [l.strip() for l in out.strip().splitlines() if l.strip()]
    m = re.search(r"/issues/([0-9]+)$", url_lines[-1]) if url_lines else None
    if not m:
        raise TwError("conflict", "gh issue create did not return an issue url: %r" % out.strip())
    return int(m.group(1)), skipped


def _migrate_verify_file(ctx, ident, dest_id, item, marker):
    got = _show_item(ident, dest_id)
    return marker in got.get("_body", "") and got.get("title") == item["title"]


def _migrate_verify_github(ctx, repo, dest_id, item, marker):
    data = _gh_json(ctx, "issue view",
                    ["issue", "view", str(dest_id), "-R", repo, "--json", "title,body"])
    return marker in (data.get("body") or "") and data.get("title") == item["title"]


def cmd_migrate(ctx):
    dest = None
    status_only = False
    retire = False
    i = 0
    while i < len(ctx.args):
        a = ctx.args[i]
        if a == "--status":
            status_only = True
            i += 1
        elif a == "--retire-source":
            retire = True
            i += 1
        elif a == "--to":
            if i + 1 >= len(ctx.args):
                raise UsageError("--to requires a value (github|file)")
            dest = ctx.args[i + 1]
            i += 2
        else:
            raise UsageError("unknown argument for migrate: %s" % a)
    ident = _resolve_identity(ctx)
    source = ident["backend"]

    if status_only:
        files = _journal_files(ident["root"])
        if not files:
            return {"backend": source, "migrate": {"journal": None, "rows": [],
                                                   "status": "none"}}
        path = os.path.join(ident["root"], _JOURNAL_DIR, files[-1])
        header, rows = _parse_journal(path)
        return {"backend": source,
                "migrate": {"journal": os.path.join(_JOURNAL_DIR, files[-1]),
                            "rows": rows, "status": header.get("status", "unknown")}}

    if dest not in ("github", "file"):
        raise UsageError("migrate requires --to github|file")
    if dest == source:
        raise UsageError("migrate --to %s: this repository already resolves to %s"
                         % (dest, dest))
    if not ctx.noninteractive:
        raise TwError("blocked",
                      "migration requires caller-collected confirmation — preflight "
                      "and rerun with --noninteractive (S-019); no journal written")
    cfg = _read_config(ident["root"])

    # Destination identity + capability for the github side of either direction.
    dest_repo = None
    repo_labels = None
    if dest == "github":
        dest_repo = cfg.get("github_repo", "")
        if not dest_repo or not _GITHUB_OWNER_REPO.match(dest_repo):
            raise UsageError("migrate --to github requires github.repo (owner/repo) "
                             "in .agents/track-work.config.md")
        cap = _probe_capability(ctx, dest_repo)
        if not cap["ok"]:
            _capability_stop(ctx, cap)
        repo_labels = _gh_labels(ctx, dest_repo)
    if source == "github":
        cap = _probe_capability(ctx, ident["repo"])
        if not cap["ok"]:
            _capability_stop(ctx, cap)

    # Find a resumable journal for this direction, else create (and commit) one
    # before any mutation (S-014).
    journal_rel = None
    rows = None
    header = None
    for name in reversed(_journal_files(ident["root"])):
        path = os.path.join(ident["root"], _JOURNAL_DIR, name)
        h, r = _parse_journal(path)
        if h.get("source") == source and h.get("destination") == dest \
                and h.get("status") != "complete":
            journal_rel = os.path.join(_JOURNAL_DIR, name)
            header, rows = h, r
            break
    source_items = None
    if rows is None:
        if source == "github":
            source_items = _migrate_source_items_github(ctx, ident)
            revision = "github:%s (open issues: %d)" % (ident["repo"], len(source_items))
        else:
            source_items = _migrate_source_items_file(ctx, ident)
            rc, sha = _git(["rev-parse", "HEAD"], cwd=ident["root"])
            revision = "file@%s" % (sha if rc == 0 else "unknown")
        import datetime
        stamp = datetime.datetime.now(datetime.timezone.utc).strftime("%Y%m%dT%H%M%SZ")
        journal_rel = os.path.join(_JOURNAL_DIR, "%s.md" % stamp)
        header = {"created": stamp, "source": source, "source_revision": revision,
                  "destination": dest, "status": "in-progress"}
        rows = [{"source": it["id"], "state": "pending", "destination": "",
                 "note": "src-status: %s" % it["status"]} for it in source_items]
        os.makedirs(os.path.join(ident["root"], _JOURNAL_DIR), exist_ok=True)
        _write_journal(os.path.join(ident["root"], journal_rel), header, rows)
        _commit_path(ident["root"], journal_rel,
                     "track-work: migration journal %s (%s -> %s)" % (stamp, source, dest))

    if retire:
        if not rows or any(r["state"] != "verified" for r in rows):
            raise TwError("blocked",
                          "source retirement requires every journal row verified; "
                          "current states: %s" % ", ".join(sorted(set(r["state"] for r in rows)) or ["none"]))
        for row in rows:
            if source == "github":
                rc, out, err = _gh(ctx, ["issue", "close", str(row["source"]), "-R",
                                         ident["repo"], "--comment",
                                         "Migrated-to: %s ledger (%s)" % (dest, row.get("destination", ""))])
                if rc != 0:
                    _gh_fail(ctx, "issue close (retire)", rc, out + err)
            else:
                _run_issue(ident, ["status", row["source"], "closed"])
        header["status"] = "complete"
        _write_journal(os.path.join(ident["root"], journal_rel), header, rows)
        _commit_path(ident["root"], journal_rel, "track-work: source retired (%s -> %s)" % (source, dest))
        return {"backend": source, "migrate": {"journal": journal_rel, "rows": rows,
                                               "retired": True}}

    if source_items is None:  # resuming — re-read the source for pending rows
        source_items = (_migrate_source_items_github(ctx, ident) if source == "github"
                        else _migrate_source_items_file(ctx, ident))
    by_id = {it["id"]: it for it in source_items}

    for row in rows:
        if row["state"] == "verified":
            continue  # S-040: already-verified rows are skipped, never re-created
        item = by_id.get(row["source"])
        if item is None:
            row["state"] = "verified"  # source item no longer open: nothing to move
            row["note"] += "; source-no-longer-open"
            _write_journal(os.path.join(ident["root"], journal_rel), header, rows)
            continue
        marker = _marker(source, item["id"])
        if dest == "github":
            existing = _migrate_dest_search_github(ctx, dest_repo, marker)
            if existing is not None:
                row["state"], row["destination"] = "created", str(existing)
            elif row["state"] == "pending":
                number, skipped = _migrate_create_github(ctx, ident["root"], dest_repo,
                                                         item, marker, cfg, repo_labels)
                row["state"], row["destination"] = "created", str(number)
                if skipped:
                    row["note"] += "; skipped-labels: %s" % ",".join(skipped)
            # a 'created' row the marker search cannot find is re-CHECKED only —
            # never re-created (S-040); verification below fails loudly if stale.
            if _migrate_verify_github(ctx, dest_repo, int(row["destination"]), item, marker):
                row["state"] = "verified"
        else:
            existing = _migrate_dest_search_file(ctx, ident, marker)
            if existing is not None:
                row["state"], row["destination"] = "created", existing
            elif row["state"] == "pending":
                dest_id, skipped = _migrate_create_file(ctx, ident, item, marker, cfg)
                row["state"], row["destination"] = "created", dest_id
                if skipped:
                    row["note"] += "; skipped-labels: %s" % ",".join(skipped)
            if _migrate_verify_file(ctx, ident, row["destination"], item, marker):
                row["state"] = "verified"
        _write_journal(os.path.join(ident["root"], journal_rel), header, rows)

    all_verified = all(r["state"] == "verified" for r in rows)
    if all_verified:
        header["status"] = "verified"
        _write_journal(os.path.join(ident["root"], journal_rel), header, rows)
        _commit_path(ident["root"], journal_rel,
                     "track-work: migration verified (%s -> %s)" % (source, dest))
    return {"backend": source, "migrate": {"journal": journal_rel, "rows": rows,
                                           "retired": False}}


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
