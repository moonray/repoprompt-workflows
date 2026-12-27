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
- Rejected with reason: executable-index mode nit (mode normalizes within the same atomic commit; rollback preserves destination mode); pre-commit hook "injecting" other paths into a pathspec commit (git builds partial commits from HEAD + named paths; the hook's index changes stay out).
- Round 3 (2 of 3 lanes; opus down on a provider rate limit — gap reported): adopted — commit-boundary reconciliation now compares HEAD, not pair-dirtiness (`commit_head` capture); trap-path restore failures keep snapshots and report them; post-commit cleanliness check widened to the whole ledger; `set_field` temp tracked; pinned ledger mappings ordered before content heuristics (a hook's symlink-ish stderr can't reclassify a commit failure); `--no-renames` on the evidence walk; `_effective_issues_dir` mirrors engine semantics exactly (nonempty ambient > unset→config > empty→hard default) with canonical component normalization; degenerate repo-root ledger errs safe (everything excluded); envelopes/list report the effective dir; `write_index` validates every field per row and refuses loudly (this RETIRES the earlier accepted-residual claim that `ledger_clean` would catch a committed malformed row — content-clean dirt is invisible to status, so the row must never be written); TERM regression test marker-synced so it cannot pass without exercising the interrupt.
- Rejected with reason (round 3): competing-glob directories under a bracket-named `issues_dir` (the engine's shell glob loops are literal-fallback only without a competitor; pre-existing on old code; pathological config — the narrow `ensure_dir` walk is fixed with `set -f`, the iteration loops stay documented-residual); gitignored individual item files entering the index (pre-existing index-mirrors-dir semantics; the SKILL's gitignore guard is dir-level); executable-README mode (re-rejected, scenario requires an exec-bit markdown index plus a rejected commit).
- Self-inflicted, caught, fixed during round 3: the single-pass row accumulation initially stripped each row's trailing newline (POSIX command substitution) — the engine suite caught it (`1 = 4` README rows) and a scratch repro confirmed; fixed with a literal quoted newline in the assignment.
- **Operator-visible incident (this session, fully remediated):** one scratch verification run forgot to pin its cwd, so the engine resolved `repo_root` to the keryx main checkout and made 3 pathspec-confined commits there (`eaed8bb`/`0b7dcca`/`e70f215`, `.agents/issues` only, never pushed), overwriting the retired-ledger tombstone README. Remediation restored the repo byte-identical: `reset --soft 3a209a4` + targeted restores; verified HEAD `3a209a4`, clean tree, README blob `ec18604` exactly as pre-incident. Root cause was sandbox discipline (unpinned cwd), not engine behavior — but it is a live demonstration of why the engine's own pathspec confinement matters.
- Round 4 (final confirmation over the landed diff): pending; result recorded below when observed.

## Validation log
- Baselines (pre-fix, worktree): `test_issue.sh` passed; `test_tw.py` 94 tests OK.
- Pre-fix repro (sandbox temp repo, fixture ledger): raw `issue.sh status` → exit 0 + ` M` item + ` M` index; `tw.py status` → `ok:true` + same residue; `close.sh` → `closed` + same residue.
- Post-fix (same sandbox, hardened engine, re-verified after each review round): all three paths → 0 dirty paths, one `track-work: …` commit each (pair); failing pre-commit hook → `ledger commit failed: …`, files restored, ledger clean, item unchanged; raw edit → `ledger dirty: …` refusal, only the raw edit remains.
- Suites (final, after round-3 fixes): `test_issue.sh` passes (incl. snapshot-failure, marker-synced mid-commit TERM, rollback, raw-edit refusal); `test_tw.py` 106 tests OK (94 pre-existing + 12 new, incl. mixed-commit evidence, ambient-dir close, ID-named branch, hidden-untracked, bracket-dir).
- Oracle rounds: group `05902A63…` — round 1 blocked-delivery (correct refusal, still yielded the mixed-commit fix), ACK probe, round 2 full review (fixes landed), round 3 confirmation (2/3 lanes; opus provider-limit outage reported), round 4 final confirmation pending.

## Task ledger
| task | status | evidence |
|---|---|---|
| repro (3 paths, pre-fix) | done | Validation log |
| engine fix (issue.sh) | done | commit 2e65255 + review round |
| CLI fix (tw.py) | done | commit 2e65255 + review round |
| locking tests | done | 12 new tests, 106 OK |
| SKILL.md + conformance | done | S-009/S-016/S-038 rows updated |
| review (3-lane rounds 1–3) | done | Review ledger above |
| land (push → PR → merge → close) | pending | — |

## Resume note
Branch `backlog/40-filebackend-commit` (worktree path above) holds the complete fix; if landing is interrupted, resume at: push branch → open PR (base main, body = repro+fix+test, "Closes #40") → squash-merge with (#40) in the subject → verify issue auto-close.
