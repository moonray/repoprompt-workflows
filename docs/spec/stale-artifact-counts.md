---
title: Stale Artifact Counts in Maintained Docs
issue: 37
status: active
---

# Stale Artifact Counts in Maintained Docs

## Problem

The repo's maintained docs (the set defined in Constraints) state hand-written artifact counts that drifted past the artifacts on disk. The drift is structural: counts and inventory listings are written as prose at authoring time and never derived, so every newly shipped hook, command, workflow, or skill silently invalidates them (issue #37, repo inventory audit 2026-12-24). Verified at base d5ab7a3:

- `.agents/hooks/README.md` — the manual-install removal note says "delete those eleven symlinks" while the loop in the same block links 12 hook scripts; the file's "Two are reminders rather than hard gates" sentence no longer cleanly matches the 12-script table above it.
- `.agents/slash/README.md` — "This repo ships four commands: `/document`, `/rp-bash-roots`, `/commit`, and `/pre-mortem`"; five ship, and the commands table above the sentence also omits `/session-end`.
- `README.md` / `AGENTS.md` — "five workflows" in the intro, table heading, and layout rows while six ship; the root README's workflow table and post-install picker sentence omit `Backlog-Overseer` entirely. Both files also say "seventeen skills" while 18 skill directories ship, and both slash listings omit `/session-end`.
- `docs/README.md` — specs cover "the five workflows".

A reader trusting these docs gets a wrong map of the machinery — the omitted entries are exactly the newest pieces (`/session-end`, `Backlog-Overseer`). Re-stating today's numerals fixes the symptom and re-arms the trap; the drift pattern is the defect. The same omission pattern shows up one level down in the install docs: the root README's "What it links" list and org-repo section fail to account for installer behaviors the script performs (named in S-005's Given).

## Goals

1. The three named stale places — hooks README, slash README, and the "five workflows" claims in root `README.md`/`AGENTS.md` — are corrected or removed, with each adjacent enumeration completed to the on-disk inventory.
2. Every other hand-written artifact-inventory claim in the maintained docs is swept and fixed the same way (the verified residual claims are named in S-004's Given).
3. The install-behavior claims in the maintained docs are verified accurate and complete against a fresh read-through of `scripts/install.sh`, with mismatches corrected minimally in place.

## Non-Goals

- Dated records — `docs/spec/**`, `docs/plans/**`, `docs/progress/**`, handoff records — receive no retrospective correction, even where they carry their own stale counts (verified: `docs/spec/README.md`'s "5 workflows, 17 skills, and 7 hooks"). The change's own contract artifacts — its spec, conformance matrix, and spec-index row — are additions, not corrections, and are allowed.
- No code or tooling changes: `scripts/install.sh`, hooks, workflows, skills, and slash commands are not modified, and no count-derivation generator is built.
- No restructuring or rewrite of the docs beyond the minimal inventory/install-claim fixes; in particular no compat-matrix tier or support-level marking (issue #39's disjoint scope, same files).
- Non-count staleness found incidentally is out of scope (verified example: `docs/README.md`'s "All indexed specs are `implemented`" while the index carries a `draft`).
- Fixing defects the verification might reveal in the inventory or in `scripts/install.sh` itself (an artifact or behavior missing where a doc credibly says it should be): record and hand off — the inventory and the script are fixed input for this change.

## Constraints

- Definitions used by the scenarios: an **inventory claim** is a count, or a listing presented as the complete shipped set — it is accurate only if complete; illustrative subsets and examples are not inventory claims, and install lists presented as complete follow the same rule. The **maintained-doc set** is: `README.md`, `AGENTS.md` (`CLAUDE.md` is a symlink to it), `.agents/hooks/README.md`, `.agents/slash/README.md`, `.agents/workflows/README.md`, `.agents/skills/README.md`, `docs/README.md` — a closed list; stale claims noticed outside it are recorded in the work record, not fixed.
- Skill inventory (settles the "seventeen" claims): the shipped-skill inventory is 18 directories — 17 with contracts authored here plus `skill-creator`, a tracked symlink into the sparse upstream submodule (the hidden submodule backing directory is not a skill). An unqualified "seventeen skills" therefore misstates the inventory.
- Ratified decision (issue #37): when fixing a count, drop the numeral or derive it — prose that leans on an adjacent complete enumeration — rather than re-stating it; a numeral may be re-stated only where it is load-bearing (the sentence loses its meaning without the number) and no enumeration is adjacent. A re-stated numeral otherwise re-arms the drift trap.
- A concurrent sibling change (#39) marks compat-matrix tiers in the same files; this change's edits stay scoped to inventory and install-behavior claims — in the runtime-compatibility table, only factually wrong wiring claims change, and tier or support-level wording belongs to #39.
- Verified clean at spec time: the workflows and skills READMEs (complete tables, no stale numerals).

## Scenarios

### S-001: Hooks README matches the hook inventory
- **Given** `.agents/hooks/README.md` says "delete those eleven symlinks" in the manual-install removal note while the loop in the same block links 12 hook scripts, and its "Two are reminders rather than hard gates" sentence no longer matches the 12-script Scripts table above it
- **When** the change lands and the hooks README is read against the on-disk hook scripts
- **Then** the removal note derives from the manual block's own symlink enumeration — the stale "eleven" is dropped, not re-counted — and the reminders sentence is dropped or restated to match the Scripts table's kind column, naming scripts rather than counting them

### S-002: Slash README accounts for every command
- **Given** `.agents/slash/README.md` says "This repo ships four commands: `/document`, `/rp-bash-roots`, `/commit`, and `/pre-mortem`" over a commands table listing the same four, while `/session-end` also ships in `.agents/slash/`
- **When** the change lands and the slash README is read against `.agents/slash/`
- **Then** the commands table — presented as the complete set — lists every shipped command, `/session-end` included, and the ships-N sentence derives from that table or is dropped — the numeral is not re-counted beside it

### S-003: Workflow claims in root README and AGENTS.md cover all six workflows
- **Given** `README.md` and `AGENTS.md` say "five workflows" in the intro, the "The five workflows:" heading, and the layout rows while six ship, with `Backlog-Overseer` missing from the root README's workflow table and post-install picker sentence and from AGENTS.md's workflows line
- **When** the change lands and both files are read against `.agents/workflows/`
- **Then** every listing presented as the complete workflow set covers all six on-disk workflows (the root README's table gains a `Backlog-Overseer` row consistent with the workflows README's description of it; the picker sentence and AGENTS.md's line name all six), and each "five workflows" numeral — all adjacent to enumerations — is dropped or derived, not re-counted

### S-004: Remaining inventory claims swept
- **Given** the maintained-doc set beyond S-001–S-003's claims carries further hand-written inventory claims — "seventeen skills" in both root files, slash-command listings omitting `/session-end` in both root files, "the five workflows" in `docs/README.md` — and possibly claims not identified at spec time
- **When** every maintained doc is checked for inventory claims against the on-disk inventory
- **Then** no inventory claim outside S-001–S-003's scope contradicts the disk — each contradiction is corrected, derived from a completed enumeration, or dropped per the ratified rule, accurate claims and unrelated prose stay unchanged, and the change's conformance matrix lists every maintained doc checked with its outcome, including clean results

### S-005: Install docs verified against a fresh install.sh read-through
- **Given** the maintained docs' install/discovery sections make claims about what `scripts/install.sh` links, generates, and registers — and at spec time the root README's "What it links" list and org-repo section fail to account for behaviors the script performs: the `~/.config/opencode/AGENTS.md` and `~/.pi/agent/AGENTS.md` rules generations, the global Codex hooks layer (`~/.codex/hooks.json`), the opencode plugin registration (`~/.config/opencode/opencode.jsonc`), and the org-overlay workflows linked into the RPCE workflows directory
- **When** a fresh read-through of `scripts/install.sh` is performed and its actual behavior is compared claim-by-claim against those sections
- **Then** every install list presented as complete accounts for each behavior the script performs (the org-repo section names every org-repo source the installer consumes — rules overlay, style guide, and workflows — dropping its "Nothing else in the org repo is touched" framing), every remaining install-behavior claim matches the script's actual behavior, and the change's conformance matrix records the read-through's per-section outcome

### S-006: Dated records untouched
- **Given** dated records under `docs/spec/`, `docs/plans/`, and `docs/progress/` contain their own stale artifact counts (e.g. `docs/spec/README.md`'s "5 workflows, 17 skills, and 7 hooks")
- **When** the change lands
- **Then** no pre-existing dated record is edited — the only allowed touches outside the maintained-doc set are this change's own contract artifacts (the new spec file, its conformance matrix, and this spec's new row in the spec index)

## Proposed Surface

No tool or API surface; the change's entire surface is the maintained-doc set (Constraints) and the verified inventory its claims must match — the spec-time baseline, re-derived from disk 2026-12-24 at base d5ab7a3; the authority at implementation time is the on-disk inventory:

| Artifact class | Count | Members |
|---|---|---|
| Hook scripts (`.agents/hooks/*.py`) | 12 | chrome-gate, ci-push-gate, decision-filing, delegation-reminder, design-drift-reminder, doc-freshness-reminder, model-roster-reminder, oracle-review-reminder, spec-accuracy-reminder, spec-conformance-gate, spec-quality-reminder, test-quality-reminder |
| Slash commands (`.agents/slash/*.md`, excl. `README.md`) | 5 | commit, document, pre-mortem, rp-bash-roots, session-end |
| Workflows (`.agents/workflows/*.md`, excl. `README.md`) | 6 | Spec, Test, Loop, Deep-Review, Backlog, Backlog-Overseer |
| Skills (`.agents/skills/` directories) | 18 | 17 with contracts authored here (bot-wall, chat-mining, chrome, document, live-dryrun, maintainability-review, model-routing, review-depth, review-quality, rpce-tool-gotchas, spec-conformance, spec-plan-readiness, spec-quality, test-quality, track-work, triage-work, user-testing) plus `skill-creator`, a tracked symlink into the sparse upstream submodule |

Install-behavior claims (S-005's read-through scope): the install/discovery sections of the maintained docs — root `README.md`'s Install, org-repo, and runtime-compatibility content; `.agents/hooks/README.md`'s Install; `.agents/slash/README.md`'s Discovery and install; `.agents/skills/README.md`'s Discovery and install; `.agents/workflows/README.md`'s Install; `AGENTS.md`'s `scripts/install.sh` row.

## Open Questions

None.
