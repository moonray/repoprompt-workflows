# Loop Progress — rpw#19 oracle-override-shape

## Metadata

- lineage: rpw19
- epoch: E1 — fresh epoch; predecessor maintenance_outcome `committed_complete` (contract a8df5a5 already on branch); predecessor_handoff: none
- state: `completed` — epoch E1 closed at merge_ready 2026-11-09; publication, landing, issue status/close, replacement, cleanup remain overseer-owned
- pipeline phase: phase6_closeout (complete)
- invocation mode: orchestrated (Backlog-Overseer run 2026-11-09, fallback substrate; escalation principal = orchestrator; no wake link — final report is the result channel)
- repo/checkout: /Users/bala/Sites/repoprompt-workflows — main checkout; worktree-binding UNAVAILABLE (RPCE primary-root-only hard limit), work happens here on the existing branch
- branch: backlog/19-oracle-override-shape (verified `git rev-parse --abbrev-ref HEAD`, 2026-11-09)
- base_sha: 07e1715 (pinned current base; HEAD~1)
- contract_commit: a8df5a51563d774c38262d9a5f5b707c8ea541d5 (= implementation_base_sha; = HEAD at init)
- issue: moonray/repoprompt-workflows#19
- Spec: docs/spec/oracle-override-shape.md — blob b921e830c07a57b54a3ce8453947bd289ee8e431 (verified identical at a8df5a5, at HEAD, and in worktree)
- Deep Plan: docs/plans/oracle-override-shape.md — blob b5047c5e0ab3b2f84ff1fd87823e5114e4cd303b (verified identical at a8df5a5, at HEAD, and in worktree)
- tuple_key: rpw19:ovs@a8df5a5

### Authorization (persisted)

revision 1; issuer backlog-overseer-launch (DEFAULTS: local-only, evidence-only); git_scope: branch backlog/19-oracle-override-shape only; contract_maintenance: workflow-only; contract_publication_scope: with-issue-only; doc_edits: false (progress/conformance docs of this issue are the work and are fine); issue_scope: rpw#19 implementation only; stop: false.

### Responsibility (persisted)

preparation: overseer (done); deterministic_readiness: overseer (done); independent_readiness: loop; implementation_evidence: loop; publication: overseer; landing: overseer; status_close: overseer (NEVER touch issue status/labels); replacement: overseer; cleanup: overseer. Loop stops at merge_ready.

### Constraints (source: orchestrated brief `constraints` field, 2026-11-09 — supersedes plan/scope preferences)

1. No AI-attribution lines in commit messages or PR descriptions.
2. Minimalism — smallest sufficient change, no speculative additions.
3. Conformance matrix at docs/spec/oracle-override-shape.conformance.md required at closeout.
4. Never call `app_settings` set (propose-only).
5. If a repo-side script/hook cause is discovered instead of app-side behavior, STOP per spec Constraints and return a blocked report.
6. Do NOT change issue status/labels; do NOT push, PR, or merge — stop at merge_ready.
7. Toolchain: no build; grep/sed oracles; ask_oracle probes; git commits on the branch (local only).

### Oracle budgets (persisted)

- Orchestrator tuple budget (readiness): clarity 1/1 spent, transport 2/2 spent — do not re-probe bare ids.
- Lane spec-bounded probe budget: 0/4 used — up to 4 new ask_oracle probe calls per spec Constraints, one-word reply tasks.

### Delegation capabilities (persisted)

- worktree-binding: UNAVAILABLE (RPCE primary-root-only hard limit) — main checkout, existing branch.
- writable sub-agent delegation (engineer/pair/test-author/refactorer): structurally unavailable in this substrate — `agent_explore` children are read-only and no writable agent-run mechanism is exposed. Recorded as disclosed substrate exception: per brief assignment (implementation_evidence: loop; toolchain "git commits on the branch"; attended-fallback posture) the lane performs writes itself; read-only exploration delegates to `agent_explore`; independent review/classification delegates to `ask_oracle` within budget.
- approval mode: attended-fallback posture.

### Pre-existing dirtiness snapshot (at init, before any write other than this file)

`git status --porcelain=v1` → empty (clean tree at HEAD=a8df5a5). The only permitted dirty path during the run: docs/progress/backlog-19-loop.md (this file) and, at closeout, the conformance matrix and implementation artifacts of this issue.

initialization_complete: 2026-11-09, epoch E1, tuple rpw19:ovs@a8df5a5.

## Readiness (Phase 2, tuple rpw19:ovs@a8df5a5)

Inline deterministic gate: **PASS**.

- Inputs readable (spec 49 ln, plan 30 ln); blobs verified in Metadata; no Open Questions section; scenarios S-001..S-004 have stable IDs + observable Then outcomes.
- Proposed Surface sufficiency: doc-only change; observable surface = probe results table (this doc), SKILL.md sentences, grep anchors, conformance matrix — implementable and greppable.
- Plan completeness: ordered tasks T1–T4 with expected files, dependency order, validation commands (grep oracles), test strategy (grep-based; test-quality N/A — doc-only by design), success criteria, task→scenario table; risk/rollback notes present (single-commit revert, doc-only).
- Repo-context consistency: docs/skills repo, no build/test suite — matches plan toolchain.
- Bidirectional coverage: S-001↔T1, S-002↔T2, S-003↔T3, S-004↔T4 (+T4 closes all via conformance matrix). No orphan scenarios, no untraceable tasks. No spec↔plan contradictions (probe ceiling 4, compound-form-first order, STOP-on-repo-side-cause rule identical in both).

Scenario→test map: S-001 → provider/adapter (live `ask_oracle` transport probes, verbatim outcomes recorded here); S-002 → filesystem/doc oracle (grep anchor in SKILL.md + diff read); S-003 → live settings read (`app_settings get` models) + compared-values evidence or same-change rewrite; S-004 → filesystem grep oracle (recorded grep + output).

first_safe_task: **T1** (remaining probe matrix rows — no repo writes, bounded spend, prerequisite for T2's documented shape).

Independent oracle readiness: consumed at preparation — orchestrator tuple budget clarity 1/1 spent (the one substantive readiness verdict for this tuple) and transport 2/2 spent (the two pre-recorded bare-id rows); durable budget discipline + brief bar re-probing. Deterministic gate + consumed verdict are the readiness basis; maintenance_outcome=committed_complete permitted this re-entry. Oracle status: up 3/3 lanes, degraded_ok: false.

## Phase 3 preflight

- Branch/worktree: backlog/19-oracle-override-shape @ a8df5a5, main checkout (worktree-binding unavailable); not on main. ✓
- Dirtiness vs Phase-1 snapshot: clean except this owned progress path. No unrelated dirty paths → Implement mode permitted. ✓
- base_sha preserved: 07e1715 (pinned current base); implementation_base_sha: a8df5a5 (= HEAD). ✓
- Toolchain resolved once: `ask_oracle` (probes, ≤4 new, one-word tasks), `app_settings get group=models` (READ-ONLY — set is propose-only per constraints), `grep`/`sed -n` oracles via Bash (`git -C` for git), one local implementation commit at T4 (pre-authorized by loop start; no push/PR/merge).
- Base freshness: branch HEAD IS the contract commit a8df5a5, cut from base 07e1715 — fresh. ✓

## Task ledger

| task | source plan item | files | owner | tests/oracle | mode | status | evidence |
|---|---|---|---|---|---|---|---|
| T1 | Plan T1 (S-001) | docs/progress/backlog-19-loop.md (matrix table) | lane (probes are lane-exclusive ask_oracle calls) | live probe outcomes, verbatim | implement | done | 4-row matrix + mechanism conclusion (P0a, P0b pre-recorded; P1, P2 live 2026-11-09) |
| T2 | Plan T2 (S-002) | .agents/skills/model-routing/SKILL.md | lane (substrate exception: no writable delegate in this substrate) | grep anchor (T4a) + diff read | implement | done | 4 blocks rewritten in place (Lane economy invariant L20; lane-shape header + both bullets L35–37; RPCE wiring sentence L39); line count preserved at 69; reachable-shape branch taken (no unsupported declaration needed) |
| T3 | Plan T3 (S-003) | (no file change — no drift) | lane | compared-values evidence below | verify (no-drift outcome) | done | table matches live roster exactly |
| T4 | Plan T4 (S-004) | docs/spec/oracle-override-shape.conformance.md, final commit | lane | grep oracles (a)+(b)+(c), recorded outputs | verify/closeout | done | matrix written (passed, unreconciled empty); greps green post-all-fixes; commit follows |

Serialization: T1→T2→T3→T4 strictly sequential — T2's sentence depends on T1's outcome; T2/T3 share SKILL.md; T4 verifies the rest.

## Probe matrix (S-001)

Live settings observed 2026-11-09 (read-only): `models.planning_model` = `codex_custom_gpt-6.1-sol-high` (app_settings get). `models.additional_oracle_models` = 2 items — get elides arrays; raw values corroborated from the app's own DomainRuntime oracle-group roster record (read-only cat of `…/RepoPrompt CE/DomainRuntime/v1/default-37a8eec1ce19/oracle/groups/48F79515….json`): additional = [`claude_code__claude-opus-5-5:medium` (provider claudeCode), `codex_custom_gpt-6-astra-medium` (provider codex)]; primary = `codex_custom_gpt-6.1-sol-high` (codex). Matches the lanes my P1 group served. (Same file also shows the orchestrator's clarity-verdict consult — the 1/1 clarity budget spend — with the three ambiguity gaps the spec then addressed.) `models.preferred_compose_model` = `claude_code__compatible:glmzai:opus` (compose path, not oracle routing). Ceiling: 4 new probe calls; each is a fresh single-lane `ask_oracle` chat with `model` override and a one-word reply task.

| # | shape | exact id passed | verbatim outcome | reachability |
|---|---|---|---|---|
| P0a (pre-recorded, orchestrator 2026-11-09) | bare catalog id, Anthropic | `claude-opus-5-5` | `Oracle lane 1 uses unavailable model 'Claude Opus 5.5'` | unreachable |
| P0b (pre-recorded, orchestrator 2026-11-09) | bare catalog id, lane-1 default family | `gpt-6.1-sol-high` | same rejection shape (`Oracle lane 1 uses unavailable model '<Display Name>'`) | unreachable |
| P1 ✅ 2026-11-09 | provider-qualified compound, mirrors live `models.planning_model` | `codex_custom_gpt-6.1-sol-high` | NO ERROR — `Oracle group status: completed`, full 3-lane group ran (lane 1 `gpt-6.1-sol-high` @codex effort high; lane 2 `claude-opus-5-5` @claudeCode medium; lane 3 `gpt-6-astra-medium` @codex medium; each lane replied `ok`; group chat `B6732022-9C5C-4571-838B-0FB42D822924`) | ACCEPTED — compound settings-shaped id resolves (no rejection). NOT single-lane: full group ran. Lane 1 displayed `gpt-6.1-sol-high` = its default primary, so applied-vs-ignored indistinguishable from this row alone |
| P2 ✅ 2026-11-09 | settings-mirrored raw value from `models.additional_oracle_models`, different family from lane-1 default | `claude_code__claude-opus-5-5:medium` | NO ERROR — `Oracle group status: completed`, full 3-lane group ran: lane 1 **swapped to `claude-opus-5-5` @claudeCode medium** (default primary is `gpt-6.1-sol-high` @codex high — override VISIBLY APPLIED), lane 2 `claude-opus-5-5` (its configured additional), lane 3 `gpt-6-astra-medium`; each lane replied `ok`; group chat `0911A36A-9158-4DFE-B01D-B8BB5CEE6B0E` | ACCEPTED — settings-shaped id resolves AND swaps lane 1's primary. NOT single-lane: full group ran |

**T1 conclusion (mechanism established, 2/4 probes spent, matrix complete — Goal 1's three shapes all tested):** the `model` override (a) accepts provider-qualified settings-shaped ids exactly as stored in `models.*` (`codex_custom_gpt-6.1-sol-high`, `claude_code__claude-opus-5-5:medium`), (b) rejects bare catalog ids (`claude-opus-5-5`, `gpt-6.1-sol-high`) as `Oracle lane 1 uses unavailable model '<Display>'` even when the group serves them, and (c) swaps **lane 1's primary model only** — every consult still runs every configured lane (P1+P2 both ran 3 lanes; matches the tool contract "Changes the primary model only"). The skill's "pass the model override for one lane" / "Single lane (pass the role's model via `ask_oracle`'s `model` override)" guidance is disproven: there is no per-call lane-count lever; both remaining budget probes unspent (economy — matrix answered, stop).

Call shape (every probe): `ask_oracle` new chat (no chat_id), `model=<id>`, one-word task `"Probe call (id-shape test Pn). Reply with exactly one word: ok"`, mode chat.

New-probe budget spent: 2/4 (P1, P2) — matrix complete, remaining 2 unspent by economy.

**P1 finding (material for T2):** the override was accepted yet the consult ran all 3 lanes — matching the tool contract "Changes the primary model only" (lane-1 primary swap), NOT single-lane selection. The skill's lane-economy claim "pass the model override for one lane" is contradicted by live evidence so far; P2 discriminates the two rival explanations before T2 rewrites the sentence.

## T3 roster reconciliation evidence (S-003, 2026-11-09 — no drift)

| Table pick (as-of 2026-10-10) | Live value (2026-11-09) | Verdict |
|---|---|---|
| Context & Discovery: GPT-6.1 Sol, high | `models.planning_model` = `codex_custom_gpt-6.1-sol-high` → resolves gpt-6.1-sol-high @codex high (observed live as lane 1 default in P1) | match |
| Review & Refine: Claude Opus 5.5, medium | `models.additional_oracle_models[0]` = `claude_code__claude-opus-5-5:medium` → claude-opus-5-5 @claudeCode medium (observed live as lane 2 in P1/P2) | match |
| Escalation: GPT-6 Astra (or Claude Fable 5.1), low–med/high | `models.additional_oracle_models[1]` = `codex_custom_gpt-6-astra-medium` → gpt-6-astra-medium @codex medium (observed live as lane 3 in P1/P2); Fable 5.1 alternative present in catalog options (`claude-fable-5-1`, generated 2026-11-09T22:08:44Z) | match |

No table rewrite, no as-of bump (no re-evaluation trigger fired — roster matches the user-selected 2026-10-10 values also recorded in docs/spec/model-routing.conformance.md Constraints row). Propose-only respected: `app_settings set` never called.

## T4 grep oracles (S-004, recorded 2026-11-09)

- (a) `grep -n "provider-qualified settings-shaped id" .agents/skills/model-routing/SKILL.md` → exit 0, 1 hit at `:39` (rewritten RPCE wiring sentence). ✓
- (b) `grep -n "takes the specific model id" .agents/skills/model-routing/SKILL.md` → exit 1, no matches (old underspecified sentence gone). ✓
- (c) extra: `grep -niE "single lane|one lane|for one lane" …SKILL.md` → exit 1, no matches (disproven advice form gone; hyphenated conceptual uses of "single-lane" remain, correctly).
- Post-edit read of L19–46 confirmed coherence; one self-caught fix applied: section header "Lane count by consultation shape (the token lever — …)" → "Lane lead by consultation shape (…)" — the old header still claimed the disproven token-lever mechanism.
- Spec index: no index file exists in docs/spec/ (flat spec+conformance pairs, ls confirmed) — "update index row if warranted" is a no-op, recorded.

## Surfaced follow-ups (OUT of this issue's edit scope — spec Constraints confine repo-side changes to SKILL.md + this issue's docs/; listed for the overseer)

1. `docs/spec/model-routing.md` S-002b (L41–44, added 2026-11-05) — Then-clause codifies "passes the Review & Refine model override for a single lane"; live evidence (P1/P2) proves the override cannot produce a single lane. Scenario needs amendment to lead-lane semantics or a supersession note referencing #19's matrix.
2. `docs/spec/model-routing.conformance.md` S-002b row (L20) — asserts Conformed citing the old SKILL.md lane-count block; stale after this change.
3. `.agents/workflows/Deep-Review.md` L56 — "one single-lane `ask_oracle` review" (Standard preset) advises the disproven mechanism (degraded-but-functional: consult completes, never saves the claimed tokens).
4. `docs/spec/deep-review.md` L180 — same phrase in the spec table.

## Review and escape ledger

- 2026-11-09: oracle review key registered BEFORE transport — lineage rpw19, ordinary-oracle review of the SKILL.md diff: verdicts 0/2, attempts 0/4 → dispatching attempt 1 / verdict 1 (ask_oracle mode=review, full group — no single-lane mechanism exists, per this very issue's findings).
- R1 2026-11-09 (group `613B1E6E-6088-4FEE-85E4-DE6E882AA32C`, 3/3 lanes completed): verdict **Approve with fixes; S-002 satisfied** (all three lanes). Findings (stable signature = severity + path + summary + task/scenario):
  1. P1 | SKILL.md | lane-economy rule still implied a followable per-call cost choice though no lane-count lever exists (T2/S-002) — obs 1× (lane 2). FIXED: rule rewritten — lane count is a roster property, economy decision moved to roster-proposal time.
  2. P2 | SKILL.md | "clear models.additional_oracle_models" was untested inference with unmentioned global side effect (T2/S-002) — obs 1× (lane 2). FIXED: labeled "untested inference" + global-effect stated.
  3. P2 | SKILL.md | "the continuation-handle lane" overreached recorded evidence (T2/S-002) — obs 2× (lanes 1+2, merged). FIXED: rephrased "the lead lane".
  4. P2 | SKILL.md | id-form claim generalized beyond configured ids; codex row's applied-vs-ignored ambiguity unlabeled (T2/S-002) — obs 1× (lane 2). FIXED: scope note "verified for ids present in `models.*`; unconfigured compound ids untested" + codex example relabeled.
  5. P2 | SKILL.md | missing new-conversation-only / rejected-on-continuation restriction on the override (T2/S-002) — obs 2× (lanes 1+3, merged). FIXED: restriction added in lane-economy rule, lead-lane bullet, and wiring sentence.
  Declined: P3 | keryxsolutions/docs/progress/backlog-2026-11-09.md | suggest explicit doc_edits carve-out note (lane 2 #6) — out of scope: another repo, another run's artifact; this run's brief already carries the carve-out verbatim ("progress/conformance docs of this issue are fine — that is the work").
  Pre-covered: lane 2 #5 (grep .agents/ for stale single-lane advice) was satisfied pre-review by the repo-wide grep (14 matches / 11 files, recorded as Surfaced follow-ups 1–4; hooks' "at least one lane" hits are unrelated).
  Note: reviewers also flagged — correctly — that my review-message evidence packaging omitted the observed group-output header ("the first lane supplies the top-level continuation handle"), which is the app-framing basis for lane-1-as-lead; the fix keeps the weaker "lead lane" phrasing anyway.
- Fix status: applied 2026-11-09; fixed-pending-revalidation until R2 confirms + grep oracles re-pass.
- R2 2026-11-09 (group `15376F83-F5CA-4670-B107-F0D96B9C198D`, 3/3 lanes) — oracle verdicts now 2/2, lineage ordinary-oracle ceiling REACHED (no further oracle verdicts this lineage). Result: all five R1 findings confirmed addressed by 3/3 lanes. Lane 2 raised three new items:
  - N1 P2 | SKILL.md:36 | "one cross-family opinion suffices" was a residual single-lane justification (the call returns N opinions) — obs 1×. FIXED with the reviewer's own suggested rewording ("whenever you want a specific model, e.g. the cross-family Review & Refine pick, leading the consult"). Deterministic validation green (clause grep = 0; anchors intact; 69 lines); oracle revalidation UNAVAILABLE (budget exhausted) — status fixed-pending-oracle-revalidation, surfaced to overseer in final report.
  - N2 P2 | conformance-matrix grep staleness risk — already-satisfied when raised: matrix did not yet exist; all recorded greps ran post-fix against the current file; the matrix quotes those outputs.
  - N3 P3 | SKILL.md:39 "…and no call sites" mildly overstated by dated evidence ids — accept-as-is per the reviewer's own primary disposition (ids are dated evidence, not routing picks); optional parenthetical declined (readability of an already-long sentence).
- Final gate state: R1 #1–#5 fixed and R2-confirmed (3/3 lanes); N1 fixed (deterministic-only, above). Final post-all-fixes grep run: T4a anchor `:39` exit 0; T4b `takes the specific model id` exit 1; T4c only the benign conceptual "a true single lane" at `:20` (the labeled roster-inference clause, not override advice); N1 clause grep = 0; line count 69; diff vs a8df5a5 = 5 insertions / 5 deletions, single file.

## Validation and resume log

- Init verification (2026-11-09): branch= backlog/19-oracle-override-shape; HEAD=a8df5a5; tree clean; spec blob b921e830 == plan-declared; plan blob b5047c5e == brief-declared; a8df5a5 reachable from HEAD (is HEAD).
- 2026-11-09 Phase 2: deterministic readiness PASS; oracle readiness verdict already consumed for tuple (see Readiness section); first_safe_task=T1.
- 2026-11-09 Phase 3: preflight PASS (details in doc); serialization T1→T2→T3→T4.
- Last safe checkpoint: a8df5a5 (pre-implementation).
- 2026-11-09 closeout: final post-all-fixes grep run — T4a anchor `provider-qualified settings-shaped id` → 1 hit `:39`, exit 0; T4b `takes the specific model id` → exit 1; T4c → only benign conceptual `a true single lane` `:20`; N1 clause → 0; `wc -l` → 69; `git diff --stat` vs a8df5a5 → SKILL.md 5 insertions/5 deletions (only repo-side production change).
- Oracle budgets final: lane spec-bounded probes 2/4 spent (P1, P2; 2 unspent by economy); lineage ordinary-oracle review 2/2 verdicts, 2/4 attempts (R1, R2) — ceiling reached, no further oracle verdicts this lineage; orchestrator tuple budget untouched (clarity 1/1, transport 2/2 as inherited).
- User-testing: N/A per brief (doc-only change, no rendered UI) — recorded, not skipped.
- Documentation drift audit (document skill, dry-run): affected docs found = the 4 surfaced follow-ups (other issues' artifacts quoting the disproven mechanism); proposed edits drafted there, NOT applied (doc_edits: false + spec Constraints scope). No unsupported claims introduced — every new claim in SKILL.md is dated, quoted, or labeled untested-inference.
- Amendment ledger: empty throughout (amendments=[] in brief; none received).
- Final safe checkpoint: implementation commit at branch tip (verify `git log --oneline -1` — a committed doc cannot embed its own commit's SHA).
- Resume instruction: epoch E1 is terminal-completed. Any further work (follow-ups 1–4, N1 oracle revalidation, publication) is overseer-owned or needs a new epoch.
- Resume instruction: read this doc top-to-bottom; verify branch/HEAD against Metadata; continue at pipeline phase noted.

## Context exception log

(empty — each entry: why delegate evidence was insufficient, narrow follow-up or file slice read, gate decision enabled)

## Amendment ledger

(empty; amendments=[] in brief)

## Overseer corrections (post-verify, 2026-11-09)

- T4's "no index file exists in docs/spec/" is incorrect: `docs/spec/README.md` exists and carries the #19 row (added at contract commit a8df5a5, verified `:9` post-verify by the overseer). Net effect unchanged — row status `active` was already accurate; no update was warranted. — Backlog-Overseer run 2026-11-09, two-beat verify
