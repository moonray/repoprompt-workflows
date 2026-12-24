---
title: Runtime Support Tiers
issue: 39
status: active
---

# Runtime Support Tiers

## Problem

The README's Runtime compatibility table and the hooks README describe per-runtime wiring — Claude Code and Codex fully wired; opencode via a plugin package; pi via a generated `AGENTS.md`, hooks not yet supported — without stating which runtimes are guaranteed and which are kept working best-effort. A consumer cannot tell what is promised on each runtime, and a contributor cannot tell whether opencode/pi parity work is owed before a change lands. The missing policy also hides the decision's rationale (#39): uniform four-runtime hook parity multiplies every hook change across wirings that see near-zero use, while the real cross-runtime guarantee is the portability of skills and rules. Issue #39 records the owner-ratified decision (2026-12-24); this spec contracts its documentation.

## Goals

1. The existing compatibility matrix in the README designates each driven runtime's support tier: first-class for Claude Code and Codex, best-effort for opencode and pi.
2. The tier semantics are defined in the README's runtime-compatibility documentation: what first-class guarantees (including Codex's role), what best-effort does and does not owe, and that tiers are support expectations rather than removal.
3. The docs set installer expectations: installer behavior is unchanged — nothing is withheld or gated by support tier.
4. The hooks README notes opencode and pi as best-effort and states that hook changes are verified on Claude Code and Codex only.
5. The portable floor is stated: skills and rules remain runtime-agnostic markdown — the cross-runtime contract — with no backend-specific behavior.

## Non-Goals

- Changing the installer, hooks, the opencode plugin package, the generated per-runtime `AGENTS.md` files, or any script/code — the change set is documentation.
- New opencode or pi parity work, including the deferred pi hooks support.
- Removing or deprecating opencode/pi support or their existing shims.
- New release gates or CI for any runtime, first-class included.
- Creating a second compatibility matrix or tier table anywhere — the designation lands in the existing README table (the root `AGENTS.md` carries no matrix or runtime-support section and gets none).
- Correcting artifact counts (#37's concurrent scope) or per-runtime wiring details beyond the tier marking (out of scope; file separately if found).

## Constraints

- The decision is owner-ratified (issue #39, 2026-12-24) and is not open to re-litigation: Claude Code and Codex are first-class; opencode and pi are best-effort.
- Codex's first-class standing reflects its role in oracle/spec/planning/verification work, where the spec and review gates matter most.
- Spec-derived scoping (not verbatim #39 text): the tier policy covers the four driven runtimes; agy consumes only the portable skills surface and RPCE is the host that drives the backends, so neither is tiered.

## Scenarios

### S-001: Matrix designates each driven runtime's tier
- **Given** the README's Runtime compatibility table
- **When** a reader looks up the support tier of any driven runtime
- **Then** Claude Code and Codex are designated `first-class` and opencode and pi are designated `best-effort`, in that table

### S-002: First-class semantics defined
- **Given** the tier designations in the README
- **When** a reader asks what first-class commits to
- **Then** the README's runtime-compatibility documentation states that Claude Code and Codex are first-class — full hook wiring (gates and reminders) stays guaranteed and tested, meaning hook changes are verified on Claude Code and Codex before landing — notes that Codex's standing reflects its oracle/spec/planning/verification role, and does not contradict the per-runtime wiring facts documented in the hooks README

### S-003: Best-effort semantics defined
- **Given** the tier designations in the README
- **When** a reader asks what best-effort commits to
- **Then** the README's runtime-compatibility documentation states that the existing shims (the opencode plugin package and the generated pi `AGENTS.md`) stay shipped and are not knowingly broken, that no new parity work is owed, and that their state never blocks or gates a change or release — fixes there are best-effort, not owed work

### S-004: Tiers are expectations, not removal
- **Given** the tier designations in the README
- **When** a reader asks whether best-effort means a runtime is being dropped
- **Then** the README's runtime-compatibility documentation states that it does not: the tiers express differentiated support in a public repo where consumers install different subsets of the machinery, rather than uniform parity

### S-005: Portable floor stated
- **Given** the tier designations in the README
- **When** a reader asks whether skills and rules differ by runtime or tier
- **Then** the README's runtime-compatibility documentation states that they do not: skills and rules remain markdown and runtime-agnostic — the cross-runtime contract — with no backend-specific behavior, regardless of tier

### S-006: Installer expectations set
- **Given** the tier designations in the README
- **When** a reader asks whether the installer treats tiers differently
- **Then** the README's runtime-compatibility documentation states that installer behavior is unchanged — each runtime keeps receiving everything it receives today, and nothing is withheld or gated by support tier — and that the tiers set verification and support expectations only

### S-007: Hooks README notes best-effort runtimes
- **Given** `.agents/hooks/README.md`
- **When** a reader checks which runtimes hook changes are verified on
- **Then** it states that hook changes are verified on Claude Code and Codex only, and notes opencode and pi as best-effort without contradicting the per-runtime facts documented in that README — opencode's Stop equivalent cannot block, and pi hooks are not yet supported

### S-008: Untiered columns explained
- **Given** the README's runtime-compatibility documentation
- **When** a reader asks which runtimes the tier policy covers
- **Then** it states that the policy covers the four driven runtimes — agy consumes only the portable skills surface and RPCE is the host, not a driven runtime — so neither carries a tier

## Proposed Surface

Documentation artifacts only — no tool, API, or code surface changes.

| Artifact | Change |
|---|---|
| `README.md` (Runtime compatibility table, Reference section) | Per-runtime tier designation for the four driven runtimes, plus a tier-definitions block in the same section covering first-class and best-effort semantics (S-002, S-003), the not-removal framing (S-004), the portable floor (S-005), the installer-unchanged expectation (S-006), and the policy's runtime scope (S-008) |
| `.agents/hooks/README.md` | Note marking opencode and pi best-effort and stating the verified-on-Claude-Code-and-Codex-only policy, consistent with the per-runtime facts already documented there (S-007) |
| `docs/spec/runtime-support-tiers.md` and its index row in `docs/spec/README.md` | This contract |
| `docs/spec/runtime-support-tiers.conformance.md` | Closeout conformance matrix (per repo policy), produced when the implementation is audited |

## Open Questions

None.
