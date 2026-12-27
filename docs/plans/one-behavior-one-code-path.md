# Plan: One Behavior, One Code Path (rpw#34)

**Status:** proposed — awaiting `spec-plan-readiness` (`implementable`) before any implementation. This plan is not that verdict.
**Contract:** `docs/spec/one-behavior-one-code-path.md` — blob `903516b1d5146d9981907f4da8a5dbcddb342ad8` at commit `2a81df8` (branch `backlog/34-one-behavior-one-code-path`, base `bff00d4`). This plan is committed by the planning run, so implementation HEAD will be a clean descendant of `2a81df8`; T1 re-verifies identity instead of assuming it equals `2a81df8`.

## Goal

Land issue #34's corollary — one bullet in the Minimalism and Economy section of `.agents/rules/global.md`, immediately after **Reuse before create** — naming the one-behavior-one-code-path discipline, with recorded propagation dispositions, honest installer-inheritance evidence, and a complete conformance closeout, exactly per the binding spec's 12 scenarios.

## Summary

- **What changes:** one added line in `.agents/rules/global.md`; a new progress record `docs/progress/backlog-34-loop.md` carrying the propagation search, per-surface dispositions, and landing evidence; a new conformance matrix `docs/spec/one-behavior-one-code-path.conformance.md`; status-only flips (`draft` → `active`) in the spec frontmatter and its `docs/spec/README.md` row at closeout.
- **Why:** no current rule names the defect where entry points share a routine but each selects a subset of its effects; reuse alone cannot catch it (spec Problem, `docs/spec/one-behavior-one-code-path.md:9-19`).
- **Approach:** a targeted rules-text change with evidence records — no workflow refactor, no enforcement tooling, no installer change, no first-ever inline copy of the parent rule.
- **Verified counting finding (load-bearing):** the spec's published sibling counts (32/23/29/34) are **whole-line `wc -w` counts including the `-` list marker** (text-only counts are 31/22/28/33, verified at base `bff00d4` lines 58–61). The ≤34-word cap therefore means: `wc -w` on the whole landed line, marker included, ≤ 34 — see D1.

## Background

### Contract identity (verified this run)

- Branch `backlog/34-one-behavior-one-code-path`, tree clean at planning time, HEAD `2a81df8`; `git diff --exit-code bff00d4 HEAD -- .agents/rules/global.md` passes — the rule file is byte-identical to the base the spec pins.
- Minimalism and Economy section at `.agents/rules/global.md:54-63`: heading (54), intro (56), four bullets (58–61), closing enforcement sentence (63). Whole-line word counts: 32 (`Smallest sufficient change`), 23 (`Reuse before create`), 29 (`Net complexity down`), 34 (`Economy of context and tokens`).
- Spec `status: draft`, Open Questions: none; indexed at `docs/spec/README.md:21` (`#34`, `draft`).
- Insertion contract (S-001 + Constraints): a single bullet immediately after **Reuse before create** (line 59 at base; the new line becomes 60); `Label: normative text` shape; the entire `global.md` diff vs `bff00d4` is exactly one added line — removing it restores the base byte-for-byte.

### Landing-text contract (spec Proposed Surface; S-002–S-008, S-012)

| Clause | Requirement | Scenario |
|---|---|---|
| Obligation | Several entry points to one state change → a single shared routine **owning every effect that change requires** — not merely shared code | S-002 |
| Defect | Choices **keyed to the invoking entry point**, wherever they live, that let one path skip a required effect; each site silently its own behavior | S-003, S-012 |
| Remedy | **Delete** the entry-point-keyed choices; never update/reconcile each in place | S-004 |
| Boundary | Triggered by the **same state change** only; preview/dry-run variants and initial no-op reconciliations are distinct operations, out of scope | S-005 |
| Altitude | No consumer specifics (panel, close button, outside click, Escape, restore-on-load, product/repo/code identifiers) and no interface or stack presumption; entry-point terms interface-neutral or dropped; must read verbatim on a non-UI instance (CLI subcommand, API endpoint, scheduler event sharing a dismissal routine) | S-006, S-007, S-008 |

The issue's ~90-word proposed text is semantic source only (spec Constraints: amendment authorization); operator direction compresses it to corollary altitude. One way to see the addition (each row is what the existing discipline lacks):

| Dimension | Existing discipline (Reuse before create) | Additional discipline (this corollary) |
|---|---|---|
| Implementation | Reuse existing code | Route one state change through one routine |
| Responsibility | Avoid duplicate helpers | Give that routine ownership of all required effects |
| Defect | Unnecessary duplication | Entry-point-dependent omission of required effects |
| Remedy | Reuse or simplify | Delete the entry-point-keyed choices |

### Propagation surface (fresh probe 2026-12-27; implementation re-verifies — S-010)

- Sole normative copy of the section: `.agents/rules/global.md:54-61`. No other normative copy anywhere in the repo.
- Workflow inlines: Git Safety at `Loop.md:23` and `Deep-Review.md:40`; S-NNN stable IDs at `Spec.md:138` and `Test.md:99`; **no workflow inlines Minimalism and Economy** (Backlog/Backlog-Overseer inline neither).
- Descriptive/historical mentions (quote by necessity): the spec itself; `docs/progress/backlog-17-loop.md:33` and `docs/progress/backlog-19-loop.md:30` (constraint echoes).
- Spec-resolved propagation decision: `not-propagated` — the section ships today with zero workflow inline copies; its bite reaches workflow runs through each workflow's own discipline steps (Spec's minimal-contract checks, Test's no-low-value-tests gate, Loop's smallest-change step); a broader inline-everything policy is a separate shipping decision this issue does not authorize. Accepted delivery gap: in runtimes that load workflows only (RPCE), the corollary is invisible until the rules surface loads — true of the entire parent rule today, accepted on that precedent.

### Installer / generated homes (S-011)

- `generate_runtime_rules` (`scripts/install.sh:456-558`) merges `global.md` + org-repo overlay rule files verbatim under `<!-- source: -->` banners with a `repoprompt_managed: true` marker, into `~/.codex/AGENTS.md` (`:603`), `~/.config/opencode/AGENTS.md` (`:606`), and `~/.pi/agent/AGENTS.md` (`:609`, honors `PI_CODING_AGENT_DIR`).
- Claude Code and the shared rules dir consume **symlinked** canonical files (`~/.claude/rules/`, `~/.agents/rules/`, `install.sh:566-577`) — they expose the **working-tree** file — a saved (not yet committed) edit is live for these consumers immediately — and they are links, not generated homes.
- No selective installer flag; on an already-linked machine all other sections are idempotent no-ops; `--dry-run` writes nothing. A bare run without `--org-repo` would regenerate homes **without the overlay rules** — never run it bare.
- Read-back: `grep -nFx -- "<exact bullet line>"` per home → exactly one hit, inside the `global.md` source-banner block; zero hits = regeneration not established.

### Repo conventions (exemplars)

- Plan structure: `docs/plans/buy-reuse-first-scan-gate.md`, `docs/plans/model-routing-reeval.md` (task sections with Files/Depends on/Scenarios, bash `# expect`, traceability tables, execution index, first-safe-task tail gated on readiness).
- Rules-landing commits: `rules: <summary>` title naming origin/shape (cf. `c15ccaa` "Verifying Delegated Work corollary — …; mined from two proven recoveries"); single-bullet additions are single commits (`c15ccaa`: `global.md | 2 ++`, empty body); rule + inline-copy sync land together when both change (`84abc6f`); no AI-attribution trailers.
- Progress docs: `docs/progress/backlog-<NN>-loop.md`; dated `### Decision — <name>` sections; contract-maintenance record with blob IDs (`docs/progress/backlog-25-loop.md:88-99`).
- Conformance matrices: `docs/spec/<name>.conformance.md`; header bullets (Spec/Implementation/Audited/Method/Status), `## Matrix` (`| Item | Status | Evidence |`), `## Coverage proof` (audited set + `unreconciled: []`), `## Notes` (`docs/spec/spec.conformance.md`).
- Content-repo verification (root `AGENTS.md`): read changed markdown end-to-end, grep that cross-references resolve, `git diff` before done — no build/test suite.
- Status precedent: landed issue specs flip `draft` → `active` (model-routing-reeval #36 row is `active` post-landing at `docs/spec/README.md:20`).

## Design — resolved plan-level choices

### D1 — Landing text and the counting method

**Counting method (verified, decisive):** the cap check is `sed -n '<line>p' .agents/rules/global.md | wc -w` on the **whole line including the `-` marker**, requiring ≤ 34. This is the reading under which the spec's own sibling counts (32/23/29/34) reproduce. Draft with **no em-dashes** so the "em-dashes uncounted" rule is moot under any reading. Whole-line counting is the strictest reading (text-only counts are one lower), so passing it passes every alternative reading.

**Preferred candidate** (33 words text-only, **34 whole-line** — exactly at the sibling cap, like `Economy of context and tokens`):

```markdown
- One behavior, one code path: route same-state-change entry points through one shared routine owning every required effect; entry-point-keyed choices that skip any, wherever made, silently fork the behavior; delete them, never update each.
```

**Fallback direction** (also 34 whole-line; keeps the location-agnostic qualifier), if review finds "same-state-change" too dense:

```markdown
- One behavior, one code path: entry points to one state change share one routine owning every required effect; entry-point-keyed choices that skip any, wherever made, silently fork behavior; delete them, never update each.
```

Clause trace for the preferred candidate:

| Contract | Carrying text |
|---|---|
| Obligation (S-002) | "route … through one shared routine owning every required effect" |
| Defect + drift (S-003) | "entry-point-keyed choices that skip any … silently fork the behavior" |
| Location-agnostic (S-012) | "choices … wherever made" — bars caller-identity branching inside the routine, not just call-site arguments |
| Remedy (S-004) | "delete them, never update each" |
| Boundary (S-005) | "same-state-change" — distinct operations keep their own semantics |
| Altitude (S-007, S-008) | only "entry points", "routine", "effects", "choices" — no UI or consumer noun |

**Final wording stays free** within the spec's contract, provided the landed line passes all of: plain `Label:` prefix; defect noun is "choices" (never only "flags"/"parameters"/"arguments"); a location-agnostic qualifier; the word "delete" (or an equally deletion-only remedy); same-state-change trigger; whole-line count ≤ 34; zero em-dashes; and the semantic counterexample review in T2.

**Rejected alternatives (with reasons):**
- The issue's ~90-word text — exceeds the cap; spec makes it semantic source only.
- "Never pass skip flags" — misses the S-012 identity-branching evasion.
- An explicit dry-run/preview exception — the same-state-change trigger already excludes distinct operations (S-005).
- A 34-text-word candidate circulated during planning ("Route every entry point … silently causing divergence") — **35 whole-line under the verified counting; over cap. Do not use.**

### D2 — Propagation policy and the fresh search

Decision (spec-resolved): **no new inline copies; update existing normative copies in place if the fresh search finds any.** At spec time none exist; the search — not the snapshot — governs.

Search protocol (S-010):
- **Timing:** run before creating the progress record and before the rule edit, so the run's own artifacts cannot pollute the result. The pre-commit post-edit recheck (T2 step 5) class-excludes the run's own spec/plan/progress records when they hit — **the committed plan itself quotes every query, so it is an expected hit, excluded as the run's own record**.
- **Queries (fixed strings, case-insensitive):** the heading `Minimalism and Economy`; all four bullet labels; one distinctive phrase **per bullet** and one from the intro — `no speculative features`, `reuse/distinctness bar`, `thermo-nuclear lens`, `prefer the cheapest faithful tool and layer`, plus the intro's `smallest, most direct, most reusable` (verify each phrase against the pinned base and confirm it resolves to its intended source line — `skill-description budget` is intro text, not the fourth bullet's; record any substitution).
- **Scope:** repo root, hidden directories and ignored files included, `.git` excluded. Run `git submodule status --recursive` first (this repo carries the `skill-creator` sparse submodule) and reconcile the tracked layout against what the search traverses; any unmaterialized or unread in-scope subtree is recorded as a scope limit — never report an exhaustive no-copy result over an unread scope.
- **Exit semantics:** per query, `rg` exit 0 = hits (record them); exit 1 = explicit "no matches" (record that); exit >1 = failed search — **not** evidence of no matches; rerun that query.
- **Pre-commit post-edit recheck adds:** the final line's label and its distinctive phrase, derived from the actual landed wording (e.g. `One behavior, one code path`, `entry-point-keyed choices`), searched over the working tree and recorded as such (the recheck runs before C1, so HEAD does not yet contain the bullet).

Hit classification:

| Hit class | Action / disposition |
|---|---|
| Canonical `.agents/rules/global.md` | `updated <path:line>` |
| Existing live normative inline copy (workflow or other) | Add the corollary in the corresponding position **in the same landing commit**; record `updated <where>`; for a named workflow also `propagated <where>` |
| Named workflow without a copy | `not-propagated` with the D3 both-facts record |
| Spec, plan, progress, historical/descriptive records | `excluded` — class-level reason acceptable |
| Installer-generated home | `excluded` from hand editing; recorded under regeneration (D5) |
| Vendored / externally managed (maintainability-review) | `excluded` — never hand-edit; if a genuine live normative copy is protected by a non-goal and cannot be refreshed by its owning mechanism, **stop and record the conflict** |
| Incidental wording match | `excluded` with the reason it is not normative |

### D3 — Disposition records (progress doc home)

Home: `docs/progress/backlog-34-loop.md`, using the dated `### Decision — <name>` convention. Required content:

1. **Contract identity** — branch, base `bff00d4`, implementation-start HEAD, spec path + blob `903516b…`, committed plan blob (`git rev-parse HEAD:docs/plans/one-behavior-one-code-path.md`) **matched against the exact spec+plan tuple the readiness verdict approved**, and later the rules landing SHA.
2. **`### Decision — fresh search`** — timestamp, searched revision, exact queries, per-query exit status, hits with `path:line`, explicit no-match outcomes, and a disposition for every hit.
3. **`### Decision — propagation dispositions`** — one row per named workflow (Spec, Test, Loop, Deep-Review) and one per other hit class. Each `not-propagated` row records **both facts**: (a) the section ships with zero workflow inline copies today and adding its first inline is out of scope for this issue; (b) the accepted delivery gap — workflow-only runtimes do not see the corollary until the rules surface loads. "No hits" alone is search evidence, not a disposition.
4. **`### Decision — landing wording`** — final line, whole-line word count, the completed clause trace, and the semantic-review results table: `Scenario | Case | Quoted landed words | Reading | Pass/Fail` — one row per T2-step-4 counterexample, including S-002 (shared code without full effect ownership does not satisfy the rule) and the S-004 companion case (choices deleted but callers still applying the required effects themselves — the wording must reject that too: the one routine decides and applies). Any Fail means redraft before commit.
5. **`### Decision — generated homes`** — per-home rows per D5.
6. **`### Decision — spec status alignment`** — D6 rationale and before/after spec blobs.
7. **Closeout** — C2a, C1, C2b SHAs; C3 identified by title (a commit cannot contain its own SHA); matrix path; remaining authorized-actions list.

**Privacy:** this repo is public — never paste private-overlay text, private absolute paths, or full generated-home diffs into the record; record counts, exit statuses, and the public bullet text only.

### D4 — Commit shape

| Commit | Contents | Title direction |
|---|---|---|
| C1 (T2) | `.agents/rules/global.md` one line **plus, only if the fresh search found any, the synchronized existing normative copies** | `rules: one-behavior-one-code-path corollary on Minimalism and Economy (#34)` |
| C2a (T1) | `docs/progress/backlog-34-loop.md` — contract identity, fresh search, observed copies + **planned** updates, workflow/home dispositions | `docs: open #34 record — contract identity, propagation search, dispositions` |
| C2b (T3) | same file — landing wording + semantic results, C1-verified promotion of planned updates to final `updated`/`propagated`, generated-home disposition | `docs: record #34 landing evidence and generated-home disposition` |
| C3 (T4) | Conformance matrix + paired status flips + final progress record | `docs: close out #34 spec conformance` |

- C1 stays rules-only: matches the `c15ccaa` single-bullet/single-commit precedent, and the rule-plus-inline pairing of `84abc6f` when an inline copy genuinely exists.
- **Rejected variant (named for the record):** folding the disposition record into C1 so dispositions are verifiable at the landing SHA. Rejected because the record that cites the landing SHA is C2b, which follows C1 by construction; commits stay local until push; and the repo's precedent lands rule text alone. Atomicity that matters — canonical rule and any inline sync in one commit — is preserved.
- No AI-attribution trailers; no `Closes #34`/`Fixes #34` (issue state changes need their own authorization and are outside this plan).
- Push, PR creation/merge, and issue closure are not part of this plan (a plan-scope choice). For any later push, the actual repo policy applies: a backup push of committed work to the current branch's **existing upstream** rides the commit cadence with no separate ask, while new remote refs, other targets, and deploy-coupled refs each need their own explicit, immediately-prior ask. If work is pushed, the CI run is observed to its terminal result before the work is called done.

### D5 — Generated-home closeout (S-011)

**Default: recorded-pending.** For each of the three homes, record `inherits-by-regeneration` with closeout state `pending` and the actual reason — expected: *this was a rules-only repository change; no machine-wide installer invocation was authorized in the implementation run; the next canonical authorized install regenerates the homes* (`bash scripts/install.sh --org-repo="<org-repo path>"`). Landing evidence (the other half of S-011) is the verified clean diff: no generated home, installer, or managed file anywhere in the change-set.

**Branch B — only if the operator authorizes an installer run in-session:**
1. **Pre-run checks (any failure → stay on pending):** resolve the effective destinations (including `PI_CODING_AGENT_DIR` for the pi home); verify every existing destination carries the `repoprompt_managed: true` marker (installer-owned — an unmanaged file at a target is a conflict, not something to overwrite); confirm the org-repo overlay source is available; define `BULLET=$(sed -n '60p' .agents/rules/global.md)` and require it non-empty; count the bullet in each home **before** the run (a pre-existing match cannot prove this run wrote it).
2. Preflight with `--dry-run` (writes nothing), **with the same overlay arguments as the real run**; confirm the proposed operation set touches nothing beyond the three homes (plus `.bak` backups beside them). Proposals beyond that → pending.
3. Run in the **foreground**, bounded, **always with `--org-repo`** — a bare run regenerates homes without the overlay rules.
4. Read back per home **individually** (a loop's last exit status is not per-target evidence): `grep -nF 'repoprompt_managed: true'`, the `source:` banner, `grep -nFx -- "$BULLET"` (the complete landed line) → exactly one occurrence inside the `global.md` source block; `grep -cFx` = 1.
5. Interpretation: one exact occurrence = positive evidence; zero = not established for that home; duplicates = investigate, don't report clean; missing/unreadable home or interrupted/unknown-terminal invocation = record actual state, claim nothing.
6. Record the redacted command, timestamp, exit status, source revision, per-home counts. A partial result names which homes verified and which stay pending — never extrapolate across homes.

**Never:** hand-edit a home; treat a dry run, a symlinked-rules read, or a pre-existing match as regeneration proof; run the installer bare.

**Operational note:** saving the edited file makes the bullet live immediately for symlink consumers (`~/.claude/rules/`, `~/.agents/rules/`) whose links resolve to this checkout — **on save, before validation and before C1 exists**. That is source visibility, not regeneration. It is why T2 validates the candidate wording *before* inserting the line, and why an abandoned pre-commit edit must be removed immediately.

### D6 — Spec status alignment

At closeout, **only after the conformance audit reconciles**, flip atomically with the matrix (single commit C3): `status: draft` → `status: active` in `docs/spec/one-behavior-one-code-path.md` frontmatter, and `draft` → `active` in **only** the #34 row of `docs/spec/README.md:21`.

- Grounding: root `AGENTS.md` "status reflects reality"; #36 precedent (landed → `active`).
- This is lifecycle metadata, explicitly not permission to amend the spec's scenarios, Proposed Surface, or Changed-artifacts table. Byte-proof: reversing the status line must restore the binding blob — `cmp <(git show 2a81df8:docs/spec/one-behavior-one-code-path.md) <(sed '1,5s/^status: active$/status: draft/' docs/spec/one-behavior-one-code-path.md)`.
- Timing matters: the flip changes the pinned spec blob, so it happens last; record original blob, landing SHA, and resulting metadata-only blob in the progress doc.
- Out of scope: GitHub issue/tracker state; the README's blanket "every spec has a sibling conformance.md" claim vs the still-pending buy-reuse matrix — a pre-existing inconsistency unrelated to #34.

### D7 — Verification layers (content repo)

- **Structural:** `git diff --numstat`, neighbor `sed`, whole-line `wc -w`, `cmp` byte-restore, occurrence greps.
- **Semantic:** counterexample review reasoned from the landed words (T2 step 4) — keyword presence alone is insufficient.
- **Discovery:** the D2 searches with recorded exits and dispositions.
- **Distribution:** D5 evidence (or honest pending).
- **Conformance:** the T4 matrix with audited/unreconciled coverage proof.
- No automated tests, hooks, or scanners (spec non-goal — the corollary is enforced by existing review lenses, like its parent). User-testing closeout item: not applicable — no user-facing/frontend change (record as N/A with reason, never silently skipped).

## File-by-file impact

| File | Change | Driver | Depends on |
|---|---|---|---|
| `.agents/rules/global.md` | Exactly one added line after **Reuse before create** (new line 60); nothing else changes vs `bff00d4` | D1, S-001 | T1 baseline + search |
| `docs/progress/backlog-34-loop.md` | New: contract identity, search record, dispositions, landing evidence, home rows, status-alignment record | D3, S-009–S-011 | Opened in T1; finalized T3/T4 |
| `.agents/workflows/{Spec,Test,Loop,Deep-Review}.md` | **Expected unchanged.** Edited only if T1's fresh search finds an existing normative Minimalism inline (spec-time finding: none) — then synchronized atomically in C1 and recorded `propagated <where>` | D2 | T1 classification |
| Any other normative quoter found by T1 | Same conditional treatment as workflows | D2, S-010 | T1 |
| `docs/spec/one-behavior-one-code-path.conformance.md` | New: the conformance matrix + coverage proof | D7, closeout gate | T2/T3 evidence |
| `docs/spec/one-behavior-one-code-path.md` | Status-only frontmatter flip at closeout | D6 | Reconciled audit |
| `docs/spec/README.md` | #34 row status cell only | D6 | Same commit as the flip |

**Explicitly untouched:** `scripts/install.sh`; the vendored `maintainability-review` skill and its sync script; `.agents/hooks/`; the three generated homes (regeneration-owned); consumer workspaces and private overlays; the spec's behavioral text; unrelated README inconsistencies.

## Risks and rollback

| Risk | Mitigation / recovery |
|---|---|
| Compression degrades to "share a helper" or lets identity-branching through | T2 semantic review incl. S-005 and S-012 counterexamples before commit; redraft, never relax a scenario |
| Defect noun narrows to flags/arguments | D1 checklist requires "choices" + location-agnostic qualifier |
| Word-count dispute | Whole-line `wc -w` ≤ 34 (verified sibling method); zero em-dashes |
| Stale/missed search or descriptive quote mistaken for normative | Fresh pre-record search, per-query exits recorded, every hit dispositioned; failed search ≠ no matches |
| Own records pollute the pre-commit recheck | Search runs before record creation; recheck class-excludes the run's own artifacts |
| Generated home hand-edited or unobserved regeneration claimed | D5: default pending; per-home read-back only under Branch B; landing diff verified home-free |
| Installer run mutates beyond the three homes / drops overlays | Branch B requires dry-run preflight + explicit `--org-repo`; default is pending |
| Status metadata disagrees with landed reality | Flips land atomically with the matrix, only after reconciliation; byte-proof against the binding blob |
| Baseline drift (rule or spec changed since planning) | T1 stop rule: any identity mismatch stops the run for contract maintenance, never silent rebasing |
| Live-through-symlinks surprise | The bullet is live for symlink consumers **on save**, pre-validation — T2 validates wording before inserting, and an abandoned pre-commit edit is removed immediately; visibility ≠ regeneration |

**Rollback:** no data migration of any kind. Before landing: correct the scoped draft. After landing: normal reviewed reverts in reverse order — C3 (closeout) → C2b (landing evidence) → C1 (rule); C2a's inventory record may stay or revert with the rest — never history rewrite. Before C1: an abandoned edit is removed from the working tree immediately (symlink visibility). Generated homes already regenerated are **never** hand-repaired: regenerate from the reverted source via the authorized installer path, or record pending with its reason.

## Implementation order

**Readiness gate (before T1):** this plan is committed; `spec-plan-readiness` must return `implementable` for the exact committed spec+plan tuple; worktree clean; contribution/validation rules read from the trusted base. Anything else — stop.

### T1 — Pin the contract, run the fresh search, open the record (first safe task)

**Files:** reads spec/plan/rule/workflows/installer; creates `docs/progress/backlog-34-loop.md`. No rule edit.
**Depends on:** `implementable` readiness verdict.
**Scenarios:** S-001 (baseline), S-009, S-010, S-011 (ownership discovery).

1. Verify identity and the editable baseline. Record actual HEAD and plan blob; stop on any mismatch or dirtiness (do not stash/reset).

   ```bash
   cd /Users/bala/Sites/repoprompt-workflows
   git branch --show-current                          # expect backlog/34-one-behavior-one-code-path
   git status --porcelain=v1 --untracked-files=all    # expect no output
   git rev-parse HEAD                                 # expect 2a81df8 or a clean descendant; record it
   git merge-base --is-ancestor 2a81df8 HEAD          # expect exit 0
   git rev-parse HEAD:docs/spec/one-behavior-one-code-path.md
   # expect 903516b1d5146d9981907f4da8a5dbcddb342ad8
   git rev-parse HEAD:docs/plans/one-behavior-one-code-path.md   # record the plan blob; must match the readiness verdict's tuple
   git branch -vv && git remote -v                  # resolve the intended base ref from lineage — never assume the tracking upstream
   git merge-base HEAD "$BASE_REF"                  # expect the full bff00d4… SHA; record it; stop on mismatch
   git diff --exit-code bff00d4 HEAD -- .agents/rules/global.md # expect exit 0
   sed -n '54,63p' .agents/rules/global.md
   # expect heading, intro, four bullets, closing sentence; Reuse before create at 59
   sed -n '58,61p' .agents/rules/global.md | while IFS= read -r l; do printf '%s\n' "$l" | wc -w; done
   # expect 32 23 29 34 (whole-line counts — pins the D1 counting method)
   ```

2. Run the fresh propagation search **before** creating any record (D2 protocol: fixed-string, hidden + ignored included, `.git` excluded).

   ```bash
   git submodule status --recursive   # record any unmaterialized ('-' prefix) tree as a search scope limit
   for query in 'Minimalism and Economy' 'Smallest sufficient change' 'no speculative features' \
     'Reuse before create' 'reuse/distinctness bar' 'Net complexity down' 'thermo-nuclear lens' \
     'Economy of context and tokens' 'prefer the cheapest faithful tool and layer' \
     'smallest, most direct, most reusable'
   do
     printf '\nQUERY: %s\n' "$query"
     rg --hidden --no-ignore -i --line-number --color never --fixed-strings --glob '!.git' -- "$query" .
     rc=$?
     case $rc in
       0) echo 'exit=0 hits recorded' ;;
       1) echo 'exit=1 no matches' ;;
       *) echo "exit=$rc FAILED SEARCH — rerun this query before classifying" ;;
     esac
   done
   # expect: canonical global.md hits + known descriptive hits (the spec, this committed plan —
   #         which quotes every query — and the backlog-17/19 progress echoes);
   #         any other hit gets a D2 classification
   rg -n -i 'Minimalism and Economy|Reuse before create' .agents/workflows/
   # expect: no workflow inline of the section (actual results govern the recorded dispositions)
   ```

3. Verify installer ownership at the current checkout (record if it differs from Background — never change installer logic here).

   ```bash
   sed -n '456,558p' scripts/install.sh   # generate_runtime_rules: verbatim merge, marker, banners
   sed -n '602,609p' scripts/install.sh   # three generated-home targets
   ```

4. Create `docs/progress/backlog-34-loop.md` with D3 sections 1–3 (contract identity, fresh search, propagation dispositions — four workflow rows with both facts, other-hit rows, three `inherits-by-regeneration` home rows). Normative copies found are recorded as **observed copies with planned updates** — the final `updated`/`propagated` labels are promoted only in T3 after the C1 diff is verified. Commit (C2a): `docs: open #34 record — contract identity, propagation search, dispositions`.

**Risk/rollback:** read-only plus one new file; delete the file if abandoning.
**Success:** pinned baseline; complete recorded search; every hit and all four workflows + three homes dispositioned; record committed.

### T2 — Land the corollary (rules commit C1)

**Files:** `.agents/rules/global.md` (+ only T1-proven normative copies); `docs/progress/backlog-34-loop.md` (record updates land in C2b).
**Depends on:** T1.
**Scenarios:** S-001–S-008, S-010 (recheck), S-011 (landing invariant), S-012.

1. Finalize the wording under D1 and validate the candidate **before inserting anything** — whole-line count ≤ 34, zero em-dashes, clause trace, and the full semantic counterexample review below all run on the candidate text first (the file is symlink-live on save; an unvalidated line must never reach it). Record the results in the D3 section-4 table.
2. Insert the validated single line immediately after the **Reuse before create** bullet (new line 60). Synchronize any T1-proven normative copies in the same edit.
3. Structural verification:

   ```bash
   git diff --numstat bff00d4 -- .agents/rules/global.md   # expect: 1	0	.agents/rules/global.md
   sed -n '59,61p' .agents/rules/global.md                 # expect: Reuse bullet, new bullet, Net-complexity bullet
   sed -n '60p' .agents/rules/global.md | wc -w            # expect: <= 34
   sed -n '60p' .agents/rules/global.md | grep -c '—'      # expect: 0
   grep -cF 'One behavior, one code path:' .agents/rules/global.md   # expect: 1 (adapt if label changed)
   # note: expected-zero greps (like the em-dash count above) exit 1 — read the printed count, don't fail-fast
   tmp=$(mktemp -d) && git show bff00d4:.agents/rules/global.md > "$tmp/base" \
     && sed '60d' .agents/rules/global.md > "$tmp/restored" && cmp "$tmp/base" "$tmp/restored"; rc=$?; rm -rf "$tmp"
   # expect: rc=0 — producers verified successful, and deleting the one line restores base bytes exactly
   # (checked temp files, not process substitution: cmp alone does not observe producer failures)
   ```

4. Semantic counterexample review — record a reasoned outcome per case in the D3 section-4 table (keyword presence is insufficient): shared code without full effect ownership = does not satisfy the rule (S-002); shared routine but caller-selected effect skip = defect (S-003/S-006); identity passed in and the routine branches = still defect (S-012); per-site choice updates = not the remedy, deletion is (S-004); **choices deleted but callers applying the required effects themselves = equally rejected — the one routine decides and applies** (S-004's Then clause); preview/dry-run and no-op reconciliation = out of scope (S-005); CLI/API/scheduler dismissal reads verbatim, no UI translation (S-008); scan the line against the S-007 incident inventory (panel, close button, outside click, Escape, restore-on-load, consumer identifiers/product names/paths — expect none; a banned-term grep is a heuristic aid, the manual read is decisive).
5. Pre-commit post-edit search recheck — rerun the T1 queries plus queries derived from the final line (its label and distinctive phrase); record the searched state as the working tree (pre-C1); class-exclude the run's own records; disposition anything new.
6. Stage exactly the rule (+ any proven copies); inspect; commit C1 with the D4 title; verify.

   ```bash
   git diff --cached --check                                # expect: no output
   git diff --cached --name-status                          # expect: rule (+ proven copies) only
   git diff --cached -- .agents/rules/global.md             # expect: exactly the one addition
   git log -1 --format='%H%n%s%n%b'                         # expect: rules: title, no attribution trailers
   ```

**Risk/rollback:** the edit is live through symlinks **on save** (D5 note — hence validate before inserting). Abandoning pre-commit: remove the added line immediately. Pre-commit failure: fix the scoped line. Post-landing defect: reviewed revert of C1.
**Success:** C1 exists; structural + semantic checks all pass; propagation matches the landed file list; landing SHA recorded.

### T3 — Landing evidence and the generated-home disposition (progress commit C2b)

**Files:** `docs/progress/backlog-34-loop.md`; read-only installer/home inspection; optional authorized installer run.
**Depends on:** T2.
**Scenarios:** S-009, S-010, S-011.

1. Reconcile the landed change-set with the inventory; confirm the landing is home-free.

   ```bash
   git show --format=oneline --name-status <landing-SHA>   # expect: only D4-approved paths
   git diff --name-only bff00d4                            # expect: no generated home, installer, or managed file
   ls -l ~/.claude/rules/global.md ~/.agents/rules/global.md 2>/dev/null && readlink ~/.claude/rules/global.md ~/.agents/rules/global.md 2>/dev/null
   # record only if the individual rule links resolve to THIS checkout — parent-dir listings prove nothing;
   # either way: symlinked source is not a generated home
   ```

2. Apply D5: default = per-home `inherits-by-regeneration` + `pending` with the actual reason and the exact remaining action (authorized `install.sh --org-repo=…` run + per-home read-back). Only if the operator authorizes in-session: Branch B pre-run checks → dry-run preflight (same overlay args) → foreground run → per-home read-back (`grep -cFx -- "$BULLET"` = 1 inside the `global.md` source block, `BULLET` defined and non-empty per D5), partial results named per home.
3. Finalize D3 sections 2–5: fold in the pre-commit recheck results, promote T1's planned updates to final `updated`/`propagated` **only after verifying the C1 diff contains those exact file changes** (each `propagated` workflow names its location and the reason the existing inline was refreshed), and record the generated-homes decision; commit (C2b): `docs: record #34 landing evidence and generated-home disposition`.

**Risk/rollback:** never hand-repair a home; correct the source or arguments and regenerate via the authorized path.
**Success:** dispositions agree with the landed commit; S-011 supported by clean-diff evidence plus observed read-back or an honest pending record.

### T4 — Conformance closeout (matrix + status + final verification; commit C3)

**Files:** `docs/spec/one-behavior-one-code-path.conformance.md` (new), `docs/spec/one-behavior-one-code-path.md` (status only), `docs/spec/README.md` (row status only), `docs/progress/backlog-34-loop.md`.
**Depends on:** T2, T3.
**Scenarios:** S-001–S-012; Goals G1–G3; all Proposed Surface elements.

1. Run the `spec-conformance` skill against the pinned spec and the landed artifacts. Matrix rows for: G1–G3; S-001–S-012 individually; the seven corollary surface elements (Position, Shape, Obligation, Defect, Remedy, Boundary, Entry-point terms); the disposition surfaces (four workflows, other quoters, generated homes); every Changed-artifacts row — the conditional workflow row conforms by staying empty when all four are `not-propagated`; constraints and non-goals; the buy/reuse-first scan's honest vacuous record. Evidence cites landed `path:line`, SHAs, and decisive validation results. S-011 conforms on the permitted recorded-pending branch — never describe an unobserved regeneration as done.
2. Coverage proof: enumerate the audited set explicitly; `unreconciled: []` only if earned. Any `Diverged`/`Not-built` → record it and stop closeout until corrected or explicitly waived; do not rewrite the contract to match an implementation defect.
3. Apply D6 (status flips, atomic with the matrix):

   ```bash
   tmp=$(mktemp -d) && git show 2a81df8:docs/spec/one-behavior-one-code-path.md > "$tmp/binding" \
     && sed '1,5s/^status: active$/status: draft/' docs/spec/one-behavior-one-code-path.md > "$tmp/reversed" \
     && cmp "$tmp/binding" "$tmp/reversed"; rc=$?; rm -rf "$tmp"
   # expect: rc=0 — producers verified, and the flip is the only spec change vs the binding blob
   git diff -- docs/spec/README.md   # expect: only the #34 row's status cell
   ```

4. Final scope verification and closeout commit C3 — **stage the four closeout files first** (a base diff alone cannot see the still-untracked matrix), then verify the staged set:

   ```bash
   git add docs/spec/one-behavior-one-code-path.conformance.md docs/spec/one-behavior-one-code-path.md docs/spec/README.md docs/progress/backlog-34-loop.md
   git diff --cached --check                    # expect: no output
   git diff --cached --name-status              # expect: exactly the four closeout files
   git diff --cached                             # expect: matrix content, status-only spec/README edits, final record
   git diff --numstat bff00d4 -- .agents/rules/global.md   # expect: 1	0	…global.md (still)
   git diff --name-status bff00d4               # expect: only planned artifacts across the whole change-set
   git status --porcelain=v1 --untracked-files=all   # expect: no output after C3
   ```

   Read every changed markdown file end-to-end; check links and cited ranges resolve at the cited SHAs.

**Risk/rollback:** premature activation or unsupported matrix rows misrepresent completeness — withhold the flip on any audit failure; revert C3 to restore `draft` (the landed rule is unaffected).
**Success:** complete matrix with coverage proof; both statuses `active`; final diff contains nothing unauthorized; clean tree. Push/PR/issue actions remain separately authorized, never part of this plan.

## Task → scenario map

| Task | Scenarios | Responsibility |
|---|---|---|
| T1 | S-001, S-009, S-010, S-011 | Pin the baseline; fresh search; dispositions and home-ownership records |
| T2 | S-001–S-008, S-010, S-011, S-012 | Land the one-line rule; structural + semantic validation; landing half of S-011 |
| T3 | S-009, S-010, S-011 | Landing evidence; generated-home disposition (read-back or pending) |
| T4 | S-001–S-012 (+ Goals, Surface) | Independent audit of every scenario, goal, and surface element; status alignment |

All 12 scenarios have an implementing task and an independent closeout check; no scenario is deferred to an unspecified future run.

## Scenario → validation map

**Layer convention:** *Structural* = command output (diff/cmp/wc/grep); *Semantic* = applying the landed words to a named case; *Discovery* = fresh searches with recorded dispositions; *Distribution* = generated-home provenance (read-back or pending); *Conformance* = the T4 reconciliation. No layer exercises consumer code — this is a rules-text change.

| Scenario | Tasks | Layer | Decisive validation |
|---|---|---|---|
| S-001 | T1, T2, T4 | Structural | `1 0` numstat; correct neighbors; whole-line count ≤ 34; deleting the line restores `bff00d4` bytes |
| S-002 | T2, T4 | Semantic | One shared routine owning every required effect of the same state change |
| S-003 | T2, T4 | Semantic | Entry-point-keyed omission named as the divergence defect |
| S-004 | T2, T4 | Semantic | Deletion directed; per-site updates rejected |
| S-005 | T2, T4 | Semantic | Preview, dry-run, no-op reconciliation stay outside |
| S-006 | T2, T4 | Semantic | Shared helper + caller-selected skip still caught |
| S-007 | T2, T4 | Structural + semantic | Incident-inventory scan: no consumer/product/path/UI noun survives |
| S-008 | T2, T4 | Semantic | CLI/API/scheduler case reads verbatim, no translation |
| S-009 | T1, T3, T4 | Discovery + conformance | Four separate workflow decisions, each with reason and accepted gap (or `propagated <where>`) |
| S-010 | T1, T2, T4 | Discovery | Recorded queries + exits; every hit dispositioned; no-copy finding explicit, never silence |
| S-011 | T1, T2, T3, T4 | Distribution | Landing diff home-free; three `inherits-by-regeneration` rows with observed read-back or honest pending |
| S-012 | T2, T4 | Semantic | Identity-branching inside the routine still barred ("wherever made") |

## Execution index

| Task | Goal | Done when | Key files | Depends on | Size |
|---|---|---|---|---|---|
| T1 | Verify identity and propagation scope | Baseline pinned; search recorded; all surfaces dispositioned; record committed | spec, plan, `global.md`, workflows, `backlog-34-loop.md` | `implementable` verdict | S |
| T2 | Land the canonical corollary | C1 committed; structural + semantic checks pass | `global.md` (+ conditional copies), `backlog-34-loop.md` | T1 | S |
| T3 | Establish shipping evidence | Landing reconciled; home disposition recorded (read-back or pending); C2b committed | `backlog-34-loop.md`, installer (read/optional run) | T2 | S |
| T4 | Audited closeout | Matrix + coverage proof; paired `active` statuses; C3 committed; clean tree | matrix, spec, README, `backlog-34-loop.md` | T2, T3 | M |

**Critical path:** readiness → T1 → T2 → T3 → T4. **Atomic boundaries:** (1) canonical rule + any proven inline syncs in C1; (2) matrix + status flips + final record in C3. No parallel lanes.

## Non-goals

- No new section, heading, or closing-sentence edit in `global.md`; no rewrite of the four existing bullets.
- No first-ever workflow inline of the parent rule; no propagation beyond existing normative copies.
- No consumer-workspace changes, ports, or echoes; no private-overlay edits.
- No vendored `maintainability-review` edits or upstream sync changes.
- No hooks, scanners, tests, or permanent validation scripts.
- No installer implementation change or new installer flag; no hand edits to generated homes.
- No GitHub issue/tracker state changes; no push, PR, or merge as part of this plan (each needs its own authorization).
- No application-code change demonstrating the rule; no unrelated README/index cleanup.

## Open Questions

**None.** The scaffold's one open choice is resolved by D6. Remaining implementation-time observations are gates with defined stop/fallback rules, not design choices:

| Observation | Resolution mechanism |
|---|---|
| Normative copies appeared since the probe | T1 fresh search; synchronize existing copies only, atomically in C1 |
| Installer run authorized? | D5: default pending; Branch B procedure when authorized |
| Candidate wording passes every constraint | T2 structural checks + semantic counterexamples; redraft otherwise |
| Contract still current at implementation | T1 identity checks; stop on drift |

## References

| Reference | Purpose |
|---|---|
| `docs/spec/one-behavior-one-code-path.md` (blob `903516b…` at `2a81df8`) | Binding contract: 12 scenarios, Proposed Surface, Changed artifacts |
| `.agents/rules/global.md:54-63` | Insertion target; verified sibling counts pin the counting method |
| `docs/spec/README.md:20-21` | #34 row (`draft`); #36 `active` precedent |
| `scripts/install.sh:456-558, 566-577, 602-609` | Generator, symlink discovery, three home targets |
| `docs/plans/buy-reuse-first-scan-gate.md`, `docs/plans/model-routing-reeval.md` | Plan conventions (tasks, maps, index, first-safe-task gating) |
| `docs/progress/backlog-25-loop.md` | Dated-decision + contract-maintenance record convention |
| `docs/spec/spec.conformance.md` | Matrix + coverage-proof structure |
| Commit precedents `c15ccaa`, `84abc6f` | Single-bullet single-commit; rule+inline atomic pairing |
| Issue `moonray/repoprompt-workflows#34` | Origin; proposed text = semantic source only |

---

**First safe task:** T1 — pin the contract, run the fresh search, open the record (read-only probes plus one new progress file; no rule edit), strictly after the exact committed spec-and-plan tuple receives an `implementable` verdict from `spec-plan-readiness`. **This plan is not that verdict.**
