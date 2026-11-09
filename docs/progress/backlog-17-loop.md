# Loop Progress — rpw#17 eval-harness-isolation · lineage rpw17 · epoch E1

## Metadata

- **lineage:** rpw17 | **epoch:** E1 | **invocation:** orchestrated (Backlog-Overseer run 2026-11-09, fallback substrate — no wake link; final report is the result channel)
- **escalation principal:** orchestrator (backlog-overseer). Never ask the end-user mid-run; terminal blocked/handoff reports only.
- **state:** `running` | **pipeline phase:** `phase5_task_loop` (readiness + preflight complete)
- **repo/worktree:** `/Users/bala/Sites/repoprompt-workflows` main checkout (worktree-binding UNAVAILABLE per brief — RPCE primary-root-only hard limit; overseer assigns work in main checkout on existing branch)
- **branch:** `backlog/17-eval-harness-isolation` (verified via `git rev-parse --abbrev-ref HEAD`)
- **HEAD at init:** `fe4e1e0bea25eb1dace94670a1e844d2c453d0cb` (= contract_commit = implementation_base_sha)
- **base_sha:** `07e1715` (ancestor of HEAD, verified) | **implementation_base_sha:** `fe4e1e0`
- **issue:** moonray/repoprompt-workflows#17 — status/labels NEVER touched (overseer-owned)
- **Spec:** `docs/spec/eval-harness-isolation.md` — blob `caa06fe5` (brief; verified = blob at fe4e1e0 = worktree hash-object)
- **Plan:** `docs/plans/eval-harness-isolation.md` — blob `c15728ce` (brief; verified = blob at fe4e1e0 = worktree hash-object)
- **tuple_key:** `rpw17:ehi@fe4e1e0` | **contract_commit:** `fe4e1e0`
- **predecessor_handoff:** none | **maintenance_outcome:** committed_complete (contract commit fe4e1e0 already on branch, is HEAD)
- **authorization:** revision 1, issuer `backlog-overseer-launch` (DEFAULTS: local-only, evidence-only). git_scope: branch `backlog/17-eval-harness-isolation` only; contract_maintenance: workflow-only; contract_publication_scope: with-issue-only; doc_edits: false (progress/conformance docs of this issue are the work and are exempt); issue_scope: rpw#17 implementation only; stop: false.
- **responsibility:** preparation done(overseer) · deterministic_readiness done(overseer) · independent_readiness **loop** · implementation_evidence **loop** · publication/landing/status_close/replacement/cleanup **overseer**. Loop stops at `merge_ready`; no push/PR/merge.
- **constraints source:** brief `constraints` field (orchestrated mode) — persisted verbatim below.
- **pre-existing dirtiness at init:** NONE — `git status --porcelain=v1` empty at initialization (snapshot 2026-11-09, HEAD fe4e1e0).
- **oracle status:** up 3/3 lanes; degraded_ok: false.
- **oracle budgets:** tuple `clarity` 1/1 spent (by overseer); `transport` 0/2 used; lineage ceilings 2 verdicts/4 attempts orchestrated (classification cap 3/6). Live-run model-backed probes are the spec-bounded ≤6 probes, NOT oracle transport.

## Constraints (persisted from brief)

- toolchain: python3 stdlib unittest (record if repo shows a different norm); stub/fake probe runners in tests
- unit tests must NOT make model calls
- grep/git-diff oracles
- ONE bounded live CLI eval run, ≤6 model-backed probes total incl. retry
- vendored tree `.agents/skills/.anthropic-skills-skill-creator/` stays byte-identical (git diff oracle)
- NO new credentials/API keys/third-party accounts
- do NOT file anything upstream (user follow-up)
- no AI-attribution lines in commit messages; minimalism — smallest sufficient change
- conformance matrix at `docs/spec/eval-harness-isolation.conformance.md` required at closeout
- test-quality skill applies to unit tests added
- do NOT change issue status/labels; do NOT push/PR/merge — stop at `merge_ready`

## Delegation capability matrix (recorded 2026-11-09, preflight)

- **read-only exploration/analysis (incl. independent diff review): AVAILABLE** — `mcp__RepoPromptCE__agent_explore` (read-only explore children in fresh sessions; tool contract forbids edits — independence preserved for review use).
- **oracle consultation (readiness/classification/escalation): AVAILABLE** — `ask_oracle`; evidence: 3/3-lane group call completed this epoch.
- **edit-capable implementation/test-authoring/refactor delegation: UNAVAILABLE on this substrate** — no Edit-capable sub-agent tool exists in this session; agent_explore is read-only by its own contract (structural fact, not a silent death; no dispatch was attempted into it).
- **Fallback posture (context exception #1):** the brief's `delegation_capabilities` names worktree-binding as the only hard limit, assigns work in the main checkout, sets `attended-fallback posture`, and commands run-to-completion with `implementation_evidence: loop` — read as the overseer's substrate-scoped assignment that this lane performs edits directly under all remaining gates (red→green→review→refactor), with independent review preserved via read-only explore children and oracle classification. Flagged for overseer veto in the final report.

## Phase 2 — Readiness (inline deterministic gate)

- **Verdict: PASS (implementable).** Evidence per check:
  - Spec readable, 55 lines; stable unique scenario IDs S-001…S-005, each with Given/When/Then and observable Then outcomes; no Open Questions section; constraints concrete and testable; non-goals explicit.
  - Plan readable, 32 lines; ordered tasks T1–T6 with expected files/surfaces (`scripts/skill-creator-eval/`), dependency order, validation commands, test strategy, success criteria, task↔scenario traceability table, risks/rollback (fork is new-path-only; revert = delete/revert commits).
  - Repo context match: python3 3.15.1 present; repo test norm = **stdlib unittest** (only existing test `.agents/skills/track-work/scripts/test_tw.py` imports unittest; docstring run line: `python3 -m unittest discover -s .agents/skills/track-work/scripts -p 'test_tw.py'`; no pytest config, no root Makefile). Matches brief toolchain — recorded as the resolved norm.
  - Vendored entrypoints present: `.agents/skills/.anthropic-skills-skill-creator/skills/skill-creator/scripts/{run_eval.py,run_loop.py,utils.py,…}`. rpw `scripts/` exists (install.sh, sync-maintainability-review.mjs); fork path `scripts/skill-creator-eval/` is new — additive, no call-site changes elsewhere.
  - No spec↔plan contradiction found (T1 defers run_loop.py copy to the T4 audit, exactly as S-004 words it).
- **scenario_to_test_map:**
  - S-001 → unit/core — stub probe + faked process layer (no model calls); asserts disjoint mkdtemp roots, exactly one command file per root, cwd, env
  - S-002 → unit/core — stall-stub runner; asserts outcome=timeout, denominator excludes timeouts, summary timeouts count, all-timeout nonzero exit + diagnostic
  - S-003 → unit/core (divergence-marker test) + grep header oracle + `git diff` vendored-path oracle
  - S-004 → read-only audit evidence (entrypoint inspection; recorded here, no test layer)
  - S-005 → bounded live end-to-end (3 probes, ≤6 total incl. retry; existing CLI)
- **task_to_scenario_map:** T1→S-003 · T2→S-001 · T3→S-002 · T4→S-004 · T5→S-005 · T6→S-003 (diff/header oracles) + all (suite run, conformance, closeout)
- **Bidirectional coverage: complete** — every scenario has ≥1 task; every task traces to ≥1 scenario (T6 = validation/closeout for all).
- **first_safe_task: T1** (carried fork copy + provenance header; no behavior change; vendored tree untouched).

### Oracle budget keys (persisted before transport)

- `rpw17:ehi@fe4e1e0:readiness` — verdicts 0/1 used, attempts 0/2 used. Routing: Review & Refine single lane (Claude Opus 5.5, medium) per model-routing skill (verdict consultation, single lane sufficient).
- Lineage accounting (orchestrated ceiling 2 verdicts / 4 attempts): brief reports tuple `clarity` 1/1 spent (overseer) and `transport` 0/2 — interpreted as: 1 lineage verdict already consumed by overseer clarity, ≥1 verdict and 2 transport attempts remain; my readiness verdict spends the tuple readiness key above. Recorded interpretation; flagged in final report.

### Oracle readiness verdict — transport complete (2026-11-09)

- Routing deviation, surfaced per model-routing "Detect and suggest": Review & Refine pick `claude-opus-5-5` rejected as a lane-override ("unavailable model") although catalog-listed — roster/routing defect for the user. Transported to the full configured group instead (brief: oracle up 3/3): gpt-6.1-sol-high (high), claude-opus-5-5 (medium, claudeCode provider), gpt-6-astra-medium (medium).
- **Budget:** `rpw17:ehi@fe4e1e0:readiness` — verdicts 1/1 spent, attempts 2/2 (attempt 1 errored pre-transport on the invalid model override; attempt 2 completed). No further readiness transports.
- **Verdict: implementable · spec_quality: ready · blocking_gaps: [] — 3/3 lanes unanimous.** first_safe_task confirmed: T1.
- Reconciliation (every material inventory item):
  - `accepted` (3/3): implementable; supplied maps valid.
  - `accepted` (lane 2, consistent with plan text): S-002's `DISABLE_INTERLEAVED_THINKING=1` + default-timeout≥150s clauses are covered by T2's tests per plan wording; T6 = conformance closeout for all scenarios.
  - `accepted-as-pin` (lane 2, inference — ground-truth check due at T5): `runs-per-query` default may multiply model calls; T5 must pin the invocation so total model-backed calls ≤6 (verify the actual default from source; if >1 pass the 1-run flag; record exact command verbatim).
  - `accepted-as-T3-decision` (lane 2): per-query all-timeout → denominator 0 case; choose additive-safe `trigger_rate: null` / `pass: false`; record in conformance matrix.
  - `verify-at-T1` (lane 2, inference): fork's import path to vendored sibling modules (hyphenated dir not a package; rpw `scripts/` shadowing) — ground-truth check in T1 before finalizing fork mechanics.
  - `accepted` (lane 2): S-004 evidence home = this progress doc (plan/spec wording) + a conformance-matrix row pointing here; both are this-issue operational artifacts exempt from `doc_edits: false`.
  - `relayed-only` (lane 2, outside tuple): suggestion that the overseer issue authorization revision 2 adding non-primary roots to git_scope — not lane scope; carried in final report to orchestrator.

## Phase 3 — Preflight

- Branch/worktree: `backlog/17-eval-harness-isolation`, HEAD `fe4e1e0` (= implementation_base_sha; base 07e1715 ancestor → fresh). Dirtiness: only this progress doc (owned exemption). **Implement mode authorized.**
- **Toolchain resolved (absolute, used for every run):** repo root `/Users/bala/Sites/repoprompt-workflows`; `python3` = Python 3.15.1; framework **stdlib unittest** (repo norm — `test_tw.py` precedent). Unit suite: `python3 -m unittest discover -s scripts/skill-creator-eval -t . -p 'test_*.py'` from repo root. Oracles: `git diff` / `grep` via shell.
- Serialized single-flight per plan route note — all tasks sequential, no parallel lanes.
- **Suite command (corrected):** `python3 -m unittest discover -s scripts/skill-creator-eval -p 'test_*.py'` from repo root (no `-t`; hyphenated dir is fine for discover — tests are standalone modules).

### Source ground-truth confirmations (2026-11-09, pre-T1)

- **Oracle lane-2 inference CONFIRMED:** vendored `run_eval.py` argparse default is `--runs-per-query 3` (line ~266) and `--timeout 30`. T5 therefore pins `--runs-per-query 1` (3 probes = 3 model calls; +3 on the single allowed retry = 6 ceiling).
- **Import mechanics CONFIRMED:** fork imports `from scripts.utils import parse_skill_md` (vendored `scripts` package, has `__init__.py`); fork at `scripts/skill-creator-eval/` cannot resolve it unaided → T1 adds documented carry glue (sys.path insert of the vendored skill-creator dir, computed from `Path(__file__).parents[2]` = repo root). Vendored tree itself untouched.
- **Timeout defect CONFIRMED in source:** `run_single_query`'s `while time.time() - start_time < timeout:` falls through to `return triggered` (= False) on expiry — timeout indistinguishable from no-trigger.
- **Staging defect CONFIRMED in source:** `find_project_root()` walks up from cwd to the first `.claude/` dir (→ `$HOME` when run from the skill dir); all concurrent probes stage into that shared root's `.claude/commands/`.

### T4 audit — EVIDENCE RECORDED EARLY (read-only; informs T1 file set)

- **run_loop.py SHARES both defects:** `run_loop.py` calls `find_project_root()` itself and passes the shared root into `run_eval(...)` → `run_single_query` (shared staging + shared timeout fallback). Quotes: `project_root = find_project_root()` (run_loop.py, run_loop fn) and `from scripts.run_eval import find_project_root, run_eval` (imports).
- **run_loop.py is NOT workspace-used:** repo-wide grep for `run_eval\.py|run_loop\.py` outside the vendored tree hits only docs (spec/plan/this progress doc). The 2026-11-05 bot-wall evals (commit 42802b9, SKILL.md description change) were trigger-eval runs (spec problem statement: isolated roots + `DISABLE_INTERLEAVED_THINKING=1` + `--timeout 150`), not optimization loops; re-running description optimization is an explicit spec Non-Goal.
- **Decision (S-004 "or is unused here" arm + minimalism hard rule):** the fork serves `run_eval.py` only; run_loop.py is left unserved with this evidence. Copying it would add divergent surface (its `scripts.generate_report`/`scripts.improve_description` imports resolve to the vendored package through the glue) for zero workspace use. Plan T1's parenthetical "run_loop.py if defective" is satisfied by the spec-governed reading: serve if defective **and used**.
- T4 status: evidence complete at T1 time; ledger closed at T4 position after T3.

## Task ledger

| ID | Task | Scenarios | Files | Mode | Status | Evidence |
|---|---|---|---|---|---|---|
| T1 | carried fork + provenance header | S-003 | `scripts/skill-creator-eval/` | implement | **done** | red: 2 tests FAILED (fork absent) → green: `Ran 2 tests ... OK`; fork = vendored bytes + header + glue only (assembly fidelity assert passed); vendored diff oracle empty |
| T2 | isolation divergence (mkdtemp roots, own command file, cwd, env, timeout default) | S-001 (+S-002 env/timeout clauses) | fork `run_eval.py` + tests | implement | **done** | red: 2 FAILED (no seam/isolation) → green: `Ran 4 tests ... OK` (0.8s); evidence: disjoint mkdtemp roots, 1 command file each, `DISABLE_INTERLEAVED_THINKING=1`, generated `--help` default 150; vendored diff oracle empty |
| T3 | timeout semantics (outcome tri-state, denominator, summary timeouts, all-timeout nonzero + diagnostic) | S-002 | fork + tests | implement | **done** | red: 2 KeyError 'outcomes' + 1 exit-code FAIL → green: `Ran 7 tests ... OK` (7.6s); grep ground-truth verified 7 DIVERGENCE-2 markers, no stale bool returns |
| T4 | entrypoint audit (run_loop.py defective? used?) | S-004 | read-only | verify/audit | **done** | evidence recorded pre-T1 (T4 section above): run_loop shares both defects, NOT workspace-used → left unserved per S-004 "unused here" arm |
| T5 | live discrimination run (3 probes, ≤6 calls) | S-005 | fork unmodified | implement/live | **in_progress** | invocation pinned: `--runs-per-query 1 --timeout 150 --num-workers 3` |
| T6 | verification + conformance + closeout | all | `docs/spec/eval-harness-isolation.conformance.md`, progress | verify | pending | — |

## Review and escape ledger

(empty)

## Validation and resume log

- **2026-11-09 init git inspection** (read-only): branch `backlog/17-eval-harness-isolation`; HEAD `fe4e1e0`; status clean (no dirty/untracked paths); `fe4e1e0` and `07e1715` both ancestors of HEAD; blobs at `fe4e1e0` for spec (`caa06fe5…`) and plan (`c15728ce…`) equal brief SHAs and equal worktree `hash-object` outputs; progress file did not exist before this write.

## Context exception log

(empty)

### Incidents (2026-11-09, T2)

1. **Accidental model calls during T2 red (2 claude -p probes).** The red-run precondition matched `SKILL_EVAL_CLAUDE_BIN` in fork *text* — the provenance header already names the seam — so the fork launched and invoked the real `claude` CLI (2 probes, killed by the 20s test timeout; staging files cleaned by the fork's finally-unlink; verified no leftovers in `~/.claude/commands`). Hardened: (a) PATH stripped to `/usr/bin:/bin` + tmpdir so a seam-less fork cannot resolve `claude` at all; (b) precondition now matches the code expression `os.environ.get("SKILL_EVAL_CLAUDE_BIN"`. Post-fix red is model-call-free (0.27s run). **Budget disclosure: 2 unintended model-backed calls (not T5 probes); T5 still bounded 3+retry≤6. Flagged for overseer in final report.**
2. **apply_edits partial apply (batch of 12).** Tool reported 12/12 applied but the `import shutil/tempfile` edit did not persist; caught by the behavioral test (`Warning: query failed: name 'tempfile' is not defined` in pool children) — py_compile could not catch a missing import. Fixed with a single re-edit; verified against ground truth by grep. Lesson confirmed (rpce-tool-gotchas): re-verify batch edits behaviorally/by grep, not by tool acknowledgement.

## Initialization

- **initialization_complete: 2026-11-09** — branch/worktree/base recorded, pre-existing dirtiness snapshot taken (clean), constraints persisted from brief, authorization revision 1 + responsibility map recorded. Full Spec/Plan reads begin after this point. Resume instruction if interrupted: re-verify HEAD is on `backlog/17-eval-harness-isolation` with clean tree (allowing this file dirty), re-check tuple blobs at `fe4e1e0`, then resume from the latest phase marker in this doc.
