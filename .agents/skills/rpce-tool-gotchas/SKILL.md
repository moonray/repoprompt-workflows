---
name: rpce-tool-gotchas
description: RepoPrompt CE workspace-tool boundaries that agents keep re-learning by failure. Use when an RPCE file/edit tool (apply_edits, file_actions, read_file, MCP file writes) fails or cannot see a path outside the loaded workspace roots — /tmp one-off scripts, a sibling repo, ~/ dotfiles — those tools are root-scoped by design, so route out-of-root reads/writes through Bash (heredoc/python) from the start. Also use when stacking more edits onto files just changed by a batch of edits, especially multi-file refactors — re-read the edited file and syntax-check it (node --check, py_compile, …) before building on the result — batch edits can land partially or contradict the editor's expectation (duplicates surviving a "successful" edit, partial writes under file locks), and the next edit compounds the defect. Also use when writing to, committing in, or diagnosing an issue against a checkout another agent session may share — re-verify branch/HEAD before any write, read the issue's latest comments and git log before diagnosing, and verify the staged set before committing — concurrent sessions stage silently and switch branches mid-flight, and pathspec commits cannot carry untracked files. Also use when a task needs to start or drive a RepoPrompt chat/window from the shell or a scheduler — the CE CLI is `rpce-cli` (`chat "…" --new`, `-w <id>` window/tab binding, `--launch-app`, `workspace list`), not the dead name `rp-cli` — and whenever about to conclude no RepoPrompt CLI exists — check name variants first. Also use when searching past-session history with the history tool — its query is literal substring matching with no boolean operators, so a multi-term query searches for that exact string; use single terms. Trigger proactively for out-of-root file plans, chained edits over fresh files, shared-checkout commits, shell/scheduled RepoPrompt chat control, and CLI-existence questions, not only after errors.
---

# RPCE tool gotchas

Five verified facts about RepoPrompt CE's workspace tools and CLI, each costing real rework before it was encoded here (provenance: cross-workspace session mining, 2026-10 for §1–§2; single-session mining 2026-10-11 with three incidents for §3; the 2026-12-14 wrong-name absence incident for §4; the 2026-11-09 cross-workspace sweep for §3's collision additions and §5 — general facts, no single repo).

## 1. Workspace file tools are root-scoped

`apply_edits`, `file_actions`, and the MCP read/write tools operate ONLY on paths inside the loaded workspace root(s). A path outside them — `/tmp` throwaway scripts, a sibling repository, `~/.config` — either fails outright ("file does not exist") or, worse, strands work when a create is assumed to have happened but silently didn't.

**Do:** when a task needs files outside loaded roots (one-off evaluator scripts, cross-repo ledger edits, scratch dumps), write them via Bash from the start — heredoc into a file, or `python3 - <<'EOF'` for anchored edits — and verify by reading back. Don't first try the workspace tool and discover the boundary by failure: the failure reads as "file does not exist" and invites recreating content that was never lost, or losing content that was never written.

## 2. Batch edits can land partially — verify before building on them

A multi-edit batch (especially across several files in a refactor) can report success while the file state contradicts the editor's expectation: a duplicate definition survives, a reference precedes its definition, a partial write lands under a file lock. Stacking the next edit onto that assumed state compounds one defect into several, each needing separate repair.

**Do:** after each file's edit batch — before editing the next file or reasoning about the result — re-read the changed regions (the whole file when small) and run the cheapest syntax check (`node --check`, `python -m py_compile`, `ruby -c`, …). Treat the read-back, not the edit tool's success message, as the state of record. One read per file costs seconds; repairing three stacked defects costs a full verification re-run. When a read-back does contradict the batch result, repair against the observed file state and re-run the change's full validation suite — the re-run is the required recovery step, not a priced option.

## 3. Concurrent sessions share the checkout — commit only a verified staged set

RepoPrompt CE can run several agent sessions against one repository checkout. Another session's staging (`git mv`, `git add`) lands in the shared index silently: a plain `git commit` sweeps whatever is staged into yours (observed: unrelated renames riding along), while `git commit <pathspec>` cannot carry untracked files at all — it aborts, or worse, omits them while the tracked paths commit.

**Do:** immediately before every commit in a checkout you may share, run `git diff --cached --stat` and commit only the confirmed staged set — `git add` the exact paths, re-check the staged list, commit plain. Use pathspec commits only for tracked files. And cite a SHA only after seeing it in git output: a comment referencing a commit that should exist is a claim, not an observation. Likewise, a branch's unmerged-SHA count is not evidence of unlanded work: rebase/cherry-pick duplicates make SHA-membership checks report false strands — diff the branch's content against the target branch before claiming anything is stranded or merging "to be safe" (byte-identical content means it already landed; the merge is only noise).

**Do:** re-verify branch and HEAD immediately before any write (`git branch --show-current`, `git log --oneline -1`) — a parallel session can switch branches or commit mid-flight, and a write made on a stale assumption lands on the wrong branch or atop work you never saw. Sessions that will touch one repo concurrently should each take their own worktree instead of sharing the checkout — that removes the shared-index and branch-state collisions above, while shared issue and ledger state still needs the re-verification discipline here and below. And before diagnosing an allegedly active issue, read its latest comments and the repo's recent `git log` first — another session may already have fixed or superseded it, and a stale-issue chase duplicates dead paths.

One level up, ledger state races the same way: another session can resolve the very item you are editing mid-run — your status edit no-ops while your work commit still lands. Re-read the item immediately before committing, and word commit messages only around mutations you observed succeed; if a race slipped through and a message claims a close another session performed, amend it rather than letting the record stay wrong.

## 4. The CE CLI is `rpce-cli` — stale copies still teach the dead name `rp-cli`

RepoPrompt CE ships a first-class CLI: `rpce-cli` (typically `/usr/local/bin/rpce-cli`). It runs the same MCP tools from the shell — `rpce-cli -e '<command>'`, chained with `&&` — and is how anything OUTSIDE a session drives RPCE: shell one-offs, scripts, and scheduled (launchd/cron) jobs. Inside an RPCE-driven session, use the MCP tools directly; the CLI adds nothing there.

**Surface:** `rpce-cli --launch-app` starts the app; `rpce-cli -e 'windows'` lists windows/tabs with IDs; `-w <id>` binds a window's active tab, `-w <id> -t <tab>` targets one; `rpce-cli -e 'chat "<prompt>" --new'` spawns a fresh chat (`plan`/`review` aliases set the mode, `--chat-id <id>` continues one); `workspace list [--include-hidden]`, `workspace switch <name> --new-window`, and `tabs create "<name>"` manage workspaces/tabs. `rpce-cli --help` maps the rest, including `agent_run` start/wait/steer for session control.

**The trap:** an agent searched for `rp-cli` — a dead name still taught by stale managed copies (`repoprompt_managed` v6 leftovers in `~/.claude/commands/rp-*-cli.md`, predating the v63 regeneration that lives in `~/.agents/skills/`) — found nothing, and asserted "no spawn-capable CLI exists" while `rpce-cli` was in daily scheduled use.

**Do:** before claiming any tool is missing, try identifier variants (`rpce-cli`, `rp-cli`), `command -v` each, and grep the machinery's own docstrings/config for the real name (scheduled scripts' headers, app bundles). A single failed lookup never proves absence — and managed skill/command copies can lag many versions behind the installed truth, so trust the binary on PATH over a skill's naming.

**The `get_log` trap:** `rpce-cli call agent_manage get_log '<json>'` — the op passed as a bare word before the payload — is rejected before routing: `Error: Invalid JSON: The data couldn’t be read because it isn’t in the correct format.. Tip: for multiline payloads, pass @/path/to/file.json or @-.` and the suggested `@file` multiline escape does not bypass the rejection (observed 2026-12-15 in inline, `@file`, and post-`bind_context` chained forms, issue #28). The trap is the invocation shape, not the tool: `rpce-cli call agent_manage '{"op":"get_log",…}'` — op inside the JSON, no bare word — parses and routes, exactly like the `agent_run` control `call agent_run '{"op":"poll",…}'` (both live-verified 2026-12-21: each reached the multi-window bind notice rather than a JSON rejection; issue #28).

**Do:** to read a session log from the CLI, use the documented alternative (issue #28): `rpce-cli call agent_run '{"op":"poll","session_id":"<session-id>"}'` — its snapshot carries the session's final Output text. For `agent_manage` ops generally, pass the op inside the JSON payload (`call agent_manage '{"op":"get_log","session_id":"…"}'` parses and routes), never as a bare word before the payload. In a multi-window setup, bind a tab context first (`bind_context`) — the prerequisite #28 recorded for `agent_run` routing.

## 5. History search is literal substring matching — compose no boolean queries

The RPCE `history` tool's `search` takes one literal, case-insensitive substring; boolean operators are not interpreted. A query like `lesson OR takeaway` searches for that exact string — in live verification it matched nothing but probe sessions whose own subtitles happened to contain it. Two independent mining probes hit this before it was named.

**Do:** search one term at a time — fan out separate single-term queries (`lesson`, then `takeaway`) when the intent is alternatives, and never trust a multi-term query's results (a false negative when the literal string is absent, a false positive when it appears verbatim).

## 6. Install agent tooling only from verified official sources

Lookalike agent-tooling repos exist in the wild: a 2026-12-12 harvest of shared GitHub links surfaced fake Claude Code repositories whose names and descriptions mirror the real ones. An agent (or operator) following a shared link to "the CLI" can land a lookalike without noticing.

**Do:** install or update agent tooling only from the vendor's documented official source (verified domain or the vendor's own docs), never from a link found in harvested content.
