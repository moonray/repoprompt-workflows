# Plan: runtime-support-tiers (rpw#39)

Base: `d5ab7a3` · Branch: `backlog/39-runtime-support-tiers` (spec committed `d582249`, blob `80b6b7799457ce207c1a6caf7e8849c2fb7e0626`) · Spec: `docs/spec/runtime-support-tiers.md`.

**Goal:** land the owner-ratified runtime support policy as documentation — Claude Code and Codex `first-class`, opencode and pi `best-effort` — in the existing README compatibility matrix, a tier-definitions block in the same section, and a hooks-README verification note. No installer, hook, script, shim, or generated-file changes; doc-only, validated by grep/read-back/git-diff (no test suite).

## Background (current state, line refs as of `d582249` — re-verify at preflight)

- Root `README.md`, `## Reference` (line 201): `**Runtime compatibility**` table at 205–213 — header row 207 (`| Artifact | Claude Code | Codex | opencode | pi | agy | RPCE |`), separator 208, artifact rows 209–213 (Workflows, Skills, Commands, Rules, Hooks — the Hooks row already records pi as "not yet supported"). The table already uses `—` for not-applicable cells. `**Standards**` follows at 215, `**License**` at 217.
- `.agents/hooks/README.md` (120 lines): `# Hooks` intro 1–4; `## Scripts` table 5–20; `### Runtime support for the test-quality Stop gate (#2)` 22–29 — documents that Codex routes `Stop` but emits no hook event for skill invocations (its wiring uses explicit `--attest-vetted` attestation) and that opencode's `session.idle` Stop equivalent fires after the turn and cannot block; `### Runtime support for the decision-filing SessionEnd hook (#49)` 30–35; `## Scope: repo-scoped vs global` 36; `### Rules-loading parity per runtime (#25)` 44; `## Install` 55; `## Known limits` 111. Subsection headings carry issue numbers — house convention.
- Both target files are byte-identical between the branch base `d5ab7a3` and the main checkout — the diff baseline is exact.
- Sibling branch rpw#37 (stale-count fixes) concurrently edits both existing docs this plan touches (plus the spec index) → all edits here are line-local insertions; no shared-paragraph rewrites.
- Spec-index row in `docs/spec/README.md` is landing-layer-owned (orchestrator deferral) — no index task in this plan; its conformance disposition is governed in Task 3.
- Closeout requires `docs/spec/runtime-support-tiers.conformance.md` (repo closeout gate; also a Proposed Surface row).

## Decisions

- **D1 — tier designation is a new `Support tier` row**, first body row under the separator (rejected: column-header changes — rewrites existing lines and mixes policy into runtime names; rejected: a second tier table — explicit Non-Goal). Untiered agy/RPCE cells use `—`, the table's existing not-applicable marker; the definitions block explains the dashes (S-008).
- **D2 — definitions live in one `**Support tiers**` block** (bold label, matching the section's `**Provenance**`/`**Standards**` style) inserted between the table and `**Standards**`, separated from the table by a blank line (without one, markdown absorbs the label into the table); one bullet per concern, each on one physical line so grep checks match. The block links to `.agents/hooks/README.md` for per-runtime wiring facts (S-002's non-contradiction requirement).
- **D3 — hooks README gets `### Runtime support tiers (#39)`**, inserted immediately before `## Scope: repo-scoped vs global` — grouped with the existing runtime-support subsections, away from the Scripts table where #37's count edits land (rejected: intro edit — rewrites a shared paragraph; rejected: placement after the Scripts table — splits the runtime-support group). It states the verification policy and links back; no table (second-matrix Non-Goal). README owns the definitions; the hooks note carries only the verification boundary.
- **D4 — commit shape:** one commit for the two policy docs (README + hooks README form one coherent change; the hooks note references the README definitions), the conformance matrix in its own commit at closeout.

## Execution index

| # | Task | Done when | Key files | Depends on | Size (est.) |
|---|---|---|---|---|---|
| 0 | Preflight (read-only) | branch/clean/base/anchors/notes verified; START recorded | none | — | ~5 min |
| 1 | README tier row + definitions block | S-001–S-006, S-008 greps + patch read-back pass; insertion-only | `README.md` | 0 | ~30 min |
| 2 | Hooks verification-policy note | S-007 greps + patch read-back pass; insertion-only | `.agents/hooks/README.md` | 0 (independent of 1) | ~15 min |
| 3 | Conformance matrix + scope proof | matrix covers S-001–S-008 + surface; diff sets exact vs base and START | `docs/spec/runtime-support-tiers.conformance.md` | 1, 2 | ~30 min |

## Tasks (ordered)

Run all commands from the branch worktree root (not the main checkout). Expectations are stated under **Pass**, not as inline shell comments.

### 0. Preflight (read-only; first safe task)

```sh
git rev-parse --show-toplevel && git branch --show-current
git status --porcelain
START=$(git rev-parse HEAD) && echo "START=$START"   # record the SHA literally — later tasks re-use it
git merge-base --is-ancestor d5ab7a3 HEAD && echo ancestor-ok
git rev-parse HEAD:docs/spec/runtime-support-tiers.md
git diff --name-only d5ab7a3 "$START"
git diff --exit-code d5ab7a3 -- README.md .agents/hooks/README.md && echo targets-at-base
grep -nE '^\| Artifact \| Claude Code \| Codex \| opencode \| pi \| agy \| RPCE \|$' README.md
grep -nE '^\*\*Runtime compatibility\*\*$|^\*\*Standards\*\*$' README.md
grep -nE '^### Runtime support for the test-quality Stop gate' .agents/hooks/README.md
grep -nE '^### Runtime support for the decision-filing SessionEnd hook' .agents/hooks/README.md
grep -nE '^## Scope: repo-scoped vs global$' .agents/hooks/README.md
sed -n '201,217p' README.md
sed -n '1,36p' .agents/hooks/README.md
```

**Pass:** intended repo and branch `backlog/39-runtime-support-tiers`; clean tree; `d5ab7a3` an ancestor; spec blob `80b6b7799457ce207c1a6caf7e8849c2fb7e0626`; the `d5ab7a3..START` name-only diff is exactly `docs/spec/runtime-support-tiers.md` + `docs/plans/runtime-support-tiers.md` (anything else = unexpected drift → stop and report); both target docs unchanged from base; every named anchor grep hits; the two `sed` read-backs confirm the table structure (header 207, separator 208, Hooks row with "not yet supported", `**Standards**` boundary) and the hooks README's runtime-support region — including the documented Codex attestation mechanism and opencode's non-blocking Stop — which Task 1's wording guard defers to. If a target drifted, inspect and revalidate anchors — never overwrite drift.

### 1. README: `Support tier` row + `**Support tiers**` definitions block

**File:** `README.md` only. **Scenarios:** S-001, S-002, S-003, S-004, S-005, S-006, S-008.

**1a — tier row.** Insert as the first body row, directly under the separator (line 208):

```markdown
| Support tier | first-class | first-class | best-effort | best-effort | — | — |
```

Do not change headers, existing artifact rows, counts, or wiring text.

**1b — definitions block.** Insert between the table and `**Standards**`, with a blank line before and after the block: a `**Support tiers**` bold label, one framing sentence (tiers are support expectations, not removal; owner-ratified in #39), then six one-line bullets:

- **First-class (S-002):** Claude Code and Codex — full hook wiring (gates and reminders) stays guaranteed and tested; hook changes are verified on Claude Code and Codex before landing; Codex's standing reflects its role in oracle/spec/planning/verification work (use that compound verbatim), where the spec and review gates matter most. Link to `.agents/hooks/README.md` for per-runtime wiring facts.
- **Best-effort (S-003):** opencode and pi — existing shims (the opencode plugin package and the generated pi `AGENTS.md`) stay shipped and are not knowingly broken; no new parity work is owed; their state never blocks or gates a change or release — fixes there are best-effort, not owed work. Include the #39 rationale clause: uniform four-runtime hook parity multiplies every hook change across wirings that see near-zero use.
- **Not removal (S-004):** tiers express differentiated support in a public repo where consumers install different subsets of the machinery — expectations, not removal; no runtime is dropped or deprecated.
- **Portable floor (S-005):** skills and rules remain runtime-agnostic markdown — the cross-runtime contract — with no backend-specific behavior, regardless of tier.
- **Installer unchanged (S-006):** installer behavior is unchanged — each runtime keeps receiving everything it receives today, nothing is withheld or gated by support tier; tiers set verification and support expectations only.
- **Scope (S-008):** the policy covers the four driven runtimes; the `—` cells are untiered — agy consumes only the portable skills surface, and RPCE is the host that drives the backends, not a driven runtime.

**Wording guard:** "full hook wiring" means the wiring documented in the hooks README — do not claim identical per-runtime behavior. Ground truth to defer to (confirmed at preflight): Codex routes `Stop` but emits no hook event for skill invocations, so its wiring uses explicit `--attest-vetted` attestation (hooks README § #2, lines 22–29).

**Validation:**

```sh
grep -Fxc '| Support tier | first-class | first-class | best-effort | best-effort | — | — |' README.md
block=$(sed -n '/^\*\*Support tiers\*\*/,/^\*\*Standards\*\*/p' README.md)
for p in 'guaranteed and tested' \
  'verified on Claude Code and Codex before landing' 'oracle/spec/planning/verification' \
  'not knowingly broken' 'no new parity work is owed' 'never blocks or gates' \
  'not removal' 'different subsets of the machinery' \
  'runtime-agnostic' 'no backend-specific behavior' \
  'installer behavior is unchanged' 'nothing is withheld or gated by support tier' \
  'four driven runtimes' 'portable skills surface' 'not a driven runtime'
do printf '%s\n' "$block" | grep -qiF -- "$p" || echo "MISSING: $p"; done
sed -n '/^\*\*Runtime compatibility\*\*/,/^\*\*Standards\*\*/p' README.md
git diff --unified=0 d5ab7a3 -- README.md
git diff --numstat d5ab7a3 -- README.md
git diff --check d5ab7a3 -- README.md
```

**Pass:** row grep count `1`; no `MISSING` lines; the section print confirms the row sits inside the existing table as first body row and each bullet states its scenario's full contract with nothing contradicting the hooks README or the table's other rows; the `--unified=0` patch shows exactly two insertions (the row and the block) at the named anchors and nothing else; numstat `0` deletions; `--check` silent. Grep markers are minimum-content checks — the read-back is the criterion.

### 2. Hooks README: verification-policy note

**File:** `.agents/hooks/README.md` only. **Scenario:** S-007. Independent of Task 1 (different file, insertion-only); consistency with Task 1's wording is checked by the read-back after both.

Insert `### Runtime support tiers (#39)` immediately before `## Scope: repo-scoped vs global` (i.e., after the #49 subsection), with a blank line after the heading. Short prose, no table. Must state:

- Hook changes are verified on Claude Code and Codex only, before landing; opencode and pi are best-effort (tiers defined in the root README — link `../../README.md#reference`; "Runtime compatibility" is bold text, not a heading, so it has no anchor of its own).
- A consistency clause naming the per-runtime facts already documented here — opencode's Stop equivalent (`session.idle`) fires after the turn ends and cannot block; pi hooks are not yet supported — so the note cannot contradict them.

Do not edit the #2, #49, or #25 subsections, the intro, or the Scripts table.

**Validation:**

```sh
grep -c '^### Runtime support tiers (#39)$' .agents/hooks/README.md
note=$(sed -n '/^### Runtime support tiers (#39)$/,/^## Scope/p' .agents/hooks/README.md)
for p in 'verified on Claude Code and Codex only' 'best-effort' 'opencode' 'cannot block' \
  'not yet supported' '../../README.md#reference'
do printf '%s\n' "$note" | grep -qiF -- "$p" || echo "MISSING: $p"; done
printf '%s\n' "$note" | awk '/^[[:space:]]*\|/ { n++ } END { print n+0; exit(n != 0) }'
printf '%s\n' "$note"
git diff --unified=0 d5ab7a3 -- .agents/hooks/README.md
git diff --numstat d5ab7a3 -- .agents/hooks/README.md
git diff --check d5ab7a3 -- .agents/hooks/README.md
```

**Pass:** heading count `1`; no `MISSING`; the awk table-row count prints `0` and exits `0` (no second matrix); the note print confirms agreement with the neighbouring runtime subsections and Task 1's definitions; the `--unified=0` patch shows exactly one insertion (the subsection) at the named anchor; numstat `0` deletions; `--check` silent.

Then commit Tasks 1+2 as one commit (D4), pathspec-scoped to the two files.

### 3. Conformance matrix + doc-only scope proof (closeout)

**File:** `docs/spec/runtime-support-tiers.conformance.md` (new). **Scenarios:** audits S-001–S-008 + all four Proposed Surface rows. Depends on Tasks 1–2.

- Produce the matrix with the `spec-conformance` skill: per-scenario and per-surface-row disposition (Conformed with `path:line` evidence / Diverged / Not-built), ending in explicit `audited` and `unreconciled` sets.
- **Index-row disposition (authority boundary):** the spec-index-row surface (`docs/spec/README.md` row) is landing-layer-owned. Check it: `grep -nF 'runtime-support-tiers.md' docs/spec/README.md` and read the match back. If absent (expected at implementation time), record it `Not-built`, owner: landing layer, listed under `unreconciled` — the implementer has no authority to waive a Proposed Surface element, and #39 does not close until the landing layer lands the row and refreshes that matrix entry to Conformed with evidence.
- Commit the matrix before running the diff checks below (untracked files don't appear in `git diff`).

**Validation (implementation closeout, pre-landing):**

```sh
matrix=docs/spec/runtime-support-tiers.conformance.md
for i in 1 2 3 4 5 6 7 8; do grep -qwF "S-00$i" "$matrix" || echo "MISSING: S-00$i"; done
for t in audited unreconciled; do grep -qw "$t" "$matrix" || echo "MISSING: $t"; done
cat "$matrix"
git diff --name-only d5ab7a3
git diff --name-only "$START" HEAD
git diff --exit-code "$START" -- docs/spec/runtime-support-tiers.md docs/plans/runtime-support-tiers.md
git diff --exit-code d5ab7a3 -- . ':(exclude)README.md' ':(exclude).agents/hooks/README.md' ':(exclude)docs/'
git diff --exit-code d5ab7a3 -- scripts/ .codex/ .opencode/ '.agents/hooks/*.py'
git status --porcelain
git diff --check d5ab7a3
```

**Pass:** all eight IDs present; both set labels present as words; the matrix read-back shows substantive evidence for every scenario and surface row; clean status; `--check` silent; both broad exit-code checks pass (the exclude-form proves nothing outside the two docs and `docs/` changed — installer, hooks, plugin package, generated files, skills, workflows, rules; the direct form re-proves the named Non-Goal surfaces). Two exact path sets:

- vs `d5ab7a3` (branch history since base) — exactly:

```text
.agents/hooks/README.md
README.md
docs/plans/runtime-support-tiers.md
docs/spec/runtime-support-tiers.conformance.md
docs/spec/runtime-support-tiers.md
```

- vs `START` (the implementation session's own delta) — exactly `README.md`, `.agents/hooks/README.md`, `docs/spec/runtime-support-tiers.conformance.md`, nothing else: the `--exit-code "$START"` check proves the committed plan and spec were not edited during implementation, and any `docs/spec/README.md` change in the implementation delta is a failure (the index row lands later, with landing-layer provenance).

No test suite, installer run, or runtime smoke is part of this change.

**Landing handoff (landing layer owns; not implementation scope):** #37 lands first and can shift line numbers even in a conflict-free rebase. After rebasing and landing the index row, the landing layer re-baselines the diff checks to the new merge-base, re-runs the Task 1–2 phrase checks and read-backs, refreshes the matrix's `path:line` evidence and the index-row disposition to Conformed, and only then closes #39.

## Task-to-scenario mapping

| Scenario | Task | Location |
|---|---|---|
| S-001 | 1a | README `Support tier` row |
| S-002 | 1b | first-class bullet (+ hooks-README link) |
| S-003 | 1b | best-effort bullet |
| S-004 | 1b | not-removal framing sentence + bullet |
| S-005 | 1b | portable-floor bullet |
| S-006 | 1b | installer bullet |
| S-007 | 2 | hooks README `### Runtime support tiers (#39)` |
| S-008 | 1b | scope bullet (explains `—` cells) |

Task 3 audits all eight plus the Proposed Surface; Task 0 gates entry.

## Risks / rollback

- **Sibling rpw#37 conflict (edits both docs this plan touches):** insertions are line-local (one row, one block, one subsection) and don't depend on count values — on conflict, keep #37's corrected text, reapply the insertions at the named anchors, rerun the phrase checks and read-backs.
- **Base drift at landing:** the landing rebase moves the trunk — the `d5ab7a3` proofs are branch-local and stay valid as history, but post-landing revalidation uses the new merge-base (Landing handoff, Task 3), including refreshing the matrix's line references.
- **Overstating first-class:** wording guard + mandatory read-back against the hooks README's per-runtime facts (Codex attestation path; opencode non-blocking Stop; pi unsupported).
- **Phrase checks are not proof of meaning:** greps are minimum-content markers; the per-task read-backs are the criterion.
- **Rollback (multi-file edit → triggered):** revert the conformance-matrix commit first, then the policy commit — never leave a matrix asserting conformance with the policy text reverted. Doc-only: no installed state, data, or migration to undo. Pre-merge, the branch is disposable wholesale (landing layer's call).

## First safe task

Task 0 (read-only preflight), then Task 1 — a one-file, pure-insertion edit covering seven of eight scenarios.
