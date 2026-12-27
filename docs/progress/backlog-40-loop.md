# rpw#40 — File-backend engine: status flip left consumer archive uncommitted

## Metadata
- **Lineage:** Backlog fix-run (operator picks 2026-12-27, item 2a); single-child run — spec/plan folded; issue body + engine contract are the contract.
- **Epoch:** 1 — `initialization_complete`
- **Invocation mode:** orchestrated (escalation principal = Backlog; landing pre-assigned: push branch → PR → squash-merge → verify auto-close).
- **Authorization:** revision 1, issuer backlog; git_scope = #40 worktree branch in rpw + PR/merge on moonray/repoprompt-workflows; issue_scope [rpw#40]; stop=false.
- **Worktree:** `.repoprompt-worktrees/repoprompt-workflows/rp-worktree-backlog-40-filebackend-commit`, branch `backlog/40-filebackend-commit`.
- **base_sha:** 45e68b40c83517daa561584beafd9748d9a11dc7 (= origin/main; implementation base same).
- **Pre-existing dirtiness:** worktree freshly cut from origin/main — empty.
- **Contract:** issue moonray/repoprompt-workflows#40 + SKILL.md §File backend ("A status or item change commits the item **and** its synced index together — both or neither").
- **Constraints source:** rpw AGENTS.md + global rules (git safety, stable IDs, test quality, review quality, minimalism); no AI-attribution lines.

## Diagnosis (verified)
- **Suspect 1 (bypass path) — CONFIRMED:** no engine layer commits. `issue.sh` mutates item+index and exits 0; `tw.py` file-backend `create`/`status`/`close` print `ok:true`; `close.sh` (archive-side accessor) mutates via `issue.sh close`. All three paths reproduced exit-0-over-dirty-ledger.
- **Suspect 2 (swallowed commit failure) — ruled out as stated:** there was no commit step to swallow; the defect is its absence. The fix surfaces every commit failure as a typed error.
- **Suspect 3 (raw edit masquerading) — engine can't prevent external edits, but now refuses loudly:** `ledger_clean` rejects a dirty/untracked ledger before mutating instead of sweeping it.

## Fix (branch commits 2e65255 + review round)
- `issue.sh`: every mutation runs `ledger_clean` (loud refusal on ledger dirt; `--untracked-files=all`, `--literal-pathspecs`), `ledger_snapshot` (rollback phase armed only after both snapshots are durable), then the mutation, `write_index` (return-style; callers restore on failure), and `ledger_commit` — one pathspec-confined `git commit -q` of exactly item+index; idempotent no-op flips commit nothing; add/commit failures restore files + staged entries and fail with pinned messages; post-commit dirtiness (hook) is reported, never silent. Signals exit (no trap-resume-without-lock): `mutating` phase rolls back at EXIT, `committing` phase reconciles against git's actual state — a completed commit is never rolled back. Restore failures keep the snapshots and name their paths; the lock is always released.
- `tw.py`: pinned mappings — "ledger dirty"→`conflict`, "ledger commit failed"/"ledger restore failed"/"ledger not clean after commit"→`blocked`; `_referencing_commit` excludes ledger-ONLY referencing commits (engine housekeeping cannot satisfy the close gate; mixed work+ledger commits and empty anchors still count), resolved with engine precedence (`_effective_issues_dir`: ambient `TW_ISSUES_DIR` > config > default), parsed NUL-delimited with `--diff-merges=first-parent`.
- `SKILL.md`: contract sentence now engine-enforced; raw-engine line carries commit discipline; close-evidence wording excludes ledger-only commits.

## Review ledger (3-lane oracle group, two substantive rounds)
- Round 1 (diff delivery failed at transport; lanes refused blind review — correct): still produced one accepted finding — evidence exclusion was any-touches-ledger, wrongly rejecting historical mixed work+ledger commits → fixed to ledger-only + `test_mixed_work_and_ledger_commit_counts_as_evidence`. Two hardening items accepted: signal-mid-mutation rollback, snapshot retention on restore failure.
- Round 2 (full patch delivered via git-diff artifacts; 3 lanes, 12+ findings): accepted+fixed — snapshot-failure armed rollback before snapshots existed (file deletion risk → phase arms post-snapshot; `test_snapshot_failure_leaves_ledger_untouched`); POSIX signal traps resume execution/steal locks/roll back completed commits (→ exit-traps + committing-phase reconciliation; `test_issue.sh` mid-commit TERM invariant); `git commit` stdout corrupted `create`'s first-ID parse on ID-named branches (→ `commit -q`; branch-name test); evidence dir used config while engine honors ambient `TW_ISSUES_DIR` (→ `_effective_issues_dir`; ambient-dir close test); `grep -v` lock filter over-hid (→ removed; empty dirs never listed); `status.showUntrackedFiles=no` hid raw files (→ `--untracked-files=all`; test); wildcard dir names selected wrong paths (→ `--literal-pathspecs`; bracket-dir test); unborn-HEAD `rm --cached` swallowed failures (→ `--ignore-unmatch` + converge check); restore-fail-in-trap leaked the lock (→ cleanup never exits early); "snapshots kept" was false (→ `keep_snapshots` flag); index-failure lost its typed code (→ "could not write index for"); `write_index` clobbered caller `$id`/`$f` (→ wid/wf); merge-commit evidence masquerade (→ `--diff-merges=first-parent`); stray temps blocked the ledger (→ `ledger_tmp` cleanup); post-commit hook dirt was silent (→ pinned "ledger not clean after commit").
- Rejected with reason: executable-index mode nit (mode normalizes within the same atomic commit; rollback preserves destination mode).
- Accepted residuals (recorded): external writer mutating ledger files under the engine lock can still emit an empty-field index row (thin window, identical to pre-fix behavior, caught loudly by the next `ledger_clean`); configured `issues_dir` that is a PARENT of the fixed migration-journal path makes mid-migrate journal dirt refuse later rows loudly (resumable; default config keeps the journal outside the ledger).
- Round 3: fresh-lane confirmation over the final diff — pending; result recorded here when observed.

## Validation log
- Baselines (pre-fix, worktree): `test_issue.sh` passed; `test_tw.py` 94 tests OK.
- Pre-fix repro (sandbox temp repo, fixture ledger): raw `issue.sh status` → exit 0 + ` M` item + ` M` index; `tw.py status` → `ok:true` + same residue; `close.sh` → `closed` + same residue.
- Post-fix (same sandbox, hardened engine): all three paths → 0 dirty paths, one `track-work: …` commit each (pair); failing pre-commit hook → `ledger commit failed: …`, files restored, ledger clean, item unchanged; raw edit → `ledger dirty: …` refusal, only the raw edit remains.
- Suites (final): `test_issue.sh` passes (incl. snapshot-failure, mid-commit TERM signal, rollback, raw-edit refusal); `test_tw.py` 106 tests OK (94 pre-existing + 12 new, incl. mixed-commit evidence, ambient-dir close, ID-named branch, hidden-untracked, bracket-dir).
- Oracle rounds: group `05902A63…` (3 lanes) ×3 (blocked delivery, full review, confirmation).

## Task ledger
| task | status | evidence |
|---|---|---|
| repro (3 paths, pre-fix) | done | Validation log |
| engine fix (issue.sh) | done | commit 2e65255 + review round |
| CLI fix (tw.py) | done | commit 2e65255 + review round |
| locking tests | done | 12 new tests, 106 OK |
| SKILL.md + conformance | done | S-009/S-016/S-038 rows updated |
| review (3-lane × 2 substantive) | done | Review ledger above |
| land (push → PR → merge → close) | pending | — |

## Resume note
Branch `backlog/40-filebackend-commit` (worktree path above) holds the complete fix; if landing is interrupted, resume at: push branch → open PR (base main, body = repro+fix+test, "Closes #40") → squash-merge with (#40) in the subject → verify issue auto-close.
