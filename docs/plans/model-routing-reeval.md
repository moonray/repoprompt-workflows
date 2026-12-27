# Plan: Model Routing Re-Evaluation Run (rpw#36)

**Base:** `backlog/36-model-routing-reeval` @ `c0a0be8` (the **spec/base commit**); recorded merge-base with `main`: `f7cb678` (main's tip at planning time). **Spec:** `docs/spec/model-routing-reeval.md`, blob `5eb31fc56a1fcb9e2b75433a16a0cf619896030c` — verify before **every** task with `git hash-object docs/spec/model-routing-reeval.md` from the implementing checkout; stop on mismatch and reconcile the contract before proceeding. The commit that lands this plan is the **implementation contract commit** (a descendant of `c0a0be8`): the `spec-plan-readiness` verdict names the exact committed Spec + Plan tuple it evaluated — take `implementation_base_sha` and the approved plan blob from that verdict or the parent handoff, never from whatever the checkout currently shows; verify **both** tracked blobs and both working-tree blobs against them before T1 mutates anything. **Issue:** moonray/repoprompt-workflows#36 — read-only for the implementing run: no issue-state changes, no push, no PR.

**Conventions.** Line numbers are pinned at `c0a0be8`; after edits shift them, locate regions by the quoted heading or text. One revertible commit per task, in the repository the task names. Commit subjects reference the issue without a closing keyword (`Refs #36` or a bare `(#36)` reference; never `fixes`/`closes`/`resolves`). **T3–T6 form one coordinated landing** through the Backlog parent — the evidence commit (T3), the atomic machinery commit (T4), the review record (T5), and the closeout package (T6) are not independently releasable; intermediate commits exist for revertibility, not partial landing. Anything beyond the spec's explicit requirements is labeled **plan-added**. Validation commands run from the implementing checkout root. Record observed results, not expected results, in the progress doc. Implementation begins only after the exact committed Spec + Plan tuple receives an `implementable` verdict from `spec-plan-readiness`; a blocked verdict authorizes no edits, no dispatches. **Isolation:** the implementing run's worktree arrangement follows its own contract — but before touching the skill directory (the T3 log file and the T4 skill edit both land inside it), resolve the installed skill symlink destination and **establish** the arrangement: if the installed skill resolves into the editing checkout and no live-edit arrangement is explicitly authorized, **stop before editing** — record the exposure and reconcile the isolation contract first; never retarget symlinks or run the installer. **Plan-added.**

## Goal

Implement `docs/spec/model-routing-reeval.md` (11 scenarios S-001…S-011): execute one evidence-driven re-evaluation of the canonical role→model table for the claude-sonnet-5-6 trigger — fresh pricing, latency, and capability evidence per consultation role × candidate gathered **before** any table edit; per-role replace/retain/inconclusive verdicts recorded and cited ("no change warranted" is a legitimate evidence-backed outcome); the durable, append-only evidence record pinned into the model-routing skill at `.agents/skills/model-routing/references/evaluation-log.md`; dispatch-resolution verification with preferred-vs-executable wiring handling; unconditional live backend-tier and RPCE `models.*` dispositions surfaced propose-only; and the standing spec + matrix gaining the persistent deltas as fresh-ID additions in the same change-set as the skill edit.

## Summary

Evidence first: T1 binds the contract and inventories every seam that quotes the canonical block; T2 observes the live runtime (both governed settings, every backend role label, catalog state) and gathers fresh, cited comparison evidence; T3 decides verdicts, verifies exact-ID dispatch (recording quota-degraded outcomes honestly), and publishes the complete dated evidence record; T4 applies the verdicts to the table and lands the skill procedure extension + standing spec S-010…S-019 + matrix rows as one atomic commit citing the committed record; T5 validates the coordinated change (controlled walkthroughs for branches the live run didn't exercise, a Review & Refine consultation with degraded-lane allowance) and surfaces the propose-only report; T6 produces the issue conformance matrix and conditionally promotes the spec status. No model is selected in advance; no runtime settings are ever written by the run.

## Background

Curated seam evidence (probe-verified on branch `backlog/36-model-routing-reeval` @ `c0a0be8`, clean tree; three planning lanes — skill seam probe, spec/prior-art probe, external research probe — plus live settings/catalog reads in the planning session, 2026-12-27; reconciled against a two-lane oracle planning group whose third lane failed on the live Claude quota limit, the exact degraded condition S-007 must handle).

### Contract and trigger

- Spec `docs/spec/model-routing-reeval.md`, blob `5eb31fc56a1fcb9e2b75433a16a0cf619896030c` @ `c0a0be8` (branch tip; merge-base with `main` = `f7cb678`, which is main's tip). Spec index row `docs/spec/README.md:20`, status `draft` (closeout flips `draft → active` per the #37/#41 landing precedent). `docs/spec/model-routing-reeval.conformance.md` does not exist yet — T6 creates it.
- Issue moonray/repoprompt-workflows#36 (OPEN, priority:p2, status:in-progress): session hooks flagged drift three times on 2026-12-21/22 — `claude-sonnet-5-6` (released 2026-12-21) postdates every Claude pick. Acceptance criteria: run the re-evaluation per the skill's refresh discipline, update the canonical table + RPCE `models.*` recommendations it governs, record the evidence table wherever the skill pins it.
- Orchestrator contract (Backlog run 2026-12-26): evidence-gathering precedes any table edit; verdicts recorded per role; the quota-degraded verification route is allowed and must be recorded.

### Current table state — `.agents/skills/model-routing/SKILL.md` (78 lines, single file; `references/` does not exist)

- Table `:12–16`, as-of line `:10` (canonical as of 2026-12-21; prior re-eval 2026-12-12): Context & Discovery → GPT-6.2 Sol (high), carrying an unresolved GLM-5.4 latency observation (`:14`); Review & Refine → Claude Opus 5.6 (medium), with Sonnet 5.6 evaluated and deferred 2026-12-21 (`:15`); Escalation → GPT-6.3 Astra or Claude Fable 5.2 (`:16`).
- Invariants `:18–24` (lane economy, cache-first economics, cross-family review, bounded escalation, availability-is-correctness). RPCE wiring prose `:39`: `models.planning_model` mirrors Context & Discovery; `models.additional_oracle_models` carries the Review & Escalation picks; catalog-lag incident record — `claude_code__claude-opus-5-6:medium` was settings-accepted then dispatch-rejected (published layer unchanged since 2026-12-09); interim alias `claude_code__opus:medium` verified 3/3 lanes 2026-12-22; swap-forward condition = the options list serves the stable 5.6 id.
- Backend tiers `:41–48` (explore/design cheap; engineer/pair full; verify defaults via `agent_manage` `list_agents`; roster-reminder hook covers `gpt-*`/`claude-*` only — GLM-family blind spot at `:48`).
- Triggers `:56–61`; procedure `:63–70` (roster first → fresh cited pricing → labeled benchmarks → invariants → rewrite/bump/same-change → propose-only → report block `:71–78`). No first-class retain/inconclusive verdict discipline and no evidence-record home — exactly the gaps the re-eval spec closes. **Tension to resolve in T4:** the procedure's step-5 date bump is unconditional while run S-006 makes it conditional, and the availability invariant's roster-visibility test predates the dispatch-resolution sharpening — new scenarios alone would leave contradictory instructions, so the affected existing text is amended (bodies and constraints only; headings untouched).

### Standing spec + matrix

- `docs/spec/model-routing.md` (102 lines, issue 7, status implemented): scenarios S-001…S-009 plus S-002b — fresh IDs start at **S-010**; existing scenario headings must stay untouched. Constraints carry "a table entry must name a model verifiably present in the runtime roster" (the dispatch-resolution sharpening the re-eval spec's Problem requires, with S-008's preferred-vs-executable allowance) and workspace portability "no live setting values baked in" (needs the clarification that dated observed values belong in the evaluation record — a reference file — not in reusable routing guidance).
- `docs/spec/model-routing.conformance.md` (50 lines, `audited: 2026-10-10`): `| Section | Item | Status | Evidence | Note |` rows citing SKILL.md line ranges and timestamped live probes; append-only, dated Note annotations (`added 2026-12-21`); YAML coverage proof whose existing `audited:` range does not explicitly list S-002b/S-008 — the appended current proof must account for every heading explicitly and preserve the original as historical evidence.

### Live RPCE state (observed 2026-12-27 in the planning session — leads only; the implementing run re-observes everything)

- `models.planning_model` = `codex_custom_gpt-6.2-sol-high` (mirrors the C&D pick). `models.additional_oracle_models` = 2-item roster (contents masked in the settings summary — a masked summary is not an observation; T2 must obtain the complete ordered value through an authorized read path).
- Catalog options (generated 2026-12-27T07:56Z) still list **no Claude 5-6 stable ids** (Anthropic group ends at 5-5) — the catalog lag persists six days post-release; the Review lane's swap-forward condition is unmet; the interim alias is presumably still the resolvable Review wiring.
- Live condition: claude-5h quota failures on the opus lane (orchestrator-attested, night of 2026-12-26/27; the planning group's claude lane failed the same way) → dispatch verification may record "verification unavailable" (a defined S-007 outcome), and the run's own cross-family review may run degraded — record the unavailability as evidence and proceed on available lanes.

### External pricing snapshot (fetched live 2026-12-27 by the planning research probe — the implementing run re-fetches everything per the fresh-citation rule; planning prices are never run evidence)

- `claude-sonnet-5-6`: released 2026-12-21; $2 / $10 / **$0.10 cached** per MTok; 1M-token context at standard pricing; default effort medium; latency class Fast; 5m cache-write $2.50; batch 50%.
- `gpt-6.2-sol`: $2 / $10 / $0.10 (≤272K); Long $4 / $15 / $0.20. `gpt-6.3-astra`: $8 / $40 / $0.40; Long $16 / $60.
- `glm-5.4`: $1.40 in / $4.40 out / $0.26 cached; 1M context — **API now live** (drift vs the table's "not yet live" note); marathon-thinking latency issues reported (70–80 tok/s peak).
- Claude Opus 5.6 $4/$20/$0.20; Fable 5.2 $8/$40; Haiku 5.5 from $0.10/$0.50 (tiered above 100K-token prompts).

### Prior art

- The 2026-12-21 re-evaluation landed only in SKILL.md prose (commits `994cc08`, `b06f7ff`, `964f369`) — no durable evidence record exists (the gap this spec closes; no backfill per Non-Goals). The prior Sonnet 5.6 comparison in the Review row does **not** discharge this run's evidence requirements — the run re-evaluates from fresh, run-fetched evidence.
- Catalog-lag incident commits `d5ab7a3`, `146b963`; GLM 5.4 latency regression recorded at `SKILL.md:14` (commit `146b963`) — carried forward as an attributed historical operator observation until this run dispositions it.
- Original implementation (issue 7, 2026-10-10): `37c73b0`, `ec1d13f`, `3fb880a`, `2cca8a0`, `fcb3311`; #19 override-shape plan `docs/plans/oracle-override-shape.md` (commit `e3496cb`) — the override semantics live-verified there must survive T4 untouched.
- Roster-reminder hook `.agents/hooks/model-roster-reminder.py:33–36,159` — `gpt-*`/`claude-*` normalization only; family coverage documented at `docs/spec/model-roster-reminder.md:28`. Coverage extension is a spec Non-Goal; the run compensates via the unconditional live inventory.

### Repo plan conventions (from `docs/plans/buy-reuse-first-scan-gate.md` and the `spec-plan-readiness` skill)

- Task format `### T<N> — <title>` with numbered steps and per-task `**Files:** / **Depends on:** / **Scenarios:** / **Risk/rollback:** / **Success:**`; first-safe-task annotated; closing task→scenario and scenario→validation maps; Non-goals.
- Content-repo verification: markdown read-through, grep cross-reference resolution, git diff; no build, no test suite; controlled scratch walkthroughs for branches the live run doesn't exercise; the Backlog parent may rebase-replay branch commits — pre-merge SHAs are not landed revisions, so publication evidence cites stable file/section anchors and content blobs, never a future merge SHA.

## Design — resolved plan-level choices

Both completed planning lanes agreed on the seams; the reconciled picks below record the decisions, and the rejected single-lane alternatives are named so the reasoning survives.

### D1 — Evidence-first execution and the publication boundary

The run is a strict state flow; steps 1–8 precede any canonical table edit:

1. Verify contract identity and execution prerequisites (T1).
2. Observe live backend defaults and both complete governed settings values (T2).
3. Assemble the candidate inventory with invariant-based exclusions (T2).
4. Gather fresh pricing, latency, and capability evidence (T2).
5. Derive provisional role verdicts (T3).
6. Verify preferred identifiers and every identifier that would appear in a proposed settings value (T3).
7. Resolve wiring, backend corrections, final verdicts, and the date outcome (T3).
8. Finalize and commit the evaluation record (T3) — **the committed record section is the publication boundary**; the T4 skill edit cites that exact committed anchor, never a scratch document.
9. Update the canonical skill and standing contract atomically (T4).
10. Validate, review, report, and reconcile (T5–T6).

Evidence accumulates in the progress ledger as it is gathered; the evaluation-log section is written **once, complete**, from the frozen ledger content. Do not append a partially assembled run and subsequently rewrite it — a pre-commit draft may be reconstructed, but the log's append-only discipline starts at its first committed section.

**Interrupted-run rule:** resume an unpublished run only from the same verified contract identity, invocation-bound ledger evidence, and an **unchanged starting table** (re-check `git diff --exit-code "$implementation_base_sha" -- .agents/skills/model-routing/SKILL.md` plus the mutable runtime reads per D6); if the starting table changed since the freeze, redo the affected comparisons before publication; if the evidence is missing or unattributable, mark the attempt abandoned in the ledger and begin a new evidence pass.

*Rejected:* lane-A's single atomic publication commit bundling log + skill + spec + matrix — it loses the revertible separation between evidence and machinery and leaves the skill's citations pointing at uncommitted content; the evidence commit (T3) precedes the atomic machinery commit (T4) so every citation resolves against a committed anchor, and both land as one coordinated Backlog landing.

### D2 — Candidate inventory and invariant-based exclusions

The inventory is owned by the evaluation record, not by a second permanent registry. Build the universe from: each role's incumbents (including **both** Escalation alternatives — never quietly collapse an alternative or an effort range); the triggering release (claude-sonnet-5-6); every model carrying an unresolved observation in the current table (GLM 5.4 — applied across all three roles, not just its note's location); and any additional credible challenger found during fresh research, with its inclusion reason recorded. Minimum starting inventory before exclusions:

| Role | Required starting candidates |
|---|---|
| Context & Discovery | GPT-6.2 Sol; Claude Sonnet 5.6; GLM 5.4 |
| Review & Refine | Claude Opus 5.6; Claude Sonnet 5.6; GLM 5.4 |
| Escalation | GPT-6.3 Astra; Claude Fable 5.2; Claude Sonnet 5.6; GLM 5.4 |

Per role × candidate, record **Included** (evaluate against the role's invariant) or **Excluded** (name the forbidding invariant and the conflicting selection it actually forbids — an exclusion is recorded against the pairing, not against the candidate globally). Rules:

- Missing availability, poor benchmarks, expensive pricing, unverified evidence, and slow response are evaluation or verification **outcomes**, not automatic exclusions — only an invariant excludes (S-001).
- Preserve excluded pairings in the inventory.
- Do not auto-exclude a Context candidate merely because the incumbent reviewer shares its family — evaluate Context & Review as a **constrained pair**: compare valid cross-family combinations before declaring winners; if Context changes family, recheck Review; if the pair cannot be jointly justified, leave the affected role(s) inconclusive rather than imposing an arbitrary winner.
- Evaluate Escalation alternatives individually; preserve both when both remain justified.
- No scoring framework or numerical weighting — the existing role invariants stay decisive.

### D3 — Durable evaluation record

**File:** `.agents/skills/model-routing/references/evaluation-log.md` (new; append-only; owned by the skill directory so it travels with the symlink — the chrome skill's `references/` precedent).

**Anchor convention:** heading `## Evaluation YYYY-MM-DD` (UTC run date, not the planning date; record timezone where a cross-midnight observation needs it), giving anchor slug `#evaluation-yyyy-mm-dd`; additional runs the same day append `## Evaluation YYYY-MM-DD-2`, `-3`, …. The first heading is never renamed when a later same-day run occurs. **Plan-added:** immediately before appending, re-read the log and verify the proposed anchor is unused and prior content byte-identical; a competing append is reconciled by allocating the next ordinal — never overwriting another run; if the same run is already present, do not append it again. No backfill of pre-spec runs (the 2026-12-21 re-eval included).

Section structure (in order), per the spec's Proposed Surface:

| Block | Required content |
|---|---|
| Run identity | Date, anchor, trigger and its source, starting table/as-of date, run scope, whether the global date will change |
| Candidate inventory | Role, candidate, inclusion origin (incumbent / trigger release / unresolved observation / fresh research), included-or-excluded state, exclusion invariant where applicable |
| Sources | Section-local citation labels, source URL or identifiable observation, retrieval date, applicable model/tier |
| Role comparisons | Role × included candidate: model, compared effort(s), input/output/cached-input pricing — each value with amount, currency, per-token denominator, applicable tier, and a source citation fetched this run — latency signal with provenance label and what was observed, capability verdict against the role's demands |
| Role verdicts | One replace/retain/inconclusive per role; rationale tied to comparison labels and the deciding invariant; adverse-signal dispositions |
| Dispatch verification | Exact attempted ids (provider-qualified, with effort), dates, attributable lane outcomes and evidence; interim ids and what they actually served; swap-forward conditions |
| Backend defaults | Every role label's live-listed default (hook-unmonitored families included) with keep-or-correct disposition and evidence |
| RPCE dispositions | Both governed keys' exact observed values; `propose <complete exact value>` or `keep <reason>` per key |
| Publication outcome | Prior and resulting as-of date, unresolved gaps, reportable limitations |

Pricing and evidence rules: normalize compatible units for analysis but retain the source's original units and tier; never compare batch pricing against standard interactive without identifying the difference; never substitute cache-write pricing for cached-input pricing; never infer a missing cache price from a sibling model; missing information is not zero — mark it `unverified` with the reason; distinguish provider-published capability claims from independently measured benchmarks and operator observations. Latency provenance labels are exactly `measured`, `operator-reported`, `published` — record what was actually observed (time to first token, throughput, total duration, or a qualitative observation) and never present them as interchangeable; no signal → `unverified` with the missing observation named. The GLM 5.4 regression is carried forward as an attributed historical operator observation until this run dispositions it — never relabeled as a new measurement.

### D4 — Verdict semantics and the publication algorithm

The verdict is a closed three-way decision; no silent fourth state ("unchanged pending review") is permitted.

| Verdict | Evidence requirement | Canonical row | Record |
|---|---|---|---|
| `replace` | A challenger (or changed effort) better satisfies the role's invariant | Change that row's preferred model and/or effort; rationale cites the evidence section | Record previous and new selection, decisive evidence, invariant |
| `retain` | A recorded comparison justifies the incumbent | Preserve selection; rationale updated to cite the comparison | Record the comparison and why the incumbent holds |
| `retain` with missing evidence | Only if the rationale explains why the missing evidence cannot change the decision | As retain | Name the missing evidence and its non-decisiveness |
| `inconclusive` | Evidence cannot justify either outcome | Leave the row **byte-identical** | Record what is missing and what would complete it; surface the gap in the report — retain is never a substitute |

Publication algorithm: assess per invariant → decide Context & Review jointly with cross-family validity → decide Escalation on raw capability → disposition every adverse latency signal → dispatch verification → reconsider any provisional conclusion materially affected by verification → finalize exactly one verdict per role → update each conclusive row independently → advance the global as-of date **only if all three verdicts are conclusive**.

| Run outcome | Row treatment | As-of date |
|---|---|---|
| Three retains | All three rationales refreshed with citations | Advance |
| Replace + retain mix | All conclusive rows refreshed | Advance |
| One or more inconclusive | Refresh only conclusive rows | **Preserve** — and the report states no full-table as-of was established |
| All inconclusive | All rows preserved | Preserve |

A verification outage is not automatically a capability verdict: it bars the unverified id from settings proposals, and it makes a role inconclusive only when the missing verification is **material** to justifying the preference — not merely because a provider was inaccessible.

### D5 — Dispatch verification and executable wiring

Verification is by **actual oracle dispatch at the exact model-and-effort id** (may ride a real consultation); settings-write acceptance, options-list visibility, a display name, a historical alias success, or a sibling lane's result are each insufficient alone.

For every model named as a preferred selection — including named Escalation alternatives and **each exact offered effort a retained range represents** (a retained `low–medium` range attempts both `low` and `medium`, per-variant outcomes recorded, unverified variants named) — and every id that would appear in a proposed settings value:

1. Obtain the exact provider-qualified id and effort from authoritative runtime information or the verified intended provider form (never a bare catalog id or an effort range as the request).
2. Attempt an actual dispatch exercising that id; reuse attributable lanes from genuine consultations where possible.
3. Record the attempted id, date, attributable lane, and outcome — a usable receipt identifies all four.
4. Classify:

| Outcome | Required evidence | Proposal eligibility |
|---|---|---|
| `resolved` | Positive evidence the dispatch resolved that exact id+effort on the attributed lane | Eligible |
| `confirmed rejection` | An explicit unknown/unavailable-model rejection attributable to that exact id in a valid request (a malformed request or another lane's failure is not evidence) | Ineligible |
| `verification unavailable` | Quota, provider outage, or an unobservable lane outcome on an issued attempt (preserve healthy lane results from the same call) | Ineligible |

`not attempted` (the runtime could not issue the required attempt at all) is distinguished from all three and leaves that verification incomplete. One evidenced attempt per exact id is reusable across roles and settings. A successful group response does not verify an individual failed or unidentified lane; resolution is distinct from answer quality. Only resolved effort variants enter proposed wiring — a retained range with partly unverified variants records which variants remain unverified.

**Quota-degraded route** (designated): record the affected attempt as `verification unavailable`; preserve attributable evidence from independently successful lanes; continue evidence gathering and the run's own review on available lanes; record which normal cross-family review coverage was unavailable; never interpret quota exhaustion as resolution or as confirmed catalog rejection; do not alter the roster to bypass it. **Plan-added:** retry bounds per the repo's retry discipline — a deterministic id rejection is never retried unchanged; a transient failure permits one unchanged retry.

**Preferred vs executable wiring:**

| Preferred id | Interim id | Required result |
|---|---|---|
| Resolved | — | Exact proposal eligible |
| Confirmed rejection | Independently resolved | Canonical row still names the preferred selection; proposal carries only the resolved interim wiring; swap-forward condition recorded |
| Confirmed rejection | None resolved | Record the gap; **no wiring change proposed** |
| Verification unavailable | Existing wiring observed | Explicit `keep` of current wiring unless a complete independently verified alternative is justified |
| Verification unavailable | No verified alternative | Record inability to verify; do not manufacture a replacement |

For an interim alias, record its exact id and its rolling-resolution limitation; if the resolved underlying model cannot be established, do not claim the alias serves the preferred model. The swap-forward condition requires the stable id to become available **and resolve through actual dispatch at the intended effort** — an options-list appearance alone is a reason to retry, not evidence. Never present quota unavailability as confirmed catalog lag.

### D6 — Backend defaults and the governed-settings inventory

**Backend (S-009, unconditional):** invoke the live `agent_manage` → `list_agents` read regardless of whether the trigger touches a backend family. For every role label returned: record the label and live default; identify its tier; compare generation and tier against fresh evidence; record a reasoned keep or a proposed correction (with supersession/tier-mismatch evidence); include hook-unmonitored families (GLM especially). An absent expected label or an unattributable extra label is recorded as a discrepancy and resolved from the authoritative listing — never guessed or silently omitted. A missing or unreadable live default is **not** an observed default: the S-009 inventory is incomplete and closeout is blocked until it is read. If a corrective target cannot be substantiated, surface the stale default and the prerequisite for a concrete correction rather than guessing an id.

**Settings (S-010, unconditional):** read both governed keys afresh through read-only operations — `models.planning_model` (one complete provider-qualified id) and `models.additional_oracle_models` (the entire ordered list with effort qualifiers). A roster count, masked summary, inferred prior value, or previous log entry is not an observation; obtain the unmasked ordered value through an authorized read path. Per key, the disposition is either **Propose** (complete exact intended value; reason; every member id dispatch-resolved this run; order and effort qualifiers preserved) or **Keep** (the observed value and an explicit reason — stated as the observed value and reason, never as "members verified"). Roster rules: start from the observed order and identify each member's purpose; preserve order and qualifiers unless evidence justifies a change; preserve unrelated members rather than dropping them implicitly; if a slot cannot be attributed confidently, keep with the mapping ambiguity explained — never construct a speculative replacement; if the complete desired executable value already equals the observed value, keep with the interim/gap rationale rather than proposing an identical write; propose the **entire** resulting roster including unchanged members; if any member of a proposed value is unverified, do not propose it — use an explicit keep explaining the unresolved verification. **Plan-added:** if the two keys' proposals are only coherent together, state that dependency in the report. No `app_settings` write, temporary change, trial write, or write-and-restore probe in any branch; backend corrections are recommendations only. Re-read both values and the backend listing before publication — if another actor changed either, recompute the affected disposition and repeat affected verification; unstabilizable state is reported and completion withheld.

### D7 — Skill changes and interface preservation

`.agents/skills/model-routing/SKILL.md` — modify existing sections, no alternative procedure:

| Section | Change |
|---|---|
| Recommended RepoPrompt Architecture `:8–16` | Apply D4 verdicts: update only conclusive rows (inconclusive rows byte-identical); each conclusive row's `Why` cell cites the committed evidence section; advance or preserve the as-of date per D4 |
| Invariants `:18–24` | Sharpen availability from roster visibility to **dispatch resolution** with explicit preferred-vs-executable gap handling (a preferred selection with a reported gap is not an executable dispatch target; never silently route it) |
| Applying the routing `:26–39` | Preserve role selection and #19 override semantics; distinguish preferred models from verified executable ids |
| RPCE wiring paragraph `:39` | Separate the historical catalog-lag evidence from current operational guidance; reference this run's record for current wiring state; retire the options-only swap instruction in favor of the D5 swap-forward test |
| Backend session roles `:41–48` | Require the unconditional live inventory during every re-evaluation, retaining the tier-routing guidance |
| Re-evaluation `:54–70` | Extend the procedure with the persistent discipline: candidate inventory with recorded exclusions, the pinned record home, verdict shapes, latency disposition, dispatch-resolution verification, preferred-vs-executable handling, unconditional backend/settings inventory |
| Report template `:71–78` | Preserve the canonical three-role form; add the reporting obligations immediately after it |

Keep unchanged: frontmatter and description, role names and table columns, lane economy, escalation threshold semantics, trigger classes, role-based call sites, the report block's format. Link form: relative `references/evaluation-log.md#evaluation-<date>` from the skill, with the repository-relative path named in the procedure text (no machine-specific paths). `Why` cells summarize decisive evidence, not pricing tables — the log is the comparison-evidence owner; the skill remains the routing owner.

The final user-facing report contains: (1) the canonical three-role block; (2) per-role verdicts and the as-of outcome; (3) the durable evidence-section reference; (4) every unresolved verification and latency limitation; (5) backend default dispositions and proposed corrections; (6) both exact RPCE dispositions with complete proposed rosters; (7) any interim wiring and swap-forward condition; (8) any quota-degraded review coverage. Propose-only — no application step exists.

### D8 — Standing contract reconciliation

`docs/spec/model-routing.md`: append ten fresh sequential scenarios after S-009, 1:1 with the run spec's S-001…S-010, in the existing Given/When/Then style:

| Standing ID | Persistent obligation | Run scenario |
|---|---|---|
| S-010 | Candidate inventory and invariant-based exclusions, recorded per run | S-001 |
| S-011 | Pinned, uniquely anchored, complete evidence record at the named home | S-002 |
| S-012 | Recorded adverse latency receives an explicit reasoned disposition | S-003 |
| S-013 | A replace verdict rewrites the row and cites the record | S-004 |
| S-014 | A retain verdict records and cites the justifying comparison | S-005 |
| S-015 | An inconclusive verdict preserves the row, blocks the global date bump, and reports the gap | S-006 |
| S-016 | Verification is by exact-id dispatch with recorded outcomes; settings acceptance is insufficient | S-007 |
| S-017 | Preferred selections and executable wiring stay distinguishable; gaps carry verified interim wiring or no change, plus a swap-forward condition | S-008 |
| S-018 | Every backend role-label default is inspected live each run; stale defaults surface propose-only | S-009 |
| S-019 | Both governed settings keys receive complete observed-value dispositions: verified complete proposals or explicit keeps | S-010 |

*Rejected:* the 9-scenario mapping that folds inventory into the record scenario — the 1:1 mapping keeps S-011's conformance audit mechanically checkable against the run spec and mirrors its granularity.

Reconcile existing text **without changing any heading** (bodies and constraints only, each gaining a superseding dated matrix row in D9):

- **Constraints, roster verifiability** → verified by actual dispatch, with explicitly identified preferred-selection gaps allowed under the new S-017.
- **Constraints, workspace portability** → dated observed settings values belong in historical evaluation records (the reference file), not baked as current configuration into reusable routing guidance.
- **S-005 Then** → conditional date advancement and per-verdict updates replace the unconditional rewrite-and-bump.
- **S-006 Then** → keeps mismatch reporting and re-evaluation triggering, referencing the disclosed preferred/executable exception; no silent fallback.
- **Proposed Surface** → distinguish the preferred model identity from executable settings ids in the recommendation table; amend the **As-of date** field description to the last date on which all three roles were conclusive (individual conclusive rows may carry newer cited evidence — the D4 semantics), superseding "publication date of the current picks"; add concise evidence-record, verdict, dispatch, backend-inventory, and settings-disposition descriptions referencing the new scenarios.
- **S-002b When wording** (**plan-added**) → the parenthetical "(one lane)" contradicts the #19 live-verified override semantics the skill pins (`SKILL.md:20`, `:34–37` — lead-lane swap, never lane-count reduction) and the matrix note's own 2026-12-21 rewording record; the current coverage proof cannot truthfully assert reconciliation while it stands. Amend the When body (heading untouched) to "(lead-lane override)" and record the superseding dated matrix row — mirroring the already-landed 2026-12-21 Then rewording that missed this parenthetical.

The standing spec owns persistent behavior, not this run's market evidence — it is not a duplicate of the run contract. **Plan-added:** carry a revision-scoped buy/reuse-first vacuity statement in the standing spec's Proposed Surface (this revision changes authoring text and document metadata; no commodity I/O or algorithmic implementation) if the trusted base's authoring gate requires it.

### D9 — Two separate conformance obligations

**Standing matrix** (`docs/spec/model-routing.conformance.md`): append-only — preserve every historical row and the original dated audit as historical evidence; append a distinctly dated current delta audit with: ten new primary rows (S-010–S-019); superseding rows for the amended constraints, S-005/S-006/S-002b bodies, and affected surface descriptions; evidence anchored to the updated skill sections, the committed evaluation section, and the T4 walkthrough outcomes recorded before the matrix append (settled staged-file anchors — never a fabricated future SHA); explicit distinction between observed run outcomes and controlled walkthroughs. Append a distinctly dated current coverage proof explicitly listing **every** heading — twenty after this change: ten existing (S-001…S-009 plus S-002b) plus ten additions — and every Proposed Surface element, preserving the original proof as history.

**Issue matrix** (`docs/spec/model-routing-reeval.conformance.md`, new at T6): created only after the run and coordinated change are validated. Contains: contract identity (spec + plan blobs, implementation base, audited revision, audit date); Goals 1–5; all five constraints; eleven distinct scenario reconciliations S-001–S-011; every evidence-record surface field; the routing-table extension and both settings-disposition shapes; the buy/reuse-first vacuity statement; relevant non-goal boundaries; explicit `audited` and `unreconciled` sets. Real evidence is mandatory for actual-run obligations; controlled walkthroughs cover alternate procedural branches only. A honestly-recorded `verification unavailable` satisfies the S-007 procedure without establishing that the id resolved; missing mandatory inventories or attempts remain gaps.

### D10 — Commit, activation, and revision identity

- Follow the implementing run's approved worktree/isolation contract; **verify the actual skill symlink destination before editing machinery** — do not assume isolation from the checkout name.
- One scoped, revertible commit per task; subjects `Refs #36` / `(#36)`, never closing keywords; T3–T6 are one coordinated landing (intermediate commits are not independent releases).
- No push, no PR, no merge, no issue-state change, no installer run, no symlink retargeting.
- **Plan-added:** record both content blobs and branch commit identities at each task; the Backlog parent verifies content identity after any rebase-replay before describing commits as landed; publication evidence uses stable file/section anchors and content blobs, never a future merge SHA.

## File-by-file impact

| File | Change | Task |
|---|---|---|
| `docs/plans/model-routing-reeval.md` | This plan; committed and bound to the spec before implementation — no implementation task edits it | (this commit) |
| `docs/progress/model-routing-reeval-loop.md` | **New, plan-added:** contract identity, observed baseline, per-task ledger, source/invocation evidence, validation outcomes, review coverage, handoff | T1, maintained through T6 |
| `.agents/skills/model-routing/references/evaluation-log.md` | **New:** complete append-only run section at the pinned home | T3 |
| `.agents/skills/model-routing/SKILL.md` | Verdict application, procedure extension, availability sharpening, wiring reconciliation | T4, atomic with both standing docs |
| `docs/spec/model-routing.md` | Fresh S-010–S-019; amended constraint/S-005/S-006 bodies and surfaces (headings untouched) | T4, atomic |
| `docs/spec/model-routing.conformance.md` | Dated delta audit: ten new rows + superseding rows + current coverage proof | T4, atomic |
| `docs/spec/model-routing-reeval.conformance.md` | **New:** issue conformance matrix | T6 |
| `docs/spec/model-routing-reeval.md` | Frontmatter status only, `draft → active`, conditional on full reconciliation | T6 |
| `docs/spec/README.md` | The #36 index status cell only | T6, atomic with the status promotion |

**Conditional propagation boundary:** T1 inventories every live artifact quoting the canonical block (`git grep` dispositions by path and heading); live operational duplicates update in the T4 atomic commit, historical evidence and role-only references stay unchanged; an externally-managed live duplicate blocks publication until its owning source is identified and coordinated — never silently ignored, never scope-expanded without reconciliation. No edits to workflow call sites, hook code or tests, the installer, runtime configuration, readiness machinery, or unrelated specs.

## Risks and migration

No executable API, runtime-settings schema, or installation protocol changes; the new persistent format is an additive markdown log; no backfill of historical prose.

| Risk | Prevention / recovery |
|---|---|
| Planning prices reused as present-day evidence | Run-fetched citation required for every quoted value; otherwise labeled unverified |
| Candidate omitted because its evidence is unfavorable or hard to fetch | Reconcile every required pairing against the D2 inventory; only invariants exclude |
| Cross-family violation from changing Context independently | Decide Context & Review as a constrained pair; validate before committing the record |
| Quota failure mistaken for rejection or success | Three distinct dispatch outcomes plus `not attempted`; lane-attributed evidence |
| Partial/masked roster presented as complete | Complete ordered value required; masked reads block T3 finalization |
| Unverified unchanged member inside a proposed roster | Every member verified or the entire proposal becomes an explicit keep |
| Incorrect date bump on mixed verdicts | Row-by-row + date comparison against the committed verdict ledger |
| Historical evidence accidentally rewritten | Prior log content verified byte-identical before append; matrix rows append-only |
| Skill live before standing contract reconciles | Symlink-destination verification at T1; T4 is one atomic commit |
| Rebase changes evidence identities | Blobs + anchors recorded per task; landed content re-verified, not pre-merge SHAs |
| Incomplete audit promoted as complete | Status flip gated on full reconciliation; otherwise stays draft |

**Rollback:** before landing, a failed check withholds the unpublished change-set (revert per task commit). After publication, correct guidance and standing contract **together**; never rewrite evaluation history — a factual error in a published section is remedied by a newly dated, explicitly superseding section plus the corresponding routing reconciliation. Runtime rollback is unnecessary: the run never writes settings.

## Implementation order

**Execution contract.** Start only after the exact committed spec + plan pair receives `implementable` from `spec-plan-readiness` — this plan is not that verdict. Bind `implementation_base_sha` and both tracked blobs before changes. Before **every** task verify the spec blob `5eb31fc56a1fcb9e2b75433a16a0cf619896030c` and the plan blob recorded at T1 (including immediately before T6's status-only edit). Validation commands below are instructions, not observed results — run from the implementing checkout root, observe producer exit statuses, distinguish expected no-match greps from errors, record actual outcomes in the progress doc.

| Task | Purpose | Depends on |
|---|---|---|
| T1 | Identity, isolation, inventory baseline | `implementable` verdict |
| T2 | Live observations and complete evidence gathering | T1 |
| T3 | Verdicts, dispatch verification, durable evidence publication | T2 |
| T4 | Canonical skill + standing contract, atomic | T3 |
| T5 | Coordinated validation, review, operator report | T4 |
| T6 | Issue conformance matrix and conditional promotion | T5 |

### T1 — Verify identity, isolation, and inventory baseline

**First safe task, conditional on the `implementable` verdict.**

**Files:** `docs/progress/model-routing-reeval-loop.md` (new).
**Depends on:** exact committed spec + plan passing readiness.
**Scenarios:** S-001, S-002, S-009, S-010, S-011 (prerequisites and seam validation).
**Risk/rollback:** ledger-only commit; stop before touching the skill on wrong lineage, unrelated dirtiness, or an undisclosed live quotation owner. Independently reversible.

1. Read the trusted base first (repository `AGENTS.md` and `.agents/rules/global.md` — contribution and validation rules), then verify identity and lineage, and record them:

   ```bash
   git status --porcelain
   git branch --show-current
   git rev-parse HEAD
   git merge-base --is-ancestor c0a0be8 HEAD
   git merge-base HEAD main
   git hash-object docs/spec/model-routing-reeval.md
   git rev-parse HEAD:docs/spec/model-routing-reeval.md
   git hash-object docs/plans/model-routing-reeval.md
   git rev-parse HEAD:docs/plans/model-routing-reeval.md
   ```

   Take `implementation_base_sha` and the approved plan blob from the readiness verdict's committed tuple (or the parent handoff), then confirm HEAD is that contract commit, the spec blob matches `5eb31fc56a1fcb9e2b75433a16a0cf619896030c`, both working-tree blobs match their tracked blobs, and the plan blob matches the approved value — stop and reconcile on any mismatch; explain any legitimate merge-base movement from `f7cb678` before proceeding.

2. Resolve the effective installed model-routing skill location and the implementing checkout path; establish the isolation arrangement per the Conventions note — if the installed skill resolves into the editing checkout and no live-edit arrangement is explicitly authorized, stop before any edit to the skill directory (this gates T3's log creation as much as T4's skill edit).

3. Inventory the seams and quoting artifacts, and classify every hit by path and heading (canonical owner / live duplicate / role-only consumer / historical example / contract / dated evidence — historical material preserved):

   ```bash
   git grep -nF 'Recommended RepoPrompt Architecture' -- .
   git grep -nE 'GPT-6\.2 Sol|Claude Opus 5\.6|GPT-6\.3 Astra|Claude Fable 5\.2' -- .
   git grep -nE '^### S-[0-9]{3}[a-z]?:' -- docs/spec/model-routing.md
   git grep -nF 'model-routing-reeval' -- docs/spec/README.md
   git ls-files -- .agents/skills/model-routing
   ```

   Confirm fresh standing IDs S-010–S-019 are free, the #36 index row is present at `draft`, and `references/evaluation-log.md` is absent (or, if present unexpectedly, verify lineage and plan for append-only).

4. Create the progress document with: contract identity, observed baseline (table rows, as-of, open observations), the D2 minimum candidate universe, the unresolved GLM observation, approved operational boundaries, the expected task sequence, and the quote-disposition inventory.

5. Commit only the progress document.

**Success:** contract blobs match the readiness-approved tuple; identity and isolation established (or the run stopped before editing); the ten existing standing headings identified; fresh IDs free; every quotation owner dispositioned.

### T2 — Observe live configuration and gather comparison evidence

**Files:** `docs/progress/model-routing-reeval-loop.md` (working evidence may also use invocation-local scratch outside the skill tree).
**Depends on:** T1.
**Scenarios:** S-001, S-002, S-003, S-009, S-010.
**Risk/rollback:** no table/log edit, no runtime mutation. Inaccessible sources legitimately produce `unverified` fields; a missing complete settings value or live backend inventory **blocks T3 finalization** — record the blocker and leave completion pending. Preserve exact attempts and gaps.

1. Read both governed RPCE settings through read-only operations for complete current values (ordered, with effort qualifiers); inspect options separately, recognizing catalog visibility is not dispatch resolution. A masked summary is not an observation — obtain the unmasked ordered value or record the blocker.
2. Read `agent_manage` → `list_agents`; capture every delegated-session role label and its actual default, checking the four documented labels and any additional families against D6.
3. Freeze the D2 candidate inventory: every inclusion origin, every invariant-based exclusion recorded; planning prices never eliminate candidates.
4. Re-fetch pricing and capability evidence from the canonical provider sources (the six URLs in References, following moved canonical documentation); use existing search/browser tooling where a plain fetch returns a JS shell; record the actual source and retrieval date per value.
5. Gather current long-context, agentic-coding, and instruction-adherence signal per role's demands, with comparability limitations; include the GLM latency observation and any further adverse signals (provenance-labeled).
6. Assemble role-comparison rows per D3; distinguish missing evidence from negative evidence; do not publish preliminary conclusions as verdicts.
7. Record observation identities, retrieval outcomes, and unresolved evidence in the ledger; verify the canonical artifacts remain untouched:

   ```bash
   git diff --exit-code "$implementation_base_sha" -- .agents/skills/model-routing/SKILL.md docs/spec/model-routing.md docs/spec/model-routing.conformance.md
   git diff --check
   ```

8. Commit the progress update only.

**Success:** every required pairing dispositioned; every included comparison complete or explicitly `unverified`; sources invocation-bound; backend and settings observations complete; no table edit.

### T3 — Decide verdicts, verify dispatch, and publish the evaluation record

**Files:** `.agents/skills/model-routing/references/evaluation-log.md` (new), `docs/progress/model-routing-reeval-loop.md`.
**Depends on:** T2.
**Scenarios:** S-001–S-010.
**Risk/rollback:** the log is a new persisted format — never commit placeholders as observations; reconstruct or withhold an incomplete section pre-commit. Post-commit factual errors get a superseding dated section, never a rewrite. The commit is independently revertible.

1. Derive provisional verdicts against the three role invariants; check cross-family compatibility of the Context/Review pair before finalizing either.
2. Disposition every adverse recorded latency observation (outweighed / decision-changing / insufficiently supported), for favored and rejected candidates alike.
3. Build the distinct set of preferred and proposed-executable ids requiring verification (exact provider/effort forms; rolling aliases identified separately).
4. Perform the actual dispatch attempts per D5 — riding real consultations where possible; bounded useful evaluation consultations otherwise; no dedicated probe tooling. Record exact receipts; apply the quota-degraded route where it fires; never count an unavailable lane as successful group verification.
5. Finalize each role's verdict and the global as-of result (D4 tables); **re-derive the required attempt set from the final verdicts and wiring decisions and verify no newly named preferred id or effort variant lacks an issued attempt** — a conclusive verdict requires an issued attempt (any of the three outcomes) for its preferred selection; an id whose attempt cannot be issued at all forces that role to inconclusive with the unissued attempt recorded as the missing evidence. Complete backend corrections and both settings dispositions; re-read the governed settings to detect intervening changes.
6. Construct the complete evaluation section per D3; verify the anchor is unique and prior content (if any) unchanged.
7. Read the complete record against S-001–S-010 and validate:

   ```bash
   grep -nFx "## Evaluation $RUN_HEADING" .agents/skills/model-routing/references/evaluation-log.md
   grep -nF "$RUN_ANCHOR" .agents/skills/model-routing/references/evaluation-log.md
   grep -nF 'models.planning_model' .agents/skills/model-routing/references/evaluation-log.md
   grep -nF 'models.additional_oracle_models' .agents/skills/model-routing/references/evaluation-log.md
   git diff --exit-code "$implementation_base_sha" -- .agents/skills/model-routing/SKILL.md
   git diff --cached --check
   ```

   The exact heading must match exactly once (a definition, not a mention); every in-record citation resolves to a section-local label; and the starting-table diff confirms the frozen comparisons were derived against the current canonical rows.
8. Commit the log and progress evidence together; record the evidence commit SHA and log blob for T4.

**Success:** exactly one complete anchored section; a verdict per role; every adverse signal dispositioned; mandatory live inventories complete; **every preferred selection (alternatives and retained-range effort variants included) carries an issued attempt with a recorded outcome, or its role is inconclusive with the unissued attempt named**; every proposed settings member dispatch-resolved or the proposal demoted to an explicit keep; the canonical skill still byte-identical to the implementation base.

### T4 — Update the canonical skill and reconcile the standing contract

**Atomic task: the skill, standing spec, and standing matrix land in the same commit.**

**Files:** `.agents/skills/model-routing/SKILL.md`, `docs/spec/model-routing.md`, `docs/spec/model-routing.conformance.md`, `docs/progress/model-routing-reeval-loop.md`.
**Depends on:** T3's committed, verified evidence section.
**Scenarios:** S-004–S-006, S-011 (primary); S-001–S-003, S-007–S-010 (applied to the landed record).
**Risk/rollback:** a partial release would create contradictory guidance or activate an unverified recommendation — never release a subset; revert the T4 commit as a unit on any failed check.

1. Verify the committed log blob matches T3's record and the anchor resolves; extract the verdicts and date outcome directly from the record.
2. Apply D7 to the skill: only conclusive rows change (inconclusive rows byte-identical); rationales cite the committed section; the as-of line advances or is preserved per D4; verification/wiring guidance reconciled without touching #19 override semantics; the procedure gains the persistent discipline; backend tier guidance and the report template preserved.
3. Apply D8 to the standing spec: append S-010–S-019; amend the constraint and S-005/S-006/S-002b bodies and the affected surfaces; all existing headings untouched; add the revision-scoped vacuity statement if required.
4. **Plan-added:** exercise the decision branches the live run didn't hit, via controlled markdown walkthroughs against the **staged** skill text — synthetic inputs, clearly labeled, never entered into the evaluation log:

   | Walkthrough | Expected observable result |
   |---|---|
   | All roles retain | Three refreshed rationales, unchanged selections, advanced date |
   | Challenger wins | Changed preferred model/effort with evidence citation |
   | Mixed conclusive/inconclusive | Inconclusive row untouched; global date preserved |
   | All roles inconclusive | Rows and date preserved; completion conditions reported |
   | Context changes family | Review reconsidered; no same-family published pair |
   | Favored candidate carries adverse latency | Explicit disposition in its rationale |
   | Stable id rejected, alias resolved | Preferred row retained; verified interim wiring + swap-forward condition |
   | Stable id rejected, no interim resolved | Gap reported; no wiring proposal |
   | Claude quota failure | `verification unavailable`; available lanes continue; no false rejection |
   | One proposed roster member unverified | Entire proposal withheld; explicit keep |
   | Backend family outside hook coverage | Live-listed default still inspected and dispositioned |
   | Second run the same date | New ordinal anchor; prior section unchanged |

   Record the outcomes in the progress ledger before the matrix cites them.
5. Append the D9 standing delta audit: ten new rows plus superseding dated rows; evidence cites settled staged-file anchors, the T3 evidence commit, and the recorded walkthrough outcomes — never a fabricated future SHA; append the current coverage proof (twenty headings explicitly listed), preserving the original as history.
6. Validate the staged state:

   ```bash
   grep -nE '^### S-[0-9]{3}[a-z]?:' docs/spec/model-routing.md
   git diff --cached -U0 -- docs/spec/model-routing.md
   git diff --cached --numstat -- docs/spec/model-routing.conformance.md
   git diff --cached -- .agents/skills/model-routing/SKILL.md
   git diff --cached --check
   ```

   Compare old and new heading lists directly: twenty distinct headings, the ten existing (including the unmodified S-002b) intact, ten additions; zero deletions in the matrix numstat (append-only). Resolve each new skill link against the committed log anchor; compare the table role-by-role with T3's verdicts; confirm the matrix's evidence references point at the correct updated sections.
7. Commit the coordinated machinery change and progress update together.

**Success:** the skill carries the full persistent procedure; table changes match the committed verdict ledger exactly; existing headings intact; the standing spec and matrix cover every persistent delta in the same commit; unexercised branches have labeled walkthrough results recorded before the matrix cites them.

### T5 — Validate the coordinated change and surface the recommendations

**Files:** `docs/progress/model-routing-reeval-loop.md`.
**Depends on:** T4.
**Scenarios:** S-001–S-011 (verification layer).
**Risk/rollback:** controlled walkthroughs (T4) cannot establish live runtime behavior — actual dispatch observations stay authoritative; degraded review coverage is reported, never counted as successful independent review.

1. Re-run T1's quote inventory; confirm every disposition still holds and no operational duplicate remains stale.
2. Audit the evidence-to-table transition against `implementation_base_sha` and the T3/T4 commits: record section, verdict citations, row preservation (inconclusive rows byte-identical), date outcome, adverse-observation coverage.
3. Conduct the change-set's Review & Refine consultation per the standing routing discipline, riding it as a real dispatch verification where it exercises a preferred id; record actual lanes and any quota degradation (the designated degraded route); independently check the review's conclusions against the changed artifacts — a review summary alone is not conformance. A material error routes to its owning task, is corrected with its dependent guidance together (append-only history preserved), and revalidates the impacted checks.
4. Verify the changed-path boundary:

   ```bash
   git diff --name-status "$implementation_base_sha" HEAD
   git diff --check "$implementation_base_sha" HEAD
   git diff --exit-code "$implementation_base_sha" -- .agents/hooks .agents/workflows scripts/install.sh
   git status --porcelain
   ```

5. Surface the report per D7's eight items (canonical block first; verdicts/date, evidence link, gaps, backend recommendations, both exact RPCE dispositions, interim wiring + swap-forward, degraded coverage) — propose-only, never applied. Record the report and delivery evidence in the ledger.
6. Commit the progress update with branch identities, content blobs, observed checks, and review coverage.

**Success:** the actual run passes its contract checks; unexercised branches have labeled walkthrough results; report recipients can distinguish preferred models, executable wiring, and unavailable verification; no settings mutation or out-of-scope machinery edit occurred.

### T6 — Produce the issue conformance matrix and promote conditionally

**Files:** `docs/spec/model-routing-reeval.conformance.md` (new), `docs/spec/model-routing-reeval.md` (status only), `docs/spec/README.md` (status cell only), `docs/progress/model-routing-reeval-loop.md`.
**Depends on:** T5 and independently verified T3/T4 evidence.
**Scenarios:** S-001–S-011 (full coverage proof).
**Risk/rollback:** an unsupported promotion misrepresents completion — withhold or revert the status-and-matrix commit as a unit; legitimate operational evidence is retained; the spec stays `draft` until reconciled.

1. Verify the original spec blob one final time (before any status edit), plus the plan blob, evidence log blob, and coordinated machinery content against the recorded task identities; re-verify landed content through `git show <landed-revision>:<path>` if the parent replayed/rebased commits — content identity, not pre-merge SHAs.
2. Run the `spec-conformance` discipline over the issue contract and produce the D9 matrix: every scenario read individually against the actual artifacts — a grep count alone is not coverage proof; real evidence for actual-run obligations; controlled walkthroughs credited only as alternate-branch coverage; an honestly recorded `verification unavailable` satisfies the S-007 procedure without claiming the id resolved.
3. Verify S-011 specifically against the T4 commit's file set: standing spec + matrix + skill landed together, ten fresh sequential IDs, existing headings unmodified.
4. Review the complete `audited` and `unreconciled` sets: a legitimate inconclusive verdict or unavailable dispatch outcome is not a divergence when the procedure and disclosures were followed; missing mandatory inventories or absent evidence remain gaps. Gate promotion on full reconciliation — unresolved items are recorded and promotion withheld pending explicit authorized disposition; no silent waivers.
5. When eligible, change only the spec frontmatter `draft → active` and the matching index status cell; validate the closeout package:

   ```bash
   grep -nE '^\| *S-0(0[1-9]|1[01])' docs/spec/model-routing-reeval.conformance.md
   git diff --cached -- docs/spec/model-routing-reeval.md docs/spec/README.md
   git diff --cached --check
   git diff --cached --name-status
   git hash-object docs/spec/model-routing-reeval.md
   ```

   Confirm the spec's new blob differs from the original only by the authorized status transition; confirm the eleven primary rows and every surface element appear with dispositions.
6. Commit the closeout package; hand the Backlog parent the verified branch revisions and content blobs. Issue closure, integration, push, and PR stay outside this run.

**Success:** eleven distinct scenario reconciliations; complete goal/constraint/surface coverage with an explicit `audited` set and empty-or-waived `unreconciled` set; accurate status agreement; a handoff that distinguishes branch evidence from subsequently landed revisions.

## Task → scenario traceability

All run-spec IDs refer to `docs/spec/model-routing-reeval.md`.

| Task | Scenarios | Responsibility |
|---|---|---|
| T1 | S-001, S-002, S-009, S-010, S-011 | Prerequisites, seam inventory, publication boundary, quote dispositions |
| T2 | S-001, S-002, S-003, S-009, S-010 | Fresh comparison evidence, adverse observations, live backend defaults, complete settings values |
| T3 | S-001–S-010 | Verdicts, exact-id dispatch verification, dispositions, durable record publication |
| T4 | S-001–S-011 | Persistent procedure + verdict application + standing spec/matrix synchronization |
| T5 | S-001–S-011 | Validation, alternate branches, review (degraded route allowed), report |
| T6 | S-001–S-011 | Full conformance reconciliation and conditional promotion |

Every scenario maps to at least one task; no scenario is deferred to an unspecified future run. Every Proposed Surface element (evidence-record fields, routing-table extension, `models.*` proposal list, buy/reuse-first vacuity) is covered by T3's record construction and T6's matrix audit.

## Scenario → validation map

Lowest faithful layers for a content repo: markdown/document integration for guidance, filesystem checks for the committed record and links, git comparison for row/date behavior, controlled walkthroughs for unexercised decision branches, and real provider/entrypoint observation for runtime facts — a static inspection never substitutes for a live dispatch or settings read.

| Scenario | Tasks | Layer | Decisive check |
|---|---|---|---|
| S-001 | T1–T5 | Document integration | Frozen incumbents, trigger, unresolved observations vs the inventory; every missing pairing carries a named forbidding invariant |
| S-002 | T2–T5 | Filesystem/document | Unique anchor resolves; every comparison shows three pricing dimensions + units/tier/source-fetched-this-run, latency provenance, capability verdict; prior content preserved |
| S-003 | T2–T5 | Policy walkthrough + actual evidence | Every adverse signal traces to an explicit disposition; the GLM observation cannot disappear silently |
| S-004 | T3–T5 | Git comparison | Each actual replacement: row's model/effort, evidence citation, date behavior per D4; branch walked if none occurred |
| S-005 | T3–T5 | Git comparison | Retained model/effort byte-same; rationale refreshed with cited comparison; all-retain advances the date |
| S-006 | T3–T5 | Git comparison + walkthrough | Inconclusive rows byte-identical; no global date advance; missing evidence + completion conditions in the record and report |
| S-007 | T3–T5 | Provider/entrypoint receipts | Exact id + effort + date + attributable lane + outcome per attempt; quota classified as unavailable, never rejection/success |
| S-008 | T3–T5 | Provider/entrypoint + walkthrough | Preferred row vs executable proposal separation; resolved interim ids only; swap-forward conditions recorded; no-interim branch yields no wiring change |
| S-009 | T2–T5 | Live runtime entrypoint | Complete `list_agents` observation matches the record, hook-unmonitored families included; stale defaults surfaced, never re-pointed |
| S-010 | T2–T5 | Live entrypoint + wire-value comparison | Complete raw settings values observed; proposals fully member-verified with order/qualifiers preserved, else explicit keeps; no write anywhere in the invocation record |
| S-011 | T1, T4–T6 | Git/document integration | T4 commit file set proves same-change-set landing; heading lists compared (20 headings, existing untouched); matrix citations resolve in the landed tree |

## Execution index

| Task | Goal | Done when | Key files | Dependencies | Size |
|---|---|---|---|---|---|
| T1 | Bind the contract and inventory the seams | Blobs verified, isolation recorded, every quote owner dispositioned, ledger committed | progress doc | `implementable` verdict | S |
| T2 | Complete live observations and fresh cited evidence | Every pairing dispositioned; fields complete or `unverified`; inventories complete; no table edit | progress doc (+scratch) | T1 | L |
| T3 | Verdicts, dispatch verification, record publication | One complete anchored section committed; every preferred selection attempt-issued or its role inconclusive; every adverse signal dispositioned; dispositions final | evaluation-log.md (new), progress doc | T2 | L |
| T4 | Atomic skill + standing spec + matrix reconciliation | One commit; 10 fresh standing IDs; headings intact; all citations resolve; walkthrough table complete before the matrix cites it | SKILL.md, model-routing.md, model-routing.conformance.md | T3 | XL |
| T5 | Coordinated validation, review, report | Review recorded (degraded allowed); report surfaced propose-only | progress doc | T4 | M |
| T6 | Conformance matrix and conditional promotion | 11-row matrix + full coverage proof; status flips only on empty-or-waived unreconciled; handoff recorded | model-routing-reeval.conformance.md (new), spec status, README row | T5 | M |

## Non-goals and execution limits

- No predetermined winner, pricing assumption, mandatory replacement, or mandatory retention — verdicts derive from recorded evidence plus the role's invariant.
- No redesign of the role taxonomy, lane economy, escalation behavior, or the canonical report format.
- No new benchmark harness, scraper, verification executable, hook, dependency, runtime adapter, or installation change; no `model-roster-reminder` family-coverage extension.
- No historical evaluation backfill.
- No changes to workflow call sites that correctly reference roles rather than model names.
- No silent settings mutation, temporary write, or automatic application of any proposal.
- No workaround that treats quota failures, settings acceptance, stale catalog entries, or unverifiable aliases as successful dispatch evidence.
- No issue-state changes, push, PR, merge, or closing commit keywords.

## Open questions and handoff

The spec records none. The outstanding market and runtime facts — current prices, capability signal, latency, live defaults, the complete additional-roster contents, dispatch availability — are **execution-time observations**, not unresolved design choices; the designated quota-degraded route is incorporated in D5. Missing mandatory live inventories remain blockers rather than speculative assumptions.

**First safe task:** T1 — verify identity, isolation, and inventory baseline, strictly after the exact committed spec-and-plan tuple receives an `implementable` readiness verdict. This plan is not that verdict.

## References

- Spec: `docs/spec/model-routing-reeval.md` (blob `5eb31fc56a1fcb9e2b75433a16a0cf619896030c` @ `c0a0be8`)
- Standing contract: `docs/spec/model-routing.md` + `docs/spec/model-routing.conformance.md`
- Procedure owner: `.agents/skills/model-routing/SKILL.md`
- Issue: moonray/repoprompt-workflows#36
- Readiness gate: `.agents/skills/spec-plan-readiness/SKILL.md`; conformance: `.agents/skills/spec-conformance/SKILL.md`
- Plan-format exemplar: `docs/plans/buy-reuse-first-scan-gate.md`; override-semantics prior art: `docs/plans/oracle-override-shape.md` (#19)
- Pricing sources (starting points — re-fetch at run time): https://platform.claude.com/docs/en/about-claude/models/overview · https://platform.claude.com/docs/en/about-claude/pricing · https://platform.claude.com/docs/en/models/sonnet-5-6/overview · https://developers.openai.com/api/docs/pricing · https://docs.z.ai/guides/overview/pricing · https://docs.z.ai/guides/llm/glm-5.4
