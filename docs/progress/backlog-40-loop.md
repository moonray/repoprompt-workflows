# rpw#40 — File-backend engine: status flip left consumer archive uncommitted

## Metadata
- **Lineage:** Backlog fix-run (operator picks 2026-12-27, item 2a); single-child run — spec/plan folded; issue body + engine contract are the contract.
- **Epoch:** 1 — `initialization_complete`
- **Invocation mode:** orchestrated (escalation principal = Backlog; never ask end-user; landing pre-assigned: push branch → PR → squash-merge → verify auto-close).
- **Authorization:** revision 1, issuer backlog; git_scope = #40 worktree branch in rpw + PR/merge on moonray/repoprompt-workflows; issue_scope [rpw#40]; stop=false.
- **Worktree:** `.repoprompt-worktrees/repoprompt-workflows/rp-worktree-backlog-40-filebackend-commit`, branch `backlog/40-filebackend-commit`.
- **base_sha:** 45e68b40c83517daa561584beafd9748d9a11dc7 (= origin/main, fetched; implementation base same).
- **Pre-existing dirtiness:** worktree freshly cut from origin/main — empty.
- **Contract:** issue moonray/repoprompt-workflows#40 + SKILL.md §File backend ("A status or item change commits the item **and** its synced index together — both or neither").
- **Constraints source:** rpw AGENTS.md + global rules (git safety, stable IDs, test quality, review quality, minimalism); no AI-attribution lines.

## Diagnosis (evidence)
- `issue.sh` mutates item+index via lock + atomic mv, **never commits** — no `git commit` anywhere in the engine layer.
- `tw.py` file-backend `create`/`status`/`close` call `issue.sh`, read back, print `ok:true` — **no commit**; the both-or-neither promise exists only as SKILL.md prose (caller duty).
- Bypass paths that inherit the silence: raw `issue.sh` (documented "engine-level (raw)"), and `close.sh` (archive-side accessor, OWL-004) which mutates via `issue.sh close` with no commit. Suspect 1 ("path that bypasses the commit step") = CONFIRMED.
- Suspect 2 ("commit failure swallowed"): no commit step exists to swallow — the defect is the missing step, not a swallowed one. Fix must surface failures as typed errors (never swallow).
- Suspect 3 ("raw file edit masquerading"): engine cannot prevent external edits; fix makes the engine **refuse loudly** when a ledger path is dirty/untracked at mutation time instead of sweeping it into the engine's own commit.
- Interplay to preserve: `tw close` landed-evidence (`_referencing_commit`) greps log for `ISSUE-NNN`-referencing commits — engine ledger commits must NOT self-satisfy it (exclude ledger-touching commits from evidence; `--allow-empty` referencing commits remain valid per existing test contract).

## Plan
1. Repro in sandbox (pre-fix engine): status flip via `issue.sh` + `tw.py` + `close.sh` → exit 0 + dirty ledger (item+index uncommitted). Evidence captured below.
2. Fix `issue.sh`: mutations pre-check ledger-path cleanliness (loud refusal, pinned message) → mutate → snapshot → commit item+index together (pathspec commit) → on failure restore snapshots + loud pinned failure.
3. Fix `tw.py`: map pinned engine failures to typed codes (conflict/blocked); `_referencing_commit` skips ledger-touching commits.
4. Tests: locking tests in `test_tw.py` (flip leaves tree clean; commit-failure rollback; raw-edit refusal; engine commits ≠ landed evidence); engine suite (`test_issue.sh`) gains identity fixture + clean-tree + rollback + raw-edit assertions.
5. SKILL.md: contract text becomes engine-enforced; close-evidence wording updated.
6. Review diff, land: push → PR (Closes #40) → squash-merge → verify auto-close.

## Validation log
- Commands: `sh .agents/skills/track-work/scripts/test_issue.sh`; `python3 -m unittest test_tw -v` (cwd scripts dir). (fill results below as they land)

## Task ledger
| task | status | evidence |
|---|---|---|
| repro | pending | |
| engine fix (issue.sh) | pending | |
| CLI fix (tw.py) | pending | |
| locking tests | pending | |
| SKILL.md contract | pending | |
| review + land | pending | |
