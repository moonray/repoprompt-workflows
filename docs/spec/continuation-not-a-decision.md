---
title: Continuation Is Not a Decision Request
issue: 33
status: active
---

# Continuation Is Not a Decision Request

## Problem

The Decision Requests hard rule governs only one side of the ask: every line of the section — the conditional intro, five how-to-ask bullets, closing format paragraph — shapes an ask being made; nothing in it asks whether an ask is due at all. The demonstrated source (a 2026-12-21 session in a consumer workspace's personal repo, assistant-backend activation) proves the gap's cost: having completed analyzed, sanctioned work with known follow-ups, the agent closed its report with "say the word and I'll take it" — offloading continuation work that was a natural extension of sanctioned effort, fully within its competence, and clearly wanted; the operator's pushback ("why do I need to direct you to do this?") names the defect.

Without a named rule, two things go wrong downstream: agents reading a rule whose entire subject is the ask's format treat every continuation as owing an ask — manufacturing decision requests with no genuine fork behind them, which erodes the signal the rule exists to protect (operator attention spent where no decision exists) — and fixes default to formatting the redundant ask better rather than not making it. Issue #33 lands the missing corollary in the rule's canonical home.

## Goals

1. The Decision Requests rule gains a corollary naming the continuation discipline: continuation work whose trigger holds — a natural extension of already-sanctioned effort within its sanctioned scope, an obvious default shape, no irreversible or externally-visible consequence — is executed and reported, never re-asked; a "say the word"-style closing offer over such work is the named anti-pattern (issue's proposed amendment).
2. The corollary composes with the parent rule rather than overriding it — the parent keeps governing HOW to ask when a genuine fork is asked; nothing in the section's how-to-ask contract is weakened (issue's composition note).
3. The issue's hard edge survives any wording amendment, as non-authorization: the corollary grants no new authority and removes no gate — pushes, PR or issue creation, external writes, and every action another rule gates or reserves stay governed by their own rules, standing authorizations included; the corollary never authorizes them on inference.
4. Convention altitude — no source-incident specifics, no workspace or runtime presumption — so it binds any agent in any repo (issue's why-rpw note).
5. Every shipping surface's propagation disposition is decided and recorded per the repo's shipping rules — the workflows, every other quoter of the section's terms, and the installer-generated homes.

## Non-Goals

- No new section, heading, or rule — the corollary is one paragraph appended inside the existing Decision Requests section; the section's intro line, five bullets, and closing paragraph are untouched.
- No edit to any gate or authorization rule — Git Safety (including its backup-push no-separate-ask ride and its ratification-gated anchor landing), External Service Write Safety, and every other explicit-ask rule keep their exact text and scope; the corollary removes no gate, adds none, and broadens no exception.
- No enforcement tooling — no hook, scanner, or test pins the corollary; it is agent/human discipline enforced by review lenses and operator pushback, exactly like its parent rule.
- No change to the decision-filing hook or its spec — that hook files decision requests that were made and left unanswered; this corollary prevents spurious asks from being made; the two compose with no predicate change on either side.
- No change to chat-mining's search terms — "say the word" stays a valid retrospective-language detector over historical transcripts, which carry the anti-pattern regardless of this rule.
- No consumer-workspace changes — the source session's workspace already handed the lesson here; no overlay, port, or echo in any consumer checkout.
- No hand edits to installer-generated homes (`~/.codex/AGENTS.md`, opencode/pi equivalents) — they inherit the corollary by regeneration, never direct edit.
- No implementation code anywhere — the changed artifact is rules text; exercising the discipline in live sessions is future work in whatever repo needs it.

## Constraints

- **Insertion point:** one paragraph appended after the section's closing paragraph ("Do not bury or merely imply…") — the end of the Decision Requests section, which is the file's final section at base. No other position.
- **Verified baseline (base `73aabae`, lines 135–145):** the section carries its heading (line 135), an 8-word conditional intro (line 137), five how-to-ask bullets of 12, 22, 17, 28, and 4 words (lines 139–143), and a 23-word closing paragraph (line 145); the 145-line file ends with a trailing newline.
- **Landing shape (decided at spec level, grounded in the section's own structure):** a plain-text corollary paragraph per the file's established convention — a `Corollary — <name>:` lead then normative text (8 existing instances, in the Verifying Delegated Work and Accuracy sections; none bolded, none bulleted). A bullet is rejected: the section's bullet list is a how-to-ask checklist hanging off a conditional intro — semantically closed around the ask being made — while the corollary governs a different axis (when not to ask). The Minimalism precedent (#34's corollary landed as a bullet) is structure-driven and does not transfer: that section's list is the normative discipline list itself.
- **Length cap:** ≤ 94 words, whitespace-delimited, freestanding em-dashes uncounted — the issue's proposed text (94 words by this measure) is the ceiling; global.md economy applies (smallest landing that conveys the content floor), and no expansion directive exists to raise it.
- **Amendment authorization:** the issue's proposed text is the semantic source, not the landing words; wording may compress or re-flow per repo review provided the content floor of S-002 through S-007 survives.
- **Hard edge (issue-directed, must survive any amendment, as non-authorization):** the corollary grants no new authority and removes no gate. Pushes, PR or issue creation, external writes, and every action another rule gates or reserves stay governed by their own rules, standing authorizations included — a backup push to the current branch's existing upstream keeps its no-separate-ask ride exactly as Git Safety grants it. The corollary never authorizes a gated or reserved action on inference; it removes only the redundant go-ask for work within the sanctioned scope. (The named actions are not all textually explicit-ask-gated today — Git Safety's ask list names PR creation/merge and issue status changes, not issue creation; External Service Write Safety carries defensive discipline, not a blanket ask — which is precisely why the boundary is stated as non-authorization rather than as-gating: it neither leans on nor disturbs the actual rules.)
- **Sanctioned-scope boundary:** "natural extension of already-sanctioned effort" means extension within the sanctioned scope, never into the next commission. An explicit operator limit — analysis-only, diagnose-don't-fix, this-phase-only — ends the sanctioned scope, and the corollary never extends it by inference (S-012).
- **Propagation decision (resolved at spec time):** no new inline copies are created; existing normative copies are updated if the fresh search finds any — at spec time, none exist. Reason: the Decision Requests section ships today with zero workflow inline copies (the workflows inline only Git Safety and the S-NNN convention); concept references that use "decision request" or "say the word" for their own contracts (decision-filing's unanswered-ask predicate, chat-mining's search-term lists) are not copies of the section's normative text and take `excluded` dispositions with class-level reasons; a broader inline-the-rules shipping policy is its own decision, out of scope. Accepted delivery gap (on #34's precedent): in runtimes that load workflows only, the corollary is invisible until the rules surface loads.
- **Spec-time propagation evidence (re-verify at implementation):** at spec time (base `73aabae`), a repo-wide search over the section heading and its distinctive phrases ("decision request", "unranked menu", "Do not bury or merely imply", "say the word") found the section's text nowhere outside `.agents/rules/global.md`; the hits are concept references (`.agents/hooks/README.md`, `docs/spec/decision-filing*.md`), search-term lists (`.agents/skills/chat-mining/SKILL.md`, `docs/spec/chat-mining.md`), and historical progress records (`docs/progress/*`). Implementation re-runs the search (S-010) instead of trusting this snapshot.

## Scenarios

### S-001: The corollary lands as one appended paragraph in the existing section
- **Given** the Decision Requests section of `.agents/rules/global.md` at base `73aabae` — heading, conditional intro, five bullets, closing paragraph — as the file's final section
- **When** the change-set lands
- **Then** the entire `global.md` diff is exactly one appended corollary paragraph — one blank separator line plus one paragraph line after the closing paragraph, in the file's `Corollary — <name>:` plain-text convention (no bold, no bullet, no heading), measuring within the Constraints length cap (≤ 94 words, whitespace-delimited, freestanding em-dashes uncounted) — and removing those added lines restores the base file byte-for-byte; no other line anywhere in the file changes

### S-002: The landed text contracts a conjunctive trigger with an execute-and-report action
- **Given** the landed corollary
- **When** a reader extracts its trigger and action
- **Then** it states that continuation work is executed and reported — never re-asked for a go — only when all three hold: the work is a natural extension of effort within its sanctioned scope, it has an obvious default shape, and it carries no irreversible or externally-visible consequence; the conditions read conjunctively, work failing any one of them is not licensed for execute-and-report by this corollary, and the license never reaches an action another rule gates or reserves (S-004)

### S-003: The landed text reserves decision requests for genuine forks and leaves no silent dead zone
- **Given** the landed corollary
- **When** a reader extracts its reservation
- **Then** decision requests are reserved for genuine forks — materially different options with materially different consequences, missing operator-only information, or actions another rule gates or reserves — so a continuation whose shape is genuinely contested (no obvious default, materially different consequences per shape) or whose missing input only the operator holds remains a legitimate decision request under the parent rule; and work that fails a trigger condition while being authorized by no other rule is put to the operator or left unstarted — never silently skipped on the reasoning that it is "not a fork"

### S-004: The corollary grants no authority over reserved actions
- **Given** the landed corollary, and a continuation step that satisfies the full conjunctive trigger — local, reversible, obvious default shape — yet is an action another rule reserves to its own authorization: landing text in a repo's ratified intent-anchor range, a push beyond the backup shape, PR or issue creation, an external write
- **When** the corollary is read against that step
- **Then** it grants no authority to perform the step without the reserving rule's own ask or standing permission — the reserving rule governs, including its standing authorizations, and no reading of the corollary licenses a reserved action on inference

### S-005: The closing-offer anti-pattern is named, scoped to eligible work
- **Given** the landed corollary, and a report closing with an offer like "say the word" over work that satisfies the full S-002 trigger and that no rule reserves
- **When** the corollary is applied to that report
- **Then** the offer is identifiable as the named anti-pattern and the directed behavior is to do the work — if nothing remains but such work, do it — never to await the word; while an offer over work a rule reserves is that rule's legitimate ask, not the anti-pattern

### S-006: The corollary composes with, never overrides, the parent rule
- **Given** the landed corollary, and a genuine fork that warrants asking
- **When** the fork is put to the operator
- **Then** the parent rule's how-to-ask contract applies unchanged — options with consequences, one grounded recommendation, separate independent decisions, no burying, and its fallback that when no options or recommendation can be grounded, the agent asks concisely for what is missing and invents nothing — because the corollary governs only when not to ask and weakens no part of the ask format

### S-007: The executed continuation is reported, not silent
- **Given** the landed corollary, and continuation work executed under its trigger
- **When** the session reports
- **Then** the report states what the continuation did and its outcome, so the operator learns the work was performed — rather than the work landing silently or the report offering to perform it

### S-008: No source-incident specifics survive
- **Given** the landed corollary, and the source incident's specifics — the personal repo, the assistant-backend activation, the 2026-12-21 date, the operator's pushback quote, the "I'll take it" phrasing
- **When** the landed text is scanned against that inventory
- **Then** none of those terms appear — no workspace, repo, product, or session identifier and no dated incident narrative; the generic phrase "say the word" is permitted as the anti-pattern's name (S-005), the incident's own phrasings are not; the landed text names continuation, sanction, forks, and gates only in terms any agent's session could carry

### S-009: Each quoter's propagation disposition is a recorded decision
- **Given** the spec-time quoter classes — the six workflows (inline candidates: none quotes the section at spec time), the concept references (decision-filing, chat-mining), the historical progress records — and this spec's resolved propagation decision (Constraints: no new inline copies; normative copies updated if found)
- **When** the change-set lands
- **Then** every surface carrying the section's terms carries a recorded disposition in the change's records — `not-propagated` with the shipping-rule reason and accepted delivery gap for the workflows, `excluded` with a class-level reason for concept references, historical records, and this change's own quoting artifacts — each a decision with its reason, never bare observation or silence

### S-010: A fresh search re-verifies the propagation surface
- **Given** the change-set's propagation decision, and the possibility of quoters beyond the spec-time classes
- **When** a fresh repo-wide search at implementation time — covering hidden directories, querying the section heading and its distinctive phrases, with the queries and their results recorded — looks for artifacts carrying the section's text
- **Then** every hit carries a recorded disposition per S-009 — any normative copy found is `updated <where>`, never left stale — and a search that truly finds no normative copy records that result, never silence

### S-011: Generated homes inherit without hand edits
- **Given** the corollary landed in `.agents/rules/global.md`, and the installer's rule-generation step that builds the Codex, opencode, and pi homes from the public core plus overlays
- **When** the change-set is examined at landing and again at closeout
- **Then** at landing the change-set contains no hand edit to any generated home; at closeout either a recorded installer run shows the corollary read back from a generated home, or the regeneration is recorded as pending with its reason — an unobserved regeneration is never claimed as done

### S-012: An explicit scope limit is never extended by inference
- **Given** the landed corollary, and an operator sanction that carries an explicit limit — analysis only, diagnose-don't-fix, this phase only — where the obvious next step (the fix, the next phase) would otherwise look local, reversible, and default-shaped
- **When** the corollary is applied to that next step
- **Then** it does not license executing it: the explicit limit ends the sanctioned scope, and natural extension never crosses it — the finding is reported and the limited work left for its own sanction, while a limit-free sanction keeps its known follow-ups eligible under S-002

### S-013: A mixed continuation executes its eligible part
- **Given** the landed corollary, and a continuation whose steps are partly trigger-satisfying and reserved by no rule, partly reserved by another rule or genuinely undecided
- **When** the agent proceeds
- **Then** the eligible steps are executed and reported, the reserved or undecided step goes to its own gate or a genuine decision request, and the batch as a whole is converted into neither a full wait nor a blanket ask

## Proposed Surface

### The corollary paragraph (new element in `.agents/rules/global.md`, Decision Requests section)

One plain-text paragraph; the landing text is free within this contract:

| Element | Required | Content |
|---|:---:|---|
| Position | yes | Appended after the section's closing paragraph — end of the section, end of the file at base (S-001). |
| Shape | yes | `Corollary — <name>:` lead then normative text, per the file's 8-instance corollary convention; no bold, no bullet, no heading, no sub-list; total ≤ 94 words per the length cap (Constraints) (S-001). |
| Trigger clause | yes | Three conjunctive conditions — natural extension of already-sanctioned effort within its sanctioned scope; obvious default shape; no irreversible or externally-visible consequence (S-002, S-012). |
| Action clause | yes | Execute and report — the report stating what was done and its outcome; never re-ask for a go (S-002, S-007). |
| Reservation clause | yes | Decision requests reserved for genuine forks — materially different options with materially different consequences, missing operator-only information, or actions another rule gates or reserves (S-003). |
| Unlicensed-work boundary | yes | Work failing any trigger condition proceeds only under another rule's authorization or by being put to the operator — never silently skipped (S-003). |
| Anti-pattern clause | yes | A "say the word"-style closing offer over work meeting the full trigger and reserved by no rule is the named anti-pattern; if nothing remains but such work, do it; an offer over reserved work is that rule's legitimate ask (S-005). |
| Boundary | yes | Non-authorization: the corollary grants no new authority and removes no gate — pushes, PR/issue creation, external writes, and every otherwise-gated or reserved action stay governed by their own rules, standing authorizations included, regardless of how natural or default-shaped the continuation is (S-004). |
| Altitude | yes | No source-incident specifics — no workspace, repo, session, or date nouns from the incident; the generic phrase "say the word" alone is permitted as the anti-pattern's name (S-008). |

### Disposition record (per-surface element in the change's records)

Home: the change-set's records (repo convention: the implementation progress doc). One row per surface; produced by the implementation change-set, not by this spec run.

| Surface | Disposition values |
|---|---|
| The six workflows (Spec, Test, Loop, Backlog, Backlog-Overseer, Deep-Review) | `not-propagated <shipping-rule reason + accepted delivery gap>` (S-009). |
| Concept references (decision-filing hook/spec, chat-mining skill/spec) | `excluded <class-level reason: own-contract concept use, not section text>` (S-009). |
| Historical records (`docs/progress/*`) | `excluded <class-level reason: historical>` (S-009). |
| This change's own quoting artifacts (this spec, its progress doc, plan, conformance matrix, index row) | `excluded <class-level reason: self-reference — quotes the section by necessity>` (S-009). |
| Any normative copy found by fresh search | `updated <where>` (S-010). |
| Installer-generated homes (Codex, opencode, pi) | `inherits-by-regeneration` — no hand edit ever; landing evidence = clean diff, closeout evidence = recorded regeneration read-back or recorded-pending (S-011). |

### Changed artifacts

| Artifact | Nature | Change |
|---|---|---|
| `docs/spec/continuation-not-a-decision.md` + index row | add (this run) | This spec and its `docs/spec/README.md` row — landed by the spec run itself. |
| `.agents/rules/global.md` | edit | The corollary paragraph per the surface contract above — one appended paragraph, nothing else (S-001). |
| Change records (progress doc) | record | The disposition rows for S-009 through S-011, including the fresh search's queries and results. |
| Workflow or quoter files | edit (conditional) | Only if a recorded disposition is `updated` — the spec-time decision is none, so this row is expected to stay empty. |
| `docs/spec/continuation-not-a-decision.conformance.md` | add (closeout) | This issue's conformance matrix, citing landed evidence per scenario. |

**Buy/reuse-first scan record (this spec's own scope):** no nontrivial I/O or algorithmic surface is in scope — the changed artifacts are rules text, disposition records, and (conditionally) inline rule copies; the gate is vacuous here, recorded honestly.

## Open Questions

None.
