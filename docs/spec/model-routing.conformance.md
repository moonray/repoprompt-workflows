---
title: Model Routing Skill — Conformance
issue: 7
spec: model-routing.md
audited: 2026-10-10
---

# Model Routing Skill — Conformance Matrix

Implementation audited: `.agents/skills/model-routing/SKILL.md` (canonical guidance artifact) plus the routing clauses at the oracle call sites in the workflows. Evidence = section/line citations.

## Matrix

| Section | Item | Status | Evidence | Note |
|---|---|---|---|---|
| Constraints | Table entries verifiable in the runtime roster | Conformed | pre-restart probes 2026-10-10 19:52Z (catalog 516; gap found, reported, tracked) + post-restart probes 21:47–21:48Z (catalog 528, +12; `models.planning_model` = `codex_custom_gpt-6.1-sol-high` via get, matching the ratified pick) | Sol 6.1, Opus 5.5, Astra, and Fable 5.1 all id-verified: Opus and Astra by invocation (connectivity pings answered 2026-10-10; the astra id was found in the codex models cache, slug `gpt-6-astra`, mapping to `codex_custom_gpt-6-astra-medium`), Fable 5.1 in catalog but credits-gated at the provider. Wired: `models.planning_model` = `codex_custom_gpt-6.1-sol-high`; `models.additional_oracle_models` = [opus-5-5:medium, gpt-6-astra-medium] (user-selected 2026-10-10). Fable 5.1 remains the ratified Escalation alternative in the table and re-enters the roster once usage credits are managed; slot in reserve (max 4) |
| Constraints | Workspace portability — no repo-specific paths, no live setting values baked in | Conformed | full-text scan of `model-routing/SKILL.md` | names setting keys (`:35`) but no current values; grep for repo paths: 0 matches |
| Constraints | Roles are the stable interface; models are replaceable data | Conformed | `model-routing/SKILL.md:14`, `:35` | call sites reference roles, never model names |
| Scenarios | S-001 Canonical dated block | Conformed | `model-routing/SKILL.md:12–19` | three roles with model/effort/rationale + as-of date on `:14` |
| Scenarios | S-002b Lane count matches consultation shape (lane economy) | Conformed | `model-routing/SKILL.md` "Lane count by consultation shape" block + the Lane economy invariant; call sites: `Deep-Review.md` standard preset (lead-lane override), `oracle-review-reminder.py` NUDGE (defers to the skill) | added 2026-11-05; full-group fanout reserved for disagreement-valued consultations; S-002b Then reworded 2026-12-21 to match the #19 live-verified override semantics (lead-lane swap, never lane-count reduction) |
| Scenarios | S-002 Verdicts route to Review & Refine, cross-family | Conformed | `model-routing/SKILL.md:18`, `:24` (cross-family invariant), `:31` (verdict mapping); call sites: `Spec.md` Phase 6, `Backlog.md` §3a gate 2, `Loop.md` Phase 2 step 5 | |
| Scenarios | S-003 Generation routes to Context & Discovery | Conformed | `model-routing/SKILL.md:17`, `:32`, `:35` (`models.planning_model` mirror) | |
| Scenarios | S-004 Escalation bounded to the stuck sub-task | Conformed | `model-routing/SKILL.md:19`, `:25`, `:33`; call sites: `Loop.md` Escape hatches (Repeated P0/P1), `Deep-Review.md` Phase 4 | escalation only at the calling workflow's repeat threshold |
| Scenarios | S-005 Re-evaluation refreshes in place, proposes settings | Conformed | `model-routing/SKILL.md:37–50` | triggers `:37–42`; fresh-evidence + cite-or-label rule `:45–47`; same-change propagation `:49`; propose-only `:50` |
| Scenarios | S-006 Unavailable model reported as defect | Conformed | `model-routing/SKILL.md:26`, `:45` | routing never silently skips a roster mismatch; the invariant fired live on 2026-10-10 — the ratified generation's absence was reported and drove the refresh plan (OQ-1) instead of a silent guess-set |
| Scenarios | S-007 Canonical report block | Conformed | `model-routing/SKILL.md:51–58` | verbatim block template |
| Scenarios | S-008 Detection surfaced, not silent | Conformed | `model-routing/SKILL.md` "Detect and suggest" section | the `model-roster-reminder` hook (#10) automates the comparison on roster-surfacing tool calls; the section covers agents that never trip the hook |
| Scenarios | S-009 Backend sessions route by role-label tier | Conformed | `model-routing/SKILL.md` "Backend session roles" section | added 2026-12-21; tier rule, `list_agents` default verification, and the hook's consultation-only scope all live in the section |
| Proposed Surface | Recommendation table fields | Conformed | `model-routing/SKILL.md:16–20` | Role/Model/Effort/Rationale columns; as-of date `:14` |
| Proposed Surface | Re-evaluation triggers | Conformed | `model-routing/SKILL.md:37–42` | all four trigger classes from the spec |
| Proposed Surface | Report block | Conformed | `model-routing/SKILL.md:54–58` |
| Proposed Surface | Backend session role tiers | Conformed | `model-routing/SKILL.md` "Backend session roles" | added 2026-12-21 |

## Coverage proof

```yaml
audited:
  - Constraints: roster verifiability (SKILL.md:26,45; verified post-restart 2026-10-10)
  - Constraints: workspace portability (full-text scan)
  - Constraints: roles-as-interface (SKILL.md:14,35)
  - S-001 .. S-007 (all scenarios)
  - S-009 backend session tier routing (added 2026-12-21)
  - Surface: recommendation table fields
  - Surface: re-evaluation triggers
  - Surface: report block
  - Surface: backend session role tiers (added 2026-12-21)
unreconciled: []
```

Every scenario, Proposed Surface element, and stated constraint was checked; none Diverged or Not-built. The former planning-mirror open question is resolved (post-restart verification above); the remaining Open Question (propose-only settings) is a recorded decision-pending, not a conformance gap.

## Delta audit 2026-12-27 (rpw#36 re-evaluation run)

Scope: the claude-sonnet-5-6 trigger run (issue #36) landed the persistent re-evaluation discipline in the skill and appended standing scenarios S-010–S-019, amending constraint and S-005/S-006/S-002b bodies and affected Proposed Surface descriptions (headings untouched). Evidence anchors: `.agents/skills/model-routing/SKILL.md` updated sections (table rows, Availability invariant, Applying-the-routing, Backend session roles, Re-evaluation procedure, report obligations), the committed evaluation record `.agents/skills/model-routing/references/evaluation-log.md` `## Evaluation 2026-12-27` (evidence commit 1079a9108249c1bf6f5f018c2186d8fe77bc03f8, blob da9ca528d928e0dd4dd1af5caa21bf2acf4807c9), and the controlled walkthrough outcomes W1–W12 recorded in `docs/progress/model-routing-reeval-loop.md` §T4 (recorded before this append). The 2026-10-10 audit above is preserved as history; its rows are not rewritten — superseded rows below carry dated supersession notes.

| Section | Item | Status | Evidence | Note |
|---|---|---|---|---|
| Scenarios | S-010 candidate inventory + invariant-based exclusions | Conformed | SKILL.md "Re-evaluation" step 2 (incumbents/ranges preserved, inclusion reasons, exclusion invariants recorded, excluded pairings kept); run record "Candidate inventory" (11 base pairings including 1 fresh challenger — zero exclusions, none silently dropped; 13 effective pairings per the record's -3 item 16 pair-completion rows) | observed live 2026-12-27 |
| Scenarios | S-011 pinned, uniquely anchored, complete evidence record | Conformed | SKILL.md "Re-evaluation" step 8 + the record itself: `references/evaluation-log.md` `## Evaluation 2026-12-27`, first section, all nine D3 blocks present (run identity / inventory / sources S1–S23+R1–R4 / comparisons / verdicts / dispatch verification / backend defaults / RPCE dispositions / publication outcome); heading matches exactly once (grep-verified) | observed; 13 effective pairings per -3 item 16 |
| Scenarios | S-012 adverse-latency dispositions | Conformed | run record "Role verdicts" — GLM signals outweighed-with-partial-corroboration (TTFT + marathon loops published; throughput conflict recorded), Sonnet speed outweighed, Sol unverified-named; Fable's Max-effort cost doubling is an economic signal per correction 9 (`-2`), not a latency disposition; walkthrough W6 | observed + controlled |
| Scenarios | S-013 replace rewrites row and cites record | Conformed (branch) | no replace verdict fired live — controlled walkthrough W2 against the staged procedure text | controlled walkthrough only |
| Scenarios | S-014 retain cites the justifying comparison | Conformed | SKILL.md table rows: all three Why cells cite `references/evaluation-log.md#evaluation-2026-12-27`; run record "Role verdicts" with per-role comparisons | observed — the live run's actual shape |
| Scenarios | S-015 inconclusive preserves row and blocks the bump | Conformed (branch) | no inconclusive verdict fired live — walkthroughs W3/W4; the conditional-advance rule is SKILL.md "Re-evaluation" step 8 + the amended S-005 Then | controlled |
| Scenarios | S-016 exact-id dispatch verification with recorded outcomes | Conformed | run record "Dispatch verification" receipts 1–6 (resolved ×4 ids across 3 consults; confirmed rejection with verbatim error for `claude_code__claude-opus-5-6:medium`; verification unavailable with provider error for `claude_code__claude-fable-5-2:high`); SKILL.md Availability invariant + procedure step 7 | observed |
| Scenarios | S-017 preferred vs executable wiring | Conformed | run record "RPCE dispositions" (keep of the verified alias with rolling-resolution limitation + swap-forward condition: served AND resolved); SKILL.md "Applying the routing" preferred/executable distinction; walkthroughs W7 (also live) and W8 | observed + controlled |
| Scenarios | S-018 backend live inventory, unconditional | Conformed | run record "Backend defaults" (`agent_manage` `list_agents` `roles_only=true`: all four labels on the GLM family — hook-unmonitored — each kept with reason; engineer/pair correction prerequisite recorded); SKILL.md "Backend session roles" re-evaluation-inventory bullet; walkthrough W11 (also live) | observed |
| Scenarios | S-019 both governed keys, complete propose-only dispositions | Conformed | run record "RPCE dispositions" (planning_model keep — member resolved; additional_oracle_models keep — both members resolved, identical-value rule applied, read-path for the masked summary recorded); nothing applied anywhere; walkthrough W10 | observed + controlled |
| Constraints | roster verifiability → dispatch resolution | Conformed | SKILL.md Availability invariant (dispatch resolution + gap handling); standing spec Constraints amended (supersedes the 2026-10-10 roster-visibility row, preserved above); live receipts 1–6 | superseding row, added 2026-12-27 |
| Constraints | workspace portability — dated observed values belong in the evaluation record | Conformed | standing spec Constraints amended (the reference file owns dated values; reusable guidance stays clean); SKILL.md carries no current setting values — wiring state points to the record | superseding clarification, added 2026-12-27 |
| Scenarios | S-005 conditional date advancement + per-verdict row updates | Conformed | standing spec S-005 Then amended (heading untouched); SKILL.md procedure step 8; live run: all three conclusive → as-of advanced 2026-12-27 with per-row citations | supersedes the 2026-10-10 S-005 row's unconditional-bump reading |
| Scenarios | S-006 mismatch reporting with the disclosed gap exception | Conformed | standing spec S-006 Then amended; live: the stable-id rejection was reported and recorded as a gap (receipt 4), never a silent fallback | supersedes the 2026-10-10 S-006 row |
| Scenarios | S-002b When wording | Conformed | standing spec S-002b When amended to "(lead-lane override)" — aligning with the #19 live-verified override semantics pinned in SKILL.md "Lane lead by consultation shape"; the 2026-11-05 row above recorded the rewording that missed this parenthetical | superseding row, added 2026-12-27 |
| Proposed Surface | Model = preferred identity; As-of = all-conclusive date; evidence-record / verdict-shapes / dispatch-verification / wiring surface sections; revision-scoped buy/reuse-first vacuity | Conformed | standing spec Proposed Surface amended (field descriptions + three new content sections plus the revision-scoped vacuity statement); each maps to SKILL.md procedure steps and record blocks | superseding row, added 2026-12-27 |
| Review remediation | T5 independent review (oracle group EC86D8D4, 3/3 lanes; verdict CHANGES REQUESTED, 0 P0) — findings remediated in the same change-set, verified by follow-up rounds of the same consultation | Conformed | superseding record sections `## Evaluation 2026-12-27-2` (13 items) and `-3` (4 items; verdict re-checks: retains stand, as-of stands); SKILL.md procedure reordered with the conditional-date rule restored at step 8 (settings-observation step 5; not-attempted → inconclusive; ordinal + no-interim clauses); availability invariant qualified (issued attempts for preferred picks; resolution required only for executable proposals); alias ids removed from current guidance; S-016/S-017/constraint cover the unavailable branch with unissued attempts routed to S-016; step citations in this audit repointed to the remediated numbering | remediation evidence: change-set diff, re-run validations, and the follow-up rounds recorded in the loop ledger §T5 — added 2026-12-27, post-review |

## Coverage proof (2026-12-27)

```yaml
audited:
  - Constraints: dispatch-resolution verifiability (supersedes roster-visibility row)
  - Constraints: workspace portability incl. dated-values-in-record clarification
  - Constraints: roles-as-interface
  - S-001 Canonical dated block
  - S-002 Verdict consultations route to Review & Refine
  - S-002b Lane count matches consultation shape (When amended 2026-12-27)
  - S-003 Generation consultations route to Context & Discovery
  - S-004 Escalation is bounded
  - S-005 Re-evaluation refreshes in place (Then amended 2026-12-27 — conditional advancement)
  - S-006 Unavailable model is a defect (Then amended 2026-12-27 — disclosed gap exception)
  - S-007 Canonical report block
  - S-008 Detection is surfaced
  - S-009 Backend sessions route by role-label tier
  - S-010 Candidate inventory and invariant-based exclusions (added 2026-12-27)
  - S-011 Pinned, uniquely anchored, complete evidence record (added 2026-12-27)
  - S-012 Adverse latency signals receive explicit dispositions (added 2026-12-27)
  - S-013 Replace verdict rewrites the row and cites the record (added 2026-12-27)
  - S-014 Retain verdict records and cites the justifying comparison (added 2026-12-27)
  - S-015 Inconclusive verdict preserves the row and blocks the date bump (added 2026-12-27)
  - S-016 Verification is by exact-id dispatch with recorded outcomes (added 2026-12-27)
  - S-017 Preferred selections and executable wiring stay distinguishable (added 2026-12-27)
  - S-018 Backend role-label defaults inspected live on every run (added 2026-12-27)
  - S-019 Both governed settings keys receive complete propose-only dispositions (added 2026-12-27)
  - Surface: recommendation table fields (Model = preferred identity; As-of = all-conclusive date, amended 2026-12-27)
  - Surface: re-evaluation triggers
  - Surface: report block
  - Surface: backend session role tiers
  - Surface: evidence record per re-evaluation run (added 2026-12-27)
  - Surface: verdict shapes (added 2026-12-27)
  - Surface: dispatch verification and executable wiring (added 2026-12-27)
  - Surface: buy/reuse-first vacuity, revision-scoped (added 2026-12-27)
unreconciled: []
```

Twenty scenario headings audited explicitly (S-001, S-002, S-002b, S-003, S-004, S-005, S-006, S-007, S-008, S-009, S-010 … S-019) plus every Proposed Surface element and all three constraints; nothing Diverged or Not-built. The 2026-10-10 coverage proof above is preserved as history.
