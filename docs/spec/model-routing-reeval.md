---
title: Model Routing Re-Evaluation Run
issue: 36
status: active
---

# Model Routing Re-Evaluation Run

## Problem

The model-routing skill's refresh discipline fires on exactly the event issue #36 records — claude-sonnet-5-6 postdates every Claude pick in the canonical role→model table (consultation roles, backend session tiers, oracle roster, RPCE `models.*` selections) — but the discipline contracts the procedure, not the deliverable: evidence lands anecdotally inside table prose, so a completed re-evaluation leaves no structured, comparable record of what was priced, what latency was observed, and why each role's verdict fell as it did. Three gaps follow. First, "no change warranted" is not a first-class outcome — a retained pick looks identical to an unexamined one unless the comparison that justified retention is recorded durably, and a run that cannot gather decisive evidence has no honest shape at all. Second, the 2026-12-21/22 catalog-lag incident showed that settings-write acceptance does not prove oracle-dispatch resolution (`claude_code__claude-opus-5-6:medium` was accepted then rejected), so "verifiable in the roster" needs a sharper test than the standing spec's wording. Third, latency is now a named concern (operator-reported GLM 5.4 regression, 2026-12-22) with no home in the evidence shape. Stale or under-evidenced picks silently mis-price and mis-tier every consultation and delegation until someone notices.

## Goals

1. One dated evidence record per re-evaluation run, at a home pinned by the skill, covering every consultation role with per-candidate pricing, latency signal, and capability verdict.
2. Every role's verdict — replace, retain, or inconclusive — is recorded and cites that evidence, with every recorded adverse latency signal explicitly dispositioned.
3. Recommendations name models verified by actual dispatch resolution, with the preferred selection distinguished from executable wiring and unresolved gaps carrying swap-forward conditions.
4. Backend role-label defaults and RPCE `models.*` settings each receive an unconditional, explicit, propose-only disposition in the run's record.
5. The standing model-routing spec and conformance matrix gain the persistent deltas as fresh-ID additions in the same change-set as the skill edit.

## Non-Goals

- Re-speccing the standing re-evaluation triggers, routing discipline, lane economy, canonical report block, or propose-only principle — owned by `model-routing.md` (issue 7) and unchanged.
- Deciding which model wins any role — this spec contracts the evidence and verdict shapes, not the market answers.
- Building measurement or scraping tooling — no latency harness, benchmark scraper, dedicated verification probe, or new hook; evidence is gathered with existing fetch, search, and browser tooling, and dispatch verification rides real consultations where possible.
- Extending the model-roster-reminder hook's family coverage (gpt-*/claude-* only) — a recorded blind spot the run compensates for, not a change here.
- Backfilling evidence records for re-evaluations that predate this spec (the 2026-12-21 run included).

## Constraints

- **Neutrality.** Nothing in the run's contract presupposes a winner; every verdict must be derivable from the recorded evidence plus the role's standing invariant.
- **Fresh citation rule.** Pricing values are quoted only from sources fetched during the run, each cited; anything not verifiable is labeled unverified — remembered prices are never presented as current.
- **Dispatch resolution.** Roster verifiability means resolvable by an actual oracle dispatch at the exact model-and-effort id (and, for backend labels, readable from the live agent listing).
- **Record home.** The evidence record lives at `.agents/skills/model-routing/references/evaluation-log.md` as an append-only log — one dated section per run, uniquely anchored (date plus an ordinal when a day has multiple runs), prior sections never rewritten. The chrome skill's `references/` precedent; skills ship as whole directories, so the record travels with the symlink. The skill's re-evaluation procedure names this path — that naming is the "wherever the skill pins it" pin.
- **Standing invariants decide.** Cache-first economics for Context & Discovery, cross-family for Review & Refine, strongest raw capability for Escalation — verdicts apply these, per the skill.

## Scenarios

### S-001: The candidate inventory is defined and exclusions are recorded
- **Given** the re-evaluation runs on a fired trigger (new release, roster or pricing change, observed drift, or a stale as-of date)
- **When** the candidate set is assembled
- **Then** every consultation role's candidate list includes the role's incumbent and any model carrying an unresolved observation in the current table's notes, plus the triggering release when the trigger is one; a candidate is excluded only by an invariant that forbids the pairing (e.g., the cross-family rule), and each exclusion is recorded with that invariant

### S-002: The evidence record is complete, dated, and anchored
- **Given** the run completes
- **When** its record is written to the pinned home
- **Then** one uniquely anchored dated section exists identifying the trigger that fired, covering every consultation role, and for each role × candidate: input, output, and cached-input pricing — each value with currency, per-token denominator, applicable tier, and a source citation fetched this run — a latency signal labeled by provenance (measured, operator-reported, or published) stating what was observed, and a capability verdict against the role's demands; every unverifiable value is labeled unverified

### S-003: Recorded adverse latency signals get an explicit disposition
- **Given** the record carries a latency signal adverse to a candidate a role's verdict favors
- **When** the verdict is decided
- **Then** that signal receives an explicit disposition in the verdict's rationale — outweighed by other evidence, decision-changing, or insufficiently supported to weigh; silence about an adverse recorded signal is a defect

### S-004: A replace verdict rewrites the row and cites the record
- **Given** the evidence shows a challenger better serves a role under that role's invariant
- **When** the verdict lands
- **Then** the table row names the new model and effort as the preferred selection with a rationale citing the evidence section, the replace verdict is recorded in that section, and the as-of date bumps

### S-005: A retain verdict is evidence-backed
- **Given** the evidence shows the incumbent still holds under the role's invariant
- **When** the verdict lands
- **Then** the row is retained with its rationale updated to cite the comparison that justified retention, the retain verdict is recorded in the evidence section, and the as-of date still bumps — a retained pick is distinguishable from an unexamined one

### S-006: An inconclusive verdict is honest about missing evidence
- **Given** the evidence for a role is insufficient to justify either replace or retain (pricing unfetchable, capability signal absent, comparison impossible)
- **When** the verdict lands
- **Then** an inconclusive verdict is recorded with what evidence is missing and what would complete it, the row is left unchanged, the as-of date does not bump while any role is inconclusive, and the gap is surfaced in the run's report

### S-007: Verification is by dispatch, with recorded outcome
- **Given** a verdict names a model as a role's preferred selection
- **When** roster verification runs
- **Then** it is performed by an actual dispatch attempt at the exact model-and-effort id — which may ride a real consultation — and the record states the attempted id, the observed outcome (resolved, confirmed rejection, or verification unavailable, e.g. provider outage), and the date; settings-write acceptance alone is not verification, and only a resolved outcome supports that model's appearance in a settings proposal

### S-008: Preferred selection and executable wiring are distinguished on a gap
- **Given** a role's preferred selection is confirmed not dispatch-resolvable while the runtime serves it via an interim form
- **When** the run records the gap
- **Then** the canonical row still names the preferred selection, the settings proposal carries interim wiring built only from resolvable ids, and the swap-forward condition — under which the stable id replaces the interim wiring — is recorded alongside; when no resolvable interim id exists, no wiring change is proposed and the gap alone is recorded

### S-009: Backend role-label defaults are re-verified live, unconditionally
- **Given** a re-evaluation run
- **When** backend defaults are checked
- **Then** every delegated-session role label's current default model is read from the runtime's live agent listing — including families the roster-reminder hook does not monitor — and recorded in the evidence section, and any default gone stale (superseded generation or tier mismatch) is surfaced as a proposed correction rather than silently re-pointed

### S-010: Every governed RPCE settings key gets an explicit, complete disposition
- **Given** a re-evaluation run
- **When** the run reports its settings dispositions
- **Then** each governed key (`models.planning_model`, `models.additional_oracle_models`) has its current value observed this run and carries either a proposed complete exact value — every member id dispatch-verified per S-007, with order and effort qualifiers preserved for the roster-valued key — or an explicit keep with reason; all surfaced to the user, never silently applied

### S-011: The standing spec and matrix gain the persistent deltas in the same change-set
- **Given** the implementation edits the skill to pin the record home and verdict discipline
- **When** the change-set lands
- **Then** `docs/spec/model-routing.md` gains fresh sequential S-NNN scenarios covering each persistent delta — the pinned evidence record, the verdict shapes (replace, retain, inconclusive), the latency disposition, dispatch-resolution verification with preferred-vs-executable handling, and the unconditional backend-tier and settings inventory — with existing scenario headings untouched, and `docs/spec/model-routing.conformance.md` gains rows citing the landed evidence

## Proposed Surface

### Evidence record (per run)
Home: `.agents/skills/model-routing/references/evaluation-log.md`, one appended uniquely anchored dated section per run — the path the skill's procedure pins.

| Field | Description |
|---|---|
| Run date / trigger | When the run ran, its anchor, and which trigger fired, with its source. |
| Role × candidate rows | Per consultation role, every candidate per S-001: pricing (input, output, cached-input — each with currency, per-token denominator, applicable tier, and a source citation fetched this run), latency signal with provenance label and what was observed, capability verdict against the role's demands (long-context/agentic coding, instruction adherence). |
| Verification status | Per value: verified against a fetched source, or labeled unverified. |
| Per-role verdict | `replace` (new model and/or effort, rationale citing the evidence and the role's invariant), `retain` (the comparison cited), or `inconclusive` (what is missing, what would complete it); the as-of outcome recorded. |
| Roster verification | Per recommended model: the dispatch attempt (exact id including effort, outcome, date); on a gap, the interim wiring and swap-forward condition per S-008. |
| Backend tier observations | Every role label's live-listed default, families the hook cannot monitor included, plus proposed corrections. |
| RPCE proposals | Per governed `models.*` key: observed current value, then proposed complete exact value or explicit keep, with reason. |

### Routing table extension
The canonical table's per-row rationale cites the evidence section that produced it; the row names the preferred selection, while executable wiring lives in settings proposals (S-008). No new columns.

### models.* proposal list
Per governed key, one entry: `models.planning_model` (single-id value) and `models.additional_oracle_models` (ordered roster value — proposals state the complete intended roster, not a delta) — each `propose <complete exact value>` with every member id dispatch-resolvable, or `keep <reason>`; propose-only, surfaced to the user.

**Buy/reuse-first scan:** no nontrivial I/O or algorithmic surface is in scope — the changed artifacts are skill guidance text, a committed markdown evidence log, spec/matrix rows, and user-surfaced settings proposals; all evidence gathering delegates to existing fetch, search, and browser tooling, dispatch verification rides existing oracle consultations, and no measurement or scraping capability is proposed.

## Open Questions

None.
