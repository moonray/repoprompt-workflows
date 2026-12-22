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
