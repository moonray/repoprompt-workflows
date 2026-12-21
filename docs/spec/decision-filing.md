# Spec: decision-filing SessionEnd hook (keryx#49) — revision 3

## Context

Finding #9 of the 2026-10-07 chat-mining audit; design **ratified 2026-12-20** (keryx#49 comment, option (a)): file session-ending decision requests as `type:decision` issues — pins: only repos with a track-work config; SessionEnd-type events only; durable local fallback on filing failure; dedup by session+ask signature; zero new reading systems. Implementation homes in repoprompt-workflows; keryx#49 tracks the outcome.

Rev 3 pins what E2's blocked readiness exposed, grounded in **observed transcript ground truth** (recorded verbatim in `docs/progress/backlog-49-loop.md`, E2 §Task-1-extension): answers to `ask_user` arrive inside `tool_use_id`-matched `tool_result` entries (type `user`); assistant entries are single-block (one content block per JSONL entry, 868:0 observed); `timed_out` occurs in practice; ask input carries `questions[].{header,id,options,question}`.

## Mission

When a session ends carrying an unanswered decision request, a `type:decision` tracking item is filed (or durably recorded) instead of dying with the transcript — zero noise on normal endings.

## Transcript model (binding for all scenarios)

Claude-Code-compatible JSONL, one object per line, tolerant parsing (unparseable lines skipped). Entries carry `type` (`user`|`assistant`|`system`|`summary`|…) and `message.content` as an array of blocks (`text` / `tool_use` / `tool_result`). An **ask tool_use** is one named `mcp__RepoPromptCE__ask_user`, `ask_user`, or `AskUserQuestion`. An **ask answer** is a `tool_result` block whose `tool_use_id` matches an ask tool_use, carrying a successful payload — not `timed_out:true`, not `is_error:true`, and its parsed answer JSON not `skipped:true` (a conscious skip resolves the ask). A **human text turn** is a user-type entry with a non-empty human-authored text block, excluding `isMeta:true`, command/local-command wrappers, `/command` echoes, and `tool_result`-only entries **whose tool_use_id does not match an ask**.

## Scenarios

### S-001 — unanswered ask at SessionEnd in a tracked repo files exactly one decision item (shape A)
- **Given** a repo whose root carries a track-work config (`.agents/track-work.config.md` or a `track-work` block in `AGENTS.md`/`CLAUDE.md`)
- **And** a transcript containing at least one ask tool_use with **no successful answer anywhere later in the file** — including the case whose only matching tool_result is `timed_out:true` or `is_error:true`, and the case where later human text turns never answer it
- **When** the SessionEnd hook runs with that `transcript_path` and cwd (any `reason`)
- **Then** the track-work CLI is invoked exactly once: `tw create --title <t> --type decision --priority p3 --body-file <tmp> --noninteractive`
- Where the ask text = the tool_use input's `questions[].question` strings joined with " · " (fallback if `questions` is absent: stable sorted-keys JSON of the input, first 200 chars); `<t>` = the **chronologically earliest** unanswered ask's first question, truncated to 80 chars; additional unanswered asks are listed in the body
- And the body carries a Source line with session id, signature, repo, transcript path
- And the signature is recorded in state **before** invocation (write-ahead, flock-serialized); success (single JSON envelope, `ok:true`) records the item ref
- And `scripts/install.sh --dry-run` lists the SessionEnd registration as an idempotent merge entry
- And the hook exits 0

### S-002 — answered, skipped, or absent decision requests stay silent
- **Given** every ask tool_use in the transcript has a successful matching answer (including `skipped:true` skips), and the final assistant text is not a shape-B decision ask
- **When** the hook runs
- **Then** nothing is filed, stdout empty, exit 0

### S-003 — untracked repos stay silent
- **Given** cwd is a repo with no track-work config (or not a git repo)
- **When** the hook runs (any transcript)
- **Then** no CLI invocation, no filing, no recording, exit 0 silent

### S-004 — filing failure leaves one durable local record and fails open
- **Given** an unanswered ask in a tracked repo, and the CLI exiting non-zero, emitting no single-JSON envelope, or exceeding the 20-second timeout
- **When** the hook runs
- **Then** exactly one record (title, session id, signature, repo, timestamp, failure class) is appended to `<repo>/.agents/decisions-pending.log`; no exception escapes; exit 0
- No automatic retry of fallback records (each new session+ask is a new signature; write-ahead means an ambiguous/timed-out invocation is never re-invoked)

### S-005 — dedup: any recorded signature files nothing
- **Given** the signature (sha256 of session id + normalized ask text: whitespace-collapsed, case-folded) already in state with status `pending`, `filed`, **or** `failed`, or already a line in the fallback log
- **When** the hook runs again with the same signature
- **Then** no second CLI invocation, no second fallback line, exit 0
- State: `$DECISION_FILING_STATE` env override else `~/.local/state/decision-filing/state.json`; flock sidecar (ci-push-gate precedent); env override is the test seam

### S-006 — shape B: text decision asks file; imperative next-step lists do not
- **Given** a transcript with no ask tool_use, whose **final assistant text** (assistant entries after the last human text turn or successful ask answer, concatenated) is either (a) a genuine decision ask or (b) an imperative summary
- **When** the hook runs
- **Then** (a) files exactly one item when the text contains **all of**: ≥2 consecutive lettered/numbered option lines, a recommendation marker (case-insensitive `recommend*`, `suggested`, `prefer`) within two lines of the option block, and decision context (a `?` before the option block, or a decision verb: `decide|decision|choose|pick|option`)
- And (b) — an imperative list whose only recommendation language is a "Recommended next steps:"-style header over action bullets — files nothing (the decision-context requirement fails)

## Proposed Surface

- `.agents/hooks/decision-filing.py` (new) — stdin SessionEnd payload; fails open everywhere; silent on quiet paths; CLI resolution: `$DECISION_FILING_TW` → `~/.claude/skills/track-work/scripts/tw.py` → `~/.agents/skills/track-work/scripts/tw.py` (first existing; none → fallback record + exit 0).
- `.agents/hooks/decision-filing.test.mjs` (new) — family test layer, real child processes.
- `scripts/install.sh` — one SessionEnd registration entry (net-new; none exist today).
- `.agents/hooks/README.md` — Scripts-table row + runtime-support note (per-runtime SessionEnd availability; also documents that the fallback log's gitignore status is repo-owner policy — this change adds no ignore rules).
- `docs/spec/decision-filing.md` (this spec) and `docs/spec/decision-filing.conformance.md` (closeout matrix).

## Non-goals

No auto-resolution of filed decisions; no new reading systems; no retrospective mining or fuzzy detection; no fallback-log retry loop; no gitignore changes.

## Open Questions

None — ratified 2026-12-20; grammar, schema, resolution, ordering, CLI surface, timeout, and precision guards pinned above (exact regexes live in the plan).
