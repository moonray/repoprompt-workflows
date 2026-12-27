# Plan: Buy/Reuse-First Scan Gate (rpw#38)

**Base:** `backlog/38-spec-buy-first-gate` @ `dbf0b2d` (the **spec/base commit**); recorded merge-base with `main`: `1969113`. **Spec:** `docs/spec/buy-reuse-first-scan-gate.md`, blob `ef5e7acd31184d8dccd644def2a42d43788cfa17` — verify before **every** task with `git hash-object docs/spec/buy-reuse-first-scan-gate.md` from the implementing worktree; stop on mismatch and reconcile the contract before proceeding. The commit that lands this plan is the **implementation contract commit** (a descendant of `dbf0b2d`): record its SHA as `implementation_base_sha`, and verify **both** tracked blobs (spec and plan) against it before T1 mutates anything. **Issue:** moonray/repoprompt-workflows#38 — read-only for the implementing run: no issue-state changes, no push, no PR.

**Conventions.** Line numbers are pinned at `dbf0b2d`; after edits shift them, locate regions by the quoted heading or text. One revertible commit per task, in the repository the task names. Commit subjects reference the issue without a closing keyword (`Refs #38` or a bare `(#38)` reference; never `fixes`/`closes`/`resolves`). **T2–T5 form one coordinated machinery change-set**: they land together as one merge through the Backlog parent and are not independently releasable — intermediate commits exist for revertibility, not partial landing. Anything beyond the spec's explicit requirements is labeled **plan-added**. Validation commands run from the implementing worktree root unless attributed to the dogfood repository. Record observed results, not expected results, in the progress doc. Implementation begins only after the exact committed Spec + Plan tuple receives an `implementable` verdict from `spec-plan-readiness`; a blocked verdict authorizes no edits. **Worktree isolation (**plan-added**):** the implementing checkout is a worktree that consuming runtimes' hook symlinks do not resolve (the standard Loop worktree), so edits do not partially activate the live reminder until landing.

## Goal

Implement `docs/spec/buy-reuse-first-scan-gate.md` (16 scenarios S-001…S-016): a mandatory buy/reuse-first scan in the Spec workflow, the mirrored blocking check and `reuse_first_findings` field in the spec-quality skill, the reminder-wording ripple, same-commit spec/matrix reconciliation for both touched machinery contracts, then the staged dogfood (keryxsolutions#97) and closeout — with rpw#38 staying open until the dogfood evidence is cited.

## Summary

One shared discipline block lands in both review surfaces — the Spec workflow's drafting flow and the `spec-quality` skill's checklist — backed by one report field, one reminder-wording extension, and same-commit spec/matrix updates for both machinery contracts. A fresh inline-copy audit records a disposition for every enumeration of spec-quality's checks. The landed gate is then dogfooded on the designated keryxsolutions#97 spec run in its own repo, and rpw#38's conformance matrix — citing that run as S-016 evidence — is the last artifact before the status flip. No scanner, no new hook semantics, no downstream gate changes.

## Background

Curated seam evidence (probe-verified on branch `backlog/38-spec-buy-first-gate` @ `dbf0b2d`, clean tree; three independent planning lanes re-derived and confirmed it, and a three-lane critique round corrected it):

### Change origin — Spec workflow (`.agents/workflows/Spec.md`, 158 lines)

- Core Principles L20–30: grounding principle #4 at L25 ("Ground everything in what the repo already has") — a principle only; no scan step exists anywhere in the protocol today.
- Inline-sync block = the single paragraph at L27: "Apply the spec-quality checks inline while drafting and reviewing (the redundancy, gap, ambiguity, and Open Question checks in Phases 3–5). The `spec-quality` skill is the canonical standalone version for out-of-workflow use…" — the inline-checks enumeration the gate extends.
- Spec File Format L31–79; Proposed Surface format contract at L72.
- Protocol L81–147, Phases 1–7: Phase 2 Draft (L92–103; Proposed Surface drafted at item 6, L101); Phase 3 Redundancy (L104–115); Phase 4 Gap (L117–126, checklist at L119–125); Phase 5 Ambiguity (L127–135); Phase 6 Oracle cross-check (L136–141); Phase 7 Write and Confirm (L142–147) — writes `docs/spec/<feature-name>.md` (L144), adds the index row to `docs/spec/README.md` (L145), reports counts (L146). No artifact outside Spec.md references its phase numbers (Test.md:97 / Loop.md:76 "Phase 3" hits are those files' own phases).
- Historical precedent for numbering stability: six rows in `docs/spec/spec.conformance.md` (L13, L18–19, L34–35, L39) still cite "Phase 6" for write/index/summary steps that are now Phase 7 — an earlier renumbering stranded dated evidence. New numbered phases are not introduced (D1).
- The workflow frontmatter's description ("checks for redundancy/gaps/ambiguity") is generic wording, not a check enumeration — unchanged; disposition recorded in T1.

### Change origin — spec-quality skill (`.agents/skills/spec-quality/SKILL.md`, 192 lines)

- Headings are `### N. Title`: §1 input L51, §2 contract-level L59, §3 scenario quality L72, §4 goal coverage L84, §5 surface-to-scenario coverage L91, §6 redundancy L103, §7 ambiguity L117, §8 Open Questions L130, §9 verdict L139–146 (all findings blocking; `ready` iff `input_error` and every findings field empty).
- Output format L148–160 — field order: `input_error`, `contract_level_findings`, `scenario_findings`, `surface_findings`, `redundancy_findings`, `ambiguity_findings`, `open_question_findings`, `verdict`. Template L165–181 (clean state `[]` fields, `verdict: ready` at L175; `needs_revision` rule at L178–181).
- Matrix rows cite skill step numbers (`docs/spec/spec-quality.conformance.md:24–30`: "step 8", "step 9", the 8-field report row) — §6–§9 numbering must survive this change (D2).
- Repo context is an optional input (L33) — the skill has no revision-baseline input today; the revision-scope rule (D3) therefore keys off *supplied review context*, never a new mandatory input. Drafting guidance L184–192 has no scan instruction today.

### Hook ripple (`.agents/hooks/spec-quality-reminder.py`, 196 lines)

- `RULES` L29–52; the SPEC QUALITY rule text at L32–35 enumerates the skill's checks in prose ("contract-level scope, observable/identifiable/independent/focused scenarios, goal- and surface-to-scenario coverage, redundancy, ambiguity/testability, Open Questions with recommendations"); no findings-field names appear anywhere in the hook.
- Deployed by symlink (`install.sh:635` links `hooks/*.py` into `~/.claude/hooks`) — an edit is live immediately only in runtimes whose symlinks resolve to the edited checkout; an edit in an isolated worktree is live only after landing. No installer run is part of this change.
- Test `.agents/hooks/spec-quality-reminder.test.mjs` asserts the `/SPEC QUALITY/` banner and the reverse-direction clause, not the enumeration wording — a wording extension keeps it green.
- Hook's own spec `docs/spec/spec-quality-reminder.md` does not quote the rule text (verified) — no edit; disposition recorded in T1.

### Inline-copy disposition surface (spec S-013; dispositions pre-decided in spec Constraints)

- `.agents/workflows/Test.md:23` and `:39` — two inline check lists → **unchanged** (Test gates scenario testability; the scan gates authoring — a different discipline).
- `.agents/workflows/Loop.md:52` — readiness-gate defect-class mirror → **unchanged**.
- `.agents/skills/spec-plan-readiness/SKILL.md:34,52` — supporting-input pointer → **unchanged** (inherits the new check as supporting input; blocker filters stay put).
- Catch-all candidates the fresh search must disposition (S-013): `.agents/skills/README.md:105` (loose adjectives, not an enumeration); `.agents/rules/global.md:42` (names the Identifiable check only); the `Spec.md` frontmatter description (generic wording); `docs/spec/spec-quality.md` Quality Report table (updated by the T3 edit itself); historical matrix rows in `docs/spec/spec-quality.conformance.md:26–30` citing the old 8-field list (point-in-time evidence, not retrofitted).
- Dispositions live in the implementation's progress doc (repo convention: `docs/progress/backlog-<NN>-loop.md`).

### Touched dogfooded specs + matrices (S-014 / S-015)

- `docs/spec/spec.md` (160 lines, `status: implemented`, 17 scenarios, zero S-NNN IDs): "Scenario: Shared spec quality guidance is applied" (~L54) enumerates the shared criteria in its Then; Proposed Surface holds the "Generated Spec Document" section table and a "Shared Quality Criteria" table. Fresh scenario IDs in this file start at S-001.
- `docs/spec/spec-quality.md` (116 lines, `status: implemented`, 11 scenarios, zero S-NNN IDs): Quality Report table = the 8-field surface. Fresh IDs start at S-001.
- Matrices are old-style: header bullets + `## Matrix` table `| Item | Status | Evidence |` with free-text evidence. New rows cite landed evidence in the newer commit-anchored style (cf. `stale-artifact-counts.conformance.md`).
- `docs/spec/README.md` carries this spec's index row at L19, `status: draft`. The directly comparable recent landings (#37, #41) use `active` in both frontmatter and index (verified) — the closeout flip is `draft → active` on that precedent (D9). (`implemented` also appears on some issue-backed rows, e.g. Document Skill #3, so the flip is justified by the #37/#41 landing precedent specifically, not a general status rule.)

### Repo plan conventions (from `dryrun-uninstall-safety.md`, `stale-artifact-counts.md`)

- `### T<N> — <title>` tasks with numbered steps; per-task `**Files:** / **Depends on:** / **Scenarios:** / **Risk/rollback:** / **Success:**`; first-safe-task annotated on T1 and as a trailing line; closing task→scenario and scenario→validation maps; Non-goals.
- spec-plan-readiness gate (`.agents/skills/spec-plan-readiness/SKILL.md`): ordered tasks; per-task files + validation; bidirectional task↔scenario traceability; risk/rollback; lowest-faithful-layer scenario-to-test mapping; `first_safe_task` only on `implementable`.
- Content repo — no build. Validation is markdown read-through, grep cross-reference checks, the hook's Node suite, controlled draft walkthroughs (**plan-added**, recorded in the progress doc), and one real cross-repo run.
- Landing reality from the #37 precedent: the Backlog parent may rebase-replay branch commits before merging — pre-merge task SHAs are not the landed revisions (D9, T5–T7 handle both).

### Decided contract points (from the gate spec — not open)

- Record home: the generated spec's Proposed Surface section; one record per nontrivial I/O or algorithmic surface; one explicit vacuity statement when none is in scope (the Open Questions `None.` precedent).
- Record fields: `surface` / `candidates` / `disposition` (`reuse <named provider>` | `hand-build` | `undecided`) / `rationale` / `absence_search` (only when `candidates` is empty); adequate-record and scope-discharge predicates exactly as defined in the gate spec's Proposed Surface.
- Skill report: `reuse_first_findings`, one-field-per-check; verdict semantics unchanged.
- Trigger: nontrivial I/O or algorithmic surface — named or necessarily implied; function-based exemption for delegating glue; uncertain classification ⇒ record.
- Stable IDs: fresh sequential S-NNN per machinery-spec file; no retrofit, renumber, or rename of existing headings or matrix rows.

### Designated resolutions (orchestrator, Backlog run 2026-12-26 — recorded, not re-opened)

- **OQ-1 (dogfood subject):** the upcoming keryxsolutions#97 (audio acquisition) spec run — real I/O surfaces, authored under the landed gate. The orchestrator's designation is the explicit operator-side ruling OQ-1 asked for; T6 cites it in the progress doc before running. Indexing follows the workflow's own Phase-7 completion behavior in the run's repo.
- **OQ-2 (matrix reading):** rpw#38's closeout matrix (`docs/spec/buy-reuse-first-scan-gate.conformance.md`) cites the dogfood spec as S-016 evidence; the dogfood spec gets its own matrix only at its own implementation closeout.
- **Sequencing:** dogfood is follow-through after the machinery lands; rpw#38 stays open with no close keyword until that evidence exists and is cited.

## Design — resolved plan-level choices

Three independent planning lanes agreed on the seams; a three-lane critique round then corrected placement, predicate edge cases, and evidence-binding gaps. Decisions below record the reconciled picks; rejected single-lane alternatives are named so the reasoning survives.

### D1 — In-phase scan, not a new workflow phase

The mandatory scan lands **inside Phase 2** as a `#### Buy/reuse-first scan (mandatory)` block placed **after the last Phase 2 item** (placing it mid-list would pull items 6–7 under the H4 heading); item 6 (Proposed Surface) gains the sentence "run the buy/reuse-first scan (below) before finalizing this section." Phase 4 (Gap) gains one appended blocking item — the adequate-record / scope-discharge check. Phase 6 gains one sentence: substantive fold-back changes recheck the affected records. The Phase 7 boundary requires a **passing check on the final draft**: a prior pass is invalidated when scope, candidates, disposition, rationale, absence evidence, or a linked Open Question changes (not only when the surface list changes — e.g. removing the Open Question behind an `undecided` record invalidates it). The seven phases and their numbering are untouched.

*Rejected:* a new numbered phase — it would renumber Phases 3–7 and strand every phase-number citation in `spec.conformance.md` (six rows are already stranded from an earlier renumbering). All lanes independently chose in-phase placement; the critique corrected only the block's position within Phase 2.

### D2 — Skill check at §5a; report field after `surface_findings`

Insert `### 5a. Check buy/reuse-first scan records` between §5 (surface-to-scenario coverage) and §6 (redundancy). §1–§9 keep their numbers — matrix rows cite "step 8" and "step 9" and must keep resolving. `reuse_first_findings` inserts immediately after `surface_findings` in both the Output format list and the Template (field order mirrors check order; build-provenance sits beside — but stays distinct from — surface coverage, per the gate spec's rejected-alternative note).

*Rejected:* §8a placement (verdict stays §9 but the check sits far from its Proposed Surface subject) and a §9-with-renumber placement (breaks step-9 citations).

### D3 — One shared discipline block, byte-identical in both files (**plan-added** mechanism for S-012)

The trigger/predicate/dimensions text is one markdown block, copied byte-identical into the workflow's Phase 2 scan block and skill §5a. **Each of the five paragraphs is one physical line** (long lines are fine here), so the mechanical parity check compares complete paragraphs. Five labeled paragraphs:

| Label | Required content (source in the gate spec) |
|---|---|
| `**Trigger.**` | Nontrivial I/O or algorithmic capability — named or necessarily implied; function-based exemption for delegating glue/configuration/thin wrappers; a script that itself implements commodity work is in; uncertain classification ⇒ record (Constraints: Trigger term) |
| `**Record.**` | The five fields and their types; disposition variants; Proposed Surface as home; exactly one true vacuity statement when no qualifying surface is in scope; `undecided` also appears as a numbered Open Question with a recommendation — the Open Question complements, never substitutes for, the `disposition`; `reuse <named provider>` names a provider from that record's `candidates` (Constraints: Record home + Proposed Surface table) |
| `**Adequacy.**` | Adequate-record and scope-discharge predicates; performance/robustness/licensing/maintenance as materially relevant, unaddressed dimensions judged irrelevant in the record or flagged; a cited measured decrease is valid justification with its comparison; no candidate quotas or prescribed search; when `candidates` is nonempty but none proved viable, the establishing search (where the author looked, what was ruled out) is recorded in `rationale` — `absence_search` is reserved for the empty-list case, and an incomplete or inaccessible search never establishes absence (Constraints: Rationale dimensions, Record adequacy + predicate) |
| `**Revisions.**` | Full records for added or materially changed surfaces; **touched, already-implemented, non-materially-changed surfaces take a distinct sufficient predicate**: the actual disposition (provider in use, or existing hand-build kept for a concrete present-day reason or with its original rationale explicitly recorded as unknown), candidates only as actually known, no `absence_search` demand, and no fabrication of history — its lack of historical candidate/search evidence is not itself a defect; untouched surfaces are not backfilled; revision exemptions apply only when the run's or review's supplied context establishes the revision scope (a baseline, diff, or explicit supportable change description) — otherwise the complete document is reviewed to the full standard, and a revision-scoped vacuity statement names the revision it covers (S-007 + S-011) |
| `**Not drift.**` | An adequate record or vacuity statement is contract content, not implementation planning or redundancy; record fields are not surface elements needing their own scenario coverage; the recorded capability itself still needs scenario coverage; the recorded disposition binds the implementation it guides — changing it requires a spec revision that updates the record (Constraints: Disposition binding + S-012 parity) |

Byte-identity makes S-012 mechanically checkable; the T3 validation asserts each label exactly once, in order, in both files, then diffs the complete blocks. `sed -n '/^\*\*Trigger\.\*\*/,/^\*\*Not drift\.\*\*/p'` extracts the block from either file (complete, because every paragraph is one line).

### D4 — One predicate, with explicit revision treatment

Both copies express the same case table (the shared block carries it; this table is the plan's working reference):

| Case | Required outcome |
|---|---|
| New or materially changed qualifying capability | Full record: every candidate considered (viable or rejected), disposition, rationale across materially relevant dimensions, rejection reasons per non-chosen candidate |
| Maintained provider selected | `reuse <named provider>` naming a candidate from the record's `candidates`; the provider is real and locatable; choice and each rejection substantiated |
| Hand-build over named candidates | Rejection rationale per candidate plus affirmative hand-build justification |
| No viable candidate found | Empty `candidates` only with `absence_search` (where the author looked, what was ruled out); nonempty rejected list carries the establishing search in `rationale`; either way resolves to justified `hand-build`; considered-but-rejected candidates are not erased; an incomplete search never establishes absence |
| Genuine unresolved choice | `undecided` with named viable candidates and trade-off rationale in `rationale`, **and** a numbered Open Question with a recommendation — the Open Question never substitutes for the disposition |
| Touched, already-implemented surface (revision) | Actual-disposition record per D3 `**Revisions.**` — a distinct sufficient predicate; never invented history |
| Untouched historical surface | No revision-driven backfill |
| No qualifying capability in the applicable scope | Exactly one truthful vacuity statement, naming the revision when the run is a revision |

### D5 — Fresh machinery-spec scenarios

`docs/spec/spec.md` gains **five** scenarios (S-001–S-005, headings `### Scenario S-NNN: <name>`, appended after the last existing scenario); `docs/spec/spec-quality.md` gains **three** (S-001–S-003, same shape). IDs are local to each file; every existing heading and matrix row is untouched.

| File | ID | Observable obligation |
|---|---|---|
| spec.md | S-001 | A completed run records every qualifying named or implied capability before the Proposed Surface is finalized — candidates, disposition, rationale, applicable absence evidence |
| spec.md | S-002 | A vacuous scope carries exactly one explicit truthful statement |
| spec.md | S-003 | A genuinely undecided choice carries an `undecided` record linked to a numbered Open Question with a recommendation |
| spec.md | S-004 | A revision records added/materially-changed surfaces fully and touched implemented surfaces honestly, without backfilling untouched ones |
| spec.md | S-005 | A missing, contradicted, or inadequate record blocks both the spec write and the index update until corrected |
| spec-quality.md | S-001 | Each record defect produces a specific blocking `reuse_first_findings` entry naming the surface and the inadequacy; `needs_revision` |
| spec-quality.md | S-002 | Adequate records or a true vacuity statement leave `reuse_first_findings` empty; `ready` still requires every other field empty |
| spec-quality.md | S-003 | Reviewing an unrevised pre-gate spec reports missing records honestly, without forcing remediation |

*Rejected:* one combined clean+defective skill scenario (drops the distinct pre-gate obligation) and one skill scenario total (under-covers S-010/S-011).

### D6 — Records are contract content, not drift

Guards land in **both** review surfaces: the skill's §2 (contract-level: disposition evidence is not prohibited implementation planning) and §6 (redundancy: records are not duplicatable prose) each gain one guard line; the workflow's Phase 3 gains the matching guard. The both-directions same-change-set sync obligation is stated in the workflow's L27 paragraph **and** in skill §5a (outside the shared block, one sentence each). Provenance-only defects are not duplicated into `surface_findings` or `open_question_findings`; independent coverage/Open-Question defects continue through their own fields.

### D7 — Supporting spec edits (**plan-added**)

- `docs/spec/spec.md`: new Goal 7 (scan obligation) so the five scenarios trace to a goal; the "Shared spec quality guidance is applied" Then enumeration gains buy/reuse-first records (heading unchanged); the Generated Spec Document `Proposed Surface` row names the record home and vacuity alternative and **points to the Phase 2 scan block for the fields** (no second definition outside the parity check); Shared Quality Criteria gains a "Buy/reuse-first scan records" row.
- `docs/spec/spec-quality.md`: new Goal 6; Quality Report gains the `reuse_first_findings` row immediately after `surface_findings`; the clean-result scenario's preconditions mention an adequate record or truthful vacuity statement (heading unchanged).
- Both machinery specs carry their own truthful vacuity statement in Proposed Surface — this revision changes authoring text and document metadata, no commodity I/O implementation. Touched specs meet the rule they describe.

### D8 — Matrix edits are append-only

Each matrix keeps its three-column table, its historical rows, **and its historical coverage-proof wording** — totals are not rewritten in place (that would create deletions under the `deletions = 0` check). Append: new rows, one dated `Delta audited (rpw#38, <date>)` header bullet, and a delta coverage bullet carrying the new totals (workflow spec: 17 → 22 scenarios; skill spec: 11 → 14). The skill matrix's historical 8-field report row is superseded by a new nine-field row, not rewritten. The six stale "Phase 6" citations in `spec.conformance.md` (L13, L18–19, L34–35, L39) get current Phase 7 anchors in the delta audit note — record-only, no row rewrites.

### D9 — Dogfood staging, landing semantics, and closeout reading

- **Landing semantics:** T5 records **pre-landing branch SHAs and content blobs** and stops — it cannot record landed SHAs before the landing it authorizes. The Backlog parent lands the coordinated change-set (possibly rebase-replaying commits, per the #37 precedent); T6 obtains the **actual landed revision** from the parent, verifies the landed content against T5's recorded blobs (revalidating anything integration changed), and T7 cites the verified landed revisions. T6's rpw-side commit and T7 start from the updated default branch after landing.
- **Dogfood:** the run happens in the keryxsolutions repo (its own worktree, base, commit) using the landed workflow; the spec and its index row land there per Phase 7. **No rpw-side index row for the dogfood spec** — *rejected* (one lane proposed an external-link row): minimalism, and OQ-2's designated reading is citation in #38's closeout matrix, not indexing. The progress doc records identity and immutable pointers at the authorized disclosure level; no private spec content is copied into rpw.
- **Closeout:** produce `docs/spec/buy-reuse-first-scan-gate.conformance.md` (newer commit-anchored style; `spec-conformance` discipline) covering Goals 1–5, S-001–S-016 (the S-016 row cites the dogfood evidence), every Proposed Surface element including each Changed-artifacts row, both-direction parity evidence, and the audited/unreconciled coverage proof. Then flip the gate spec frontmatter and the `docs/spec/README.md` L19 row from `draft` to **`active`** — on the directly comparable #37/#41 landing precedent (verified; the lanes' `implemented` was corrected against ground truth). Verify the spec blob before the status edit (the flip changes it); record the new status-only blob. Closure, push, and PR remain with the Backlog parent.

## Tasks (ordered)

Execution index:

| Task | Goal | Done when | Key files | Depends on | Size |
|---|---|---|---|---|---|
| T1 | Prechecks + inline-copy inventory + progress doc | Identity verified; every hit dispositioned; hook baseline green | `docs/progress/backlog-38-loop.md` (new) | `implementable` readiness verdict | S |
| T2 | Spec workflow scan + its spec + matrix | Workflow carries the gate; spec/matrix reconciled; validations pass | `Spec.md`, `spec.md`, `spec.conformance.md` | T1 | M |
| T3 | Skill check §5a + report field + its spec + matrix | Mirror block byte-identical; nine-field report; validations pass | `SKILL.md`, `spec-quality.md`, `spec-quality.conformance.md` | T2 | M |
| T4 | Reminder wording | SPEC QUALITY text names the check; suite + probe pass | `spec-quality-reminder.py` | T3 | S |
| T5 | Coordinated verification + landing gate | Walkthroughs behave; parity diff empty; dispositions landed; merge-ready handoff | progress doc | T2–T4 | M |
| T6 | Dogfood on keryx#97 | Indexed consumer spec, ≥1 adequate record, blob-bound clean review | consumer spec + index; progress doc | T1–T5 **landed**; designation cited | M |
| T7 | Closeout matrix + status flip | 16/16 distinct rows reconciled; S-016 cited; `draft → active`; handoff | gate conformance matrix (new), gate spec, README, progress doc | T6 | M |

### T1 — Prechecks, progress doc, and inline-copy inventory (first safe task: read-only probes plus one new file; no machinery edit)

**Files:** `docs/progress/backlog-38-loop.md` (new).
**Depends on:** the exact committed Spec + Plan tuple passing `spec-plan-readiness` with `implementable`.
**Scenarios:** S-012–S-015 (seam verification), S-013 (inventory + dispositions).

1. Prechecks, before any write — resolve the readiness-approved **contract commit** (the plan-bearing descendant of `dbf0b2d`), then verify identity against it:

   ```bash
   git status --porcelain                                 # expect clean (no staged, unstaged, or untracked paths)
   git branch --show-current                              # expect backlog/38-spec-buy-first-gate
   git rev-parse HEAD                                     # record as implementation_base_sha candidate
   git merge-base --is-ancestor dbf0b2d HEAD && echo ok   # ancestry from the spec/base commit
   git merge-base HEAD main                               # expect 1969113 (or record and explain)
   git hash-object docs/spec/buy-reuse-first-scan-gate.md docs/plans/buy-reuse-first-scan-gate.md
   # both blobs must match the readiness-approved contract commit's tracked blobs
   node --test .agents/hooks/spec-quality-reminder.test.mjs   # baseline green; a failure is a blocker to investigate, never a reason to edit the test
   ```

   Read the repo's contribution and validation rules from the trusted base (AGENTS.md) before writing anything.

2. Create `docs/progress/backlog-38-loop.md` per the `backlog-<NN>-loop.md` convention (identity bullets, authorization, contract identity: spec blob + plan blob + `implementation_base_sha`, task ledger). If the orchestrating Backlog run already created it, append — never replace. Record the OQ-1/OQ-2 designated resolutions, the D9 status-vocabulary ruling, and the worktree-isolation note.

3. Fresh tracked search for every inline copy and any fixed-field report consumer (both orderings of the redundancy/ambiguity pairing):

   ```bash
   git grep -nI -e 'spec-quality' -e 'SPEC QUALITY' -- .
   git grep -nIE '(contract_level|scenario|surface|redundancy|ambiguity|open_question)_findings' -- .
   git grep -nIiE 'redundan.{0,60}ambigu|ambigu.{0,60}redundan|surface-to-scenario|identifiable.{0,60}focused' -- .
   git grep -nE '^### .*S-[0-9]{3}' -- docs/spec/spec.md docs/spec/spec-quality.md   # expect no matches (IDs free)
   ```

4. Disposition **by path and anchor** (not whole-file), recorded in the progress doc (path, anchor, quote, decision, reason). Historical rows and dated records take precedence over the edited-file rule; within an edited file, only the actually-changed anchors are "updated". Known results to record explicitly:
   - updated by T2/T3/T4: `Spec.md:27` inline enumeration; `SKILL.md` §5a/Output/Template; the hook rule text; the two machinery specs' surfaces; the matrices' appended rows;
   - unchanged — point-in-time: historical matrix rows (incl. the 8-field report row), dated plans and progress docs;
   - unchanged — not enumerations: `Spec.md` frontmatter description; `skills/README.md:105`; `global.md:42`; `spec-quality-reminder.md`;
   - unchanged — decided dispositions: `Test.md:23,39` (testability, not authoring); `Loop.md:52`; `spec-plan-readiness/SKILL.md:34,52`;
   - any other **live** enumeration → route the edit back to the owning task (T2/T3/T4) if the file is inside the authorized boundary; otherwise record a grounded exclusion or **stop before landing** and report the contradiction — never leave silent drift, never edit outside the boundary from T5.

**Risk/rollback:** documentation-only; revert the commit. Stop on identity mismatch, unrelated dirtiness, or a report consumer that cannot tolerate an added field.
**Success:** lineage and both blobs verified against the contract commit; hook baseline green; every hit has exactly one anchored disposition with reason; S-NNN IDs confirmed free; `git status --porcelain` shows only the new progress doc.

### T2 — Spec workflow scan step, its spec, and its matrix (one commit)

**Files:** `.agents/workflows/Spec.md`, `docs/spec/spec.md`, `docs/spec/spec.conformance.md`.
**Depends on:** T1.
**Scenarios:** S-001–S-008, S-012 (workflow side), S-013 (origin), S-014.

1. Reverify the spec blob (conventions).
2. `.agents/workflows/Spec.md`:
   - **L27 (Core Principles inline enumeration):** name the buy/reuse-first scan alongside the existing checks, locating it in Phase 2 (drafting) and Phase 4 (completeness); preserve the canonical-skill pointer and the self-contained guarantee; state the both-directions same-change-set sync obligation.
   - **L72 (Spec File Format → Proposed Surface):** name the record home and the vacuity alternative, and point to the Phase 2 scan block for the fields — no second field definition outside the parity-checked block.
   - **Phase 2:** append the `#### Buy/reuse-first scan (mandatory)` block (the D3 shared block, five one-line paragraphs) **after the last Phase 2 item**; item 6 (L101) gains "run the buy/reuse-first scan (below) before finalizing this section."
   - **Phase 4 checklist (L119–125):** append the blocking item — every qualifying surface carries an adequate record or the scope carries exactly one true vacuity statement, per the predicate; a genuine `undecided` satisfying the Open-Question contract passes.
   - **Phase 6:** one sentence — substantive fold-back changes recheck the affected records before writing.
   - **Phase 7 (L142–147):** one sentence — a passing record check on the **final draft** is a write precondition; a prior pass is invalidated when scope, candidates, disposition, rationale, absence evidence, or a linked Open Question changes; an unresolved defect prevents both the write and the index row; oracle unavailability does not waive the inline check.
   - **Phase 3 guard:** redundancy cleanup does not remove required records as apparent duplication (ties to `**Not drift.**`).
3. `docs/spec/spec.md`: Goal 7; scenarios S-001–S-005 per D5, appended after the last existing scenario; extend the shared-guidance Then (heading unchanged); Generated Spec Document `Proposed Surface` row + Shared Quality Criteria row per D7; own vacuity statement per D7.
4. `docs/spec/spec.conformance.md`: append rows for Goal 7, S-001–S-005, and the two surface changes, citing settled headings/line ranges in the staged tree (a commit cannot cite its own SHA — the T5/T7 records carry SHAs); dated delta bullet **including current Phase 7 anchors for the six stale "Phase 6" citations**; delta coverage bullet with the 17 → 22 total (historical proof wording untouched).
5. Validate, then commit the three files as one revertible commit:

   ```bash
   grep -nE '^### Phase [1-7]:' .agents/workflows/Spec.md        # exactly 7, unchanged numbers
   grep -nE '^### Scenario S-00[1-5]:' docs/spec/spec.md          # 5 unique new IDs
   git diff HEAD -U0 -- docs/spec/spec.md | grep '^-### '         # no output (no heading removed/renamed)
   git diff HEAD --numstat -- docs/spec/spec.conformance.md       # deletions = 0
   git diff --check
   ```

   Read the changed markdown end-to-end; walk S-001–S-008 against the scan block and the Phase 4/6/7 sentences, mutating examples mentally — including removing the Open Question behind an `undecided` record — to confirm each defect class blocks completion.

**Risk/rollback:** overbroad trigger, bypass-after-oracle-review, or records stripped as redundancy. Revert the commit; until T3 lands, the workflow/skill pair is intentionally mid-mirror — the change-set lands together (conventions).
**Success:** validations pass; all D4 cases are expressible without a new top-level section; every S-008 defect class blocks both writes, including post-Phase-4 mutations.

### T3 — spec-quality check, report field, its spec, and its matrix (one commit)

**Files:** `.agents/skills/spec-quality/SKILL.md`, `docs/spec/spec-quality.md`, `docs/spec/spec-quality.conformance.md`.
**Depends on:** T2.
**Scenarios:** S-001–S-007 (predicate parity), S-009–S-012, S-015.

1. Reverify the spec blob; re-read T2's scan block against D4.
2. `SKILL.md`: insert `### 5a. Check buy/reuse-first scan records` after §5 with the D3 block **copied byte-identical** (five one-line paragraphs). Then the check-specific content:
   - **Defect catalog** routed to `reuse_first_findings`, each naming the capability or vacuous scope and the specific inadequacy: a qualifying surface with no record; a false, missing, or duplicate vacuity statement; **named candidates with no disposition (an Open Question does not substitute)**; `undecided` without its numbered recommended Open Question; an empty `candidates` list without `absence_search`; a hand-build without recorded justification; candidates that are not real and locatable; a `reuse` disposition naming a provider absent from the record's `candidates`; a record for a capability the spec does not need; a missing candidate-specific rejection reason; an unaddressed material rationale dimension; and the catch-all — any other failure of the `**Adequacy.**` predicate, naming the failed clause. The S-007 `**Revisions.**` predicate exempts touched legacy records from the empty-candidates and absent-history defects.
   - **Revision scope:** exemptions apply only when supplied review context establishes the revision scope (baseline, diff, or explicit supportable change description); otherwise the complete document is reviewed to the full standard (S-011 honesty); section-only input is not read as evidence of missing whole-document records.
   - **Pre-gate honesty (S-011):** an unrevised pre-gate spec is reported honestly; acting on findings is the owner's decision.
   - **D6 guards:** one guard line in §2 (disposition evidence is not prohibited implementation planning) and one in §6 (records are not redundant prose); one both-directions sync sentence in §5a, outside the shared block.
   - Provenance-only defects are not duplicated into `surface_findings`/`open_question_findings`.
3. `SKILL.md` Output format + Template: `reuse_first_findings` immediately after `surface_findings`; clean value `[]`; §9 verdict text untouched; frontmatter untouched. Extend Drafting guidance (L184–192): drafting mode runs the scan when drafting Proposed Surface. A source request remains valid pre-draft input — records are judged once a draft exists.
4. `docs/spec/spec-quality.md`: Goal 6; scenarios S-001–S-003 per D5; `reuse_first_findings` row after `surface_findings`; clean-result precondition clarification (heading unchanged); own vacuity statement.
5. `docs/spec/spec-quality.conformance.md`: append rows (Goal 6, S-001–S-003, new field; a nine-field row superseding — not rewriting — the historical 8-field row); dated delta bullet; delta coverage bullet with the 11 → 14 total.
6. Validate, then commit the three files as one revertible commit:

   ```bash
   block() { sed -n '/^\*\*Trigger\.\*\*/,/^\*\*Not drift\.\*\*/p' "$1"; }
   for f in .agents/workflows/Spec.md .agents/skills/spec-quality/SKILL.md; do
     block "$f" | grep -cE '^\*\*(Trigger|Record|Adequacy|Revisions|Not drift)\.\*\*'   # 5, in order
   done
   diff <(block .agents/workflows/Spec.md) <(block .agents/skills/spec-quality/SKILL.md)  # no output
   grep -nE '^### [0-9]+[a-z]?\.' .agents/skills/spec-quality/SKILL.md    # 1–9 intact, 5a exactly once
   grep -nE '^### Scenario S-00[1-3]:' docs/spec/spec-quality.md          # 3 unique new IDs
   git diff HEAD -U0 -- docs/spec/spec-quality.md | grep '^-### '         # no output
   git diff HEAD --numstat -- docs/spec/spec-quality.conformance.md       # deletions = 0
   git diff --check
   ```

   Confirm the field order in both report forms: `input_error` → `contract_level_findings` → `scenario_findings` → `surface_findings` → `reuse_first_findings` → `redundancy_findings` → `ambiguity_findings` → `open_question_findings` → `verdict`.

**Risk/rollback:** divergent predicates or an incomplete report update. Fix both copies in one commit; revert in isolation only before coordinated landing.
**Success:** label count 5-on-5 in order; mirror diff empty; §1–§9 numbers intact; nine fields in the specified order in both forms; verdict semantics unchanged.

### T4 — SPEC QUALITY reminder wording (one commit)

**Files:** `.agents/hooks/spec-quality-reminder.py`.
**Depends on:** T3.
**Scenarios:** S-013 (hook disposition).

1. Reverify the spec blob.
2. In the SPEC QUALITY rule string (L32–35), insert `buy/reuse-first scan records` into the prose enumeration immediately after "goal- and surface-to-scenario coverage". Touch nothing else: no regexes, matchers, control flow, other rules, aggregation, or output envelope. Do not run the installer; do not edit the test (**plan-added** probe below covers the wording; the spec lists no test change).
3. Probe (**plan-added**) — verify the producer's exit status and the emitted envelope, not just a line count:

   ```bash
   out=$(printf '%s' '{"hook_event_name":"PostToolUse","tool_input":{"path":"docs/spec/x.md"}}' \
     | python3 .agents/hooks/spec-quality-reminder.py); echo "exit=$?"   # exit=0
   printf '%s' "$out" | python3 -c '
   import json,sys
   d=json.load(sys.stdin); txt=json.dumps(d)
   print("valid_json: ok"); print("spec_quality_reminders:", txt.count("SPEC QUALITY:"))
   print("phrase_hits:", txt.count("buy/reuse-first scan records"))'
   # expect spec_quality_reminders: 1 (deduplicated) and phrase_hits: 1
   node --test .agents/hooks/spec-quality-reminder.test.mjs
   git diff -- .agents/hooks/spec-quality-reminder.py              # rule string only
   ```

   (If the envelope's shape differs, adapt the parse to the hook's actual output — the assertions are: exit 0, valid JSON, exactly one SPEC QUALITY reminder, the phrase present.)

**Risk/rollback:** a broken string literal would disable the reminder — the suite and probe catch it; revert the commit. Worktree isolation (conventions) keeps live runtimes on the landed wording until the change-set merges.
**Success:** suite green; probe asserts exit 0, one reminder, phrase present; diff touches only the rule string.

### T5 — Coordinated verification, final dispositions, and landing gate (one commit; explicit stop-and-handoff)

**Files:** `docs/progress/backlog-38-loop.md`.
**Depends on:** T2, T3, T4.
**Scenarios:** S-001–S-015 (verification).

1. Re-run T1's inventory searches; disposition new hits by path+anchor per the T1 rules; route actionable hits in authorized files back to the owning task and revalidate. The ID search now expects exactly the five workflow and three skill IDs (`grep -cE '^### Scenario S-00' docs/spec/spec.md` → 5; `… spec-quality.md` → 3).
2. Re-run the T3 mirror-block diff and label counts; re-compare T2/T3 against every D4 row in both directions.
3. **Plan-added** controlled-draft walkthroughs (scratch drafts outside the repo; a fresh reviewer session reads the worktree's `SKILL.md` by absolute path — installed copies may be stale). Start from one known-good baseline draft (clean records for a reuse, a justified hand-build, a documented absence, and an `undecided` + Open Question), then apply narrow variants and record each full outcome:

   | Variant | Mutation from baseline | Expected |
   |---|---|---|
   | A1…A8 | individually remove each S-009 defect: drop a record (make the surface an *implied* one for the S-004 case), remove the vacuity statement, falsify it, drop a disposition (leaving its Open Question), drop an `undecided`'s Open Question, empty the candidate list without `absence_search`, strip hand-build justification, name an unlocatable candidate | the corresponding surface-specific `reuse_first_findings` entry (not just `needs_revision`); record each individually — combined drafts can mask defects |
   | B | vacuous scope, no statement | one finding; `needs_revision` |
   | E | true vacuity statement only | `reuse_first_findings: []`; `ready` |
   | F | duplicate vacuity statements | one finding (duplicate/contradicted); `needs_revision` |
   | C | baseline + one unrelated blocker (e.g. an ambiguity finding) | `reuse_first_findings: []`; `needs_revision` from the other field |
   | D | an unmodified pre-gate spec (e.g. `docs/spec/chat-mining.md`) | non-empty reuse findings (honest reporting); file unchanged |
   | R | revision pair: before/after with an added surface, a materially changed one, a touched legacy hand-build with unknown original rationale, and an untouched surface | added/changed get full records; touched passes on the actual-disposition predicate; untouched unflagged — reviewed with and without a supplied change description (scope rule) |

4. Walk S-001–S-008 against `Spec.md`; record the quoted instruction satisfying each, including the removed-Open-Question case at the Phase 7 boundary.
5. Run the updated skill over both edited machinery specs: expect findings for inherited un-ID'd headings (no-retrofit constraint — record as historical exceptions, do not repair); `reuse_first_findings` must be empty.
6. **S-011 filter walk:** read `Test.md:35–43`, `Loop.md:46–56`, and `spec-plan-readiness/SKILL.md:30–42` against an isolated reuse finding on a pre-gate spec; record the textual conclusion that no downstream blocker filter admits it (the byte-identity diff proves non-edit; this reading proves non-effect).
7. Record **pre-landing branch SHAs and content blobs** for T2–T4 (these are not landed revisions — the parent may rebase-replay), all validation results, the changed-path boundary, and hand off as merge-ready. `git diff --name-status "$implementation_base_sha"` must show only the planned paths plus the progress doc; `git diff --exit-code "$implementation_base_sha" -- .agents/workflows/Test.md .agents/workflows/Loop.md .agents/skills/spec-plan-readiness/SKILL.md .agents/rules/global.md .agents/skills/README.md`. This task adds no issue-closing keyword and stops here — landing belongs to the Backlog parent.

**Risk/rollback:** a failed walkthrough means T2/T3 text is unclear — fix both copies in one commit and repeat. Any routed T1-rule edit reverts with its owning task.
**Success:** every variant matches its expected outcome; parity diff empty; dispositions verified as actually landed in the candidate tree; downstream artifacts byte-unchanged; the change-set is merge-ready as one unit.

### T6 — Dogfood the landed gate on keryxsolutions#97 (after T1–T5 land)

**Files:** in the verified keryxsolutions repository: `docs/spec/<audio-acquisition-feature-name>.md` + `docs/spec/README.md` (actual path chosen by the run's Phase 7). In rpw: `docs/progress/backlog-38-loop.md`.
**Depends on:** T1–T5 **landed** (the Backlog parent supplies the actual landed revision); the OQ-1 designation (orchestrator, Backlog run 2026-12-26) cited in the progress doc; the keryx#97 run authorized and ready.
**Scenarios:** S-016 (mandatory); S-010's successful branch (mandatory); S-001/S-008 only as incidental evidence if the real run actually selects a provider or exhibits a rejected write.

1. Obtain the landed revision from the Backlog parent; verify the landed content against T5's recorded blobs (revalidate anything integration changed); verify the consumer's effective `Spec.md`/`SKILL.md` (resolve symlinks) contain the D3 block and the nine-field report — adoption is not inferred from a commit's existence. Branch T6's rpw-side work from the updated default branch.
2. Verify the consumer repo and issue identity (keryxsolutions#97), its clean tree and base; read the consumer's trusted contribution rules before writing. Keep repo identities explicitly labeled; run cross-repo commands sequentially with per-repo attribution.
3. Run the ordinary Spec workflow for the real subject — the real scope decides capabilities, candidates, dispositions; no invented providers or manufactured searches. Require at least one genuine non-vacuous qualifying record; check it against D4 including implied capabilities. Complete Phase 7 (write + index) in the consumer repo. A clarification or confirmation timeout leaves the run pending with no writes.
4. Run the landed skill on the **persisted, committed** spec; require an **observed** `reuse_first_findings: []` and — **plan-added**, stricter than S-016's letter — `verdict: ready` (resolve and rerun otherwise). Bind the review to the bytes: the reviewed file's `git hash-object` must equal the committed blob; rerun the review if they differ. No duplicate spec or index row in rpw (D9).
5. Record in the rpw progress doc, at the authorized disclosure level (identity and immutable pointers, no private spec content): consumer repo/issue, spec path, commit/blob, index evidence, effective landed machinery revision, the non-vacuous record checked, review identity + result. Two separate revertible commits (consumer repo; rpw progress).

   ```bash
   git -C "$CONSUMER_ROOT" status --porcelain          # labeled: consumer
   git -C "$CONSUMER_ROOT" rev-parse HEAD              # labeled: consumer
   git -C "$CONSUMER_ROOT" hash-object "$DOGFOOD_SPEC"
   git -C "$CONSUMER_ROOT" grep -nF '97' -- docs/spec/README.md   # then read the row: correct link, issue, status
   git -C "$RPW_ROOT" hash-object docs/spec/buy-reuse-first-scan-gate.md
   ```

6. **Resume rule** (**plan-added**): on any interrupted cross-repo state — no consumer artifact → ordinary run; a verified artifact from this invocation (matching recorded identity/lineage) → finish only the missing index or evidence step, rerunning the review if spec bytes changed; a conflicting or unattributable artifact → stop for reconciliation. Never revert a legitimate consumer spec merely because rpw evidence recording failed.

**Risk/rollback:** stale installed machinery, scheduling collapse, or a vacuous scope invalidates the evidence — record T6 pending/blocked and leave rpw#38 open; never substitute a toy spec. Each repo reverts its own commit.
**Success:** a locatable, indexed consumer spec with ≥1 adequate record and a blob-bound, recorded clean review; rpw#38 still open.

### T7 — Closeout matrix and status transition (one commit)

**Files:** `docs/spec/buy-reuse-first-scan-gate.conformance.md` (new), `docs/spec/buy-reuse-first-scan-gate.md` (status line only), `docs/spec/README.md` (L19 row status only), `docs/progress/backlog-38-loop.md`.
**Depends on:** T6 evidence independently reverified; starts from the updated default branch.
**Scenarios:** S-001–S-016 (complete coverage proof), especially S-016.

1. Verify the **original** spec blob before any edit (the status flip changes it; the matrix cites the original contract blob).
2. Produce the matrix in the `stale-artifact-counts.conformance.md` style: identity block (spec + plan blobs, `implementation_base_sha`, **verified landed** machinery commits, dogfood references, audit date/method); Goals 1–5; S-001–S-016 — the S-016 row cites the verified consumer spec, its index evidence, and the exact successful review; every Proposed Surface element including each Changed-artifacts row; both-direction parity evidence; the complete S-013 disposition table; OQ resolutions; explicit non-goal boundaries. Coverage proof: full `audited` set; `unreconciled: []` only after actual reconciliation.
3. **The status flip is gated on the entire completed audit, not only S-016:** any unreconciled goal, scenario, or surface item without an explicit authorized waiver blocks promotion — and missing S-016 evidence is not waivable under this spec. If blocked: stop, do not flip, record why. No matrix for the dogfood spec itself (OQ-2).
4. Stage the intended files, then validate the **staged** state before committing; extract distinct primary scenario-row IDs (an occurrence count is not coverage):

   ```bash
   grep -oE '^\| *S-0(0[1-9]|1[0-6])' docs/spec/buy-reuse-first-scan-gate.conformance.md | sort -u | wc -l   # exactly 16
   git diff --cached --check
   git diff --cached -- docs/spec/buy-reuse-first-scan-gate.md docs/spec/README.md   # status cells only
   node --test .agents/hooks/spec-quality-reminder.test.mjs
   ```

   Read each scenario row individually — exactly one primary reconciliation per ID, each with resolvable evidence.
5. Flip frontmatter and the index row `draft` → `active` (D9); record the new status-only blob. Commit; hand the closeout package to the Backlog parent — issue closure, push, and PR are separately authorized.

**Risk/rollback:** premature promotion or an unresolvable cross-repo citation misstates coverage — withhold or revert the commit; machinery and dogfood commits are unaffected.
**Success:** 16 distinct scenario rows reconciled with evidence; S-016 cites the verified run; spec and index agree on `active`; only then is rpw#38 eligible for parent-managed closure.

## Task → scenario map

All IDs refer to `docs/spec/buy-reuse-first-scan-gate.md` (machinery-spec locals are labeled by file in D5). "Supporting" = verification-layer coverage, not primary implementation.

| Task | Scenarios | Responsibility |
|---|---|---|
| T1 | S-012–S-015 | Identity, seams, inventory, dispositions, baselines |
| T2 | S-001–S-008, S-012, S-013, S-014 | Authoring obligation, format contract, blocking gate, workflow-side parity |
| T3 | S-001–S-007, S-009–S-012, S-015 | Canonical predicate, report field, verdict, legacy honesty |
| T4 | S-013 | Reminder enumeration |
| T5 | S-001–S-015 (verification) | Walkthroughs, parity, dispositions, landing gate |
| T6 | S-016 (mandatory); S-010 successful branch (mandatory); S-001, S-008 (incidental, only if actually exhibited) | Real post-landing run and recorded clean review |
| T7 | S-001–S-016 (full audit; primary for the coverage proof, supporting for implementation) | Conformance audit, dogfood citation, status transition |

## Scenario → validation map

Layer convention: manual contract read-through is the lowest faithful layer for markdown instructions; controlled scratch drafts exercise the decisions without inventing a scanner (**plan-added**, recorded in the progress doc); the hook uses its existing process-level suite plus a wording probe; only S-016 uses a real cross-repo run.

| Scenario | Tasks | Layer | Decisive validation |
|---|---|---|---|
| S-001 | T2, T3, T5 (+T6 incidental) | Contract + variants A/C + real run | Provider-backed record names every candidate, the chosen provider (from the record's list), choice + rejection rationale across material dimensions |
| S-002 | T2, T3, T5 | Contract + variants A/C | Hand-build justified with recorded rejections; measured decrease carries its comparison; other reasons need no benchmark |
| S-003 | T2, T3, T5 | Contract + variants A/C | Empty candidates only with `absence_search`; nonempty rejected list carries the establishing search in `rationale`; resolves to justified hand-build; rejected candidates not erased |
| S-004 | T2, T3, T5 | Contract (`**Trigger.**`) + variant A (implied-surface case) | Implied capability recorded; delegating glue exempt; self-implementing script in; uncertain ⇒ record |
| S-005 | T2, T3, T5 | Contract + variants B/E/F | Exactly one truthful vacuity statement passes (E); missing (B), duplicate (F), or false (A) fail |
| S-006 | T2, T3, T5 | Contract + baseline/variant | `undecided` + named candidates + numbered recommended Open Question; Open Question never substitutes for the disposition |
| S-007 | T2, T3, T5 | Revision walkthrough (variant R) | Full records for new/changed; touched pass on the actual-disposition predicate; no backfill; scope rule with and without supplied context |
| S-008 | T2, T5 (+T6 incidental) | Workflow control-flow audit | Every defect class blocks write + index; Phase 6/7 changes retrigger or invalidate; removed-Open-Question case; oracle absence no bypass |
| S-009 | T3, T5 | Variants A1…A8 | Each catalog defect yields its named `reuse_first_findings` entry + `needs_revision`, individually |
| S-010 | T3, T5, T6 | Variants E/C + real run | Clean and true-vacuous: empty field, `ready` (E); unrelated blocker: empty field, `needs_revision` (C); the dogfood review's empty field is S-016's evidence |
| S-011 | T3, T5 | Variant D + filter walk + boundary diff | Pre-gate spec reported honestly; Test/Loop/readiness byte-unchanged and textually admit no new blocker |
| S-012 | T2, T3, T5 | Mirror diff | Complete five-paragraph blocks byte-identical both directions; sync obligation stated in both files |
| S-013 | T1, T4, T5 | Inventory + hook entrypoint | Every anchored hit dispositioned; rule text names the check; suite + probe green |
| S-014 | T2, T5 | Doc integration | Five fresh IDs, surface updates, appended matrix rows + delta bullets, same commit as the workflow edit |
| S-015 | T3, T5 | Doc integration | Three fresh IDs, nine-field report, appended matrix rows, same commit as the skill edit |
| S-016 | T6, T7 | End-to-end + evidence readback | Landed machinery precedes the run; indexed consumer spec; ≥1 adequate record; blob-bound clean review; matrix cites it before any status change |

## Risks / rollback

| Risk | Mitigation / recovery |
|---|---|
| Workflow/skill drift | Byte-identical D3 block (one-line paragraphs) + label-count and diff checks at T3/T5; land T2–T5 as one unit; revert the coordinated change-set, never one side |
| Fixed-field report consumer | T1 search for `_findings` consumers; stop and report an incompatible consumer rather than widening scope |
| Partial landing / partial live activation | T2–T5 not independently releasable; implementing worktree isolated from consuming runtimes' symlinks; the parent lands one merge |
| Landing rebase-replay invalidates SHAs | T5 records branch SHAs + content blobs; T6 verifies landed content against the blobs; T7 cites verified landed revisions |
| False vacuity / manufactured records | Predicate + variant walkthroughs (A/E/F, R); T6 requires a real subject — a toy substitute is prohibited |
| Historical matrix drift | Append-only D8 (delta bullets, no in-place rewrites); supersede-not-rewrite; stale citations get current anchors in the delta note only |
| Dogfood delay / invalid evidence / partial cross-repo state | Machinery landing stands; T6 resume rule; rpw#38 stays open and `draft` |
| Post-dogfood rollback | Revert rpw commits only; never delete/rewrite the consumer's legitimate spec |
| Premature closure | No close keyword anywhere before T7; T7's flip gated on the entire audit and hands off, never closes |

## Non-goals

- No scanner, candidate-lookup automation, dependency analysis, new hook, test harness, installer change, or runtime-registration change.
- No edits to `Test.md`, `Loop.md`, `spec-plan-readiness`, their blocker filters, or their specs.
- No changes to `spec-conformance`, `document`, `test-quality`, unrelated skills, or global rules.
- No new generated-spec top-level section; no retrofit, renumbering, or renaming of existing scenario headings or matrix rows; no historical-matrix rewrite (delta bullets only).
- No retroactive audit campaign over untouched specs; no plan-time discovery extension.
- No implementation of keryxsolutions#97; no duplicate dogfood spec, matrix, or index row in rpw; no private consumer content copied into this repo.
- No dependence on the unratified keryxsolutions#107 wording.
- No issue-state change, push, PR, or closing keyword from the implementing run; closure belongs to the Backlog parent after T7.

## Open Questions

None blocking. Both spec Open Questions carry the orchestrator's designated resolutions (Background); plan-level choices are settled in D1–D9.

## References

- Spec: `docs/spec/buy-reuse-first-scan-gate.md` @ blob `ef5e7acd31184d8dccd644def2a42d43788cfa17` (commit `dbf0b2d`).
- Issue: moonray/repoprompt-workflows#38 (read-only).
- Motivating source: keryxsolutions#107 (D2 rescope proposal + commodity-surface audit record, 2026-12-26) — cited at disclosure level only.
- Dogfood subject: keryxsolutions#97 (audio acquisition).
- Prior-art plans: `docs/plans/track-work-triage.md`, `docs/plans/dryrun-uninstall-safety.md`, `docs/plans/stale-artifact-counts.md`.
- Planning provenance: three-lane context_builder export + three-lane critique round (2026-12-27), reconciled in Design; export superseded after the fidelity check.

**First safe task:** T1 — Prechecks, progress doc, and inline-copy inventory (read-only probes plus one new progress file; no machinery edit), strictly after the Spec + Plan tuple passes `spec-plan-readiness` with an `implementable` verdict.
