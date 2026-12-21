# Spec: decision-filing SessionEnd hook (keryx#49) — revision 2

## Context

Finding #9 of the 2026-10-07 chat-mining audit: sessions that end on an unanswered decision request lose the pending work. Design **ratified by the operator 2026-12-20** (keryx#49 comment): option (a) file-as-issue on session end — pins: **only repos with a track-work config; SessionEnd-type events only; durable local fallback record on filing failure; dedup by session+ask signature; zero new reading systems**. Implementation homes in repoprompt-workflows (repo-placement rule); keryx#49 tracks the outcome.

Revision 2 pins what E1's blocked readiness exposed (grammar, schema, resolution, dedup/fallback ordering, CLI surface, reason/timeout); E1's T1 evidence: `docs/progress/backlog-49-loop.md`.

## Mission

When a session ends carrying an unanswered decision request, a `type:decision` tracking item is filed (or durably recorded for later pickup) instead of dying with the transcript — with zero noise on normal endings.

## Scenarios

### S-001 — unanswered decision request at SessionEnd in a tracked repo files exactly one decision item
- **Given** a repo whose root carries a track-work config (`.agents/track-work.config.md`, or a `track-work` config block in `AGENTS.md`/`CLAUDE.md`)
- **And** a Claude-Code-compatible transcript (JSONL, one object per line; entries with `type` and a `message` whose `content` is an array of `{type:"text"|"tool_use"|"tool_result"}` blocks) whose **final assistant turn** carries a decision request in one of exactly two shapes:
  - **shape A** — a `tool_use` block named `ask_user` (or `mcp__RepoPromptCE__ask_user`) with **no** later human answer per the resolution rule below; or
  - **shape B** — message text containing **≥2 consecutive option lines** (lines matching `^\s*(?:[-*•]|\d+[.)])\s+\S`) **and** a recommendation marker (case-insensitive `recommend`, `recommended`, `recommendation`, `suggested`, or `prefer`) in the same message
- **And** no entry after that turn resolves it (resolution rule in S-002)
- **When** the SessionEnd hook runs with that `transcript_path` and that repo as `cwd` (any `reason` value — the ask died regardless of why the session ended)
- **Then** the track-work CLI is invoked exactly once: `tw create --title <t> --type decision --priority p3 --body-file <tmp> --noninteractive`, where `<t>` is the ask's first line truncated to 80 chars and the body carries the full ask text plus a Source line with session id, signature, repo, and transcript path
- And the signature is recorded **before** the invocation (write-ahead, flock-serialized)
- And a successful invocation (single JSON envelope, `ok:true`, item url) records the item ref in state
- And `scripts/install.sh --dry-run` lists the SessionEnd registration for this hook as an idempotent merge entry
- And the hook exits 0

### S-002 — answered or absent decision requests stay silent
- **Given** a transcript whose final assistant turn has no decision-request shape, or one where a later entry **answers** it
- **When** the hook runs
- **Then** nothing is filed, stdout is empty, exit 0
- **An answer** is: a `user`-type entry whose `message.content` includes a non-empty human-authored text block — and is **not**: an entry with `isMeta:true`; a local-command/slash-command wrapper (entries carrying `command`/`local_command` fields, or text that is only a `/command` echo); a `tool_result`-only entry; a `system`/`summary` entry.

### S-003 — untracked repos stay silent
- **Given** cwd is a repo with no track-work config (or cwd is not a git repo)
- **When** the hook runs (any transcript)
- **Then** no CLI invocation occurs, nothing is filed or recorded, exit 0 silent

### S-004 — filing failure leaves a durable local record and fails open
- **Given** a decision request detected in a tracked repo, and the CLI exiting non-zero, emitting no single-JSON envelope, or exceeding the 20-second subprocess timeout
- **When** the hook runs
- **Then** one record (title, session id, signature, repo, timestamp, failure class) is appended to `<repo>/.agents/decisions-pending.log`
- And no exception escapes; exit 0
- And there is **no automatic retry** of fallback records — the log is the durable record for human/tooling pickup (each new session+ask is a new signature); write-ahead ordering means a timed-out invocation is never re-invoked (unknown-state calls must not double-file)

### S-005 — dedup: a repeated run with the same session+ask files nothing
- **Given** the signature (sha256 of session id + normalized ask text: whitespace-collapsed, case-folded) already present in state (`filed` or `failed`) or already a line in the fallback log
- **When** the hook runs again with the same signature
- **Then** no second CLI invocation occurs and no second fallback line is appended, exit 0
- State location: `$DECISION_FILING_STATE` env override, else `~/.local/state/decision-filing/state.json` (ci-push-gate precedent; flock sidecar; env override is the test seam)

## Proposed Surface

- `.agents/hooks/decision-filing.py` (new) — stdin SessionEnd payload; fails open on every internal error; silent on quiet paths; CLI resolution via `$DECISION_FILING_TW` env override else the runtime-discovery location, missing CLI → fallback record + exit 0.
- `.agents/hooks/decision-filing.test.mjs` (new) — payload/transcript → behavior contract via real child processes (family test layer).
- `scripts/install.sh` — one SessionEnd registration entry in the existing `regs` pattern (net-new; none exist today).
- `.agents/hooks/README.md` — Scripts-table row **and** the runtime-support note (SessionEnd availability per runtime documented here — README is the family's home for it).
- `docs/spec/decision-filing.md` (this spec) and `docs/spec/decision-filing.conformance.md` (closeout matrix).

## Non-goals

- No auto-resolution of filed decisions (`type:decision` routes to humans).
- No new reading systems — the existing briefing/issue sweep surfaces filings.
- No retrospective mining and no fuzzy detection — free-form asks the two shapes miss remain chat-mining's domain (precision over recall).
- No fallback-log retry loop (S-004).

## Open Questions

None — ratified 2026-12-20; grammar, schema, resolution, ordering, CLI surface, and timeout pinned above.
