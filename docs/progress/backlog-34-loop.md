# Progress — one-behavior-one-code-path (#34)

Dated-decision record per repo convention. Privacy: this repo is public — counts, exit statuses, and public text only.

## Contract identity

- **Branch:** `backlog/34-one-behavior-one-code-path`; remote `origin = github.com/moonray/repoprompt-workflows.git`; base ref `main` at `bff00d4ac068b389429f9176f78ff77ac0cf93ac` (merge-base HEAD↔main, observed).
- **Plan-authoring commit:** `2a81df8` (ancestor of HEAD, verified `git merge-base --is-ancestor` exit 0).
- **Implementation-start HEAD:** epoch start `c7606998f153afea69659043290df3a29d303a07` (= contract commit); search-run HEAD `737ade874759ce22cc53b4e3aa4e9866d73856c8` (c760699 + the Loop coordination-record commit only; clean tree at search time).
- **Spec:** `docs/spec/one-behavior-one-code-path.md` — blob `903516b1d5146d9981907f4da8a5dbcddb342ad8` (verified at HEAD via `git rev-parse HEAD:…` and in worktree via `git hash-object`).
- **Plan:** `docs/plans/one-behavior-one-code-path.md` — blob `83f5376255099ee05a0e2b3811abef42acfa3e09` (same dual verification). **Matches the readiness-approved tuple** `rpw-34/spec=903516b/plan=83f5376/cc=c760699` (deterministic gate + 3-lane oracle group `2898E805`, unanimous `implementable`, 2026-12-27).
- **Rule baseline:** `.agents/rules/global.md` byte-identical to `bff00d4` (`git diff --exit-code bff00d4 HEAD -- .agents/rules/global.md` → 0). Section pinned at lines 54–63; whole-line word counts 58–61 = 32/23/29/34 (pins the D1 counting method).
- **Rules landing SHA:** `55d34cbce6d5b0cfdec2be333c2f64582ffcfae9` (C1 — verified in the landing-evidence reconciliation below).

### Decision — fresh search (2026-12-27)

- **Searched revision:** HEAD `737ade8`, clean tree (`git status --porcelain=v1 --untracked-files=all` empty). Scope: repo root, hidden + ignored files included, `.git` excluded (`rg --hidden --no-ignore -i --line-number --fixed-strings --glob '!.git'`).
- **Submodule:** `git submodule status --recursive` → `57546260929473d4e0d1c1bb75297be2fdfa1949 .agents/skills/.anthropic-skills-skill-creator` — materialized (no `-` prefix); no unread scope limit. No hits originated inside it.
- **Queries and per-query results** (all fixed-string, case-insensitive; every query exited 0 = hits):

| # | Query | Exit | Hits (path:line) |
|---|---|---|---|
| 1 | `Minimalism and Economy` | 0 | `.agents/rules/global.md:54`; `docs/spec/one-behavior-one-code-path.md:11,17,23,33,40,45,106`; `docs/plans/one-behavior-one-code-path.md:8,22,48,111,146,255,272` |
| 2 | `Smallest sufficient change` | 0 | `.agents/rules/global.md:58`; `docs/spec/one-behavior-one-code-path.md:34`; `docs/plans/one-behavior-one-code-path.md:22,255`; `docs/progress/backlog-17-loop.md:33`; `docs/progress/backlog-19-loop.md:30` |
| 3 | `no speculative features` | 0 | `.agents/rules/global.md:58`; `docs/plans/one-behavior-one-code-path.md:111,255` |
| 4 | `Reuse before create` | 0 | `.agents/rules/global.md:59`; `docs/spec/one-behavior-one-code-path.md:11,33,34,47,112`; `docs/plans/one-behavior-one-code-path.md:8,22,24,38,194,246,256,272,295`; `docs/progress/one-behavior-one-code-path-loop.md:27` |
| 5 | `reuse/distinctness bar` | 0 | `.agents/rules/global.md:59`; `docs/plans/one-behavior-one-code-path.md:111,256` |
| 6 | `Net complexity down` | 0 | `.agents/rules/global.md:60`; `docs/spec/one-behavior-one-code-path.md:34`; `docs/plans/one-behavior-one-code-path.md:22,256` |
| 7 | `thermo-nuclear lens` | 0 | `.agents/rules/global.md:60`; `docs/plans/one-behavior-one-code-path.md:111,256`; `docs/spec/deep-review.md:13,26,42,73,74,123,124,205`; `.agents/skills/maintainability-review/SKILL.md:6` |
| 8 | `Economy of context and tokens` | 0 | `.agents/rules/global.md:61`; `docs/spec/one-behavior-one-code-path.md:34`; `docs/plans/one-behavior-one-code-path.md:22,74,257` |
| 9 | `prefer the cheapest faithful tool and layer` | 0 | `.agents/rules/global.md:61`; `docs/plans/one-behavior-one-code-path.md:111,257` |
| 10 | `smallest, most direct, most reusable` | 0 | `.agents/rules/global.md:56`; `docs/plans/one-behavior-one-code-path.md:111,258` |

- **Workflow-inline check:** `rg -n -i 'Minimalism and Economy|Reuse before create' .agents/workflows/` → **exit 1, no matches** — zero workflow inline copies of the section (matches the spec-time finding).
- **Phrase-to-source verification:** each distinctive phrase resolves to its intended source line at the pinned base — `no speculative features` → bullet 1 (:58), `reuse/distinctness bar` → bullet 2 (:59), `thermo-nuclear lens` → bullet 3 (:60), `prefer the cheapest faithful tool and layer` → bullet 4 (:61), `smallest, most direct, most reusable` → intro (:56). No substitutions needed.
- **No ignored/private-path hits occurred; no private content is recorded** (public repo).

**Hit dispositions (every hit dispositioned):**

| Hit | Class | Disposition |
|---|---|---|
| `.agents/rules/global.md:54,56,58–61` | Canonical | `updated .agents/rules/global.md` (at C1) — observed copy with planned update; final label promoted in the landing-evidence record after the C1 diff is verified |
| `docs/spec/one-behavior-one-code-path.md` | Run's own spec | `excluded` — quotes the section by necessity (binding contract text) |
| `docs/plans/one-behavior-one-code-path.md` | Run's own plan | `excluded` — committed plan quotes every query; expected hit per D2 |
| `docs/progress/one-behavior-one-code-path-loop.md:27` | Run's own coordination record | `excluded` — Loop operational artifact quoting the constraint text |
| `docs/progress/backlog-17-loop.md:33`, `docs/progress/backlog-19-loop.md:30` | Historical progress records | `excluded` — class-level: constraint echoes in landed runs' records, descriptive not normative |
| `docs/spec/deep-review.md:13,26,42,73–74,123–124,205` | Descriptive reference | `excluded` — references the thermo-nuclear lens by name as its vendored maintainability lens; carries no Minimalism-section text |
| `.agents/skills/maintainability-review/SKILL.md:6` | Vendored / externally managed | `excluded` — upstream-owned, sync-script-managed; term-level title match only; never hand-edited |

**Finding:** the sole normative copy of the Minimalism and Economy section is `.agents/rules/global.md`. No other normative copy exists anywhere in the repo (including hidden and ignored paths); zero workflow inlines.

### Decision — propagation dispositions

| Surface | Disposition | Both facts / reason |
|---|---|---|
| `.agents/workflows/Spec.md` | `not-propagated` | (a) the section ships with zero workflow inline copies today (workflow check exit 1) and adding its first inline is out of scope for this issue — its bite reaches Spec runs through Spec's own minimal-contract discipline; (b) accepted delivery gap: workflow-only runtimes (RPCE loads workflows only) do not see the corollary until the rules surface loads — true of the entire parent rule today, accepted on that precedent |
| `.agents/workflows/Test.md` | `not-propagated` | Same both facts — reaches Test runs through the no-low-value-tests gate, not verbatim inlines |
| `.agents/workflows/Loop.md` | `not-propagated` | Same both facts — reaches Loop runs through the smallest-plan-aligned-change step |
| `.agents/workflows/Deep-Review.md` | `not-propagated` | Same both facts — its inlines are Git Safety only (`Deep-Review.md:40`); the maintainability lens it references is vendored upstream |
| Backlog / Backlog-Overseer workflows (unnamed by the issue; searched for completeness) | `not-propagated` | Same both facts — no hits in the all-workflows check; they inline neither the section nor any bullet |
| Other quoters found by fresh search | none normative | All hits dispositioned in the fresh-search table above; every non-canonical hit is descriptive/historical/vendored — `excluded` with class-level reasons |
| Installer-generated homes | `inherits-by-regeneration` | Rows below (D5) |

**Observed copies with planned updates:** `.agents/rules/global.md` only. Final `updated`/`propagated` labels are promoted in the landing-evidence record (T3) after the C1 diff is verified to contain exactly that change.

### Decision — generated homes (D5 default: recorded-pending)

| Home | Disposition | Closeout state |
|---|---|---|
| `~/.codex/AGENTS.md` | `inherits-by-regeneration` | `pending` — rules-only repository change; machine-local installer invocation outside the implementation run's authorized git scope; next authorized `bash scripts/install.sh --org-repo=<org-repo>` run regenerates it; read-back then required |
| `~/.config/opencode/AGENTS.md` | `inherits-by-regeneration` | `pending` — same reason and remaining action |
| `${PI_CODING_AGENT_DIR:-~/.pi/agent}/AGENTS.md` | `inherits-by-regeneration` | `pending` — same reason and remaining action |

Installer ownership verified at `737ade8`: `generate_runtime_rules` (`scripts/install.sh:456`) merges sources verbatim under `<!-- source: -->` banners (`:522`) with marker `repoprompt_managed: true` (`:479`); three generated targets at `:603` (codex), `:606` (opencode), `:609` (pi, honoring `PI_CODING_AGENT_DIR`). No hand edit to any generated home appears in this change-set (verified at T3 against the landed diff).

### Decision — landing wording (2026-12-27, C1 = `55d34cb`)

**Final landed line** (`.agents/rules/global.md:60`, immediately after Reuse-before-create at :59):

```markdown
- One behavior, one code path: route same-state-change entry points through one shared routine owning every required effect; entry-point-keyed choices that skip any, wherever made, silently fork the behavior; delete them, never update each.
```

**Whole-line word count:** 34 (`sed -n '60p' | wc -w` — at the sibling cap, like `Economy of context and tokens`; text-only count 33). **Em-dashes:** 0. Validated before insertion (symlink liveness: the file is live for linked consumers on save). D1 preferred candidate adopted unchanged.

**Clause trace:** Obligation (S-002) = "route same-state-change entry points through one shared routine owning every required effect"; Defect + drift (S-003) = "entry-point-keyed choices that skip any … silently fork the behavior"; Location-agnostic (S-012) = "choices … wherever made"; Remedy (S-004) = "delete them, never update each"; Boundary (S-005) = "same-state-change"; Altitude (S-007/S-008) = entry points / routine / effects / choices only.

**Semantic counterexample review** (reasoned from the landed words; keyword presence alone insufficient):

| Scenario | Case | Quoted landed words | Reading | Result |
|---|---|---|---|---|
| S-002 | Entry points share code but the shared routine does not own every required effect | "through one shared routine owning every required effect" | Mere code sharing does not satisfy the rule — ownership of every required effect is the obligation | PASS |
| S-003/S-006 | Shared routine; some call sites pass a choice that skips a required effect | "entry-point-keyed choices that skip any … silently fork the behavior" | Named as the divergence defect; "any" binds to "every required effect" from the obligation clause; drift conveyed by "silently fork" | PASS |
| S-012 | Per-site choices deleted; entry-point identity passed in; the routine branches on it to skip the same effect | "choices … wherever made" | The relocated choice is still keyed to the invoking entry point — still barred | PASS |
| S-004 | Divergence addressed by updating/reconciling each per-site choice | "delete them, never update each" | Deletion-only remedy; per-site updates rejected | PASS |
| S-004 companion | Choices deleted but callers apply the required effects themselves | "one shared routine owning every required effect" | Caller-side application leaves the ownership obligation unmet — equally rejected; the one routine decides and applies | PASS |
| S-005 | Preview/dry-run variant alongside the real operation; initial no-op reconciliation | "same-state-change entry points" | Distinct operations are not entry points to the same state change — not reached; their effect differences are operation semantics | PASS |
| S-008 | CLI subcommand, API endpoint, scheduler event share one dismissal routine; two pass skip-cleanup | whole line | Obligation, defect, remedy apply verbatim — no term requires translation from a UI idiom | PASS |
| S-007 | Incident-inventory scan (panel, close button, outside click, Escape, restore-on-load, consumer identifiers/product names/paths) | whole line | No consumer, product, path, or UI noun survives; sweep's only hit was the substring "ui" inside "required" (req-**ui**-red) — re-verified by re-running `grep -o -i -E '[a-z]*ui[a-z]*'` on line 60, output exactly `required`; heuristic false positive, the manual read is decisive | PASS |

**Pre-commit post-edit search recheck** (run on the working tree before C1 — HEAD did not yet contain the bullet; run's own records class-excluded): all ten T1 queries rerun with totals 18/7/5/18/5/5/15/6/5/5 hits and zero hits beyond canonical + known classes + run's own records; derived query `One behavior, one code path` → 9 hits with one beyond known classes — `docs/spec/README.md:21` (spec-index title row landed by the spec run) → **`excluded`** (run's own index row, descriptive title reference); derived query `entry-point-keyed choices` → 9 hits, zero beyond known; workflow recheck for the new wording → exit 1, no matches. **Retention limit (recorded honestly):** that pre-commit pass captured aggregate totals only — per-query `rg` exit statuses were not separately observed, so it is not invocation-bound per-query evidence.

**Post-landing closeout recheck (fresh, invocation-bound; 2026-12-27, HEAD `55871d2`, clean tree).** Same scope as the fresh search (repo root, hidden + ignored in, `.git` excluded). Per-query `rg` exit and per-file hit counts:

| Query | Exit | Hits | Per-file distribution |
|---|---|---|---|
| `Minimalism and Economy` | 0 | 18 | spec ×7, plan ×7, backlog-34-loop ×3, global.md ×1 |
| `Smallest sufficient change` | 0 | 7 | plan ×2, spec ×1, backlog-34-loop ×1, backlog-19 ×1, backlog-17 ×1, global.md ×1 |
| `no speculative features` | 0 | 5 | backlog-34-loop ×2, plan ×2, global.md ×1 |
| `Reuse before create` | 0 | 18 | plan ×9, spec ×5, backlog-34-loop ×2, coordination doc ×1, global.md ×1 |
| `reuse/distinctness bar` | 0 | 5 | backlog-34-loop ×2, plan ×2, global.md ×1 |
| `Net complexity down` | 0 | 5 | plan ×2, spec ×1, backlog-34-loop ×1, global.md ×1 |
| `thermo-nuclear lens` | 0 | 15 | deep-review.md ×8, backlog-34-loop ×3, plan ×2, vendored SKILL.md ×1, global.md ×1 |
| `Economy of context and tokens` | 0 | 7 | plan ×3, backlog-34-loop ×2, spec ×1, global.md ×1 |
| `prefer the cheapest faithful tool and layer` | 0 | 5 | backlog-34-loop ×2, plan ×2, global.md ×1 |
| `smallest, most direct, most reusable` | 0 | 5 | backlog-34-loop ×2, plan ×2, global.md ×1 |
| `One behavior, one code path` | 0 | 12 | plan ×5, backlog-34-loop ×3, spec ×2, spec README ×1, global.md ×1 |
| `entry-point-keyed choices` | 0 | 13 | plan ×6, backlog-34-loop ×4, spec ×2, global.md ×1 |
| workflows check (`Minimalism and Economy|Reuse before create|One behavior, one code path|entry-point-keyed` over `.agents/workflows/`) | 1 | 0 | no matches |

Every hit falls in an already-dispositioned class: canonical `global.md`, this run's own records (spec, plan, backlog-34-loop, coordination doc, spec-README index row), historical echoes (backlog-17/19), descriptive lens references (deep-review.md), vendored skill (SKILL.md). **Zero hits beyond known classes; zero workflow inlines; no new dispositions required.** The canonical `global.md` hits for the new wording (`:60` label + phrase) are the landed corollary itself.

### Decision — landing evidence reconciliation (2026-12-27)

- **C1 `55d34cb` contents verified:** exactly `.agents/rules/global.md`, one insertion. The T1 planned update promotes to final: **`updated .agents/rules/global.md:60`** — the only normative copy, updated in the landing commit. No `propagated` rows (no existing workflow or other inline copy exists to refresh).
- **Whole change-set vs `bff00d4`** at this point: `global.md`, the spec + its README row (spec run), the plan (planning run), `docs/progress/backlog-34-loop.md` (C2a), `docs/progress/one-behavior-one-code-path-loop.md` (C0, Loop operational artifact) — **no generated home, no installer file, no managed file** anywhere: landing is home-free.
- **Structural evidence (all at C1):** numstat `1 0`; neighbors :59/:60/:61 = Reuse / new bullet / Net; whole-line count 34; em-dash count 0; label occurs once; deleting line 60 restores `bff00d4` bytes exactly (cmp rc=0, 29030 = 29030 bytes, checked temp files).

### Decision — generated homes, finalized (2026-12-27)

Landing half of S-011 satisfied by the verified home-free diff above. Closeout half: all three homes **`pending`** as recorded in the D5 table — rules-only repository change; machine-local installer invocation outside this run's authorized git scope; remaining action = the next authorized canonical install (`bash scripts/install.sh --org-repo="<org-repo path>"`) plus per-home read-back (`grep -cFx -- "$BULLET"` = 1 inside the `global.md` source-banner block). No unobserved regeneration is claimed as done.

**Symlink observation (source visibility, not regeneration):** `~/.claude/rules/global.md` and `~/.agents/rules/global.md` each resolve (individually read-linked) to this checkout's `.agents/rules/global.md` — the landed bullet has been live for these linked consumers since the working-tree save (before C1 existed; D5 operational note). These are links to the canonical source, not generated homes; they are excluded from hand-editing concerns by construction.

### Decision — spec status alignment (D6, 2026-12-27)

Flipped only after the conformance audit reconciled (`unreconciled: []`), atomically with the matrix in C3: `status: draft` → `status: active` in `docs/spec/one-behavior-one-code-path.md` frontmatter, and `draft` → `active` in only the #34 row of `docs/spec/README.md`.

- **Rationale:** lifecycle metadata reflecting landed reality (root AGENTS.md "status reflects reality"; #36 `active` precedent). Not permission to amend scenarios, Proposed Surface, or Changed artifacts — those bytes are untouched.
- **Byte-proof:** reversing the status line restores the binding spec exactly — `cmp` of `git show 2a81df8:docs/spec/one-behavior-one-code-path.md` vs `sed '1,5s/^status: active$/status: draft/'` of the flipped file → rc=0, 17201 = 17201 bytes (checked temp files). README diff touches only the #34 row's status cell.
- **Blobs:** binding `903516b1d5146d9981907f4da8a5dbcddb342ad8` → post-flip `53e70ef8d7d5608847e3508c8268e96b816a42ad` (spec); README → `65376a187598e62362110fe42bcaf3d32b7ce334`.

### Closeout

- **Commits (local; never pushed):** C2a `478777e` (record open), C1 `55d34cb` (rule landing), C2b `55871d2` (landing evidence), C3 = "docs: close out #34 spec conformance" (matrix + status flips + final record — identified by title; a commit cannot contain its own SHA). Operational artifacts outside the plan's commit set, disclosed: C0 `737ade8` + `59bc70b` (Loop coordination record at the brief-disclosed path `docs/progress/one-behavior-one-code-path-loop.md`).
- **Conformance matrix:** `docs/spec/one-behavior-one-code-path.conformance.md` — `unreconciled: []`, audited set enumerates all scenarios, surface elements, artifacts, constraints, non-goals.
- **Remaining authorized actions (Backlog-owned, not performed):** publication/PR to main, landing, issue status/labels/close (never `Closes #34` added by this run), replacement, cleanup. Push is separately gated; if work is later pushed, the CI run is observed to terminal state before done is claimed.
- **Generated homes:** remain `pending` regeneration (rows above); the recorded remaining action is the next authorized canonical install + per-home read-back.
