# Conformance — Runtime Support Tiers (rpw#39)

Spec: [runtime-support-tiers.md](runtime-support-tiers.md) (blob 80b6b779, committed d582249, unchanged through implementation).
Plan: [../plans/runtime-support-tiers.md](../plans/runtime-support-tiers.md) (blob 33dd3be9, committed e7a311b).
Implementation: commit 1b75180 on `backlog/39-runtime-support-tiers` (insertion-only; base d5ab7a3).
Audit: 2026-12-24, Loop epoch e1 (orchestrated). All evidence read from the worktree whose tracked content is HEAD 1b75180 (this matrix was an uncommitted draft at audit time, oracle-reviewed before commit).

## Matrix

| Section | Item | Status | Evidence | Note |
|---|---|---|---|---|
| Scenarios | S-001 tier designation in the existing table | Conformed | README.md:209 — the `Support tier` row (first-class, first-class, best-effort, best-effort, —, —) as the first body row under the separator at README.md:208 | Exact-row grep count 1; existing header and artifact rows byte-unchanged (insertion-only hunk in the --unified=0 patch) |
| Scenarios | S-002 first-class semantics | Conformed | README.md:217 — full hook wiring (gates and reminders) stays guaranteed and tested; hook changes are verified on Claude Code and Codex before landing; Codex's standing reflects its role in oracle/spec/planning/verification work, where the spec and review gates matter most; links to `.agents/hooks/README.md` for per-runtime wiring facts | Wording guard held — no claim of identical per-runtime behavior; does not contradict hooks README § #2 (Codex `--attest-vetted` attestation path) |
| Scenarios | S-003 best-effort semantics | Conformed | README.md:218 — existing shims (the opencode plugin package and the generated pi `AGENTS.md`) stay shipped and are not knowingly broken; no new parity work is owed; their state never blocks or gates a change or release — fixes there are best-effort, not owed work; rationale clause verbatim (uniform four-runtime hook parity multiplies every hook change across wirings that see near-zero use) | All four commitments present; #39 rationale included |
| Scenarios | S-004 tiers are expectations, not removal | Conformed | README.md:216 framing — "Tiers are support expectations, not removal (owner-ratified in #39)"; README.md:219 — "these are expectations, not removal: tiers express differentiated support in a public repo where consumers install different subsets of the machinery; no runtime is dropped or deprecated" | Framing sentence and bullet both present |
| Scenarios | S-005 portable floor | Conformed | README.md:220 — skills and rules remain runtime-agnostic markdown — the cross-runtime contract — with no backend-specific behavior, regardless of tier | |
| Scenarios | S-006 installer expectations | Conformed | README.md:221 — installer behavior is unchanged: each runtime keeps receiving everything it receives today, and nothing is withheld or gated by support tier; tiers set verification and support expectations only | Scope proofs below confirm no installer change |
| Scenarios | S-007 hooks README verification note | Conformed | .agents/hooks/README.md:36-38 — `### Runtime support tiers (#39)` subsection: hook changes verified on Claude Code and Codex only, before landing; opencode and pi best-effort; tiers defined in the root README (link `../../README.md#reference`); consistency clause names opencode's `session.idle` non-blocking Stop (documented above, § #2) and pi hooks not yet supported (root README compatibility table) | Heading count 1; awk table-row count 0 — no second matrix; no contradiction of the #2/#49 subsections |
| Scenarios | S-008 untiered columns explained | Conformed | README.md:222 — the policy covers the four driven runtimes; the `—` cells in the Support tier row are untiered: agy consumes only the portable skills surface, and RPCE is the host that drives the backends, not a driven runtime; the untiered cells themselves at README.md:209 | Explains the dashes the tier row introduces |
| Proposed Surface | README.md — Runtime compatibility table + tier-definitions block | Conformed | README.md:209 (tier row) and README.md:216-223 (**Support tiers** block between the table and **Standards** at README.md:224, blank-line separated) | Exactly two insertion hunks in the --unified=0 patch vs d5ab7a3; numstat 9 insertions 0 deletions; `git diff --check` silent |
| Proposed Surface | .agents/hooks/README.md — best-effort note | Conformed | .agents/hooks/README.md:36-39 — subsection inserted immediately before `## Scope: repo-scoped vs global` (now at .agents/hooks/README.md:40) | One insertion hunk; numstat 4 insertions 0 deletions; `git diff --check` silent |
| Proposed Surface | docs/spec/runtime-support-tiers.md — the contract | Conformed | Blob 80b6b779 at d582249; `git diff --exit-code e7a311b -- docs/spec/runtime-support-tiers.md` clean — untouched during implementation | |
| Proposed Surface | docs/spec/README.md — spec-index row | Conformed | Row landed by the Backlog layer in the closing commit ("Runtime support tiers: land spec-index row + conformance refresh (Fixes #39)", 2026-12-24): `[Runtime Support Tiers](runtime-support-tiers.md)` linked to #39, status `active`, placed after the opencode/pi row; `grep -nF 'runtime-support-tiers.md' docs/spec/README.md` now matches. Audit-time absence (grep exit 1 at 1b75180) recorded in the Loop progress doc | Landing-layer-owned per plan Task 3 authority boundary; completed by the landing layer under authorization revision 1; see the landing record below |
| Proposed Surface | docs/spec/runtime-support-tiers.conformance.md — closeout matrix | Conformed | This document, produced by the implementation-audit closeout per repo policy | |
| Constraints | Owner-ratified decision, not open to re-litigation | Conformed | README.md:216 — "(owner-ratified in #39)" | The docs state the decision; nothing re-litigates it |
| Constraints | Codex's first-class standing reflects its oracle/spec/planning/verification role | Conformed | README.md:217 — compound verbatim | |
| Constraints | Policy covers the four driven runtimes; agy and RPCE untiered | Conformed | README.md:209 (untiered `—` cells) and README.md:222 | |
| Non-Goals | Doc-only scope: no installer/hook/script/shim/generated changes, no removal or deprecation of opencode/pi support or their shims, no second matrix, no #37 count corrections, no new parity work, no release gates or CI | Conformed | `git diff --exit-code d5ab7a3 -- . ':(exclude)README.md' ':(exclude).agents/hooks/README.md' ':(exclude)docs/'` clean and `git diff --exit-code d5ab7a3 -- scripts/ .codex/ .opencode/ '.agents/hooks/*.py'` clean — observed against the tracked tree at HEAD 1b75180 before the matrix commit; re-verified after the matrix commit in the plan's Task 3 validation suite with the observed result recorded in the Loop progress doc (docs/progress/runtime-support-tiers-loop.md); no removal or deprecation — shims stay shipped (README.md:218) and no runtime is dropped or deprecated (README.md:219); awk table-row count 0 in the hooks note | Insertion-only edits at the three named anchors; no other file touched |

## audited

- Scenarios: S-001, S-002, S-003, S-004, S-005, S-006, S-007, S-008 — all eight checked.
- Proposed Surface: all four rows — README.md (Runtime compatibility table, Reference section); .agents/hooks/README.md note; docs/spec/runtime-support-tiers.md and its index row in docs/spec/README.md; docs/spec/runtime-support-tiers.conformance.md.
- Constraints: all three stated constraints checked.
- Non-Goals: doc-only scope proof checked (installer, hooks, plugin package, generated files, scripts, removal/deprecation, second-matrix, count corrections, parity work, release gates/CI all untouched).

## unreconciled

None. The single audit-time item (docs/spec/README.md index row, Not-built at 1b75180) was
landing-layer-owned and is Conformed in the closing commit — see the landing record below.

## Landing record (Backlog layer, authorization revision 1)

- Landing A: merge `0c769a2` ("Runtime support tiers: mark CC+Codex first-class, opencode/pi
  best-effort (Refs #39)") on local+origin main, pushed 2026-12-24 — branch content landed
  with no conflicts (main sat at the branch base d5ab7a3).
- Landing-layer revalidation on landed main @ `0c769a2`: exact-row grep count 1; block phrase
  checks pass; hooks-note heading count 1; path:line evidence re-checked (README line numbers
  unchanged by the merge — the landed tree equals the audited branch content).
- Closing commit ("Runtime support tiers: land spec-index row + conformance refresh
  (Fixes #39)", 2026-12-24): spec-index row landed (linked to #39, status `active`);
  spec frontmatter `status: draft` → `active` (repo convention, cf. client-archive-sync);
  this matrix entry refreshed with landing evidence; conformance state → passed.
- Landing order note: #39 landed first (fewest recorded overlaps vs the concurrent #37
  branch, per the serial rebase-merge tie-break); the #37 branch rebases onto the updated
  default at its own landing, with combined-result revalidation owned by #37's plan.
