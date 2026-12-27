---
title: Model Routing Skill
issue: 7
status: implemented
---

# Model Routing Skill

## Problem
Oracle consultations during spec, plan, and review work choose models ad hoc: cached-input economics and cross-family diversity are ignored, escalation quietly becomes "redo everything on a stronger model", and whatever picks were made go stale as models, rosters, and pricing change. The ratified Recommended RepoPrompt Architecture needs one canonical home so every oracle call site routes by role and refreshes in one place. The same choice appears one layer down — delegated backend sessions carry role-label default models (a cheap tier for read/analysis roles, a full tier for implementation roles) that no canonical guidance explains, so tier selection stays folk knowledge.

## Goals
1. Keep one dated, canonical Recommended RepoPrompt Architecture mapping each role to model, effort, and rationale.
2. Route oracle consultations by role at the spec/plan/review call sites, with workflows referencing roles rather than model names.
3. Bound escalation to the specific stuck sub-task.
4. Re-evaluate the table on defined triggers, from fresh roster/pricing/benchmark evidence, updating every quoting artifact in the same change.
5. Route delegated backend sessions by role-label tier, with the tier rule documented alongside the consultation table.

## Non-Goals
- Executing application code generation, or ranking consumer chat products.
- Benchmark-scraping infrastructure beyond bounded fetches during re-evaluation.
- Silently mutating user-owned runtime settings; `app_settings` changes are proposed, and the user applies them.

## Constraints
- A table entry must name a model verifiable by actual dispatch resolution at the exact model-and-effort id at publication time — settings-write acceptance and options-list visibility are not verification. A preferred selection whose issued attempt yields a resolution gap — confirmed rejection, or verification unavailable — is an explicitly recorded state, not a silent swap: the row still names the preferred selection, dispatch-verified interim wiring carries the executable load where it exists, and a swap-forward condition is recorded (S-017); a gap with no resolvable interim id proposes no wiring change. An id whose required attempt cannot be issued at all follows S-016's incomplete-verification rule (that role inconclusive), not this gap state.
- The skill is workspace-portable: no repo-specific paths, and no live setting values baked in (they go stale). Dated observed settings values belong in the evaluation record (the reference file the re-evaluation procedure pins), not in reusable routing guidance.
- Roles are the stable interface; model identities are data that re-evaluation may replace.

## Scenarios

### S-001: Canonical dated block
- **Given** an agent needing the current model routing
- **When** the model-routing skill is read
- **Then** it contains one Recommended RepoPrompt Architecture table with three roles (Context & Discovery, Review & Refine, Escalation), each naming model, effort, and rationale, plus an as-of date

### S-002: Verdict consultations route to Review & Refine
- **Given** an agent about to ask the oracle a verdict question (go/no-go readiness, issue clarity, spec cross-check, finding tie-break)
- **When** it selects the oracle model
- **Then** it uses the Review & Refine role's model and effort, whose model family differs from the Context & Discovery role's

### S-002b: Lane count matches consultation shape (lane economy)
- **Given** an agent about to consult the oracle, with the role picked per S-002/S-003/S-004
- **When** it chooses whether to pass a `model` override (lead-lane override) or consult the full oracle group (no override)
- **Then** routine single-opinion work (review passes, hook-nudged standard reviews, spec cross-checks, readiness/clarity verdicts) passes the Review & Refine model as the lead-lane override, while consultations whose value is independent disagreement (contested P0s, tie-breaks, escalation cross-checks, deep-review lanes) use the full group — a full-group fanout is never the unthinking default

### S-003: Generation consultations route to Context & Discovery
- **Given** an agent consulting the oracle to generate or synthesize (draft from a source request, deep plan, discovery synthesis)
- **When** it selects the oracle model
- **Then** it uses the Context & Discovery role's model and effort as published in the current table

### S-004: Escalation is bounded
- **Given** a sub-task has failed repeatedly or an unmet complex constraint has the run stuck
- **When** escalation is considered
- **Then** only that sub-task is re-consulted on an Escalation-role model, the escalation and its reason are recorded, and the rest of the run continues on its routed models

### S-005: Re-evaluation refreshes the table in place
- **Given** any trigger has fired (new major model release, roster change, pricing change, observed drift, or as-of date more than a quarter old when routing is next applied)
- **When** re-evaluation runs
- **Then** the table is rebuilt from roster, pricing (including cached-input), and benchmark evidence gathered fresh — cited, or labeled unverified — each conclusive row is updated with a rationale citing the recorded evidence, the as-of date advances only when every role's verdict is conclusive (an inconclusive role leaves its row untouched and blocks the advance), every artifact quoting the block is updated in the same change, and runtime-setting changes are proposed to the user rather than applied

### S-006: Unavailable model is a defect
- **Given** the table names a model
- **When** it is absent from the runtime roster
- **Then** routing does not silently skip it: the mismatch is reported and re-evaluation is triggered — with the disclosed exception that a preferred selection carrying a reported resolution gap (S-017) is an explicit, recorded state, never a silent fallback

### S-007: Canonical report block
- **Given** a (re-)evaluation completes
- **When** the result is reported
- **Then** the report contains the three-role Recommended RepoPrompt Architecture block with model, effort, and a one-line rationale per role

### S-008: Detection is surfaced, not silently absorbed
- **Given** an agent observes a roster, a provider model list, a release note, or benchmark news showing a generation newer than the table's as-of picks (or a pick gone missing)
- **When** the observation is made about drift in the table's picks or a backend role-label default
- **Then** the agent surfaces the drift to the user and suggests re-evaluation — it does not silently route stale picks or silently re-point settings

### S-009: Backend sessions route by role-label tier
- **Given** an agent dispatching a delegated child session (`agent_run`, `create_session`) and choosing its model
- **When** the task is narrow read-only analysis (probe, self-contained investigation, prose/report deliverable) or implementation work (including code edits)
- **Then** the narrow read-only analysis dispatches under a cheap-tier role label (`explore`, `design`) and the implementation work under a full-tier label (`engineer`, `pair`), letting each label's default model follow; a compound `model_id` is pinned only when the tier default is wrong for the task, with the reason recorded in the dispatch prompt or work record

### S-010: Candidate inventory and invariant-based exclusions are recorded per run
- **Given** a re-evaluation run (a trigger has fired)
- **When** the candidate set is assembled
- **Then** every consultation role's list includes its incumbents (alternatives and effort ranges preserved), the triggering release when one fired, every model carrying an unresolved observation in the current table, and any fresh challenger with a recorded inclusion reason; a pairing is excluded only by an invariant that forbids it, each exclusion is recorded with that invariant, and excluded pairings stay in the inventory

### S-011: The evidence record is pinned, uniquely anchored, and complete
- **Given** a re-evaluation run completes
- **When** its record is written to the home the skill's procedure pins (`references/evaluation-log.md`, append-only)
- **Then** one uniquely anchored dated section exists — prior content verified unchanged before appending — covering every consultation role and, per role × candidate: input, output, and cached-input pricing each with currency, units, tier, and a source fetched this run; a latency signal labeled by provenance (measured, operator-reported, published); and a capability verdict against the role's demands; every unverifiable value is labeled unverified

### S-012: Recorded adverse latency signals receive an explicit disposition
- **Given** the record carries a latency signal adverse to a candidate a role's verdict favors
- **When** the verdict is decided
- **Then** that signal receives an explicit disposition in the verdict's rationale — outweighed by other evidence, decision-changing, or insufficiently supported to weigh; silence about a recorded adverse signal is a defect

### S-013: A replace verdict rewrites the row and cites the record
- **Given** the evidence shows a challenger better serves a role under that role's invariant
- **When** the verdict lands
- **Then** the row names the new model and/or effort as the preferred selection with a rationale citing the evidence section, and the replace verdict is recorded there

### S-014: A retain verdict records and cites the justifying comparison
- **Given** the evidence shows the incumbent still holds under the role's invariant
- **When** the verdict lands
- **Then** the row is retained with its rationale updated to cite the comparison that justified retention, and the retain verdict is recorded — a retained pick is distinguishable from an unexamined one

### S-015: An inconclusive verdict preserves the row and blocks the date bump
- **Given** a role's evidence cannot justify either replace or retain
- **When** the verdict lands
- **Then** an inconclusive verdict is recorded with the missing evidence and what would complete it, the row is left byte-identical, the global as-of date does not advance while any role is inconclusive, and the gap is surfaced in the report

### S-016: Verification is by exact-id dispatch, with recorded outcomes
- **Given** a verdict names a model as a role's preferred selection (including named alternatives and each offered effort of a retained range)
- **When** roster verification runs
- **Then** it is an actual dispatch attempt at the exact model-and-effort id, with the attempted id, date, attributable lane, and outcome recorded (resolved / confirmed rejection / verification unavailable); an id whose required attempt cannot be issued at all is an incomplete-verification state that forces that role's verdict inconclusive, with the unissued attempt recorded as the missing evidence; settings-write acceptance and options-list visibility are not verification, and only a resolved outcome supports that id's appearance in a settings proposal

### S-017: Preferred selections and executable wiring stay distinguishable
- **Given** a role's preferred selection carries a dispatch-resolution gap (confirmed rejection, or verification unavailable), whether or not an interim id resolves
- **When** the run records the gap
- **Then** the canonical row still names the preferred selection, proposals carry only dispatch-resolved interim wiring with the swap-forward condition recorded (the stable id served **and** resolved through actual dispatch — an options-list appearance alone is a reason to retry, not evidence); when no resolvable interim id exists, no wiring change is proposed and the gap alone is recorded; verification unavailability on unchanged existing wiring yields an explicit keep

### S-018: Backend role-label defaults are inspected live on every run
- **Given** a re-evaluation run
- **When** backend defaults are checked
- **Then** every role label's live default is read from the runtime's agent listing — families the roster-reminder hook does not monitor included — and each carries a reasoned keep or a proposed correction with supersession evidence; stale defaults are surfaced, never silently re-pointed

### S-019: Both governed settings keys receive complete propose-only dispositions
- **Given** a re-evaluation run
- **When** the run reports its settings dispositions
- **Then** each governed key (`models.planning_model`, `models.additional_oracle_models`) has its current value observed this run and carries either a proposed complete exact value — every member id dispatch-verified, order and effort qualifiers preserved — or an explicit keep with reason; all surfaced to the user, never applied

## Proposed Surface

### Recommendation table
| Field | Description |
|---|---|
| Role | One of Context & Discovery, Review & Refine, Escalation. |
| Model | Preferred model identity — the row names the preferred selection; executable settings ids are dispatch-verified separately (S-016/S-017; current wiring state lives in the latest evaluation record). |
| Effort | Effort/reasoning level offered for that model. |
| Rationale | One-line why (economics, cross-family, capability). |
| As-of date | The last date on which all three roles were conclusive — advanced only when no role is inconclusive; individual conclusive rows may carry newer cited evidence. |

### Re-evaluation triggers
New major model release or roster change; pricing change (especially cached-input); observed quality or cost drift; as-of date more than a quarter old when routing is next applied.

### Report block
The three-role block (role: model (effort) — rationale) produced on every (re-)evaluation.

### Backend session role tiers
Tier rule for delegated child sessions: cheap tier (`explore`, `design`) for narrow read-only analysis; full tier (`engineer`, `pair`) for implementation work including code edits. Tiers reflect current default config — confirm via `agent_manage` `list_agents`. The roster-reminder hook compares `gpt-*` and `claude-*` ids only, so role-default drift in other families (e.g. GLM) needs manual `list_agents` re-verification.

### Evidence record (per re-evaluation run)
The append-only, uniquely anchored dated section at the home the skill's procedure pins (S-011): role × candidate pricing (input, output, cached-input — each with currency, units, tier, and a source fetched this run), latency signals by provenance, capability verdicts, per-role verdicts with explicit adverse-signal dispositions (S-012), dispatch receipts (S-016), backend-default dispositions (S-018), and settings dispositions (S-019).

### Verdict shapes
Each role's run outcome is exactly one of replace / retain / inconclusive (S-013–S-015), recorded with rationale tied to the evidence and the role's invariant; retain requires a cited comparison, and inconclusive preserves the row byte-identically while blocking the as-of advance.

### Dispatch verification and executable wiring
Preferred selections verify by actual dispatch at the exact id and effort (S-016); preferred and executable stay distinguishable, with dispatch-verified interim wiring and swap-forward conditions on gaps (S-017).

### Buy/reuse-first vacuity (revision-scoped)
This revision changes authoring text and document metadata only — no commodity I/O or algorithmic implementation is introduced; re-evaluation evidence gathering uses existing fetch/search/browser tooling and real dispatches.

## Open Questions
1. Should re-evaluation auto-apply runtime-setting changes when the user has pre-approved the exact keys? Recommendation: no — keep propose-only; settings are user-owned and a proposal diff is cheap to apply.
