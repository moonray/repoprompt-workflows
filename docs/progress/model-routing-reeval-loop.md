# Loop Progress — model-routing role→model table re-evaluation (rpw-36)

> Loop workflow progress doc. Lineage rpw-36, epoch 1. Orchestrated mode; escalation principal = Backlog orchestrator (terminal blocked/handoff reports returned to it; never the end-user).

## Metadata

- **Lineage:** rpw-36 (moonray/repoprompt-workflows#36 — model-routing role→model table re-evaluation, claude-sonnet-5-6 trigger)
- **Epoch:** 1 · predecessor_handoff: none · preparation maintenance_outcome: committed_complete
- **Lifecycle state:** running · pipeline phase: T1 complete → T2 (live observation + fresh cited evidence)
- **Invocation mode:** orchestrated (Loop stops at `merge_ready`; publication/landing/status_close/replacement/cleanup = Backlog)
- **Worktree:** unbound (route note) — repoprompt-workflows root checkout, branch `backlog/36-model-routing-reeval`; no worktree created/switched
- **base_sha:** f7cb6782a2c3e70717b0292ecb8768c9ae0edb62 (merge-base HEAD↔main, verified)
- **implementation_base_sha:** c5bc2cd2e4a0ade37a235a8f470736e720c51a91 (= HEAD at start, contract commit)
- **Contract identity:** tuple_key `rpw-36/spec=5eb31fc/plan=6055afc/cc=c5bc2cd`
  - Spec: `docs/spec/model-routing-reeval.md` blob 5eb31fc56a1fcb9e2b75433a16a0cf619896030c
  - Plan: `docs/plans/model-routing-reeval.md` blob 6055afc0902d78fe76d55446ced6acadd4396ac3
  - contract_commit c5bc2cd2e4a0ade37a235a8f470736e720c51a91 ("Plan: model-routing re-evaluation run (#36)"); both blobs verified at that commit and equal to worktree content (hash-object match); commit reachable from HEAD
- **Pre-existing dirtiness snapshot (before any loop write):** none — `git status --porcelain=v1 -b` showed only `## backlog/36-model-routing-reeval` (clean tree). This progress doc is the single disclosed, owned pre-gate write.
- **Authorization (revision 1):** issuer backlog-wizard-defaults (operator-directed 2026-12-26); git_scope: repoprompt-workflows repo only, branch backlog/36-model-routing-reeval, PR to main — do NOT change live RPCE app settings or any machine-local config (the run produces table + recommendations + evidence records in the REPO); contract_maintenance: workflow-only; contract_publication_scope: with-issue-only; doc_edits: true (docs/ artifacts for this issue); issue_scope: [moonray/repoprompt-workflows#36]; conformance_acceptances: none; stop: false.
- **Responsibility:** preparation=backlog (done); deterministic_readiness=backlog (done — implementable, first safe T1); independent_readiness=loop; implementation_evidence=loop; publication=backlog; landing=backlog; status_close=backlog; replacement=backlog; cleanup=backlog.
- **Delegation capabilities (from brief):** worktree=primary-root-only (UNBOUND per route note); dispatch=available (RPCE explore children — read-only probes, web-research capable); oracle=degraded (codex lanes up; claude/opus lane quota-limited tonight — lane unavailability recorded as evidence, degraded route allowed per model-routing skill's discipline; degraded_ok=false for SCOPE decisions); session_cleanup=human-only-skipped; approval_mode=attended-fallback-if-surfaced.
- **Oracle budget keys (persisted before transport):** `rpw-36/readiness` (1 substantive verdict / 2 attempts), `rpw-36/final-review` (1 verdict / 2 attempts), `rpw-36/classification:<signature>` (per stable signature 1 verdict / 2 attempts). Lineage ceiling (orchestrated): 2 substantive verdicts / 4 attempts ordinary work; classification cap 3/6 per lineage.
- **Constraints source:** repoprompt-workflows `AGENTS.md` (tracked, clean at c5bc2cd; hard rules live in `.agents/rules/global.md`, loaded canonically in-session). Applicable content persisted below.

## Constraints (persisted verbatim from brief — repo rules)

1. Evidence BEFORE edits — sequence per the plan (T3 evidence publication precedes the atomic skill+spec+matrix commit T4); per-role verdicts may legitimately be retain/no-change — evidence-backed, never presupposed.
2. No destructive git; local commits on your branch; never push.
3. Never change issue status/labels/close; never create new GitHub issues.
4. Minimalism: the plan's changed-artifact surface is the ceiling (model-routing skill table + evidence record, model-routing spec + matrix coherence, the reeval spec's own matrix at closeout).
5. Accuracy/anti-fabrication: every price/latency/capability claim cites a fetched source with date; unknown = recorded unknown.
6. Uncommitted or unrelated dirty paths block work.
7. The PR must NOT carry a close keyword unless every acceptance criterion is fully discharged including the evidence record — if any follow-through remains (e.g. operator application of RPCE settings), keep #38-open style honesty: no close keyword, record why.

Repo constraints (AGENTS.md, applicable): content repo — no build/test suite; verify changed markdown end-to-end + grep cross-references + `git diff` before done; stable identifiers never renumbered; specs kept in sync with behavior; don't hand-edit vendored BEGIN/END markers; don't weaken a gate to pass it. Local commits on this branch are pre-authorized by the Loop cadence + brief git_scope; push/PR creation excluded (Backlog owns them).

## Phase 2 — contract read and readiness

- Full contract read complete (2026-12-27): Spec 119 lines — 11 scenarios S-001…S-011, Open Questions none, Proposed Surface (evidence record, routing-table extension, models.* proposal list, buy/reuse-first vacuity). Plan 561 lines — T1–T6, designs D1–D10, file-by-file impact, task→scenario and scenario→validation maps, Non-goals. Current skill state read (table as-of 2026-12-21: C&D → GPT-6.2 Sol high; R&R → Claude Opus 5.6 medium; Escalation → GPT-6.3 Astra or Claude Fable 5.2).
- **Deterministic readiness:** Backlog completed it (brief: implementable, first safe T1). Orchestrator spot-confirmed inline: stable unique S-IDs with observable Then outcomes; ordered tasks with Files/Depends/Scenarios/Risk-Rollback/Success; validation commands per task; spec↔plan consistency (no contradiction found in behavior, sequencing, surfaces, validation); Open Questions none. Spec/plan blobs re-verified at HEAD c5bc2cd (hash-object = 5eb31fc / 6055afc).
- **Task→scenario map (from plan):** T1→{S-001,S-002,S-009,S-010,S-011}; T2→{S-001,S-002,S-003,S-009,S-010}; T3→{S-001…S-010}; T4→{S-004,S-005,S-006,S-011 primary; S-001–S-003,S-007–S-010 applied}; T5→{S-001…S-011}; T6→{S-001…S-011}.
- **Scenario→validation layer map (from plan):** S-001 document-integration; S-002 filesystem/document; S-003 policy walkthrough + actual evidence; S-004 git comparison; S-005 git comparison; S-006 git comparison + walkthrough; S-007 provider/entrypoint receipts; S-008 provider/entrypoint + walkthrough; S-009 live runtime entrypoint; S-010 live entrypoint + wire-value comparison; S-011 git/document integration.
- **Bidirectional coverage result:** complete — every scenario S-001…S-011 maps to ≥1 task; every task maps to ≥1 scenario; no scenario deferred.
- **first_safe_task:** T1.
- **Delegation topology (recorded before work):** dispatch = read-only explore children (repo probes + web research); oracle = ask_oracle, degraded tonight (codex lanes up; claude/opus lane quota-limited — unavailability recorded as evidence per brief; degraded_ok=false for scope decisions). No implementation-capable subagent tool exists in this RPCE session (explore children are read-only by design), so file edits (T3 log, T4 atomic set, T6 matrix) execute in the orchestrator session via RPCE file tools, with task-local research delegated to explore children and independent review routed to oracle per T5 — an environment-determined deviation from the workflow's default engineer-delegation, recorded up front; the brief's responsibility map (implementation_evidence: loop) + dispatch capability (explore-only) assigns exactly this shape.
- **Oracle budget:** key `rpw-36/readiness` — CONSUMED (group D5171BDA, 2026-12-27, 3/3 lanes completed): substantive verdict 1/1, transport attempt 1/2. Reconciled verdict: **implementable** (see §T1 readiness record). Remaining verdict budget: `rpw-36/final-review` (1/2 attempts) for T5.

## Task ledger

| Task | Source | Files | Owner | Status | Evidence |
|---|---|---|---|---|---|
| T1 identity/isolation/inventory baseline | plan §T1 | docs/progress/model-routing-reeval-loop.md | orchestrator | done — ledger committed (SHA recorded at T2) | §T1 below: identity match, isolation resolved, seams dispositioned, readiness implementable |
| T2 live observation + fresh cited evidence | plan §T2 | progress doc (+ invocation-local scratch) | orchestrator + explore children | pending T1 | — |
| T3 verdicts, dispatch verification, record publication | plan §T3 | .agents/skills/model-routing/references/evaluation-log.md (new), progress doc | orchestrator (attempts ride real consultations) | pending T2 | — |
| T4 atomic skill + standing spec + matrix | plan §T4 | SKILL.md, docs/spec/model-routing.md, docs/spec/model-routing.conformance.md, progress doc | orchestrator | pending T3 | — |
| T5 coordinated validation + review + report | plan §T5 | progress doc | orchestrator + oracle (Review & Refine consult, degraded route allowed) | pending T4 | — |
| T6 issue conformance matrix + conditional promotion | plan §T6 | docs/spec/model-routing-reeval.conformance.md (new), spec frontmatter, docs/spec/README.md row, progress doc | orchestrator | pending T5 | — |

## T1 — identity, isolation, seam inventory (2026-12-27)

**Identity (observed, all match brief/plan):** branch `backlog/36-model-routing-reeval`; HEAD `c5bc2cd` (= implementation_base_sha = contract commit); `merge-base HEAD main` = `f7cb678` (= base_sha); `merge-base --is-ancestor c0a0be8 HEAD` true; spec worktree blob = tracked blob = `5eb31fc56a1fcb9e2b75433a16a0cf619896030c`; plan worktree blob = tracked blob = `6055afc0902d78fe76d55446ced6acadd4396ac3`. Trusted base read: repo AGENTS.md (45 lines) + `.agents/rules/global.md` blob `0ecc51e11cc327298ff17948e68818192361c517` (loaded canonically in-session). Dirtiness: only this owned progress doc (untracked, as expected).

**Isolation / live-edit arrangement (resolved before any skill edit):** observed — `~/.claude/skills/model-routing` and `~/.agents/skills/model-routing` both symlink → `/Users/bala/Sites/repoprompt-workflows/.agents/skills/model-routing` (the editing checkout). Editing SKILL.md / creating references/ here is therefore live for all runtime sessions. Authorization derivation (recorded, per plan Conventions): the brief's route note explicitly parks this run in the root checkout and forbids worktrees/branch switches, with the skill-table edit as the named deliverable and `siblings=[none in flight — single-dispatch window]`; the plan — pinned at the contract commit the brief binds — requires exactly these in-checkout edits. The brief thereby establishes the live-edit arrangement. Exposure mitigations: single-dispatch window; T4 is one atomic commit (transient partial states revertible); references/ is new (no existing consumer); repo precedent — issue 7 implementation and the 2026-12-21 re-eval both landed skill edits in this checkout. No symlink retargeting, no installer run.

**Observed baseline:** table rows as-of 2026-12-21 — Context & Discovery → GPT-6.2 Sol (high); Review & Refine → Claude Opus 5.6 (medium); Escalation → GPT-6.3 Astra, or Claude Fable 5.2 (low–medium, or high). Open observations carried into this run: (a) GLM 5.4 latency regression, operator-reported 2026-12-22 (`SKILL.md:14`, commit 146b963) — to be dispositioned per S-003; (b) `claude_code__claude-opus-5-6:medium` catalog lag (published layer unchanged since 2026-12-09) with interim alias `claude_code__opus:medium` (verified 2026-12-22, 3/3 lanes); swap-forward condition = options list serves the stable id AND it resolves through actual dispatch. `references/evaluation-log.md` absent (verified). Standing spec headings: S-001…S-009 + S-002b (ten); S-010–S-019 free (grep NONE). README index row #36 at `draft` (`docs/spec/README.md:20`). Skill dir tracked files: SKILL.md only.

**D2 minimum candidate universe (frozen for T2):** C&D {GPT-6.2 Sol (incumbent), Claude Sonnet 5.6 (trigger release), GLM 5.4 (unresolved observation)}; R&R {Claude Opus 5.6 (incumbent), Claude Sonnet 5.6 (trigger), GLM 5.4 (unresolved observation)}; Escalation {GPT-6.3 Astra (incumbent alt 1), Claude Fable 5.2 (incumbent alt 2), Claude Sonnet 5.6 (trigger), GLM 5.4 (unresolved observation)}. Fresh-research challengers may be added with recorded inclusion reasons.

**Execution note (readiness gap-1 disposition):** the evidence record's role-comparison block will carry a row for EVERY candidate per role — any invariant-excluded pairing is marked with its forbidding invariant and still carries the comparison row (pricing is per-model data gathered for the candidate's other pairings anyway), satisfying both readings of S-002's "each role × candidate".

**Approved operational boundaries:** repoprompt-workflows repo only, branch backlog/36-model-routing-reeval; local commits only (never push, no PR, no issue-state changes, no new issues); no live RPCE settings writes or machine-local config changes (propose-only); minimalism ceiling = the plan's changed-artifact surface; fresh-citation rule (every quoted value fetched this run or labeled unverified); no historical backfill; no hook/tests/installer edits.

**Quote-disposition inventory (seam classification, from git grep):**

| Path:line | Content | Classification | Disposition |
|---|---|---|---|
| `.agents/skills/model-routing/SKILL.md:8,14–16,74` | canonical block + report template | canonical owner | T4 applies verdicts |
| `.agents/hooks/model-roster-reminder.py:68` | heading match (table-boundary detection) | role-only consumer (hook contract) | unchanged |
| `.agents/hooks/model-roster-reminder.test.mjs:12,18,20` | synthetic fixture table (partially stale ids, e.g. "GPT-6.2 Astra") | test fixture / historical example | unchanged (plan excludes hook code + tests) |
| `.agents/skills/README.md:27` | skills-index row description | role-only consumer | unchanged |
| `docs/spec/model-routing.md:10,13,34,69` | standing spec prose describing the block | contract (standing spec) | D8 amendments only |
| `docs/spec/oracle-override-shape.md:15` | historical spec reference | historical evidence | unchanged |
| `docs/plans/oracle-override-shape.md:9` | historical plan reference | historical evidence | unchanged |
| `docs/plans/model-routing-reeval.md:194,328` | this plan | contract | unchanged |
| `docs/progress/backlog-28-loop.md:81`; `backlog-30-loop.md:55,90`; `buy-reuse-first-scan-gate-loop.md:102` | prior loop records | dated evidence | unchanged |

No live operational duplicate of the canonical block exists outside SKILL.md.

**Readiness verdict (independent — oracle group D5171BDA, 2026-12-27, 3/3 lanes completed):** lane verdicts: L1 `gpt-6.2-sol-high` → **blocked** (2 claimed gaps); L2 `claudeCode opus @ medium` (the interim alias) → **implementable** (3 conditions); L3 `gpt-6.3-astra-medium` → **implementable**. Reconciled verdict: **implementable; first safe task T1.** Dispositions of L1's gaps (by direct contract-text evidence, per the group's reconciliation protocol):
- *"excluded pairings lack S-002 evidence"* → non-blocking; handled by the execution note above (both readings satisfied; zero a-priori invariant exclusions exist in this run's universe; conditional cross-family exclusions would still carry full rows from already-gathered per-model data).
- *"S-008 vs D6 propose/keep tension"* → rejected as a gap: the requested priority is verbatim plan text — D5 wiring table ("verification unavailable + existing wiring observed → explicit keep of current wiring"), D6 ("keep with the interim/gap rationale rather than proposing an identical write"), and D8's S-017 mapping already carries the "or no change" branch.

Lane-2 conditions: (1) live-edit arrangement → resolved above; (2) dispatch-receipt accounting → receipts are plan-D5-governed (one evidenced attempt per exact id, reusable across roles/settings), tracked in the dispatch-receipt ledger below, distinct from the oracle verdict budget; (3) unmasked roster → T2 obligation, mandatory before T3 finalization.

Routing-shape note: the readiness consult ran full-group with lane 1 = planning model (Sol) leading, rather than the R&R lead-lane override (precedent: buy-reuse loop used `claude_code__opus:medium` override); cross-family coverage was provided by lanes 2–3 — recorded as this run's degraded-route shape; the T5 review consult will use the R&R lead-lane override.

Quota observation (evidence): the brief said the claude/opus lane was quota-limited tonight; observed — the claudeCode `opus` lane COMPLETED the readiness consult (3/3 lanes done), so the degraded condition partially lifted; recorded per D5 (never counted as more than the alias's own resolution receipt).

## Dispatch-receipt ledger (D5 evidence — one row per exact-id attempt)

| Exact id (as observed) | Effort | Date | Vehicle / attributable lane | Outcome | Notes |
|---|---|---|---|---|---|
| `gpt-6.2-sol-high` (provider codex; raw form to confirm from settings read) | high | 2026-12-27 | readiness consult lane 1 (group D5171BDA) | resolved | C&D pick id; positive completion evidence |
| `opus` @ medium (provider claudeCode; interim alias for the R&R preferred id) | medium | 2026-12-27 | readiness consult lane 2 | resolved | alias resolved; underlying stable id NOT established by this receipt (rolling alias) |
| `gpt-6.3-astra-medium` (provider codex) | medium | 2026-12-27 | readiness consult lane 3 | resolved | Escalation alternative Astra @ medium — one retained-range variant |

Pending attempts (T3, re-derived from final verdicts + observed roster): `claude_code__claude-opus-5-6:medium` (stable id; catalog rejection expected — options list still lacked it at planning time), Astra @ low, Fable 5.2 @ high, any proposed-roster member not exercised above.

## Review and escape ledger

(empty)

## Validation and resume log

- 2026-12-27 (init): `git -C /Users/bala/Sites/repoprompt-workflows status --porcelain=v1 -b` → clean on `backlog/36-model-routing-reeval`; HEAD c5bc2cd; merge-base HEAD↔main = f7cb678; spec/plan blobs verified at c5bc2cd and equal to worktree files (hash-object → 5eb31fc / 6055afc). Progress doc created (owned path).
- 2026-12-27 (T1): plan §T1 command set run from repo root — identity match (blobs/lineage as recorded in §T1), isolation resolved (both symlinks → editing checkout; arrangement derivation recorded), seam inventory dispositioned (canonical owner + role-only consumers + fixtures + dated evidence; no operational duplicates), ten standing headings, S-010–S-019 free, README row `draft`, references/ absent.
- Last safe checkpoint: T1 ledger commit (SHA recorded below after commit).
- Resume instruction (if re-entered mid-epoch): read Metadata + Task ledger + this log; re-verify branch/HEAD/dirtiness against the snapshot above; continue at the first non-green task.

## Context exception log

(empty)

## initialization_complete

Recorded 2026-12-27. Lineage rpw-36, epoch 1, orchestrated. Branch `backlog/36-model-routing-reeval` at c5bc2cd (clean); base f7cb678; contract tuple verified; constraints read (AGENTS.md at c5bc2cd + brief verbatim); authorization rev 1; responsibility as recorded; Spec `docs/spec/model-routing-reeval.md`; Plan `docs/plans/model-routing-reeval.md`. Proceeding to Phase 2 full contract reads.
