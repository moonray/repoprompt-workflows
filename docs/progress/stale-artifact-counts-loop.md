# Loop progress — stale-artifact-counts (rpw#37)

- **Lineage:** moonray/repoprompt-workflows#37 — Fix stale artifact counts in READMEs (hooks/slash/workflows)
- **Epoch:** e1 (fresh loop, predecessor_handoff=none)
- **Invocation mode:** orchestrated — escalation principal: Backlog orchestrator; NEVER ask end-user; terminal blocked/handoff reports go to Backlog; steer only on live `paused`.
- **Lifecycle state:** live — pipeline phase: `initialize`
- **Maintenance outcome target:** committed_complete

## Authorization (persisted)

- revision 1; issuer: backlog-wizard (operator "defaults" reply, 2026-12-24); granted_at/effective_at: 2026-12-24
- git_scope: repoprompt-workflows tree + this worktree; contract_maintenance: workflow-only; contract_publication_scope: with-issue-only
- doc_edits: true; issue_scope: [rpw#37, rpw#39, keryx#102]; conformance_acceptances: none; stop: false
- **Responsibility:** preparation=backlog(done) · deterministic_readiness=backlog(done) · independent_readiness=loop · implementation_evidence=loop · publication/landing/status_close/replacement/cleanup=backlog
- **S-006 authorization recorded (revision 1, 2026-12-24):** the NEW progress doc (this file) and the NEW conformance matrix are authorized exceptions to the dated-record no-edit rule — S-006 forbids editing PRE-EXISTING dated records only.

## Worktree / branch / topology

- WT: `/Users/bala/Sites/.repoprompt-worktrees/repoprompt-workflows/rp-worktree-backlog-37-stale-artifact-counts-ed937049-0d05a47a`
- Branch: `backlog/37-stale-artifact-counts` (verified via `git rev-parse --abbrev-ref HEAD`)
- HEAD at init: `5a77fc9df7b4d37a438ca2ee66f00d6c621468eb` = contract_commit = implementation_base_sha (START per plan T1)
- base_sha (pinned): `d5ab7a3`; `d5ab7a3..HEAD` contains exactly: `5a77fc9` (plan prep), `b652797` (spec prep)
- **Topology:** RPCE session UNBOUND (primary-root-only binding, observed 2026-12-24). ALL writes/commits via shell `git -C $WT`; file content authored via heredoc/python in $WT. RPCE file tools NEVER touch rpw paths. Contract reads at exact blobs via `git -C $WT show`.

## Pre-existing dirtiness snapshot (at init)

- `git status --porcelain=v1` output: EMPTY — worktree clean at 5a77fc9. No pre-existing dirty or untracked paths.

## Constraints source (read before initialization_complete)

- Orchestrated brief constraints field (revision 1) + loaded global rules (`.agents/rules/global.md`, runtime-loaded) + repo AGENTS.md at blob `995d00543841d743d84d24ea8c30aa442deada9c` (HEAD). Applicable repo-AGENTS points for this run:
  - content repo, no build/test suite — verify by reading changed markdown end-to-end, grep cross-references, `git diff`;
  - never hand-edit between vendored BEGIN/END markers (maintainability-review lens);
  - never renumber stable identifiers (S-NNN);
  - don't weaken a gate or skip validation to make it pass.
- Brief hard constraints: pathspec-scoped commits only (one per task; T1 read-only); `scripts/install.sh` + hooks/workflows/skills/slash commands are fixed input — record-and-hand-off defects, never fix; NEVER execute install.sh in any mode incl. `--dry-run`; no issue status/label changes; no push/PR/merge — stop at merge_ready; no edits to pre-existing dated records (S-006) except this NEW progress doc + NEW conformance matrix.
- **Sibling rpw#39 (concurrent, separate worktree):** its edits are the README compat-matrix `Support tier` row, `**Support tiers**` block, and a hooks-README `### Runtime support tiers (#39)` subsection. Overlap point README.md:213 (compat Hooks row, opencode cell) is MINE as a wiring claim; tiers stay #39's. Keep every hunk line-local; never take a whole file or table from either branch.
- user_testing: N/A — no UI surface in this issue (per brief; recorded).
- Oracle: up, 3-lane group, degraded_ok=false; route per model-routing; Review & Refine lead-lane override `claude_code__opus:medium` for critiques.

## Contract identity (verified at init)

- Spec: `docs/spec/stale-artifact-counts.md` @ blob `6d17e2cf836634a25198df723eed3d1705ded33d` — verified at HEAD.
- Plan: `docs/plans/stale-artifact-counts.md` @ blob `f4086e40b0e820779cf12b5fc3ebf381b72307ed` — verified at HEAD.
- contract_commit: `5a77fc9` (spec `b652797` → plan `5a77fc9`); reachable from branch (`merge-base --is-ancestor` exit=0; HEAD == 5a77fc9).
- tuple_key: `#37:spec=6d17e2cf;plan=f4086e40;base=d5ab7a3`; base_sha=`d5ab7a3`; implementation_base_sha=`5a77fc9`.
- Both paths tracked + clean (porcelain empty; blobs at HEAD equal brief blobs; worktree content equals blobs).

## Oracle budgets (persisted before transport)

- Readiness key `#37:spec=6d17e2cf;plan=f4086e40;base=d5ab7a3`: 1 substantive verdict / 2 attempts.
- Ordinary-oracle lineage ceiling (orchestrated): 2 verdicts / 4 attempts. Planned allocation: 1 consolidated independent review of the full task diff; 1 held in reserve for post-fix revalidation.
- Classification per stable signature: 1 verdict / 2 attempts; lineage cap 3/6.

## initialization_complete

- Recorded 2026-12-24T22:06:13Z. Constraints source read (above). Next: Phase 2 — full contract reads at exact blobs, deterministic readiness gate, then oracle readiness verdict.

## Phase 2 — Inputs, deterministic readiness, maps (recorded 2026-12-24T22:07:54Z)

- Contract read in full at exact blobs (`6d17e2cf` spec, `f4086e40` plan). Identity verified: contract_commit `5a77fc9` = HEAD at init, worktree clean = blob content, both paths tracked, reachable. tuple_key `#37:spec=6d17e2cf;plan=f4086e40;base=d5ab7a3`.
- **Deterministic readiness gate: PASS (implementable):** inputs readable; Open Questions none; S-001..S-006 stable-IDed with observable Then outcomes; Proposed Surface complete (no tool surface; maintained-doc set + verified inventory 12 hooks / 5 slash / 6 workflows / 18 skills with member lists); plan has ordered T1–T7, per-task files/dependencies/validation commands/success criteria, task-to-scenario and scenario-to-validation maps, risks/rollback for shared-file tasks (T4/T5/T6 share README.md/AGENTS.md); no spec-plan contradiction found; ratified drop-or-derive rule resolves count-fix ambiguity; repo context matches (AGENTS.md "Verifying changes" = plan's manual layer, no test suite).
- **Scenario-to-validation map** (all manual/grep layer — no test suite for maintained docs):
  - S-001 -> T2 hooks-README stale greps empty + per-hook Scripts-table & manual-loop membership, each exactly once
  - S-002 -> T3 slash-README per-command table coverage (5, exactly once) + 'ships four' empty
  - S-003 -> T4 root-files five-workflow greps empty + six-member coverage (table rows x1 each, picker names all six, AGENTS workflows line complete)
  - S-004 -> T5 seven-doc sweep, every numeral hit judged; surviving numerals accurate + load-bearing
  - S-005 -> T6 installer read-through + section-scoped install-list membership checks + installer diff empty
  - S-006 -> T1/T7 name-status boundary diffs: no M/D/R on any pre-existing dated record
- **Task-to-scenario map:** T1 grounds S-001-S-006 (baseline); T2->S-001; T3->S-002; T4->S-003; T5->S-004; T6->S-005; T7->S-004/S-005 evidence + S-006 proof + S-001-S-003 re-verification. Bidirectional coverage complete.
- **first_safe_task:** T1 (read-only; plan and brief agree).
- **Plan-T7 progress-file note resolved:** the plan requires orchestrator authorization before adding a new Loop progress file — revision 1 explicitly grants `docs/progress/stale-artifact-counts-loop.md` (recorded at init); the matrix will disclose this authorization and the progress file's A-status in the boundary proof.
- START pin: to be recorded at T1 execution (= HEAD when T1 runs). Report range per brief: `5a77fc9..HEAD`.
- **Oracle transport:** readiness key `#37:spec=6d17e2cf;plan=f4086e40;base=d5ab7a3` — attempt 1 of 2, in flight now. Routing: Review & Refine, lead-lane override `claude_code__opus:medium` (model-routing's verified alias for the 5.6 catalog wart; brief mandates the same). Main checkout is at d5ab7a3 and lacks both blobs, so the contract is inlined verbatim in the oracle message.
