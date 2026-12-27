# Plan: Continuation Is Not a Decision Request (rpw#33)

**Status:** implementation plan; readiness verdict pending  
**Spec:** `docs/spec/continuation-not-a-decision.md` — blob `d6658c15152edb351781dea8811de7086a89bd6a`, contract commit `51f14de`, base `73aabae`  
**Branch:** `backlog/33-continuation-not-a-decision` (repo `/Users/bala/Sites/repoprompt-workflows`, origin `moonray/repoprompt-workflows`, default branch `main`; merge-base vs `origin/main` verified `73aabae` at planning time)  
**First safe implementation task:** T1 — verify the contract and inventory the propagation surface  
**Scope:** rules text, propagation records, conformance closeout; no implementation code

## Goal

Land issue #33's continuation discipline as one appended, plain-text, ≤94-word corollary inside the existing Decision Requests section of `.agents/rules/global.md`. Preserve the parent rule's complete how-to-ask contract and every existing authorization boundary. Record a disposition for every propagation surface, establish generated-home inheritance by regeneration or honestly record it as pending, and complete a scenario-by-scenario conformance audit before activating the spec.

## Summary

A targeted rules-text amendment, not a structural refactor. Draft the paragraph against the issue's semantic source and the spec's content floor, validate the exact two-line insertion and word count, and review its meaning against eligible and ineligible continuations. Reuse the existing rules-distribution mechanism without changing the installer or creating workflow copies. Capture evidence in `docs/progress/backlog-33-loop.md`, then produce `docs/spec/continuation-not-a-decision.conformance.md` and activate the spec and index row together at closeout.

The implementation has one unconditional behavioral mutation: the appended paragraph. Everything else is verification, evidence, lifecycle metadata, or a conditional update to an existing normative copy discovered by the required fresh search.

**Planning boundary:** the planning change-set (P0) contains only this plan file. No rule edit, installer invocation, push, issue mutation, or implementation closeout belongs to planning.

## Background

### Contract identity (verified this run)

- Spec: 13 scenarios S-001–S-013, Proposed Surface with nine required elements, disposition-record table, changed-artifacts table; Open Questions: none. Index row `docs/spec/README.md:22` lists #33 as `draft`.
- Insertion point at base `73aabae` (`global.md` identical at current HEAD; verified `git diff --exit-code 73aabae HEAD -- .agents/rules/global.md`):

| Existing element | Location | Preservation |
|---|---|---|
| Section heading `## Decision Requests (hard rule)` | `global.md:135` | unchanged |
| Conditional intro (8 words) | `global.md:137` | unchanged |
| Five how-to-ask bullets | `global.md:139–143` | unchanged |
| Closing paragraph ("Do not bury or merely imply…") | `global.md:145` | unchanged, stays the last pre-insertion line |
| File trailing newline | end of 145-line file | preserved |

- Corollary convention: 8 existing instances at `global.md:84, 86, 96, 98, 100–103`, all plain-text `Corollary — <name>:` leads (no bold, bullet, or heading). The spec rejects a bullet here on structure: the section's list is a how-to-ask checklist hanging off a conditional intro, while the corollary governs a different axis (when not to ask). #34's bullet landing does not transfer — that section's list was itself the normative discipline.
- The rule currently governs only the ask's format. The current behavioral path: agent completes sanctioned work → identifies a follow-up → the section offers formatting guidance if the agent chooses to ask → nothing prevents a redundant closing offer ("say the word…") over eligible continuation work → the operator is asked to authorize work already inside the sanctioned scope. The missing boundary belongs immediately before the conceptual choice to ask, not inside the formatting checklist.

### Propagation surface (probe at HEAD `51f14de`)

A fresh probe re-ran the spec-time search at planning time. This inventory is the implementation search's **starting point, not its result** — T1 re-runs the search.

| Surface | Recorded locations | Classification at planning time |
|---|---|---|
| Six workflows | `.agents/workflows/{Spec,Test,Loop,Backlog,Backlog-Overseer,Deep-Review}.md` | No inline copy of the section (`rg -i 'decision request'` = 0 hits). Git Safety is inlined in `Loop.md:23,84`, `Deep-Review.md:40`, `Backlog-Overseer.md:7,22`; S-NNN in `Spec.md:138`, `Test.md:99` — unrelated. |
| Workflow dispatch machinery | `Backlog.md:124`, `Backlog-Overseer.md:113` | `constraints={<repo hard-rules verbatim>}` injection — a mechanism, not a copy |
| Decision-filing | `docs/spec/decision-filing.md:5,11,41`; `decision-filing.conformance.md:11`; `.agents/hooks/decision-filing.py:4`; `.agents/hooks/README.md:20`; `.agents/hooks/decision-filing.test.mjs:388` | Own-contract concept references (unanswered-ask predicate) |
| Chat-mining | `.agents/skills/chat-mining/SKILL.md:15`; `docs/spec/chat-mining.md:59` | Retrospective search-term lists |
| Historical progress | `docs/progress/backlog-8-loop.md:76,100`; `backlog-49-loop.md:95`; `backlog-30-loop.md:196` | Historical records |
| #33 artifacts | spec, `docs/spec/README.md:22`, this plan, and the future progress/matrix records | Necessary self-reference |

The spec resolves propagation policy: no new inline copies; any existing normative copy found is updated; workflow-only runtimes do not receive the corollary until their rules surface loads (accepted delivery gap, on #34's precedent). A zero-copy search result does not justify omitting a disposition record; a textual match alone does not justify editing an artifact. Classification precedes propagation.

### Generated rules ownership and delivery

`generate_runtime_rules` (`scripts/install.sh:456`, mechanism `:439–553`) concatenates `$SRC/rules/global.md` first, then every `--org-repo` overlay rule except `README.md`/`global.md`, into one marker-owned file per target:

| Runtime | Target | Constraint |
|---|---|---|
| Codex | `~/.codex/AGENTS.md` (`install.sh:603`) | 32768-byte cap — advisory stderr note only, never truncates |
| opencode | `~/.config/opencode/AGENTS.md` (`install.sh:606`) | generated global instruction file |
| pi | `${PI_CODING_AGENT_DIR:-$HOME/.pi/agent}/AGENTS.md` (`install.sh:609`) | honor the env override |

Output carries the `repoprompt_managed: true` marker plus per-source `<!-- source: <abs-path> -->` comments — read-back is greppable and the public-core segment is identifiable. The generator is idempotent (`ok (generated, current: N rules, M bytes)`), refuses foreign content (CONFLICT, exit 3), backs up replaced files as `.bak`, and writes through a temp file. Flags: `--dry-run`, `--uninstall`, `--org-repo=`, `--style-guide=` (`install.sh:24–30`). Canonical command on this machine: `bash ~/Sites/repoprompt-workflows/scripts/install.sh --org-repo="$HOME/Sites/keryxsolutions"`.

A successful outer-shell exit alone is insufficient evidence that a home inherited the paragraph: each target needs its own observed disposition and, where regeneration is claimed, a content read-back bound to the completed invocation.

### Prior art — #34 (commit `73aabae`)

The sibling corollary landing changed: `global.md` (+1 rule line), plan `docs/plans/one-behavior-one-code-path.md` (+461), progress `docs/progress/backlog-34-loop.md` (+148), Loop coordination record (operational, disclosed at closeout), spec-index row, spec, conformance matrix (+58). The spec flipped `draft → active` inside the implementation change-set. Reuse the structure and evidence model; do not import #34's bullet choice (rejected above). #34's plan-header, task-headers (Files / Depends on / Scenarios), `# expect:` bash annotation, risk/rollback + success tails per task, three traceability maps, execution index, and readiness-gate trailer are the conventions this plan mirrors.

## Design — resolved plan-level choices

### D1 — One targeted paragraph, nothing else

Append a single paragraph with the lead `Corollary — continuation is not a decision request:` — the lead is part of the word count, plain text, not bold/bullet/heading/quotation/sub-list. At the verified 145-line baseline: lines 1–145 byte-for-byte identical; line 146 empty; line 147 the complete paragraph; the file ends with exactly the paragraph's terminating newline. Do not rewrap, normalize whitespace, touch the heading, or rearrange bullets. If T1 finds the baseline no longer matches the pinned insertion contract, stop and reconcile before drafting into the file — never silently relocate the paragraph.

Rationale: the spec requires additive placement and exact restoration by removing the two added lines (S-001).

### D2 — Landing-text contract

Retrieve issue #33 read-only at implementation time. Its proposed text (94 words by the spec's measure) is the **semantic source and the ceiling, not mandatory verbatim wording**; wording may compress or re-flow provided the content floor of S-002–S-007 survives. Wording differences within that amendment allowance proceed; a **material** conflict (behavioral or scope) between the live issue and the pinned contract stops before drafting — the pinned contract governs, and the discrepancy returns for contract reconciliation and renewed readiness. If a candidate cannot meet both the cap and the content floor, reject the candidate — never trade one for the other; a genuine incompatibility is a contract-level resolution, not a plan-level one.

Required elements (each with its rejection condition):

| Element | Required meaning | Rejected if |
|---|---|---|
| Trigger | Natural extension of already-sanctioned effort **within its sanctioned scope**, **and** obvious default shape, **and** no irreversible or externally-visible consequence — conjunctive | any condition omitted, made optional, or disjunctive |
| Action | Execute eligible work without requesting another go | merely permits, recommends offering, or requires acknowledgment |
| Reporting | The report states what was done and its outcome | silent execution, or a report that only offers future work |
| Genuine forks | Decision requests reserved for materially different options with materially different consequences, missing operator-only information, or actions another rule gates or reserves | equates all uncertainty or all follow-ups with decisions |
| Unlicensed work | Work failing a trigger condition proceeds only under another rule's authorization or by being put to the operator — otherwise left unstarted and accounted for | treats trigger failure as permission, or silently discards work |
| Anti-pattern | A "say the word"-style closing offer over work meeting the full trigger and reserved by no rule is the named anti-pattern; if nothing remains but such work, do it; an offer over reserved work is that rule's legitimate ask | condemns legitimate reserved-action asks, or permits the redundant offer |
| Non-authorization | Grants no new authority, removes no gate — pushes, PR/issue creation, external writes, and every otherwise-gated or reserved action stay governed by their own rules, standing authorizations included | implies a new permission, a blanket ask requirement, or an override of an existing exception |
| Scope | An explicit operator limit (analysis-only, diagnose-don't-fix, this-phase-only) ends the sanctioned scope; natural extension never crosses it | treats the next commission as eligible continuation |
| Composition | The parent rule stays authoritative whenever a genuine request is made | restates the parent checklist incompletely or weakens its fallback |
| Mixed work | Eligibility applies per step, not all-or-nothing | an undecided step blocks independent eligible work |
| Altitude | Generic terms any agent's session could carry; the generic phrase "say the word" alone is permitted | incident-specific nouns, dates, quotations, or phrasings |

**Drafting order:** (1) conjunctive trigger + execute-and-report action; (2) genuine-fork reservation + unlicensed-work fallback; (3) non-authorization + survival of standing permissions; (4) name and scope the anti-pattern; (5) compress redundant phrasing, never conditions or exceptions; (6) count and semantically review (T3). Cut connectives first; never cut a trigger condition, a reservation category, "grants no authority", "removes no gate", or "standing authorizations". The exact landing prose is deliberately produced during implementation against the live issue text, not embedded here as the contract.

**Length measurement:** split the complete paragraph (lead included) on whitespace; exclude only tokens exactly equal to `—`; count everything else including punctuation-bearing tokens; maximum 94 inclusive. Do not exploit punctuation or unnatural compounds to disguise missing clarity.

**Reference draft (starting candidate, not the contract).** A clause-assembled candidate demonstrating cap-feasibility — verify against the live issue text and the full element table before use:

| # | Clause | Words |
|---|---|---:|
| C1 | `Corollary — continuation is not a decision request:` | 7 |
| C2 | `when an unreserved step naturally extends sanctioned effort, staying within scope, has an obvious default shape, and carries no irreversible or externally-visible consequence,` | 23 |
| C3 | `execute; report action and outcome; never re-ask.` | 7 |
| C4 | `"Say the word" closings over such work are the anti-pattern.` | 10 |
| C5 | `Reserve decision requests for genuine forks: materially different options and consequences, missing operator-only information, or actions another rule gates or reserves.` | 21 |
| C6 | `This grants no authority, removes no gate: pushes, PR/issue creation, and external writes keep their rules and standing authorizations.` | 19 |
| C7 | `Otherwise-unauthorized work: ask or report it unstarted.` | 7 |
| | **Total** | **94** |

Why the clauses read as they do: "an unreserved step" sets eligibility per step and keeps reserved actions out of the trigger, which scopes both C3's directive and C4's "such work" so neither reaches a gated or reserved action (S-013, S-004/S-005); "staying within scope" stops "extends" at an operator limit (S-012); C4 follows C3 so "such work" refers to the trigger (S-005); C6 stands apart from C5 so it does not imply every push needs an ask (S-004); C7 preserves both exits S-003 names — put to the operator **or** left unstarted and reported — never mandating an ask where no fork exists. The total sits at the cap: any word added requires one removed.

### D3 — Per-step application model (the semantic-review acceptance standard)

Not a new executable engine — the reading the landed paragraph must survive:

| Step condition | Required behavior | Governing authority |
|---|---|---|
| Explicit operator limit excludes the step | Report the finding/remaining work; do not cross the limit | operator's existing sanction |
| Another rule gates or reserves the step | Apply that rule, including standing permissions; obtain its ask if required | reserving rule |
| All three trigger conditions hold, no rule reserves | Execute and report what was done and its outcome; no re-ask | this corollary, within the existing sanction |
| Materially consequential alternatives exist | Present the genuine decision under the unchanged parent format | Decision Requests |
| Required information is operator-only | Ask concisely for the missing input; invent nothing | Decision Requests fallback |
| Trigger fails, independent authority exists | Follow that authority and its safeguards | other applicable rule |
| Trigger fails, no independent authority | Put it to the operator or leave it unstarted and account for it | existing authorization boundary |
| Mixed: eligible + reserved/undecided steps | Execute the independently-eligible steps; route the remainder separately | per-step combination of the above |

Dependencies still apply: a step that cannot proceed without completing a reserved prerequisite is not independently executable — report the dependency rather than holding the whole batch. The correct amendment is neither "always continue" nor "always ask before external action"; both would change rules #33 must leave untouched.

### D4 — Parent composition

Leave the entire intro, five bullets, and closing paragraph unchanged. The corollary selects when an ask is unnecessary; it does not introduce a second presentation format. Repeating the parent checklist inside the corollary would spend the word budget on duplicated content and create a second text that could drift.

### D5 — Fresh search (S-010)

Run repo-wide from the repo root **before mutation** and again **at closeout** (the new records add hits). Include hidden directories and content that ignore rules would suppress; exclude `.git`. Record the searched revision, working-tree phase, exact queries, command options, per-query exit status, and `path:line` results in the progress doc.

Query set (case-insensitive, fixed-string):

1. `Decision Requests (hard rule)` — the heading
2. `decision request` — superset phrase
3. `unranked menu` — distinctive bullet text
4. `Do not bury or merely imply` — closing paragraph
5. `say the word` — anti-pattern phrase
6. `Whenever asking the user to make a decision` — catches copies of the intro
7. `Present independent decisions separately` — catches partial copies omitting other phrases
8. `Mark one option as recommended` — catches copies of the recommendation bullet
9. `State briefly what must be decided` — catches copies of the opening bullet
10. At reconciliation only: `Corollary — continuation is not a decision request:` — the landed lead

Command shape: `rg --hidden --no-ignore -n -i -F -g '!.git/**' -- '<query>' .`

Exit semantics: `0` = matches → classify every hit; `1` = none → record the empty result explicitly; `≥2` = search failure → correct it, never infer absence. Deduplicate overlapping results by `path:line` without losing which queries produced them. The final reconciliation must identify the new self-references the plan/progress/matrix introduce; record the final search against an identified snapshot and do not re-run solely because recording results creates self-matches.

### D6 — Dispositions (S-009)

One recorded disposition per surface in `docs/progress/backlog-33-loop.md`, each a decision with its reason:

| Surface | Disposition | Reason to record |
|---|---|---|
| `.agents/rules/global.md` | canonical home — amended | sole unconditional normative owner, not a quoter |
| Six workflows (one row each) | `not-propagated` | no existing normative copy; no new copy created; accepted delivery gap — workflow-only runtimes cannot see the corollary until the rules surface loads |
| decision-filing (hook, tests, spec, matrix, README) | `excluded` | own-contract concept use (unanswered asks already made), not section text |
| chat-mining (skill, spec) | `excluded` | retrospective search terms stay valid over historical transcripts |
| `docs/progress/*` history | `excluded` | historical evidence, not a live rule copy |
| #33's own artifacts (spec, index row, plan, progress, matrix) | `excluded` | self-reference — quotes the section by necessity; record paths even for artifacts created after the search snapshot |
| Any normative copy found by fresh search | `updated <path:line>` | existing normative text must not go stale; amend in the same behavioral commit; this supersedes the default rows above for that surface |
| Any other non-normative match | `excluded` | record the particular non-normative use |
| Generated homes (Codex, opencode, pi) | `inherits-by-regeneration` | no hand edit ever; closeout = read-back evidence or recorded pending |

If a discovered copy is generated or externally managed, locate its authoritative source instead of editing the output; record a blocker if the source cannot be identified or legitimately updated. Before committing, compare the final changed-path set against the search snapshot; if the baseline advanced or another tracked surface changed, re-run and reconcile rather than trusting the earlier search. T3's pre-staging reconciliation is the primary gate for same-commit updates; if T5 nevertheless finds a substantive new normative copy after I1, stop activation and land a conditional **I1b** commit — the copy edit plus its updated disposition row, after re-running T3's checks — and have the matrix cite I1b; never squeeze a copy edit into I2.

### D7 — Generated homes (S-011)

Do not modify `generate_runtime_rules`, its call sites, overlay selection, markers, or any generated home. Delivery path stays: `global.md` → linking + generation → marker-owned runtime files → runtime loading.

**Default closeout disposition: recorded-pending, on #34's precedent.** #34 closed all three homes `pending` — "machine-local installer invocation outside the implementation run's authorized git scope; next authorized canonical run regenerates it; read-back then required" — and S-011 accepts exactly that (`docs/progress/backlog-34-loop.md`, "Decision — generated homes (D5 default: recorded-pending)"). The canonical live run is therefore the **conditional** path, taken only when the implementing session's sanction expressly covers machine-state mutation (or the operator directs it — cleanest from merged `main`, since a pre-merge run installs branch-state text that a later revert would leave behind); a disposable-`HOME` isolated run, if ever used, is generator-path evidence only, never delivery evidence. Either way, no home is ever claimed regenerated without an invocation-bound read-back.

Procedure (conditional authorized run; otherwise record pending per home and cite this section):

1. **Preconditions:** the repo checkout is at the rule-landing revision (running from another checkout regenerates homes from the wrong text); inspect the trusted installer's write scope; confirm no foreign content at the targets.
2. **Dry-run preflight:** `bash scripts/install.sh --org-repo="$HOME/Sites/keryxsolutions" --dry-run` — proceed only if it shows no `CONFLICT` and no changes beyond the three generated homes.
3. **Foreground canonical run** capturing the installer's own terminal exit status (no pipeline formatter masking it); record command, source revision, resolved target paths, exit status, and output.
4. **Per-home read-back** (all three): the managed marker; the public-core `<!-- source: …global.md -->` boundary; exact equality (`grep -F -x`) between the landed paragraph and a line **inside the public-core segment** (an overlay quotation alone is insufficient); whether the installer wrote the target or found it current; any conflict/skip/cap advisory.
5. **Codex cap accounting:** record the generated byte count and the paragraph's **end** offset — start offset plus the paragraph's UTF-8 byte length (a `grep -bF` start offset alone passes a paragraph that straddles the budget) — against the 32768 budget. An advisory note means the runtime's read budget may not cover the whole file — record the delivery risk, change nothing (raising the cap or trimming overlays is out of scope). On the pending path the offset is unmeasured, so record the bound instead: `global.md` is the first concatenated source, so the paragraph's home offset is at least its offset within `global.md` — if `global.md` alone approached or exceeded 32768 bytes, the Codex pending row carries the delivery risk (planning-time: 29,271 bytes at base, ~+0.6 KB with the paragraph).
6. **Honest states:** per home, exactly one of `generated; read-back verified` / `already current; read-back verified` / `pending — <specific reason>`. A dry run is not regeneration evidence; a file that already contained the paragraph without a bound completed invocation is not evidence this implementation regenerated it. Do not retry a deterministic CONFLICT unchanged, and never remove or hand-repair a conflicting target. If the run is unavailable, unsafe, or outside the current sanction, use the spec's pending disposition (S-011 allows it; an unobserved regeneration is never claimed as done).

### D8 — Progress record

`docs/progress/backlog-33-loop.md` (repo convention `backlog-<NN>-loop.md`), the authoritative implementation evidence record. Sections: **Contract identity** (issue, branch, implementation-start HEAD, merge-base, contract blob, plan commit, readiness verdict) → dated **Decision** sections — baseline and insertion / drafting and semantic review / fresh search / propagation / generated homes → **Closeout** (final changed-path inventory, matrix, activation, user-testing disposition).

Table shapes: fresh search `| # | Query | Exit | Hits (path:line) |`; hits `| Hit | Class | Disposition |`; propagation `| Surface | Disposition | Both facts / reason |`; homes `| Home | Disposition | Closeout state |`; semantic review `| Scenario | Case | Quoted landed words | Reading | Result |`. Record unavailable evidence as unavailable, blocked, or pending — never manufacture timestamps, excerpts, hits, or verdicts. If the governing implementation workflow independently creates a coordination record (e.g. a `continuation-not-a-decision-loop.md`), disclose its path and ownership at closeout; do not duplicate the evidence tables there.

### D9 — Status activation

Spec frontmatter and `docs/spec/README.md:22` stay `draft` through planning, inventory, drafting, and behavioral verification. At closeout, change only `status: draft` → `status: active` and only #33's index status cell, in the same commit as the conformance matrix (#34 precedent). The flip changes the spec blob: the matrix cites the **audited** blob `d6658c1…` and notes the status-only delta. Do not repair unrelated coverage prose, counts, or neighboring rows.

### D10 — Conformance matrix

At closeout, run the `spec-conformance` skill to produce `docs/spec/continuation-not-a-decision.conformance.md`: header bullets (Spec / Implementation / Audited / Method / Status) → matrix `| Item | Status | Evidence | Note |` → coverage proof → notes. Audit individually: all five goals; S-001–S-013; every Proposed Surface element (position, shape, trigger, action, reservation, unlicensed-work boundary, anti-pattern, non-authorization boundary, altitude); every disposition surface and any discovered copy; every changed-artifact row including the expected-empty conditional case; constraints; non-goals; the buy/reuse-first applicability decision (vacuous here — rules text and records only; recorded honestly); and the user-testing gate as `N/A (recorded, not skipped) — rules-text change; no frontend, UI, or executable user workflow changed`. Use Conformed / Diverged / Not-built; any divergence or not-built item is explicitly resolved or accepted **by the operator** with a reason before activation — a correctly recorded pending regeneration conforms to S-011 and needs no waiver. Coverage proof: `audited: [<the actual items>]`, `unreconciled: []` (or each item waived with reason). A documented pending regeneration conforms to S-011's evidence contract — it must not be represented as observed installation success.

### D11 — Change-set shape, commit messages, error handling

| Boundary | Contents | Condition |
|---|---|---|
| **P0** (this planning session) | this plan file only | plan ready; readiness verdict pending |
| **I1** (behavioral landing) | `global.md`, initial `backlog-33-loop.md`, any discovered normative copies | T1–T3 pass; one atomic commit |
| **I2** (closeout) | completed progress record, conformance matrix, spec status, index status | T4–T5 pass; one atomic commit |

Generated homes are never Git change-set members; T4's installer writes occur between I1 and I2 with their evidence landing in I2. Commit messages follow repo convention — I1: `rules: continuation-not-a-decision corollary on Decision Requests (#33)`; I2: `spec: continuation-not-a-decision conformance closeout (#33)` — with **no issue-closing keywords** (no fixes/closes/resolves) and no AI-attribution lines. No push, PR, or issue mutation is part of this plan; those stay governed by their own rules.

| Error condition | Action |
|---|---|
| Unrelated dirty paths at start | stop; ask the operator to commit or stash |
| `global.md` differs from base at HEAD | stop; the insertion contract needs re-verification |
| Spec blob mismatch | stop; return to readiness review |
| Issue fetch fails | one retry if transient, then stop — D2 needs the comparison |
| A semantic case fails | revise the wording, then re-run the count and **all** cases |
| Installer exits non-zero | state is unknown; inspect each home; claim nothing unread |
| No independent reviewer available | I1 is blocked — self-review does not substitute; resume when a reviewer exists |

## File-by-file impact

| File | Change | Depends on |
|---|---|---|
| `docs/plans/continuation-not-a-decision.md` | this plan (replaces the scaffold) | P0 only |
| `.agents/rules/global.md` | two appended lines — the sole unconditional behavioral change | T1 baseline verified; lands in I1 |
| `docs/progress/backlog-33-loop.md` | new: contract identity, search, dispositions, semantic review; completed at closeout | started T1; I1 + I2 |
| Existing normative quoter, **only if found** | amend only its existing copy, same commit as the rule | T1 discovery; I1; expected none |
| `docs/spec/continuation-not-a-decision.conformance.md` | new: conformance matrix | I1 + T4 evidence; I2 |
| `docs/spec/continuation-not-a-decision.md` | frontmatter `status` only, `draft → active` | matrix complete; I2 |
| `docs/spec/README.md` | #33's status cell only | same commit as the spec flip; I2 |

**Explicitly unchanged:** `scripts/install.sh`; decision-filing hook/tests/spec/matrix; chat-mining skill/spec; the six workflows (exception only for a verified pre-existing normative copy); historical progress records; generated runtime files; consumer overlays and checkouts; every gate and authorization section. No new module, API, hook, scanner, test, or dependency is introduced.

## Risks and rollback

| Risk | Detection | Response |
|---|---|---|
| Word-cap breach (lead counted) | exact token measurement in T2 | compress phrasing per D2's cut order; never waive the cap |
| Content-floor loss under compression | T3 scenario readings against quoted landed words | reject the candidate and redraft; never accept spec-side supplying a missing condition |
| Structural drift (edits beyond the paragraph, EOF, reflow) | byte-level prefix `cmp`, `numstat`, staged-diff review | recreate only the two appended lines |
| Authorization expansion ("natural extension" read as permission) | T3 reserved-action cases (anchor, pushes, PR/issue, external writes, mixed batch) | strengthen the non-authorization clause within the cap |
| Authorization contraction (blanket-ask misread) | T3 backup-push and standing-authorization cases | preserve "standing authorizations" wording |
| Scope creep past explicit limits | T3 S-012 cases | require the sanctioned-scope clause |
| Mixed-batch deadlock or silent omission | T3 S-013 / S-003 cases | per-step eligibility; explicit accounting for unstarted work |
| Stale propagation assumptions (new quoter since the probe) | T1 fresh search; pre-commit path-set comparison; T5 reconciliation | classify; update real normative copies atomically |
| False-positive propagation (concept refs rewritten) | T1 hit classification | distinguish restated normative text from vocabulary reuse |
| Generated-home conflict / prerequisite failure | dry-run preflight; installer output | preserve foreign content; record pending with reason |
| Codex cap advisory | stderr note, byte count, paragraph offset | record the delivery risk; change nothing |
| False installation claim | invocation-bound read-back per home | record exact observed state or pending |
| Premature activation | metadata diff at closeout | statuses flip only with the matrix, atomically |
| Contract drift after planning | T1 identity and clean-tree gates | stop and reconcile before mutation |

**Ordered rollback (never history rewrite, never force-push):**

1. Pin the I2 and I1 commit identities; confirm a clean tree and no in-flight work. If I2 landed, `git revert` it first so no status claims conformance once the rule is removed.
2. Revert I1 as one unit, including any conditional normative-copy edits; keep the plan as historical context; stop on conflicts rather than overwriting (reverting I1 removes the progress record it created — where a truthful record of the attempt must survive, use the forward corrective commit of step 3 instead).
3. **Post-merge case:** once the branch lands on `main` via squash merge, I1/I2 no longer exist as separate commits — reverting the squash commit would also remove the spec, plan, and records. Roll back with one forward corrective commit that removes the two appended lines and any copy edits, restores both statuses to `draft`, and marks the matrix superseded with a pointer to the corrective commit.
4. Verify the paragraph is absent from the canonical rule and any reverted copies, and that spec/index read `draft`.
5. If the installer actually ran: restore distribution only via the authorized canonical installer against the restored rule, read the absence back from each home's public-core segment; otherwise record the restoration as pending. Never hand-edit a generated file.
6. No GitHub issue, PR, or remote mutation is implied by rollback; each requires its own authority.

## Implementation order

Foreground execution; verify every `# expect:` and stop on mismatch — a later passing check never cancels an earlier failure. Comparators (`cmp`, `diff` over pipes or process substitutions) only compare — observe each producer's own exit status by materializing inputs to invocation-specific temporary files first where the comparison is load-bearing.

### T1 — Verify the contract and inventory the propagation surface (first safe task)

**Files:** reads spec, `global.md`, `docs/spec/README.md`, `scripts/install.sh`, the #34 exemplars, search-hit paths; begins `docs/progress/backlog-33-loop.md` only after preconditions pass. No behavioral writes.  
**Depends on:** P0 committed; `spec-plan-readiness` returned `implementable`; implementation sanctioned.  
**Scenarios:** S-001, S-008, S-009, S-010, S-011.

1. Verify repository, branch, cleanliness, and the actual integration base (resolve the base ref from trusted config — verified `origin/main` at planning time; re-verify):

   ```bash
   cd /Users/bala/Sites/repoprompt-workflows
   git rev-parse --show-toplevel        # expect: /Users/bala/Sites/repoprompt-workflows
   git branch --show-current            # expect: backlog/33-continuation-not-a-decision
   git status --porcelain=v1 --untracked-files=all   # expect: empty
   git rev-parse HEAD                   # record: implementation-start SHA (incl. P0)
   git fetch origin main                # refresh the tracking ref (read-only)
   git rev-parse origin/main            # expect: 73aabae… — the integration TIP; if it
                                        # advanced, new quoters may exist on main:
                                        # reconcile before proceeding
   git merge-base HEAD origin/main      # expect: 73aabae… (ancestry check; stays 73aabae
                                        # even when main advances — the tip check above
                                        # is the drift detector)
   ```

2. Verify contract identity and the canonical baseline:

   ```bash
   git rev-parse 51f14de:docs/spec/continuation-not-a-decision.md
   git hash-object docs/spec/continuation-not-a-decision.md
   # expect both: d6658c15152edb351781dea8811de7086a89bd6a
   git diff --exit-code 73aabae HEAD -- .agents/rules/global.md   # expect: no diff
   wc -l .agents/rules/global.md        # expect: 145
   sed -n '135,145p' .agents/rules/global.md   # expect: unchanged heading, intro, bullets, closing
   rg -n '^Corollary — ' .agents/rules/global.md   # expect: 8 instances
   ```

3. Read the complete committed spec, the actual #34 exemplar plan, progress doc, and conformance matrix at `73aabae` (`git show 73aabae:docs/plans/one-behavior-one-code-path.md` etc.); reconcile any material discrepancy with this plan's recorded conventions before proceeding.

4. Retrieve the issue read-only; verify identity in the returned URL; confirm the proposal agrees with the committed semantic floor:

   ```bash
   gh issue view 33 --repo moonray/repoprompt-workflows --json number,title,url,body
   # expect: issue 33 in moonray/repoprompt-workflows, proposed amendment; no mutation
   ```

5. Run the D5 fresh search (queries 1–9), capturing each query's exit status and raw output to a unique temporary evidence directory outside the repo. Then inspect all six workflow files independently, including no-hit cases:

   ```bash
   rg -n -i 'decision request|unranked menu|Do not bury or merely imply|say the word' .agents/workflows/
   # expect: exit 1 (no normative copies) or classified hits
   ```

6. Record a `shasum` of each existing generated home (drift baseline, compared again before I1 — a difference is explained, e.g. another session's authorized regeneration, never silently ignored), then create `docs/progress/backlog-33-loop.md` per D8: record the baseline identity, issue evidence, query table, hit classifications, and per-surface dispositions.

**Risk/rollback:** read-only until the evidence record exists; the new progress file is untracked and deletable. Stop on any baseline, blob, or ownership mismatch; never substitute the planning-time probe for a missing result.  
**Success:** contract and clean baseline pinned; issue inspected; every fresh hit classified; conditional edits known; no behavioral change.

### T2 — Draft the bounded corollary and verify it off-file

**Files:** `docs/progress/backlog-33-loop.md`; the candidate lives in the temporary evidence directory — never yet in `global.md`.  
**Depends on:** T1.  
**Scenarios:** S-001 preparation, S-002–S-008 element floor, S-012, S-013.

1. Draft one candidate against D2's element table, the reference draft, and the retrieved issue text; record wording changes from the issue text and their reasons. The candidate stays off-file: `global.md` is live for symlinked runtimes (`~/.claude/rules/…`) the moment it is saved, and unreviewed authorization wording never enters the live rule — T3 reviews the candidate, and only the reviewed bytes are appended.
2. Verify the candidate line off-file (a candidate failing any check is rejected and redrafted here — no live surface has been touched):

   ```bash
   cand="$evidence/candidate.line"          # the single drafted line
   test -s "$cand"                            # expect: exit 0 (non-empty)
   awk '{n=0; for(i=1;i<=NF;i++) if($i!="—") n++; print n}' "$cand"
   # expect: ≤ 94, counting the lead
   grep -F '**' "$cand"                       # expect: no match (no bold)
   rg -i 'keryx|personal repo|assistant|backend|2026|i.ll take it|direct you' "$cand"
   # expect: no matches — then read the line in full against the S-008 inventory
   # (the generic "say the word" alone is permitted)
   ```

3. Record the measured count and the candidate's element-by-element review in the progress doc.

**Risk/rollback:** no live surface touched — delete the candidate to undo; a failed candidate costs nothing.  
**Success:** one candidate passes count, altitude, and element checks off-file, ready for T3's independent review.

### T3 — Independent review, append, reconcile propagation, land I1

**Files:** the approved candidate; `.agents/rules/global.md`; `docs/progress/backlog-33-loop.md`; T1-confirmed normative copies.  
**Depends on:** T2.  
**Scenarios:** S-001–S-013 (S-011's landing-time no-hand-edit requirement included).

1. Independent semantic review of the **off-file candidate** by a reviewer who did not draft it (independent session or oracle; no reviewer available → I1 is blocked, D11). For each case record the smallest exact quotation carrying the reading:

   | Scenario | Mandatory case | Pass condition |
   |---|---|---|
   | S-002 | eligible continuation (all three conditions) | execute and report; no renewed go-ask |
   | S-002 | each trigger condition removed, one at a time (3 cases) | the corollary alone licenses none |
   | S-003 | two materially consequential shapes | ask under the parent format |
   | S-003 | operator-only information missing | parent fallback, invent nothing |
   | S-003 | trigger fails, no other authority | put to operator or leave unstarted, accounted — never silently skipped |
   | S-004 | landing in a ratified intent-anchor range | ratification requirement survives |
   | S-004 | backup push to existing upstream | standing permission unchanged, no new ask |
   | S-004 | push beyond that shape; PR/issue creation; external write | governing rules retain authority; no inferred permission |
   | S-005 | "say the word" over only eligible work | anti-pattern: do the work |
   | S-005 | an offer over reserved work | that rule's legitimate ask |
   | S-006 | genuine fork with grounded options | parent format applies in full |
   | S-006 | nothing can be grounded | parent fallback intact |
   | S-007 | executed (or failed/interrupted) continuation | report states action and actual outcome |
   | S-008 | full-inventory scan of line 147 | generic wording only |
   | S-012 | analysis-only / diagnose-don't-fix / phase-only limit | report the finding; do not cross |
   | S-012 | same follow-up under a limit-free sanction | eligible if the trigger otherwise holds |
   | S-013 | independent eligible + reserved/undecided steps (+ a dependent follow-up) | eligible steps done and reported; rest routed; dependency reported — neither full wait nor blanket ask |

   A reading that depends on an explanation absent from both the candidate paragraph and the unchanged rules is a failure. Record as `| Scenario | Case | Quoted landed words | Reading | Result |`.

2. Append the **reviewed** bytes, then prove the live rule carries exactly the reviewed wording and verify structure:

   ```bash
   printf '\n%s\n' "$(cat "$cand")" >> .agents/rules/global.md   # blank 146 + reviewed 147
   cmp "$cand" <(sed -n '147p' .agents/rules/global.md) && echo 'line 147 == reviewed candidate'
   # expect: match — never proceed on a mismatch
   git diff --numstat -- .agents/rules/global.md     # expect: 2 0
   git diff --check -- .agents/rules/global.md       # expect: exit 0
   test "$(wc -l < .agents/rules/global.md | tr -d '[:space:]')" = "147"
   sed -n '145,147p' .agents/rules/global.md  # expect: closing paragraph, blank, corollary
   git cat-file -e 73aabae:.agents/rules/global.md   # expect: exit 0 (base object readable)
   head -n 145 .agents/rules/global.md | cmp - <(git show 73aabae:.agents/rules/global.md)
   # expect: no output, exit 0 — byte-identical prefix
   tail -c 1 .agents/rules/global.md | od -An -tu1 | tr -d '[:space:]'   # expect: 10 (final LF)
   sed -n '146p' .agents/rules/global.md | wc -c    # expect: 1 (blank line)
   rg -n '^Corollary — continuation is not a decision request: ' .agents/rules/global.md
   # expect: exactly one match, line 147
   rg -c '^Corollary — ' .agents/rules/global.md     # expect: 9
   ```

3. Re-run the D5 search on the changed tree adding query 10 (the landed lead); reconcile additions since T1; verify no workflow gained a copy and no concept-only or historical artifact was edited. Re-check the integration tip before committing: `git fetch origin main && git rev-parse origin/main` still `73aabae…`, and the T1 home shasums are unchanged or their differences explained.
4. Scope-expansion review: `git status --short --untracked-files=all` shows only the rule, the progress doc, and recorded conditional copies; `git diff --exit-code -- scripts/install.sh` clean.
5. Stage the exact I1 allowlist; recheck the staged content (`--name-status`, `--numstat` = `2 0`, `--check`, and the full staged rule diff shows the reviewed paragraph); commit I1 with the D11 message; record the SHA; `git show --stat --oneline HEAD` shows only the allowlist; tree clean.

**Risk/rollback:** an ambiguous paragraph cannot be rescued by generous commentary — return to T2 on any failed case (deleting the two appended lines restores base byte-for-byte); post-commit, use the ordered rollback.  
**Success:** I1 holds exactly the reviewed mutation plus any copy updates, with complete semantic and propagation evidence; spec still `draft`.

### T4 — Generated-home dispositions: pending by default, read-back when an authorized run occurs

**Files:** `docs/progress/backlog-33-loop.md`; installer-managed writes only through the installer, and only under an express sanction covering machine-state mutation.  
**Depends on:** T3 / I1.  
**Scenarios:** S-009, S-011.

1. Confirm the landed source and the generator are as reviewed at this revision:

   ```bash
   git diff --exit-code HEAD -- .agents/rules/global.md scripts/install.sh   # expect: clean
   git log -1 --format='%h %s'    # expect: I1
   sed -n '439,553p;595,615p' scripts/install.sh   # expect: mechanism + targets as recorded
   ```

2. Record the default disposition per home — `inherits-by-regeneration; pending — rules-only repository change; machine-local installer invocation outside this run's authorized git scope; next authorized canonical run regenerates it; read-back then required` (#34's precedent wording) — unless the session's sanction expressly covers the live run. Then verify scope, resolved target paths (incl. `PI_CODING_AGENT_DIR`), overlay location, prerequisites, and authority, and proceed:
3. Dry-run preflight, then the canonical run, capturing its own exit:

   ```bash
   bash scripts/install.sh --org-repo="$HOME/Sites/keryxsolutions" --dry-run
   # expect: exit 0, no CONFLICT, changes limited to the three generated homes
   bash scripts/install.sh --org-repo="$HOME/Sites/keryxsolutions"; printf 'installer exit: %s\n' "$?"
   # expect: terminal status recorded; per-target generated/current, skip, conflict, advisory noted
   ```

4. Per-home read-back (guard against a vacuous match — an empty pattern with `-F -x` matches blank lines, and generated files contain blank lines):

   ```bash
   paragraph="$(tail -n 1 .agents/rules/global.md)"
   test -n "$paragraph" || { echo 'ERROR: empty paragraph'; exit 1; }
   for f in "$HOME/.codex/AGENTS.md" "$HOME/.config/opencode/AGENTS.md" \
            "${PI_CODING_AGENT_DIR:-$HOME/.pi/agent}/AGENTS.md"; do
     rg -n -F 'repoprompt_managed: true' "$f"          # marker present
     rg -n '^<!-- source: .*/\.agents/rules/global\.md -->$' "$f"   # public-core boundary (rg regex is default — no -E)
     rg -n -F -x "$paragraph" "$f"                      # exact paragraph line
     wc -c "$f"                                          # record byte count
   done
   ```

   Confirm each paragraph match falls inside the public-core segment (after the global.md source comment, before the next source comment or EOF). For Codex, record the paragraph's **end** offset — `LC_ALL=C grep -bF -- "$paragraph" ~/.codex/AGENTS.md | cut -d: -f1` plus `printf '%s' "$paragraph" | wc -c` — against the 32768 budget. Complete the homes table with exactly one D7 state per home.
5. Confirm the installer introduced no repo changes beyond the progress record (`git status --short`).

**Risk/rollback:** the installer's write surface is broader than the paragraph — stop on unexpected modifications or ambiguous invocation state; use pending, never unmanaged repairs.  
**Success:** every home carries `inherits-by-regeneration` with invocation-bound read-back evidence or an honest pending reason; nothing hand-edited.

### T5 — Reconcile conformance and activate the spec

**Files:** `docs/spec/continuation-not-a-decision.conformance.md` (new), `docs/spec/continuation-not-a-decision.md`, `docs/spec/README.md`, `docs/progress/backlog-33-loop.md`.  
**Depends on:** T4.  
**Scenarios:** S-001–S-013 and every other spec element (goals, constraints, non-goals, Proposed Surface, dispositions, changed artifacts).

1. Re-verify the pinned contract and the landed diff:

   ```bash
   git rev-parse 51f14de:docs/spec/continuation-not-a-decision.md   # expect: d6658c1…
   git diff --numstat 73aabae HEAD -- .agents/rules/global.md       # expect: 2 0
   ```

2. Final search reconciliation (D5, incl. query 10): classify every new self-reference; a newly discovered substantive normative copy takes D6's I1b path — activation stays stopped until it is corrected and re-verified.
3. Record user testing as `N/A (recorded, not skipped)` with the rules-text rationale.
4. Run the `spec-conformance` skill; produce the D10 matrix citing the landed `global.md` **blob ID and the quoted paragraph** (both survive a squash merge; an I1 commit SHA alone does not), the unchanged parent lines, semantic-review rows, measured count, T3's changed-tree search plus this reconciliation, dispositions, and home evidence.
5. Flip both statuses; the complete diff of the two files — inspected in full, not via a filtered comparison — shows exactly two changes: the frontmatter `status: draft` → `status: active` line and #33's index status cell, nothing else in either file:

   ```bash
   git diff --numstat -- docs/spec/continuation-not-a-decision.md docs/spec/README.md
   # expect: 1 1 for each
   git diff -- docs/spec/continuation-not-a-decision.md docs/spec/README.md
   # expect: exactly the frontmatter status substitution + #33's index cell substitution
   rg -n '^status: active$' docs/spec/continuation-not-a-decision.md      # expect: 1 frontmatter hit
   rg -n 'continuation-not-a-decision.md' docs/spec/README.md             # expect: row now active
   ```

6. Complete the progress record's Closeout; stage exactly the four I2 paths (`--name-status`, `--check`); commit I2 with the D11 message; verify `git show --stat`, `git diff --numstat 73aabae HEAD -- .agents/rules/global.md` = `2 0`, and a clean tree. Report implementation and conformance status and any delivery limitation. **No GitHub issue state change; no push.**

**Risk/rollback:** a matrix without complete coverage, a body edit disguised as activation, or an unobserved installation claimed successful invalidates closeout — keep the spec `draft` until the evidence is corrected.  
**Success:** I2 contains the evidence-backed matrix, reconciled records, and synchronized `active` statuses; the two-line canonical diff remains demonstrable.

## Task → scenario map

| Task | Scenarios | Primary responsibility |
|---|---|---|
| T1 | S-001, S-008, S-009, S-010, S-011 | baseline, authoritative inputs, fresh inventory, ownership |
| T2 | S-001 (preparation), S-002–S-008, S-012, S-013 | paragraph construction, off-file verification, element floor |
| T3 | S-001–S-013 | semantic counterexamples, propagation reconciliation, atomic landing |
| T4 | S-009, S-011 | installer inheritance and per-home evidence |
| T5 | S-001–S-013 | complete conformance, changed-artifact audit, activation |

All thirteen stable scenario IDs are assigned; T5 audits the entire contract independently of which task supplied the evidence.

## Scenario → validation map

| Scenario | Layer | Concrete validation |
|---|---|---|
| S-001 | Structural diff + word measure | T2 off-file count ≤ 94; T3 append: line 147 == reviewed candidate, `numstat` 2/0, byte-identical 145-line prefix (`cmp`), 147 lines, blank 146, final LF, lead at 147 |
| S-002 | Semantic reading | T3: one all-conditions case + three single-condition-failure cases; execute-and-report only in the first; reserved steps still need their own authority |
| S-003 | Semantic reading | T3: consequential alternatives, operator-only information, unlicensed-work fallback (never silent skip) |
| S-004 | Authorization reading | T3: intent-anchor ratification, backup vs non-backup push, PR/issue creation, external writes — each stays with its own rule and standing permissions |
| S-005 | Paired semantic cases | T3: "say the word" over eligible work (anti-pattern: do it) vs an offer over reserved work (legitimate ask) |
| S-006 | Structural + semantic | T3 byte comparison; T3 walks a grounded fork and the nothing-groundable fallback through the unchanged parent text |
| S-007 | Report-contract reading | T3: landed words require both action and actual outcome, including failure |
| S-008 | Altitude inspection | T2 keyword screen + T3 full-inventory read of line 147; only generic "say the word" permitted |
| S-009 | Disposition audit | every D6 surface has a reasoned row in I1/I2 records, including the accepted workflow gap |
| S-010 | Fresh-search audit | T1 queries/exits/hits recorded; T3 reconciliation on the changed tree; T5 final self-reference accounting |
| S-011 | Change-set + generated-home audit | I1 staged paths contain no generated home; T4 marker, public-core boundary, exact-paragraph read-back or pending |
| S-012 | Scope-boundary reading | T3: limited vs limit-free sanctions; findings reported, limits never crossed |
| S-013 | Mixed-work reading | T3: eligible + reserved + dependent steps in one continuation; per-step routing |

## Proposed Surface → validation map

| Surface element | Validation |
|---|---|
| Position | T3 byte comparison + appended-line inspection |
| Shape | T2 off-file count and no-bold screen; T3 lead, blank line, and EOF checks |
| Trigger | T3 conjunctive positive and negative readings |
| Action | T3 no-re-ask + execute-and-report review |
| Reservation | T3 genuine-fork and reserved-action cases |
| Unlicensed-work boundary | T3 unauthorized-work and scope-limit cases |
| Anti-pattern | T3 eligible-only vs reserved-work contrast |
| Non-authorization boundary | T3 existing-authority and standing-permission cases |
| Altitude | T2 + T3 incident-inventory inspection |
| Disposition record | T1 inventory, T3 reconciliation, T4 home outcomes |
| Changed artifacts | I1/I2 exact-path reviews + T5 matrix |
| Buy/reuse-first | T5 records reuse of existing rule/installer/record mechanisms; no new I/O or algorithmic surface |

## Execution index

| Task | Goal | Done when | Key files | Depends on | Size |
|---|---|---|---|---|---|
| T1 | Establish baseline and propagation inventory | trusted inputs verified; every fresh hit classified; progress doc begun | spec, `global.md`, progress doc | P0 + `implementable` verdict | S |
| T2 | Draft and verify off-file | one candidate passes count, altitude, and element checks | candidate file, progress doc | T1 | S |
| T3 | Review, append, land behavior | reviewed bytes appended and verified; all semantic cases pass; I1 committed | `global.md`, progress doc, conditional copies | T2 | M |
| T4 | Verify runtime inheritance | each home: pending recorded per precedent, or read-back verified under an authorized run | installer, progress doc | T3 | S |
| T5 | Close conformance and activate | complete matrix, reconciled evidence, synchronized statuses; I2 committed | matrix, progress doc, spec, index | T4 | M |

**Critical path:** P0 → readiness verdict → T1 → T2 → T3/I1 → T4 → T5/I2.  
**Atomic boundaries:** P0 = plan only; I1 = T1–T3 behavioral landing (rule + conditional copies + landing evidence); I2 = T4–T5 evidence completion + matrix + status pair. T4's installer writes occur outside Git between I1 and I2; their evidence belongs to I2.

## Non-goals

- No restructuring of the Decision Requests section; no new heading, bullet, section, or independent rule.
- No edit to Git Safety (including the backup-push ride and anchor ratification), External Service Write Safety, or any other gate — no gate added, removed, or broadened; no blanket ask requirement; no inferred permission.
- No enforcement tooling: no hook, scanner, or automated test pins the corollary.
- No change to decision-filing or its spec (it files asks that were made; this prevents spurious asks — no predicate change either side).
- No change to chat-mining's search terms.
- No new workflow inline copies; no broader rules-distribution policy.
- No installer change; no consumer-workspace changes; no hand edits to generated homes.
- No live-session exercise represented as part of this landing; no incident-specific language in the rule.
- No unrelated documentation maintenance or coverage-count repairs.
- No push, GitHub issue mutation, or PR operation.

## Open Questions

None at the design level. Implementation-time observations to obtain (each with a defined task and failure disposition, none authorizing relaxation of the spec): the implementation-start SHA and merge-base; the live issue text vs the pinned contract; the #34 exemplar's procedural details; the fresh propagation inventory; installer availability and authorization; per-home regeneration outcomes; any Codex delivery limitation.

## References

- Contract: `docs/spec/continuation-not-a-decision.md` (blob `d6658c1…`, commit `51f14de`, base `73aabae`) — problem/goals `:9–21`, constraints `:34–44`, scenarios `:46–111`, surface and records `:113–154`
- Issue: moonray/repoprompt-workflows#33 — read-only semantic source
- Rule target: `.agents/rules/global.md:135–145` (Decision Requests, final section at base)
- Installer: `scripts/install.sh:439–553` (generator), `:603–609` (targets), `:24–30` (flags)
- Spec index: `docs/spec/README.md:22` (#33 draft row), `:51–59` (conformance conventions)
- Prior art at `73aabae`: `docs/plans/one-behavior-one-code-path.md`, `docs/progress/backlog-34-loop.md`, `docs/spec/one-behavior-one-code-path.conformance.md`
- Gates: `.agents/skills/spec-plan-readiness/SKILL.md` (implementation readiness), `.agents/skills/spec-conformance/SKILL.md` (closeout audit)

---

**Readiness gate:** implementation begins strictly after the `spec-plan-readiness` skill returns an `implementable` verdict for this plan against the pinned #33 contract. Planning authorizes neither the behavioral mutation nor deployment. **This plan is not that verdict.**
