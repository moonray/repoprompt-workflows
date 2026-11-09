---
title: Eval Harness Isolation
issue: 17
status: active
---

# Eval Harness Isolation

## Problem
The vendored skill-creator trigger-eval harness (`.agents/skills/.anthropic-skills-skill-creator/…/scripts/run_eval.py`, `run_loop.py`, vendored base 8e9ef74) silently produces all-zero trigger measurements in this workspace: concurrent probes stage near-identical commands into a shared `.claude/commands/` (resolved by walking up toward `$HOME` when run from the skill dir) so the model often picks a sibling probe's command and the uuid-matching detector records a miss; and thinking-heavy router models can spend the entire per-query timeout emitting `thinking_tokens` with no `tool_use`, after which the timeout fallback `False` is indistinguishable from a genuine no-trigger. Both defects were verified during the 2026-11-05 bot-wall description evals (run record: commit 42802b9): with per-probe isolated roots and `DISABLE_INTERLEAVED_THINKING=1` + `--timeout 150`, the harness discriminates correctly (baseline 7/10 vs candidate 10/10).

## Goals
1. Make trigger-eval measurements reproducible in this workspace without manual patching: isolation and timeout-labeling carried in rpw-owned code.
2. Keep the vendored anthropic tree pristine (externally managed; upgrades replace it wholesale).
3. Separate "timeout" from "no-trigger" in every measurement and summary the harness emits.
4. Prove discrimination end-to-end with one bounded live run through the carried code, unmodified.

## Non-Goals
- Fixing upstream (anthropics/skills) — filing upstream is a user follow-up, disclosed in the issue; not lane work.
- Re-running the full bot-wall description optimization — only a bounded discrimination check.
- Modifying the vendored scripts in place, or import-overriding their internals (fragile across vendored updates; D-17-1 chose a carried fork with provenance).

## Constraints
- The carried fork lives at an rpw-owned path with a provenance header naming the vendored base commit (8e9ef74) and the two divergence points.
- **AM-17-1 (2026-11-09, principal amendment after E1):** Divergence 3 — the detector credits a real-name `Skill` invocation whose skill basename equals the probe skill's basename, in addition to the staged uuid-suffixed command (global-install shadowing: install.sh symlinks rpw skills into `~/.claude/skills/`, so real-name triggering is the workspace norm).
- **AM-17-1b:** the fork sanitizes the probe environment itself — strips provider-override variables observed in agent sessions (at minimum `ANTHROPIC_BASE_URL`, `CLAUDECODE`) and sets `DISABLE_INTERLEAVED_THINKING=1` — so no verification run needs any out-of-band env setup.
- The vendored tree stays byte-identical (diff oracle over the whole vendored path).
- Live verification is bounded: at most 6 model-backed probes total including any retry, using the workspace's existing CLI/model setup — no new credentials, no API keys, no third-party accounts.
- Unit tests must not make model calls: isolation/staging/env/timeout-semantics logic is tested with the process layer faked (heredoc scripts, stub runners). Timeouts excluded from the trigger-rate denominator; a run where every probe times out exits nonzero with a diagnostic naming the thinking-timeout cause.
- Output schema changes are additive only (existing fields keep meaning; new `outcome` per probe, `timeouts` count in summary) so downstream eval-viewer use keeps working.

## Scenarios

### S-001: Per-probe isolated staging
- **Given** the carried fork and two or more probes configured concurrently
- **When** the fork stages probe commands and launches probe processes
- **Then** each probe gets its own `mkdtemp` project root containing only its own `.claude/commands/<probe-file>`, runs with `cwd` set to that root, and no probe process can observe a sibling's command (unit-tested with a stub probe; no model calls)

### S-002: Timeout is not no-trigger
- **Given** a probe that emits only thinking tokens until the timeout (simulated by a stub runner)
- **When** the fork records the outcome
- **Then** the probe's outcome is `timeout` (never `no_trigger`), the trigger-rate denominator counts only completed probes, the summary carries a `timeouts` count, and an all-timeout run exits nonzero with a diagnostic (unit-tested; the probe env sets `DISABLE_INTERLEAVED_THINKING=1` and the default timeout is ≥150s)

### S-003: Fork provenance, vendored tree pristine
- **Given** the carried fork and the vendored tree
- **When** provenance and purity are checked
- **Then** the fork's header names vendored base 8e9ef74 and both divergence points, a unit test asserts the fork's divergence markers exist, and `git diff` over the vendored path is empty

### S-004: Entrypoint coverage evidenced
- **Given** both vendored entrypoints (`run_eval.py`, `run_loop.py`)
- **When** the lane audits which share the defective staging/timeout path
- **Then** every workspace-used defective entrypoint is served by the fork, and any entrypoint left unserved is documented with evidence that it does not share the defect (or is unused here) — recorded in the progress doc

### S-005: Live discrimination run (bounded)
- **Given** the carried fork, unmodified, and a 3-probe should-trigger set derived from the current bot-wall skill description
- **When** the run executes via the workspace's existing CLI setup
- **Then** the recorded result shows ≥2 of 3 positives with 0 timeouts and no manual patching or out-of-band env setup; positives count both staged-command triggers and real-name `Skill` triggers of the probe skill (AM-17-1); if the first run yields 0 positives with ≥1 timeout, exactly one full retry is allowed; a second such failure fails the scenario (no further retries). Epoch E2 verification budget: at most 6 further model-backed probes including any retry.
