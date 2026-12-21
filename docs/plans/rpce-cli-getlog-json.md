# Plan: rpce-cli-getlog-json (rpw#28)

Base: `backlog/28-rpce-cli-getlog-json` @ c552eb3. Spec: `docs/spec/rpce-cli-getlog-json.md`.

## Tasks (ordered)

1. **Read** `.agents/skills/rpce-tool-gotchas/SKILL.md` end-to-end; choose the entry's placement in the existing structure (the skill already carries CE-CLI material — `rpce-cli` chat/window binding/`workspace list`).
2. **Write** the gotcha entry per S-001 (a–d), quoting the error text verbatim, citing observation dates (2026-12-15 original; 2026-12-21 orchestrator re-confirmation) and issue #28. Do not touch frontmatter.
3. **Verify**: `grep -n "get_log" .agents/skills/rpce-tool-gotchas/SKILL.md` → hits the new entry; `git diff` shows exactly one hunk in one file with no frontmatter change; full end-to-end read of the changed section; record outputs in the progress doc.

## Risks / rollback

Doc-only, single commit on the issue branch; revert if placement/wording rejected. (Optionally the lane may re-run the read-only repro `rpce-cli call agent_manage get_log '{…}'` — already re-confirmed 2026-12-21 by the orchestrator; never required.)

First safe task: 1 (pure read).
