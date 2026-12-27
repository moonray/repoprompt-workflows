# Loop Progress — one-behavior-one-code-path (rpw-34)

## Metadata

- **Lineage:** rpw-34 (issue moonray/repoprompt-workflows#34)
- **Epoch:** 1 (maintenance_outcome=committed_complete, predecessor_handoff=none)
- **State:** completed (merge_ready — orchestrated; publication/landing/status/close remain Backlog-owned)
- **Pipeline phase:** closed (T1–T4 + final review + conformance complete)
- **Invocation mode:** orchestrated (escalation principal = orchestrator/Backlog; terminal blocked/handoff reports returned to orchestrator, never end-user asks)
- **Worktree/branch:** repoprompt-workflows root checkout at `/Users/bala/Sites/repoprompt-workflows`, branch `backlog/34-one-behavior-one-code-path` (route note: NOT worktree-bound; no branch switching, no worktree creation, keryxsolutions primary root untouched)
- **base_sha:** `bff00d4ac068b389429f9176f78ff77ac0cf93ac` (merge-base with main, observed)
- **implementation_base_sha:** `c7606998f153afea69659043290df3a29d303a07` (= HEAD at epoch start = contract commit)
- **Contract identity:** tuple_key `rpw-34/spec=903516b/plan=83f5376/cc=c760699`
  - Spec: `docs/spec/one-behavior-one-code-path.md` blob `903516b1d5146d9981907f4da8a5dbcddb342ad8` (verified: HEAD blob = worktree hash-object = brief)
  - Plan: `docs/plans/one-behavior-one-code-path.md` blob `83f5376255099ee05a0e2b3811abef42acfa3e09` (verified: HEAD blob = worktree hash-object = brief)
  - Contract commit `c760699` reachable from issue branch HEAD: yes (it is HEAD)
- **Pre-existing dirtiness snapshot (epoch start):** none — `git status --porcelain=v1` empty
- **Authorization revision:** 1, issuer backlog-wizard-defaults (operator-directed 2026-12-26). Fields: git_scope= repoprompt-workflows repo only, branch backlog/34-one-behavior-one-code-path, PR to main; machine-local runtime symlink homes (~/.agents, ~/.claude, ~/.codex, ~/.pi) NOT in scope; contract_maintenance=workflow-only; contract_publication_scope=with-issue-only; doc_edits=true (docs/ artifacts for this issue); issue_scope=[moonray/repoprompt-workflows#34]; conformance_acceptances=none; stop=false
- **Responsibility:** preparation=backlog(done), deterministic_readiness=backlog(done — implementable, first safe T1), independent_readiness=loop, implementation_evidence=loop, publication=backlog, landing=backlog, status_close=backlog, replacement=backlog, cleanup=backlog
- **Constraints source:** brief constraints field (orchestrated), persisted verbatim in "Constraints" section below
- **Delegation capabilities:** worktree=primary-root-only (UNBOUND per route note), dispatch=available, oracle=up (3 lanes, degraded_ok=false — route per model-routing), session_cleanup=human-only-skipped, approval_mode=attended-fallback-if-surfaced
- **user_testing:** tool=none (rules text) — record n/a
- **Siblings in flight:** none; amendments: none

## Constraints (from brief, verbatim)

1. Scope ceiling = the plan's T1–T4 surface: the single corollary bullet in `.agents/rules/global.md` (whole-line ≤34 words, after "Reuse before create", section pinned at lines 54–63 of base), landing evidence + home disposition records, conformance closeout. NO workflow inlines are added (propagation = not-propagated with shipping-rule reason per spec S-009–S-011; generated homes inherit by regeneration only).
2. No destructive git; local commits; never push.
3. Never change issue status/labels/close; never create new GitHub issues.
4. Accuracy: fresh-search results recorded verbatim (queries + counts), never summarized as "none found" without the queries.
5. Uncommitted or unrelated dirty paths block work.
6. All acceptance criteria dischargeable in this slice — if every criterion completes, the close decision is the orchestrator's (report it; do not add a close keyword yourself).

## Task ledger

| Task | Source | Files | Owner | Status | Evidence |
|---|---|---|---|---|---|
| T1 | Plan T1 | reads spec/plan/rule/workflows/installer; creates `docs/progress/backlog-34-loop.md` | loop | **done** | C2a=`478777e`; identity probes all green (HEAD 737ade8 clean desc of 2a81df8; blobs match tuple; merge-base main=bff00d4; rule byte-identical to base; counts 32/23/29/34; submodule materialized); fresh search recorded verbatim (10 queries, all exit 0, hits dispositioned; workflows exit 1 = zero inlines); installer ownership verified (install.sh:456/479/522/603/606/609) |
| T2 | Plan T2 | `.agents/rules/global.md` (+ conditional copies: none found) | loop | **done** | C1=`55d34cb`; candidate validated pre-insertion (34 words, 0 em-dashes, phrases present); structural all green (numstat 1 0, neighbors 59/60/61, wc 34, label ×1, byte-restore cmp rc=0 29030=29030); semantic 8-case table PASS; recheck zero new normative hits; no conditional copies existed |
| T3 | Plan T3 | `docs/progress/backlog-34-loop.md` (read-only installer/home inspection) | loop | **done** | C2b=`55871d2`; C1 contents verified (global.md only, 1 insertion); planned→final promotion `updated .agents/rules/global.md:60`; change-set home-free; homes pending (D5 default); symlinks resolve to this checkout (source visibility, not regeneration) |
| T4 | Plan T4 | matrix, spec status, `docs/spec/README.md` row, final record | loop | **done** | C3=`312031f`; matrix `docs/spec/one-behavior-one-code-path.conformance.md` (unreconciled: []); D6 flips byte-proven (cmp rc=0 17201=17201; README only #34 cell; spec blob 903516b→53e70ef); staged set = exactly the four closeout files; post-C3 tree clean; whole change-set vs bff00d4 = planned artifacts only |

**Mode decision (per task):** all four Implement mode — no covering implementation exists at epoch start (global.md is byte-identical to base bff00d4; verified in init). T2's "red" = the plan's structural probes failing on the pre-edit file (label count 0, numstat 0 0), "green" = passing post-edit; T1/T3/T4 are record-producing tasks validated by their own plan probes.

**Progress-doc reconciliation (recorded decision):** this orchestrator progress doc lives at the brief's disclosed path (`docs/progress/one-behavior-one-code-path-loop.md`, Loop-workflow-owned). The plan's D3 disposition-record artifact is `docs/progress/backlog-34-loop.md` (repo convention `backlog-<NN>-loop.md`, committed as C2a/C2b/C3 inputs) — a change-set artifact, distinct from this coordination record. Both exist; no conflict with spec (spec names "the implementation progress doc" = repo-convention path).

## Review and escape ledger

### Final diff review (2026-12-27, oracle group `D0CE334D`, 3/3 lanes: opus×2 + astra; last lineage ordinary verdict — budget 2/2 consumed)

Unanimous value-conformance: landed line conforms on every surface element (Position, Shape, Obligation, Defect, Remedy, Boundary, Entry-point terms). Zero P0. Findings (all record-text corrections, none against the rule line):

| # | Stable signature | Sev | Disposition |
|---|---|---|---|
| R1 | P1/P2\|docs/progress/backlog-34-loop.md\|post-edit recheck lacks per-query rg exits\|S-010/T2 (lane 3 rated P1, lanes 1–2 P2 — same signature, deduped; treated as blocking-until-fixed) | P1(max) | **fixed** — retention limit recorded in the record; fresh invocation-bound post-landing closeout recheck added (per-query exits + per-file counts at HEAD 55871d2, workflows exit 1) |
| R2 | P2\|docs/progress/backlog-34-loop.md\|S-007 sweep evidence misattributes 'ui' substring to 'routine'\|S-007/T2 (all 3 lanes) | P2 | **fixed** — actual word re-verified mechanically (`grep -o -E '[a-z]*ui[a-z]*'` → `required`); record corrected |
| R3 | P2\|docs/progress/backlog-34-loop.md\|contract identity retains pending landing SHA\|T3 (all 3 lanes) | P2 | **fixed** — field set to `55d34cbce6d5b0cfdec2be333c2f64582ffcfae9` |
| R4 | P2\|docs/progress/backlog-34-loop.md\|machine-local absolute path in public record\|S-011/T3 (all 3 lanes) | P2 | **fixed** — replaced with "this checkout's .agents/rules/global.md"; liveness wording corrected to "since the working-tree save (before C1)" |
| R5 | P2\|docs/progress/one-behavior-one-code-path-loop.md\|coordination ledger stale, still pre-T1\|T1–T3 (lanes 1–2) | P2 | **fixed** — this update (separate commit, keeping C3 to its four files) |

**Closure evidence discipline:** lineage oracle budget exhausted (2/2 verdicts orchestrated ceiling) — findings closed on reviewer-prescribed corrections + mechanical revalidation (grep verifying each offending quote no longer resolves / field matches git), not self-authored semantic review; same honestly-recorded pattern as backlog-25-loop.md:183. No repeated signatures; no escape hatches invoked.

## Readiness (Phase 2)

**Deterministic inline gate: PASS.** Checks: inputs readable (both read end-to-end); spec Open Questions = none; scenarios S-001..S-012 all have stable unique IDs + observable Then outcomes; Proposed Surface complete for a rules-text change (bullet element table with Position/Shape/Obligation/Defect/Remedy/Boundary/Entry-point terms; disposition-record surfaces; changed-artifacts table); plan has ordered T1–T4 with Files/Depends-on/Scenarios/bash-validated probes/success criteria; risk+rollback present; validation (structural/semantic/discovery/distribution/conformance layers) matches content-repo context (no test suite — correct); no spec↔plan contradiction found (counting method resolved by D1 whole-line wc -w, the strictest reading; commit-order C2a→C1→C2b→C3 consistent with task order).

**Scenario→test(probe) map** (test layer for this text landing = the plan's probes; brief toolchain directive):
- S-001 → structural: numstat `1 0` vs bff00d4, neighbor sed 59–61, whole-line wc ≤34, byte-restore cmp
- S-002..S-006, S-008, S-012 → semantic: D3 §4 counterexample table reasoned from landed words
- S-007 → denied-terms sweep (incident inventory) + manual read (grep = heuristic aid)
- S-009, S-010 → discovery: fresh search with recorded queries+exits, per-hit dispositions
- S-011 → distribution: home-free landing diff + per-home inherits-by-regeneration rows (read-back or honest pending)
- S-001..S-012 → conformance: T4 matrix + coverage proof

**Task→scenario map:** T1={S-001,S-009,S-010,S-011}, T2={S-001..S-008,S-010,S-011,S-012}, T3={S-009,S-010,S-011}, T4={S-001..S-012+Goals+Surface}. **Bidirectional coverage:** every scenario has ≥1 task; every task traces to scenarios — complete, no orphans either direction.

**first_safe_task:** T1 (matches brief deterministic_readiness note: implementable, first safe T1).

**Toolchain (resolved once, per plan):** validation = plan's probe commands verbatim (sed/wc/cmp/grep/rg + git diff/show); no test framework (content repo). Exact commands recorded per-task in validation log below as run.

**Delegation capability ledger (final, with call evidence):**
- explore=**available** — `agent_explore` function present (read-only role; not yet needed — all reads are gate verifications whose verbatim output is itself the evidence artifact).
- oracle=**available** — readiness group `2898E805-F220-4CF3-B24B-6B14715646FF` completed 3/3 lanes 2026-12-27 (opus lead per model-routing Review & Refine, `claude_code__opus:medium` interim alias per evaluation-log receipt 2).
- implementation/writer dispatch=**unavailable in this session's toolset** — evidence: exposed functions include `agent_explore` (read-only) and `ask_oracle` only; no `agent_run`/`create_session`; `rpce-cli` exists at `/usr/local/bin/rpce-cli` but is an app-UI chat surface without managed job identity/cancellation/per-invocation output — not a sanctioned managed dispatch (Agent Command-Execution Safety). Precedent: `docs/progress/backlog-25-loop.md:22` recorded the same environment shape ("writer sub-agent = unproven — lane-direct ratified fallback (brief); review independence via ask_oracle + read-only explore children").
- **Routing decision (recorded, surfaced in closeout report):** semantic authoring decisions and every review gate route to oracle (independent model, never self-review); the orchestrator performs only mechanical execution of plan-specified commands and file writes whose content was validated by plan+oracle. If the escalation principal intended rpce-cli chat dispatch as the writer lane, the closeout report flags this for correction.

**Oracle budget ledger:** readiness key = 1 substantive verdict / 1 attempt consumed (implementable, group 2898E805). Lineage ordinary-oracle budget (orchestrated: 2 verdicts / 4 attempts): 1 verdict / 1 attempt used; 1 verdict remains (reserved for the T2/T3 diff review, mode:review). Classification key: unused.

## Readiness oracle verdict (Phase 2 step 5)

**Group 2898E805, 3/3 lanes completed** (lane 1 `opus` lead via `claude_code__opus:medium` override, lane 2 `opus`, lane 3 `gpt-6.3-astra-medium`). **Unanimous: `implementable`, blocking_gaps=[], spec_quality_verdict=`ready`.**

Reconciliation inventory (all items dispositioned; none rejected/unresolved):
- Verdict + zero gaps + spec ready — lanes 1,2,3 — **accepted** (unanimous).
- D1 preferred AND fallback candidates both count 34 whole-line words (at cap; recount on any rewording) — lanes 1,2 hand-counted independently, lane 3 concurs — **accepted** (T2 re-verifies mechanically).
- T1 preconditions: (a) coordination doc untracked trips clean-tree probe → commit it alone first (preferred, lane 2) or record exact-path exemption (sanctioned by Loop Git Safety); (b) plan's `BASE_REF` unassigned → set `main` (brief: PR to main; init observation: merge-base with main = bff00d4); (c) coordination doc quotes rule text → extra search hit, disposition `excluded` (run's own record); (d) public repo + ignored files in search scope → no private content pasted into records — lanes 1,2,3 — **accepted**, applied in T1.
- T2: preferred candidate satisfies all seven surface elements; validate wording BEFORE save (symlink liveness); `wherever made` must survive any redraft (S-012) — lanes 1,2,3 — **accepted**.
- T3: D5 default recorded-pending; Branch B unavailable under current authorization (machine-local homes out of git_scope) — lanes 1,2,3 — **accepted**.
- T4: status flip = lifecycle metadata, record in matrix; keep coordination-doc commits separate from C3's four-file stage; disclose coordination doc in final whole-change-set diff as the operational artifact — lanes 1,2,3 — **accepted**.
- Caveat: oracles ran no git commands — identity rests on orchestrator checks + T1 step-1 re-verification — lane 1 — **accepted** (T1 re-verifies everything).

**Readiness verdict for tuple rpw-34/spec=903516b/plan=83f5376/cc=c760699: IMPLEMENTABLE.** Implementation authorized to begin at T1.

## Validation and resume log

- 2026-12-27 epoch-1 init: `git status --porcelain=v1` → empty; HEAD=c760699 on backlog/34-one-behavior-one-code-path; merge-base(main)=bff00d4; spec/plan blob verification passed.
- 2026-12-27 phase-2: spec+plan read in full; deterministic gate PASS; maps persisted above.
- 2026-12-27 phase-2/3: oracle readiness verdict implementable (group 2898E805, 3/3 lanes); delegation ledger finalized (writer dispatch unavailable in toolset — routing decision recorded above); BASE_REF resolved to main.
- 2026-12-27 T1: probes green; search recorded; C2a=478777e. T2: C1=55d34cb (see ledger). T3: C2b=55871d2. Final review: group D0CE334D (see review ledger) — 5 record findings fixed with mechanical revalidation; rule line conforms on all elements.
- 2026-12-27 T4: matrix written; D6 flips byte-proven; C3=312031f; tree clean. Documentation-drift audit (document-skill dry-run equivalence): the D2 discovery searches + per-hit dispositions cover every doc quoting the section — no operational runbook/slash/procedure describes it; historical "four bullets" statements are pinned to base `bff00d4` and correct as baselines; no unsupported claims added; generated homes = recorded-pending (regeneration-owned). No push (constraint 2) → no CI run to observe. spec-quality hook fired on docs/spec/ edits (matrix + one-word status flip): the edited file is the closeout artifact, binding spec text untouched except the metadata flip; spec-quality was gated at readiness (inline + 3-lane oracle, all ready) — recorded, not re-run.
- **Terminal:** all acceptance criteria discharged in-slice. Close decision belongs to the orchestrator (constraint 6) — reported, not executed. Epoch 1 complete.

## Context exception log

(empty)
