# Plan: opencode-pi-rules-parity (rpw#25)

Base: `backlog/25-opencode-pi-rules-parity` @ c552eb3. Spec: `docs/spec/opencode-pi-rules-parity.md`.

## Tasks (ordered)

1. **Investigate opencode (read-only):** how opencode 2.x discovers instructions/rules — check `~/.config/opencode/opencode.jsonc` on this machine, the installed plugin package (`.opencode/plugins/repoprompt-hooks/`), opencode's documented config surface (official docs, cited), and whether any `~/.agents/rules/`-shared-home markdown loads into context. Prefer a live test (launch opencode headless with a marker rule file; observe whether the marker reaches the model context or a logs surface) if feasible within the sandbox; otherwise document from authoritative sources with citations. Record method + outcome verbatim.
2. **Investigate pi (read-only):** confirm the current unwired state (AGENTS.md runtime-compatibility note; absence of any pi wiring in install.sh); record the non-goal answer unless evidence contradicts.
3. **Gap handling per S-003:** if opencode has a workable rules mechanism and rules do NOT load — wire it in install.sh (idempotent merge, backup-first, --dry-run honored; follow the #23 Codex pattern) + README runtime-support row; else record the non-goal/no-gap answer in the README runtime-support section.
4. **Verify:** if wiring shipped — `scripts/install.sh --dry-run` output recorded; double-install into a clean fixture proves idempotency (temp HOME); if no wiring — README greps recorded; full findings in the progress doc.
5. **Conformance matrix** at closeout: `docs/spec/opencode-pi-rules-parity.conformance.md`.

## Risks / rollback

Investigation-only risk: stale documentation — mitigate by preferring live tests and citing sources with dates. Any wiring is branch-local, revert-per-concern.

First safe task: 1 (pure investigation).
