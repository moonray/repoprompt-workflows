# Plan: opencode-pi-rules-parity (rpw#25)

Base: `backlog/25-opencode-pi-rules-parity` @ c552eb3. Spec: `docs/spec/opencode-pi-rules-parity.md`.
Revised in-loop 2026-12-21 after oracle readiness verdict 1: pi native-discovery grounding (T2), seeded installer fixture (T4), pi wiring branch pinned to S-003 (T3).

## Tasks (ordered)

1. **Investigate opencode (read-only):** how opencode 2.x discovers instructions/rules — check `~/.config/opencode/opencode.jsonc` on this machine, the installed plugin package (`.opencode/plugins/repoprompt-hooks/`), opencode's documented config surface (official docs, cited — including the `instructions` array and any global AGENTS.md discovery), and whether any `~/.agents/rules/`-shared-home markdown loads into context. Prefer a live test (launch opencode headless with a marker rule file; observe whether the marker reaches the model context or a logs surface) if feasible within the sandbox; otherwise document from authoritative sources with citations. Record method + outcome verbatim.
2. **Investigate pi (read-only):** record BOTH halves: (a) repo wiring state — the AGENTS.md/keryx runtime-compatibility deferral note + a grep proving no pi wiring in install.sh; (b) pi's NATIVE instruction/rules discovery from authoritative pi documentation (cited) or a read-only probe — does pi itself load AGENTS.md-family or rules files from any shared home? Record the non-goal only if the native answer supports it; a workable native mechanism our shared homes don't reach feeds T3.
3. **Gap handling per S-003 (applies to opencode AND pi):** for a runtime whose evidence shows a workable rules mechanism that our shared homes do NOT already load — wire it in install.sh (idempotent merge, backup-first, --dry-run honored; follow the #23 Codex `generate_codex_rules` pattern) + a runtime-support note in `.agents/hooks/README.md`; for a runtime with no workable mechanism, or rules already loading, record the answer/no-gap note there instead.
4. **Verify:** if wiring shipped — record `scripts/install.sh --dry-run` output (proving it writes nothing); then install twice against a SEEDED temp-HOME fixture containing pre-existing runtime config and unrelated content: the first real run must preserve/merge without loss and leave a byte-exact backup; the second run must produce no duplicate entries and no drift (diff before/after). If no wiring shipped — README greps recorded; full findings in the progress doc.
5. **Conformance matrix** at closeout: `docs/spec/opencode-pi-rules-parity.conformance.md`.

## Risks / rollback

Investigation-only risk: stale documentation — mitigate by preferring live tests and citing sources with dates. Any wiring is branch-local, revert-per-concern. Scope boundary: the ROOT `README.md` "Runtime compatibility" Rules-row claims for opencode/pi sit outside this issue's authorized write surface — if findings contradict them, record the correction as a follow-up note in the findings record rather than editing that file.

First safe task: 1 (pure investigation).
