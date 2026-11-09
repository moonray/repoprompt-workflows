# Conformance — oracle-override-shape (#19)

- Spec: `docs/spec/oracle-override-shape.md` (blob `b921e830`) at contract commit `a8df5a5`
- Implementation: branch `backlog/19-oracle-override-shape` (implementation base `a8df5a5`; final commit recorded in the loop progress doc)
- Audited: 2026-11-09 (Loop lane rpw19, epoch E1) · Result: **passed** — no Diverged, no Not-built

| Section | Item | Status | Evidence |
|---|---|---|---|
| Constraints | ≤ 4 new probe calls, one-word tasks | Conformed | 2/4 spent (P1 `codex_custom_gpt-6.1-sol-high`, P2 `claude_code__claude-opus-5-5:medium`); P0a/P0b were orchestrator-budget pre-recordings, not lane budget. Progress doc § Probe matrix |
| Constraints | Every outcome verbatim + exact call shape | Conformed | Matrix rows P0a/P0b/P1/P2 carry exact ids and verbatim outcomes; call shape recorded once beneath the table (progress doc) |
| Constraints | Changes confined to `model-routing/SKILL.md` + `docs/` closeout artifacts | Conformed | `git diff --stat a8df5a5..HEAD` = SKILL.md (5 lines) + `docs/progress/backlog-19-loop.md` + this file; no other path touched |
| Constraints | Issue status/labels untouched | Conformed | No issue mutation performed or attempted (status_close is overseer-owned per brief) |
| Constraints | Grep-based verification; no test-suite changes | Conformed | T4a/T4b/T4c outputs recorded verbatim (progress doc § T4 grep oracles); zero test files touched |
| Constraints | STOP on repo-side script/hook cause | Not-triggered (conformed) | Cause established as app-side (override id-resolution path); no repo script/hook implicated — no stop condition arose |
| Non-Goals | No app-side code fix attempted | Conformed | Doc-only change; app-side behavior recorded, not patched |
| Non-Goals | No `app_settings` mutation | Conformed | Only `get`/`options` called (propose-only respected; no `set` at any point) |
| Non-Goals | No roster re-ranking | Conformed | Live roster matched the table exactly → no rewrite, no as-of bump (S-003 evidence) |
| Scenarios | S-001 Probe matrix executed and recorded | Conformed | 4-row matrix (exact id · verbatim outcome · reachability verdict per row) in progress doc § Probe matrix; budget respected |
| Scenarios | S-002 Supported override shape documented | Conformed | `SKILL.md:39` names the settings-shaped id form with two live-verified examples (P2 visibly swapped lane 1's primary); bare-id rejection documented verbatim; lane-economy rule and shape bullets no longer advise the disproven single-lane form (T4c); reachable-shape branch taken (unsupported-declaration branch not needed). Reviewed: R1 + R2 oracle reviews, approve (progress doc § Review ledger) |
| Scenarios | S-003 Canonical table reconciled against live settings | Conformed (no drift) | Compared-values table (3/3 matches) in progress doc § T3: `models.planning_model`=`codex_custom_gpt-6.1-sol-high` ↔ GPT-6.1 Sol/high; `additional_oracle_models[0]`=`claude_code__claude-opus-5-5:medium` ↔ Opus 5.5/medium; `[1]`=`codex_custom_gpt-6-astra-medium` ↔ Astra; Fable 5.1 alternative present in catalog. No rewrite/bump — no re-evaluation trigger fired |
| Scenarios | S-004 Grep oracle pins the documented shape | Conformed | (a) `grep -n "provider-qualified settings-shaped id" SKILL.md` → 1 hit `:39`, exit 0; (b) `grep -n "takes the specific model id" SKILL.md` → exit 1 (gone); (c) advice-form grep → only the benign conceptual "a true single lane" `:20`. Outputs recorded post-all-review-fixes |

## Coverage proof

- audited: Constraints (6 items), Non-Goals (3), Goals 1–4 (via S-001–S-004 + evidence above), Scenarios S-001, S-002, S-003, S-004, surface elements (probe matrix table, SKILL.md sentences, grep anchors, this matrix)
- unreconciled: [] (empty — nothing Diverged or Not-built to accept)

## Collateral note (not a divergence of this spec)

Stale quoting artifacts in OTHER issues' docs that still describe the disproven single-lane override mechanism — out of this issue's edit scope (spec Constraints), recorded as follow-ups 1–4 in the loop progress doc: `docs/spec/model-routing.md` S-002b, `docs/spec/model-routing.conformance.md` S-002b row, `.agents/workflows/Deep-Review.md:56`, `docs/spec/deep-review.md:180`.

## Verification caveats (honest record)

- N1 review fix (SKILL.md:36 rewording) is validated deterministically (greps, line count, anchors) but could not be oracle-revalidated: lineage ordinary-oracle budget exhausted at 2/2 verdicts. Fix text is the R2 reviewer's own suggested wording.
- Probe outcomes are dated 2026-11-09 and app-side behavior may change (plan risk note); re-run the matrix before contradicting a recorded row.
