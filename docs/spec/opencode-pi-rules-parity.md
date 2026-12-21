# Spec: opencode/pi rules-loading parity (rpw#25)

## Context

#23 established installer parity for Codex (no rules-dir mechanism → installer generates `~/.codex/AGENTS.md` from the canonical rules). opencode and pi were never checked the same way: no observed gap, no session evidence either direction (issue #25, parked 2026-11-21). Known today: opencode 2.x loads the hooks PLUGIN (verified live 2026-11-03, AGENTS.md Runtime compatibility) — rules-content injection is a separate, unverified mechanism; pi is entirely unwired (planned `.ts` extension, not yet built — AGENTS.md).

## Mission

Each of opencode and pi carries a documented or live-tested answer for whether cross-repo markdown rules (`~/.agents/rules/` or any shared home) load into the runtime's context — and any real gap is either wired into `scripts/install.sh` with the usual guarantees or recorded as a non-goal with reason.

## Scenarios

### S-001 — opencode answer, evidenced
- **When** the findings are read
- **Then** opencode has an answer naming the method (live test on this machine, or authoritative documentation with cited source) and the observed outcome: rules load (mechanism + path named), or they do not (the gap named precisely)

### S-002 — pi answer, evidenced
- **When** the findings are read
- **Then** pi has an answer grounded in its current unwired state (expected: non-goal — nothing loads rules because nothing is wired; cite the documented deferral) unless investigation shows otherwise

### S-003 — gap handling matches the evidence
- **Given** a confirmed gap for a runtime that HAS a workable rules mechanism
- **When** the change is read
- **Then** `scripts/install.sh` wires it with the family guarantees (idempotent, backup-first, dry-run honored, no duplicate entries) and the README runtime-support section documents it
- And for a runtime with no workable mechanism (or not yet wired at all): a recorded non-goal with reason in the README runtime-support section
- And the outcome for each runtime matches its evidence (no wiring shipped where the answer was "loads already" or "no mechanism")

### S-004 — findings recorded and linked
- **When** the change is read
- **Then** a findings record (method, evidence, outcome per runtime) exists under `docs/progress/` and the issue-links convention is followed

## Proposed Surface

- `docs/progress/backlog-25-loop.md` — lane progress + findings record (S-004).
- `scripts/install.sh` — conditional wiring (only if S-003's evidence demands it).
- `.agents/hooks/README.md` runtime-support section — the per-runtime answers / non-goals (S-003).
- `docs/spec/opencode-pi-rules-parity.md` (this spec) and `docs/spec/opencode-pi-rules-parity.conformance.md` (closeout matrix).

## Non-goals

No new runtime integrations beyond rules parity (no hooks, skills, or workflow changes); no pi implementation (the `.ts` extension remains its own future work — this issue only records the answer).

## Open Questions

None — the investigation's two possible outcomes per runtime are both pinned by S-003.
