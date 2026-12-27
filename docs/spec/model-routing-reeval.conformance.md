---
title: Model Routing Re-Evaluation Run — Conformance
issue: 36
spec: model-routing-reeval.md
audited: 2026-12-27
---

# Model Routing Re-Evaluation Run — Conformance Matrix

Implementation audited: the rpw-36 re-evaluation run on branch `backlog/36-model-routing-reeval`. **Contract identity:** spec `docs/spec/model-routing-reeval.md` blob `5eb31fc56a1fcb9e2b75433a16a0cf619896030c` @ contract commit `c5bc2cd2e4a0ade37a235a8f470736e720c51a91` (blob re-verified immediately before the status transition); plan blob `6055afc0902d78fe76d55446ced6acadd4396ac3`; implementation base `c5bc2cd`; audited revision = branch HEAD through the T5 remediation commit `2e49f5b` (task commits: T1 `e3f45d0` · T2 `f062550` · T3 `1079a91` · T4 `9072a51` · T5 `2e49f5b`); audit date 2026-12-27. Evidence = file/section citations, the run's dispatch receipts, and the recorded walkthrough outcomes (`docs/progress/model-routing-reeval-loop.md`).

## Scenarios

| Scenario | Reconciliation | Status | Evidence |
|---|---|---|---|
| S-001 | Candidate inventory defined; exclusions recorded | Conformed | `references/evaluation-log.md` "Candidate inventory": 11 base pairings — every role's incumbents (both Escalation alternatives and the effort range preserved), the triggering release (Sonnet 5.6), the unresolved-observation model (GLM 5.4) — plus 1 fresh challenger (Claude Opus 5.6 for Escalation, inclusion reason recorded) and 2 pair-completion rows (`-3` item 16, origin "constrained-pair completion"; effective count 13). Zero invariant exclusions, recorded as such; no candidate silently dropped |
| S-002 | Complete, dated, uniquely anchored record at the pinned home | Conformed | `## Evaluation 2026-12-27` (first section, grep-verified unique) + append-only corrections sections `-2`/`-3` exercising the same-day ordinal convention: per role × candidate — input/output/cached-input pricing with currency, per-MTok units, tier/band, and sources fetched this run (S1–S7); latency signals with provenance labels; capability verdicts against role demands; every unverifiable value labeled (Reddit threads never cited; search-summary figures caveated; instruction adherence explicitly unverified, `-2` item 7); the committed base section is byte-identical to the T3 evidence commit |
| S-003 | Adverse latency signals explicitly dispositioned | Conformed | Record "Role verdicts" + `-2` items: GLM operator-reported regression — outweighed, with partial published corroboration (TTFT ≈2× slower S18/S19; marathon loops provider-admitted S7/S15) and the conflicting throughput readings recorded (S18 vs S19); Sonnet's speed advantage — outweighed in the R&R rationale; Fable Max-effort cost — reclassified economic, not latency (`-2` item 9); Astra latency — unverified, dispositioned non-decisive (`-2` item 8); Sol latency — unverified, named |
| S-004 | A replace verdict rewrites the row and cites the record | Conformed (conditional branch — no replace fired this run) | All three verdicts are retain (record); the mechanism exists (procedure step 9 + standing S-013) and walkthrough W2 validates the branch against the staged text |
| S-005 | A retain verdict is evidence-backed and distinguishable from unexamined | Conformed | All three rows retained with rationales citing the committed record (SKILL.md Why cells link `#evaluation-2026-12-27` + the corrections sections); the justifying comparisons are recorded per role; the as-of date bumped to 2026-12-27 with all verdicts conclusive — including the re-derived re-checks after the review cycle (`-2` item 13, `-3` item 17) |
| S-006 | An inconclusive verdict is honest about missing evidence | Conformed (conditional branch — no inconclusive fired this run) | All three roles conclusive; the mechanism exists (procedure step 8's conditional-advance rule — an inconclusive role leaves its row byte-identical, preserves the date, reports the gap — plus standing S-015) and walkthroughs W3/W4 validate it; the all-conclusive condition correctly produced a date advance |
| S-007 | Verification by actual dispatch with recorded outcomes; settings acceptance insufficient | Conformed | Record "Dispatch verification" receipts 1–6: resolved — `codex_custom_gpt-6.2-sol-high` (readiness lane 1), the `claude_code__opus:medium` alias (4 attributable lane completions, lanes self-reporting claude-opus-5-6), `codex_custom_gpt-6.3-astra-medium` (×3), `codex_custom_gpt-6.3-astra-low`; **confirmed rejection** — `claude_code__claude-opus-5-6:medium` ("Model preset … was not found", verbatim error, attributable to the exact id); **verification unavailable** — `claude_code__claude-fable-5-2:high` (provider usage-credits error on an issued attempt, healthy lanes preserved, never counted as rejection or resolution). Settings-write acceptance and options visibility were never used as verification; every preferred selection (alternatives and both retained-range effort variants included) carries an issued attempt |
| S-008 | Preferred selection vs executable wiring distinguished on a gap | Conformed | The row names the preferred selection (Claude Opus 5.6 @ medium); both governed keys are explicit keeps (observed value == desired executable value); the alias is recorded as verified interim wiring with its rolling-resolution limitation; the swap-forward condition (stable id served **and** resolved through actual dispatch) is recorded in the record's RPCE dispositions and the skill's wiring paragraph; the no-resolvable-interim branch (no wiring change proposed) is procedure step 10 + walkthrough W8; the verification-unavailable case is disclosed (skill row + record receipt 6) |
| S-009 | Backend role-label defaults re-verified live, unconditionally | Conformed | `agent_manage` → `list_agents` (`roles_only=true`, 2026-12-27): all four labels — `explore`/`design` (CC Zai glm-5.3-flash, cheap tier) and `engineer`/`pair` (CC Zai glm-5.3[1m], full tier) — all on the GLM family, the roster-reminder hook's unmonitored blind spot. Keep dispositions with reasons; the engineer/pair correction prerequisite recorded (glm-5.4 bridge servability unverified + adverse latency signals) — surfaced propose-only, never re-pointed; re-read before publication (unchanged) |
| S-010 | Both governed settings keys receive complete explicit dispositions | Conformed | `models.planning_model` = `codex_custom_gpt-6.2-sol-high` → **keep** (mirrors the retained C&D pick; member dispatch-resolved). `models.additional_oracle_models` = `[claude_code__opus:medium, codex_custom_gpt-6.3-astra-medium]` → **keep** (both members resolved this run; identical-value rule applied rather than an identical write; the masked-summary read path recorded with the authorized roster read that obtained the complete ordered value). Propose-only — no `app_settings` write anywhere in the run's record |
| S-011 | Standing spec + matrix gain the persistent deltas in the same change-set | Conformed | T4 commit `9072a51` landed SKILL.md + `docs/spec/model-routing.md` + `docs/spec/model-routing.conformance.md` atomically: ten fresh sequential IDs S-010–S-019 (verified free at T1), existing headings untouched (heading-list comparison: twenty headings, ten originals verbatim); the matrix gained the dated delta audit + the explicit 20-heading coverage proof. T5 (`2e49f5b`) refined the same set with supersession rows, the restored conditional-date rule, and the append-only record corrections |

## Goals

| Goal | Status | Evidence |
|---|---|---|
| 1 — One dated evidence record per run at the skill-pinned home, covering every consultation role with per-candidate pricing, latency, capability | Conformed | `references/evaluation-log.md` (pinned home named in the skill's procedure step 8); three roles × all candidates, all nine record blocks |
| 2 — Every verdict recorded and citing evidence; adverse latency signals dispositioned | Conformed | Retain ×3 with citations; every adverse signal dispositioned (S-003 row) |
| 3 — Recommendations dispatch-verified; preferred distinguished from executable; swap-forward conditions recorded | Conformed | Receipts 1–6; keeps with interim-wiring rationale; swap-forward condition in the record and the skill |
| 4 — Backend defaults and RPCE `models.*` each receive unconditional explicit propose-only dispositions | Conformed | S-009 and S-010 rows; no writes anywhere |
| 5 — Standing spec and matrix gain the persistent deltas as fresh-ID additions in the same change-set | Conformed | S-011 row (T4 atomic commit; T5 refinements) |

## Constraints

| Constraint | Status | Evidence |
|---|---|---|
| Neutrality — no presupposed winner | Conformed | Verdicts derived from recorded evidence plus the invariants; the independent review cycle forced three rationale corrections (the categorical claim, the seat-occupancy argument, the pair completion) and the verdicts were re-derived from the same evidence — the corrections are themselves the neutrality proof (`-2` items 1–4, 13; `-3` items 14, 16, 17) |
| Fresh citation rule | Conformed | Every quoted price fetched this run (S1–S7, 2026-12-27); the one unverified URL normalization (S13) was caught by review, re-fetched (loaded, numbers quoted), and corrected (`-2` item 10); remembered prices never quoted |
| Dispatch resolution (not settings acceptance) | Conformed | Receipts 1–6; the stable 5.6 id confirmed rejected at dispatch; options-list visibility treated as a retry signal, never verification |
| Record home — append-only, uniquely anchored | Conformed | Three sections (base, `-2`, `-3`); the committed base section byte-identical through the whole cycle; corrections live only in superseding sections |
| Standing invariants decide | Conformed | Cache-first for C&D; the cross-family rule applied as a constrained pair (completed per `-3` item 16); strongest-raw for Escalation with the rationale re-grounded on the invariant (`-2` item 3) |

## Proposed Surface

| Element | Status | Evidence |
|---|---|---|
| Evidence record — run identity / candidate inventory / sources / role × candidate rows / verification status / per-role verdicts / roster verification / backend tier observations / RPCE proposals | Conformed | All nine blocks present in the record; per-value currency/units/tier/source; provenance labels throughout |
| Routing table extension — rationale cites the evidence section; preferred selection named in the row; no new columns | Conformed | Three Why cells cite `#evaluation-2026-12-27` and the corrections sections; columns unchanged |
| models.* proposal list — per key, complete exact value or explicit keep; propose-only | Conformed | Both keys keep with reasons, order and effort qualifiers preserved, surfaced to the operator in the run report |
| Buy/reuse-first vacuity | Conformed (vacuous) | No measurement or scraping tooling built; evidence gathering used existing fetch/search/browser tools and real dispatches riding consultations; the change-set is guidance text, a committed markdown log, and spec/matrix rows |

## Non-goals honored

No re-speccing of the standing trigger classes or routing discipline (the standing-spec amendments are the S-011-sanctioned persistent deltas); no winner decided by the spec; no benchmark/scraper/hook tooling (hooks, workflows, installer diff-verified untouched across the whole range); no model-roster-reminder family extension (compensated by the unconditional live inventory per S-009); no backfill (the log's first section is this run — the 2026-12-21 re-evaluation has none).

## Coverage proof

```yaml
audited:
  - S-001 candidate inventory
  - S-002 complete dated anchored record
  - S-003 adverse latency dispositions
  - S-004 replace verdict (branch)
  - S-005 retain verdict evidence-backed
  - S-006 inconclusive verdict (branch)
  - S-007 dispatch-resolution verification
  - S-008 preferred vs executable wiring
  - S-009 backend live inventory
  - S-010 governed settings dispositions
  - S-011 standing spec + matrix same-change-set
  - Goals 1–5
  - Constraints: Neutrality; Fresh citation; Dispatch resolution; Record home; Standing invariants
  - Surface: evidence record fields; routing-table extension; models.* proposal list; buy/reuse-first vacuity
  - Non-goal boundaries
unreconciled: []
```

Every scenario, Goal, constraint, and Proposed Surface element was checked. The honestly recorded verification-unavailable outcome (Fable @ high, provider usage credits) satisfies S-007's procedure without claiming that id resolved; the conditional branches (S-004, S-006) carry mechanism evidence plus controlled walkthroughs, clearly labeled. Documentation-drift audit: the seam inventory was re-run at T5 — the only operational carrier of the canonical block is SKILL.md itself; the hook's table-boundary heading, the workflows' role-only call sites, and the skills-index row are untouched, so no further doc edits are proposed. User-testing: n/a — a documentation/table change with no user-facing UI (assigned by the run brief).

Promotion gate: `unreconciled` is empty and every conditional acceptance is a defined outcome of the run contract itself, so the spec frontmatter and index row transition `draft → active` in this change-set.
