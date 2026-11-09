---
title: Oracle Override Shape
issue: 19
status: active
---

# Oracle Override Shape

## Problem
`ask_oracle`'s direct `model` override rejects picks that the no-override group consult serves without trouble: a bare Anthropic id (`claude-opus-5-5`) and even the bare id of the very model lane 1 serves by default (`gpt-6.1-sol-high`) both fail with `Oracle lane 1 uses unavailable model '<Display Name>'`, while the 3-lane group serves every model fine. The model-routing skill's only guidance — "ask_oracle's model override takes the specific model id" — names no id form, so every routed single-lane consultation (the skill's own lane-economy rule) is currently a coin toss, and the failure reads as "model unavailable" when the likelier cause is id-shape mismatch (settings address models provider-qualified, e.g. `models.planning_model` = `codex_custom_gpt-6.1-sol-high`).

## Goals
1. Establish, from live probe evidence, which `model` override id shapes lane 1 accepts (bare catalog id vs provider-qualified compound id vs settings-mirrored value).
2. Document the supported override shape in the model-routing skill so routed consultations name a working id form — or, if no shape is reachable, document overrides as currently unsupported with the group consult named as the workaround and the app-side defect recorded.
3. Reconcile the canonical Recommended RepoPrompt Architecture table (`.agents/skills/model-routing/SKILL.md`) against live `models.*` settings observed at implementation time, per the skill's own re-evaluation discipline.
4. Leave verbatim, reproducible evidence (call shape + outcome) for every probe, so the outcome is re-checkable by anyone.

## Non-Goals
- Fixing app-side model-resolution code (platform behavior; at most an app-side defect gets recorded in the skill text and issue).
- Mutating any `app_settings` value — the skill proposes, the user applies.
- Re-evaluating the roster's model choices beyond drift reconciliation (no re-ranking without fresh roster/pricing evidence).

## Constraints
- Probe budget is bounded: at most 4 live `ask_oracle` probe calls, each a one-word reply task. Two shapes are already probed and recorded (2026-11-09, orchestrator): bare `claude-opus-5-5` → rejected; bare `gpt-6.1-sol-high` → rejected. The matrix MUST include the provider-qualified compound form mirroring `models.planning_model` (e.g. `codex_custom_gpt-6.1-sol-high`).
- Every probe outcome is recorded verbatim (error string or lane completion) with its exact call shape in the loop progress doc.
- Repo-side changes are confined to `.agents/skills/model-routing/SKILL.md` (plus closeout artifacts under `docs/`); the issue's status and labels are untouched by the implementer.
- Verification oracles are grep-based (doc-only change); no test-suite changes are expected. If implementation discovers a repo-side script/hook cause, STOP and report — that changes the shape of the fix and the plan must be amended first.

## Scenarios

### S-001: Probe matrix executed and recorded
- **Given** the live RPCE workspace and the two pre-recorded bare-id rejections
- **When** the implementer runs the remaining probe shapes on fresh single-lane consultations (provider-qualified compound id mirroring `models.planning_model`; and, if that fails, one settings-mirrored value from `models.additional_oracle_models`)
- **Then** the loop progress doc carries a results table with one row per shape: exact id passed, verbatim outcome (error text or completed lane), and a reachability verdict — with no more than 4 total new probe calls

### S-002: Supported override shape documented (or unsupported declared)
- **Given** the completed S-001 matrix
- **When** at least one shape is reachable → the skill's RPCE-wiring guidance is rewritten to name that exact id form with a live-verified example; or when no shape is reachable → the skill documents direct overrides as currently unsupported, names the no-override group consult as the workaround, and records the app-side defect
- **Then** `.agents/skills/model-routing/SKILL.md` contains the outcome sentence(s), and the lane-economy rule no longer advises an override form that live evidence disproves

### S-003: Canonical table reconciled against live settings
- **Given** the roster block in `.agents/skills/model-routing/SKILL.md` (as-of 2026-10-10) and live `app_settings` `models.*` values read at implementation time
- **When** role picks are compared against the live roster (`models.planning_model` ↔ Context & Discovery; `models.additional_oracle_models` ↔ Review & Escalation lanes)
- **Then** any drift is reconciled in the same change per the skill's re-evaluation discipline (table rewritten, as-of date bumped, quoting artifacts updated) — or a no-drift finding is recorded with the compared values as evidence

### S-004: Grep oracle pins the documented shape
- **Given** the completed S-002 skill edit
- **When** `grep` runs for the documented override-shape sentence (or the unsupported-override declaration) in `.agents/skills/model-routing/SKILL.md`
- **Then** the sentence is present and greppable with a stable anchor, so a future silent removal or contradiction fails the recorded check
