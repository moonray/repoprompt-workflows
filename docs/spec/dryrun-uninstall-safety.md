---
title: Codex Global Hooks Uninstall Safety
issue: 41
status: active
---

# Codex Global Hooks Uninstall Safety

## Problem

`scripts/install.sh`'s `register_codex_global` (scripts/install.sh:254-353) maintains the global Codex hook layer `~/.codex/hooks.json`, and its own doc comment promises: "Idempotent: merges our registrations into an existing file without touching foreign entries; --uninstall removes only entries that are exactly ours." The uninstall branch (scripts/install.sh:304-323) diverges from that promise in three verified ways (issue #41, verified at base 45799d4):

- **No dry guard before the deletion.** When its removal pass empties the hooks object, the branch deletes the file with a bare `os.remove` (scripts/install.sh:320) — no `dry` check precedes it, so `bash scripts/install.sh --dry-run --uninstall` performs the real deletion. Every other lane in the script (`manage()`, `register_claude_settings`, `register_opencode_global`, `generate_runtime_rules`, and this function's own install branch at scripts/install.sh:340) prints the would-be mutation instead under `--dry-run`; this branch is the sole outlier.
- **Whole-file deletion discards unrelated config.** The delete condition (scripts/install.sh:318) tests only the `hooks` object's contents, ignoring every other top-level key in the document — a file whose hooks are all ours but that also carries foreign top-level config (e.g. a `model` key) is deleted whole, foreign config included.
- **Report without persist.** When foreign entries remain after the removal pass, the branch prints "removed N registrations" (scripts/install.sh:322) but never writes the file — removals are reported that did not happen on disk.

The #37 landing already narrowed `.agents/hooks/README.md`'s merge-safety paragraph to document this lane as the one exception ("`--dry-run` / `--uninstall` honored on every lane except the Codex global layer's uninstall branch" — .agents/hooks/README.md:61) rather than fixing the script. An operator previewing an uninstall with `--dry-run` loses the file for real; one trusting the report on a mixed file believes removals persisted that did not.

## Goals

1. `--dry-run` mutates nothing on any code path of the installer's Codex global-layer maintenance — the dry check precedes every mutation, the uninstall deletion included; with this fix every lane of the installer honors `--dry-run` (the other lanes already do, verified at base 45799d4) (issue criterion a).
2. A real `--uninstall` removes exactly the installer-owned registrations and persists the result — every foreign hook entry and every unrelated top-level key survives in the live file, and the report matches what actually left the file (issue criteria b and c).
3. A real `--uninstall` on a file containing only installer-owned registrations removes the file cleanly — its entire content was ours, so nothing of the user's is lost — with a truthful report in both dry and real modes.
4. Dry-run output previews the exact per-state outcome (would-delete vs would-rewrite-with-foreign-preserved), never phrasing a removal as performed.
5. The install path's existing merge safety and dry discipline are unchanged.
6. The maintained claims about this lane — the hooks README's merge-safety paragraph and the function's doc comment — match the fixed behavior; the #37 exception clause is retired.

## Non-Goals

- No new flags or report redesign: `--dry-run`, `--uninstall`, and the lane's single-line-per-outcome report shape stay; only guard placement and truthfulness change.
- No behavior change outside `register_codex_global`'s uninstall handling: `manage()`, `register_claude_settings`, `register_opencode_global`, `generate_runtime_rules`, and this function's install branch keep their current behavior — regression-guarded (S-008/S-009), not redesigned.
- No change to what the installer registers: the `expected` registration table is fixed input.
- No JSONC/comment tolerance for `~/.codex/hooks.json` — the opencode lane's jsonc skip is a different file's contract; an unparseable or wrong-shape file stays a skip, never a mangle or delete (S-007).
- No fault-injection scenarios for disk-write failures: the lane's non-fatal skip convention (Constraints) is preserved and write ordering follows the house pattern (backup, then write, then report) — a failed write reports a skip, never a performed removal — pinned by convention, not a dedicated scenario.
- No test framework introduced: verification stays script-level (`bash -n` + the fixture procedure in Proposed Surface), performed and recorded re-runnable in the change's progress doc.
- The committed repo-level `.codex/hooks.json` (the project adapter for consumers without the global layer) is untouched.

## Constraints

- **Chosen design — owned-entries-only removal.** A real uninstall removes exactly the installer-owned registrations and persists the result: when anything the installer does not own remains — foreign hook entries (pre-existing empty event containers included), or any other top-level key — the pruned document is written back, with a byte-exact `.bak` beside it holding the immediately pre-write bytes (house style — every other writer in the script backs up before changing; the fresh backup overwrites any earlier one, and a pre-existing `.bak` is never deleted by us). Containers this run's removal emptied are dropped from the written document — matcher entries whose handler list emptied, event keys that emptied, the hooks object itself if it empties. The file is deleted only when this run removed at least one owned registration AND nothing remains that this run did not remove — no hook entries, no event keys (a pre-existing empty event counts as remaining content), no other top-level keys; the deletion creates no backup, because everything discarded was exactly ours (the `generate_runtime_rules` marker-file precedent). An already-empty document (`{}`, `{"hooks": {}}`) or one holding nothing of ours is a no-op on every path: zero removals in a run means no mutation. The dry check precedes every mutation on every path — preview text replaces the mutation, exactly as the script's other lanes already do. **Rejected alternative:** keep whole-file deletion on every uninstall, adding a byte-exact backup beside the file and correcting the doc comment's promise — rejected because it still discards foreign top-level config from the live file (the issue names that loss as part of the defect), and because the sibling registry `register_claude_settings` already establishes the house pattern this design matches (uninstall strips ours, persists, backs up before writing).
- **Ownership and counts (unchanged from current behavior):** a hook entry belongs to the installer iff its `command` string is exactly one of the registrations the installer writes — a foreign command that merely contains one of ours is foreign, and differences in matcher, statusMessage, or timeout do not make an owned entry foreign. Everything else survives an uninstall: hook entries under events the installer registers, entries under events it doesn't, pre-existing empty containers, and every top-level key other than the hooks object. Report counts are individual hook entries removed in this run (a duplicated owned command on disk counts once per copy), not events or matcher groups.
- **The lane stays non-fatal:** any parse or write failure reports a skip and never aborts the installer run (current behavior — the bash guard counts a skip and the run continues).
- **Verification safety:** every verification run targets a fixture `HOME` only; the real `~/.codex/hooks.json` is never a target of any check.
- **Locking evidence:** the fixture procedure (Proposed Surface) is the change's verification contract; its run and results are recorded in the change's progress doc so the procedure is re-runnable.

## Scenarios

### S-001: Dry-run uninstall on an all-ours file is read-only and previews the deletion
- **Given** `~/.codex/hooks.json` holding only the installer's registrations (the state a fresh real install produces) and nothing else
- **When** `scripts/install.sh --dry-run --uninstall` runs against that HOME
- **Then** the file is byte-for-byte unchanged, no new backup artifact appears (any pre-existing backup is untouched), and the lane's report states that the file would be removed, how many registrations would go with it, and that nothing was written

### S-002: Dry-run uninstall on a mixed file previews the rewrite, not a performed removal
- **Given** `~/.codex/hooks.json` holding the installer's registrations plus foreign content — at least one foreign hook entry or a foreign top-level key
- **When** `scripts/install.sh --dry-run --uninstall` runs against that HOME
- **Then** the file is byte-for-byte unchanged with no new backup artifact, and the report states how many owned registrations would be removed and that the file would be rewritten with the foreign content preserved — carrying the lane's dry-run/nothing-written marker, with no line phrasing a removal as performed

### S-003: Real uninstall on an all-ours file removes it
- **Given** `~/.codex/hooks.json` holding only the installer's registrations and nothing else
- **When** `scripts/install.sh --uninstall` runs against that HOME
- **Then** the file is gone, the report states the file was removed and how many registrations went with it, no backup is created, and any pre-existing backup is left untouched

### S-004: Real uninstall on a mixed file persists the removal and preserves foreign entries
- **Given** `~/.codex/hooks.json` holding the installer's registrations plus foreign entries in more than one shape: a foreign-only matcher entry, a matcher entry mixing one owned and one foreign handler, and a near-miss command that contains an owned command's text without matching it exactly
- **When** `scripts/install.sh --uninstall` runs against that HOME
- **Then** the file on disk holds zero installer-owned registrations and every foreign entry intact — same entries, same order, same fields as seeded, still valid JSON — a byte-exact `.bak` of the immediately pre-run file sits beside it, and the report's removal count matches the owned entries that actually left the file

### S-005: Real uninstall preserves unrelated top-level config
- **Given** `~/.codex/hooks.json` holding the installer's registrations in its hooks object plus one foreign top-level key alongside it
- **When** `scripts/install.sh --uninstall` runs against that HOME
- **Then** the file is not deleted — it persists with the foreign top-level key intact and zero installer-owned registrations, with a byte-exact `.bak` beside it

### S-006: Uninstall owning nothing mutates nothing
- **Given** `~/.codex/hooks.json` holding only foreign entries, an already-empty document (`{}` or `{"hooks": {}}`), or no file present at all
- **When** `scripts/install.sh --uninstall` runs against that HOME
- **Then** the seeded file is byte-for-byte unchanged (or stays absent), nothing under that HOME's `~/.codex` is created or modified, and the report says nothing to remove

### S-007: Uninstall on an unparseable or wrong-shape file skips without touching it
- **Given** `~/.codex/hooks.json` containing invalid JSON, or valid JSON whose top level is not an object
- **When** `scripts/install.sh --uninstall` runs against that HOME
- **Then** the file is byte-for-byte unchanged and the lane reports a skip (non-fatal — the installer run continues and exits clean), never deleting or rewriting it

### S-008: The install path's merge safety is unchanged
- **Given** `~/.codex/hooks.json` holding the installer's registrations plus a foreign hook entry and a foreign top-level key
- **When** `scripts/install.sh` (no flags) runs against that HOME
- **Then** the merge behaves as before the fix: no duplicate registrations are added, the foreign entry and the foreign top-level key remain, a byte-exact `.bak` precedes the change, and the run reports the merge

### S-009: The install path's dry-run stays read-only
- **Given** `~/.codex/hooks.json` holding the installer's registrations plus a foreign hook entry
- **When** `scripts/install.sh --dry-run` runs against that HOME
- **Then** the file is byte-for-byte unchanged with no new backup artifact, and the report previews exactly the merge count a real run would add, with a nothing-written statement

### S-010: Maintained claims match the fixed behavior
- **Given** the #37 landing narrowed `.agents/hooks/README.md`'s merge-safety paragraph to document the defect ("honored on every lane except the Codex global layer's uninstall branch") while `register_codex_global`'s doc comment in `scripts/install.sh` promises only-ours removal
- **When** the fix lands and both claims are read against the fixed script
- **Then** the README paragraph claims `--dry-run`/`--uninstall` safety on every lane with no exception clause, and the doc comment accurately describes the fixed uninstall behavior — dry honored; only-ours removal; foreign entries and top-level config preserved; file removed only when it holds nothing else

## Proposed Surface

No new flags, parameters, or files; the change's surface is the existing `--dry-run` / `--uninstall` contract on this lane and the verification fixture below.

### Verification harness (fixture procedure — the locking evidence)

1. **Syntax gate:** `bash -n scripts/install.sh` exits clean.
2. **Isolation:** every run uses a throwaway fixture `HOME` (a fresh temp directory) and aborts before any run unless `$HOME` resolves inside it; the real `~/.codex/hooks.json` is never a target. The lane resolves its target from `$HOME` alone (verified at spec time — the script honors no `CODEX_HOME`-style override), so the fixture fully contains it. `python3` present is a precondition, and each run asserts the Codex lane's own report line appears (a silently skipped lane would otherwise pass every "unchanged" assertion vacuously).
3. **Seeds** (each a fixture `$HOME/.codex/hooks.json`, except *absent*):
   - *only-ours* — produced by one real flagless install run into a pristine fixture HOME (yields the genuine file and exercises the install path);
   - *mixed-entries* — *only-ours* plus a foreign-only matcher entry, a matcher entry mixing one owned and one foreign handler, and a near-miss command containing an owned command's text without matching it exactly;
   - *mixed-toplevel* — *only-ours* hooks plus one foreign top-level key;
   - *foreign-only* — no owned registrations;
   - *empty* — `{}`;
   - *invalid* — not valid JSON, and a valid-JSON top-level array variant;
   - *absent* — no file;
   - *pre-baked backup* variants of *only-ours* and *mixed-entries* — a byte-exact fake `.bak` placed beside the file, to pin pre-existing-backup semantics per mode.
4. **Runs:** every seed × `--dry-run --uninstall` and `--uninstall`; plus regression runs on *mixed-entries* × `--dry-run` and flagless. Snapshot the fixture's `~/.codex` tree (and, for dry runs, the whole fixture HOME) before each run.
5. **Assertions (per the scenarios):** byte-identity of the file against its snapshot for every no-mutation case; file absence for the deletion case (S-003); a byte-exact `.bak` equal to the immediately pre-run snapshot for every rewrite case and the install merge (S-004/S-005/S-008); pre-baked backups untouched in dry, no-op, and delete cases (S-001/S-002/S-003/S-006); stdout greps for the report content each scenario states (dry marker + nothing-written, counts, would-vs-performed wording, the lane's line present); every run exits 0 (the lane is non-fatal and the installer completes). For every dry run, no path under the fixture HOME changes — existence, bytes, symlink targets. Before the fix lands, one demonstration run of the *only-ours*, *mixed-entries*, and *mixed-toplevel* seeds against the pre-fix script is recorded, showing the three defects (dry deletion, report-without-persist, foreign top-level key loss) — proving the harness can fail; the same fixtures pass after.

## Open Questions

None.
