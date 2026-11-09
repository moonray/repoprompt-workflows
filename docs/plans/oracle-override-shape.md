# Plan — Oracle override shape (#19)

Derived from `docs/spec/oracle-override-shape.md` (blob recorded at contract commit). Implementation branch: `backlog/19-oracle-override-shape`. **Route note (Backlog-Overseer 2026-11-09):** branch-in-checkout, serialized single-flight — this repo's lanes cannot be worktree-bound from the primary-root session (RPCE limitation, 10-22 authoritative).

## Ordered tasks

- **T1 (first-safe) — remaining probe matrix rows (S-001).** On fresh single-lane consultations, probe `model="codex_custom_gpt-6.1-sol-high"` (provider-qualified compound form mirroring `models.planning_model`). If it fails, probe one raw value read from `app_settings get models.additional_oracle_models` (the settings-mirrored form). Each probe: one-word reply task, record exact id + verbatim outcome. Ceiling: 4 new probe calls total. Two rows are pre-recorded by the orchestrator (2026-11-09): bare `claude-opus-5-5` → `Oracle lane 1 uses unavailable model 'Claude Opus 5.5'`; bare `gpt-6.1-sol-high` → same rejection shape. Write the full results table into the loop progress doc as you go.
- **T2 — skill guidance edit (S-002).** In `.agents/skills/model-routing/SKILL.md`: rewrite the RPCE-wiring sentence (currently "…`ask_oracle`'s model override takes the specific model id", ~L39) to name the evidence-backed working shape with a live-verified example — or, if no shape is reachable, declare direct overrides currently unsupported, name the no-override group consult as the workaround, and record the app-side defect in the same edit. Keep the lane-economy rule consistent with the outcome (never advise a disproven form).
- **T3 — roster reconciliation (S-003).** Read live `app_settings` `models.*` (get group models). Compare `models.planning_model` ↔ Context & Discovery row, `models.additional_oracle_models` ↔ Review & Escalation rows of the Recommended RepoPrompt Architecture block. Drift → rewrite table + bump as-of date + update quoting artifacts in the same change (per skill re-evaluation discipline). No drift → record compared values as evidence in the progress doc. Propose-only: never call `app_settings set`.
- **T4 — verification + closeout (S-004).** Grep oracles: (a) the new override-shape sentence in SKILL.md (stable anchor phrase, record the exact grep + output); (b) `grep -n "takes the specific model id" SKILL.md` returns nothing (old underspecified sentence gone). Write `docs/spec/oracle-override-shape.conformance.md` (S-001–S-004 with evidence). Update the spec index row status if warranted. Commit. Report closeout evidence: probe table, grep outputs, conformance matrix path, skill diff summary.

## Scenario → task traceability

| Scenario | Task(s) | Verification layer |
|---|---|---|
| S-001 probe matrix | T1 | live probe outcomes, verbatim, in progress doc |
| S-002 documented shape | T2 | grep anchor (T4a) + diff read |
| S-003 roster reconciliation | T3 | compared-values evidence or same-change table rewrite |
| S-004 grep oracle | T4 | recorded grep output |

## Risks / rollback

- Probe calls spend real (tiny) oracle consults — bounded at 4; two already spent by the orchestrator count as matrix rows, not new budget.
- App-side behavior may change under us (a restart fixes id resolution mid-loop): outcomes are dated and verbatim; re-run the matrix before contradicting a recorded row.
- Doc-only change → rollback = revert the implementation commit. No code paths touched.
- If a repo-side script/hook cause is discovered (not app-side), STOP at the spec's Constraints boundary and return a blocked report for plan amendment.

## Toolchain

- `ask_oracle` (probe matrix, ≤4 calls), `app_settings get` (read-only), `grep`/`sed -n` oracles, git commit on the branch. No build, no test suite (doc-only); test-quality N/A by design.
