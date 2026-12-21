# Spec: decision-filing SessionEnd hook (keryx#49)

## Context

Finding #9 of the 2026-10-07 chat-mining audit: sessions that end on an unanswered decision request lose the pending work — it dies with the transcript. Design **ratified by the operator 2026-12-20** (keryx#49 comment): option (a) file-as-issue on session end, with scope pins — **only repos with a track-work config; SessionEnd-type events only; durable local fallback record on filing failure; dedup by session+ask signature; zero new reading systems** (the daily briefing's existing issue sweep surfaces the filed items). Implementation homes in repoprompt-workflows per the repo-placement rule (generic agent machinery); keryx#49 tracks the outcome.

## Mission

When a session ends carrying an unanswered decision request, a `type:decision` tracking item is filed (or durably recorded for later filing) instead of dying with the transcript — with zero noise added to normal session endings.

## Scenarios

### S-001 — unanswered decision request at SessionEnd in a tracked repo files exactly one decision item
- **Given** a repo whose root carries a track-work config (`.agents/track-work.config.md` or a track-work block in `AGENTS.md`/`CLAUDE.md`)
- **And** a session transcript whose final assistant turn carries an unanswered decision request — either a pending `ask_user` tool call with no later user/tool-result turn, or a message containing at least two enumerated options plus a recommendation marker — with no subsequent resolution
- **When** the SessionEnd hook runs with that transcript and that repo as cwd
- **Then** exactly one item is created through the repo's track-work CLI (`--type decision --priority p3`, noninteractive)
- And its body carries a Source line with the session id and the ask signature
- And `scripts/install.sh --dry-run` lists the SessionEnd registration for this hook as an idempotent merge entry
- And the hook exits 0

### S-002 — answered or absent decision requests stay silent
- **Given** a transcript with no decision request in the final assistant turn, or one that a later user turn answered
- **When** the hook runs
- **Then** nothing is filed, stdout is empty, exit 0

### S-003 — untracked repos stay silent
- **Given** cwd is a repo with no track-work config
- **When** the hook runs (any transcript)
- **Then** no CLI invocation occurs, nothing is filed, exit 0 silent

### S-004 — filing failure leaves a durable local record and fails open
- **Given** a decision request detected in a tracked repo, and the track-work CLI exiting non-zero
- **When** the hook runs
- **Then** the record (title, source session id, signature, timestamp) is appended to a durable local fallback log in the repo (`.agents/decisions-pending.log`)
- And the hook still exits 0 — no exception escapes

### S-005 — dedup: a repeated run with the same session+ask files nothing
- **Given** this session+ask signature was already filed (or already recorded in the fallback log)
- **When** the hook runs again with the same signature
- **Then** no second item is created and no second fallback line is appended, exit 0

## Proposed Surface

- `.agents/hooks/decision-filing.py` (new) — reads the SessionEnd JSON payload on stdin (session id, transcript path, cwd); fails open on every internal error; emits no output on the quiet paths.
- `.agents/hooks/decision-filing.test.mjs` (new) — payload/transcript → behavior contract via real child processes (the hook family's test layer).
- `scripts/install.sh` — one SessionEnd registration entry in the existing registration pattern; per-runtime availability documented (a runtime without the event is documented, never silently dropped).
- `.agents/hooks/README.md` — one row in the Scripts table.
- `docs/spec/decision-filing.md` — this spec (the hook-without-spec nudge requires it).

## Non-goals

- No auto-resolution of filed decisions — `type:decision` routes to humans (track-work rule).
- No new reading systems — the existing briefing/issue sweep surfaces filings.
- No retrospective mining — free-form decision asks the detector misses remain chat-mining's domain; detection is deliberately conservative (structured shapes only, precision over recall).

## Open Questions

None — design ratified 2026-12-20; detection heuristic pinned conservative per Non-goals.
