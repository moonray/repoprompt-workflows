# Spec: rpce-cli get_log JSON gotcha (rpw#28)

## Context

`rpce-cli call agent_manage get_log <payload>` rejects every JSON payload shape with `Error: Invalid JSON: The data couldn't be read because it isn't in the correct format.. Tip: for multiline payloads, pass @/path/to/file.json or @-.` — observed 2026-12-15 (inline, @file, and post-`bind_context` chained forms; issue #28) and **re-confirmed live 2026-12-21** by the orchestrator (inline form, `/usr/local/bin/rpce-cli`). The identical mechanism routes correctly for `agent_run` ops (`call agent_run {"op":"poll",...}` parses and routes once a tab context is bound). Practical impact: the documented read path for agent-session logs is unreachable from the CLI; agents burn probe cycles rediscovering this. The CLI binary is upstream (not fixable from this repo), so the acceptance path is the documented-alternative branch: record why the route is unreachable and name the supported alternative.

## Mission

`rpce-tool-gotchas` — the skill agents consult for exactly this class of failure — carries the gotcha, so a fresh agent probing "how do I read an agent session log from the CLI" finds the rejection and the working alternative without a probe cycle.

## Scenarios

### S-001 — the gotcha entry is complete
- **Given** `.agents/skills/rpce-tool-gotchas/SKILL.md`
- **When** its CE-CLI material is read
- **Then** it records all of: (a) `rpce-cli call agent_manage get_log` rejects JSON payloads **before routing** (error text quoted); (b) the suggested `@file` multiline escape does **not** bypass the rejection; (c) the identical call mechanism works for `agent_run` ops; (d) the supported alternative — `rpce-cli call agent_run {"op":"poll","session_id":…}` — whose snapshot carries the session's final Output text (and the multi-window `bind_context` prerequisite when applicable)

### S-002 — the entry is discoverable
- **When** the skill is searched for `get_log` or for reading a session log from the CLI
- **Then** the search surfaces the entry (grep over the skill file hits it)

## Proposed Surface

- `.agents/skills/rpce-tool-gotchas/SKILL.md` — one new gotcha entry placed in the appropriate existing section. The frontmatter `description` is **unchanged** (trigger stability). No other file changes.

## Open Questions

None.
