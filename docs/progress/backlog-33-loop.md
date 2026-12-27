# Implementation record — Continuation Is Not a Decision Request (rpw#33)

Per the plan's D8, this is the authoritative implementation evidence record. The governing Loop workflow keeps a separate coordination record at `docs/progress/continuation-not-a-decision-loop.md` — disclosed here per D8; evidence tables live only in this file.

## Contract identity (T1, 2026-12-27)

- **Issue:** moonray/repoprompt-workflows#33 — retrieved read-only (`gh issue view 33 --json number,title,url,body`); identity verified in the returned URL; title "Decision Requests rule: continuation work with an obvious default is executed and reported, never re-asked". The issue's proposed text agrees with the committed semantic floor on every element it states (conjunctive trigger, execute-and-report, genuine-fork reservation, "say the word" anti-pattern, non-authorization edge) — no material conflict between the live issue and the pinned contract.
- **Branch / repo:** `backlog/33-continuation-not-a-decision` at `/Users/bala/Sites/repoprompt-workflows`; implementation-start HEAD `8cfcdec9431c0e0bea040b6436dfd9f7b96385a1`; `origin/main` fetched this run → tip `73aabaead9ac1f2c81c461e1c74dcdaa3695fbad` (not advanced); merge-base HEAD↔origin/main = `73aabae…`.
- **Spec:** `docs/spec/continuation-not-a-decision.md` — blob `d6658c15152edb351781dea8811de7086a89bd6a` at `51f14de`; worktree `git hash-object` identical.
- **Plan:** `docs/plans/continuation-not-a-decision.md` (P0, commit `8cfcdec`) — blob `c0631b8ba4ee109436f2ad71fa256037511402b0`.
- **Readiness:** deterministic `implementable` (Backlog, recorded in the brief; re-confirmed inline this run) + oracle readiness verdict `implementable` 3/3 lanes, spec quality `ready`, first safe task T1 (oracle group `13BA17FC-8B54-410D-90FA-A619273D64F0`, 2026-12-27).
- **Cleanliness at start:** only the disclosed Loop-owned coordination record untracked (`docs/progress/continuation-not-a-decision-loop.md`, riding I2 on #34's C0 coordination-record precedent); no other dirt.

## Decision — baseline and insertion (T1 step 2, 2026-12-27)

Probes, expected vs observed (all match):

- `git rev-parse --show-toplevel` → `/Users/bala/Sites/repoprompt-workflows`; `git branch --show-current` → `backlog/33-continuation-not-a-decision`.
- `git diff --exit-code 73aabae HEAD -- .agents/rules/global.md` → no diff (rule byte-identical to base).
- `wc -l .agents/rules/global.md` → **145**.
- `rg -c '^Corollary — ' .agents/rules/global.md` → **8** existing convention instances (9 after landing).
- `sed -n '135,145p'` → heading `## Decision Requests (hard rule)` (:135), conditional intro (:137), five how-to-ask bullets (:139–143), closing paragraph (:145); Decision Requests is the file's final section. Insertion contract confirmed: line 146 blank, line 147 the corollary, file ending with its terminating newline.

## Decision — fresh search and propagation (T1 step 5, S-010)

Searched revision: `8cfcdec` worktree, pre-mutation (untracked Loop coordination record present). Command shape per D5: `rg --hidden --no-ignore -n -i -F -g '!.git/**' -- '<query>' .` from repo root. Raw per-query captures preserved at `EVDIR=/var/folders/ft/hd6wsm853cq79380ln0x3cw40000gn/T/tmp.FrTA9atFFF` (q1–q9). All nine queries exited 0 (matches found and classified); none exited ≥2.

| # | Query | Exit | Hits (path:line) |
|---|---|---|---|
| 1 | `Decision Requests (hard rule)` | 0 | `.agents/rules/global.md:135` · `docs/plans/continuation-not-a-decision.md:30,146` |
| 2 | `decision request` | 0 | 50 hits: `.agents/rules/global.md:135,145` · `docs/plans/…:1,11,30,45,76,91,108,112,128,129,146,147,155,216,321,400,550,569` · `docs/spec/continuation-not-a-decision.md:2,7,11,13,17,25,28,36,43,44,49,58,61,111,115,125` · `docs/spec/README.md:22` · `docs/progress/continuation-not-a-decision-loop.md:31` · `.agents/skills/chat-mining/SKILL.md:15` · `docs/spec/decision-filing.md:5,11,41` · `docs/spec/decision-filing.conformance.md:11` · `.agents/hooks/decision-filing.py:4` · `.agents/hooks/README.md:20` · `.agents/hooks/decision-filing.test.mjs:388` · `docs/progress/backlog-8-loop.md:76,100` · `docs/progress/backlog-30-loop.md:196` · `docs/progress/backlog-49-loop.md:95` |
| 3 | `unranked menu` | 0 | `.agents/rules/global.md:141` · `docs/spec/…:44` · `docs/plans/…:148,321` |
| 4 | `Do not bury or merely imply` | 0 | `.agents/rules/global.md:145` · `docs/spec/…:36,44` · `docs/plans/…:33,149,321` |
| 5 | `say the word` | 0 | 21 hits: `docs/spec/chat-mining.md:59` · `.agents/skills/chat-mining/SKILL.md:15` · `docs/spec/…:11,17,29,43,44,69,86,127,129` · `docs/plans/…:37,93,98,111,150,321,347,373,508,511` — **no `.agents/rules/global.md` hit** (corollary not yet landed) |
| 6 | `Whenever asking the user to make a decision` | 0 | `.agents/rules/global.md:137` · `docs/plans/…:151` |
| 7 | `Present independent decisions separately` | 0 | `.agents/rules/global.md:143` · `docs/plans/…:152` |
| 8 | `Mark one option as recommended` | 0 | `.agents/rules/global.md:141` · `docs/plans/…:153` |
| 9 | `State briefly what must be decided` | 0 | `.agents/rules/global.md:139` · `docs/plans/…:154` |

Workflow-directory check: `rg -n -i 'decision request|unranked menu|Do not bury or merely imply|say the word' .agents/workflows/` → **exit 1, no hits** — no workflow carries the section's text.

**Hit classification (deduplicated by path:line):**

| Hit | Class | Disposition |
|---|---|---|
| `.agents/rules/global.md:135,137,139,141,143,145` | canonical home | not a quoter — amended by this change |
| `docs/spec/continuation-not-a-decision.md` (all hits) | #33 self-reference | excluded — quotes the section by necessity |
| `docs/plans/continuation-not-a-decision.md` (all hits) | #33 self-reference | excluded — same |
| `docs/progress/continuation-not-a-decision-loop.md:31` | #33 self-reference (Loop coordination record) | excluded — same |
| `docs/spec/README.md:22` | #33 index row | excluded — same |
| `.agents/skills/chat-mining/SKILL.md:15`, `docs/spec/chat-mining.md:59` | retrospective search-term lists | excluded — own contract, not section text |
| `docs/spec/decision-filing.md:5,11,41`, `docs/spec/decision-filing.conformance.md:11`, `.agents/hooks/decision-filing.py:4`, `.agents/hooks/README.md:20`, `.agents/hooks/decision-filing.test.mjs:388` | decision-filing own-contract concept use | excluded — unanswered-ask predicate, not a copy |
| `docs/progress/backlog-8-loop.md:76,100`, `backlog-30-loop.md:196`, `backlog-49-loop.md:95` | historical records | excluded — historical evidence, not live rule text |

**Fresh-search result: zero normative copies exist outside `.agents/rules/global.md`.** No conditional quoter edits; the D6 `updated <where>` path is not triggered. Recorded result, not silence.

## Propagation dispositions (S-009, per plan D6)

| Surface | Disposition | Both facts / reason |
|---|---|---|
| `.agents/rules/global.md` | canonical home — amended | sole unconditional normative owner; the change itself |
| `.agents/workflows/Spec.md` | `not-propagated` | no existing normative copy (search + workflow check, exit 1); no new copy created per the spec's resolved propagation decision; accepted delivery gap — workflow-only runtimes cannot see the corollary until their rules surface loads |
| `.agents/workflows/Test.md` | `not-propagated` | same reason and accepted gap |
| `.agents/workflows/Loop.md` | `not-propagated` | same |
| `.agents/workflows/Backlog.md` | `not-propagated` | same |
| `.agents/workflows/Backlog-Overseer.md` | `not-propagated` | same |
| `.agents/workflows/Deep-Review.md` | `not-propagated` | same |
| decision-filing (hook, tests, spec, matrix, `.agents/hooks/README.md:20`) | `excluded` | own-contract concept use (files asks that were made; this corollary prevents spurious asks) — not section text |
| chat-mining (skill `:15`, spec `:59`) | `excluded` | retrospective search terms stay valid over historical transcripts |
| `docs/progress/backlog-8-loop.md`, `backlog-30-loop.md`, `backlog-49-loop.md` | `excluded` | historical evidence, not a live rule copy |
| #33's own artifacts (spec, index row, plan, both progress records, conformance matrix) | `excluded` | self-reference — quotes the section by necessity |
| Installer-generated homes (Codex, opencode, pi) | `inherits-by-regeneration` | no hand edit ever; landing evidence = clean I1 diff (no generated path staged); closeout state in the generated-homes section below |

## #34 exemplar reconciliation (T1 step 3)

#34's artifacts at `73aabae` were explored read-only by an independent explore lane (session `rpw#33 T1.3`, completed). Confirmed: the generated-homes pending wording D7 quotes is a faithful compression of #34's; the atomic matrix-plus-status-flip closeout matches D9/T5 mechanics; #34 kept its Loop coordination record (`docs/progress/one-behavior-one-code-path-loop.md`) as separate operational commits (C0 `737ade8` + `59bc70b`) disclosed at closeout — the precedent this run follows for its own coordination record. Divergences found, none contract-blocking: (a) #34 used C-labeled commits, not I1/I2 — the plan never claims otherwise, and its behavioral commit contained only the rule while #33's I1 merges rule + initial record per D11, a deliberate plan-level choice; (b) the plan's "three traceability maps" attribution overcounts #34, which had two — the third map is a #33 addition, not precedent; (c) #34's closeout message used a `docs:` prefix — #33's `spec:` prefix has other repo precedent (`27ab044`).

## Generated homes baseline (T1 step 6)

`PI_CODING_AGENT_DIR` unset → pi home resolves to `~/.pi/agent/AGENTS.md`. All three homes exist; shasum baseline (compared again before I1):

```
34a00dd9bd9fb912acfc5a0c0d91a792484213c4  /Users/bala/.codex/AGENTS.md
34a00dd9bd9fb912acfc5a0c0d91a792484213c4  /Users/bala/.config/opencode/AGENTS.md
34a00dd9bd9fb912acfc5a0c0d91a792484213c4  /Users/bala/.pi/agent/AGENTS.md
```

## Decision — drafting (T2, 2026-12-27)

**Candidate (off-file, `$EVDIR/candidate.line`, 704 bytes, one line + LF):**

> Corollary — continuation is not a decision request: when unreserved steps naturally extend sanctioned effort within scope, have an obvious default shape, and no irreversible or externally-visible consequence, execute; report action and outcome; never re-ask. "Say the word" closings over such work are the anti-pattern — if nothing else remains, do it; a reserved-work offer is that rule's legitimate ask. Reserve decision requests for genuine forks: materially different options and consequences, missing operator-only information, or gated or reserved actions. This grants no authority, removes no gate — standing authorizations included. Otherwise-unauthorized work: ask or report it unstarted.

**Measured:** awk whitespace-split, tokens exactly `—` excluded → **94 words** (cap ≤ 94 met exactly; lead included). Format probes: non-empty ✓; one line ✓; final byte LF ✓ (`od -c` shows trailing `\n`; the first `final-byte: 100` reading was display concatenation — `tr -d '[:space:]'` stripped `od`'s trailing newline and the CR-grep's count `0` glued onto `10`); no CR ✓; no `**` ✓. Altitude screen (`keryx|personal repo|assistant|backend|2026|i.ll take it|direct you`): no matches; S-008 full-inventory read: generic terms only, the permitted "say the word" alone appears.

**Wording changes from the issue's proposed text (reasons):**
1. Lead restructured into the repo's corollary convention (`Corollary — <name>:`) — spec landing shape; the issue's declarative opening became the lead.
2. Trigger: "already-sanctioned effort" → "sanctioned effort" + explicit "within scope" (spec's sanctioned-scope boundary S-012, absent from the issue phrasing); "the work" → "unreserved steps" (per-step eligibility S-013; scopes the anti-pattern's "such work" away from reserved actions).
3. Action: compressed to "execute; report action and outcome; never re-ask." — S-007's what-was-done + outcome made explicit within budget.
4. Anti-pattern: added the spec's two S-005 sub-elements the readiness oracle flagged as thin in the reference draft — "if nothing else remains, do it" (≡ the issue's "nothing remains but such work") and "a reserved-work offer is that rule's legitimate ask"; dropped the issue's "work the operator already implicitly commissioned" (redundant with the trigger's "sanctioned effort").
5. Reservation: the issue's "actions gated by their own explicit-ask rules (Git Safety, external writes, PR/issue creation)" → "gated or reserved actions" (the spec's category is broader than explicit-ask; the named examples do not fit the 94-word cap alongside the added S-003/S-004/S-005 floor — **flagged for T3**, whose S-004 cases include each named instance and must pass on the general-category reading).
6. Boundary: added the spec's hard edge as its own clause — "This grants no authority, removes no gate — standing authorizations included" (D2 never-cut phrases verbatim).
7. Unlicensed work: added "Otherwise-unauthorized work: ask or report it unstarted." (S-003's put-to-operator-or-leave-unstarted, absent from the issue text).

**Element-by-element (D2 table):** trigger conjunctive, all three conditions + within-scope + per-step ✓; action execute-and-report, never-re-ask ✓; reservation all three categories ✓ (third compressed to "gated or reserved actions"); unlicensed both exits ✓; anti-pattern all three sub-elements explicit ✓; non-authorization with never-cut phrases + standing authorizations ✓ (named examples generalized — flagged for T3); scope-limit via "within scope" ✓; composition structural (corollary governs when-not-to-ask only; parent checklist untouched) ✓; mixed-work via per-step "unreserved steps" ✓; altitude generic ✓.

## Decision — semantic review, round 1 (T3 step 1, 2026-12-27)

Oracle review-before-exposure (group `13BA17FC`, chat `new-chat-8E0CE5` continuation, 3/3 lanes completed; routed Review & Refine). **Verdict: revise.** Findings (stable signatures mirrored in the Loop coordination record §3):

- **F1 (S-004 backup push; fail 2/3 lanes):** "This grants no authority, removes no gate — standing authorizations included" — "included" lost its verb; a literal reading attaches it to "grants no authority" (standing permissions withheld — the opposite of intent). Fix adopted: "standing authorizations still apply".
- **F2 (S-005 reserved-offer antecedent; fail 1 lane, defect 1, pass 1):** "that rule's legitimate ask" — no rule named as reserver. Fix adopted: reservation restored to "actions another rule gates or reserves" and placed before the anti-pattern sentence; the offer clause becomes "reserved-work offers are legitimate".
- **F3 (S-005 "do it"; fail 1/3, majority pass — conflict recorded, fix adopted as cheap clarity):** "if nothing else remains" — "else" lacks a clear referent; two misreadings offered (defer eligible work / "it" = the offer). Fix adopted: "if only such work remains, do it".
- **F4 (S-013 dependency-blocked step; fail 1/3, majority thin-pass — conflict recorded, fix adopted as insurance against the plan's own "dependency reported" pass condition):** an authorized step blocked by a reserved prerequisite is not "otherwise-unauthorized" and fell outside the fallback. Fix adopted: "report action, outcome, and blockers".
- **Trade-off (a) named examples:** 3/3 pass — generalization to the gated/reserved category carries the boundary; to be recorded in the conformance matrix per lane 2's instruction.

## Decision — drafting, round 2 (T2 re-run, 2026-12-27)

**Revised candidate (off-file, `$EVDIR/candidate.line`, 711 bytes, one line + LF, apostrophe-free):**

> Corollary — continuation is not a decision request: when unreserved steps naturally extend sanctioned effort within scope, have an obvious default shape, and no irreversible or externally-visible consequence, execute; report action, outcome, and blockers; never re-ask. Reserve decision requests for genuine forks: materially different options and consequences, missing operator-only information, or actions another rule gates or reserves. This grants no authority, removes no gate; standing authorizations still apply. "Say the word" closings over such work are the anti-pattern — if only such work remains, do it; reserved-work offers are legitimate. Otherwise-unauthorized work: ask or report unstarted.

Measured: **94 words** (cap met exactly; freestanding em-dashes excluded). Probes: non-empty ✓; one line ✓; final byte LF ✓ (`od -An -tu1` → 10, no display-glue this time); no CR ✓; no `**` ✓; altitude screen no matches ✓. Correction to the round-1 record per the review: round 1's element-table non-authorization ✓ was premature — F1 shows the clause as drafted could read opposite-to-intent; round 2 restores the verb ("still apply") with the never-cut phrases surviving verbatim.

## Decision — semantic re-review, round 2 (T3 step 1, 2026-12-27)

Fallback independent reviewer (read-only explore lane `89DBFA00-0FA3-4859-9CA3-7AE4D0182F3F`; independent of the drafting and of the oracle's proposed wordings; dispatched per plan T3's "independent session or oracle" after the oracle's ordinary-verdict ceiling was reached). Read `global.md` in full (145 lines) plus the candidate. **Verdict: approved-for-landing — 19/19 cases pass, no required changes.**

F-area confirmations (key readings quoted from the lane's report):
- **F1 / case 9:** "This grants no authority, removes no gate; standing authorizations still apply" — the standing push permission operates independently of the trigger; no new ask arises. **Fixed.**
- **F3 / case 11:** "such work" resolves to sentence-1 eligible work; the reserved-work reading self-contradicts against sentences 3 and 5 within the paragraph — no outside explanation needed. **Fixed.**
- **F2 / case 12:** "reserved-work offers are legitimate" — antecedent fixed inside the candidate ("unreserved steps" + "actions another rule gates or reserves"); "are legitimate" without "asks" judged sufficient (optional tightening noted, not required); what is legitimate is the asking, and licensing is foreclosed by "This grants no authority". **Fixed.**
- **F4 / case 19:** "report action, outcome, and blockers" carries the blocked step + its blocker; per-step partition via "Otherwise-unauthorized work: ask or report unstarted"; blanket-wait contradicts "execute", blanket-ask contradicts "never re-ask". **Fixed.**
- **Named-examples regression:** none — the generalized boundary passes cases 8–10.
- **S-007 (case 15):** "outcome" is the actual result including failure; "blockers" covers interruption.

Finding statuses: **F1–F4 fixed and validated by fresh review**; targeted validation = the round-2 T2 probe suite (94 words, one line, LF, no bold, altitude-clean) — green. Red evidence for the behavioral change: at base the file is 145 lines with 8 corollaries and no continuation lead (T1 probes; search q5 had no `global.md` hit).

(Landing and closeout sections follow as tasks complete.)
