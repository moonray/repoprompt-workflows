---
title: RPCE Tool Gotchas Skill
issue: none
status: implemented
---

# RPCE Tool Gotchas Skill

## Problem

RepoPrompt CE's workspace file tools (`apply_edits`, `file_actions`, MCP read/write) are scoped to the loaded workspace roots, and multi-edit batches can land partially or contradict the editor's expectation. Both facts are invisible until they bite: an out-of-root path fails with an error that reads as "file does not exist", and a "successful" edit batch can leave a duplicate definition or partial write that the next edit compounds. Agents re-learn both by failure — the `rpce-tool-gotchas` skill is the contract that encodes them so the failure does not have to happen again. A fourth fact concerns CLI identity: RepoPrompt CE ships a first-class CLI, `rpce-cli`, but stale managed skill/command copies still teach the dead name `rp-cli`, so a failed lookup under the taught name becomes a false "no CLI exists" claim. The shared-checkout fact reaches further than staging: parallel sessions switch branches and commit mid-flight, so a write made on a stale assumption lands on the wrong branch or atop unseen work, and an allegedly active issue may already be fixed by another session. A fifth fact concerns session-history search: the `history` tool's `search` matches one literal, case-insensitive substring with no boolean operators, so a multi-term query searches for that exact literal string instead of its terms.

## Goals

1. Fire on the right triggers — a plan involving files outside loaded roots, an RPCE file-tool failure on such a path, or follow-up work stacking on freshly batch-edited files — proactively, not only after an error. (S-001, S-003)
2. Route out-of-root file operations through Bash from the start — heredoc or anchored python, verified by read-back — never discovering the boundary by failure. (S-001)
3. Interpret an out-of-root tool error as a boundary fact, not a missing file — nothing recreated that was never lost, nothing assumed written that never was. (S-002)
4. Make the read-back, not the edit tool's success message, the state of record after a batch edit: re-read changed regions, run the cheapest syntax check, then build. (S-003)
5. Repair from observed file state when partial or contradictory outcomes surface, with the change's full verification re-run following — self-caused defects do not ship. (S-004)
6. Commit in shared checkouts from a verified staged set — concurrent sessions stage silently, pathspec commits cannot carry untracked files, and cited SHAs are observed in git output, never assumed. (S-005)
7. Route shell/scheduled RepoPrompt control through `rpce-cli` (`chat "…" --new`, `-w <id>` window/tab binding, `--launch-app`, `workspace list`), positioned against MCP tools (CLI = outside-session drivers; MCP = in-session work) — and never claim the CLI is missing from a single failed lookup: name variants and the machinery's own docstrings/config are checked first. (S-006)
8. In shared checkouts, re-verify branch and HEAD immediately before any write, isolate concurrent sessions on one repo into per-session worktrees, and read an allegedly active issue's latest comments plus the repo's recent `git log` before diagnosing it. (S-007)
9. Search session history one term at a time — the `history` tool matches literal substrings with no boolean operators, so a multi-term query searches for that exact string; single-term queries are the discipline whenever the intent is alternatives. (S-008)
10. Claim nothing stranded on SHA-membership alone — rebase/cherry-pick duplicates make unmerged-SHA counts report false strands; diff branch content against the target before claiming work is stranded or merging "to be safe". (S-009)
11. Treat tracked-item state as racy at commit time — re-read the item immediately before committing and word commit messages only around mutations observed to succeed; a message claiming a close another session performed is amended, not left on record. (S-010)

## Non-Goals

- Editing app-managed files (`repoprompt_managed: true` or harness-injected skill entries) — the Externally Managed Files global rule governs; this skill re-homes lessons into user-owned files, never patches managed ones.
- General file-safety or git-safety guidance — those live in the global rules.
- Comprehensive RPCE CLI or tool reference documentation — the app's own `--help` and tool docs own that; this skill carries only the CLI identity, positioning, and name-trap facts.

## Constraints

- Runtime-generic (MCP and CLI variants alike) and provenance-free: no workspace names, session IDs, or incident specifics in the skill text — generalized facts only.
- Five facts only; a new tool gotcha joins by the same standard that admitted these: verified across more than one incident before encoding (§4 admitted on the 2026-10-22 backlog investigation's wrong-name negative probe plus the 2026-12-14 absence incident; §3's collision additions admitted on the 2026-11-09 sweep's recurring multi-workspace collision class; §5 admitted on two independent probes in that sweep).

## Scenarios

- **S-001 — out-of-root plan routes through Bash.** Given a task needing files outside the loaded workspace roots (a `/tmp` one-off script, a sibling repo, a home-dir config), when the agent plans its file operations, then writes and reads for those paths go through Bash (heredoc / anchored python) from the start, verified by read-back — and no workspace-tool attempt precedes them.
- **S-002 — boundary error is not data loss.** Given an RPCE file-tool error naming a path outside the workspace roots, when the agent interprets it, then it treats the error as the root-scoping boundary (by design), not as a missing file — nothing is recreated that was never lost, and nothing is assumed written that never was.
- **S-003 — read-back is the state of record.** Given a completed multi-edit batch on a file, when further edits or conclusions build on it, then the agent first re-reads the changed regions (the whole file when small) and runs the cheapest syntax check (`node --check`, `py_compile`, …) — the read-back, not the success message, is authoritative.
- **S-004 — partial outcomes repaired from observed state.** Given a read-back that contradicts the edit result (duplicate definition, partial write, premature reference), when repairing, then repairs target the observed file state and the change's full verification suite re-runs afterward.
- **S-005 — shared-checkout commits come from a verified staged set.** Given a checkout another agent session may be using, when a commit is made, then the staged set was listed and confirmed immediately before, untracked files were staged explicitly rather than trusted to a pathspec, and any SHA cited in prose or comments was first observed in git output.
- **S-006 — CLI identity and absence discipline.** Given a task that must start or drive a RepoPrompt chat/window from outside a session (shell, script, scheduler), when the agent reaches for the CLI, then it uses `rpce-cli` (`chat "…" --new`, `-w <id>` binding, `--launch-app`, `workspace list`) rather than shelling out from inside an RPCE-driven session, where the MCP tools are used directly — and, given a failed lookup under one CLI name, it checks identifier variants and the machinery's own docstrings/config before concluding any CLI is absent.
- **S-007 — shared-checkout writes re-verify state, concurrent work isolates.** Given a checkout another agent session may be using, when any write is about to happen, then branch and HEAD were re-verified immediately before it; sessions expecting to touch one repo concurrently take separate worktrees instead of sharing the checkout; and, before diagnosing an allegedly active issue, its latest comments and the repo's recent `git log` were read first — another session may already have fixed or superseded it.
- **S-008 — history searches are single-term.** Given a search over past session transcripts with the `history` tool, when the query is composed, then it is one literal term — boolean or multi-term expressions are never used, and a multi-term query's results are never trusted (a false negative when the literal string is absent, a false positive when it appears verbatim).
- **S-009 — strand claims verify by content diff.** Given a branch whose unmerged-SHA count suggests unlanded work, when claiming anything is stranded or merging to rescue it, then the branch's content was diffed against the target branch first — byte-identical content means it already landed and the merge is only noise.
- **S-010 — ledger-state races verified at commit time.** Given a tracked item another session may also touch, when committing work that includes a status change for it, then the item was re-read immediately before the commit and the message claims only mutations observed to succeed — a raced no-op close is amended out, not left on record.

## Proposed Surface

- Skill description triggers (out-of-root tool failure or plan; chained edits over freshly edited files; writes, commits, or issue diagnosis in a checkout another session may share; shell/scheduled RepoPrompt chat control; CLI-existence questions; single-term session-history search).
- Five operational rules in `SKILL.md`: §1 root-scoped file tools → Bash; §2 read-back + syntax check before building on a batch edit; §3 verified staged set before every shared-checkout commit, plus branch/HEAD re-verification before any write, per-session worktrees for concurrent sessions, issue-context (latest comments + `git log`) before diagnosing, strand claims verified by content diff, and ledger-race message discipline at commit time; §4 the CE CLI is `rpce-cli` — its spawn/bind surface (`chat "…" --new`, `-w <id>`, `--launch-app`, `workspace list`), positioning vs MCP tools, and the name-variant check before any absence claim; §5 history search is single-term — literal substring matching with no boolean operators.
