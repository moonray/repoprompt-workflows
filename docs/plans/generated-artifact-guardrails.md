# Plan: generated-artifact-guardrails (rpw#30)

Base: `backlog/30-generated-artifact-guardrails` @ c552eb3. Spec: `docs/spec/generated-artifact-guardrails.md`.

## Tasks (ordered)

1. **Study (read-only):** `.agents/skills/test-quality/SKILL.md` (layer-guidance placement) + `docs/spec/test-quality.md` (row style); `.agents/hooks/oracle-review-reminder.py` (commit-success detection mechanism — reuse its event/command classification verbatim); `.agents/hooks/doc-freshness-reminder.py` (nudge emission pattern); README wiring rule; `git log --oneline -3 -- .agents/skills/test-quality/SKILL.md` for the inline-sync check (no workflow inlines the layer list? verify — if a workflow inlines it, update that workflow too per the inline-sync contract).
2. **Part 1 amendment:** insert the generated-artifact oracle rule into test-quality's Layer selection (after the layer list, as a guidance clause) with the named checkers and the recorded-skip requirement; mirror the row in `docs/spec/test-quality.md`. Update any workflow that inlines the layer list (inline-sync contract).
3. **Part 2 hook (`design-drift-reminder.py`):** PostToolUse payload; commit-success detection per the oracle-review sibling (same command classification, failed-tool_response suppression); on detection, enumerate the commit's changed files (the sibling's mechanism — e.g. `git diff --name-only` against the pre-commit ref, bounded); design-bearing heuristic — path regex `[./](render|serve|page|component|ui)[s]?/` OR web-artifact extension (`.html|.css|.js`) with paths NOT starting `docs/`; design-surface presence check (`DESIGN.md` or `docs/design/` at repo root via `git rev-parse --show-toplevel`); doc-touch check (changed path matching `^DESIGN\.md$|^docs/(design|spec)/`); nudge text per S-002 with skip condition; one nudge per event; whole main fails open.
4. **Tests (`design-drift-reminder.test.mjs`):** S-002 (design-bearing commit, doc untouched, design surface present → one nudge, exact additionalContext contract); S-003 (doc-touched same commit / no design surface / doc-only / failed commit → silent); S-004 (non-git cwd, unreadable diff → silent exit 0); S-005 (real install into clean fixture ×2 → one entry). Fabricated payloads + temp repos with real `git init` commits; fake settings fixture under temp HOME; exact-outcome asserts; name the defect each test catches.
5. **Wire-up:** install.sh `regs` entry + README Scripts row + manual-block entry + skip note.
6. **Verify:** `node --test .agents/hooks/design-drift-reminder.test.mjs`; `node --test .agents/hooks/*.test.mjs` (full suite green); `scripts/install.sh --dry-run` smoke; grep the amended skill+spec rows; **test-quality skill invocation after the last test edit** (mandatory); record outputs verbatim.
7. **Conformance matrix** at closeout: `docs/spec/generated-artifact-guardrails.conformance.md` — every scenario and surface element mapped; audited set complete; unreconciled empty or waived with reason.

## Risks / rollback

False-positive nudges → conservative heuristic + skip condition in the nudge text; missed design-bearing changes → accepted (heuristic, reminder-altitude — the document skill remains the real gate); crashed hook → fails open. Branch-local; revert per concern.

First safe task: 1 (reads only).
