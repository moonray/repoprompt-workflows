# Loop Progress — buy/reuse-first scan gate (rpw-38)

Durable progress doc for Loop lineage rpw-38, issue moonray/repoprompt-workflows#38.
Owned path (the only pre-gate write exemption): `docs/progress/buy-reuse-first-scan-gate-loop.md`.

## Metadata

- **lineage:** rpw-38
- **epoch:** 1 (entry maintenance_outcome: `committed_complete`; predecessor_handoff: none)
- **lifecycle state:** live / working (steerable only as live `paused`; orchestrated mode)
- **pipeline phase:** 4 — task loops (T1 in progress; readiness passed inline + oracle 3/3 implementable)
- **invocation mode:** orchestrated (escalation principal = Backlog orchestrator; terminal blocked/handoff reports returned there; never ask the end-user)
- **repo / worktree:** `/Users/bala/Sites/repoprompt-workflows`, root checkout (UNBOUND per route note — no worktree/branch creation or switching; keryxsolutions primary root untouched)
- **branch:** `backlog/38-spec-buy-first-gate`
- **HEAD at entry:** `ee80e597e33818033bb6b4dc1a56f5e5d0a96946` (= contract_commit `ee80e59`)
- **base_sha:** `1969113` (preserved; reachable in branch log)
- **implementation_base_sha:** `ee80e59`
- **issue:** moonray/repoprompt-workflows#38 — status/labels/PR-close keyword all untouched (Backlog owns the ledger; eventual PR carries NO close keyword for #38)
- **Spec:** `docs/spec/buy-reuse-first-scan-gate.md` — blob `ef5e7acd31184d8dccd644def2a42d43788cfa17` (per brief; verified in Phase 2)
- **Plan:** `docs/plans/buy-reuse-first-scan-gate.md` — blob `038f3aaa9ffb5bac67e690b05923da1566f2143e` (per brief; verified in Phase 2)
- **contract_commit:** `ee80e59` — tuple key `rpw-38/spec=ef5e7acd/plan=038f3aaa/cc=ee80e59`
- **pre-existing dirtiness at entry:** none (`git status --porcelain` empty at init, 2026-12-27)
- **authorization:** revision 1, issuer `backlog-wizard-defaults` (operator-directed 2026-12-26); git_scope: repoprompt-workflows repo only (branch backlog/38-spec-buy-first-gate, PR to main) — keryxsolutions repo NOT in scope; contract_maintenance: workflow-only; contract_publication_scope: with-issue-only; doc_edits: true (docs/ artifacts for this issue); issue_scope: [#38]; conformance_acceptances: none; stop: false
- **responsibility:** preparation=backlog (done), deterministic_readiness=backlog (done — first safe task T1), independent_readiness=loop, implementation_evidence=loop; publication, landing, status_close, replacement, cleanup = backlog
- **constraints source:** Loop brief (orchestrated) — persisted verbatim below
- **oracle:** up (3 lanes), degraded_ok: false — routed per model-routing; every call logged in §Oracle log
- **user_testing:** n/a (text/machinery change, no rendered UI — per brief; recorded, not skipped silently)
- **delegation capabilities (per brief):** worktree=primary-root-only (UNBOUND), dispatch=available, oracle=up (3 lanes), session_cleanup=human-only-skipped, approval_mode=attended-fallback-if-surfaced
- **toolchain (resolved in Phase 3):** resolved — see §Validation log (node hook suites; no python unittest present)

### Hard constraints (brief, verbatim)

1. T2–T5 are one coordinated machinery change-set — the byte-identical discipline block lands in BOTH Spec.md and spec-quality SKILL.md with the inline-sync contract respected (workflow inlines the skill's discipline and names the skill canonical); follow the plan's exact placement (after Phase 2's list in Spec.md; §5a after surface_findings in the skill).
2. No destructive git (no force-push/reset --hard/branch deletion/history rewrite); local commits on your branch at sensible cadence; never push.
3. Never change issue status/labels/close on GitHub and never create new GitHub issues — the outer Backlog layer owns the ledger.
4. Minimalism: smallest change satisfying the spec — the plan's changed-artifact surface is the ceiling.
5. T6 (keryx#97 dogfood) and T7 (closeout matrix + draft→active flip) are follow-through gated on the dogfood run — implement T1–T5 + every same-commit matrix row the plan requires for the machinery specs; record T6/T7 as pending-follow-through with the orchestrator's designated dogfood subject (keryx#97 spec run, to be authored under the landed gate) in closeout.
6. Uncommitted or unrelated dirty paths block work — record and stop.
7. The PR must NOT carry a close keyword for #38 (issue stays open until the dogfood evidence exists).

## initialization_complete

Recorded 2026-12-27 at Loop epoch 1 start. Branch/worktree inspected without change (branch `backlog/38-spec-buy-first-gate`, HEAD `ee80e59`, clean tree, `base_sha 1969113` reachable). Applicable constraints persisted above from the orchestrated brief before any other full read, oracle call, delegation, or write. This exact file is the only pre-gate write.

## Phase 2 — inputs, identity, inline readiness

**Identity (verified 2026-12-27):** tuple `rpw-38/spec=ef5e7acd/plan=038f3aaa/cc=ee80e59` — both tracked blobs at contract commit `ee80e59` match the brief and the worktree (`git rev-parse ee80e59:docs/spec/…` = `git hash-object docs/spec/…` = `ef5e7acd`; plan likewise `038f3aaa`); `ee80e59` is HEAD on the issue branch; `base_sha 1969113` in branch log; tree clean apart from this progress doc.

**Inline readiness gate (deterministic): PASS**
- Inputs readable: spec (166 lines, S-001…S-016) + plan (464 lines, T1–T7, D1–D9) read in full.
- Open Questions: OQ-1 (dogfood subject) + OQ-2 (matrix reading) carry the orchestrator's designated resolutions (plan Background, Backlog run 2026-12-26 — recorded, not re-opened); the spec marks both as gating only the dogfood follow-through and closeout, not the machinery change-set. No unresolved behavioral/scope OQ for T1–T5.
- Scenarios: stable unique IDs S-001…S-016, all Given/When/Then with observable Then outcomes.
- Proposed Surface sufficient: scan-record field table (types + required + content), Quality Report extension (`reuse_first_findings`), Changed-artifacts table.
- Plan completeness: ordered tasks with per-task Files/Depends/Scenarios/Risk/Success, exact validation commands, scenario→validation test strategy, task→scenario map.
- No divergence from repo context: content repo, text-discipline validation, node hook suites — matches rpw AGENTS.md "Verifying changes" and prior landings (#37/#41).
- Bidirectional traceability complete (maps below); no spec↔plan contradiction found (placement, fields, artifacts, append-only matrices, status-vocabulary ruling all agree).

**Scenario→test map** (lowest faithful layers, from the plan's Scenario→validation map):

| Scenario | Layer | Decisive validation |
|---|---|---|
| S-001 | contract read-through + scratch-draft variants A/C | provider-backed record: candidates, chosen-from-list provider, choice + rejection rationale across material dimensions |
| S-002 | contract + variants A/C | hand-build justified with recorded rejections; measured decrease carries comparison |
| S-003 | contract + variants A/C | empty candidates only with `absence_search`; nonempty rejected list carries establishing search in `rationale`; rejected candidates not erased |
| S-004 | contract (`**Trigger.**`) + variant A implied case | implied capability recorded; delegating glue exempt; self-implementing script in; uncertain ⇒ record |
| S-005 | contract + variants B/E/F | exactly one truthful vacuity statement passes (E); missing (B) / duplicate (F) / false (A) fail |
| S-006 | contract + baseline variant | `undecided` + named candidates + numbered recommended Open Question; OQ never substitutes for disposition |
| S-007 | revision walkthrough (variant R) | full records for new/changed; touched pass on actual-disposition predicate; no backfill; scope rule with/without supplied context |
| S-008 | workflow control-flow audit | every defect class blocks write + index; Phase 6/7 changes retrigger/invalidate; removed-OQ case; oracle absence no bypass |
| S-009 | scratch-draft variants A1…A8 individually | each catalog defect yields its named `reuse_first_findings` entry + `needs_revision` |
| S-010 | variants E/C (+ real run, follow-through) | clean/true-vacuous → empty field (E); unrelated blocker → `needs_revision` from other field (C) |
| S-011 | variant D + filter walk + boundary diff | pre-gate spec reported honestly; Test/Loop/readiness byte-unchanged, no downstream blocker admits the finding |
| S-012 | mechanical parity diff | five one-line-paragraph block byte-identical in both files, both directions |
| S-013 | inventory (git grep) + hook entrypoint probe | every anchored hit dispositioned; rule text names the check; suite green |
| S-014 | doc integration probes, same commit | 5 fresh IDs in docs/spec/spec.md; matrix rows appended, deletions = 0 |
| S-015 | doc integration probes, same commit | 3 fresh IDs + nine-field report; matrix rows appended, deletions = 0 |
| S-016 | real cross-repo run (T6, keryx#97) | **out of epoch scope** — pending follow-through per brief constraint 5; recorded in closeout |

**Task→scenario map (epoch scope):**

| Task | Scenarios | Note |
|---|---|---|
| T1 | S-012–S-015 (seam verification), S-013 (inventory + dispositions) | first safe task |
| T2 | S-001–S-008, S-012, S-013, S-014 | workflow side |
| T3 | S-001–S-007, S-009–S-012, S-015 | skill side |
| T4 | S-013 | reminder wording |
| T5 | S-001–S-015 (verification) | coordinated verification + landing gate |
| T6 | S-016 (+ S-010 successful branch) | pending follow-through — keryx#97 dogfood, OUT of this epoch's git scope |
| T7 | S-001–S-016 audit + `draft → active` | pending follow-through — gated on T6 dogfood evidence |

**Bidirectional coverage result:** complete — every scenario S-001…S-016 has owning task(s); every task traces to scenarios. Epoch-implementable set = S-001–S-015 via T1–T5; S-016 and the T7 audit are pending follow-through per brief constraint 5 (not a plan gap).

**first_safe_task:** T1 (plan-annotated; brief's deterministic readiness confirms).

**Reconciliations (recorded; neither a contract contradiction):**
1. Progress-doc path: plan T1 names `docs/progress/backlog-38-loop.md`; the brief's disclosed owned path is this file. The plan's own "append — never replace" clause makes the orchestrating run's file the progress doc — this file is that file.
2. Worktree isolation (plan-added): waived by the brief's UNBOUND route note (root checkout parked on the issue branch; no worktree/branch switching). Consequence recorded: the T4 hook edit is live in runtimes whose hook symlinks resolve to this checkout from its commit until the Backlog parent lands the change-set; T4 is ordered after T2/T3 so the check the reminder names exists in the same tree. The plan's "partial live activation" risk is thereby accepted by orchestrator directive, not silently.

**Trusted base read:** rpw `AGENTS.md` (45 lines) — inline-sync contract, stable identifiers, keep-specs-in-sync, content-repo verification, no-push default (aligns with brief constraint 2). `CLAUDE.md` is a symlink to it.

**Delegation capability inventory** (call evidence appended as collected):
- **oracle:** available — 3 lanes configured (planning GPT-6.2 Sol + 2 additional); routed per model-routing Review & Refine (lead-lane override `claude_code__opus:medium`, the skill's live-verified alias).
- **explore (read-only children):** available — call evidence at first dispatch (T1).
- **writing-agent roles (engineer/pair):** NOT present in this session's dispatch surface (`agent_explore` exposes only the read-only `explore` role; no writing-role dispatch tool exists in the toolset). **Substitution record:** the brief directly assigns T1–T5 to this session (dispatch asserted available + work-location directive + plan structure with exact per-task edit content); implementation writes are therefore performed in-session under this recorded deviation, and independent review is never self-performed (per-task + final review delegated to explore/oracle). No test authoring exists in this contract's surface (plan T4 forbids editing the test; no new test files in the changed-artifact set), so the substitution covers implementation + probe execution only. Gates preserved, not weakened.

## Task ledger

| task | source plan item | files | owner | tests | status | evidence |
|---|---|---|---|---|---|---|
| T1 | plan T1 — prechecks, inline-copy inventory, dispositions | this progress doc | loop session | baseline node suite + grep probes | **complete** | §T1 record |
| T2 | plan T2 — Spec.md scan step + spec.md + matrix | .agents/workflows/Spec.md, docs/spec/spec.md, docs/spec/spec.conformance.md | loop session (substitution recorded) | plan T2 step-5 probes | pending | |
| T3 | plan T3 — SKILL.md §5a + report field + spec + matrix | .agents/skills/spec-quality/SKILL.md, docs/spec/spec-quality.md, docs/spec/spec-quality.conformance.md | loop session (substitution recorded) | plan T3 step-6 probes + mirror diff | pending | |
| T4 | plan T4 — SPEC QUALITY reminder wording | .agents/hooks/spec-quality-reminder.py | loop session (substitution recorded) | node suite + envelope probe | pending | |
| T5 | plan T5 — coordinated verification + landing gate | this progress doc | loop session + delegated reviewer sessions | walkthrough variants, parity diff, filter walk | pending | |
| T6 | plan T6 — dogfood keryxsolutions#97 | consumer repo — OUT of epoch git scope | backlog (follow-through) | — | pending-follow-through | brief constraint 5; dogfood subject = keryx#97 spec run under the landed gate |
| T7 | plan T7 — closeout matrix + draft→active flip | docs/spec/buy-reuse-first-scan-gate.conformance.md (new) + status cells | backlog (follow-through) | — | pending-follow-through | gated on T6 dogfood evidence |

### T1 record (2026-12-27)

**Prechecks (plan T1 step 1):** porcelain → only `?? docs/progress/buy-reuse-first-scan-gate-loop.md` (owned path, expected); branch `backlog/38-spec-buy-first-gate`; HEAD `ee80e59` (= implementation_base_sha); `merge-base --is-ancestor dbf0b2d HEAD` ok; `merge-base HEAD main` = `19691133c…` (= base_sha 1969113 ✓); `hash-object` spec/plan = `ef5e7acd`/`038f3aaa` (match contract commit); `node --test .agents/hooks/spec-quality-reminder.test.mjs` → fail 0, cancelled 0, skipped 0 (baseline green). Trusted base (rpw AGENTS.md) read before writes — inline-sync contract, stable IDs, keep-specs-in-sync, content-repo verification noted.

**Progress doc + designations:** created by this orchestrating run (the plan's append-never-replace clause binds its T1 reference to this file — reconciliation §Phase 2). OQ-1/OQ-2 designated resolutions recorded (§Phase 2). **D9 status-vocabulary ruling recorded for the T7 follow-through:** the closeout flip is `draft → active` on the #37/#41 landing precedent (verified by the plan against ground truth). **Worktree-isolation note:** plan-added isolation WAIVED (UNBOUND route note); live-exposure consequence extended per oracle lanes 1–2 — T2's `Spec.md` and T3's `SKILL.md` edits are live in symlink-resolving runtimes from save until the parent lands; the T2→T3 mid-mirror window is kept short; no pre-landing keryx#97 run counts as S-016 evidence.

**Inventory (plan T1 step 3, four tracked searches, 2026-12-27):**
- grep-1 (`spec-quality` / `SPEC QUALITY`): 105 hits / 42 files — corroborated by probe.
- grep-2 (`(contract_level|scenario|surface|redundancy|ambiguity|open_question)_findings`): consumers = `SKILL.md` L61–174 + `docs/spec/spec-quality.md` L106–111 only (rest = point-in-time plan/spec text) → **no fixed-field consumer outside the T3 edit surface — the plan's fixed-field-consumer risk is closed.**
- grep-3 (pairings, both orderings): hook L34–35, SKILL.md §5 L91, Loop.md L52, Test.md L23/39 confirmed + **one off-list live hit: `docs/spec/test.md:74`.**
- grep-4 (`^### .*S-NNN` in machinery specs): zero — fresh IDs free.

**Corroboration + capability evidence:** explore probe session `DB4A5B52-436B-4E23-9E4A-4A67988CC8D9` (CC Zai, haiku:high) independently reproduced all four searches — same hit classes, same grep-4 zero, one flag (test.md:74, dispositioned below). Probe states: **"Read-only confirmed. No file-write/edit tool in this session's toolset"** — the dispatch surface exposes no writing role (§Phase 2 substitution record).

**Dispositions (path + anchor → decision + reason):**

*A — live enumerations, updated by the change-set:*
| path:anchor | decision |
|---|---|
| `.agents/workflows/Spec.md:27` — "…the redundancy, gap, ambiguity, and Open Question checks in Phases 3–5…" | updated by T2 (names the scan + Phase 2/4 location + both-directions sync obligation) |
| `docs/spec/spec.md:56` (shared-guidance Then) + `:149` (Shared Quality Criteria row) | updated by T2 per D7 (Then gains buy/reuse-first records, heading unchanged; sibling row appended) |
| `.agents/skills/spec-quality/SKILL.md` §5/§6/§8/§9 + Output L148–160 + Template L165–181 | updated by T3 (§5a check, `reuse_first_findings` after `surface_findings`, D3 block, D6 guards in §2/§6) |
| `docs/spec/spec-quality.md:106–111` (Quality Report table) | updated by T3 (`reuse_first_findings` row after `surface_findings`) |
| `.agents/hooks/spec-quality-reminder.py:32–35` (SPEC QUALITY rule prose) | updated by T4 ("buy/reuse-first scan records" after "goal- and surface-to-scenario coverage") |
| `docs/spec/spec.conformance.md` + `docs/spec/spec-quality.conformance.md` | rows appended by T2/T3 (D8 append-only; delta bullets; skill matrix gains superseding nine-field row) |

*B — live, decided unchanged (reasons recorded):*
| path:anchor | decision | reason |
|---|---|---|
| `.agents/workflows/Test.md:23,39` | unchanged | decided: Test gates scenario testability; the scan gates authoring — different discipline; pre-gate specs must remain consumable (spec Constraints) |
| `docs/spec/test.md:74` (probe flag — "Spec quality findings stop test generation" Given) | unchanged — grounded exclusion | dogfooded-spec mirror of the decided-unchanged Test.md lists (same testability discipline); editing it would change Test's gating contract (spec Non-Goal) and exceeds the changed-artifact ceiling (minimalism constraint 4) |
| `.agents/workflows/Loop.md:52` | unchanged | decided: pointer form inherits the new check as supporting input; blocker filters stay put |
| `.agents/skills/spec-plan-readiness/SKILL.md:34,52` | unchanged | decided: same supporting-input pointer reasoning (L34 "replace full single-spec review by spec-quality"; L52 "Use spec-quality when available as supporting input") |
| `docs/spec/spec.md:95` ("ambiguity and redundancy checks are complete" scenario) | unchanged | partial phase-sequence reference in the workflow's own spec, not the skill's check-list enumeration; outside D5/D7's edit list; minimalism ceiling |

*C — not enumerations (name/reference/wire only):* `.agents/rules/global.md:42` (names the Identifiable check only); `.agents/skills/README.md:12,105` (index row; loose adjectives); `.agents/workflows/Spec.md:7` + `.agents/workflows/README.md:9` + `docs/spec/backlog.dependencies.md:135` (generic "redundancy/gaps/ambiguity" wording — plan-adjudicated class); `docs/spec/spec-quality-reminder.md:11,43,46,61,76` (hook behavior description — does NOT quote the rule text; plan's verified claim confirmed by read); `.agents/hooks/README.md:10,19,72,92` (hook registry); `.agents/hooks/spec-accuracy-reminder.py:12,21,23` (sibling-ownership comments); `.codex/hooks.json:51`, `.opencode/plugins/repoprompt-hooks/index.mjs:14,169`, `scripts/install.sh:163,196,200,286` (hook wiring/registration); `.agents/hooks/spec-quality-reminder.test.mjs` (banner assertions — probe verified no enumeration strings; untouched per T4); `.agents/skills/review-quality/SKILL.md:43`, `spec-conformance/SKILL.md:3,43`, `track-work/SKILL.md:227`, `docs/spec/review-quality.md:26`, `spec-conformance.md:23`, `test-quality.md:26`, `spec-accuracy-reminder.md:11,24,25` (boundary pointers); `docs/spec/spec-quality.md:11,19,83` (the skill's own spec — canonical, not a copy; T3 edits only its planned anchors); `docs/spec/backlog.dependencies.md:43,65,111,147,177,206,207` (role/chain descriptions); `docs/spec/stale-artifact-counts.md:80,83` (inventory counts).

*D — point-in-time (dated evidence, never retrofitted):* `docs/plans/buy-reuse-first-scan-gate.md` (the plan itself); `docs/progress/backlog-*.md` (dated loop records); `docs/spec/*.conformance.md` historical rows (incl. the 8-field report row `spec-quality.conformance.md:29` — superseded by T3's new row, never rewritten; the stale "Phase 6" rows refreshed only via T2's delta note); `docs/spec/buy-reuse-first-scan-gate.md` (the issue spec — its Changed-artifacts table names the checks by design).

**T1 success criteria met:** identity verified; hook baseline green; every inventory hit carries exactly one anchored disposition with reason; S-NNN IDs confirmed free; porcelain shows only the owned progress doc.

## Review and escape ledger

- (pending — stable P0/P1 signatures, repeats, false positives/skips, core-issue/futility decisions)

## Validation and resume log

- **Toolchain (resolved once):** content repo — no build. Validation = markdown read-through + grep/diff probes + hook node suites.
  - Hook suites: `node --test .agents/hooks/<name>.test.mjs` (node v24.24.0; python 3.15.1 available; **no python unittest tests present** in .agents/hooks — the brief's "`python3 -m unittest discover` where present" clause yields to the node suites that are present: 10 `.test.mjs` files).
  - Full-suite sweep for final validation: `node --test` over every `.agents/hooks/*.test.mjs`.
  - All commands run with `git -C /Users/bala/Sites/repoprompt-workflows` (or cd-equivalent) from the worktree root; observed results recorded here, never expected results.
- Identity commands + results: `git rev-parse ee80e59:docs/spec/… = ef5e7acd`; `ee80e59:docs/plans/… = 038f3aaa`; worktree `hash-object` equals both; `merge-base --is-ancestor ee80e59 HEAD` → ok. Tree clean at entry apart from this progress doc.
- Inline readiness gate: PASS (§Phase 2); independent oracle verdict pending.

## Context exception log

- (pending — any orchestrator direct context read caused by insufficient delegate evidence)

## Oracle log

- **Readiness verdict — 2026-12-27, chat group `3966A77A-DAAA-48FB-9379-0C51DFB0471D`** (3 lanes: opus/medium `new-chat-3E4EFA`, opus/medium `new-chat-oracle-2-7B4621`, gpt-6.3-astra-medium `new-chat-oracle-3-912636`; routed per model-routing Review &amp; Refine — lead-lane override `claude_code__opus:medium` applied, lane 1 = opus). Question: independent go/no-go on tuple rpw-38/spec=ef5e7acd/plan=038f3aaa/cc=ee80e59 for T1–T5 (S-016/T6/T7 out of epoch by directive). **Verdict: 3/3 `implementable`, `spec_quality_verdict: ready`, `blocking_gaps: []`, first_safe_task T1.** Budget: 1 substantive readiness verdict consumed (1 permitted/tuple), 1 attempt (of 2).
  - Reconciliation: all lanes completed; no conflicts; merged non-blocking items (below).
  - Accepted into execution (recording/fixture-level, no contract change): (1) **live-exposure record extended** — the UNBOUND waiver exposes not just T4's hook but T2's `Spec.md` and T3's `SKILL.md` edits to any runtime whose workflow/skill symlinks resolve to this checkout (installer symlinks workflows/skills per AGENTS.md); the T2→T3 mid-mirror window is kept short; no pre-landing keryx#97 run counts as S-016 evidence. (2) **T3 defect catalog implements the strict reading** — an Open Question never substitutes for a disposition (per plan T3 catalog + D3 `**Record.**`). (3) **T5 fixture correction** — the remove-vacuity-statement variant derives from the vacuous draft (variant B); the false-statement variant adds a statement to a record-bearing draft; additionally record the baseline's own review (adequate non-vacuous records → `reuse_first_findings: []` AND `verdict: ready`) as S-010 successful-branch evidence without waiting for T6. (4) **T3 validation adds an explicit label-order check** (ascending line numbers), not just count = 5.

## Amendment ledger

- (pending — stable amendment ID, issuer, classification, affected scope/actions, before/after authorization revisions, status, timestamp, grep/diff evidence)
