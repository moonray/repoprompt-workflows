# Loop Progress — model-routing role→model table re-evaluation (rpw-36)

> Loop workflow progress doc. Lineage rpw-36, epoch 1. Orchestrated mode; escalation principal = Backlog orchestrator (terminal blocked/handoff reports returned to it; never the end-user).

## Metadata

- **Lineage:** rpw-36 (moonray/repoprompt-workflows#36 — model-routing role→model table re-evaluation, claude-sonnet-5-6 trigger)
- **Epoch:** 1 · predecessor_handoff: none · preparation maintenance_outcome: committed_complete
- **Lifecycle state:** completed · pipeline phase: T6 complete — merge_ready (closeout package committed)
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
| T1 identity/isolation/inventory baseline | plan §T1 | docs/progress/model-routing-reeval-loop.md | orchestrator | done — commit e3f45d0fdebd55b5a3ddb9e434112d6b54553402 | §T1: identity match, isolation resolved, seams dispositioned, readiness implementable |
| T2 live observation + fresh cited evidence | plan §T2 | progress doc (+ invocation-local scratch) | orchestrator + explore children | done — evidence frozen below (§T2); no table edit | 3 probes (1 infra-death + recovery), 7 own fetches + 2 spot-verifications, live settings/backend/catalog reads |
| T3 verdicts, dispatch verification, record publication | plan §T3 | .agents/skills/model-routing/references/evaluation-log.md (new), progress doc | orchestrator (attempts ride real consultations) | done — record committed (SHA below) | §T3 + the committed record (S-001–S-010) |
| T4 atomic skill + standing spec + matrix | plan §T4 | SKILL.md, docs/spec/model-routing.md, docs/spec/model-routing.conformance.md, progress doc | orchestrator | done — commit 9072a510f5dc4502e4ed92a5291e1f059b69be24 | §T4: verdicts applied, S-010–S-019 appended (headings intact), matrix delta audit, W1–W12 recorded before the matrix cited them |
| T5 coordinated validation + review + report | plan §T5 | progress doc | orchestrator + oracle (Review & Refine consult, degraded route allowed) | done — review verdict CHANGES REQUESTED → remediated in-run; remediation commit below | §T5: findings table + dispositions; boundary re-verified |
| T6 issue conformance matrix + conditional promotion | plan §T6 | docs/spec/model-routing-reeval.conformance.md (new), spec frontmatter, docs/spec/README.md row, progress doc | orchestrator | done — closeout commit (final SHA in the run report) | §T6 below; unreconciled: [] |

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
| `claude_code__claude-opus-5-6:medium` (Review pick, stable id) | medium | 2026-12-27 | dedicated dispatch attempt (model override) | **confirmed rejection** | `invalidParams: "Model preset 'claude_code__claude-opus-5-6:medium' was not found"` — catalog lag persists; swap-forward condition UNMET |
| `codex_custom_gpt-6.3-astra-low` | low | 2026-12-27 | evaluation consult lane 1 (group A5905F6F) | resolved | Astra @ low — the other retained-range variant |
| `claude_code__claude-fable-5-2:high` | high | 2026-12-27 | evaluation consult lane 1 (group 7C9023D5) | **verification unavailable** | id form resolved, lane dispatched, provider refused: "Fable 5.2 requires usage credits" — quota/credits-class on an issued attempt; healthy lanes preserved; no retry (deterministic account state); no proposed wiring carries this id |

All preferred selections named by the final verdicts carry issued attempts with recorded outcomes (nothing went `not attempted`); the unverified variant (Fable @ high) is named in the record per the retained-range rule.

## T2 — live observations and fresh cited evidence (2026-12-27)

**Live runtime reads (observed this run):**
- `models.planning_model` = `"codex_custom_gpt-6.2-sol-high"` (app_settings get; unmasked).
- `models.additional_oracle_models` = `["claude_code__opus:medium", "codex_custom_gpt-6.3-astra-medium"]` — app_settings summary masks arrays (`[2 items]`); the complete ordered value was obtained via the runtime's configured-roster read (rpce-cli `oracle_utils models`, window 1): Oracle 2 = `claude_code__opus:medium`, Oracle 3 = `codex_custom_gpt-6.3-astra-medium`, both reported available. Read-path note recorded honestly: the sanctioned app_settings surface masks array values; the roster read is the authoritative unmasked view.
- Catalog/options (generated 2026-12-27T08:29Z, source ai_model_catalog): Anthropic stable ids end at claude-sonnet-5-5 / claude-opus-5-5 — **no 5.6 ids served** → the swap-forward condition for `claude_code__claude-opus-5-6:medium` is UNMET. `claude-fable-5-2` IS served (stable id present).
- Catalog layers: fresh claude-code surface cache (`~/.claude/cache/model-catalog/*-cc.json`, 2026-12-27 01:57) carries `claude-opus-5-6` + `claude-sonnet-5-6` with effort menus and the `opus`/`fable` aliases; the published layer (`published-*.json`, base64 doc, unchanged since 2026-12-09) lacks all 5.6 ids; `codex_custom_*` and glmzai ids are custom raw ids outside the published doc.
- Backend role labels (agent_manage list_agents roles_only=true, live): `explore` → CC Zai glm-5.3-flash (Haiku High); `design` → CC Zai glm-5.3-flash (Haiku Max); `engineer` → CC Zai glm-5.3[1m] (Opus Max); `pair` → CC Zai glm-5.3[1m] (Opus Max). All four on the GLM family — the roster-reminder hook's unmonitored blind spot (S-009 compensation applies). Generation status: GLM 5.4 flagship exists (API live, pricing identical to 5.3; no 5.4-flash tier exists) — keep/correct dispositions finalized at T3.

**External evidence — pricing (provider-published, all fetched 2026-12-27, USD per MTok):**

| Model | Input | Output | Cached-input | Cache-write (5m) | Tier/band | Source |
|---|---|---|---|---|---|---|
| claude-sonnet-5-6 | $2 | $10 | $0.10 (0.05×) | $2.50 | 1M ctx @ standard; batch −50% | S1/S2/S3 |
| claude-opus-5-6 | $4 | $20 | $0.20 (0.05×) | $5 | 1M ctx @ standard; batch $2/$10; fast mode $8/$40 | S1/S2 |
| claude-fable-5-2 | $8 | $40 | $0.20 (0.025×) | $10 | 1M ctx @ standard; batch $4/$20 | S1/S2 |
| gpt-6.2-sol | $2 | $10 | $0.10 | $2.50 | Short ≤272K incl. cached; Long $4/$15/$0.20 above | S5 |
| gpt-6.3-astra | $8 | $40 | $0.40 | $10 | Short; Long $16/$60/$0.80 | S5 |
| glm-5.4 | $1.4 | $4.4 | $0.26 | none listed ("Cached Input Storage: Limited-time Free") | 1M ctx; pricing identical to GLM-5.3 | S6 |

**External evidence — capability (provenance-labeled):**
- Opus 5.6 [PP, S8]: FrontierCode 2.0 Main 57.6% (xhigh, +10.3 vs 5.5); Terminal-Bench 4.1 73.0%; AutomationBench 1.5 63.0% (from 27%); AA Intelligence 65 (from 55); medium-effort FC 56% vs 5.5's 31% at lower cost/rollout; "at High effort it matches GPT-6.3 Astra's best score (61) for about one-third of the cost" (spot-verified 2026-12-27).
- Sonnet 5.6 [PP, S8]: FC 2.0 52.1% (+9.9 vs 5.5) — the prior table's "large agentic-coding gain" re-verified with a number; TB 4.1 67.9% (−0.9); AutomationBench 50.0%; AA 59; latency class Fast (S3); Free-plan default.
- Review-role evidence [IB, S10 spot-verified]: CodeRabbit real-PR benchmark — overall review recall Opus 73.0/73.8/75.5/74.3 vs Sonnet 70.3/70.3/70.3/71.6 (Low→xHigh; Opus leads at every effort); critical-bug recall Opus 82.5/80.7/85.1/78.1 vs Sonnet 78.4/81.4/77.3/78.4 (mixed: Sonnet edges Medium by 0.7pp, Opus leads Low/High); "difference in recall between Low and xHigh is 1.3pp"; their cost-efficiency verdict: "Sonnet 5.6 at Low or Medium as the default model for code generation and Opus 5.6 for planning and the long, build-heavy tasks". [IB, S9]: AA long-doc reasoning GDP.pdf v1.1 — Opus 42.0% (Max) vs Sonnet 39.2%; speed Sonnet 170 tok/s vs Opus 125; Sonnet cheapest per task at every effort.
- Fable 5.2 [PP S11 + IR S12]: FrontierSWE v2 69.9% (vs GPT-6 Astra 65.5%); ARC-AGI 98.5/93.8 (v1/v2); hardware-design 83.5 (~2× predecessor 44.4); FC 2.0 49.1% @xhigh; AA sweet spot 62 @High/Xhigh ($9.08–$14.83/task) vs Max cost $26.54 (~2× 5.1's $12.99); positioned for "demanding reasoning and long-horizon agentic work", with Anthropic's standing guidance: use it "when your evals on Claude Opus 5.6 at higher effort still fall short" (S1).
- GPT-6.3 Astra [PP, S13]: TB 4.1 67.3% @ $4.40/task ("scores higher than both Gemini 4 Neon and Claude Fable 5.2" — as of its Dec 11 release); Vals Code Migration 89.6% "sets a new high"; AA Intelligence v5.0.2 64.0; Vals Index 71.7%; persistent mode 78.5%.
- GPT-6.2 Sol [PP S14 + community]: FC "comes within 0.5 points of GPT-6.2 Astra at about one-fifth the cost"; TB 4.0 60.61% @$1.13/test; Vals Index 65.00% (#11/41); AA-3D Elo 1259 (Astra 1318, Fable 1271).
- GLM 5.4 [PP S7/S15 + Press S17/S18 + aggregator S19]: no provider benchmark tables; TB 44.2% ±3.4 [IB via snippet, S22]; AA Intelligence 42 (53rd of 98); win-rate vs GLM-5.3 51.1%; "marathon thinking" loops self-admitted limitation; API live via Chat Completion API (model code glm-5.4) — **drift vs the table's "not yet live" note (2026-12-21)**; 1M ctx, 128K out.

**Latency signals (provenance-labeled):** Sonnet 5.6 — published comparative class "Fast" (S3) + measured 170 tok/s (S9). Opus 5.6 — published "Moderate" + 125 tok/s (S9). GLM 5.4 — operator-reported regression (2026-12-22, carried from SKILL.md:14, attribution preserved); provider-published "up to 200 tok/s off-peak, 70–80 tok/s at peak" (S7/S15); OpenRouter median output 203 vs 88 tok/s (5.4 faster) but TTFT 0.46s vs 0.24s (≈2× slower first token) (S19); AA: output speed ≈equal (84 vs 87 tok/s), TTFT 56.05s vs 32.66s (S18). Conflicting throughput measurements recorded; S-003 disposition at T3.

**Comparability limitations:** TB 4.0 vs 4.1 across providers not directly comparable; AA Elo vs Index metrics differ; provider-harness numbers self-reported; Claude 4.7+ tokenizer produces ~30% more tokens for the same text (S2) — affects effective cross-family cost comparisons; SWE-bench Verified is retired/saturated (vals.ai, S16) — none of the six models appear there; **repoprompt.com/bench no longer serves standings** ("page has moved") — recorded as a run limitation (the skill's procedure cites it as an example source). Unverified/labeled items: Reddit community threads hard-blocked (r/ZaiGLM, r/ClaudeAI) — snippet-level only, never cited as observed; Fable system-card SWE-bench Pro 93.0% secondhand (not cited as observed); vals/tbench/arcprize numbers via search summaries (probe-labeled, cited with that caveat).

**Source register (retrieval date 2026-12-27):** Orchestrator-fetched: S1 platform.claude.com/docs/en/about-claude/models/overview · S2 …/about-claude/pricing · S3 …/models/sonnet-5-6/overview · S4 …/models/sonnet-5-6/whats-new-sonnet-5-6 · S5 developers.openai.com/api/docs/pricing · S6 docs.z.ai/guides/overview/pricing · S7 docs.z.ai/guides/llm/glm-5.4. Probe-fetched (spot-verified where load-bearing): S8 anthropic.com/claude-opus-5-6-and-sonnet-5-6 (spot-verified) · S9 artificialanalysis.ai/models/comparisons/claude-opus-5-6-vs-claude-sonnet-5-6 · S10 coderabbit.ai/blog/claude-opus-sonnet-5-6-code-review (spot-verified) · S11 anthropic.com/claude-fable-and-mythos-5-2 · S12 rdworldonline.com (Fable 5.2 cost/AA) · S13 openai.com/index/introducing-gpt-6-3-astra · S14 openai.com/index/introducing-gpt-6-2-astra-sol · S15 z.ai/blog/glm-5.4 · S16 vals.ai/benchmarks/swebench · S17 felloai.com/glm-5-4 · S18 orcarouter.ai/blog/glm-5-4-aa-score-42 · S19 openrouter.ai/compare/z-ai/glm-5.3/z-ai/glm-5.4 · S20 snorkel.ai/blog/claude-opus-5-6-vs-sonnet-5-6 (snippet) · S22 tbench.ai (snippet). Runtime: R1 app_settings/oracle_utils reads · R2 agent_manage roles_only listing · R3 catalog cache files · R4 oracle dispatch receipts (dispatch ledger).

**Canonical artifacts untouched:** `git diff --exit-code c5bc2cd -- SKILL.md docs/spec/model-routing.md docs/spec/model-routing.conformance.md` → clean; `git diff --check` → clean.

## T3 — verdicts, dispatch verification, record publication (2026-12-27)

**Verdicts (final, per D4; all three conclusive → global as-of advances to 2026-12-27):**
- Context & Discovery: **retain** GPT-6.2 Sol (high) — cache-first decisive: Sol cached-input $0.10 (S5); Sonnet 5.6 ties $0.10 (S2) but the constrained pair (cross-family review) resolves to the incumbents — no justified non-Claude reviewer exists to swap in; GLM 5.4 cached $0.26 (2.6×) loses outright. The table's stale "GLM 5.4 API not yet live" note is superseded by this run's observation (API live, S7).
- Review & Refine: **retain** Claude Opus 5.6 (medium) — independent real-PR review recall: Opus leads at every effort (S10); long-doc reasoning 42.0 vs 39.2 (S9); AA 65 vs 59 (S8); critical-bug recall at medium effectively tied (80.7 vs 81.4, recorded honestly). Sonnet counter-signals (half price, $0.10 cache, Fast, ~36% faster, CodeRabbit's cost-efficiency verdict) outweighed for a bounded quality-first consultation lane whose cost is unchanged either way; Sonnet re-deferred WITH numbers, superseding the 2026-12-21 anecdotal deferral.
- Escalation: **retain** GPT-6.3 Astra (low–medium), or Claude Fable 5.2 (high) — both alternatives justified on contested cross-harness raw-capability evidence; fresh-research challenger Opus 5.6 (highest measured TB/FC/AA at half the incumbents' price, S8) evaluated and NOT displacing (already occupies the R&R seat; Fable positioned above Opus for the hardest work per S1's standing guidance; provider harnesses not directly comparable).
- **Adverse latency dispositions (S-003, all explicit):** GLM operator-reported regression — outweighed for every seat it could challenge (GLM loses on cache price / capability class regardless), partially corroborated by published TTFT + provider-admitted marathon loops, with conflicting output-throughput readings recorded (S18 vs S19); Fable cost-per-task doubling at Max — not decision-changing at the row's high effort; Sonnet's speed advantage — outweighed (in the R&R rationale); Sol latency — unverified (no signal gathered; no adverse signal observed), non-decisive for a cost-structure-driven role.

**Dispatch verification (D5):** receipts 1–6 recorded in the dispatch ledger above and in the committed record — resolved: sol-high, opus-alias@medium (×3, lanes self-reporting opus-5-6), astra-medium (×3), astra-low; confirmed rejection: claude_code__claude-opus-5-6:medium; verification unavailable: claude_code__claude-fable-5-2:high (usage-credits account state, surfaced, never treated as rejection/resolution). Governed settings + backend listing re-read before publication: unchanged (no intervening changes).

**Record published:** `.agents/skills/model-routing/references/evaluation-log.md` — `## Evaluation 2026-12-27` (anchor `#evaluation-2026-12-27`), the log's first section, complete D3 structure (run identity / candidate inventory / sources / role comparisons / role verdicts / dispatch verification / backend defaults / RPCE dispositions / publication outcome). Validation observed: heading matches exactly once; anchor resolves; both governed keys named; every citation resolves section-local (S1–S23, R1–R4); SKILL.md still byte-identical to c5bc2cd. Backend dispositions: all four labels kept (GLM 5.3 family; generation status + correction prerequisites recorded). Settings dispositions: both keys kept (observed == desired executable value; alias interim + swap-forward condition recorded). **This commit is the publication boundary.**

## T4 — atomic skill + standing spec + matrix (2026-12-27)

**Controlled walkthroughs (synthetic inputs, clearly labeled — never entered into the evaluation log), recorded BEFORE the matrix cites them.** Decision rules under test: the staged skill procedure (extended per D7), the D4/D5/D6 decision tables, and the standing spec's fresh scenarios.

| # | Branch | Expected observable result | Outcome |
|---|---|---|---|
| W1 | All roles retain | Three refreshed rationales citing the record; selections unchanged; date advanced | Pass — also the live run's actual shape |
| W2 | Challenger wins a role | Changed preferred model/effort; rationale cites the evidence section | Pass — procedure step 9 + S-013 semantics |
| W3 | Mixed conclusive/inconclusive | Inconclusive row byte-identical; global date preserved | Pass — procedure step 8's conditional-advance rule + S-015 (rule restored in remediation round 2) |
| W4 | All roles inconclusive | Rows and date preserved; missing evidence + completion conditions reported | Pass — S-015 + the report's gap obligations |
| W5 | Context changes family | Review reconsidered as a constrained pair; no same-family published pair | Pass — step 6 pair rule + cross-family invariant |
| W6 | Favored candidate carries adverse latency | Explicit disposition in its rationale | Pass — S-012; the live run also dispositioned GLM/Sonnet/Fable signals |
| W7 | Stable id rejected, alias resolved | Preferred row retained; verified interim wiring + swap-forward condition recorded | Pass — also the live run's actual branch (receipts 2+4) |
| W8 | Stable id rejected, no interim resolved | Gap reported; no wiring change proposed | Pass — S-017 no-resolvable branch |
| W9 | Claude quota/credits failure | `verification unavailable`; available lanes continue; never counted as rejection or resolution | Pass — also the live run's Fable@high outcome (receipt 6) |
| W10 | One proposed roster member unverified | Entire proposal withheld; explicit keep with reason | Pass — S-019 + the D6 unverified-member rule |
| W11 | Backend family outside hook coverage | Live-listed default still inspected and dispositioned | Pass — also live (all four GLM-family labels, S-018) |
| W12 | Second run the same date | New ordinal anchor; prior section unchanged | Pass — procedure step 8's ordinal convention + D3 anchor rule + pre-append byte-identity check |

Method: each unexercised branch was traced through the staged procedure text and the fresh standing-spec wording to the observable result it must produce; branches the live run itself exercised are marked "also live". No synthetic input was written to the evaluation log. The matrix's delta audit cites these outcomes as controlled evidence where no live branch fired.

## T5 — coordinated validation, review, remediation (2026-12-27)

**Independent review (Review & Refine; oracle budget key `rpw-36/final-review`):**
- Attempt 1 (group 97C6080E, 3/3 lanes): **failed delivery** — the packet attached a stale tab selection and a failed diff; all lanes refused to fabricate findings ("this is not a clean result; do not count this lane as a pass"); recorded void, no verdict consumed.
- Attempt 2 (group EC86D8D4, 3/3 lanes: opus lead ×2 via the lead-lane override, astra-medium): substantive verdict — **CHANGES REQUESTED** (0 P0). Verdict 1/1 + attempt 2/2 consumed. Bonus receipt: 4th alias resolution (lead-lane override `claude_code__opus:medium`, lane self-reported claude-opus-5-6).

**Findings (deduped by signature; every quote verified against ground truth before acceptance — none rejected as false, none deferred):**

| Path | Finding (normalized) | Severity | Disposition |
|---|---|---|---|
| skill.md | procedure-publishes-record-before-verdicts-and-dispatch | P1 | fixed — procedure reordered: new step 5 observes governed settings; provisional verdicts (6) → dispatch (7) → finalize + publish record (8) → rows (9) → propose/report (10) |
| evaluation-log | sonnet-below-class-on-every-axis-contradicted | P1 | fixed — superseding section item 1 (precise shared-harness/unique-axis statement) |
| evaluation-log | fable-fc-score-omitted-from-escalation-verdict | P1 | fixed — item 2 adds FC 49.1% @xhigh + outweighed disposition |
| evaluation-log | escalation-retain-uses-non-invariant-seat-occupancy | P1 | fixed — item 3 re-grounds on unique-axis evidence; seat occupancy demoted to architectural note |
| evaluation-log | constrained-pair-omits-gpt-reviewer | P1 | fixed — item 4b completes the pair (GPT-family reviewer candidates carry no review-role evidence); retain stands; re-visit condition recorded |
| conformance | portability-row-false-live-wiring-in-skill | P1 | fixed — alias ids removed from the skill's current guidance (cell + wiring paragraph point to the record); historical incident paragraph keeps dated mentions as history; matrix claim now true |
| spec | S-016 not-attempted treated as outcome (lane 3) | P1 | fixed — S-016 Then + skill step 7: an unissued attempt is an incomplete-verification state forcing inconclusive |
| skill.md | procedure-omits-live-settings-observation | P2 | fixed — new procedure step 5 (masked summaries are not observations) |
| evaluation-log | sol-long-band-cache-price-not-dispositioned | P2 | fixed — item 4a (fact + non-decisive disposition + re-visit condition); skill cell corrected to tied-cheapest with bands |
| skill.md | fable-verification-unavailable-undisclosed (+ availability branch gap) | P2 | fixed — skill cell discloses; constraint + S-017 Given cover the unavailable branch |
| ledger | stale-phase-t4-status-missing-t3-sha | P2 | fixed — this update (rows, phase, SHA lines below) |
| skill.md | unconfigured-override-ids-untested-is-stale | P2 | fixed — astra-low live-verified 2026-12-27 noted in the #19 parenthetical |
| evaluation-log | astra-aa-score-61-vs-64-unreconciled | P2 | fixed — item 6, relabeled inference by -3 item 15 (different AA index versions) |
| evaluation-log | review-lane-cost-unchanged-claim-false | P2 | fixed — item 5 |
| evaluation-log | s13-url-mismatch-with-ledger | P2 | fixed — item 10; hyphenated URL re-verified by orchestrator fetch (loaded, numbers quoted) |
| ledger | w8-w12-pass-without-skill-procedure-text | P2 | fixed — no-interim clause (step 10) + ordinal convention (step 8) now in the procedure |
| evaluation-log | instruction-adherence + Astra latency not dispositioned; Fable cost reclassified | P2 | fixed — items 7–9 |
| conformance | pairing-and-surface-section-miscounts | nit | fixed in place (this run's fresh delta rows; recorded here) |
| evaluation-log | trigger-postdates-every-pick-inaccurate | nit | fixed — item 12 |
| evaluation-log | glm-aa-throughput-order-transposed | nit | fixed — item 11 (5.3=84, 5.4=87) |

**Verdict re-check after corrections** (record item 13): C&D retain, R&R retain, Escalation retain — all stand with re-grounded rationales; all three conclusive; as-of 2026-12-27 stands. The remediation commit carries the superseding record section + skill/spec/matrix corrections + this ledger.

**Re-verification rounds (follow-ups on the same review consultation — continuations, not new substantive verdicts):**
- Round 1 (chat new-chat-B667DF, 3/3 lanes): original findings confirmed addressed (13–15 per lane; one lane held the availability-branch residual as P2); verdict CHANGES STILL REQUIRED on NEW findings introduced by the round-1 remediation — headline: the reorder had dropped the conditional as-of rule from the procedure (P1, all three lanes), plus stale step citations (P2), the AA reconciliation asserted as fact (P2), item-1 overcorrection (P2), reviewer pairings outside the inventory (P2), availability invariant/constraint overclaiming vs the unavailable branch (P2), malformed §T5 table (nit), a 6-cell matrix row (nit), and the checkpoint-SHA promise (nit).
- Round 2 remediation: conditional-date rule restored at procedure step 8 (inconclusive rows byte-identical, date preserved, missing evidence reported); availability invariant qualified (issued attempts + disclosed outcomes for preferred picks; resolution required only for executable proposals); the constraint scoped to issued attempts, unissued routed to S-016; record section `## Evaluation 2026-12-27-3` appended (items 14–17: item-1 narrowed to the coding harnesses; AA reconciliation relabeled inference; reviewer-side pairings documented, effective pairing count 13; second verdict re-check — retains stand, as-of stands); skill row links and the as-of line now cite the corrections sections; matrix step citations repointed (S-011/S-005/S-015 → step 8; S-012's Fable item reclassified per correction 9); §T5 table header fixed to four columns; this ledger's walkthrough references updated.
- Round 3 (final follow-up, same chat): lanes 1–2 **VERIFIED**; lane 3 CHANGES STILL REQUIRED on two P2 residuals (the -3 item-16 "only measured review evidence" claim — contradicted by its own Sonnet citation; the matrix's effective-pairing count not reconciled to 13) — both also observed by the other lanes as nits with prescribed one-line fixes; all lanes state no verdict impact. Residuals fixed in this same uncommitted batch with the lanes' prescribed wording (item 16 now says neither GPT-family candidate has measured review-role evidence and Opus leads among the measured reviewers; matrix S-010/S-011 rows record 13 effective pairings per -3 item 16; the skill's as-of line adds the -3 link; "never a pick" reworded to "never grounds a conclusive verdict"; this ledger's AA row updated). The -2/-3 record sections are pre-commit drafts (D1: append-only binds committed sections), so in-place correction is legitimate; the committed base section remains byte-untouched. **Review closure:** 2/3 lanes VERIFIED + lane 3's residuals fixed with its own prescribed wording + deterministic revalidation — recorded as the cycle's terminal state; no fourth round is run (the residual items were triple-observed one-liners, not new substance).

**Review-closure note (honest accounting):** a full fresh 3-lane re-review would exceed the lineage oracle ceiling (2 verdicts orchestrated — readiness + final review, both consumed); per the same-consultation cycle, a follow-up on the review chat verifies the remediated files against the lanes' own findings, recorded below. Findings are closed on that verification plus the re-run deterministic validations — recorded as such, never as model opinion alone.

## T6 — issue conformance matrix and conditional promotion (2026-12-27)

- **Identity re-verified before any status edit:** spec blob 5eb31fc56a1fcb9e2b75433a16a0cf619896030c (== contract tuple), plan blob 6055afc0902d78fe76d55446ced6acadd4396ac3, record base section byte-identical to the T3 commit (current log blob 860f5a0c… = T3 blob da9ca52… + the committed -2/-3 appends), machinery untouched, changed paths since base = exactly the five intended files.
- **Issue matrix produced:** `docs/spec/model-routing-reeval.conformance.md` — contract identity (blobs, implementation base, task commits T1–T5), Goals 1–5, five constraints, eleven scenario rows (S-001…S-011, IDs in the first column), every Proposed Surface element, non-goal boundaries, explicit `audited` set and `unreconciled: []`. The verification-unavailable outcome is recorded as S-007 procedural satisfaction (never claimed as resolution); the two conditional branches (S-004/S-006) carry mechanism evidence + controlled walkthroughs, clearly labeled.
- **S-011 verified against the T4 commit's file set:** the atomic landing (SKILL.md + standing spec + matrix in one commit), ten fresh sequential IDs, existing headings verbatim-intact — plus the T5 supersession refinements.
- **Promotion:** gated on the empty unreconciled set — spec frontmatter `draft → active` and the README index row updated in this change-set; the new spec blob differs from the contract blob by the status line only (validated in the closeout checks).
- **Documentation-drift audit:** satisfied via the seam inventory re-run at T5 (the only operational carrier of the canonical block is SKILL.md; the hook's table-boundary heading, the workflows' role-only call sites, and the skills-index row are untouched) plus this matrix; no further doc edits proposed.
- **User-testing:** n/a — a documentation/table change with no user-facing UI (brief-assigned; recorded, not skipped).
- **Handoff (Backlog-owned from here):** branch evidence = commits e3f45d0..HEAD on `backlog/36-model-routing-reeval` (T1 e3f45d0 · T2 f062550 · T3 1079a91 · T4 9072a51 · T5 2e49f5b · T6 = the closeout commit; final SHA in the run report — a commit cannot contain its own SHA). Never pushed; no PR; no issue-state changes — publication, landing, and status/close are Backlog's. **Close-keyword honesty for the PR decision:** every issue acceptance criterion (run the re-evaluation per the refresh discipline; update the canonical table + the RPCE `models.*` recommendations it governs; record the evidence at the skill's pinned home) is discharged by the branch artifacts, and both settings dispositions are keeps — nothing needs applying. Three forward-looking follow-throughs are recorded, none an acceptance item: (a) the swap-forward retry once the options list serves `claude_code__claude-opus-5-6:medium`; (b) Fable usage credits if Fable dispatch is wanted; (c) the glm-5.4 bridge-servability prerequisite before any backend-default correction. Backlog owns the close/no-close call with this accounting.

## Review and escape ledger

(empty)

## Validation and resume log

- 2026-12-27 (init): `git -C /Users/bala/Sites/repoprompt-workflows status --porcelain=v1 -b` → clean on `backlog/36-model-routing-reeval`; HEAD c5bc2cd; merge-base HEAD↔main = f7cb678; spec/plan blobs verified at c5bc2cd and equal to worktree files (hash-object → 5eb31fc / 6055afc). Progress doc created (owned path).
- 2026-12-27 (T1): plan §T1 command set run from repo root — identity match (blobs/lineage as recorded in §T1), isolation resolved (both symlinks → editing checkout; arrangement derivation recorded), seam inventory dispositioned (canonical owner + role-only consumers + fixtures + dated evidence; no operational duplicates), ten standing headings, S-010–S-019 free, README row `draft`, references/ absent.
- 2026-12-27 (T2): live reads recorded in §T2 (planning model, unmasked roster via oracle_utils, catalog/options layers, backend role labels); 7 orchestrator fetches + 3 delegated probes (2 spot-verified); canonical-untouched check clean; no table/log edit made.
- 2026-12-27 (T3): 3 dispatch attempts issued (opus-5-6:medium → confirmed rejection; astra-low → resolved; fable-5-2:high → verification unavailable, credits-class); evaluation record published + validated (heading unique, anchors/citations resolve, skill untouched); settings/backend re-reads unchanged. Evidence commit = T3 commit (SHA + log blob below).
- 2026-12-27 (SHAs/blobs): T1 e3f45d0fdebd55b5a3ddb9e434112d6b54553402 · T2 f0625508bff808817c04ba0b711516ff0ab78580 · T3 1079a9108249c1bf6f5f018c2186d8fe77bc03f8 (evaluation-log blob da9ca528d928e0dd4dd1af5caa21bf2acf4807c9) · T4 9072a510f5dc4502e4ed92a5291e1f059b69be24.
- 2026-12-27 (T5): independent review attempt 1 failed delivery (void); attempt 2 → CHANGES REQUESTED (0 P0); all findings remediated in-run (§T5 table); superseding record section 2026-12-27-2 appended; boundary re-verified post-remediation.
- Last safe checkpoint: T6 closeout commit (final SHA in the run report; a commit cannot contain its own SHA).
- 2026-12-27 (T6): identity re-verified pre-promotion; issue matrix created (11 scenario rows, audited set complete, unreconciled: []); spec + README promoted draft → active (status-line-only diff validated); documentation-drift audit satisfied (seam inventory + matrix); user-testing n/a recorded; handoff note written for Backlog.
- Resume instruction (if re-entered mid-epoch): read Metadata + Task ledger + this log; re-verify branch/HEAD/dirtiness against the snapshot above; continue at the first non-green task.

## Context exception log

- 2026-12-27 (T2, delegation event): benchmarks probe (session 9475396D) died at RepoPrompt MCP init (`agent_error`) — first infrastructure death of that delegated unit; one recovery re-dispatch (C125D9A2) with the identical brief succeeded. No coordinator substitution; the infrastructure-failure exception was not triggered. Recorded per the delegation contract.
- 2026-12-27 (T2, verification): two load-bearing child claims re-fetched and confirmed verbatim by the orchestrator before freezing evidence — Anthropic 5.6 release numbers (S8) and CodeRabbit recall tables (S10). Delegate reports otherwise accepted with their own provenance labels.

## initialization_complete

Recorded 2026-12-27. Lineage rpw-36, epoch 1, orchestrated. Branch `backlog/36-model-routing-reeval` at c5bc2cd (clean); base f7cb678; contract tuple verified; constraints read (AGENTS.md at c5bc2cd + brief verbatim); authorization rev 1; responsibility as recorded; Spec `docs/spec/model-routing-reeval.md`; Plan `docs/plans/model-routing-reeval.md`. Proceeding to Phase 2 full contract reads.
