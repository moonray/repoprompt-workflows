# Plan: decision-filing (keryx#49) — revision 2

Base: `backlog/49-decision-filing-hook` (E1 checkpoint `a4aa43a`; this r2 commit is the new contract commit). Spec: `docs/spec/decision-filing.md` (r2). E1's T1 evidence in `docs/progress/backlog-49-loop.md` remains valid (read-only facts).

## Tasks (ordered)

1. **Re-verify E1 evidence** (cheap): confirm the tw CLI surface lines and ci-push-gate state pattern still read as recorded; confirm branch/HEAD. No re-study needed.
2. **Implement `decision-filing.py`** per spec r2: payload parse (`session_id`, `transcript_path`, `cwd`, `reason` — reason not gating); repo gate (track-work config detection, non-repo cwd exits); transcript JSONL tolerant read; final-assistant-turn extraction; shape A (pending `ask_user` tool_use) / shape B (≥2 consecutive option lines + recommendation marker) detection; resolution filter (isMeta / command wrappers / tool_result-only / system / summary excluded); signature = sha256(session_id + normalized ask); dedup check (state + fallback log); **write-ahead** signature to `$DECISION_FILING_STATE` (default `~/.local/state/decision-filing/state.json`, flock sidecar); invoke `$DECISION_FILING_TW` (default `~/.claude/skills/track-work/scripts/tw.py`) as `python3 <tw> create --title <t> --type decision --priority p3 --body-file <tmp> --noninteractive` with a 20s timeout; success = single JSON envelope with `ok:true` → record item ref; any failure/timeout/missing-CLI → append one JSON line to `<repo>/.agents/decisions-pending.log`; whole main fails-open (any exception → exit 0, no stdout on quiet paths).
3. **Tests (`decision-filing.test.mjs`)** — the five scenarios with fabricated transcripts (the pinned JSONL shape) and temp repos (tracked + untracked), fake `tw` via `$DECISION_FILING_TW` capturing invocations (0/1 calls, exact args), fake state dir via `$DECISION_FILING_STATE`, real fallback-log assertions, stdout-emptiness and exit-code asserts. Name the defect each test catches.
4. **Wire-up**: install.sh `regs` SessionEnd entry (idempotent, follows the existing merge); README Scripts-table row + runtime-support note (Codex/opencode SessionEnd availability documented honestly; the note's home is README per family precedent).
5. **Verify**: `node --test .agents/hooks/decision-filing.test.mjs`; `node --test .agents/hooks/*.test.mjs` (full hooks suite green); `scripts/install.sh --dry-run` shows the new registration; **test-quality skill invocation after the last test edit** (mandatory gate); record all outputs verbatim in the progress doc.

## Risks / rollback

Over-filing → two-shape conservative detection + S-002 exclusions; crashed hook trapping session end → fails open; double-filing on ambiguous CLI outcome → write-ahead + no-retry. Branch-local commits; revert per concern.

First safe task: 1 (reads only).
