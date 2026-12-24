# Plan: stale-artifact-counts (rpw#37)

Base: `backlog/37-stale-artifact-counts` @ `d5ab7a3`. Spec: `docs/spec/stale-artifact-counts.md` @ `b652797` (blob `6d17e2cf`). Plan: this file.

Conventions: the maintained docs carry no test suite of their own — every scenario's lowest faithful layer is manual verification per root `AGENTS.md` "Verifying changes" (end-to-end read, grep with exact success criteria, `ls`/`git`-derived counts, `git diff`). (The repo does keep `node --test`-style tests for the hook scripts — irrelevant to this doc-only change; recorded as an observation in T7.) Line numbers are pinned at base `d5ab7a3`; once edits shift lines, locate each claim by its quoted text. A grep that must find nothing exits 1 with no output; exit 2 is a validation failure. Never execute `scripts/install.sh` — any mode, including `--dry-run`, against a real home; S-005 is a read-through of function bodies and call sites. The on-disk inventory and the installer are fixed inputs: defects discovered in them are recorded and handed off, never fixed here.

Shared setup (run from the implementing worktree root):

```bash
DOCS=(README.md AGENTS.md .agents/hooks/README.md .agents/slash/README.md \
      .agents/workflows/README.md .agents/skills/README.md docs/README.md)
BASE=d5ab7a3
```

## Summary

Drop the stale inventory numerals, complete the enumerations they pointed to, and reconcile the install-behavior claims against a fresh `scripts/install.sh` read-through. Ratified rule governs every count fix: drop the numeral or derive it from the adjacent complete enumeration — a numeral is re-stated only where load-bearing with no enumeration adjacent; "twelve" is not the fix for "eleven". Five of the seven maintained docs get line-local edits; all seven are audited; the conformance matrix records every outcome including clean results. One revertible commit per task.

## Current state (verified at base)

Stale inventory claims:

| Location (base) | Claim | Disk truth |
|---|---|---|
| `README.md:3` | "Five orchestrated **workflows**" | six ship |
| `README.md:19` + table `:21-27` | "The five workflows:" + five rows | six; `Backlog-Overseer` missing |
| `README.md:72` | picker sentence names five | six |
| `README.md:168-170` | "Five RPCE workflows" / "Seventeen reusable skills" / four-command slash row | six / 18 dirs / five commands |
| `AGENTS.md:3,11-13` | "five **workflows** … seventeen **skills**", five-workflow list, "seventeen skills", four-file slash list | six / 18 / six / five |
| `.agents/hooks/README.md:28` | "Two are reminders rather than hard gates" — no longer matches the Scripts table's Kind column, which classifies per script (reminders, gates, a reminder + Stop-gate mix, and a filer) | a count claim the table renders moot |
| `.agents/hooks/README.md:109` | "delete those eleven symlinks" | the manual loop at `:70` links 12 |
| `.agents/slash/README.md:9-12,23` | four-row table + "ships four commands" | `session-end.md` also ships |
| `docs/README.md:5` | "the five workflows" | six |

Verified clean at spec time (audit still records them): `.agents/workflows/README.md` (six-row table) and `.agents/skills/README.md` (18-row table, no numerals).

Install-behavior gaps vs `scripts/install.sh` (621 lines, fixed input) — the "What it links" list `README.md:58-66`, org-repo section `:103`, installer layout row `:174`, and `AGENTS.md:17` omit behaviors the script performs: rules generated into `~/.config/opencode/AGENTS.md` and `${PI_CODING_AGENT_DIR:-$HOME/.pi/agent}/AGENTS.md` (Codex's `~/.codex/AGENTS.md` is named at `:65`); the global Codex hooks layer `~/.codex/hooks.json` (`register_codex_global`, `:254-349`); the opencode plugin registration `~/.config/opencode/opencode.jsonc` (`register_opencode_global`, `:355-391`); org-overlay workflows linked into the RPCE Workflows dir (`:545-547`).

Findings beyond the spec's named set (verified during planning):

1. `README.md:213` compat Hooks row, opencode cell — `.opencode/plugins/*.mjs` is factually wrong: opencode 2.x loads plugin packages and rejects bare `.mjs` paths (`.agents/hooks/README.md:42`, `scripts/install.sh:355-391`). In scope as a wiring claim; the Codex cell (`.codex/hooks.json`) is incomplete but not wrong and stays.
2. `README.md:74` — "Codex/opencode activate automatically when working in this repo" understates: the installer maintains global layers for every repo.
3. `README.md:114` — "Fully manual (what the flag automates)" shows only the rules-overlay loop; the flag also links org workflows and auto-links the conventional style guide.
4. `.agents/hooks/README.md:59` — the blanket "Each merge is safe … `--dry-run` / `--uninstall` honored" claim is contradicted by the Codex uninstall branch (see the defect note in T6).
5. `.agents/hooks/README.md:53` "All three generated files" is accurate and stays (S-004 keeps accurate claims).
6. Verified false and excluded (planning artifacts, do not reintroduce): a claimed spec typo `spec-conformance-bate` — the real blob `6d17e2cf` contains no such string; and a claimed manual-block gap for `doc-freshness-reminder` under the anchored edit matcher — the block already mirrors `register_claude_settings`' regs (`.agents/hooks/README.md:86,93` vs `scripts/install.sh:159,165`).

## Tasks (ordered)

### T1 — Baseline: worktree, inventory, installer read-through (read-only)

**Scenarios:** grounds S-001–S-006. **Files:** none. **Depends on:** nothing — first safe task.

Confirm identity, pin the pre-implementation head, and prove the inputs are the pinned ones:

```bash
git branch --show-current                                  # backlog/37-stale-artifact-counts
git status --porcelain                                     # empty
git merge-base --is-ancestor d5ab7a3 HEAD                  # true
git merge-base --is-ancestor b652797 HEAD                   # true
git diff --exit-code b652797 HEAD -- docs/spec/stale-artifact-counts.md   # spec unchanged since its commit
git diff --exit-code d5ab7a3 HEAD -- "${DOCS[@]}" scripts/install.sh     # docs + installer unchanged since base — pinned line numbers valid
START=$(git rev-parse HEAD)
```

If the docs/installer diff is non-empty (a later landing touched them), re-audit every affected claim before using the pinned line numbers.

Derive inventory membership both ways and cross-check (compare by member, not just totals; the tracked sets catch a checkout that is incomplete — e.g. an uninitialized sparse submodule — where plain `ls` would silently undercount):

```bash
git ls-files -- .agents/hooks | grep -E '\.py$'
git ls-files -- .agents/slash | grep -E '\.md$' | grep -v 'README\.md$'
git ls-files -- .agents/workflows | grep -E '\.md$' | grep -v 'README\.md$'
git ls-files -s .agents/skills/skill-creator                # mode 120000 (tracked symlink)
ls -1d .agents/skills/*/                                   # 18 dirs on disk; the hidden submodule backing dir is not a skill
```

Expected at base: 12 hooks, 5 commands, 6 workflows, 18 skills. If the checkout disagrees with the tracked sets, resolve which is incomplete before editing; if the tracked inventory itself differs from the spec's baseline (a legitimate landing), the disk wins — use the verified branch inventory and record the difference; never create or delete an artifact to match a doc.

Read `scripts/install.sh` end to end and classify every numeral and install-list occurrence across `"${DOCS[@]}"` as: inventory claim, complete install claim, illustrative subset/example, or unrelated prose. Build the per-section behavior baseline for T6 (trace source/flag → function → destination → preview/removal behavior). Inspect `.agents/slash/session-end.md` before writing its table row in T3.

**Success:** clean tree on the named branch, ancestry + unchanged-input checks pass, tracked and on-disk inventories agree on membership, per-doc and per-section baselines recorded (including clean outcomes).

### T2 — Hooks README (S-001)

**Files:** `.agents/hooks/README.md`. **Depends on:** T1. Independent of T3/T4.

- `:109` — the removal note derives from the manual block's own symlink enumeration: drop "eleven" ("delete those symlinks" / "the symlinks linked above"), no replacement total. Keep the `--uninstall` alternative and the matching-entries clause; T6 verifies that clause's claims.
- `:28` — delete the "Two are reminders rather than hard gates …" sentence (the Scripts table's Kind column carries the classification; "Known limits" already restates the closeout backstop). Do not replace it with a category count. The spec also permits restating by naming scripts — dropping is the minimal choice.

**Validation:**

```bash
grep -nE 'eleven|Two are reminders' .agents/hooks/README.md          # empty (exit 1)
LOOP=$(sed -n '/^for s in /p' .agents/hooks/README.md)
for f in .agents/hooks/*.py; do n=$(basename "$f" .py)
  grep -q "^| \`$n.py\`" .agents/hooks/README.md || echo "MISSING-TABLE $n"
  printf '%s' "$LOOP" | grep -qw "$n" || echo "MISSING-LOOP $n"; done  # no MISSING lines
git diff "$START" -- .agents/hooks/README.md                         # claim-local hunks only
```

**Success:** stale greps empty; every shipped hook appears exactly once in the Scripts table and once in the manual loop; removal wording carries no numeral.

### T3 — Slash README (S-002)

**Files:** `.agents/slash/README.md`. **Depends on:** T1. Independent of T2/T4.

- `:9-12` — append a `session-end` row in the same three-column shape, linked to `session-end.md`; derive the "Use when" cell from the command's own frontmatter `description` and cross-check `docs/spec/session-end.md` — do not infer from the filename.
- `:23` — drop the "This repo ships four commands: …" sentence (keep the extraction note in the same blockquote; the table is the complete set).

**Validation:**

```bash
for f in .agents/slash/*.md; do n=$(basename "$f" .md); [ "$n" = README ] && continue
  grep -q "^| \`$n\`" .agents/slash/README.md || echo "MISSING $n"; done   # no MISSING lines
grep -n 'ships four' .agents/slash/README.md                          # empty
```

**Success:** table covers every shipped command exactly once; no ships-N sentence; the new row's text agrees with `session-end.md`.

### T4 — Root README and AGENTS.md workflow claims (S-003)

**Files:** `README.md`, `AGENTS.md`. **Depends on:** T1. Independent of T2/T3.

- `README.md:3` — drop "Five" (fix capitalization only). `:19` — count-free heading ("The workflows:"). `:21-27` — append a `Backlog-Overseer` row after `Backlog`: one sentence consistent with `.agents/workflows/README.md`'s row (v2 of Backlog on the RPCE overseer substrate; dispatches issues to worktree-isolated Loop lanes; wake + idle-wake backstop replaces polling, full v1 fallback when unverified). `:72` — the picker sentence names all six. `:168` — drop "Five".
- `AGENTS.md:3` — drop the workflow numeral. `:11` — drop "five" and append `Backlog-Overseer` to the enumeration (use the file's own naming conventions — display names like `Deep Review` in the root table, stems like `Deep-Review` in layout lines). Edit `AGENTS.md` only; `CLAUDE.md` is a symlink to it.

**Validation:**

```bash
grep -nEi '(five|5) (orchestrated )?(RPCE )?\**workflows' README.md AGENTS.md   # empty
for w in Spec Test Loop 'Deep Review' Backlog Backlog-Overseer; do
  c=$(grep -cF "| \`$w\` |" README.md); [ "$c" = 1 ] || echo "ROW $w x$c"; done  # each exactly once
for w in Spec Test Loop 'Deep Review' Backlog Backlog-Overseer; do
  grep 'workflows picker' README.md | grep -qw "$w" || echo "MISSING picker: $w"; done
for w in Spec Test Loop Deep-Review Backlog Backlog-Overseer; do
  grep '^- `.agents/workflows/`' AGENTS.md | grep -qw "$w" || echo "MISSING list: $w"; done   # no MISSING lines
```

**Success:** every complete workflow listing covers all six T1 members exactly once (table, picker, AGENTS line); no replacement numeral anywhere.

### T5 — Residual inventory sweep (S-004)

**Files:** `README.md`, `AGENTS.md`, `docs/README.md` certain; the other four docs only if the sweep finds a claim. **Depends on:** T2–T4 (shared root files; re-checks their results so T6 works on settled files).

- `README.md:169` — drop "Seventeen" (keep the `skill-creator` provenance parenthetical). `:170` — complete the slash row with `/session-end`.
- `AGENTS.md:3,12` — drop "seventeen". `:13` — complete the slash file list with `session-end.md`.
- `docs/README.md:5` — "the five workflows" → "the workflows". Leave the unrelated "All indexed specs are `implemented`" sentence alone (non-count staleness is out of scope).
- Re-read `.agents/workflows/README.md` and `.agents/skills/README.md` against T1 — expected clean, record the outcome, change nothing unless the audit finds a contradiction.
- Sweep all seven docs for claims not identified at spec time; judge each hit — illustrative subsets and examples are not inventory claims.

**Validation:**

```bash
grep -nEi 'seventeen|(five|5) (RPCE )?workflows' "${DOCS[@]}"                   # empty
grep -nEi '\b(four|five|six|eleven|seventeen|twelve|eighteen)\b|\b(5|6|12|17|18)\b' "${DOCS[@]}"
# audit aid, not an expected-empty gate: every hit judged + recorded (replacement numerals are the
# target; accurate load-bearing numerals like hooks:53 "All three generated files" stay)
```

**Success:** no inventory claim contradicts the disk; any surviving numeral is accurate and load-bearing with no adjacent enumeration; accurate claims and unrelated prose unchanged; per-doc outcomes kept for T7.

### T6 — Install-claim reconciliation (S-005)

**Files:** `README.md`, `AGENTS.md`, `.agents/hooks/README.md` certain; the other docs only on a demonstrated mismatch. **Depends on:** T5 (same files; keeps hunks claim-local).

Re-read `scripts/install.sh` immediately before editing; compare claim-by-claim, following function bodies (including exception branches), not the header comment. Section outcomes:

| Section | Required outcome |
|---|---|
| `README.md:58-66` "What it links" | Distinguish scan-driven symlinks, generated rules, and runtime registrations. Add the opencode + pi generated-rules destinations beside Codex's (generated from the public core `global.md` plus eligible org overlay rules — not arbitrary public markdown — with the `repoprompt_managed` marker and conflict/uninstall qualifications preserved; name `PI_CODING_AGENT_DIR` for pi). The global Codex hooks layer `~/.codex/hooks.json` (say subset — it wires 9 of the 12 scripts; no Codex wiring for `delegation-reminder`, `design-drift-reminder`, `decision-filing`). The plugin package → the `plugin` array in `~/.config/opencode/opencode.jsonc` (plain-JSON merge only). `--org-repo`: `<org>/.agents/rules/*.md` (excl. README/global) → both rules homes and `<org>/.agents/workflows/*.md` (excl. README) → the RPCE Workflows dir. Keep the existing bullets and the style-guide pointer. |
| `README.md:74` activation | Name the global Codex layer (one-time `/hooks` trust) and the opencode global plugin registration; keep the restart guidance. |
| `README.md:103` org-repo | Name every org-repo source: rules overlay, workflows, and the conventional `docs/style-guide.md` (an explicit `--style-guide` overrides). Drop "Nothing else in the org repo is touched;" — keep the org-private skills/commands ownership clause. |
| `README.md:126-158` Custom style guide | Audit its claims: the org conventional-path auto-link is gated on the resolved `STYLE_GUIDE` variable being empty — a nonempty `STYLE_GUIDE` env also prevents the fallback, not just the absence of the flag; explicit flag wins over env (`scripts/install.sh:23,57-59,585-587`). Correct minimally if the read-through deems the current wording an install-behavior mismatch. |
| `README.md:114` manual block | Qualify "Fully manual (what the flag automates)" as the rules-overlay portion only. |
| `README.md:174` installer row | Name generated rules (three destinations), global Codex hooks, opencode plugin registration, org rules + org workflows, style guide. |
| `AGENTS.md:17` installer row | Expand "registers hook settings" to name Claude settings + Codex global layer + opencode plugin; add org workflows to the `--org-repo` clause. |
| `README.md:213` compat Hooks row | Opencode cell only: the plugin package + `opencode.jsonc` registration. Codex cell unchanged (not wrong); Commands and Rules rows verified accurate; tier/support-level wording untouched (#39). |
| `.agents/hooks/README.md:57-61` Automatic | Destinations already correct — narrow the `:59` blanket merge-safety claim so no preview/removal promise contradicts the script: name the two verified Codex behaviors (uninstall path runs before any dry check — `--dry-run --uninstall` can delete `~/.codex/hooks.json` for real, discarding any unrelated top-level config in that file; with foreign entries remaining, removals are reported but not persisted) and the opencode plain-JSON limit (a non-plain-JSON config is left untouched with a manual hint, `install.sh:375`). Manual block verified to mirror regs — no edit; T2's removal-note edit keeps its `--uninstall` claims within what the read-through verifies for the Claude registrations. |
| slash/skills/workflows README discovery sections | Expected no edit — verify against call sites and record per-section outcomes with reasons: slash `:14-25` (the `:16` discovery paragraph is accurate but the example is not a complete installer inventory — the installer links both `~/.claude/commands` **and** `~/.agents/slash`, and the latter is not a native Claude commands dir); skills `:30-52` (RPCE's catalog scans `.agents/skills` for every backend; Claude Code natively reads `.claude/skills` — the section already says both); workflows `:18-36` (RPCE destination + complete manual example). |

**Leave unchanged and record in the matrix:** `README.md:55` uninstall comment (accurate shorthand — uninstall does remove the symlinks and repo files stay untouched; it is not presented as a complete list, so the spec's completeness rule doesn't bite); `README.md:212` Rules row (accurate); the compat Codex cell (above); `.agents/hooks/README.md:53` "All three generated files" (accurate); `.agents/hooks/README.md:118` old `.mjs` path (non-count, outside the install sections — record-only); the skills README's Claude-discovery wording (runtime behavior, not an installer claim — record-only).

**Defects to record and hand off (never fix here):** `register_codex_global`'s uninstall branch (`scripts/install.sh:254-349`, verified) runs before any dry check — `--dry-run --uninstall` can delete `~/.codex/hooks.json` for real (whole-file deletion also discards any unrelated top-level config in that file) — and when foreign entries remain it reports removals without persisting them. The hooks README `:59` claim is corrected (doc side); the script defect is handed off in the matrix.

**Validation (scoped to sections — a whole-file grep can be satisfied by already-correct cells elsewhere):**

```bash
WIL=$(sed -n '/^What it links/,/^\*\*Your organization repo/p' README.md)
for s in '.config/opencode/AGENTS.md' '.pi/agent/AGENTS.md' '.codex/hooks.json' 'opencode.jsonc' '<org>/.agents/workflows'; do
  printf '%s' "$WIL" | grep -qF -- "$s" || echo "MISSING $s"; done                    # no MISSING lines
grep -nF 'Nothing else in the org repo is touched' README.md                         # empty
grep -n '\.opencode/plugins/\*\.mjs' README.md                                        # empty
git diff --exit-code "$START" -- scripts/                                            # installer untouched
```

**Success:** every install list presented as complete accounts for the verified behaviors; every surviving install claim matches the script branch it describes; no tier wording changed; installer diff empty.

### T7 — Conformance matrix and boundary proof (S-004/S-005 evidence, S-006 proof)

**Files:** new `docs/spec/stale-artifact-counts.conformance.md`. **Depends on:** T2–T6. Final delivery gate.

Follow the layout of `docs/spec/opencode-pi-rules-parity.conformance.md`. Record, with implementation-time evidence (not baseline transcription):

1. Scenario outcomes S-001–S-006 (Conformed / Diverged / Not-built) with concrete verification evidence.
2. Maintained-doc audit: one row per doc (all seven), including clean results.
3. Proposed Surface reconciliation: observed member sets for all four artifact classes; `skill-creator` symlink provenance.
4. Installer read-through: one row per section named above, citing the script behavior each was checked against.
5. Hand-offs and observations: the `register_codex_global` uninstall defect; record-only items (the leave-unchanged list above; the hook scripts' own `*.test.mjs` tests vs `AGENTS.md`'s "no test suite" line — non-count staleness, record-only).
6. Boundary + coverage proof: explicit `audited` and `unreconciled` sets (scenarios, Proposed Surface, goals, constraints). Record the spec-index row as **landing-layer-owned** (orchestrator directive — no index-row task in this change), and the spec frontmatter `status` flip likewise landing-owned at close. `unreconciled` is empty only if the audit supports it.

**Validation (run after the matrix commit; compare full path-and-status lists against an explicit allowlist — a filtered diff can hide renames or additions):**

```bash
git diff --no-renames --name-status "$START"
# allowlist vs START: only M on the edited maintained docs + A for the new matrix — nothing else
git diff --no-renames --name-status d5ab7a3 HEAD -- docs/spec/ docs/plans/ docs/progress/
# only A (the prep artifacts: spec, this plan; the new matrix) — no M/D/R on any pre-existing dated record
git diff --check "$START"                                   # no whitespace damage
git status --short --untracked-files=all                     # nothing unexplained
```

**Success:** every scenario and surface element has an evidence-backed disposition; no pre-existing dated record (S-006) is modified. The plan and spec are prep artifacts committed before `START`, so they sit outside the implementation delta. A new Loop progress file is **not** allowed by default (S-006's allowed-touch list doesn't name it) — if the Loop epoch requires one, resolve that authorization with the orchestrator before adding it and record the resolution in the matrix. Repeat the T1 inventory derivation and the per-section audit here — not just the stale-phrase greps — before handoff.

## Expected impact (diagnostic, not an acceptance threshold)

| File | Expected delta |
|---|---|
| `README.md` | ~11 claim-local edit sites: numeral drops (5), one table row added, picker + slash-row completions, install bullets/rows/section fixes |
| `AGENTS.md` | ~6 sites: numeral drops, workflow + slash list completions, installer row expansion |
| `.agents/hooks/README.md` | 3 sites: `:28` sentence deleted, `:109` numeral dropped, `:59` claim narrowed |
| `.agents/slash/README.md` | +1 table row, −1 ships-N sentence |
| `docs/README.md` | 1 phrase |
| `.agents/workflows/README.md`, `.agents/skills/README.md` | zero-edit (audited clean) |
| `docs/spec/stale-artifact-counts.conformance.md` | new file |

Explain any meaningful deviation from `git diff --numstat` in the matrix.

## Task → scenario map

| Task | Scenarios |
|---|---|
| T1 | S-001–S-006 (baseline: inventory + contract identity) |
| T2 | S-001 |
| T3 | S-002 |
| T4 | S-003 |
| T5 | S-004 |
| T6 | S-005 |
| T7 | S-004, S-005 (evidence), S-006 (proof), S-001–S-003 (final re-verification) |

Every scenario S-001–S-006 is covered; S-006 additionally holds throughout via the boundary checks in T1/T7.

## Scenario → validation map (manual layer — no test suite for the maintained docs)

| Scenario | Tasks | Acceptance evidence |
|---|---|---|
| S-001 | T1, T2, T7 | Stale greps empty; Scripts table = manual loop = disk membership (12), each exactly once; removal note numeral-free. |
| S-002 | T1, T3, T7 | Table rows = shipped commands (5) exactly once; `/session-end` present with source-verified description; no ships-N sentence. |
| S-003 | T1, T4, T7 | Table, picker, and AGENTS listing each cover exactly the same six members; no five-workflow phrase. |
| S-004 | T1, T5, T7 | Full sweep judged; surviving numerals audited accurate; matrix lists all seven docs with outcomes. |
| S-005 | T1, T6, T7 | Fresh installer read; every complete install list accounts for verified behaviors (section-scoped checks); per-section matrix rows. |
| S-006 | T1, T7 | Full name-status boundary diffs vs START and BASE prove no pre-existing dated record edited and an exact implementation allowlist; untracked inspection clean. |

## Risks / rollback

- **Sibling #39 (concurrent, same files):** keep every hunk on the exact claim or cell being corrected — the likeliest overlap is the compat Hooks row at `README.md:213`; reapply only the opencode wiring correction, never take a whole file or table from either branch; rerun the T5–T7 validations (membership + install-section checks, not just stale phrases) on the combined result at landing.
- **Re-arming the trap:** T5's broad sweep checks for replacement numerals ("six", "eighteen", digit forms) with the same grep discipline as the originals.
- **False inventory mismatch:** an uninitialized sparse submodule or incomplete checkout undercounts via plain `ls` — T1 derives both tracked and on-disk member sets and reconciles before any edit.
- **Overstating installer guarantees:** read function bodies including exception branches; narrow doc claims to verified behavior; hand off script defects rather than repairing them.
- **Rollback:** one commit per task; revert the affected task commit (`git revert`) — revert its dependents together, or re-audit any retained partial state and update the matrix to describe what actually remains; reverse task order where tasks share files (T4/T5/T6 share `README.md`/`AGENTS.md`). Preserve prep artifacts and #39's hunks. No runtime state, generated files, or external services are touched — rollback is documentation-only.

## Non-goals

- No spec-index row task and no spec frontmatter status change — both landing-layer-owned (orchestrator directive).
- No compat-matrix tier or support-level marking (#39's scope); no doc restructuring or rewrapping.
- No changes to `scripts/install.sh`, hooks, workflows, skills, or commands; no count-derivation generator.
- No retrospective correction of dated records; no fixing of non-count staleness found incidentally (record-only).
- No repair of inventory or installer defects discovered during verification — record and hand off.

**First safe task:** T1 — read-only worktree, contract, and inventory verification.
