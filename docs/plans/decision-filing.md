# Plan: decision-filing (keryx#49)

Base: `backlog/49-decision-filing-hook` @ c552eb3. Spec: `docs/spec/decision-filing.md`. Implementation homes in repoprompt-workflows (generic machinery; keryx#49 tracks the outcome).

## Tasks (ordered)

1. **Family study (read-only).** Read `.agents/hooks/doc-freshness-reminder.py`, `test-quality-reminder.py` (state-marker pattern), `ci-push-gate.py` (flock-serialized state), the README runtime-support section, and the install.sh registration block; pull the ratified pins verbatim from keryx#49's 2026-12-20 comment (`gh issue view 49 -R keryxsolutions/keryxsolutions --comments`). Record quotes in the progress doc.
2. **Implement `decision-filing.py`.** Parse the SessionEnd payload (session_id, transcript_path, cwd, reason). Repo gate: track-work config present (`.agents/track-work.config.md`, else a track-work block in AGENTS.md/CLAUDE.md) — else exit 0 silent. Transcript: read JSONL, locate the final assistant turn, detect the two pinned decision-request shapes, confirm no later resolution turn. Signature: sha256 over session_id + normalized ask text; dedup state recorded where the hook family records state (follow ci-push-gate's flock pattern) plus the fallback log as second source (S-005 covers both). Filing: resolve the track-work CLI (env override for tests, then the runtime-discovery location), `create --type decision --priority p3 --noninteractive --body-file` with Source/session/signature. Failure → append to `<repo>/.agents/decisions-pending.log`. Whole main wrapped fails-open (any exception → exit 0).
3. **Tests (`decision-filing.test.mjs`).** The five scenarios with fabricated transcript JSONL files and temp repos (tracked + untracked), a fake track-work CLI on PATH/env capturing invocations — assert exact observable outcomes (invocation count + args, file contents, stdout emptiness, exit codes), per the family's test style.
4. **Wire-up.** install.sh: one SessionEnd registration entry (Claude Code pattern); README Scripts-table row + a runtime-support note documenting Codex/opencode SessionEnd availability honestly. Spec stays `implemented` per family convention.
5. **Verify.** `node --test .agents/hooks/decision-filing.test.mjs`; the full hooks suite (`node --test .agents/hooks/*.test.mjs`); `scripts/install.sh --dry-run` shows the new registration idempotently; record all outputs verbatim in the progress doc.

## Risks / rollback

Over-filing noise → conservative two-shape detection + S-002 silence; a crashed hook trapping session end → fails open everywhere. Single-commit-per-concern revert; branch-local.

First safe task: 1 (pure reads).
