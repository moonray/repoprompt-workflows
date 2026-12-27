# Conformance — Continuation Is Not a Decision Request

- **Spec:** `docs/spec/continuation-not-a-decision.md` (blob `d6658c15152edb351781dea8811de7086a89bd6a`, verified at contract commits `51f14de` (spec) / `8cfcdec` (plan) and in worktree at audit time; the I2 status flip below changes the spec file by exactly the frontmatter `status` line — status-only delta, audited against `d6658c1…`)
- **Implementation:** I1 `42efd22` (the corollary append + initial evidence record) on branch `backlog/33-continuation-not-a-decision`, base `73aabae` (merge-base and integration tip both verified `73aabae`); evidence record `docs/progress/backlog-33-loop.md`; Loop coordination record `docs/progress/continuation-not-a-decision-loop.md`; I2 = this matrix + completed records + status pair. Landed rule blob: `.agents/rules/global.md` @ `57c3d732951f616e8e140779f575196515971cb0`.
- **Audited:** all 13 scenarios (S-001–S-013), all 9 corollary-paragraph surface elements, every disposition-record surface, all 5 changed-artifact rows (including the conditional), Goals 1–5, Constraints, Non-Goals, the buy/reuse-first applicability record, and the user-testing closeout item.
- **Method:** structural probes (numstat `2 0`, materialized-`cmp` line-147 and 145-line-prefix equality, wc/sed/rg counts — recorded in `backlog-33-loop.md`); two-round independent semantic review (3-lane oracle round 1: verdict `revise`, findings F1–F4; fallback read-only lane round 2: `approved-for-landing`, 19/19 cases); fresh + changed-tree + final reconciliation searches (10 queries, per-query exits, `path:line` set-differences, zero unclassified hits); generated-home shasum baseline + pending dispositions.
- **Status:** Conformed — `unreconciled: []`

## Matrix

| Item | Status | Evidence | Note |
|---|---|---|---|
| G1 corollary names continuation discipline + anti-pattern | Conformed | `global.md:147` (I1 `42efd22`): trigger + "execute; report action, outcome, and blockers; never re-ask" + ""Say the word" closings … are the anti-pattern" | — |
| G2 composes with, never overrides, the parent rule | Conformed | byte-identical 145-line prefix (`cmp`, `backlog-33-loop.md` §landing); re-review cases 13–14 (parent format and fallback intact) | No how-to-ask line touched |
| G3 hard edge survives as non-authorization | Conformed | "This grants no authority, removes no gate; standing authorizations still apply" (F1 fixed + validated); re-review cases 8–10 | — |
| G4 convention altitude, any agent any repo | Conformed | altitude keyword screen no matches; re-review case 16 full-inventory; only the permitted generic "Say the word" | — |
| G5 every shipping surface dispositioned | Conformed | `backlog-33-loop.md` §propagation-dispositions (S-009–S-011 rows below) | — |
| S-001 one appended paragraph, byte-restorable | Conformed | `git diff --numstat 73aabae HEAD -- .agents/rules/global.md` = `2 0`; line 147 `cmp` == reviewed candidate; blank 146 (1 byte); final LF; exactly one lead match; corollary count 8→9 | Removing the two added lines restores base bytes (prefix `cmp` proves) |
| S-002 conjunctive trigger + execute-and-report | Conformed | quoted trigger "when unreserved steps naturally extend sanctioned effort within scope, have an obvious default shape, and no irreversible or externally-visible consequence"; re-review cases 1–4 | All-conditions pass; each-condition-removed licenses none |
| S-003 genuine-fork reservation + no silent dead zone | Conformed | "Reserve decision requests for genuine forks: materially different options and consequences, missing operator-only information, or actions another rule gates or reserves" + "Otherwise-unauthorized work: ask or report unstarted"; re-review cases 5–7 | Both exits explicit — never silently skipped |
| S-004 no authority over reserved actions | Conformed | re-review cases 8–10 pass; F1 (backup-push misreading) fixed as "standing authorizations still apply" and validated | Anchor, backup push, push-beyond, PR/issue, external write each stay with their own rules |
| S-005 anti-pattern named and scoped | Conformed | re-review cases 11–12 pass; "if only such work remains, do it; reserved-work offers are legitimate" | F2 (antecedent) and F3 ("else" ambiguity) fixed and validated |
| S-006 parent composes on genuine forks | Conformed | unchanged parent bytes (S-001 prefix `cmp`); re-review cases 13–14 | — |
| S-007 executed continuation reported, not silent | Conformed | "report action, outcome, and blockers"; re-review case 15 | Outcome covers failure; blockers covers interruption |
| S-008 no source-incident specifics | Conformed | T2 altitude screens + re-review case 16 | — |
| S-009 per-surface disposition recorded | Conformed | `backlog-33-loop.md` §propagation: every D6 surface a reasoned row | Each a decision, never bare observation |
| S-010 fresh search re-verifies surface | Conformed | T1 fresh-search table (9 queries, exits, verbatim hits); changed-tree reconciliation; final reconciliation (10 queries incl. query 10) — zero unclassified deltas | No-copy findings recorded explicitly, never silence |
| S-011 generated homes inherit without hand edits | Conformed | landing: I1 staged set contains no generated home; closeout: three `inherits-by-regeneration` rows `pending` with reason + remaining action (spec-permitted branch, #34 precedent) | No unobserved regeneration claimed as done |
| S-012 explicit scope limit never crossed | Conformed | "naturally extend sanctioned effort within scope"; re-review cases 17–18 | — |
| S-013 mixed continuation executes eligible part | Conformed | per-step "unreserved steps"; "report action, outcome, and blockers" (F4 fix, validated); re-review case 19 | Blocked step + blocker reported; neither full wait nor blanket ask |
| Surface: Position | Conformed | line 147, after the closing paragraph — end of the section and file at base | S-001 |
| Surface: Shape | Conformed | plain-text `Corollary — <name>:` lead; no bold/bullet/heading/sub-list; one paragraph; measured 94 words (cap ≤ 94, freestanding em-dashes uncounted) | — |
| Surface: Trigger clause | Conformed | three conjunctive conditions + within-scope + per-step ("unreserved steps") | — |
| Surface: Action clause | Conformed | "execute; report action, outcome, and blockers; never re-ask" | — |
| Surface: Reservation clause | Conformed | three categories quoted in the S-003 row | — |
| Surface: Unlicensed-work boundary | Conformed | "Otherwise-unauthorized work: ask or report unstarted" | — |
| Surface: Anti-pattern clause | Conformed | three sub-elements explicit: named over such work; "if only such work remains, do it"; "reserved-work offers are legitimate" | — |
| Surface: Boundary (non-authorization) | Conformed | "This grants no authority, removes no gate; standing authorizations still apply" | Named examples (pushes, PR/issue, external writes) generalized to "actions another rule gates or reserves" — reviewed decision (oracle round 1 trade-off (a) + re-review no-regression check, cases 8–10 pass on the general reading); recorded here per the review instruction |
| Surface: Altitude | Conformed | S-008 row | — |
| Dispositions: six workflows | Conformed | `backlog-33-loop.md` §propagation: each `not-propagated` with both facts (no existing normative copy — workflows-directory search exit 1; accepted delivery gap per #34 precedent) | Spec's resolved propagation decision followed: no new inline copies |
| Dispositions: decision-filing + chat-mining | Conformed | `excluded` with class-level reasons (own-contract concept use; retrospective search terms) | No predicate change either side |
| Dispositions: historical progress | Conformed | `excluded` — historical evidence | — |
| Dispositions: #33's own artifacts | Conformed | `excluded` — self-reference, quotes the section by necessity; the final reconciliation identifies the matrix's own anticipated self-hits class-wise | — |
| Dispositions: generated homes | Conformed | `inherits-by-regeneration`; closeout `pending` per home with reason + remaining action; Codex cap bound recorded (paragraph end offset ≈ 29,983 B < 32,768) | — |
| Dispositions: any normative copy found | Conformed | the row stays empty — zero normative copies found by fresh, changed-tree, and final searches | Conforms by staying empty |
| Artifact: spec + index row | Conformed | spec landed by the spec run (`51f14de`); `docs/spec/README.md:22` row exists; statuses flip `draft → active` in I2 with this matrix | — |
| Artifact: `global.md` edit | Conformed | I1 `42efd22`: two appended lines, nothing else | S-001 |
| Artifact: change records | Conformed | `backlog-33-loop.md` (I1 initial + I2 completion): contract identity, search tables, dispositions, semantic-review rounds, landing, homes | — |
| Artifact: workflow or quoter files (conditional) | Conformed | expected-empty row stays empty — no workflow or quoter file in any diff `73aabae..HEAD` | Conforms by staying empty |
| Artifact: conformance matrix | Conformed | this file, landed in I2 | — |
| Constraints (insertion point; verified baseline; landing shape incl. bullet-rejected rationale; ≤94 cap measured; amendment authorization; hard edge; sanctioned-scope boundary; propagation decision; spec-time evidence re-verified) | Conformed | T1 baseline probes (145 lines, 8 corollaries, section 135–145 pinned, rule byte-identical to base); insertion exactly after the closing paragraph; measured 94; wording compressed from the issue text with every change reasoned in `backlog-33-loop.md` §drafting; the fresh search re-ran the spec-time evidence | — |
| Non-Goals (none violated) | Conformed | whole change-set vs `73aabae`: rule + docs records only; no new section/heading, no gate edit, no enforcement tooling, no decision-filing/chat-mining change, no consumer-workspace change, no generated-home hand edit, no implementation code | — |
| Buy/reuse-first scan record | Conformed | vacuous gate recorded honestly in the spec itself; the landing reuses the existing corollary convention, existing installer distribution, and existing record conventions — no new I/O or algorithmic surface | — |
| User-testing closeout item | N/A (recorded, not skipped) | rules-text change; no frontend, UI, or executable user workflow; brief `user_testing: tool none` | Recorded with reason per the Frontend Verification gate |

## Coverage proof

**audited:** [G1, G2, G3, G4, G5, S-001, S-002, S-003, S-004, S-005, S-006, S-007, S-008, S-009, S-010, S-011, S-012, S-013, Surface.Position, Surface.Shape, Surface.Trigger, Surface.Action, Surface.Reservation, Surface.UnlicensedWork, Surface.AntiPattern, Surface.NonAuthorizationBoundary, Surface.Altitude, Dispositions.SixWorkflows, Dispositions.ConceptReferences, Dispositions.Historical, Dispositions.SelfReference, Dispositions.GeneratedHomes, Dispositions.NormativeCopyConditional, Artifact.SpecAndIndexRow, Artifact.GlobalMdEdit, Artifact.ChangeRecords, Artifact.WorkflowOrQuoterConditional, Artifact.ConformanceMatrix, Constraints (all nine constraint items), NonGoals, BuyReuseScanRecord, UserTestingCloseoutItem]

**unreconciled:** []

## Notes

- Evidence commands and outputs live in `docs/progress/backlog-33-loop.md`; Loop coordination, oracle groups, and finding signatures F1–F4 in `docs/progress/continuation-not-a-decision-loop.md`.
- The audited spec blob is `d6658c1…`; I2's status flip is a status-only delta (frontmatter `status: draft → active`, verified `1 1` numstat with the full diff inspected).
- S-011 conforms on the spec-permitted recorded-pending branch: the landing half is proven by the home-free I1 diff; regeneration is pending with its reason and exact remaining action (authorized canonical installer run + per-home public-core read-back).
- Landed `global.md` blob `57c3d732951f616e8e140779f575196515971cb0` and the quoted paragraph are cited so the evidence survives a squash merge (an I1 SHA alone would not).
