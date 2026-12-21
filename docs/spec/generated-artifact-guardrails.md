# Spec: generated-artifact guardrails (rpw#30)

## Context

Two gaps observed in a consumer workspace (2026-12-21; details stay consumer-side, lessons generic — issue #30): (1) a served client script shipped with a JS syntax error while every test was green — the page tests were source-pattern (string-presence) tests because no JS runtime ships with the stdlib test stack; pattern tests cannot catch syntax/reference errors in generated artifacts; (2) UI/behavior fixes landed without same-commit design-doc amendments — docs drifted until the operator noticed; the `document` skill's change-driven discipline is right but nothing fires at commit time.

## Mission

Generated executable/parsed artifacts get a parse/execute oracle in the test discipline, and design-bearing commits get a commit-time reminder to keep design/spec docs in sync — both runtime-agnostic, reminder-altitude, fails open.

## Scenarios

### S-001 — test-quality layer guidance mandates a parser oracle for generated artifacts
- **Given** `.agents/skills/test-quality/SKILL.md` and its spec `docs/spec/test-quality.md`
- **When** the layer-guidance material is read
- **Then** both carry the rule: **when the change generates or edits an executable/parsed artifact (JS, CSS, HTML, plist, config grammar), a faithful oracle includes the cheapest available parser for that artifact** — with the named examples (`node --check` for JS; brace-balance plus `var(--x)` defined-token checks for CSS; `plutil -lint` for plists)
- And the rule states: when no checker exists on the machine, the skip is allowed **only with a recorded reason** — the checker's absence must be a recorded decision, not an unexamined default
- And the skill's `Avoid` or layer material does not contradict the rule (pattern tests alone are named insufficient for generated executable artifacts)

### S-002 — design-bearing commit without a doc touch nudges once
- **Given** a repo whose root carries a design surface (`DESIGN.md` or a `docs/design/` directory)
- **And** a just-succeeded commit whose changed-file set intersects the design-bearing heuristic: a changed path outside `docs/` that either contains a `render|serve|page|component|ui` path segment (singular or plural) or has a web-artifact extension (`.html`, `.css`, `.js`)
- **And** the same commit touches none of the design/spec surfaces (`DESIGN.md`, `docs/design/**`, `docs/spec/**`)
- **When** the reminder hook fires on the commit-success event (detection per the oracle-review-reminder sibling's mechanism)
- **Then** exactly one nudge is emitted (`hookSpecificOutput.additionalContext`) directing a same-commit design/spec doc check (amend the doc or record why not), phrased as a reminder with a stated skip condition
- And the hook exits 0

### S-003 — quiet paths stay silent
- **Given** a commit that also touches a design/spec surface, **or** a repo without any design surface, **or** a doc-only commit (no design-bearing files), **or** a failed/non-commit tool event
- **When** the hook runs
- **Then** no nudge, exit 0 silent

### S-004 — detection and internal failures fail open
- **Given** a non-git cwd, an unreadable diff, or any internal error
- **When** the hook runs
- **Then** no output, exit 0 (never traps the session)

### S-005 — wiring is complete and idempotent
- **Given** the family wiring rule (install.sh `regs` entry AND README manual-block `settings.json` entry, README.md:95)
- **When** `scripts/install.sh` runs into a clean settings fixture twice
- **Then** the registration appears exactly once (idempotent merge); the README carries the Scripts-table row, the manual-block entry, and the skip-condition note; one nudge per event (no repeat nudges within one event)

## Proposed Surface

- `.agents/skills/test-quality/SKILL.md` — layer-guidance amendment (S-001).
- `docs/spec/test-quality.md` — the spec row reflecting the amendment (S-001; keep-specs-in-sync rule).
- `.agents/hooks/design-drift-reminder.py` (new) — PostToolUse reminder on commit-class success; fails open; heuristic per S-002; exact path patterns live in the plan.
- `.agents/hooks/design-drift-reminder.test.mjs` (new) — family test layer.
- `scripts/install.sh` — registration entry (net-new).
- `.agents/hooks/README.md` — Scripts row + manual-block entry + skip-condition note.
- `docs/spec/generated-artifact-guardrails.md` (this spec) and `docs/spec/generated-artifact-guardrails.conformance.md` (closeout matrix).

## Non-goals

No blocking gates (reminder-altitude only); no repo-specific doc mapping (the heuristic is path-generic; which doc corresponds stays a human judgment the nudge prompts); no new test framework mandates (cheapest-available-parser only); no retrospective audits.

## Open Questions

None — part 1 is fully specified by the issue's evidence; part 2's design is pinned at reminder altitude per the issue's own "heuristic + skippable" requirement.
