---
title: One Behavior, One Code Path
issue: 34
status: active
---

# One Behavior, One Code Path

## Problem

The Minimalism and Economy hard rule bars speculative surface, duplicate creation, and complexity that survives a change — but none of its four bullets names the divergence defect: a shared routine can exist, be reused by every entry point, and still split one behavior into several silently-drifting behaviors when the effects a call triggers are selected per call site. The demonstrated source (a consumer workspace UI defect, 2026-12-21, operator-directed) proves the gap real: a collapsible panel with four close paths — button, outside click, Escape, restore-on-load — all calling one shared open/close routine; two sites passed a skip-persistence choice; those closes were visual-only, so the panel reappeared on refresh while the button close stuck. **Reuse before create** cannot catch this — the helper existed and was called at every site; the defect was per-call-site effect-subset selection, a move no current rule names.

Without a named rule, two things go wrong downstream: agents making or reviewing changes lack a citation for flagging per-site effect selection (each site reads as working code), and fixes default to updating each choice in place rather than deleting the divergence — the remedy the source incident proved out (delete the choice; the routine applies every effect the operation requires). Issue #34 lands the missing corollary in the rule's canonical home.

## Goals

1. The Minimalism and Economy rule gains a corollary naming the one-behavior-one-code-path discipline: same-state-change entry points route through one shared routine owning every effect that change requires; entry-point-keyed effect-subset choices are the named divergence defect; the remedy is deleting those choices, not updating each (issue criterion 1).
2. The landed corollary holds convention altitude — no consumer-workspace specifics, no interface or stack presumption — so it binds on any repo and any surface (issue criterion 3).
3. Every shipping surface's propagation disposition is decided and recorded per the repo's shipping rules — the four workflows the issue names, any other quoter of the section, and the installer-generated homes (issue criterion 2).

## Non-Goals

- No new section, heading, or rule in `global.md` — the corollary is one bullet in the existing Minimalism and Economy section; the rest of the file, including the section's closing enforcement-pointer sentence, is untouched.
- No consumer-workspace changes — no overlay file, no port, no echo in any consumer checkout; the consumer already fixed its own defect and handed the lesson here.
- No edit to the vendored `maintainability-review` skill — upstream-owned, sync-script-managed (externally managed file); the corollary lives in the repo's own rule text only.
- No hand edits to installer-generated homes (`~/.codex/AGENTS.md`, opencode/pi equivalents) — they inherit the corollary by regeneration from `global.md`, never by direct edit.
- No enforcement tooling — no hook, scanner, or test pins the corollary; it is an agent/human discipline enforced by the existing review lenses, exactly like its parent rule.
- No implementation code anywhere — the changed artifact is rules text; applying the corollary to real code is future work in whatever repo needs it.
- No first-ever inline copy of the Minimalism rule — a broader inline-the-rules shipping policy is its own decision, out of scope for this issue.

## Constraints

- **Insertion point (issue-directed):** a single bullet immediately after the **Reuse before create** bullet, inside the Minimalism and Economy section — no other position.
- **Verified baseline (base `bff00d4`, lines 54–63):** the section carries four bullets — Smallest sufficient change (32 words), Reuse before create (23), Net complexity down (29), Economy of context and tokens (34) — plus the closing sentence naming Spec, Test, Loop, and the extraction/distinctness rules as enforcement sites.
- **Sibling bullet shape and length cap:** the section's bullets are single items in a `Label: normative text` shape with no sub-lists and no example narratives; the corollary follows that shape, and its total length does not exceed the longest existing bullet — 34 words, whitespace-delimited, label included, em-dashes uncounted.
- **Corollary altitude (operator-directed):** the landing is one compact bullet on the existing rule — the repo's corollary pattern is compact addition under an existing rule, never a new section; the file's cheapest-sufficient-home note (Scope section, line 21: "a corollary line on an existing rule beats a new section") pins the same.
- **Amendment authorization:** the issue's proposed text (a ~90-word bullet with a UI-flavored entry-point parenthetical, a gesture/consequence illustration, and "flags" as the defect noun) is the semantic source, not the landing words — the operator note directs compression to corollary altitude, and the issue's criterion 1 admits amendment per this repo's review. S-002 through S-004 and S-012 contract what the compression must retain and what it must generalize.
- **Entry-point naming freedom:** the proposed parenthetical `(gestures, controls, key presses, callers)` must be generalized to interface-neutral terms or dropped — both landings are admissible provided the altitude predicate (S-007, S-008) holds.
- **Propagation decision (resolved at spec time; the issue delegates it to the shipping rules):** no new inline copies are created; existing normative copies are updated if the fresh search finds any — at spec time, none exist. The recorded reason: the Minimalism section ships today with zero workflow inline copies — its bite reaches workflow runs through each workflow's own discipline steps (Spec's minimal-contract checks, Test's no-low-value-tests gate, Loop's smallest-change step), not through verbatim rule inlines; matching the parent rule's shipping shape is the in-scope move, and a broader inline-everything policy is a separate shipping decision this issue does not authorize. The accepted delivery gap is recorded with the disposition: in runtimes that load workflows only, the corollary is invisible until the rules surface loads — true of the entire parent rule today, accepted on that precedent.
- **Spec-time propagation evidence (re-verify at implementation):** at spec time (base `bff00d4`), a repo-wide search found the Minimalism and Economy bullets quoted nowhere outside `.agents/rules/global.md`: the workflows inline only Git Safety (Loop, Deep-Review) and the S-NNN stable-ID convention (Spec, Test); the maintainability lens is vendored; the Codex/opencode/pi homes are installer-generated from `global.md`. Implementation re-runs the search (S-010) instead of trusting this snapshot.

## Scenarios

### S-001: The corollary lands as one bullet in the existing section
- **Given** the Minimalism and Economy section of `.agents/rules/global.md` at base `bff00d4`, with its four bullets and closing sentence
- **When** the change-set lands
- **Then** the entire `global.md` diff is exactly one added line — a bullet positioned immediately after the **Reuse before create** bullet, in the siblings' `Label: normative text` shape — and removing that one line restores the base file byte-for-byte; no other line anywhere in the file changes

### S-002: The landed text obligates single-routine routing with full effect ownership
- **Given** the landed corollary
- **When** a reader extracts its normative obligation
- **Then** it states that several entry points triggering the same state change route through a single shared routine that owns every effect that change requires — not merely that the entry points share code

### S-003: The landed text names entry-point-keyed effect selection as the defect
- **Given** the landed corollary
- **When** a reader extracts its named defect
- **Then** it identifies choices keyed to the invoking entry point — wherever they live — that let one path skip an effect the operation requires, as the divergence defect: each call site silently becomes its own behavior and the states drift apart; the defect is the entry-point keying, not the existence of multiple call sites

### S-004: The landed text directs deletion, not per-site updates
- **Given** the landed corollary
- **When** a reader extracts its remedy
- **Then** the fix direction for divergence is deleting the entry-point-keyed choices so the one routine decides and applies every effect the operation requires — the text never prescribes updating or reconciling each choice in place

### S-005: Genuinely distinct operations stay out of scope
- **Given** the landed corollary and two entry points whose operations deliberately differ — a preview or dry-run variant alongside the real operation, or an initial reconciliation that finds nothing to change
- **When** the corollary is read against them
- **Then** it does not reach them: they are not entry points to the same state change, so their differing effects are operation semantics, not divergence — the corollary bars entry-point keying of one operation's effects, never effect differences that express different operations

### S-006: Compression retains the source defect class
- **Given** the landed corollary and the motivating defect described at convention altitude — several entry points to one state change, all calling one shared routine, some sites passing a choice that skips an effect the operation requires, so the state holds for some paths and not others
- **When** the corollary is applied to that shape
- **Then** the skip-effect choice is identified as the defect and deleting it — leaving the one routine to decide and apply every effect the operation requires — as the fix, matching the outcome of the source incident without the corollary naming any of its specifics

### S-007: No consumer-workspace specifics survive
- **Given** the landed corollary and the source incident's specifics — the panel, its close button, outside click, Escape, restore-on-load, the consumer's code identifiers and repo paths, its product and feature names
- **When** the landed text is scanned against that inventory
- **Then** none of those terms appear — no product or feature name, no consumer repo path or code identifier, none of the incident's UI nouns; the landed text names entry points and effects only in terms any repo's change could carry

### S-008: The corollary presumes no interface or stack
- **Given** the landed corollary and a purely non-UI instance of the defect shape — a CLI subcommand, an API endpoint, and a scheduler event that all dismiss the same job, two of them passing a skip-cleanup choice to the shared dismissal routine
- **When** the corollary is read against that instance
- **Then** its obligation, defect naming, and remedy all apply verbatim — nothing in the text requires translation from a UI idiom, because no term in it names or presumes a user interface

### S-009: Each named workflow's propagation disposition is a recorded decision
- **Given** the four workflows the issue names — Spec, Test, Loop, Deep-Review — and this spec's resolved propagation decision (Constraints: no new inline copies; existing normative copies updated if found)
- **When** the change-set lands
- **Then** each workflow carries a recorded disposition in the change's records — `not-propagated` with the shipping-rule reason and the accepted delivery gap, or `propagated <where>` if implementation's fresh search contradicts the spec-time finding — and each is a decision with its reason, never a bare observation or silence

### S-010: A fresh search re-verifies the propagation surface
- **Given** the change-set's propagation decision, and the possibility of quoters beyond the four named workflows
- **When** a fresh repo-wide search at implementation time — covering hidden directories, querying the section heading, every bullet label, and a distinctive phrase per bullet, with the queries and their results recorded — looks for artifacts carrying the section's text
- **Then** every hit carries a recorded disposition: `updated` for normative copies whose text would go stale (live rule text, workflow inline copies), or `excluded` with its reason — a class-level reason suffices for historical or descriptive records, including this spec and the change's own records, which quote the section by necessity; a search that truly finds no copies records that result, never silence

### S-011: Generated homes inherit without hand edits
- **Given** the corollary landed in `.agents/rules/global.md`, and the installer's rule-generation step that builds the Codex, opencode, and pi homes from the public core plus overlays
- **When** the change-set is examined at landing and again at closeout
- **Then** at landing the change-set contains no hand edit to any generated home; at closeout either a recorded installer run shows the corollary read back from a generated home, or the regeneration is recorded as pending with its reason — an unobserved regeneration is never claimed as done

### S-012: Relocated divergence is still the defect
- **Given** the landed corollary and an evasion of its letter — the per-site choices deleted, an entry-point identity passed in instead, and the shared routine branching on that identity to skip the same effect for the same operation
- **When** the corollary is applied to that shape
- **Then** it still bars it — the landed defect clause reads on choices keyed to the invoking entry point, wherever they live, so the landed text names choices (never only "flags" or only call-site arguments); one routine with identity-branched effects is the same divergence, not a fix

## Proposed Surface

### The corollary bullet (new element in `.agents/rules/global.md`, Minimalism and Economy section)

One bullet; the landing text is free within this contract:

| Element | Required | Content |
|---|:---:|---|
| Position | yes | Immediately after the **Reuse before create** bullet; inside the section's bullet list (S-001). |
| Shape | yes | One `Label: normative text` bullet; total ≤ 34 words per the sibling length cap (Constraints); no sub-list, no example narrative, no new heading (S-001). |
| Obligation clause | yes | Several entry points to one state change → a single shared routine owning every effect that change requires. Effect categories (state, persistence, notifications, side effects) are illustrative in this spec, not required landing wording (S-002). |
| Defect clause | yes | Entry-point-keyed effect-subset choices named as the divergence defect, conveying the drift (each site silently its own behavior); worded location-agnostically — choices, not only flags (S-003, S-012). |
| Remedy clause | yes | Delete the entry-point-keyed choices; never update each in place (S-004). |
| Boundary | yes | Triggered by the same state change only — deliberately distinct operations keep their own effect semantics (S-005). |
| Entry-point terms | yes | Interface-neutral and consumer-free — generalized or dropped per the altitude predicate (S-007, S-008). |

### Disposition record (per-surface element in the change's records)

Home: the change-set's records (repo convention: the implementation progress doc). One row per surface; produced by the implementation change-set, not by this spec run.

| Surface | Disposition values |
|---|---|
| Spec / Test / Loop / Deep-Review workflows | `not-propagated <shipping-rule reason + accepted delivery gap>` \| `propagated <where>` (S-009). |
| Any other quoter found by fresh search | `updated <where>` (normative copies) \| `excluded <reason, class-level allowed for historical/descriptive records>` (S-010). |
| Installer-generated homes | `inherits-by-regeneration` — no hand edit ever; landing evidence = clean diff, closeout evidence = recorded regeneration read-back or recorded-pending (S-011). |

### Changed artifacts

| Artifact | Nature | Change |
|---|---|---|
| `docs/spec/one-behavior-one-code-path.md` + index row | add (this run) | This spec and its `docs/spec/README.md` row — landed by the spec run itself. |
| `.agents/rules/global.md` | edit | The corollary bullet per the surface contract above — one added line, nothing else (S-001). |
| Change records (progress doc) | record | The disposition rows for S-009 through S-011, including the fresh search's queries and results. |
| Spec / Test / Loop / Deep-Review workflow files | edit (conditional) | Only if a recorded disposition is `propagated` — the spec-time decision is `not-propagated` for all four, so this row is expected to stay empty. |
| `docs/spec/one-behavior-one-code-path.conformance.md` | add (closeout) | This issue's conformance matrix, citing landed evidence per scenario. |

**Buy/reuse-first scan record (this spec's own scope):** no nontrivial I/O or algorithmic surface is in scope — the changed artifacts are rules text, disposition records, and (conditionally) inline rule copies; the gate is vacuous here, recorded honestly.

## Open Questions

None.
