# Spec: decision-filing SessionEnd hook (keryx#49) — revision 4

## Context

Finding #9 of the 2026-10-07 chat-mining audit; design **ratified 2026-12-20** (keryx#49 comment, option (a)): file session-ending decision requests as `type:decision` issues — pins: only repos with a track-work config; SessionEnd-type events only; durable local fallback on filing failure; dedup by session+ask signature; zero new reading systems. Implementation homes in repoprompt-workflows; keryx#49 tracks the outcome.

Rev 3 pinned the observed-schema facts (answers ride in `tool_use_id`-matched `tool_result` entries; assistant entries are single-block, 868:0 observed). Rev 4 resolves what E3's blocked readiness exposed and what the r4 authorship review verified against source: payload field locations (`is_error` is a structural tool_result block field; `timed_out`/`skipped`/`answers` are top-level keys of the JSON payload parsed from the tool_result text after stripping one optional ```json fence; unparseable payloads occur in practice; string `message.content` occurs in practice); one unified ask-resolution predicate (fixing the skipped contradiction); the shape-B filing projection and segmentation (any tool_result closes the segment); a shape-B grammar with word boundaries, balanced labels, and a pinned marker side; the overseer's rung-3 decision that any later human text turn resolves an ask (zero-noise; under-filing an abandoned ask accepted); the repo gate narrowed to the config file the CLI itself reads; the sole-anchor projection for multi-ask sessions; the atomic signature claim; and the completed CLI success predicate.

## Mission

When a session ends carrying an unanswered decision request, a `type:decision` tracking item is filed (or durably recorded) instead of dying with the transcript — zero noise on normal endings.

## Transcript model (binding for all scenarios)

Claude-Code-compatible JSONL, one object per line, tolerant parsing (unparseable lines skipped). Entries carry `type` (`user`|`assistant`|`system`|`summary`|…) and `message.content` — an array of blocks (`text` / `tool_use` / `tool_result`) or a plain string, which counts as one text block (observed in practice). Position = line order. An **ask tool_use** is one named `mcp__RepoPromptCE__ask_user`, `ask_user`, or `AskUserQuestion`.

An ask tool_use is **resolved** iff either holds:

- **Result-resolved** — a `tool_result` block whose `tool_use_id` matches the ask appears at a later position, the block is structurally not `is_error:true`, and its **payload** — the JSON object parsed from the tool_result's text (string content, or its text blocks concatenated with `""`), after stripping surrounding whitespace and one optional ```json or ``` fence — is not `timed_out:true` and carries non-empty `answers` or `skipped:true`. A matched, non-error payload that fails to parse into a JSON object counts as resolved.
- **Human-resolved** (rung 3, recorded 2026-12-21) — a human text turn appears at a later position. Any human text resolves the ask, related or not; under-filing an abandoned ask is accepted (zero-noise mission).

An ask that is not resolved is **unanswered**. A **human text turn** is a user-type entry with at least one non-empty **human-authored text block**: entry-level `isMeta:true` or `isCompactSummary:true` excludes the entry, and a text block that is a bare command echo — stripped content matching `^/[A-Za-z0-9:_-]+$`, no prose — is not human-authored (a slash-prefixed answer with prose, e.g. `/tmp is fine`, is human-authored).

The **final assistant text** is the text blocks of all assistant entries positioned after the latest boundary event — a human text turn, or a user-type entry carrying any `tool_result` block (none → all assistant entries) — joined with `\n` (assistant entries are single-block in practice; the join rule is pinned). Any tool_result closes the segment, so the final assistant text is the session's closing reply, not the whole agentic turn.

## Scenarios

### S-001 — unanswered ask at SessionEnd in a tracked repo files exactly one decision item (shape A)
- **Given** cwd's git repo root (per `git rev-parse --show-toplevel`) carries `.agents/track-work.config.md` — the only tracked-repo signal the CLI itself recognizes
- **And** a transcript containing at least one ask tool_use that is unanswered per the model — including the case whose only matching tool_result carries `timed_out:true` (or `is_error:true`, or a parseable payload with neither answers nor skip) with no later human text turn
- **When** the SessionEnd hook runs with that `transcript_path` and cwd (any `reason`)
- **Then** the track-work CLI is invoked exactly once: `tw create --title <t> --type decision --priority p3 --body-file <tmp> --noninteractive`, with the subprocess cwd set to the gated repo root (the CLI resolves the repo from its own cwd)
- The ask text of an ask = its tool_use input's `questions[].question` strings joined with " · " (fallback if `questions` is absent or empty: stable sorted-keys JSON of the input, first 200 chars)
- The **chronologically earliest** unanswered ask is the **sole anchor**: `<t>` = the anchor's first question truncated to 80 chars (or, on the fallback path, the first 80 chars of the anchor's fallback ask text), and the signature hashes the anchor's ask text; additional unanswered asks are listed in the body only — a later ask added to an already-filed session is not refiled
- And the body carries a Source line with session id, signature, repo, transcript path
- And the signature — sha256 of session id + normalized ask text (whitespace-collapsed, case-folded) — is claimed in state **before** invocation: under one lock acquisition, the dedup check (state rows + fallback-log lines) and the `pending` record happen atomically (write-ahead, flock-serialized); only the claim-holder invokes
- And success — exit 0 and exactly one JSON envelope with `ok:true` and a usable `item.id` — records the item ref; every other CLI outcome routes to S-004's failure path
- And registering the hook via `scripts/install.sh` into a clean settings fixture adds the SessionEnd entry exactly once — a second registration run adds no duplicate (idempotent merge)
- And the hook exits 0

### S-002 — resolved or absent decision requests stay silent
- **Given** every ask tool_use in the transcript is resolved — by a matching tool_result (non-empty answers, a `skipped:true` skip, or an unparseable non-error payload), or by any later human text turn (e.g. a timed-out ask the human then answered in plain text) — and the final assistant text is not a shape-B decision ask
- **When** the hook runs
- **Then** nothing is filed, stdout empty, exit 0

### S-003 — untracked repos stay silent
- **Given** cwd is not a git repo, or its repo root lacks `.agents/track-work.config.md`
- **When** the hook runs (any transcript)
- **Then** no CLI invocation, no state write, no fallback record, exit 0 silent

### S-004 — filing failure leaves one durable local record and fails open
- **Given** an unanswered ask in a tracked repo, and the CLI exiting non-zero, failing to emit exactly one JSON envelope with `ok:true` and a usable `item.id` (wrong envelope, `ok:false`, or missing item ref), exceeding the 20-second timeout, or no CLI existing in the resolution chain
- **When** the hook runs
- **Then** exactly one record (title, session id, signature, repo, timestamp, failure class) is appended to `<repo>/.agents/decisions-pending.log` — failure class is one of the enumerated failure modes (`nonzero_exit`, `no_envelope`, `not_ok`, `no_item_ref`, `timeout`, `no_cli`, `state_error`); no exception escapes; exit 0
- No automatic retry of fallback records (each new session+ask is a new signature; write-ahead means an ambiguous/timed-out invocation is never re-invoked). A failed or unreadable/corrupt state file produces a `state_error` fallback record under the claim lock, no invocation, and never overwrites the corrupt file; a failed terminal state write after invocation preserves the `pending` claim and never re-invokes (on a successful CLI outcome no further record is needed — the lingering `pending` row keeps dedup correct)

### S-005 — dedup: any recorded signature files nothing
- **Given** the signature already in state with status `pending`, `filed`, **or** `failed`, or already a line in the fallback log
- **When** the hook runs again with the same signature — including concurrently, two hook processes racing on one transcript
- **Then** no second CLI invocation, no second fallback line, exit 0 (exactly one claim-holder under the atomic claim)
- State: `$DECISION_FILING_STATE` env override else `~/.local/state/decision-filing/state.json`; flock sidecar (ci-push-gate precedent); env override is the test seam

### S-006 — shape B: text decision asks file; imperative next-step lists do not
- **Given** no unanswered shape-A ask exists, and the **final assistant text** (per the model's segmentation) is either (a) a genuine decision ask or (b) an imperative action list
- **When** the hook runs
- **Then** (a) files exactly one item with shape A's full discipline — ask text = the final assistant text itself; title = its first non-empty line, truncated to 80 chars; signature = the same sha256 formula over that text; Source line, atomic claim, state, dedup, argv, and timeout identical — when any **maximal** option run in the text satisfies **all of**:
  - ≥2 option lines carrying lettered/numbered labels — a single letter or one-or-more digits with a `.` or `)` delimiter, or a parenthesized single letter or digit-run (`(A)`, `(1)`, `(10)`); any of these optionally wrapped in balanced `**` (forms include `1.`, `1)`, `A.`, `A)`, `(A)`, `**A.**`, `**1.**`; case-insensitive); maximal = not extendable by a further option line, with no non-blank non-option line between the run's first and last line
  - a recommendation marker — word-bounded, case-insensitive `recommend`/`recommended`/`recommends`/`recommendation`, `suggested`, `prefer`/`preferred` — inside the run's lines or within two physical lines (blanks counted) after the run's last line (never before it)
  - decision context: a `?` anywhere before the run's first line, or a word-bounded case-insensitive decision verb (`decide`, `decision`, `choose`, `pick`, `option`; plural allowed) anywhere in the text
- And (b) — an imperative list whose only recommendation language is a "Recommended next steps:"-style header over action bullets — files nothing, whether written as one line or as a header followed by numbered action lines: the marker precedes the run, and the text carries no `?` and no word-bounded decision verb (`optional` is not the word `option`)
- Exact regexes and flag states live in the plan

## Proposed Surface

- `.agents/hooks/decision-filing.py` (new) — stdin SessionEnd payload; fails open everywhere; silent on quiet paths; tracked-repo gate = `.agents/track-work.config.md` at the cwd's `git rev-parse --show-toplevel` root; CLI resolution: `$DECISION_FILING_TW` → `~/.claude/skills/track-work/scripts/tw.py` → `~/.agents/skills/track-work/scripts/tw.py` (first existing; none → fallback record + exit 0).
- `.agents/hooks/decision-filing.test.mjs` (new) — family test layer, real child processes.
- `scripts/install.sh` — one SessionEnd registration entry (net-new; none exist today; the regs structure is event-keyed, so no installer code change).
- `.agents/hooks/README.md` — Scripts-table row + runtime-support note (per-runtime SessionEnd availability; also documents that the fallback log's gitignore status is repo-owner policy) + the manual-block `settings.json` entry for the SessionEnd registration (family wiring rule: a new hook requires both the install.sh registration and the README manual-block entry).
- `docs/spec/decision-filing.md` (this spec) and `docs/spec/decision-filing.conformance.md` (closeout matrix).

## Non-goals

No auto-resolution of filed decisions; no new reading systems; no retrospective mining or fuzzy detection; no fallback-log retry loop; no gitignore changes.

## Open Questions

None — ratified 2026-12-20; rung-3 resolution rule recorded 2026-12-21; grammar, schema, resolution predicate, projection, ordering, CLI surface, timeout, repo gate, and precision guards pinned (exact regexes live in the plan).
