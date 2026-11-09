# Conformance — Eval Harness Isolation (spec: `eval-harness-isolation.md`, issue #17)

Audit scope: implementation on branch `backlog/17-eval-harness-isolation`, commits `fe4e1e0..HEAD` (fork `scripts/skill-creator-eval/run_eval.py` + `scripts/skill-creator-eval/test_run_eval.py`). Audited 2026-11-09 by Loop lane rpw17/E1 against the spec blob `caa06fe5` at contract commit `fe4e1e0`.

## Matrix

| Section | Item | Status | Evidence | Note |
|---|---|---|---|---|
| Goals | G1 reproducible measurements, no manual patching | Conformed | fork `run_eval.py` DIVERGENCE 1 (mkdtemp roots, `run_single_query`) + DIVERGENCE 2 (outcome tri-state); suite `Ran 7 tests ... OK`; both live runs executed the carried fork unmodified via CLI flags only | reproducibility mechanism carried in rpw-owned code; the *discrimination outcome* is G4/S-005 (Diverged below) |
| Goals | G2 vendored tree pristine | Conformed | `git diff HEAD -- .agents/skills/.anthropic-skills-skill-creator/` → empty; `git status --porcelain` on path → empty (run at T1, T2, T6) | |
| Goals | G3 timeout ≠ no-trigger in every measurement and summary | Conformed | fork lines: `return "timeout" if timed_out else (...)`; per-query `outcomes`/`timeouts`; `summary.timeouts`; tests `test_thinking_probe_records_timeout_and_run_exits_nonzero`, `test_mixed_run_denominator_excludes_timeouts_and_exits_zero` | |
| Goals | G4 prove discrimination end-to-end, one bounded live run | **Diverged** | live run 2 (valid Given): 3× `no_trigger`, `timeouts: 0`, 0/3 < required ≥2/3; artifacts `/tmp/rpw17-eval2.vTPiTx/`; full evidence in `docs/progress/backlog-17-loop.md` T5 section | spec-side: ≥2/3 positives expected. code-side: harness performed as specced; probes genuinely triggered via `Skill {"skill": "bot-wall"}` — the real, globally-installed skill (`~/.claude/skills/bot-wall` symlink) — which the vendored uuid-matching detector cannot credit. Third defect class (global-install shadowing), outside the two ratified divergences. |
| Non-Goals | no upstream filing / no full optimization re-run / no vendored modification or import-override | Conformed | nothing filed upstream; T5 was a 3-probe discrimination check only; fork carries a copy and imports vendored `scripts.utils` as-is (no override) | |
| Constraints | fork at rpw-owned path + provenance header (base 8e9ef74, both divergence points) | Conformed | header block in `scripts/skill-creator-eval/run_eval.py`; `ProvenanceTest.test_header_names_base_commit_and_both_divergences` | |
| Constraints | vendored tree byte-identical | Conformed | git-diff oracle empty at T1/T2/T6 | same evidence as G2 |
| Constraints | live verification ≤6 model-backed probes incl. retry; no new credentials/APIs/accounts | Conformed | eval-probe accounting 6/6 (3 invalid-Given + 3 valid), retry correctly NOT taken (precondition unmet); existing `claude` CLI + user auth only | 4 additional non-eval model-backed calls occurred and are disclosed in the progress doc (2 accidental during a hardened-away test defect, 1 CLI-subcommand misuse, 1 diagnostic replication) |
| Constraints | unit tests make no model calls | Conformed | stub seam `SKILL_EVAL_CLAUDE_BIN` + stripped-PATH guard in `_stub_fork_env`; suite runs in ~8s with no probe network activity | the 2 accidental calls happened during a *red run* before the PATH guard existed; guard added same session |
| Constraints | timeouts excluded from denominator; all-timeout run exits nonzero with diagnostic | Conformed | fork aggregation (`completed = len - timeouts`; `trigger_rate = None; did_pass = False` when completed==0) + `main()` all-timeout `sys.exit(1)` with thinking-timeout diagnostic; both under test | |
| Constraints | output schema additive only | Conformed | existing fields unchanged (`query, should_trigger, trigger_rate, triggers, runs, pass`, `summary.total/passed/failed`); new: per-query `outcomes`, `timeouts`, `summary.timeouts`; asserted in `test_thinking_probe...` | per-query all-timeout ⇒ `trigger_rate: null`, `pass: false` (recorded T3 decision) |
| Scenario | S-001 per-probe isolated staging | Conformed | `run_single_query`: `tempfile.mkdtemp(prefix="skill-eval-")`, own `.claude/commands/<file>`, `cwd=project_root`, whole-root `shutil.rmtree` cleanup; `IsolationTest` (2 probes, disjoint roots, exactly 1 command each, no sibling observability) | |
| Scenario | S-002 timeout is not no-trigger | Conformed | `TimeoutSemanticsTest` (thinking-stub → `timeout` + nonzero exit + diagnostic; mixed run denominator excludes timeout, exit 0; trigger mapping exact); env `DISABLE_INTERLEAVED_THINKING=1` and generated `--help` default 150 asserted | |
| Scenario | S-003 provenance + vendored pristine | Conformed | header markers; divergence-marker unit test; git-diff oracle empty | |
| Scenario | S-004 entrypoint coverage evidenced | Conformed | T4 audit (progress doc): `run_loop.py` shares both defects (`find_project_root()` + shared `run_single_query`) but is NOT workspace-used (repo grep: doc references only; optimization loop is a spec Non-Goal) → left unserved under the scenario's "or is unused here" arm | |
| Scenario | S-005 live discrimination run (bounded) | **Diverged** | run 2 verbatim: outcomes `["no_trigger"]×3`, `trigger_rate 0.0×3`, `summary {"total":3,"passed":0,"failed":3,"timeouts":0}`, exit 0 | Then-clause requires ≥2/3 positives; measured 0/3. Retry precondition (0 positives AND ≥1 timeout) never met, so no retry; probe ceiling reached. Root cause diagnosed with stream evidence (G4 row). Not patched unilaterally — needs amendment (accept real-name Skill calls, or isolate user-scope skills at eval time) or explicit acceptance. |
| Proposed Surface | fork CLI flags (`--eval-set`, `--skill-path`, `--description`, `--num-workers`, `--timeout` ≥150 default, `--runs-per-query`, `--trigger-threshold`, `--model`, `--verbose`) | Conformed | argparse block carried verbatim except `--timeout` default 30→150 (spec S-002) + `ArgumentDefaultsHelpFormatter` (help-only) | |
| Proposed Surface | JSON output shape | Conformed | `run_eval()` return dict; additive fields per Constraints row | |

## Coverage proof

- **audited**: Goals G1–G4 · Non-Goals (3) · Constraints (6) · Scenarios S-001, S-002, S-003, S-004, S-005 · Proposed Surface (CLI flags, JSON output shape)
- **unreconciled**: [S-005 (+G4) — status Diverged; disposition: **pending principal decision** — fix via spec amendment (third divergence: credit real-name Skill calls, or eval-time user-scope skill isolation) or accept-with-reason. Loop lane may not accept it (amendments = [] in authorization revision 1).]

**Conformance status: `blocked_unaccepted`** — one Diverged item awaits Backlog preauthorization.

## Notes for the principal

1. Spec-index row (`docs/spec/README.md` line 9) still reads `active`; the plan's T6 "update spec index row status" is **deferred** — `doc_edits: false` in authorization revision 1 exempts only this issue's progress/conformance docs. Proposed edit once S-005 is dispositioned: `active` → `implemented` (or keep `active` if the amendment path is taken).
2. No other documentation surface references the harness (repo grep: only this issue's spec/plan/progress) — no doc drift to apply.
3. Upstream filing (defect classes 1–2, and the newly diagnosed global-install shadowing) remains a user follow-up per spec Non-Goals.
