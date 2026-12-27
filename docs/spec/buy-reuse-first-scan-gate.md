---
title: Buy/Reuse-First Scan Gate
issue: 38
status: active
---

# Buy/Reuse-First Scan Gate

## Problem

The Spec workflow's grounding principle ("ground everything in what the repo already has") stops at the repo boundary, and spec-quality polices everything except build-provenance: neither artifact ever asks whether a maintained solution already provides a capability before the scenarios freeze the surface. Combined with the Minimalism rule's justify-additions bar — which governs new abstractions but never names external providers — the machinery biases specs toward hand-building commodity I/O code (format decoding, protocol clients, store extraction, querying, rendering, sending) that then carries full solo-maintainer burden forever: the format drift, edge cases, and fixes a maintained library would absorb land silently on one maintainer's shoulders.

The failure mode is demonstrated, not hypothetical: a 2026-12-24 downstream consumer architecture review found five hand-built commodity surfaces in the consumer's engine, and the consumer side is correcting its own policy (keryxsolutions#107 — a D2 rescope proposal plus a commodity-surface audit record landed 2026-12-26; the rescope wording itself remains unratified). But the consumer policy fixes one repo's already-built code; the systemic gap is upstream — spec authoring is where surfaces are chosen, and this repo's authoring machinery never poses the question. Issue #38 adds the gate at its origin: a mandatory buy/reuse-first scan in the Spec workflow, mirrored in spec-quality per the inline-sync contract, so every nontrivial I/O or algorithmic surface in a spec's scope carries a named-candidates record with chosen/rejected rationale before hand-building becomes the path of least resistance.

## Goals

1. Every completed Spec run records an honest buy/reuse-first disposition for each nontrivial I/O or algorithmic surface in its scope — a chosen maintained provider, a justified hand-build (including one justified by a documented absence of viable candidates), or an explicit undecided state — with hand-build as the justified exception, not the default (issue criterion 1).
2. The spec-quality skill gains the corresponding blocking check, reported through a dedicated findings field and enforcing the same record predicate the workflow enforces, with the Spec workflow's inlined copy kept mirrored per the repo's inline-sync contract (issue criteria 1 and 2).
3. Every inline copy that enumerates spec-quality's check list carries a recorded disposition — updated to name the new check, or explicitly excluded with reason — so no silent drift (repo AGENTS.md inline-sync contract).
4. The changed machinery's own spec and conformance-matrix pairs (Spec workflow, Spec Quality skill) reflect the new behavior in the same change-set, with stable scenario IDs and no retrofit of existing headings (repo "keep specs in sync" rule).
5. One dogfooded spec run exercises the landed gate non-vacuously and successfully — a recorded review under the new check — with the run cited in docs/spec closeout records (issue criterion 3).

## Non-Goals

- No scan tooling or automation — no scanner scripts, dependency-graph analysis, new hooks, or mandated lookup commands; the gate is an author and reviewer obligation. The existing spec-quality-reminder hook's text stays a pointer, not an enforcer.
- No retroactive audit or re-justification campaign over untouched existing specs — the gate binds spec runs after it lands; a revision brings the surfaces it adds, materially changes, or otherwise touches to the recording standard via honest actual-disposition records (S-007), never manufactured rationale.
- No extension of the gate into plan-time discovery — a capability first named by a Deep Plan is plan-vs-spec divergence territory (the readiness gate's existing checks), not spec-scan territory.
- No change to Test.md's, Loop.md's, or spec-plan-readiness's gating semantics or blocker filters — their dispositions are recorded no-changes (Constraints), not edits.
- No changes to other skills' disciplines — spec-conformance, document, and test-quality are untouched.
- No dependency on the ratification or exact wording of keryxsolutions#107's rescope proposal — cited as motivating source only; this spec's contract stands alone.
- No implementation of the dogfood subject — the dogfooded run produces a spec; implementing that spec is its own follow-on.

## Constraints

- **Trigger term.** A *nontrivial I/O or algorithmic surface* is a capability in the spec's scope — named in the spec's proposals or necessarily implied by them (without it, a proposed behavior cannot function) — whose job is commonly provided by maintained solutions: format decoding, parsing, protocol or API clients, store extraction, querying, rendering, sending, or an algorithm with established library implementations. The exemption is by function, not packaging: glue code, configuration, and thin wrappers that *delegate* the commodity work are out; a one-off script that itself implements commodity work is in. When classification is uncertain, the surface is recorded.
- **Rationale dimensions.** Candidates are evaluated and dispositions recorded across performance, robustness, licensing, and maintenance, as materially relevant — an unaddressed dimension is either judged irrelevant in the record or flagged by review. A measured performance decrease remains a valid reason to reject a candidate or justify hand-build when cited — the gate changes the burden of proof, not the answer; other substantiated reasons need no benchmark.
- **Record home.** Each nontrivial surface's record lives in the generated spec's Proposed Surface section, beside the surface elements it disposes; when the scope contains no nontrivial surface, the spec carries one explicit vacuity statement there (the Open Questions section's explicit `None.` is the precedent). Rejected alternatives: a new top-level section (the spec file format's fixed section list forbids it) and Constraints-as-home (that section carries cross-cutting decisions, not per-surface evidence).
- **Record adequacy.** No candidate quotas or prescribed search procedure — the gate contracts the record's honesty and adequacy (the predicate in Proposed Surface), not a search ritual. Candidates are every solution considered, viable or subsequently rejected; an absence record applies only when the search found nothing viable.
- **Disposition binding.** The recorded disposition binds the implementation it guides; changing it requires a spec revision that updates the record — the same rule as any other predetermined constraint.
- **Skill report extension.** spec-quality's Quality Report gains one findings field, `reuse_first_findings`, following the report's one-field-per-check convention; the verdict rule's semantics are unchanged (`ready` only when `input_error` and every findings field are empty). Rejected alternative: folding into `surface_findings` — coverage-to-scenario and build-provenance are distinct disciplines.
- **Inline-copy dispositions (decided).** The Spec workflow's scan step, format-contract record home, and inline-checks enumeration are the change's origin. The spec-quality-reminder hook's SPEC QUALITY rule text names the new check (it enumerates the skill's findings; an accurate enumeration is its whole job). Test.md's two inline check lists are deliberately unchanged — the scan gates authoring and implementation choices, not scenario testability, and pre-gate specs must remain consumable. Loop.md's readiness gate and spec-plan-readiness's supporting-input pointer are unchanged — the pointer form inherits the new check as supporting input, and the blocker filters stay put so pre-gate specs are not retroactively blocked. Every disposition is recorded in the change's records.
- **Stable IDs, no retrofit.** Scenarios added to docs/spec/spec.md and docs/spec/spec-quality.md carry fresh sequential S-NNN IDs within each file; existing un-ID'd scenario headings and matrix rows are not retrofitted, renumbered, or renamed.
- **Source citation, wording independence.** The downstream policy (keryxsolutions#107, rescope proposal plus landed audit record, 2026-12-26) is this issue's motivating source, cited at the issue's own disclosure level; nothing here quotes or requires that unratified proposal's wording.

## Scenarios

### S-001: A provider-backed surface carries a full scan record
- **Given** a spec run whose scope includes a nontrivial I/O or algorithmic surface, and a maintained solution is chosen for it — an external library, an in-repo helper, a platform or standard-library API, an external tool, or a hosted service
- **When** the run completes
- **Then** the written spec's Proposed Surface carries a record for that surface naming every candidate considered, recording the chosen provider as the disposition, and giving rationale for the choice plus rejection rationale for each non-chosen candidate across the materially relevant performance, robustness, licensing, and maintenance dimensions

### S-002: A hand-built surface carries recorded justification
- **Given** a spec run whose scope includes a nontrivial I/O or algorithmic surface for which hand-building is chosen over named candidates
- **When** the run completes
- **Then** the surface's record names the candidates considered with rejection reasons, and justifies the hand-build across the materially relevant dimensions — a measured performance decrease is a valid justification when cited, with its comparison recorded; no benchmark is required when the justification is another substantiated reason

### S-003: An absence of viable candidates is documented, not assumed
- **Given** a spec run whose scope includes a nontrivial I/O or algorithmic surface for which the scan finds no viable maintained candidate
- **When** the run completes
- **Then** the surface's record carries the search that established the absence — where the author looked and what was ruled out — and resolves to a disposition justified by that absence, so the absence is evidence, not silence

### S-004: A necessarily implied capability is in the gate's scope
- **Given** a spec proposes a behavior that cannot function without a nontrivial I/O or algorithmic capability the spec never names (for example, proposing to import a proprietary store implies decoding its on-disk format)
- **When** the scan runs
- **Then** the implied capability is treated as a surface in scope and carries its record like a named one — the gate's trigger is the capability the proposal needs, not the labels the author used

### S-005: A vacuous scope states it explicitly and truly
- **Given** a spec run whose scope contains no nontrivial I/O or algorithmic surface
- **When** the run completes
- **Then** the written spec's Proposed Surface carries one explicit statement that no such surface is in scope — a statement that is false when any nontrivial surface is in scope — distinguishing a scanned-vacuous spec from an unscanned one and a false claim from a finding-free one

### S-006: An unresolved choice surfaces as an Open Question
- **Given** a spec run whose scan identifies viable candidates but the choice genuinely needs operator input
- **When** the run completes
- **Then** the surface's record names the candidates and records the disposition as undecided, and the decision appears as a numbered Open Question carrying a recommendation — the scan's obligation is explicitness, not pre-emption of the operator's decision

### S-007: A revision records touched surfaces' actual dispositions
- **Given** a post-gate revision of a spec, whose scope includes surfaces added or materially changed by the revision and surfaces already implemented in-repo that the revision touches
- **When** the scan runs over the revision
- **Then** added or materially changed surfaces carry full records per S-001 through S-003, touched implemented surfaces carry honest actual-disposition records — the provider in use, or an existing hand-build kept for a concrete present-day reason or with its original rationale explicitly recorded as unknown — and surfaces the revision does not touch are not forced into backfilled records

### S-008: A missing, contradicted, or inadequate record blocks the run's completion
- **Given** a spec draft with an in-scope nontrivial I/O or algorithmic surface lacking an adequate record, or a scope carrying no vacuity statement while one is due, or a vacuity statement contradicted by an in-scope surface
- **When** the Spec workflow's inline quality checks run
- **Then** each defect is treated as a blocking quality gap — resolved before the spec is written — so a completed run's spec either carries an adequate record for every in-scope surface or one true vacuity statement, never a partial, false, or absent disposition

### S-009: spec-quality reports record defects as blocking findings
- **Given** a spec draft exhibiting any record defect — a nontrivial surface with no record; a false vacuity statement; a missing statement on a vacuous scope; named candidates with no disposition; an undecided disposition without its Open Question; an empty-candidates record without the establishing search; a hand-build without justification; candidates that are not real and locatable
- **When** the spec-quality skill reviews the draft
- **Then** the review reports each defect in the `reuse_first_findings` field, naming the surface and the inadequacy, and the verdict is `needs_revision`, blocking like every other findings field

### S-010: A clean draft produces no reuse finding
- **Given** a spec draft whose every in-scope nontrivial surface carries an adequate record, or whose scope carries one true vacuity statement
- **When** the spec-quality skill reviews the draft
- **Then** `reuse_first_findings` is empty and the verdict rule is otherwise unchanged — `ready` still requires only `input_error` and every findings field empty

### S-011: A pre-gate spec is reported honestly, not retrofitted
- **Given** an unrevised spec authored before the gate lands, whose in-scope surfaces carry no records, submitted for skill review after the gate lands
- **When** the spec-quality skill reviews it
- **Then** the review reports the missing records as honest findings — the gate binds runs after it lands, not history — and nothing in the machinery forces a retrofit: acting on the findings is the owner's decision, and the Test/Loop/readiness gates keep such specs consumable per the recorded dispositions

### S-012: The workflow's inline copy and the skill's check match at landing
- **Given** the scan discipline exists in both the Spec workflow's inlined checks and the spec-quality skill's canonical checklist
- **When** the change-set lands
- **Then** both copies carry the same trigger definition, the same record predicate, and the same rationale dimensions — and any later divergence between them is a same-change-set sync obligation under the inline-sync contract's both-directions rule

### S-013: Every enumerating inline copy carries a recorded disposition
- **Given** the artifacts that inline or enumerate spec-quality's check list — at spec time: Test.md's two inline check lists, Loop.md's readiness gate, the spec-quality-reminder hook's SPEC QUALITY rule text, and spec-plan-readiness's supporting-input pointer
- **When** the change-set lands
- **Then** each carries a recorded disposition in the change's records (repo convention: the implementation's progress doc) — the hook's rule text names the new check; Test.md's lists, Loop.md's gate, and the readiness pointer are unchanged with their recorded reasons (Constraints) — and any additional inliner found by a fresh repo search at implementation time receives the same disposition treatment

### S-014: The Spec workflow's spec and matrix gain the scan scenarios
- **Given** the Spec workflow gains the scan step and format-contract changes
- **When** the change-set lands
- **Then** docs/spec/spec.md gains scenarios covering the scan obligation with fresh S-NNN IDs (existing scenario headings untouched), and docs/spec/spec.conformance.md gains rows citing the landed workflow evidence — both in the same change-set as the workflow edit

### S-015: The Spec Quality skill's spec and matrix gain the check and field
- **Given** the spec-quality skill gains the check and the `reuse_first_findings` field
- **When** the change-set lands
- **Then** docs/spec/spec-quality.md gains a scenario covering the check and lists `reuse_first_findings` in its Quality Report surface (existing scenario headings untouched), and docs/spec/spec-quality.conformance.md gains rows citing the landed skill evidence — both in the same change-set as the skill edit

### S-016: One dogfooded spec run exercises the landed gate non-vacuously and successfully
- **Given** the scan step, the skill check, and the spec/matrix updates have landed (the gate's own spec — this document — is authored pre-gate and proposes no nontrivial I/O or algorithmic surface, so it cannot satisfy this scenario)
- **When** one spec run is produced under the updated workflow with a scope containing at least one nontrivial I/O or algorithmic surface
- **Then** the resulting spec carries a non-vacuous scan record, its recorded spec-quality review reports an empty `reuse_first_findings`, the spec is indexed in docs/spec per the workflow's own completion behavior, and the run is cited as this issue's dogfood evidence in the issue's closeout records — the issue is not closed without it

## Proposed Surface

### Scan record (new per-surface element in generated specs)

Home: the generated spec's Proposed Surface section. One record per nontrivial I/O or algorithmic surface in scope; one explicit vacuity statement when none is in scope.

| Field | Type | Required | Content |
|---|---|:---:|---|
| `surface` | text | yes | The nontrivial I/O or algorithmic capability being disposed — named in the spec's proposals or necessarily implied by them; must match a capability the spec actually needs. |
| `candidates` | list | yes | Every maintained solution considered — external libraries, in-repo helpers, platform or standard-library APIs, external tools, hosted services — viable or subsequently rejected, each real and locatable; empty only when the search found nothing viable. |
| `disposition` | `reuse <named provider>` \| `hand-build` \| `undecided` | yes | The recorded outcome; `undecided` must also appear as a numbered Open Question with a recommendation. An absence of viable candidates resolves to `hand-build` justified by `absence_search`. |
| `rationale` | text | yes | Reasoning for the chosen disposition plus rejection reasons for each non-chosen candidate, across the materially relevant performance, robustness, licensing, and maintenance dimensions; hand-build requires its own explicit justification (a recorded measured performance decrease qualifies when cited). |
| `absence_search` | text | only when `candidates` is empty | The search that established no viable maintained candidate exists — where the author looked and what was ruled out. |

**Adequate-record predicate (referenced by S-008, S-009, S-010):** a record is adequate iff it names its surface as a capability the spec actually needs, lists real locatable candidates (or a documented absence search), carries a disposition consistent with S-001 through S-003, and gives rationale addressing each materially relevant dimension. A scope is discharged iff it contains at least one in-scope nontrivial surface, every in-scope nontrivial surface has an adequate record, and no vacuity statement is present; or it contains no in-scope nontrivial surface and carries exactly one truthful vacuity statement.

**This spec's own record:** no nontrivial I/O or algorithmic surface is in scope — the changed artifacts are authoring-discipline text, a report field, and reminder wording.

### Quality Report extension (spec-quality skill)

| Field | Description |
|---|---|
| `reuse_first_findings` | Record defects per the adequate-record predicate: a nontrivial surface with no record; a false vacuity statement, or a missing one on a vacuous scope; named candidates with neither a disposition nor an Open Question; an empty-candidates record without `absence_search`; a hand-build without recorded justification; candidates that are not real and locatable. Blocking like every findings field — `verdict: ready` requires this field empty along with `input_error` and all other findings fields. |

### Changed artifacts

| Artifact | Nature | Change |
|---|---|---|
| `.agents/workflows/Spec.md` | edit | Mandatory scan step, positioned in the drafting flow before the Proposed Surface is finalized; format-contract record home and vacuity statement; the inline-checks enumeration gains the check. |
| `.agents/skills/spec-quality/SKILL.md` | edit | The check step; `reuse_first_findings` in the Output format and template. |
| `.agents/hooks/spec-quality-reminder.py` | edit | The SPEC QUALITY rule text names the new check. |
| `docs/spec/spec.md` + `docs/spec/spec.conformance.md` | edit | Scan scenarios (fresh S-NNN IDs) + matrix rows, same change-set (S-014). |
| `docs/spec/spec-quality.md` + `docs/spec/spec-quality.conformance.md` | edit | Check scenario + `reuse_first_findings` surface row + matrix rows, same change-set (S-015). |
| Dogfood spec + docs/spec index row | add (follow-through) | One post-landing spec run exercising the gate (S-016); subject per OQ-1. |
| `docs/spec/buy-reuse-first-scan-gate.conformance.md` | add (closeout) | This issue's conformance matrix, citing the dogfood run as S-016 evidence. |

## Open Questions

1. **Dogfood subject selection.** The dogfood run needs a real subject whose scope contains a nontrivial I/O or algorithmic surface, and none is named by the issue. At spec time the repo's open queue (#33, #34, #36, #42) contains no obviously-qualifying subject — all are machinery-text changes — so the designated-subject path is the likely one. Recommendation: the operator names or approves a small, real subject before the closeout schedule commits (a manufactured toy spec would prove the gate on content no one will implement); a cross-repo subject is admissible only with an explicit ruling, since S-016 requires the dogfood spec to be indexed in this repo's docs/spec. This question gates the dogfood follow-through and issue closeout only — it does not block the machinery change-set.
2. **Dogfood conformance-matrix reading.** The issue's dogfood criterion says "docs/spec conformance matrix added/updated" alongside the dogfooded run. This spec's reading: the matrix obligation is this issue's own closeout matrix (the artifact row above) citing the dogfooded spec as S-016 evidence, plus the machinery matrices updated by S-014/S-015 — a draft dogfood spec gets its own matrix only at its own implementation closeout, since the repo's matrices audit implemented behavior, never drafts. If the issue author intended an immediate (all-Not-built) matrix for the dogfooded spec itself, that ruling should be recorded before closeout; recommendation: the reading above. Like OQ-1, this gates the dogfood follow-through and closeout only — it does not block the machinery change-set.
