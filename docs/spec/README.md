# Spec Index

Canonical behavioral contracts. Each spec describes *what* and *why*; plans (derived separately) describe *how* and *when*.

| Spec | Issue | Status |
|------|-------|--------|
| [Track-Work Creation-Time Triage](track-work-triage.md) | [#4](https://github.com/moonray/repoprompt-workflows/issues/4) | active |
| [Ported-Matrix Provenance](port-matrix-provenance.md) | [#8](https://github.com/moonray/repoprompt-workflows/issues/8) | active (slice) |
| [Eval Harness Isolation](eval-harness-isolation.md) | [#17](https://github.com/moonray/repoprompt-workflows/issues/17) | active |
| [Oracle Override Shape](oracle-override-shape.md) | [#19](https://github.com/moonray/repoprompt-workflows/issues/19) | active |
| [Deep-Review Standard Preset](deep-review-standard-preset.md) | [#32](https://github.com/moonray/repoprompt-workflows/issues/32) | active |
| [rpce-cli get_log JSON Gotcha](rpce-cli-getlog-json.md) | [#28](https://github.com/moonray/repoprompt-workflows/issues/28) | active |
| [Decision-Filing Hook](decision-filing.md) | keryx [#49](https://github.com/keryxsolutions/keryxsolutions/issues/49) | active |
| [Generated-Artifact Guardrails](generated-artifact-guardrails.md) | [#30](https://github.com/moonray/repoprompt-workflows/issues/30) | active |
| [opencode/pi Rules Parity](opencode-pi-rules-parity.md) | [#25](https://github.com/moonray/repoprompt-workflows/issues/25) | active |
| [Runtime Support Tiers](runtime-support-tiers.md) | [#39](https://github.com/moonray/repoprompt-workflows/issues/39) | active |
| [Stale Artifact Counts in Maintained Docs](stale-artifact-counts.md) | [#37](https://github.com/moonray/repoprompt-workflows/issues/37) | active |
| [Codex Global Hooks Uninstall Safety](dryrun-uninstall-safety.md) | [#41](https://github.com/moonray/repoprompt-workflows/issues/41) | active |
| [Buy/Reuse-First Scan Gate](buy-reuse-first-scan-gate.md) | [#38](https://github.com/moonray/repoprompt-workflows/issues/38) | active |
| [Model Routing Re-Evaluation Run](model-routing-reeval.md) | [#36](https://github.com/moonray/repoprompt-workflows/issues/36) | active |
| [One Behavior, One Code Path](one-behavior-one-code-path.md) | [#34](https://github.com/moonray/repoprompt-workflows/issues/34) | active |
| [Continuation Is Not a Decision Request](continuation-not-a-decision.md) | [#33](https://github.com/moonray/repoprompt-workflows/issues/33) | active |
| [Spec Generation Workflow](spec.md) | none | implemented |
| [Test Generation Workflow](test.md) | none | implemented |
| [Loop Workflow](loop.md) | none | implemented |
| [Backlog Workflow](backlog.md) | none | implemented |
| [Backlog-Overseer Workflow](backlog-overseer.md) | none | implemented |
| [Deep Review Workflow](deep-review.md) | none | implemented |
| [Document Skill](document.md) | 3 | implemented |
| [Spec Quality Skill](spec-quality.md) | none | implemented |
| [Spec-Plan Readiness Skill](spec-plan-readiness.md) | none | implemented |
| [Test Quality Skill](test-quality.md) | none | implemented |
| [Spec Conformance Skill](spec-conformance.md) | none | implemented |
| [Review Quality Skill](review-quality.md) | none | implemented |
| [Review Depth Skill](review-depth.md) | none | implemented |
| [Maintainability Review Skill](maintainability-review.md) | none | implemented |
| [User Testing Skill](user-testing.md) | none | implemented |
| [Track Work Skill](track-work.md) | [#1](https://github.com/moonray/repoprompt-workflows/issues/1) | implemented |
| [Bot Wall Skill](bot-wall.md) | none | implemented |
| [RPCE Tool Gotchas Skill](rpce-tool-gotchas.md) | none | implemented |
| [Live Dry-Run Skill](live-dryrun.md) | none | implemented |
| [Chat-Mining Skill](chat-mining.md) | none | implemented |
| [Triage Work Skill](triage-work.md) | [11](https://github.com/moonray/repoprompt-workflows/issues/11) | implemented |
| [Chrome Skill](chrome.md) | [#5](https://github.com/moonray/repoprompt-workflows/issues/5) | implemented |
| [Model Routing Skill](model-routing.md) | 7 | implemented |
| [Test Quality Reminder Hook](test-quality-reminder.md) | none | implemented |
| [Spec Quality Reminder Hook](spec-quality-reminder.md) | none | implemented |
| [Spec Conformance Gate Hook](spec-conformance-gate.md) | none | implemented |
| [Delegation Reminder Hook](delegation-reminder.md) | none | implemented |
| [CI Push Gate Hook](ci-push-gate.md) | none | implemented |
| [Model Roster Reminder Hook](model-roster-reminder.md) | 10 | implemented |
| [Doc-Freshness Reminder Hook](doc-freshness-reminder.md) | 12 | implemented |
| [Oracle-Review Reminder Hook](oracle-review-reminder.md) | — | implemented |
| [Spec-Accuracy Reminder Hook](spec-accuracy-reminder.md) | 13 | implemented |
| [Session-End Command](session-end.md) | 15 | implemented |

## Conformance matrices

Each spec has a sibling `<spec>.conformance.md` — a section-by-section audit (Conformed / Diverged / Not-built, with coverage proof) produced by the `spec-conformance` skill, showing the spec matches its implementation. Every spec in the table above now has a sibling `<spec>.conformance.md` — all fully conformed (every section Conformed, with no Diverged or Not-built items), spanning the 6 workflows, 17 skills, and 10 hooks.

## Coverage policy

**Every workflow, skill, and hook in this repo has (or should have) a spec here**, plus a sibling conformance matrix. Specs describe *what* and *why* — they are the contract the `document` skill audits drift against, and the input `Test` / `Loop` consume.

Current coverage:

- **Workflows** — ✅ all 6 specced (`Spec`, `Test`, `Loop`, `Backlog`, `Backlog-Overseer`, `Deep Review`).
- **Skills** — ✅ all 17 specced (`document`, `spec-quality`, `spec-plan-readiness`, `test-quality`, `spec-conformance`, `review-quality`, `review-depth`, `maintainability-review`, `user-testing`, `track-work`, `bot-wall`, `rpce-tool-gotchas`, `live-dryrun`, `chat-mining`, `chrome`, `model-routing`, `triage-work`) plus `skill-creator` — upstream Anthropic skill carried as a sparse submodule; no local spec by design (its own docs are the spec).
- **Hooks** — ✅ all specced: `test-quality-reminder`, `spec-quality-reminder`, `spec-conformance-gate`, `delegation-reminder`, `model-roster-reminder`, `doc-freshness-reminder`, `spec-accuracy-reminder`, and `oracle-review-reminder` each with a matrix, plus `chrome-gate` under the [`chrome`](chrome.md) spec, `ci-push-gate` under its own spec, `design-drift-reminder` under the [`generated-artifact-guardrails`](generated-artifact-guardrails.md) spec (S-002), and `decision-filing` under its own spec.

Author missing specs with the `Spec` workflow, then add a row to the table above and a sibling `<spec>.conformance.md`.
