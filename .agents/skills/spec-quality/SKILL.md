---
name: spec-quality
description: Use when drafting, reviewing, repairing, or validating scenario-based specs, product specs, implementation specs, Proposed Surface sections, Given/When/Then scenarios, Open Questions, or spec-quality checklists. Helps keep specs contract-level, observable, non-redundant, grounded in repo context, and free of implementation planning.
---

# Spec Quality

## Intent

Help agents draft and review specs that are contract-level, scenario-driven, testable, non-redundant, and grounded in existing repository context.

A good spec says **what** behavior should exist and **why** it matters. It does not become the implementation plan, architecture brief, task list, or test file design.

## When to use

Use this skill when working on any scenario-based spec or spec-like draft, including:

- product or implementation specs;
- `Problem`, `Goals`, `Non-Goals`, `Constraints`, `Scenarios`, `Proposed Surface`, or `Open Questions` sections;
- Given/When/Then scenarios;
- spec review, repair, validation, or quality checklists.

This skill can guide drafting or return a quality report. It does not replace a repo's explicit Spec workflow when that workflow is responsible for writing files, naming specs, or updating spec indexes.

## Inputs

Required:

- **Spec draft or source request**: readable spec content, proposed spec sections, scenarios, or a user request for a future spec.

Optional:

- **Repository context**: existing names, tools, commands, APIs, docs, schemas, or conventions that should ground the spec wording.

If no spec draft or source request is supplied, or the supplied input cannot be interpreted as spec-related content, report `input_error` and do not return `ready`.

## Non-goals

Do not use this skill to:

- replace an explicit Spec workflow that writes `docs/spec/` files or updates spec indexes;
- write `docs/spec/` files unless the user explicitly asks for file edits;
- update `docs/spec/README.md`;
- create implementation plans, architecture documents, code, or tests;
- decide feature implementation details that belong to planning or design;
- judge readiness of a Spec plus Deep Plan pair; use a dedicated `spec-plan-readiness` process for that.
- judge whether an implementation conforms to a spec (spec-vs-implementation); use `spec-conformance` for that, or `document` for doc-vs-code drift.

## Workflow

### 1. Check input

Determine whether you have a readable spec draft or source request.

- If missing or uninterpretable, set `input_error` to the exact problem and set `verdict: needs_revision`.
- If the user asked for drafting help from a source request, treat the request as valid input and use the checks as drafting guidance.
- Use the term **source request** for the user's requested behavior; avoid vague labels for the user's requested behavior.

### 2. Check contract-level scope

Specs stay at the what/why level. Put findings in `contract_level_findings` when content includes implementation-plan material that is not a predetermined constraint, such as:

- architecture choices;
- file locations or file organization;
- indexing, caching, storage, migration, or background processing strategy;
- code-level types, internal methods, or module names;
- phased delivery steps, task breakdowns, or sequencing;
- test file structure or implementation-specific test mechanics.

When possible, recommend either removing the material or rewriting it as an observable behavioral constraint. Buy/reuse-first scan records (candidates, dispositions, rationale, absence evidence) are predetermined-contract evidence, not implementation planning — do not flag them under this check.

### 3. Check scenario quality

Put findings in `scenario_findings` for any Given/When/Then scenario that is not:

- **Declarative**: describes behavior at the contract level, not internals;
- **Observable**: the Then step states a specific return value, state change, side effect, error, emitted output, persisted format, protocol behavior, or user-visible behavior;
- **Independent**: can be understood and tested without relying on another scenario's execution;
- **Focused**: covers one behavior rather than bundling unrelated concerns.
- **Identifiable**: carries a stable, unique ID (e.g., `S-001`) so tests and tasks can trace to it.

Flag vague Then steps such as "works correctly", "handles it", "shows the right result", or "does not break" unless the observable outcome is made explicit.

### 4. Check goal-to-scenario coverage

For each goal, verify that at least one scenario covers it.

- If a goal has no scenario, add a `scenario_findings` entry naming the uncovered goal.
- If all goals are covered, do not add a finding just to say so; the empty field is the clean result.

### 5. Check Proposed Surface-to-scenario coverage

If the spec lists tools, endpoints, commands, parameters, fields, return shapes, persisted formats, protocol behaviors, or other user-visible surfaces, verify each one appears in at least one scenario.

Put findings in `surface_findings` when:

- a surface element has no scenario coverage;
- a return field or error shape is listed but never exercised by a scenario;
- wording invents names, tools, APIs, commands, or conventions unsupported by available repository context.

Prefer existing repository terms and surfaces over invented names whenever repository context is available.

### 5a. Check buy/reuse-first scan records

**Trigger.** The scan covers every nontrivial I/O or algorithmic capability in the spec's scope — a capability named in the spec's proposals or necessarily implied by them (without it, a proposed behavior cannot function) whose job is commonly provided by maintained solutions: format decoding, parsing, protocol or API clients, store extraction, querying, rendering, sending, or an algorithm with established library implementations. The exemption is by function, not packaging: glue code, configuration, and thin wrappers that delegate the commodity work are out; a one-off script that itself implements commodity work is in. When classification is uncertain, the surface is recorded.

**Record.** Each qualifying surface carries one record in the generated spec's Proposed Surface, beside the surface elements it disposes, with the fields `surface` (the capability being disposed), `candidates` (every maintained solution considered — external libraries, in-repo helpers, platform or standard-library APIs, external tools, hosted services — each real and locatable, viable or subsequently rejected; empty only when the search found nothing viable), `disposition` (`reuse <named provider>` naming a provider from that record's `candidates`, `hand-build`, or `undecided`), and `rationale` (reasoning for the chosen disposition plus rejection reasons for each non-chosen candidate, across the materially relevant performance, robustness, licensing, and maintenance dimensions; hand-build requires its own explicit justification), plus `absence_search` (where the author looked and what was ruled out) only when `candidates` is empty. An `undecided` disposition also appears as a numbered Open Question with a recommendation — the Open Question complements, never substitutes for, the disposition. When no qualifying surface is in scope, the Proposed Surface carries exactly one explicit, truthful vacuity statement instead.

**Adequacy.** A record is adequate iff it names its surface as a capability the spec actually needs, lists real locatable candidates (or documents an absence search), carries a disposition consistent with its candidates, and gives rationale addressing each materially relevant performance, robustness, licensing, and maintenance dimension — an unaddressed dimension is either judged irrelevant in the record or flagged by review. A measured performance decrease is a valid rejection or hand-build justification when cited with its comparison; other substantiated reasons need no benchmark. No candidate quotas and no prescribed search procedure: candidates are every solution considered; when `candidates` is nonempty but none proved viable, the search that established this (where the author looked, what was ruled out) is recorded in `rationale`, while `absence_search` is reserved for the empty-list case; an incomplete or inaccessible search never establishes absence; an established absence resolves to a justified `hand-build`. A scope is discharged iff it contains at least one qualifying surface, every qualifying surface has an adequate record, and no vacuity statement is present; or it contains no qualifying surface and carries exactly one truthful vacuity statement.

**Revisions.** A revision's added or materially changed surfaces carry full records per Trigger, Record, and Adequacy above. Touched, already-implemented, non-materially-changed surfaces carry a distinct sufficient record: the actual disposition (the provider in use, or an existing hand-build kept for a concrete present-day reason or with its original rationale explicitly recorded as unknown), candidates only as actually known, no absence-search demand, and no fabricated history — a touched legacy record's lack of historical candidate or search evidence is not itself a defect. Untouched surfaces are never backfilled. These revision exemptions apply only when the run's or review's supplied context establishes the revision scope (a baseline, a diff, or an explicit supportable change description); otherwise the complete document is held to the full standard, and a revision-scoped vacuity statement names the revision it covers.

**Not drift.** An adequate record or vacuity statement is contract content — not implementation planning to strip, not redundancy to consolidate; a record's fields are not surface elements needing their own scenario coverage, though the recorded capability itself still needs scenario coverage like any other behavior. The recorded disposition binds the implementation it guides: changing it requires a spec revision that updates the record.

Put findings in `reuse_first_findings` for each record defect, naming the qualifying capability or vacuous scope and the specific inadequacy:

- a qualifying surface with no record;
- a false, missing, or duplicate vacuity statement;
- named candidates with no disposition — an Open Question does not substitute for the disposition;
- an `undecided` disposition without its numbered, recommended Open Question;
- an empty `candidates` list without `absence_search`;
- a `hand-build` without recorded justification;
- candidates that are not real and locatable;
- a `reuse` disposition naming a provider absent from that record's `candidates`;
- a record for a capability the spec does not need;
- a missing candidate-specific rejection reason;
- an unaddressed material rationale dimension — the record must judge it irrelevant or address it;
- any other failure of the **Adequacy.** predicate, naming the failed clause.

Revision scope: the **Revisions.** exemptions — including the touched-legacy freedom from the empty-`candidates` and absent-history defects — apply only when the supplied review context establishes the revision scope (a baseline, a diff, or an explicit supportable change description); otherwise review the complete document to the full standard, and do not read section-only input as evidence of missing whole-document records. An unrevised spec authored before this check existed is reported honestly: its missing records are real findings, and acting on them is the owner's decision — nothing here forces a retrofit.

The discipline above is shared byte-for-byte with the Spec workflow's Phase 2 scan block — when either copy changes, both change in the same change-set. Provenance-only defects are not duplicated into `surface_findings` or `open_question_findings`; independent coverage and Open-Question defects continue through their own fields.

### 6. Check redundancy and section placement

Put findings in `redundancy_findings` when the same requirement appears across sections without adding precision.

Prefer the most specific section:

- scope exclusions belong in `Non-Goals`;
- predetermined environmental or policy constraints belong in `Constraints`;
- observable behavior belongs in `Scenarios`;
- public tools, endpoints, parameters, fields, and return shapes belong in `Proposed Surface`;
- unresolved decisions belong in `Open Questions`.

Recommend removing redundant copies rather than preserving duplicated text. Buy/reuse-first scan records are contract content in their Proposed Surface home, not redundant prose — do not flag them under this check.

### 7. Check ambiguity and testability

Put findings in `ambiguity_findings` when text could be interpreted more than one way or cannot be tested as written, including:

- vague outcomes;
- undefined domain terms;
- implicit ordering or dependencies;
- missing defaults or omission behavior for optional parameters or optional behavior;
- unclear boundaries, permissions, ownership, or error conditions;
- placeholders such as `TBD`, `TODO`, question marks, or bracketed fill-ins.

State what decision or rewrite is needed to make the contract observable.

### 8. Check Open Questions

Put findings in `open_question_findings` when:

- unresolved decisions, placeholders, or unaccepted recommendations are hidden as assumptions in other sections;
- an Open Question lacks a recommendation or a clear reason no recommendation can be made.

Open Questions should be explicit and include recommendations so implementors can see the preferred path without mistaking unresolved decisions for accepted contract. If a decision has already been made, move it to the appropriate contract section instead of leaving it as a question.

### 9. Return the verdict

All findings are blocking. Do not emit advisory-only findings.

Use this deterministic rule:

- `verdict: ready` only when `input_error` and every findings field are empty.
- `verdict: needs_revision` otherwise.

## Output format

Return the quality report with these fields in this order:

```text
input_error
contract_level_findings
scenario_findings
surface_findings
reuse_first_findings
redundancy_findings
ambiguity_findings
open_question_findings
verdict
```

Use empty strings or empty lists for fields with no findings. Keep findings specific enough that the user can revise the spec without guessing.

### Template

```text
input_error: []
contract_level_findings: []
scenario_findings: []
surface_findings: []
reuse_first_findings: []
redundancy_findings: []
ambiguity_findings: []
open_question_findings: []
verdict: ready
```

If any field is non-empty, the verdict must be:

```text
verdict: needs_revision
```

## Drafting guidance

When drafting from a source request rather than reviewing an existing draft:

1. Capture the user's problem, goals, non-goals, constraints, scenarios, proposed surfaces, and open questions.
2. Keep implementation strategy, delivery sequencing, and file organization out of the spec unless the user states them as fixed constraints.
3. Make every scenario independently testable with a concrete observable Then outcome.
4. Make every goal and user-visible surface traceable to at least one scenario.
5. Put unresolved decisions in Open Questions with recommendations instead of silently choosing implementation details.
6. When drafting a Proposed Surface, run the buy/reuse-first scan over the scope (§5a) so every qualifying surface carries its record before the surface is treated as drafted; a source request remains valid pre-draft input — records are judged once a draft exists.
