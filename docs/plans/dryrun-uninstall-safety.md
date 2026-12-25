# Plan: dryrun-uninstall-safety (rpw#41)

Base: `backlog/41-dryrun-uninstall-safety` @ `ebffda8` (spec landed there; the plan commit that adds this file is the implementation base — record its SHA as `implementation_base_sha` in the progress doc). Spec: `docs/spec/dryrun-uninstall-safety.md`, blob `54932655f7e5b2f69a611321548379387037327c` (verify unchanged before every task: `git hash-object docs/spec/dryrun-uninstall-safety.md`). Issue: moonray/repoprompt-workflows#41 (read-only for this work — never change its state).

Conventions: line numbers below are pinned at `ebffda8`; once edits shift lines, locate each region by its quoted text. **Never execute `scripts/install.sh` in any mode against the real `$HOME`** — every execution in this plan runs against a throwaway fixture HOME under a `mktemp -d` scratch (Constraint: verification safety). One revertible commit per task. The spec is the contract; where this plan adds beyond it (seed enrichments, assertion mechanics) the addition is labeled plan-added. No new committed files beyond the plan, the T3 progress doc, and the T5 conformance matrix (spec Proposed Surface: no new files in the product surface — the harness is a recorded procedure, not a committed script).

Shared setup (run from the implementing worktree root):

```bash
WT=/Users/bala/Sites/.repoprompt-worktrees/repoprompt-workflows/rp-worktree-backlog-41-dryrun-uninstall-safety
SPECBLOB=54932655f7e5b2f69a611321548379387037327c
SCRATCH=$(mktemp -d /tmp/rpw41.XXXXXX)   # every fixture lives under this; trap-cleanup at harness end
# run wrapper — containment contract for EVERY installer invocation in T3:
run_install() { # <fixture-home> <args...>
  local home="$1"; shift
  [ "$(cd "$home" && pwd -P)" = "$home" ] || { echo "fixture not canonical"; exit 1; }
  env -i HOME="$home" PATH=/usr/bin:/bin:/usr/sbin:/sbin bash "$WT/scripts/install.sh" "$@" </dev/null
}
```

`env -i` kills `PI_CODING_AGENT_DIR` / `ORG_REPO` / `STYLE_GUIDE` leakage (the pi rules lane honors `PI_CODING_AGENT_DIR`; an inherited value would escape the fixture). `</dev/null` so nothing can prompt. The minimal `PATH` must resolve `python3` (`command -v python3` precondition, asserted at harness start); if the CLT shim needs more, widen it explicitly and record why.

## Summary

Fix `register_codex_global`'s uninstall branch in `scripts/install.sh` so that (1) the dry check precedes every mutation — `--dry-run --uninstall` stops deleting the file for real; (2) a real uninstall removes exactly the installer-owned registrations and persists the result — foreign hook entries, pre-existing empty containers, and every foreign top-level key survive, with a byte-exact `.bak` on rewrite and file deletion only when nothing non-ours remains; (3) every report line is truthful in its mode. Retire the #37 exception clause in `.agents/hooks/README.md` and refresh the function's doc comment (S-010). Verification is a recorded fixture procedure (fake HOMEs, seeded `hooks.json` variants, snapshot + grep assertions), run once against the pre-fix script to prove it catches the three defects, then fully against the fixed script.

## Current state (verified at base `ebffda8`)

`scripts/install.sh` (621 lines). `register_codex_global` spans `scripts/install.sh:254-353`: bash wrapper (python3 guard + lane header + `DRY`/`UNINSTALL`/`CODEX_HOOKS` env into a python heredoc, non-fatal `||` skip guard) at `:261-265`; heredoc with the inline `expected` registration table at `:275-301` (14 handlers: PreToolUse 2, PostToolUse 11 across three matcher entries, Stop 1 — commands store the literal `$HOME` string, e.g. `python3 "$HOME/.claude/hooks/test-quality-reminder.py"`); parse preamble (`FileNotFoundError`→`{}`, other parse error or non-dict top level→`sys.exit(1)`→bash SKIPPED) at `:296-302`; `ours` exact-command set at `:303`; uninstall branch at `:304-323`; install branch at `:325-352`.

The uninstall branch's three defects (spec Problem; all three **observed** at base in fixture HOMEs during planning — see Planning evidence):

| Defect | Code anchor (base) | Observed behavior |
|---|---|---|
| No dry guard before deletion | `os.remove(path)` at `:320` — the branch has no `dry` check at all | `--dry-run --uninstall` on an all-ours file really deletes it; report even reads `removed … (14 hook registrations)` as performed |
| Whole-file deletion discards foreign config | delete predicate `write = removed > 0 and all(not v for v in hooks.values())` at `:318` tests only the `hooks` object | real `--uninstall` on `{all-ours hooks, "model": "…"}` deletes the file with the foreign key |
| Report without persist | else-branch print at `:321-322` | real `--uninstall` on a mixed file prints `removed 14 registrations` but the file still holds every owned command |

Two further divergences inside the same branch, folded into the rewrite (spec Constraints make them defects too): the entry filter `hooks[ev] = [e for e in lst if isinstance(e, dict) and e.get("hooks")]` at `:313` drops pre-existing empty matcher entries and non-dict entries (spec: they survive), and pruning iterates only `expected` events (spec: ownership is command-based, so an owned command under a foreign event is ours and must go).

House patterns this fix must match (fixed inputs — read, not changed):

- **`register_claude_settings` (`:141-251`)** — the owned-entries-only precedent: strip set of exact command strings, per-handler removal counts, containers dropped when emptied by removal, backup-then-atomic-write (`shutil.copy2` → `tempfile.mkstemp` → `json.dump(indent=2)` + `\n` → `os.replace`), dry preview with `(nothing written)`, report line printed after the mutations (any write failure → uncaught exception → exit 1 → bash SKIPPED; a failed write can never report a performed removal).
- **`generate_runtime_rules` uninstall (`:454-467`)** — the marker-file precedent for backup-less deletion: `if dry: print(rm preview) else: os.remove(path)` — delete without `.bak` because everything discarded was exactly ours.
- **Every other lane** (`manage()`, `register_opencode_global`, install branches) already honors `--dry-run`; this branch is the sole outlier (spec Goal 1, verified at base).

Fixed-input observations recorded for the conformance doc's hand-offs section (out of scope, never fixed here):

- `register_claude_settings` on a real `--uninstall` with no `~/.claude/settings.json` present **creates** one containing `{"hooks": {}}` (its `write` includes `not os.path.exists(path)` even under uninstall). Observed in a fixture HOME at base. Outside `~/.codex`, so no scenario asserts it; hand off.
- `generate_runtime_rules`' dry uninstall prints its `removed … (generated rules file)` line unconditionally after the `rm` preview — loose "performed" wording in dry mode on that lane. Out of scope (spec Non-Goals: other lanes keep current behavior); hand off.
- `json.load` silently keeps the last of duplicate JSON object keys (e.g. two `"Stop"` keys) — a file so crafted could lose the earlier key's entries to a delete. Known parser limit, shared with every lane; hand off.

## Planning evidence

- **Base verification:** worktree clean at `ebffda8`, branch `backlog/41-dryrun-uninstall-safety`, spec blob matches `54932655…`.
- **Pre-fix probe (fixture HOMEs only):** reproduced all three defects against the base script; confirmed a fresh flagless install writes 14 owned registrations; confirmed `env -i HOME=… PATH=…` containment works and cross-fixture copies of a seeded file still match `ours` (commands embed the literal `$HOME` string); confirmed the sibling AGENTS.md lane correctly previews its `rm` under dry while the Codex hooks lane really deletes — the contrast that isolates the outlier.
- **Oracle consult (one, mode=plan, 3 lanes — gpt-6.2-sol-high, opus, gpt-6.3-astra-medium; disclosed per delegation contract):** predicate judged sound across the edge matrix (pre-existing empty events/entries, non-dict junk, string-valued events, owned-under-foreign-event, foreign top-level keys with falsey values). Accepted corrections: guard command membership with `isinstance(…, str)` (an unhashable `command` like `["x"]` raises `TypeError`, misclassifying a foreign handler as a skip); drop the redundant `bool(hooks)` term; one marked `[dry-run] … (nothing written)` line for **every** dry outcome including no-op; hand-built no-op seeds stored in non-canonical formatting; path-scoped outcome greps; duplicate-owned and owned-under-foreign-matcher seed cases. Refuted by code reading: extraction of the base script to scratch does not change `ours` (the `expected` table is inline in the heredoc, not repo-derived), and seeds copied between fixture HOMEs stay ours. Rejected as beyond spec (recorded in Non-goals): staged backup publication, `.bak`-is-a-directory pre-checks, fault-injection fixtures, temp-file cleanup on failure — the spec pins house-pattern writes and explicitly excludes fault-injection scenarios.

## Design (reconciled)

All changes live inside the uninstall branch (`scripts/install.sh:304-323` at base). The install branch (`:325-352`), the parse preamble, the `ours` set, and the bash wrapper are untouched.

**Pruning rules (ownership = exact command string):**

- Iterate **all** events in `hooks`, not just `expected` events — ownership is command-based.
- A handler is removed iff `isinstance(h.get("command"), str) and h["command"] in ours` (the isinstance guard is the plan-added hardening; near-miss substrings and non-string commands are foreign).
- A matcher entry is dropped iff its handler list was non-empty, is now empty, **and** this run removed ≥1 handler from it. Entries that are non-dicts, lack a `hooks` list, or were already empty survive verbatim.
- An event key is dropped iff its list was non-empty and is now empty after entry-dropping. A pre-existing empty event (`"X": []`) survives as remaining content.
- `removed` counts individual handlers removed this run (a duplicated owned command counts once per copy) — unchanged semantics.

**Document reconstruction and predicate:** gate on `removed > 0` (zero removals ⇒ print the no-op line and exit before touching `data`). Otherwise: `data["hooks"] = new_hooks` if non-empty, else `data.pop("hooks", None)`; then `delete = not data` (equivalently: ≥1 removal, no surviving event keys, no other top-level keys — the pre-existing-empty-survives rule means `new_hooks` empty can only happen when this run emptied everything).

**Mode dispatch — dry check precedes every mutation; exactly one outcome line, dry lines all carry `[dry-run]` and `(nothing written)`** (proposed wording; implementer may adjust phrasing as long as the T3 grep contracts hold):

| Case | Line |
|---|---|
| dry, delete | `    [dry-run] {path}: would remove the file — {removed} registrations, nothing else remains (nothing written)` |
| dry, rewrite | `    [dry-run] {path}: would remove {removed} registrations, rewrite with foreign content preserved (backup: {path}.bak) (nothing written)` |
| dry, no-op | `    [dry-run] {path}: nothing to remove (nothing written)` |
| real, delete | `  removed  {path} ({removed} hook registrations)` — unchanged vocabulary, no backup created |
| real, rewrite | `  settings {path}: removed {removed} registrations (backup: {path}.bak) — foreign content preserved` |
| real, no-op | `  settings {path}: nothing to remove` — unchanged |

The two-line `rm`-preview idiom of `manage()`/`generate_runtime_rules` is deliberately **not** used: the spec's marker discipline ("carrying the lane's dry-run/nothing-written marker", "never phrasing a removal as performed") and single-line-per-outcome shape are better served by one marked line; the sibling lanes' idiom does not override this lane's contract.

**Persistence (rewrite path):** `shutil.copy2(path, path + ".bak")` (fresh backup overwrites any earlier one — Constraint), then the house atomic write: `tempfile.mkstemp(dir=…)`, `json.dump(data, f, indent=2)` + trailing `\n`, `os.replace`. No `os.makedirs` (a positive removal proves the file — hence its directory — exists). No new exception handling: report prints after the mutations, so any failure exits 1 → bash SKIPPED, never a performed-removal line (spec Constraints pin this by convention). Delete path: bare `os.remove(path)`, no backup (marker-file precedent — everything discarded was exactly ours); a pre-existing `.bak` is never touched. `sys.exit(0)` at branch end; parse/wrong-shape failures keep exiting 1 at the preamble (S-007).

**Resolved tensions (decisions):**

- **D1 — S-008 regression seed must have work to do.** S-008's Then demands "a byte-exact `.bak` precedes the change, and the run reports the merge", but a flagless run on the literal full-mixed seed adds nothing (`already registered`, no write, no `.bak`). Resolution: the S-008/S-009 regression fixture is **mixed-minus-one** (the mixed-entries construction with one owned handler deleted from the base before foreign content is added), so the merge adds exactly that one registration back; an additional idempotence observation run on the full mixed-entries seed records `already registered` with no write. Recorded transparently in the conformance matrix.
- **D2 — dry no-op is marked.** The spec's marker language is attached to the rewrite/delete previews, but uniform marking lets the harness apply one rule to every dry outcome and satisfies Goal 4's "previews the exact per-state outcome" for the no-op state too.
- **D3 — plan-added seed enrichments** (beyond the spec's seed list, each naming its defect): a duplicated owned copy (per-copy counting), an owned command under a foreign matcher (command-based ownership), and an unhashable `command` value (TypeError guard). They widen the mixed-entries seed; expected counts derive from seed content, never from the constant 14.

## Tasks (ordered)

### T1 — Read-only prechecks (first-safe: no mutation of anything)

1. Worktree state: `git -C "$WT" status --porcelain` clean; `rev-parse HEAD` recorded; spec blob re-hash matches `54932655…`.
2. `bash -n scripts/install.sh` exits clean (syntax gate — spec Proposed Surface step 1).
3. Harness scaffold decision recorded in the progress doc header (this is the decision the delegation names): **no committed harness file** — the spec's Proposed Surface adds no files; the procedure is recorded as re-runnable command blocks in `docs/progress/dryrun-uninstall-safety-loop.md` (T3 creates it, following the `docs/progress/<topic>-loop.md` convention of `stale-artifact-counts-loop.md`); fixtures under `mktemp -d` scratch with `trap 'rm -rf "$SCRATCH"' EXIT`; every invocation through the `run_install` wrapper (`env -i`, `</dev/null`, canonical fixture path, minimal `PATH` with `python3` precondition).
4. Containment baselines: sha256 of the real `~/.codex/hooks.json` (if present) and `git -C "$WT" status --porcelain` — both re-checked at harness end to prove the real HOME and the repo were never touched (fixtures symlink into the worktree; a faulty lane writing through them would dirty it).
5. Record `implementation_base_sha` = this plan's commit SHA.

Risk/rollback: none (read-only). Scenarios: enabling only.

### T2 — The fix: rewrite `register_codex_global`'s uninstall branch

**Edit region:** `scripts/install.sh:304-323` at base (the whole `if uninst:` block through its `sys.exit(0)`). Locate by `if uninst:` following the `ours = {h["command"] …}` line; the block ends at the `sys.exit(0)` before `added = 0`.

1. Replace the block with the Design's pruning → reconstruction → mode-dispatch structure (prune all events; isinstance-guarded exact-command ownership; emptied-by-this-run container dropping with pre-existing-empty survival; `removed == 0` early no-op exit; `delete = not data`; one marked dry line per outcome; real delete without backup; real rewrite with `copy2` + house atomic write; report after mutation).
2. Do not touch: the `expected` table, the parse preamble, `ours`, the install branch, the bash wrapper, any other function.
3. `bash -n scripts/install.sh` again; commit alone (revertible unit).

Risk/rollback: single-function edit; `git revert` of this commit restores the base branch exactly. The failure modes are the ones T3's matrix pins — predicate edges (covered by the enriched seeds) and report drift (covered by grep contracts). Scenarios: S-001–S-007 (code side), S-008/S-009 (by not touching the install branch).

### T3 — Fixture harness + verification runs (the spec's locking evidence)

Create `docs/progress/dryrun-uninstall-safety-loop.md`; record every command block and its observed results there as the run happens (re-runnable). All runs through `run_install`; every fixture single-use; snapshots taken after seeding and before each invocation, stored **outside** the fixture HOME; walker is inline python recorded in the progress doc — `os.lstat`-based (never follow symlinks), recording path, type, mode, symlink target, and sha256 of regular files, over the whole fixture HOME for dry runs and over `$FIXTURE/.codex` for real runs.

1. **Seeds** (each `$FIXTURE/.codex/hooks.json` unless noted):
   - *only-ours* — one real flagless `run_install` into a pristine fixture (exercises the install path; yields the genuine 14-registration file). Assert post-seed: exactly the 14 owned commands present, parsed-JSON shape as `expected` prescribes.
   - *mixed-entries* — copy of only-ours, mutated in place: append a foreign-only matcher entry (`{"matcher":"Foreign|Tool","hooks":[{"type":"command","command":"echo foreign-only"}]}` under PostToolUse); append `{"type":"command","command":"echo foreign-mixed"}` and a near-miss (`python3 "$HOME/.claude/hooks/test-quality-reminder.py" extra-arg`) into the Bash-matcher entry's handler list; **[plan-added]** duplicate one owned handler, add an owned command under a matcher value the installer never writes, add `{"type":"command","command":["echo"]}` (unhashable).
   - *mixed-toplevel* — copy of only-ours plus `"model": "gpt-5.2-codex"`.
   - *mixed-minus-one* (**D1**) — mixed-entries construction with one owned handler removed from the base first.
   - *foreign-only*, *empty* (`{}` and a `{"hooks": {}}` variant), *invalid-json*, *invalid-array* (valid JSON, top-level array), *absent* — hand-built with `.codex` containing **only** `hooks.json` (no `AGENTS.md`, so the sibling rules lane cannot touch `.codex` and the S-006 "nothing under `~/.codex` created or modified" assertion is non-vacuous); stored in non-canonical formatting (compact, no trailing newline) so a spurious rewrite byte-diffs.
   - *pre-baked backup* variants of only-ours and mixed-entries — a sentinel `.bak` with distinguishable bytes beside the file.
2. **Pre-fix demonstration (runs before nothing else is asserted post-fix; proves the harness can fail — spec Proposed Surface step 5):** extract `git show "$implementation_base_sha":scripts/install.sh` into the scratch and run it via the same wrapper (its repo-relative lanes no-op under nullglob — harmless; the Codex heredoc is self-contained, verified by reading and by the planning probe). Three single-use fixtures: only-ours × `--dry-run --uninstall` (assert the file is **really gone** — defect 1); mixed-entries × `--uninstall` (assert the report claims removals while every owned command remains on disk — defect 3); mixed-toplevel × `--uninstall` (assert the file is gone with the `model` key — defect 2). Each demo also asserts the lane header appeared (a silently skipped lane would otherwise pass vacuously).
3. **Post-fix matrix** — every seed × `--dry-run --uninstall` and × `--uninstall`, plus regressions and idempotence (below). Per-run assertions:
   - lane header `• Codex global hooks` present, **exactly one** outcome line matching the fixture's `hooks.json` path (path-scoped grep — sibling lanes share vocabulary), and the expected phrasing per the Design's report matrix; dry outputs additionally match `\[dry-run\]` and `nothing written` on the outcome line, and **negative-grep** the performed phrasings (`^  removed `, `: removed [0-9]+ registrations`);
   - whole-HOME snapshot identity for every dry run; `.codex`-tree assertions for real runs scoped to `hooks.json*` paths (install-derived fixtures legitimately lose `AGENTS.md` to the marker lane — allowed delta, recorded per run);
   - file-state per scenario: S-001 byte-identical, sentinel `.bak` untouched; S-002 byte-identical + marked preview; S-003 file absent, no `.bak` created, sentinel untouched; S-004 file re-parsed equals the **hand-built** expected survivor document (never computed with the same pruning logic; compare `json.dumps` strings for exactness including list order), `.bak` byte-equal to the pre-run snapshot, removal count = owned handlers actually absent (15 + plan-added duplicates, per seed content); S-005 file = `{"model": …}` with `.bak`; S-006 byte-identical / still absent, `.codex` untouched, "nothing to remove"; S-007 skip line `skip     ~/.codex/hooks.json (registration failed)` on stderr, byte-identical, run exits 0;
   - every run exits 0.
4. **Regressions:** mixed-minus-one × flagless (S-008: exactly the one missing registration re-added — no duplicates of the present 13, foreign content preserved, `.bak` byte-equal to pre-run, merge reported) and × `--dry-run` (S-009: previews exactly `+1 … (nothing written)`, byte-identical); full mixed-entries × flagless (idempotence observation: `already registered`, no write) — all also asserting the install-side report lines for the fixture's path.
5. **Idempotence:** re-run `--uninstall` on a post-rewrite mixed fixture — no-op, `.bak` unchanged.
6. **Closeout of the run:** containment re-checks (real `~/.codex/hooks.json` sha unchanged, repo porcelain clean, scratch removed via the trap); record all results in the progress doc.

Risk/rollback: harness-only (plus the progress doc); a red assertion is either a T2 defect (fix forward within T2's scope, re-run the matrix) or an out-of-scope lane defect (record + hand off, never fix here). Scenarios: S-001–S-009 (verification side).

### T4 — Maintained claims match the fixed behavior (S-010)

1. `.agents/hooks/README.md:61` (base) — the "Automatic (recommended)" paragraph's sentence beginning "Each merge is safe: …": retire the exception clause ("honored on every lane except the Codex global layer's uninstall branch — … reports removals without persisting them") and state the fixed contract: `--dry-run`/`--uninstall` honored on every lane; the Codex global uninstall removes only installer-owned registrations, preserves foreign entries and unrelated top-level config with a backup beside the rewrite, and removes the file only when it holds nothing else.
2. `scripts/install.sh:254-260` (base) — the function's doc comment: extend the final "Idempotent: …" sentence to match (dry honored; only-ours removal; foreign entries and top-level config preserved; file removed only when it holds nothing else). Locate by quoted text after line shifts from T2.
3. Grep gates: no occurrence of "except the Codex global layer" remains anywhere in the repo; `bash -n` still clean; commit.

Risk/rollback: two localized doc edits; revert with the task commit. Scenarios: S-010.

### T5 — Conformance matrix + closeout prep

1. Produce `docs/spec/dryrun-uninstall-safety.conformance.md` via the `spec-conformance` skill's discipline, following the #37 matrix shape (`docs/spec/stale-artifact-counts.conformance.md`): section-by-section matrix mapping all ten scenarios (each Conformed with file:line + harness-run evidence, or Diverged/Not-built with reasons), Proposed Surface reconciliation (fixture procedure as run vs as specced, including the D1–D3 decisions), hand-offs (the three fixed-input observations from Current state), boundary + coverage proof (`{audited: [S-001…S-010 + Proposed Surface], unreconciled: []}` or waived-with-reason), landing record.
2. Flip the spec status frontmatter `draft` → `implemented` and update the `docs/spec/README.md` row (the #37 `7feb1a3` pattern).
3. Closeout prep for the Backlog parent: numstat vs expected impact; note that issue state, push, and PR remain the parent's calls (never ours).

Risk/rollback: docs only. Scenarios: coverage proof for all.

## Expected impact

`scripts/install.sh`: one function's uninstall branch rewritten (~20 lines → ~45), doc comment sentence extended; `.agents/hooks/README.md`: one sentence; new files: this plan, `docs/progress/dryrun-uninstall-safety-loop.md`, `docs/spec/dryrun-uninstall-safety.conformance.md`; spec status flip + index row status. No interface, flag, registration-table, or other-lane changes. Diagnostic, not an acceptance threshold.

## Task → scenario map

| Task | Scenarios |
|---|---|
| T1 | enabling (no scenario) |
| T2 | S-001, S-002, S-003, S-004, S-005, S-006, S-007 (code); S-008/S-009 (by non-interference) |
| T3 | S-001–S-009 (verification + regression evidence) |
| T4 | S-010 |
| T5 | coverage proof, 10/10 |

## Scenario → validation map (all at the fixture layer — the spec's chosen lowest faithful layer)

| Scenario | Fixture runs (T3) | Decisive assertions |
|---|---|---|
| S-001 | only-ours × dry-uninstall (+ pre-baked variant) | whole-HOME snapshot identity; marked would-remove line with count; no performed phrasing; `.bak` untouched |
| S-002 | mixed-entries, mixed-toplevel × dry-uninstall (+ pre-baked) | byte-identity; marked would-rewrite line; negative grep on performed phrasings |
| S-003 | only-ours × uninstall (+ pre-baked) | file absent; no `.bak` created; sentinel `.bak` intact; `removed … (N)` line |
| S-004 | mixed-entries × uninstall (+ pre-baked) | survivors equal hand-built expected doc (order-exact); `.bak` = pre-run bytes; count = owned handlers gone |
| S-005 | mixed-toplevel × uninstall | file = `{"model": …}`; `.bak` = pre-run bytes |
| S-006 | foreign-only, `{}`, `{"hooks":{}}`, absent × uninstall (+ dry) | byte-identity / still absent; `.codex` tree unchanged; "nothing to remove" |
| S-007 | invalid-json, invalid-array × uninstall (+ dry) | skip line on stderr; byte-identity; exit 0 |
| S-008 | mixed-minus-one × flagless | exactly +1 re-added; foreign preserved; `.bak` = pre-run; merge reported |
| S-009 | mixed-minus-one × dry | `+1 … (nothing written)` preview; byte-identity |
| S-010 | T4 greps | no exception clause anywhere; doc comment describes fixed behavior |

## Risks / rollback

- **Predicate edges** (pre-existing empties, unhashable commands, owned-under-foreign-event) — covered by enriched seeds; every case appears in the matrix, so a wrong classification fails a named assertion. Rollback: revert T2.
- **Report-string drift** between Design and implementation — T3's grep contracts pin the vocabulary; wording changes must update the greps in the same commit.
- **Whole-HOME dry assertion firing on another lane's dry defect** — would be a new finding, not a plan failure: record, hand off, keep this change's scope (spec Non-Goals). No other lane exhibited dry writes at base (verified; the probe showed the AGENTS.md lane previewing correctly).
- **Vacuous passes** — mitigated: lane-header assertion, exactly-one-outcome-line assertion, invalid-seed skip assertion, non-canonical no-op seeds, hand-built expected survivors, containment re-checks.
- **Transient writes invisible to before/after snapshots** — inherent limit of final-state assertions; the dry branch exits before any filesystem call by construction (structural ordering), noted in the matrix.
- Each task is one revertible commit; the branch never touches the main checkout and is never pushed by us.

## Non-goals

From the spec: no new flags/report redesign; no behavior change outside `register_codex_global`'s uninstall handling; no change to what the installer registers; no JSONC tolerance for `~/.codex/hooks.json`; no fault-injection scenarios for disk-write failures; no test framework (verification stays script-level and recorded); the committed repo-level `.codex/hooks.json` untouched. From the oracle reconciliation (rejected hardenings): staged backup publication, `.bak`-destination pre-checks (directory/symlink at the backup path), temp-file cleanup on failure, and guard-level skip-line rewording — house-pattern parity governs; recorded here and in the conformance hand-offs. The duplicate-JSON-key parser limit stays a recorded hand-off.
