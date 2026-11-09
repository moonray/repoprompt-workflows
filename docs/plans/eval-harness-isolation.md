# Plan — Eval harness isolation (#17)

Derived from `docs/spec/eval-harness-isolation.md` (blob recorded at contract commit). Implementation branch: `backlog/17-eval-harness-isolation`. **Route note (Backlog-Overseer 2026-11-09):** branch-in-checkout, serialized single-flight (RPCE primary-root-only worktree limit).

## Ordered tasks

- **T1 (first-safe) — carried fork with provenance (S-003).** Copy `run_eval.py` (and, per the T4 audit, `run_loop.py` if defective) from the vendored tree (base 8e9ef74) to an rpw-owned path — `scripts/skill-creator-eval/` — with a provenance header naming base commit + both divergence points. No behavior change yet; vendored tree untouched.
- **T2 — isolation divergence (S-001).** In the fork: per-probe `mkdtemp` project root, stage only the probe's own command file under `<tmp>/.claude/commands/`, launch with `cwd=<tmp>`. Unit tests (stub probe, no model calls): two concurrent probes' staged roots are disjoint; each root contains exactly one command file; the probe env carries `DISABLE_INTERLEAVED_THINKING=1`; default timeout ≥150s.
- **T3 — timeout semantics divergence (S-002).** In the fork: per-probe `outcome ∈ {trigger, no_trigger, timeout}`; denominator = completed probes only; summary `timeouts` count; all-timeout run → nonzero exit + diagnostic naming the thinking-timeout cause. Unit tests with a stub runner that only stalls: outcome is `timeout`, rate excludes it, all-timeout exits nonzero. Keep schema additive (existing fields unchanged).
- **T4 — entrypoint audit (S-004).** Read vendored `run_loop.py`: does it share `run_single_query`'s staging path / timeout fallback? Serve it from the fork if defective-and-used; otherwise record evidence (shared/not-shared + workspace usage) in the progress doc.
- **T5 — live discrimination run (S-005).** Derive a 3-probe should-trigger set from the current bot-wall skill description. Run the fork unmodified via the workspace CLI. Record per-probe outcomes + rates verbatim. Retry policy: exactly one full retry only if 0 positives AND ≥1 timeout; second such failure fails the scenario. Hard ceiling: 6 model-backed probes total. No new credentials.
- **T6 — verification + closeout.** Run the unit suite (`python3 -m unittest` / `pytest` per repo norm — discover and record). Grep/diff oracles: vendored-path `git diff` empty; provenance header present; `outcome.*timeout` schema present. Write `docs/spec/eval-harness-isolation.conformance.md` (S-001–S-005). Update spec index row status. Commit. Report closeout evidence: test results verbatim, live-run table, diff stat, conformance path.

## Scenario → task traceability

| Scenario | Task(s) | Verification layer |
|---|---|---|
| S-001 isolated staging | T1, T2 | unit tests (stub probe) |
| S-002 timeout ≠ no-trigger | T3 | unit tests (stall stub) + schema grep |
| S-003 provenance + pristine vendored | T1, T6 | header grep, unit marker test, `git diff` oracle |
| S-004 entrypoint coverage | T4 | evidence recorded in progress doc |
| S-005 live discrimination | T5 | recorded live outcomes (≤6 probes) |

## Risks / rollback

- Model flake in T5 → bounded retry policy in-scenario; never exceeds 6 probes.
- Vendored upstream moves → provenance header + divergence-marker test surface the drift at upgrade time; fork is additive (deleting the fork directory reverts everything).
- Rollback: revert the implementation commit(s); fork is new-path-only (no call-site changes elsewhere).

## Toolchain

- `python3` (stdlib `unittest` unless repo shows a different norm — record which); fake probe/stub runners in tests; `git diff`/`grep` oracles; one bounded live CLI eval run (≤6 probes, existing credentials only). No build.
