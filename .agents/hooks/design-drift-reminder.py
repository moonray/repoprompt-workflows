#!/usr/bin/env python3
"""Claude Code hook: nudge a same-commit design/spec doc check when a
design-bearing commit lands without one.

PostToolUse reminder (fails open — a crashed hook never traps the agent).
Rides the same commit-success surface as oracle-review-reminder (same
failed-tool_response suppression and -C/cd blind-spot guards; the command
classifier is the sibling's, strengthened to command-position matching — see
_COMMIT_RE). A just-succeeded shell `git commit` enumerates the commit's
changed files (git diff-tree, root-commit- and merge-safe); the hook nudges
exactly once per event when

  - a changed path outside docs/ is design-bearing — a render/serve/page/
    component/ui path segment (singular or plural, root-level or nested) or a
    .html/.css/.js web artifact, AND
  - the repo carries a design surface (DESIGN.md or docs/design/), AND
  - the commit touches none of DESIGN.md / docs/design/** / docs/spec/**.

The nudge directs amending the matching design/spec doc in the same commit —
or recording why not; the text states the skip condition. Reminder-altitude by
design (repo AGENTS.md: prefer a reminder over a gate unless the guarantee is
observably enforceable — which doc corresponds to which change is a human
judgment the nudge prompts, not something a hook can decide). Silent on
everything else; never blocks. Fails open on non-git cwd, unreadable git
state, and any internal error.

Spec: docs/spec/generated-artifact-guardrails.md (S-002..S-004).
Source: `.agents/hooks/design-drift-reminder.py` in this repo; symlink it
into your runtime's hooks directory (e.g. `~/.claude/hooks/`).
"""
import json
import os
import re
import subprocess
import sys

# Commit adjacency per oracle-review-reminder, STRENGTHENED to command position
# (final-review F2): the match must start at a command boundary (^ ; | & $(
# backtick) so a quoted literal such as --grep='git commit' or
# echo 'git commit' cannot impersonate a commit. Flag forms as in the sibling:
# short global flags take a separate value token (-C path, -c k=v), long flags
# =value only; the (?![\w-]) suffix keeps commit-tree/commit-graph out;
# --dry-run is a non-writing mode, excluded in _run() (a --dry-run inside a
# commit MESSAGE is a documented sibling-parity residual).
_COMMIT_RE = re.compile(
    r"(?:^|[;|&]\s*|\$\(\s*|`\s*)git\s+(?:(?:(?:-[A-Za-z][\w-]*\s+(?:\"[^\"]*\"|'[^']*'|\S+))|(?:--[\w-]+(?:=\S+)?))\s+)*commit(?![\w-])"
)
# Design-bearing paths: a render/serve/page/component/ui segment (singular or
# plural). Root-level dirs must match — git changed-file paths are repo-relative
# with no leading slash, so (^|/) anchors both `components/x` and `src/ui/x`
# while rejecting lookalikes (foo.ui/, building/, renderer/). Case-sensitive by
# contract (the spec pins these segment spellings; capitalized variants are an
# accepted heuristic miss).
_SEGMENT_RE = re.compile(r"(^|/)(render|serve|page|component|ui)s?/")
_WEBEXT_RE = re.compile(r"\.(html|css|js)$", re.IGNORECASE)
_DOCS_PREFIX_RE = re.compile(r"^docs/")
_DOC_TOUCH_RE = re.compile(r"^DESIGN\.md$|^docs/(design|spec)/")

NUDGE = (
    "DESIGN DRIFT: this commit changes design-bearing files (a render/serve/page/component/ui "
    "path or a web artifact .html/.css/.js) but touches no design/spec doc (DESIGN.md, "
    "docs/design/, docs/spec/). Amend the matching design/spec doc in this commit "
    "(git commit --amend) or record why not in the commit message. Skip with a stated "
    "reason when the change is genuinely design-neutral (mechanical rename, dependency "
    "bump, formatting) — a skipped nudge is a recorded judgment, not a failure. "
    "Reminder only; never blocks."
)


def _norm(path):
    p = path.replace("\\", "/")
    while p.startswith("./"):
        p = p[2:]
    p = re.sub(r"/{2,}", "/", p)
    return p.rstrip("/") or p


def _succeeded(payload):
    """Suppress the nudge for calls the runtime reports as failed; unknown = success."""
    tr = payload.get("tool_response")
    if not isinstance(tr, dict):
        return True
    if tr.get("is_error") is True or tr.get("isError") is True:
        return False
    err = tr.get("error")
    if err is True or (isinstance(err, (str, dict)) and err):
        return False
    if str(tr.get("status", "")).lower() == "error":
        return False
    if tr.get("ok") is False or tr.get("success") is False:
        return False
    return True


def _landed_in_cwd(command):
    """False when the commit provably ran outside payload cwd — enumerating
    cwd's HEAD would then attribute the wrong commit's files. Retarget flags
    are detected INSIDE the matched git segment (final-review F4): a global
    `git -C <path> commit` / `git --git-dir=X commit` landed elsewhere, but a
    `-C` AFTER the commit token (`git commit -C <rev>`) is a message-reuse
    flag on a commit that landed right here and must fire."""
    matched = _COMMIT_RE.search(command)
    if not matched:
        return False
    seg = matched.group(0)
    if re.search(r"\s-C\s", seg) or "--git-dir" in seg or "--work-tree" in seg:
        return False
    head = command[: matched.start()]
    if re.search(
        r"\bcd\s+(?:\"[^\"]*\"|'[^']*'|\S+)\s*(?:&&|&|;)", head
    ):
        return False
    return True


def _git(args, cwd):
    try:
        out = subprocess.run(
            ["git", "-C", cwd or "."] + args,
            capture_output=True, text=True, timeout=5,
        )
        return out.stdout if out.returncode == 0 else None
    except Exception:
        return None


def _changed_files(cwd):
    """The just-landed commit's changed paths. --root covers a repo's first
    commit; -m --first-parent gives merge commits a diff instead of an empty
    set (final-review F3 — a merge completed via `git commit` still gets its
    merged files enumerated); -z yields raw NUL-delimited paths so non-ASCII
    names arrive unquoted (final-review F1 — git's default quoting wrapped
    them in double quotes, defeating the segment anchor and the docs/ prefix).
    None on any failure -> fail open."""
    out = _git(
        ["diff-tree", "--no-commit-id", "--name-only", "-r", "--root",
         "-m", "--first-parent", "-z", "HEAD"],
        cwd,
    )
    if out is None:
        return None
    return [path for path in out.split("\0") if path.strip()]


def _repo_root(cwd):
    out = _git(["rev-parse", "--show-toplevel"], cwd)
    return out.strip() if out else None


def _run():
    try:
        payload = json.load(sys.stdin)
    except Exception:
        return
    if not isinstance(payload, dict):
        return
    if payload.get("hook_event_name") != "PostToolUse":
        return
    ti = payload.get("tool_input")
    command = ti.get("command") if isinstance(ti, dict) else None
    if not isinstance(command, str):
        return
    if str(payload.get("tool_name") or "").lower() not in {"bash", "shell"}:
        return
    if "--dry-run" in command:
        return
    if not _COMMIT_RE.search(command):
        return
    if not _succeeded(payload):
        return
    if not _landed_in_cwd(command):
        return
    files = _changed_files(payload.get("cwd"))
    if not files:
        return
    normed = [_norm(f) for f in files]
    design_bearing = [
        p for p in normed
        if not _DOCS_PREFIX_RE.match(p)
        and (_SEGMENT_RE.search(p) or _WEBEXT_RE.search(p))
    ]
    if not design_bearing:
        return
    if any(_DOC_TOUCH_RE.match(p) for p in normed):
        return
    root = _repo_root(payload.get("cwd"))
    if not root:
        return
    has_surface = os.path.isfile(os.path.join(root, "DESIGN.md")) or os.path.isdir(
        os.path.join(root, "docs", "design")
    )
    if not has_surface:
        return
    print(json.dumps({
        "hookSpecificOutput": {
            "hookEventName": "PostToolUse",
            "additionalContext": NUDGE,
        }
    }))


def main():
    try:
        _run()
    except Exception:
        pass  # fail open — never trap the session
    sys.exit(0)


if __name__ == "__main__":
    main()
