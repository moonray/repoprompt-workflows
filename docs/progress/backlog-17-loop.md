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
| T5 | live discrimination run (3 probes, ≤6 calls) | S-005 | fork unmodified | implement/live | **done — scenario FAILED as measured; root cause diagnosed (see T5 section)** | 6/6 eval probes spent |
| T6 | verification + conformance + closeout | all | `docs/spec/eval-harness-isolation.conformance.md`, progress | verify | **done** | suite 7/7 OK verbatim; vendored diff oracle empty; provenance/schema greps hit; independent review (explore session 1C244ED6): no P0/P1, 2×P2 (1 fixed w/ green rerun, 1 documented); matrix written; spec-index edit deferred (doc_edits:false) |

## T5 — live discrimination run (S-005) — verbatim evidence

**Invocation (both runs):** `python3 scripts/skill-creator-eval/run_eval.py --eval-set <3-query should-trigger set derived from current bot-wall description> --skill-path .agents/skills/bot-wall --runs-per-query 1 --timeout 150 --num-workers 3 --verbose` — fork unmodified; probes via existing `claude` CLI (2.1.318).

**Run 1 (INVALID Given — disclosed, not an attempt):** inherited agent-session env leaked into probes (`ANTHROPIC_BASE_URL=https://api.z.ai/api/anthropic`, `ANTHROPIC_AUTH_TOKEN`, `ANTHROPIC_DEFAULT_*_MODEL=glm-5.3*`; fork strips only `CLAUDECODE`). Outcomes: 3× `no_trigger`, timeouts 0, exit 0, 14.6s. Artifacts: `/tmp/rpw17-eval.zODmzp/`.

**Run 2 (valid Given — agent env stripped from the invoking environment; fork untouched):** outcomes 3× `no_trigger`, `trigger_rate` 0.0 each, timeouts 0, summary `{"total":3,"passed":0,"failed":3,"timeouts":0}`, exit 0, 7.3s. Artifacts: `/tmp/rpw17-eval2.vTPiTx/`. Queries (all should_trigger=true): (a) python requests.get 403 Access Denied but browser fine; (b) page shows CAPTCHA/Enable-JavaScript to curl but renders in browser; (c) curl hitting Cloudflare 'Just a moment…' bot check.

**Retry policy:** NOT triggered — precondition is 0 positives AND ≥1 timeout; both runs had 0 timeouts. No retry run. Eval-probe budget: 3 (invalid-Given) + 3 (valid) = **6/6 at ceiling**.

**Diagnosis (stream-level evidence, manual probe replication):** the model DOES trigger — it calls `Skill` with input `{"skill": "bot-wall"}`, the REAL skill name, because `~/.claude/skills/bot-wall` is a global user-scope symlink (rpw install.sh, 2026-10-10) that the nested claude CLI loads regardless of the probe's isolated cwd. The vendored detector only credits the staged uuid'd command (`bot-wall-skill-<uuid>` in `clean_name in accumulated_json`), so genuine real-name triggers measure as `no_trigger`. The fork performed exactly as specced (S-001/S-002 both held: isolated roots, timeout labeling); the miss is a THIRD defect class — **global-install shadowing** — outside the two ratified divergences. Captured stream artifact: `tool-results/bnp02qylv.txt` (2 tool_use blocks; accumulated input `{"skill": "bot-wall"}`; 2 user/tool-result events).

**Decision:** S-005 fails as measured (0/3 < 2/3 required). Root cause + fix options (a third fork divergence accepting real-name Skill calls when skill basename matches, or eval-time user-scope skill isolation — both need a spec amendment) recorded for the orchestrator; NOT implemented unilaterally (minimalism; amendments=[]). Conformance records S-005 as Diverged, unaccepted — requires Backlog preauthorization per closeout gate.

### Probe / model-call accounting (full disclosure)

| Class | Calls | Notes |
|---|---|---|
| Eval probes (run 1, invalid Given) | 3 | env-leak execution, disclosed above |
| Eval probes (run 2, valid) | 3 | S-005 measurement of record |
| Accidental: T2 red run | 2 | header-text precondition matched before seam existed; real `claude -p` launched; killed at 20s; hardened after |
| Accidental: `claude config list` diagnostic | 1 | not a real subcommand in 2.1.318 — fell through to a model turn |
| Diagnostic: manual probe replication | 1 | stream capture proving the `Skill {"skill": "bot-wall"}` mechanism |
| **Total model-backed calls this issue** | **10** | eval-class ceiling 6/6 respected; 4 accidental/diagnostic calls disclosed for the record |

## Review and escape ledger

- **Final full-diff review** (explore child 1C244ED6, fresh session, read-only; diff fe4e1e0..HEAD -- scripts/): files inspected = fork (full), tests (full), vendored original cross-check, spec, package layout, eval-viewer trigger_rate grep. **No P0/P1.** Independently reran suite: 7/7 OK.
  - `P2 | scripts/skill-creator-eval/test_run_eval.py | default-timeout test pins exact 150, not the >=150 floor | S-002` → **fixed**: regex-extract `(default: N)`, assert N>=150; suite green after (7/7, 7.6s). Finding closed on fresh behavior (assertion now derives the value) + validation.
  - `P2 | scripts/skill-creator-eval/run_eval.py | crashed probes recorded as no_trigger and enter the completed denominator (vendored-preserved behavior) | S-002-adjacent` → **documented, not fixed**: the spec's ratified outcome enum is tri-state; crash-aware semantics (4th outcome / crash denominator exclusion / all-crash nonzero exit) would change ratified measurement semantics and output schema — needs an amendment. Recorded in conformance Notes; follow-up candidate with the S-005 amendment decision.

## Amendment ledger

- amendments = [] (authorization revision 1 carried; none issued during the run). The two candidate amendments for the principal (S-005 fix path; crash-outcome semantics) are REPORTED, not applied.

## Validation and resume log (closeout)

- Suite (verbatim, final): `python3 /Users/bala/Sites/repoprompt-workflows/scripts/skill-creator-eval/test_run_eval.py` → `Ran 7 tests in 7.648s / OK` (also independently rerun by reviewer: 7/7 OK).
- Oracles (final): vendored `git diff HEAD -- .agents/skills/.anthropic-skills-skill-creator/` → 0 lines; `git status --porcelain` on path → empty; provenance grep (8e9ef74 + both divergence markers) → 9 hits; schema grep (`"outcomes"`, `"timeouts"`, `"timeout" if timed_out`) → present (lines 230/301/302/307/318/382).
- Live run evidence: T5 section above (artifacts /tmp/rpw17-eval.zODmzp, /tmp/rpw17-eval2.vTPiTx, stream capture tool-results/bnp02qylv.txt).
- Conformance matrix: `docs/spec/eval-harness-isolation.conformance.md` — status `blocked_unaccepted` (single Diverged item S-005/G4 pending principal decision).
- Documentation drift audit: repo grep for run_eval outside the issue's spec/plan/progress → none; scripts/ has no README (fork self-documents via header); CLAUDE.md/AGENTS.md unaffected. `document`-skill dry-run equivalent: no proposals.
- Spec-index row update: **deferred** (doc_edits:false; proposal in conformance Notes).
- Test-quality checklist applied to all 7 tests (defect named per test in docstrings; exact observable outcomes; entrypoint layer; consolidated; deterministic; model-call-proof guards).
- Implementation commits: 248262e (T1) · 6d9cf14 (T2) · fc733ff (T3/T4) · final closeout commit (T5 evidence, P2-1 test fix, conformance, this doc).
- **state: `merge_ready`** — Lane stops here per orchestrated responsibility. Resume instruction: nothing in-flight; if the principal amends (S-005 fix path or crash semantics), a NEW epoch re-enters readiness on the amended contract.

## Validation and resume log

- **2026-11-09 init git inspection** (read-only): branch `backlog/17-eval-harness-isolation`; HEAD `fe4e1e0`; status clean (no dirty/untracked paths); `fe4e1e0` and `07e1715` both ancestors of HEAD; blobs at `fe4e1e0` for spec (`caa06fe5…`) and plan (`c15728ce…`) equal brief SHAs and equal worktree `hash-object` outputs; progress file did not exist before this write.

## Context exception log

(empty)

### Incidents (2026-11-09, T2)

1. **Accidental model calls during T2 red (2 claude -p probes).** The red-run precondition matched `SKILL_EVAL_CLAUDE_BIN` in fork *text* — the provenance header already names the seam — so the fork launched and invoked the real `claude` CLI (2 probes, killed by the 20s test timeout; staging files cleaned by the fork's finally-unlink; verified no leftovers in `~/.claude/commands`). Hardened: (a) PATH stripped to `/usr/bin:/bin` + tmpdir so a seam-less fork cannot resolve `claude` at all; (b) precondition now matches the code expression `os.environ.get("SKILL_EVAL_CLAUDE_BIN"`. Post-fix red is model-call-free (0.27s run). **Budget disclosure: 2 unintended model-backed calls (not T5 probes); T5 still bounded 3+retry≤6. Flagged for overseer in final report.**
2. **apply_edits partial apply (batch of 12).** Tool reported 12/12 applied but the `import shutil/tempfile` edit did not persist; caught by the behavioral test (`Warning: query failed: name 'tempfile' is not defined` in pool children) — py_compile could not catch a missing import. Fixed with a single re-edit; verified against ground truth by grep. Lesson confirmed (rpce-tool-gotchas): re-verify batch edits behaviorally/by grep, not by tool acknowledgement.

2b. **apply_edits partial apply #2 (progress-doc ledger).** The T2-done ledger edit reported applied but inserted new rows while leaving the replaced rows in place (duplicate T2/T3 rows); the tool's state then diverged from disk and later edits to that file failed with `ownershipLost` (2 attempts). Repaired and subsequently maintained via shell edits (python exact-replace + read-back); incident #2's lesson (verify batch edits against ground truth) applies to progress docs too.

## Initialization

- **initialization_complete: 2026-11-09** — branch/worktree/base recorded, pre-existing dirtiness snapshot taken (clean), constraints persisted from brief, authorization revision 1 + responsibility map recorded. Full Spec/Plan reads begin after this point. Resume instruction if interrupted: re-verify HEAD is on `backlog/17-eval-harness-isolation` with clean tree (allowing this file dirty), re-check tuple blobs at `fe4e1e0`, then resume from the latest phase marker in this doc.

---

# Epoch E2 — amended contract AM-17-1 (section appended 2026-11-09; E1 history above immutable)

## E2 Metadata

- **lineage:** rpw17 | **epoch:** E2 | **invocation:** orchestrated (Backlog-Overseer run 2026-11-09, fallback substrate — no wake link; final report is the result channel)
- **escalation principal:** orchestrator (backlog-overseer) — never ask the end-user mid-run; terminal blocked/handoff reports only.
- **state:** `running` | **pipeline phase:** `phase5_task_loop` (T7 green; T8 next)
- **repo/worktree:** `/Users/bala/Sites/repoprompt-workflows` main checkout (worktree-binding UNAVAILABLE per brief — RPCE primary-root-only; same substrate posture as E1)
- **branch:** `backlog/17-eval-harness-isolation` (verified `git rev-parse --abbrev-ref HEAD`) | **HEAD at init:** `9bcc88e` (= contract_commit = implementation_base_sha) | **base_sha:** `07e1715` (ancestor of HEAD, verified)
- **issue:** moonray/repoprompt-workflows#17 — status/labels NEVER touched (overseer-owned)
- **Spec:** `docs/spec/eval-harness-isolation.md` — blob `7bcd1624` (brief; verified = blob at 9bcc88e = worktree hash-object)
- **Plan:** `docs/plans/eval-harness-isolation.md` — blob `b82be196` (brief; verified = blob at 9bcc88e = worktree hash-object; E2 tasks T7/T8 prepended)
- **tuple_key:** `rpw17:ehi@9bcc88e` | **contract_commit:** `9bcc88e` | **implementation_base_sha:** `9bcc88e`
- **predecessor_handoff:** E1 record in this doc (impl commits 248262e..24b9c8a; S-005 Diverged root cause = global-install shadowing; run-1 invalidity = agent-env leak; run-2 needed manual env clean — both are what AM-17-1/AM-17-1b fix)
- **maintenance_outcome:** amended_contract (AM-17-1 committed as 9bcc88e, is HEAD) → E2 re-enters readiness on the amended tuple
- **authorization:** revision 1 (DEFAULTS: local-only, evidence-only). git_scope: branch `backlog/17-eval-harness-isolation` only; contract_maintenance: workflow-only; contract_publication_scope: with-issue-only; doc_edits: false (progress/conformance of this issue are the work); issue_scope: rpw#17 E2 only; stop: false.
- **responsibility:** preparation done(overseer, AM-17-1) · deterministic_readiness done(overseer) · independent_readiness **loop** · implementation_evidence **loop** · publication/landing/status_close/replacement/cleanup **overseer**. Stop at `merge_ready`.
- **pre-existing dirtiness at init:** NONE — `git status --porcelain=v1` empty at HEAD 9bcc88e.
- **oracle status:** up 3/3; degraded_ok: false.
- **oracle budgets (E2):** no escalation/orchestrator-role consults needed per brief. `rpw17:ehi@9bcc88e:readiness` — 0/1 verdict, 0/2 attempts (persisted before transport). Lineage accounting carried from E1 (orchestrated ceiling 2 verdicts/4 attempts): E1 spent 1 verdict/2 attempts (readiness); E1's final review was an explore child, not oracle. E2 plan: 1 readiness oracle verdict (≤2 attempts) + final review via read-only explore child (E1 precedent) — stays within the lineage ceiling. Live-run probes ≤6 model-backed calls TOTAL for E2 incl. retry (spec-bounded eval class, NOT oracle transport).
- **amendments in force:** AM-17-1 (divergence 3 — real-name `Skill` basename credit) and AM-17-1b (fork-owned probe-env sanitization) — already ratified into spec blob `7bcd1624`; NOT re-derived here. Declined with reason (overseer scope guard): crashed-probe semantics P2 stays documented-not-implemented (vendored-preserved behavior; needs its own amendment).
- **constraints (persisted from E2 brief):** repo hard rules — no AI-attribution lines in commits; minimalism; conformance matrix update required (S-005 + G4 rows + provenance divergence list must reflect divergence 3); vendored tree stays byte-identical; no new credentials; no upstream filing; do NOT touch issue status/labels; stop at merge_ready. Scope guard: implement ONLY T7+T8 — do not widen to crashed-probe semantics P2 (documented, vendored-preserved, declined with reason). toolchain: python3 stdlib unittest; stub streams only in unit tests (NO model calls in tests); ONE bounded live re-run ≤6 probes total incl. retry, launched with NO out-of-band env setup — the fork's own sanitization must carry it.
- **process note (disclosed):** full Spec/Plan reads occurred in the same tool batch as the E1-record read, slightly ahead of this initialization write. No write, oracle call, test, or gate decision preceded this record; the tree was and remained clean until this append. Ordering slip noted for the record.

## E2 Delegation capability matrix (unchanged substrate, re-recorded 2026-11-09)

- **read-only exploration/analysis (incl. independent review): AVAILABLE** — `agent_explore` read-only children in fresh sessions.
- **oracle consultation: AVAILABLE** — `ask_oracle` (E1 evidence: 3/3 lanes).
- **edit-capable implementation/test-authoring delegation: UNAVAILABLE** (structural — no edit-capable sub-agent tool exists on this substrate; E1 context exception #1).
- **Fallback posture:** E1's recorded posture (lane performs edits in-session under all remaining gates — red→green→review→refactor — with independent review via read-only explore children and oracle for classification) was disclosed to the overseer in E1's final report; the overseer then re-issued run-to-completion with `implementation_evidence: loop` for E2 on the same substrate — read as ratification. Recorded as E2 context exception #1 (inherited, re-ratified).
- Serialized single-flight: tasks T7 → T8 strictly sequential (T8 consumes the probe budget; no parallel lanes).

- **initialization_complete (E2): 2026-11-09.** Resume instruction: re-verify branch `backlog/17-eval-harness-isolation`, HEAD ≥ 9bcc88e, tree clean except this file; re-check spec/plan blobs vs `7bcd1624`/`b82be196`; resume from the latest E2 phase marker below.

## E2 Phase 2 — Readiness (deterministic gate, amended tuple `rpw17:ehi@9bcc88e`)

- **Verdict: PASS (implementable).** Evidence per check:
  - Spec (blob `7bcd1624`, 57 lines): AM-17-1 + AM-17-1b constraint bullets present and concrete; S-005 amended (positives count staged-command OR real-name `Skill` triggers; retry policy unchanged; "Epoch E2 verification budget: at most 6 further model-backed probes"); scenario IDs S-001…S-005 stable with observable Then outcomes; no Open Questions section.
  - Plan (blob `b82be196`, 39 lines): E2 tasks T7/T8 prepended above E1 history; T7 marked first-safe; expected files, test strategy (stub streams, no model calls), validation commands, task↔scenario table, risks/rollback, toolchain all present; no spec↔plan contradiction (T7 wording matches the two amendment bullets; T8 = live re-run + conformance update).
  - Minor wording staleness (recorded, NOT a blocker): S-003's Then still reads "both divergence points" (pre-amendment text); the amended Constraints bullet + E2 brief require the provenance divergence list to reflect divergence 3 — the AM-17-1 bullet governs; T7 adds DIVERGENCE 3/3b header markers and extends the marker unit test. No behavior-interpretation ambiguity.
  - Repo ground truth: fork present (`run_eval.py` 395 ln, `test_run_eval.py` 264 ln, baseline suite **7/7 OK** re-run this epoch); T8 eval set recovered verbatim at `/tmp/rpw17-eval2.vTPiTx/eval-set.json` (3 should-trigger queries); live agent-session leak set observed now: `ANTHROPIC_BASE_URL`, `ANTHROPIC_AUTH_TOKEN`, `ANTHROPIC_DEFAULT_{SONNET,OPUS,HAIJU}_MODEL`, `CLAUDECODE` (+ `CLAUDE_CODE_*` harness vars, not provider overrides) — matches T5's recorded leak set; `bot-wall` SKILL.md `name: bot-wall` equals the real invocation name; global `~/.claude/skills/bot-wall` symlink present (the live real-name mechanism).
- **Implementation interpretation (recorded for review):** (a) divergence 3 credits by **exact equality** of the parsed Skill-input `skill` field against the probe skill name — substring matching would over-credit foreign skills whose names contain the probe name (negative test uses a superstring name); (b) AM-17-1b strip set = named minimum (`ANTHROPIC_BASE_URL`, `CLAUDECODE`) + T5-observed provider overrides (`ANTHROPIC_AUTH_TOKEN`, `ANTHROPIC_DEFAULT_*` prefix) — the amendment's class is "provider-override variables observed in agent sessions (at minimum …)"; (c) additive stderr-only credit diagnostic (staged vs real-name, keyed by clean_name) at the trigger-decision sites — zero schema change, satisfies the closeout contract's per-probe credit attribution without widening the output schema.
- **scenario_to_test_map (E2 additions):** AM-17-1 real-name credit → unit/core (stub stream: REALTRIGGER credits positive; FOREIGN superstring-name stays no_trigger); AM-17-1b sanitization → unit/core (stub evidence records the probe env: strip-set absent + `DISABLE_INTERLEAVED_THINKING=1`, with leak vars injected into the fork's parent env); S-005 live proof → T8 bounded live run (≤6 probes, NO out-of-band env); S-003 → marker-test extension (DIVERGENCE 3 + 3b); S-001/S-002 → non-regression via full suite.
- **task_to_scenario_map:** T7→S-005 (AM-17-1/AM-17-1b clauses) + S-003 (divergence markers) + S-001/S-002 (non-regression); T8→S-005 (live proof) + S-003 (conformance divergence list) + closeout (matrix S-005/G4 rows).
- **Bidirectional coverage: complete** — S-001…S-004 covered by E1 tasks (ledger closed) with E2 non-regression guard (suite); S-005 covered by T7+T8; both E2 tasks trace to ≥1 scenario.
- **first_safe_task: T7** (fork-local detector + env change + unit tests; vendored tree untouched; consumes zero probe budget).

### E2 Oracle budget keys (persisted before transport)

- `rpw17:ehi@9bcc88e:readiness` — 1 substantive verdict, ≤2 attempts. Routing: default configured oracle group via `ask_oracle` mode `review` (Review & Refine role); NO lane model override (E1 routing defect: opus lane-override rejected as unavailable). Lineage after this transport: 2/2 verdicts, 3/4 attempts (E1 spent 1 verdict/2 attempts). Final E2 review planned via read-only explore child (E1 precedent), not oracle — stays at ceiling.

### E2 Oracle readiness verdict — transport complete (2026-11-09)

- `rpw17:ehi@9bcc88e:readiness`: **verdicts 1/1 spent, attempts 1/2** (single transport; default 3-lane group, no model override — E1 routing lesson applied). Lineage: 2/2 verdicts, 3/4 attempts. No further oracle transports this epoch; final review = read-only explore child.
- **Verdict: implementable · blocking_gaps: [] · first_safe_task: T7 — 3/3 lanes unanimous** (gpt-6.1-sol-high · claude-opus-5-5 · gpt-6-astra-medium).
- Reconciliation (every material inventory item):
  - `accepted` (3/3): implementable; T7 first-safe; credit by **exact equality, not substring**; strip set = named minimum + observed overrides; stderr diagnostic schema-safe; E2 budget clause "6 further probes" governs (3 + ≤3 retry; retry ONLY on 0 positives AND ≥1 timeout); crashed-probe out of scope; AM-17-1 governs S-003's stale "both divergence points" wording.
  - `accepted` (lane 2): compare on COMPLETE tool input (content_block_stop / assistant fallback), never partial delta chunks; do NOT strip unobserved auth vars (ANTHROPIC_API_KEY / OAUTH tokens) — explicit minimal set kept; env test additionally asserts an unrelated sentinel var SURVIVES; T8 stderr evidence captured per-invocation to fresh files with the fork's own exit status (no tee/tail pipeline status); DIVERGENCE 3 markers + marker-test extension land in T7.
  - `accepted-with-narrowing` (lane 2): normalize the Skill-input value to its basename before comparison — implemented narrowly as path-basename (`rsplit("/", 1)[-1]`), the only form the spec text and this workspace's stream evidence (plain `bot-wall`) support; lane 2's broader `plugin:`-namespace stripping declined as speculative (minimalism; unobserved). Probe-name side: `skill_name` from SKILL.md frontmatter via `parse_skill_md` (equals dir basename for bot-wall).
  - `accepted` (lane 2, durably recorded): real-name credit measures the INSTALLED skill's description — valid for S-005 (staged candidate == current bot-wall description); confounds description-optimization loops where they differ → one-sentence caveat in the fork's DIVERGENCE 3 header.
  - `accepted` (lane 3): diagnostics print no env values (clean_name + mechanism only).
- **Phase 2 complete: GO.**

## E2 Phase 3 — Preflight

- Branch/HEAD unchanged (`9bcc88e`); dirtiness: only this progress doc (owned exemption). **Implement mode authorized** — no pre-existing or unrelated dirty paths.
- Toolchain (E1 resolution re-verified): repo root `/Users/bala/Sites/repoprompt-workflows`; python3 3.15.1; stdlib unittest; suite `python3 -m unittest discover -s scripts/skill-creator-eval -p 'test_*.py'` from repo root — baseline **7/7 OK** re-run this epoch. Oracles: vendored-path `git diff`; grep.
- Live-run preconditions verified: `bot-wall` SKILL.md `name: bot-wall` (== real invocation name); global `~/.claude/skills/bot-wall` symlink present; T8 eval set verbatim at `/tmp/rpw17-eval2.vTPiTx/eval-set.json`.
- Probe-budget ledger (E2 ceiling 6): **0/6 spent.**
- Review-plan decision: task-level review folded into ONE final full-diff review (`9bcc88e..HEAD`) via read-only explore child after T8 (E1 precedent; small single-purpose diff) — recorded here per Phase 5.7 deferral rule.

## E2 Task ledger

| ID | Task | Scenarios | Files | Mode | Status | Evidence |
|---|---|---|---|---|---|---|
| T7 | divergence 3 real-name Skill credit + AM-17-1b probe-env sanitization + unit tests | S-005 (AM-17-1/1b clauses) + S-003 (markers) | fork `run_eval.py` + `test_run_eval.py` | implement | **done** | red 3 failures for the right reasons → green `Ran 10 tests in 8.641s / OK`; vendored diff oracle 0 lines; markers grep-verified (below) |
| T8 | live re-run + conformance update | S-005 + S-003 | fork unmodified, conformance matrix, progress | implement/live | **done** | 3/3 triggers, 0 timeouts, exit 0, NO out-of-band env (fork at dfe9f9b); retry untriggered; matrix → `passed`; F-E2-1 fixed red→green; artifacts `/tmp/rpw17-e2-run1.dCqYCy/` |

### T7 — detail (2026-11-09)

- **Red (verified for the right reason):** `Ran 10 tests ... FAILED (failures=3)` — (a) real-name credit: `['no_trigger'] != ['trigger']` (E1's live defect reproduced at the stub seam, stream shape from E1's captured artifact); (b) env sanitization: probe env retained `ANTHROPIC_BASE_URL='http://leak.invalid/api'` with the leak injected into the fork's PARENT env; (c) marker test: DIVERGENCE 3/3b header entries absent. `test_foreign_skill_invocation_is_not_credited` green in red (guard test, as designed).
- **Red incident (disclosed, fixed before green):** first red attempt used query marker "REALTRIGGER" — it contains "TRIGGER", so the stub took the staged-command branch and the outcome asserts passed MASKED (failure surfaced only at the stderr-diagnostic assert). Renamed "REALSKILL" with a collision note in the stub; re-red confirmed the outcome-level failure. Lesson: stub branch markers must not substring-collide.
- **Green:** `Ran 10 tests in 8.641s / OK` (full discover suite). Oracles: vendored `git diff HEAD -- .agents/skills/.anthropic-skills-skill-creator/` → **0 lines**; DIVERGENCE 3/3b markers grep-verified at header lines 20/30 and code sites 84/93/117/121/186/197/273/280/294.
- **Change summary:** fork — header gains DIVERGENCE 3 (incl. installed-description measurement caveat, oracle lane-2 ruling) + DIVERGENCE 3b; `_skill_basename`/`_real_name_skill_hit` (exact basename equality on COMPLETE inputs only, never partial delta chunks); credit order at stream block-stop: staged uuid → real-name → no_trigger; same credit added to the assistant fallback; stderr-only `_credit_trigger` diagnostic (additive, no schema change); probe env strip set `_ENV_STRIP_EXACT = {ANTHROPIC_BASE_URL, ANTHROPIC_AUTH_TOKEN, CLAUDECODE}` + `ANTHROPIC_DEFAULT_` prefix (explicit observed-only list; normal auth like ANTHROPIC_API_KEY deliberately kept); `DISABLE_INTERLEAVED_THINKING=1` unchanged.
- **Tests:** +`RealNameCreditTest` (2: real-name credits; foreign superstring name "demo-pro" does not), +`EnvSanitizationTest` (1: strip-set absent + DIT=1 + SENTINEL_KEEP survives), marker test extended + renamed `..._and_all_divergences`, `STUB_PROBE` records probe-env strip-watch + sentinel, `STUB_BEHAVIORS` gains REALSKILL/FOREIGN branches, `_run_fork_cli` gains `extra_env`.
- **test-quality gate (skill applied):** each test names a plausible defect (E1 live miscredit / substring over-credit / T5 run-1 leak / stale provenance list); exact observable outcomes; entrypoint layer via the fork's stub seam; oracles derived from the captured live stream + recorded env leak (not symmetric invented fixtures); red-verified against known-bad code; deterministic and model-call-free (seam assertion + PATH guard); sentinel-survives assert guards over-stripping; 10/10 in the repo-required discover suite (not targeted-only). Coverage intentionally omitted: assistant-fallback credit arm — unreachable in live streams (stream events return first), no reachable defect to name.
- **Refactor pass:** skipped with rationale — change is minimal and single-purpose; no behavior-preserving cleanup worth the churn.
- **Review:** folded into final full-diff review (Phase 3 decision). Probe budget: 0/6 spent in T7.

### T8 — live re-run + conformance update (2026-11-09) — DONE

- **Invocation (verbatim):** `python3 scripts/skill-creator-eval/run_eval.py --eval-set /tmp/rpw17-e2-run1.dCqYCy/eval-set.json --skill-path .agents/skills/bot-wall --runs-per-query 1 --timeout 150 --num-workers 3 --verbose` — fork at `dfe9f9b`, unmodified; same 3-probe set as E1 (byte-identical copy of `/tmp/rpw17-eval2.vTPiTx/eval-set.json`); launched from THIS agent session with the leak set present (`ANTHROPIC_BASE_URL`, `ANTHROPIC_AUTH_TOKEN`, `ANTHROPIC_DEFAULT_*_MODEL`, `CLAUDECODE` all observed pre-run) — **NO out-of-band env setup**; the fork's AM-17-1b sanitization carried it. Evidence per oracle lane-2 ruling: fresh per-run dir, stdout/stderr redirected to files, fork's own exit status echoed directly (no pipeline status).
- **Result (verbatim):** `FORK_EXIT=0`, wall 18:16:57→18:17:04 (7s). Per-probe: 3× `["trigger"]`, `trigger_rate 1.0`, `pass true`; summary `{"total": 3, "passed": 3, "failed": 0, "timeouts": 0}`; stderr `Results: 3/3 passed` + 3× `[PASS] rate=1/1 expected=True`. Artifacts: `/tmp/rpw17-e2-run1.dCqYCy/{eval-set.json,out.json,err.txt}`.
- **S-005 gate: PASS** — ≥2/3 positives required, measured 3/3; 0 timeouts; retry policy NOT triggered (precondition = 0 positives AND ≥1 timeout — unmet). **Probe budget: 3/6 spent; no retry; zero accidental model calls in E2.**
- **Per-probe credit attribution (accuracy-labeled):**
  - OBSERVATION: zero stream-path credit diagnostics in `err.txt` while both stream credit sites were instrumented at `dfe9f9b` (unit-proven to print) → every live credit returned from the assistant-message detector path (established by elimination + code reading: the only other no-diagnostic return sites read a flag that path alone sets).
  - INFERENCE (not per-probe logged): all 3 credits are real-name `Skill {"skill": "bot-wall"}` invocations, not staged-uuid commands — basis: E1's captured stream artifact (`tool-results/bnp02qylv.txt`), zero uuid'd invocations ever observed in this workspace. Disclosed rather than re-measured: a re-run purely for attribution is unauthorized (retry precondition unmet; budget discipline).
- **Finding F-E2-1 (P2, found during T8 evidence review, fixed red→green):** credit-mechanism diagnostic + divergence-3 coverage were missing on the assistant-message detector path — the path live streams actually use (this run's zero-diagnostics observation disproved the T7 "unreachable" inference). Fix: mechanism-aware `_credit_trigger` on that path + `test_real_name_credit_on_assistant_message_path` (red: `FAILED (failures=1)` on the stderr assert → green: `Ran 11 tests in 8.796s / OK`). The live run was NOT re-executed — fork-unmodified evidence stands at `dfe9f9b`.
- **Incident (disclosed, tooling):** while adding the MSGSKILL stub branch, apply_edits consumed the stub template's final `else:` body (string-literal content — the file compiled but the generated stub would not); a follow-up edit then failed `ownershipLost` (E1 incident-2b class). Repaired via shell exact-replace with read-back + marker counts; no model calls involved; suite green after.
- **Conformance matrix updated:** S-005 + G4 rows → Conformed (E2) with live evidence; provenance-header Constraints row now names divergences 1/2/3+3b; live-verification row appends E2 accounting; coverage proof `unreconciled: []`; status → **`passed` (E2)**.

## E2 Phase 6 — Final review and closeout (2026-11-09)

### Final full-diff review (explore child 3F01BC3C, fresh read-only session)

- **Result: `{findings: []}` — no P0/P1/P2/P3.** Inspected: spec (full 57 ln), fork @HEAD (490 ln) AND @dfe9f9b (the live-run version, detector region), tests (full), conformance matrix, E2 progress section, live-run artifacts read independently (`/tmp/rpw17-e2-run1.dCqYCy/`), fork delta dfe9f9b..HEAD, vendored purity oracle.
- Independent validation: suite rerun verbatim `Ran 11 tests in 8.953s / OK`; vendored diff → 0 lines; `cmp` proved the E2 eval-set byte-identical to E1's; fork delta dfe9f9b..HEAD verified **diagnostic-only** (+13/−5, identical credit decisions) — the dfe9f9b live evidence is semantically valid for HEAD.
- Reviewer's key evidentiary resolution: at dfe9f9b the assistant path already carried silent real-name credit, so the T8 attribution OBSERVATION (zero stream diagnostics → assistant-path credits) holds by valid elimination, and the INFERENCE labeling on real-name attribution is exactly right.
- Non-finding acknowledged: commit 3b0e9a5's subject says "pass 3/3 via AM-17-1" — a summary line asserting the inferred mechanism; canonical records (this doc + matrix) carry the precise OBSERVED/INFERENCE labeling. Not repaired: history rewrite is gated (Git Safety) and the durable evidence records are exact.
- Nits considered and rejected by the reviewer: F-E2-1 sentence wording ("coverage" reading disambiguated by the adjacent red-failure description); G1 evidence cell retains E1's "Ran 7 tests" figure with its note cell already carrying "E2 suite 11/11".

### Closeout evidence summary

- **Validation (final, verbatim):** `python3 -m unittest discover -s scripts/skill-creator-eval -p 'test_*.py'` → `Ran 11 tests in 8.940s / OK` at committed HEAD 3b0e9a5; independently `Ran 11 tests in 8.953s / OK` (reviewer rerun).
- **Oracles (final):** vendored `git diff HEAD -- .agents/skills/.anthropic-skills-skill-creator/` → 0 lines (T7, T8, review); spec contract blob unchanged `7bcd1624` (hash-object re-verified at closeout); DIVERGENCE 1/2/3/3b markers grep-verified (header + code sites).
- **Conformance matrix:** `docs/spec/eval-harness-isolation.conformance.md` — status **`passed` (E2, 2026-11-09)**; coverage proof `unreconciled: []`; S-005 + G4 Conformed (E2).
- **Documentation drift audit:** inline `document`-equivalent (E1 precedent): repo grep for harness references outside this issue's spec/plan/progress → only the vendored skill-creator SKILL.md (externally managed, expected); no README/CLAUDE.md/AGENTS.md surface affected; no proposals to apply.
- **Probe / model-call accounting (E2):** 3 eval probes (T8 run 1) of the 6 ceiling; retry not triggered; **0 accidental, 0 diagnostic model calls**. Oracle transport: 1 verdict / 1 attempt (readiness); lineage totals 2/2 verdicts, 3/4 attempts — within ceiling; no classification consults (no repeated findings).
- **Test-quality gate:** skill applied this epoch; all new/extended tests pass the checklist (named defects, exact outcomes, entrypoint layer via stub seam, red-verified, deterministic, model-call-free); intentional omission documented and later CLOSED when the live run disproved unreachability (assistant-path test added under F-E2-1).
- **Amendment ledger (E2):** in force = AM-17-1 + AM-17-1b (principal-ratified at 9bcc88e; implemented in T7; not re-derived). Issued this epoch = none. Declined with reason = crashed-probe semantics P2 (overseer scope guard; vendored-preserved; needs its own amendment if wanted).
- **Implementation commits (E2):** dfe9f9b (T7) · 3b0e9a5 (T8 + F-E2-1 + matrix). Range `9bcc88e..3b0e9a5`, local-only (not pushed; publication overseer-owned).
- **Incidents (E2):** (1) stub-marker substring collision masked the first red — fixed (REALSKILL), re-red verified; (2) apply_edits consumed the stub else-body + follow-up ownershipLost (E1 incident-2b class) — shell-repaired with read-back; (3) two matrix edits in a 9-edit batch carried corrupted search strings → failed safe (no match) — repaired via shell exact-replace. No model-call or evidence impact in any incident.

- **state: `merge_ready`** — E2 stops here per orchestrated responsibility. Publication, landing, issue status/close, spec-index row update (proposal recorded in matrix Notes), and upstream filing (user follow-up) belong to the overseer/principal. Resume: nothing in-flight; a new epoch is required only for further amendments (e.g. crash semantics P2 or spec-index landing).

