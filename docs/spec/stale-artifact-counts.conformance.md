# Conformance — stale artifact counts in maintained docs (rpw#37)

- **Spec:** `docs/spec/stale-artifact-counts.md` @ `b652797` (blob `6d17e2cf`) — the tuple the oracle approved (readiness verdict `implementable`, unanimous 3/3 lanes, 2026-12-24)
- **Plan:** `docs/plans/stale-artifact-counts.md` @ `5a77fc9` (blob `f4086e40`); base `d5ab7a3`; START `8d841bf`
- **Implementation:** task commits `4541926` (T2) → `0cb9451` (T6) + this matrix (T7); task-delta range `8d841bf..HEAD` at audit time; lineage range `5a77fc9..HEAD`
- **Audited:** 2026-12-24 (Loop lineage moonray/repoprompt-workflows#37, epoch e1, orchestrated — stops at merge_ready)
- **Method:** plan-verbatim manual-layer validations, red confirmed before each edit and green after (exact success criteria per task); tracked + on-disk inventories derived and cross-checked by member; `scripts/install.sh` read end to end (621 lines, **never executed** in any mode; byte-identity re-proven vs base immediately before T6 edits — sha256 `63678de5…`); boundary proofs via full `--no-renames --name-status` diffs. Full evidence trail: `docs/progress/stale-artifact-counts-loop.md` (orchestrator-authorized under revision 1).

## Matrix

| Section | Item | Status | Evidence | Note |
|---|---|---|---|---|
| Goal 1 | Three named stale places corrected, adjacent enumerations completed | Conformed | S-001/S-002/S-003 rows; hooks removal note now derives from the manual loop's own enumeration; slash table lists all five shipped commands; root workflow listings cover all six | Ratified drop-or-derive rule applied everywhere — no numeral re-stated |
| Goal 2 | Remaining hand-written inventory claims swept | Conformed | S-004 row + per-doc audit below (all seven docs, including clean outcomes) | Unidentified-claim sweep re-run on final state; every hit judged |
| Goal 3 | Install-behavior claims verified against fresh install.sh read-through, mismatches corrected minimally | Conformed | S-005 row + installer read-through table below | Script defects recorded and handed off, never fixed |
| S-001 | Hooks README matches the hook inventory | Conformed | `4541926`: `grep -E 'eleven\|Two are reminders'` exit 1; 12/12 shipped hooks exactly once in Scripts table and manual loop (presence + duplicate checks); "To remove:" wording carries 0 digits; `--uninstall` alternative and matching-entries clause kept | Diff = 2 claim-local hunks |
| S-002 | Slash README accounts for every command | Conformed | `889f30f`: per-command loop — all 5 shipped commands exactly once incl. `session-end`; `ships four` exit 1; session-end row text derived from `session-end.md` frontmatter description, cross-checked `docs/spec/session-end.md` (gate not farewell; ends after the operator resolves the list) | Extraction note kept in the blockquote |
| S-003 | Root README + AGENTS workflow claims cover all six | Conformed | `8680318`: five-workflow greps exit 1 across both files; 6/6 table rows exactly once (`ROW` loop); picker sentence names all six distinctly (read-back); AGENTS layout line lists six stems; `Backlog-Overseer` row consistent with `.agents/workflows/README.md:14` | `CLAUDE.md` untouched (symlink) |
| S-004 | Remaining inventory claims swept | Conformed | `afed75f`: `seventeen\|(five\|5) (RPCE )?workflows` exit 1 across all seven docs; final broad sweep (incl. `nine\|three` + digits 9) — 7 hits, each judged non-actionable (see Notes) | Re-run at T7 on settled files |
| S-005 | Install docs verified against fresh read-through | Conformed | `0cb9451`: WIL section-scoped membership 5/5 (`.config/opencode/AGENTS.md`, `.pi/agent/AGENTS.md`, `.codex/hooks.json`, `opencode.jsonc`, `<org>/.agents/workflows`); `Nothing else in the org repo is touched` exit 1; `.opencode/plugins/*.mjs` exit 1; `git diff --exit-code START -- scripts/` clean | Per-section table below |
| S-006 | Dated records untouched | Conformed | Boundary proof below: `--no-renames --name-status d5ab7a3..HEAD` on `docs/{spec,plans,progress}` = **A only** (spec, plan, this matrix, the authorized progress doc); zero M/D/R on any pre-existing dated record | New-artifact authorization recorded in progress doc (revision 1) |

## Maintained-doc audit (all seven)

| Doc | Outcome |
|---|---|
| `README.md` | Edited (`8680318`, `afed75f`, `0cb9451`): five workflow-numeral drops; `Backlog-Overseer` row; picker completion; skills/slash row completions; What-it-links gained opencode+pi generated rules, org rules+workflows, and per-runtime registrations bullets; activation, org-repo, manual-block, style-guide-gating, installer-row, compat-opencode-cell corrections. |
| `AGENTS.md` | Edited (`8680318`, `afed75f`, `0cb9451`): intro numerals dropped; layout lines completed (workflows + slash); installer row expanded to name Claude settings, Codex global layer, opencode plugin, org workflows. |
| `.agents/hooks/README.md` | Edited (`4541926`, `0cb9451`): `:28` moot sentence deleted; removal note numeral dropped; `:59`-area merge-safety claim narrowed to the two verified Codex uninstall behaviors + the opencode plain-JSON limit. |
| `.agents/slash/README.md` | Edited (`889f30f`): `session-end` row added; ships-four sentence dropped, extraction note kept. |
| `.agents/workflows/README.md` | **Audited clean — zero edits.** Six-row table + six-name manual loop verified against the tracked workflow set. |
| `.agents/skills/README.md` | **Audited clean — zero edits.** 18-row table, no numerals; discovery section dual-homed (Claude `.claude/skills` + RPCE catalog `.agents/skills`) accurate. |
| `docs/README.md` | Edited (`afed75f`): "the five workflows" → "the workflows". Unrelated `All indexed specs are implemented` sentence left alone (non-count staleness, out of scope). |

## Proposed Surface reconciliation (observed at implementation time)

| Artifact class | Observed | Note |
|---|---|---|
| Hook scripts | 12 tracked `.py` — member set equals the spec baseline (verified by name, both tracked and on disk) | |
| Slash commands | 5 tracked incl. `session-end` | |
| Workflows | 6 tracked incl. `Backlog-Overseer` | |
| Skills | 18 shipped — 17 authored directories + `skill-creator`, a tracked symlink (mode `120000`) into the sparse upstream submodule | Worktree nuance recorded: this worktree's submodule is uninitialized (symlink dangles; `*/` glob undercounts at 17); the tracked set is authoritative and the main checkout resolves 18 on disk. No artifacts created or deleted to match a doc. |
| Install-behavior scope | Every section named in the spec's Proposed Surface audited — see installer read-through table | `scripts/install.sh` never executed |

## Installer read-through (per section, vs verified script behavior)

| Section | Outcome |
|---|---|
| `README.md` "What it links" | Reconciled: distinguishes scan-driven symlinks / generated rules / runtime registrations; adds opencode + pi generated-rules destinations (with `PI_CODING_AGENT_DIR`), the global Codex hook layer (subset — 9 of the 12 scripts; named exceptions), the opencode plugin package → `plugin` array in `~/.config/opencode/opencode.jsonc` (plain-JSON only), and the org rules + org-workflows links. Existing bullets and the style-guide pointer kept. Checked against `link_sources` lanes, `generate_runtime_rules` ×3, `register_claude_settings`, `register_codex_global`, `register_opencode_global`, org blocks. |
| `README.md` activation | Names the global Codex layer (one-time `/hooks` trust) and the opencode global plugin registration; restart guidance kept. vs `register_codex_global` header + closing summary. |
| `README.md` org-repo | Names every org-repo source — rules overlay, org workflows, conventional `docs/style-guide.md`; "Nothing else in the org repo is touched" dropped; org-private ownership clause kept; org rules feed all three generated files, not Codex only. |
| `README.md` custom style guide | Conventional auto-link wording corrected: gated on no `--style-guide` flag AND no nonempty `STYLE_GUIDE` env; an explicitly configured guide (flag or env) always wins. vs `install.sh:23,57-62` (flag/env parse + empty refusal) and the `:578`-area fallback gate on the resolved variable. |
| `README.md` manual block | Qualified as the rules-overlay portion; the flag also links org-overlay workflows and auto-links the conventional style guide. |
| `README.md` installer layout row | Names generated rules (three destinations), Claude settings, Codex global hooks, opencode plugin registration, org rules + org workflows, style guide. |
| `AGENTS.md` installer row | "registers hook settings" expanded to the three named registrations; org workflows added to the `--org-repo` clause. |
| `README.md` compat Hooks row | **Opencode cell only**: plugin package → `~/.config/opencode/opencode.jsonc`. Codex cell unchanged (incomplete but not wrong, per plan); Commands and Rules rows verified accurate; tier/support-level wording untouched (#39 boundary). |
| `.agents/hooks/README.md` Automatic | Destinations verified correct (no edit); blanket merge-safety claim narrowed: Codex uninstall branch runs before any dry check (`--dry-run --uninstall` deletes `~/.codex/hooks.json` for real; whole-file deletion discards unrelated top-level config; foreign entries remaining → removals reported, not persisted); opencode registration merges plain-JSON only (non-plain-JSON left untouched with a manual hint). |
| `.agents/hooks/README.md` manual block | Verified to mirror `register_claude_settings`' regs exactly — no edit. |
| `.agents/slash/README.md` Discovery | Accurate; the `ln` example is illustrative, not a complete installer inventory — no edit. (The installer links both `~/.claude/commands` and `~/.agents/slash`.) |
| `.agents/skills/README.md` Discovery/install | Dual-homed accurate (RPCE catalog scans `.agents/skills` for every backend; Claude Code natively reads `.claude/skills`) — no edit. |
| `.agents/workflows/README.md` Install | RPCE destination + complete manual example — no edit. |

## Hand-offs (fixed input — recorded, never fixed here)

- **`register_codex_global` uninstall defect** (`scripts/install.sh`, `register_codex_global`'s uninstall branch — verified in code at T1 and re-proved at T6): the branch runs before any dry check, so `--dry-run --uninstall` deletes `~/.codex/hooks.json` for real; the whole-file `os.remove` also discards any unrelated top-level config in that file; and when foreign entries remain, removals are reported but not persisted. The hooks README claim was corrected on the doc side; **the script defect is handed to the orchestrator to file**.

## Record-only observations

- `.agents/hooks/README.md` "Adding a hook" bullet still names the old `.opencode/plugins/repoprompt-hooks.mjs` path (the plugin ships as a package directory now) — stale but non-count and outside the install sections; out of scope per spec Non-Goals.
- `docs/README.md` "All indexed specs are `implemented`" — non-count staleness (the index carries drafts, including this spec); out of scope.
- Root `AGENTS.md` "Verifying changes": "no build, no test suite" vs the hook scripts' own `*.test.mjs` tests — non-count staleness, record-only (plan T7 point 5).
- Verified accurate and left unchanged: `README.md` uninstall comment (`--uninstall` shorthand, not a complete list), compat Rules row, compat Codex cell, hooks README "All three generated files", skills README Claude-discovery wording.
- Final numeral-sweep residuals judged non-inventory: "invoked three ways" (adjacent three-bullet enumeration, accurate), issue refs `#12/#14/#25`, verification dates, `opencode run v2.2.5`, list index `5.`. The T6 "9 of the 12 hook scripts" wording was dropped at closeout review (see below) — the subset statement plus the three named exceptions carries the fact without a re-armable count.

## Closeout review (3-lane oracle group, Review & Refine lead `claude_code__opus:medium`)

Full-diff review of `8d841bf..HEAD` (maintained docs + matrix summary). All three lanes completed; unanimous verdict `findings`, no P0. Dispositions (stable signatures; every finding observed once — no repeats, no classification consult needed):

| # | Signature | Lanes | Disposition | Resolution |
|---|---|---|---|---|
| F1 | P2 · `README.md` · re-armed count "9 of the 12" beside named exclusions · S-004/S-005 T6 | 2 fix, 1 accept | **fixed** | Numeral dropped — "a subset — no Codex wiring for `delegation-reminder`, `design-drift-reminder`, `decision-filing`" carries the fact; the majority plus the spec's own load-bearing test (meaning survives without the numeral) governs over the plan's example wording. |
| F2 | P2 · `README.md` · activation states opencode global wiring unconditionally · S-005 T6 | 3/3 fix | **fixed** | Plain-JSON qualifier added inline ("plain-JSON configs only — one with comments is left untouched with a manual hint"). |
| F3 | P2 · `README.md` · org-section style-guide clause omits the unconfigured condition · S-005 T6 | 1 record-only, 1 fix | **fixed** | "and no style guide is configured" added — the sentence was rewritten in this change, so it now states the full gating it touches. |
| F4 | P2 · `README.md` · installer-row auto-link stated unconditionally · S-005 T6 | 1 fix | **fixed** | "when present" added (rows stay summaries; the style-guide section states the full precedence). |
| F5 | P2 · `AGENTS.md` · installer-row auto-link stated unconditionally · S-005 T6 | 1 fix | **fixed** | "when present" added, consistent with F4. |
| F6 | nit · `.agents/hooks/README.md` · :28 deletion also removed the reminder/gate rationale and backstop line · S-001 T2 | 1 record-only, 1 fix | **rejected (evidence)** | The backstop verifiably survives: "Known limits" still ends "the downstream closeout gates in [`../rules/global.md`] remain the backstop"; the classification survives in the intro ("a hard `decision: block` (a gate) or a … nudge (a reminder)") and the Scripts table's Kind column. The spec's S-001 Then explicitly permits "dropped", and the plan chose dropping with exactly this rationale. |
| F7 | P1 · `.agents/hooks/README.md` · merge-safety lead clause "Each merge is safe" remains blanket · S-005 T6 | 1 fix, 2 accept | **rejected (2:1)** | Lanes 1–2 reviewed the same sentence and accepted it ("matches the supplied ground truth"); the plan's required narrowing is met — both verified Codex uninstall behaviors and the opencode plain-JSON limit are named inline in the same sentence, and no remaining preview/removal promise contradicts the script. |
| Q | docs/README "the workflows" coverage vs spec index | 1 check | **verified accurate** | The spec index lists specs for all six workflows (incl. `Backlog-Overseer`); "coverage is partial" stays true. |

Also verified at review: no #39 tier wording anywhere in the diff; S-006 A-only boundary holds; session-end row faithful to its frontmatter + spec; compat Codex cell correctly retained (incomplete-not-wrong per plan). Post-fix revalidation: all mechanical gates re-run green (`9 of the 12` now also grep-empty), and the independent revalidation consult is recorded in the progress doc.

**Second round (revalidation consult, 3/3 lanes, ordinary-oracle verdict 2 of the lineage ceiling):**
- F1-F3 **confirmed closed unanimously**; R1's reject **upheld unanimously**.
- F4/F5 judged **partly closed** — the rows stated only the presence gate, leaving the docs internally inconsistent with the org section's full gating; completed with the panel's unanimously prescribed wording ("when present and no style guide is configured") in both rows. Mechanical gates re-run green after the completing fix.
- R2 **sustained as rejected, 2:1, second consecutive round** (both upholding lanes: the judgment "rests on the text itself, not on the 2-of-3 lane vote"). The dissent is recorded verbatim for the orchestrator: replace the "Each merge is safe:" lead with a neutral description such as "Merge behavior and limitations:" while keeping the inline warnings. Status: two review observations of the same signature, zero fix attempts — below the workflow's classification trigger (two failed fix attempts or three observations).
- **Budget note:** the orchestrated ordinary-oracle ceiling (2 verdicts) is consumed by the two consults above; F4/F5's closure evidence is therefore the unanimous panel prescription plus the re-run mechanical gates; a third fresh review was not run within the epoch.
- Record-only from revalidation: the activation conclusion ("so both runtimes are wired outside this repo too") reads slightly broad but its plain-JSON qualifier sits in the same sentence (noted by two lanes; one as an explicit nit/record-only). The merge-safety list's "backup written before changing anything" item is falsified only under a whole-list reading of the exception clause: verified code fact — the Codex uninstall branch performs no backup (no `shutil.copy2` on that path; bare `os.remove`); no lane raised it as a finding; recorded here with the code evidence.

## Numstat vs expected impact (plan: "diagnostic, not an acceptance threshold")

Final `git diff --numstat START..HEAD`: `README.md` 16+/12-, `AGENTS.md` 5+/5-, `.agents/hooks/README.md` 2+/4-, `.agents/slash/README.md` 2+/1-, `docs/README.md` 1+/1-, workflows/skills READMEs 0 (audited clean), matrix 79+/0-, progress doc 45+/0-. The plan's `~11` README "edit sites" counts claims, not insertions — the delta is mechanical: the three inserted What-it-links bullets and the two T6 sentence rewrites the impact table folds into "install bullets/rows/section fixes". Slash (`+1 row, −1 sentence`), docs/README (`1 phrase`), and the zero-edit docs match the plan's expectation exactly. Every hunk is claim-local per the START name-status diff above.

## Boundary + coverage proof

- **audited:** Goals 1–3; S-001..S-006 (each with green implementation-time validation evidence above); Proposed Surface in full (four artifact classes with observed member sets; the complete install-behavior section list); the maintained-doc set (all seven, including the two clean); Constraints (the inventory-claim definition applied at every judgment; the ratified drop-or-derive rule applied — the only re-stated numeral is the plan-mandated T6 scope qualifier, judged and disclosed above; the sibling-#39 boundary held — the compat Hooks row changed the opencode wiring cell only, no tier wording); Non-Goals (installer/hooks/workflows/skills/commands untouched — `git diff --exit-code START -- scripts/` clean; no tier or support-level marking; no restructuring; dated records untouched).
- **unreconciled:** `[]`
- **Landing-layer-owned dispositions (recorded, not unreconciled):** the spec-index row for this spec (orchestrator directive — no index-row task in this change; Backlog adds it at landing) and the spec frontmatter `status` flip at close. The NEW Loop progress doc and this matrix are orchestrator-authorized additions (authorization revision 1, 2026-12-24, recorded in the progress doc).

## Landing record (Backlog layer, authorization revision 1)

- Landing sequence: the sibling #39 branch landed first (fewest recorded overlaps per the serial rebase-merge tie-break); this branch was then **rebased onto the updated default** (main at `e45daea`) — all 17 commits replayed with **zero conflicts** (line-local discipline held; the compat region carries both #37's opencode wiring-cell fix and #39's Support tier row + definitions block).
- Landing A: merge `fe9d865` ("Stale artifact counts: derive/drop numerals, complete enumerations, reconcile install claims (Refs #37)") on local+origin main, pushed 2026-12-24.
- Combined-result revalidation on the rebased branch (landing layer, per plan T7's combined-result requirement): stale greps empty; membership checks 12/12 hooks, 5/5 commands, 6/6 workflows; #39 insertions intact (row grep 1, hooks heading 1); installer/scripts untouched vs the updated base; both hooks-README edits coexist. All pass.
- Closing commit ("Stale artifact counts: land spec-index row + conformance refresh (Fixes #37)", 2026-12-24): spec-index row landed (linked to #37, status `active`); spec frontmatter `status: draft` → `active`; this landing record appended. Both landing-layer-owned dispositions are hereby completed; conformance state: passed.
