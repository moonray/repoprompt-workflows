# Loop progress — rpw#39 runtime support tiers (epoch e1)

Owned progress path (authorized under authorization revision 1; NEW file — the spec's S-006-equivalent boundary concerns pre-existing records only).
Lineage: moonray/repoprompt-workflows#39 "Runtime support policy: Claude Code + Codex first-class; opencode/pi best-effort".
Invocation: orchestrated — escalation principal is the Backlog orchestrator; no end-user asks; terminal blocked/handoff reports go to the orchestrator; steer only after live paused.

## Metadata

- lineage: rpw#39
- epoch: e1 (predecessor_handoff: none)
- invocation_mode: orchestrated
- state: completed (released by orchestrator steer 2026-12-24; epoch e1 closed)
- pipeline_phase: completed (released; landing, close, and status changes owned and executed by the Backlog layer)
- worktree: /Users/bala/Sites/.repoprompt-worktrees/repoprompt-workflows/rp-worktree-backlog-39-runtime-support-tiers-6e1af5f5-a8304798
- branch: backlog/39-runtime-support-tiers (verified: git rev-parse --abbrev-ref HEAD)
- base_sha: d5ab7a3 (verified reachable from HEAD)
- implementation_base_sha (START): e7a311b (== current HEAD at init)
- contract_commit: e7a311b (spec d582249 → plan e7a311b)
- spec: docs/spec/runtime-support-tiers.md @ blob 80b6b7799457ce207c1a6caf7e8849c2fb7e0626 (verified: index == ls-tree e7a311b == worktree hash-object)
- plan: docs/plans/runtime-support-tiers.md @ blob 33dd3be96c5664e2e98a7d3dcda085d895959e20 (same triple verification)
- tuple_key: #39:spec=80b6b779;plan=33dd3be9;base=d5ab7a3
- authorization: revision 1 — issuer backlog-wizard (operator "defaults" reply, 2026-12-24); effective_at 2026-12-24; git_scope=repoprompt-workflows tree + this worktree; contract_maintenance=workflow-only; contract_publication_scope=with-issue-only; doc_edits=true; issue_scope=[rpw#37, rpw#39, keryx#102]; conformance_acceptances=none; stop=false; granted_at 2026-12-24
- responsibility: preparation=backlog(done); deterministic_readiness=backlog(done); independent_readiness=loop; implementation_evidence=loop; publication=backlog; landing=backlog; status_close=backlog; replacement=backlog; cleanup=backlog
- constraints_source: orchestrator brief constraints field (orchestrated mode) + repo hard rules (.agents/rules/global.md + AGENTS.md, loaded at session level)
- oracle: up, 3-lane group, degraded_ok=false → oracle readiness verdict mandatory; route per model-routing (Review & Refine lead-lane override claude_code__opus:medium for critiques)
- user_testing: N/A per brief — no UI surface in this issue (recorded)
- toolchain (resolved once): no test suite — doc-only change; validations are the plan's grep/read-back/git-diff commands with exact Pass criteria, run verbatim; no installer run of any kind
- maintenance_outcome: committed_complete — implementation commits 1b75180 (policy docs) + 4c8e03a (conformance matrix); terminal closeout commit = this progress-doc commit (HEAD at persist). Implementation commit range: e7a311b..HEAD(at persist). No push/PR/merge/issue-status changes performed (orchestrated boundary: publication, landing, status_close, cleanup all belong to Backlog).

## Topology (unbound session)

RPCE cannot bind this session to a repoprompt-workflows worktree (primary-root-only binding, observed 2026-12-24). Consequences:

- ALL writes/commits via shell git in the assigned worktree only. RPCE file tools never touch repoprompt-workflows paths — they resolve against the MAIN checkout (/Users/bala/Sites/repoprompt-workflows), the wrong tree.
- Reads pinned via `git -C <WT> show` / direct worktree shell access; main-checkout reads are same-base and safe.
- Worktree branch verified before any write (see Metadata).

## Delegation capability

- read-only exploration (agent_explore children): available (not yet needed — plan pins insertion points; Task 0 is a read-back preflight the orchestrator runs as gate evidence)
- write-capable implementation delegate (engineer/pair): UNAVAILABLE in this session topology — RPCE exposes only read-only explore children; no write-capable agent surface. Per the orchestrator topology directive ("Author file content via heredoc/python in <WT>"), implementation authorship is session-owned; recorded here as a capability constraint, not a silent substitution.
- independent review (oracle): available — routed per model-routing (Review & Refine lead-lane override claude_code__opus:medium). The coordinator never self-reviews its authored work; reviews go to oracle.
- user testing: N/A (no UI surface)

## Pre-existing dirtiness snapshot (before any write)

git status --porcelain=v1 at init: EMPTY — worktree clean at HEAD e7a311b. No pre-existing dirty paths; nothing blocks Implement mode.

## initialization_complete

- 2026-12-24, epoch e1, orchestrated mode
- worktree/branch/base: verified above
- pre-existing dirtiness: none (snapshot above)
- constraints + source: persisted verbatim below (brief constraints field rev 1)
- authorization revision: 1 (persisted above)
- responsibility owners: persisted above
- spec/plan paths + blobs: known and verified above; full contract reads follow this record
- contract identity: contract_commit e7a311b; tuple_key #39:spec=80b6b779;plan=33dd3be9;base=d5ab7a3

## Constraints (orchestrator brief, authorization revision 1 — verbatim)

- Pathspec-scoped commits only.
- No second compatibility matrix or tier table anywhere.
- No installer/hook/shim/generated-file changes (Non-Goal).
- No edits to pre-existing dated records — this NEW progress doc and the NEW conformance matrix are the authorized exceptions (explicitly authorized rev 1; the spec's S-006-equivalent boundary concerns pre-existing records only).
- No issue status/label changes (outer Backlog layer owns them).
- No push/PR/merge — stop at merge_ready; the Backlog layer lands.
- Spec-index row (docs/spec/README.md) is landing-layer-owned per plan Task 3 — record it Not-built/landing-layer-owned in the matrix's unreconciled set; do not edit the index.
- Sibling rpw#37 runs concurrently in another worktree (stale-count corrections across README.md, AGENTS.md, .agents/hooks/README.md, docs/README.md). Insertions are line-local: one table row as first body row under the compat separator; one definitions block between table and **Standards**; one hooks subsection before `## Scope: repo-scoped vs global`. The flagged overlap point is README.md:213 compat Hooks row — the opencode cell is #37's wiring correction; tier wording stays out of that cell. Never take a whole file or table from either branch.
- Tasks 1+2 commit as ONE commit (plan D4); the matrix commits separately.
- Follow every validation command + Pass criterion in the plan verbatim — insertion-only edits, --unified=0 patch proofs, exact path-set diffs vs d5ab7a3 and vs START.
- No AI-attribution lines in commit messages (repo hard rule).

## Readiness (Phase 2)

### Immutable identity (verified 2026-12-24)

contract_commit e7a311b; spec docs/spec/runtime-support-tiers.md @ blob 80b6b7799457ce207c1a6caf7e8849c2fb7e0626; plan docs/plans/runtime-support-tiers.md @ blob 33dd3be96c5664e2e98a7d3dcda085d895959e20; tuple_key #39:spec=80b6b779;plan=33dd3be9;base=d5ab7a3; implementation_base_sha (START) e7a311b. All verified in the init preflight: index == ls-tree e7a311b == worktree hash-object for both documents; d5ab7a3 and e7a311b reachable from branch HEAD; worktree clean at e7a311b.

### Inline readiness gate result: implementable (no blockers)

- Inputs: both documents readable at pinned blobs; spec Open Questions: "None."
- Scenarios S-001..S-008: stable unique IDs, Given/When/Then, observable Then outcomes (documentation read-backs).
- Proposed Surface: documentation artifacts only (README.md tier row + definitions block; hooks README note; spec + index row; conformance matrix) — sufficient to implement and validate; no API/tool surface to spec further.
- Plan: ordered tasks 0-3, per-task files, validation commands with exact Pass criteria, dependency order (0 gates; 1 and 2 independent; 3 depends on 1+2), commit shape D4 (tasks 1+2 one commit; matrix separate), risks/rollback (multi-file rollback order; sibling #37 line-local strategy; base-drift landing handoff).
- Bidirectional coverage: every scenario has a task (mapping below); no scenario is left unimplemented; Task 0 is the read-only gate, Task 3 the audit — both carry scenario lineage via the tasks they gate/audit.
- Spec-plan consistency: no behavioral contradictions found. One explicit authority boundary, not a contradiction: the spec-index Proposed Surface row (docs/spec/README.md) is landing-layer-owned — plan Task 3 records it Not-built/landing-layer-owned in the matrix's unreconciled set (matches the orchestrator brief constraint; the implementer has no authority to waive a Proposed Surface element).
- Toolchain match: no test suite exists; validations are the plan's grep/read-back/git-diff commands with exact Pass criteria — consistent with a doc-only change in this repo.

### Task-to-scenario map (from plan, verified)

S-001 -> Task 1a (README Support tier row); S-002 -> Task 1b (first-class bullet + hooks-README link); S-003 -> Task 1b (best-effort bullet); S-004 -> Task 1b (framing sentence + not-removal bullet); S-005 -> Task 1b (portable-floor bullet); S-006 -> Task 1b (installer bullet); S-007 -> Task 2 (hooks README note); S-008 -> Task 1b (scope bullet). Task 3 audits S-001..S-008 + all Proposed Surface rows; Task 0 gates entry.

### Scenario-to-validation map (doc-only: filesystem/content read-back layer)

- S-001: exact tier-row grep count 1 + section read-back (plan Task 1 validation).
- S-002: block phrase greps ("guaranteed and tested", "verified on Claude Code and Codex before landing", "oracle/spec/planning/verification") + read-back non-contradiction vs hooks README facts.
- S-003: phrase greps ("not knowingly broken", "no new parity work is owed", "never blocks or gates").
- S-004: phrase greps ("not removal", "different subsets of the machinery").
- S-005: phrase greps ("runtime-agnostic", "no backend-specific behavior").
- S-006: phrase greps ("installer behavior is unchanged", "nothing is withheld or gated by support tier").
- S-007: hooks-note heading count 1 + phrase greps + awk no-table check + read-back (plan Task 2 validation).
- S-008: phrase greps ("four driven runtimes", "portable skills surface", "not a driven runtime") + read-back of the dash-cell explanation.

first_safe_task: Task 0 (read-only preflight), then Task 1 — matches plan and orchestrator brief.

### Oracle readiness verdict

Budget key persisted BEFORE transport: readiness — 1 substantive verdict / 2 attempts permitted per contract tuple #39:spec=80b6b779;plan=33dd3be9;base=d5ab7a3.

Transport log:
- Attempt 1 (in-session MCP ask_oracle, new_chat, model override claude_code__opus:medium) REFUSED BEFORE TRANSPORT: "Tool 'ask_oracle' is only available during discovery or agent mode runs" — this session is not an RPCE agent-mode run. Deterministic mode error, not oracle downtime; no budget consumed (nothing transported). Per retry discipline: no unchanged retry. Per absence-claims rule: alternate channels probed before declaring unreachable.
- Roster verified live via app_settings: models.planning_model=codex_custom_gpt-6.2-sol-high; models.additional_oracle_models=[2 items] — the brief's 3-lane group is configured and up; only this session's tool surface is mode-gated.
- Channel 2 (in progress): rpce-cli (verified present, /usr/local/bin/rpce-cli) exposes ask_oracle first-class from the shell (chat/plan/review aliases; model= override). Two windows exist (window 1 keryxsolutions — active tab is the Backlog orchestrator's; window 2 personal — active tab is sibling Loop #40's), so the consult runs in a NEW scratch compose tab created in window 1 and targeted explicitly by uuid for the single call — never inside another session's tab context. Babysat in-turn, bounded, to a terminal response; scratch tab closed after. degraded_ok=false — if no channel reaches the oracle, orchestrated mode returns a terminal blocked report to Backlog.

- Attempt 2 (rpce-cli ask_oracle against a NEW scratch compose tab context 9A1A6655-EE50-4CCC-A0DA-53B22F8D55B5, window 1, same payload + override) REFUSED BEFORE TRANSPORT with the identical mode error: the ask_oracle gate is session-kind-level (discovery or agent-mode runs only), not tab-context-level; a compose tab is not an agent-mode run. No budget consumed (nothing transported). Deterministic — no retry of direct ask_oracle in any form.
- Channel 3 candidates: (a) context_builder response_type=question — the sanctioned discovery-run oracle consult; routing depends on exposed oracle preset; (b) agent_run courier via rpce-cli — a true agent-mode child session whose single job is the ask_oracle call with the exact Review & Refine lead-lane override claude_code__opus:medium on the 3-lane group; babysat to terminal state in-turn via agent_run wait/poll; relay verifiable against the courier transcript via agent_manage get_log.

(Verdict DELIVERED 2026-12-24 via channel 4 below.)

### Oracle readiness verdict — DELIVERED (transport attempt 1 of 2 on the readiness key)

- Working channel: oracle_send (the general-session oracle tool — NOT the agent-mode-gated ask_oracle) after bind_context to the scratch tab 9A1A6655-EE50-4CCC-A0DA-53B22F8D55B5. New chat, model override claude_code__opus:medium (lane 1 lead = opus, confirmed in the lane header), full 3-lane group, mode chat, foreground.
- Lanes: opus@claudeCode medium (lead, chat new-chat-166B0E), opus@claudeCode medium (chat new-chat-oracle-2-4FD6B7), gpt-6.3-astra-medium@codex (chat new-chat-oracle-3-40B01C). Oracle group D242ADD2-6D30-4EF7-A5F9-27E3C3E256CB. All 3 lanes completed.
- Budget accounting: readiness key consumed 1 substantive verdict / 1 transport attempt (of 2 permitted). The two pre-transport refusals consumed nothing.
- Lane verdicts: lanes 1-2 (opus): implementable, no blocking gaps, spec_quality ready. Lane 3 (astra): blocked on two claimed plan gaps.

Reconciliation (evidence-checked per the group's reconciliation contract):

- Lane-3 gap A ("Task 1 requires 15 phrase checks but the supplied plan does not enumerate them") — REJECTED with evidence: an artifact of the consult's CONDENSED inline rendering of the plan, not of the contract. The pinned plan blob 33dd3be9 Task 1 validation block enumerates all 15 phrases verbatim: 'guaranteed and tested', 'verified on Claude Code and Codex before landing', 'oracle/spec/planning/verification', 'not knowingly broken', 'no new parity work is owed', 'never blocks or gates', 'not removal', 'different subsets of the machinery', 'runtime-agnostic', 'no backend-specific behavior', 'installer behavior is unchanged', 'nothing is withheld or gated by support tier', 'four driven runtimes', 'portable skills surface', 'not a driven runtime'. The gate is fully reproducible from the plan; implementation runs the plan's command verbatim.
- Lane-3 gap B ("START assigned as a shell variable but referenced literally; durability across invocations unstated") — ACCEPTED as an operational note, not a contract defect: the plan's own Task 0 comment instructs "record the SHA literally — later tasks re-use it". Execution substitutes the literal e7a311b in every comparison (this orchestrator's Bash invocations share no env anyway). All three lanes converge on the same remedy.
- Lane-2 note: extend the one-physical-line rule to the hooks note's grepped phrases (wrapped prose would produce a false MISSING) — ACCEPTED as Task 2 authoring guidance.
- All-lane consensus: the index-row deferral is sound and NOT a readiness blocker; it blocks #39 CLOSURE until the landing layer lands the row and refreshes the matrix — matches the orchestrator brief.
- All-lane consensus: Task 0 must independently verify SHAs, clean tree, and anchors (the lanes reviewed supplied text, not the repo) — Task 0 does exactly that.

RECONCILED READINESS VERDICT: implementable. Inline gate: implementable. Oracle: implementable (2/3 lanes directly; lane 3's gaps rejected-with-evidence / accepted-as-operational-note). PHASE 2 GATE PASSED. first_safe_task: Task 0.

Scratch tab 9A1A6655-EE50-4CCC-A0DA-53B22F8D55B5 and the three oracle chats are RETAINED for the Phase 6 closeout review (which will continue the lead chat with the implementation diff); cleanup deferred to end-of-run.

## Task ledger

| task | source plan item | files | owner | validation | status | evidence |
|---|---|---|---|---|---|---|
| T0 | Task 0 — read-only preflight | (none — read-only) | orchestrator | plan Task 0 commands | done | preflight PASS + disclosed anchor-grep finding (validation log 2026-12-24) |
| T1 | Task 1 — README tier row + **Support tiers** definitions block (S-001–S-006, S-008) | README.md | session-authored (capability note) | plan Task 1 commands | done | all criteria green; commit 1b75180 (validation log 2026-12-24) |
| T2 | Task 2 — hooks README `### Runtime support tiers (#39)` note (S-007) | .agents/hooks/README.md | session-authored | plan Task 2 commands | done | all criteria green; commit 1b75180 (validation log 2026-12-24) |
| T3 | Task 3 — conformance matrix + doc-only scope proof | docs/spec/runtime-support-tiers.conformance.md + this doc | orchestrator (+ oracle review) | plan Task 3 commands | done | all suite checks green; matrix commit 4c8e03a; review findings SIG-1..3 fixed, SIG-4 rejected-with-evidence (see Review and escape ledger) |

Commit structure (plan D4): T1+T2 = one commit; T3 matrix (+ final progress) commits separately.

## Validation log — Task 0 / RED (2026-12-24)

- Task 0 (read-only preflight) PASS: repo root + branch backlog/39-runtime-support-tiers verified; porcelain = only the owned progress path (authorized dirt; nothing unexpected); START=e7a311b636871768aef0aceb0a630c1be56d5b7a recorded literally; d5ab7a3 ancestor-ok; HEAD:spec blob 80b6b779; name-only d5ab7a3..START = exactly the two contract docs; targets-at-base (README.md + .agents/hooks/README.md byte-identical to d5ab7a3); anchors: compat header 207, **Runtime compatibility** 205, hooks #2@22 / #49@30 / ## Scope@36; sed read-backs confirm the table (header 207, separator 208, Hooks row 213 "not yet supported", **Standards** 215, **License** 217) and the hooks runtime-support region (Codex --attest-vetted attestation; opencode session.idle non-blocking).
- Task 0 DISCLOSED FINDING (plan-command defect, non-blocking): the plan's anchor grep '^\*\*Standards\*\*$' is end-anchored and can never match the actual line '**Standards** — skills follow…' (bold label + content on one line). The target did NOT drift (byte-identical to base) — the pattern is mis-specified. Anchor verified instead by read-back + prefix grep '^\*\*Standards\*\*' -> single hit at 215. Task 1/2/3 validation patterns are unaffected (their sed range patterns are non-anchored and match the real line). To be reported at closeout.
- RED (pre-edit): tier-row grep count 0 (exit 1); **Support tiers** block extraction length 0; hooks note heading count 0 (exit 1). Absence confirmed for the right reasons.
- Hooks README remainder (36-120) read for wording grounding: "pi hooks not yet supported" is NOT stated anywhere in the hooks README — it is documented in the ROOT README compat table (Hooks row pi cell, line 213). Task 2's note therefore cites "documented above" only for opencode's session.idle fact (documented in the #2 subsection) and attributes the pi fact to the root README's compatibility table. Keeps S-007's non-contradiction clause honest.

## Validation log — Tasks 1+2 GREEN + D4 commit (2026-12-24)

- Task 1 (README.md) PASS, all plan criteria: tier-row grep count 1; block extraction: zero MISSING across all 15 enumerated phrases; section read-back confirms the row as first body row under the separator (all existing rows untouched) and the **Support tiers** block between table and **Standards** with blank-line separation, one bullet per concern, each on one physical line; git diff --unified=0 d5ab7a3 = exactly two insertion hunks (@@ -208,0 +209 @@ row; @@ -214,0 +216,8 @@ block) and nothing else; numstat 9 0; --check silent. Wording guard held: the full-hook-wiring claim defers per-runtime wiring facts to the .agents/hooks/README.md link; no contradiction of Codex's --attest-vetted path, opencode's non-blocking Stop, or pi's unsupported hooks.
- Task 2 (.agents/hooks/README.md) PASS, all plan criteria: heading count 1; note extraction: zero MISSING across all six phrases; awk table-row count 0 with exit 0 (no second matrix); note read-back consistent with the #2/#49 subsections and Task 1's definitions — "documented above" cites only opencode's session.idle fact; the pi fact is attributed to the root README's compatibility table (the hooks README nowhere states pi-hooks-unsupported); git diff --unified=0 = exactly one insertion hunk (@@ -35,0 +36,4 @@); numstat 4 0; --check silent.
- Sibling-#37 overlap discipline: line-local insertions only; the compat Hooks row (now line 214) untouched; no whole-file or whole-table takes.
- D4 COMMIT: 1b75180 (1b7518083dbaa11ab2fac35d5e1d126e48543de2) — "runtime-support-tiers: support-tier policy docs for #39"; staged set verified exactly {README.md, .agents/hooks/README.md} before commit; 2 files, 13 insertions, 0 deletions; parent e7a311b. Implementation commit range: e7a311b..1b75180.
- Post-commit tree: only the owned progress doc untracked (expected).

## Validation log — Task 3 matrix authored (2026-12-24)

- Spec-index row check: grep -nF 'runtime-support-tiers.md' docs/spec/README.md -> no match (exit 1) at implementation time, as the plan expects. Recorded Not-built, owner: landing layer, under unreconciled with the full acceptance record (rationale, principal Backlog orchestrator, auth_revision 1, timestamp 2026-12-24) in the matrix.
- Scope proofs (pre-commit run; re-run post-commit per plan): SCOPE-EXCLUDE-PASS (git diff --exit-code d5ab7a3 -- . ':(exclude)README.md' ':(exclude).agents/hooks/README.md' ':(exclude)docs/'), SCOPE-DIRECT-PASS (scripts/ .codex/ .opencode/ '.agents/hooks/*.py'), CONTRACT-UNTOUCHED-PASS (spec+plan vs e7a311b).
- Matrix authored at docs/spec/runtime-support-tiers.conformance.md with line numbers computed live from the files (row 209, block 216-223, Standards 224, note 36-39, Scope 40); all 8 scenario IDs + audited/unreconciled labels grep-verified.
- Cosmetic artifact fixed before review: one evidence cell rendered 'README.md:[224]' from an unindexed list interpolation -> corrected to 'README.md:224'.
- Next: single oracle review engagement (continuation of readiness lead chat new-chat-166B0E) covering the implementation commit 1b75180 + the matrix draft; then matrix commit + full Task 3 validation suite.

## Review and escape ledger (epoch e1)

- Oracle review engagement (2026-12-24): continuation of the readiness lead chat new-chat-166B0E (re-ran all 3 lanes); 3/3 lanes completed; verdict "findings". Budget accounting: this was verdict 2 of the orchestrated lineage ceiling (2 verdicts / 4 attempts; used 2/2 verdicts, 2/4 attempts) — ordinary oracle work for this lineage is now EXHAUSTED; no further oracle transport without new authorization.
  - SIG-1 (P1; lanes 1+2+3 unanimous; task T3): "unreconciled index-row entry labeled accepted-with-reason reads as a waiver the plan withholds". Disposition: FIXED — entry reworded to "to-fix; owner: landing layer; NOT waived" with the conformance_acceptances: none grounding (the lanes' prescribed remedy applied verbatim); read-back verified. Corroborated by the brief's own authorization field (conformance_acceptances: none). Fresh-oracle revalidation unavailable (budget exhausted, disclosed) — independent revalidation rides the landing layer's mandated pass (plan Landing handoff re-runs the read-backs and refreshes the matrix).
  - SIG-2 (P2; lanes 1+2; task T3): "Non-Goals evidence cites a pre-commit run plus a future re-run instead of a recorded result". Disposition: FIXED — cell reworded to the observed pre-commit result + cross-reference to this progress doc; the post-commit re-verification has since been OBSERVED and recorded (SCOPE-EXCLUDE-PASS + SCOPE-DIRECT-PASS in the Task 3 suite).
  - SIG-3 (P2; lane 2; task T3): "removal/deprecation Non-Goal missing from the audited row". Disposition: FIXED — added with evidence (README.md:218 shims stay shipped; README.md:219 no runtime dropped or deprecated).
  - SIG-4 (P2; lane 3; task T3): "contract-immutability command abbreviated without pathspec". Disposition: REJECTED WITH EVIDENCE — the abbreviation existed only in the review-request inline rendering; the committed matrix's spec row carries the full pathspec command (verified by grep at matrix line 22). Same class as the readiness lane-3 gap A: an inline-rendering artifact, not a defect of the artifact under review.
  - Lane-2 confirmation request (#49 text not supplied at review): satisfied — explicit read-back of hooks README lines 28-41 (#49 subsection adjacent to the new note): no contradiction; the note speaks only to hook-change verification policy and does not touch SessionEnd wiring.
  - Scenario conformance: 8/8 Conforms, unanimous across all three lanes. Unsupported claims in the landed README/hooks text: none found by any lane.

## Validation and resume log

- 2026-12-24 identity preflight (init): branch=backlog/39-runtime-support-tiers; HEAD=e7a311b; status clean; index/ls-tree/hash-object triple-match for spec blob 80b6b779 and plan blob 33dd3be9; d5ab7a3 + e7a311b reachable from HEAD.
- Resume instruction (if session dies mid-run): worktree/branch as in Metadata; read this doc's Task ledger + Validation log for the last safe checkpoint; re-verify branch/HEAD via `git -C <WT> rev-parse --abbrev-ref HEAD && git -C <WT> status --porcelain=v1` before any write; continue from the first pending task; validation commands live in the plan at docs/plans/runtime-support-tiers.md (blob 33dd3be9 — reject any drift from that blob).

## Validation log — Task 3 GREEN + closeout (2026-12-24)

- Matrix commit: 4c8e03a ("runtime-support-tiers: conformance matrix for #39 (S-001–S-008 audited; index row Not-built, landing-layer-owned)") — staged set verified exactly {docs/spec/runtime-support-tiers.conformance.md}; 1 file, 41 insertions.
- Task 3 validation suite (verbatim, START literal e7a311b) — ALL PASS:
  - matrix gates: 8/8 scenario IDs + audited/unreconciled labels present (MATRIX-GATES-PASS).
  - path set vs d5ab7a3 — EXACTLY: .agents/hooks/README.md, README.md, docs/plans/runtime-support-tiers.md, docs/spec/runtime-support-tiers.conformance.md, docs/spec/runtime-support-tiers.md.
  - path set vs START e7a311b — EXACTLY: .agents/hooks/README.md, README.md, docs/spec/runtime-support-tiers.conformance.md (no docs/spec/README.md in the implementation delta — the index row is correctly absent, landing-layer-owned).
  - CONTRACT-UNTOUCHED-PASS (spec+plan vs e7a311b); SCOPE-EXCLUDE-PASS; SCOPE-DIRECT-PASS (post-commit observed — completes the matrix's cross-referenced evidence); git status = only the owned progress doc untracked; git diff --check d5ab7a3 silent; full matrix read-back clean.
- Document-skill dry-run equivalent (Phase 6 #9): the change set IS documentation; affected docs = the two changed files; no code-behavior changed, so no code-mode drift is possible; doc-vs-ground-truth consistency was checked by (a) the plan's read-back criteria (Tasks 1-2), (b) the conformance matrix (spec-vs-implementation, every section), (c) the oracle review's unsupported_claims pass (zero found), (d) the #2/#49 adjacency read-backs. No further doc edits proposed.
- user_testing: N/A per brief (no UI surface in this issue) — recorded, not silently skipped.
- CI: no push performed (orchestrated boundary) — no CI observation due.
- Amendments: none received during epoch e1.
- Retained resources (disclosed; cleanup owner: Backlog per responsibility map): scratch compose tab "rpw39-readiness-oracle" (context 9A1A6655-EE50-4CCC-A0DA-53B22F8D55B5, window 1) holding the three oracle chat transcripts (new-chat-166B0E, new-chat-oracle-2-4FD6B7, new-chat-oracle-3-40B01C; group D242ADD2-6D30-4EF7-A5F9-27E3C3E256CB). Retained because closing the tab's effect on chat-transcript persistence is unverified and those transcripts are the readiness/review evidence of record; this session's MCP connection remains bound to that tab (harmless — same workspace roots). /tmp/rpw39-readiness-oracle-payload.json is disposable scratch.
- Resume/steer: epoch e1 persists live paused at merge_ready; steer only from the orchestrator. If this session dies, the paused state is stale and a new epoch is required per the Loop lifecycle; the worktree/branch/commits recorded here are the durable record.

## Release record — epoch e1 completed (2026-12-24)

Orchestrator steer (Backlog landing layer, 2026-12-24) released the loop after verification (orchestrator attestation):

- All finding dispositions confirmed as left: SIG-1 fix (to-fix/not-waived) correct; SIG-4 rejection accepted on the supplied evidence; the Task-0 grep end-anchor plan-command defect noted for the record (read-back compensation endorsed).
- Landing executed by the Backlog layer: landing merge 0c769a2 ("Runtime support tiers: mark CC+Codex first-class, opencode/pi best-effort (Refs #39)"), closing commit 1d5f7a3 ("Runtime support tiers: land spec-index row + conformance refresh (Fixes #39)") on local+origin main — spec-index row landed (linked #39, status active), spec frontmatter draft→active, matrix index-row entry refreshed to Conformed with landing evidence, unreconciled cleared, landing record appended; GitHub auto-close fired; track-work close reconciled (already-closed with landed evidence); close comment issues/39#issuecomment-8048243231.
- Landing-layer revalidation re-run on landed main (at 0c769a2 and again after the closing commit): exact-row grep, phrase checks, heading count — all pass.
- Oracle budget discipline honored (2/2 exhausted, disclosed); the retained scratch tab (oracle transcripts of record) noted for the operator in the rollup.

Corroboration by direct observation at finalization time (read-only reads of the main checkout, 2026-12-24):

- main log: 1d5f7a3 → 0c769a2 → 233ff2f → 4c8e03a — this loop's full commit chain is on main.
- 1d5f7a3 stat: docs/spec/README.md +1, docs/spec/runtime-support-tiers.conformance.md +23/-4, docs/spec/runtime-support-tiers.md status line changed.
- docs/spec/README.md:16 carries the index row: "[Runtime Support Tiers](runtime-support-tiers.md)" linked to #39, status active.
- README.md tier-row grep count 1 and hooks-note heading count 1 on main.
- docs/spec/runtime-support-tiers.md frontmatter status: active.
- Matrix on main: index-row entry Conformed with landing evidence; the unreconciled section reads "None"; a landing record section is present.
- This loop's worktree stands at HEAD 233ff2f, tree clean.

Lifecycle closure: state `completed` — not steerable; no resume instruction. The worktree/branch and the retained scratch tab (context 9A1A6655-EE50-4CCC-A0DA-53B22F8D55B5, oracle transcripts of record) are left for the Backlog cleanup lane. This release-record commit is the epoch's terminal artifact.

## Context exception log

(empty — appended if a gate decision ever requires direct orchestrator context beyond delegate evidence)
