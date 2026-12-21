# Conformance: deep-review-standard-preset (rpw#32)

- **Spec:** `docs/spec/deep-review-standard-preset.md` (blob `966d8a212e09b6ad96ee0658772c86aeb0773158`)
- **Implementation:** commit `af27e80` on `backlog/32-deep-review-standard-preset` (parent / implementation base `06f9f6e`)
- **Audited:** 2026-12-21, Loop lineage 32 epoch E1 (progress: `docs/progress/backlog-32-loop.md`)

## Matrix

| section | item | status | evidence | note |
|---|---|---|---|---|
| Context | residue described (Deep-Review.md ~56 disproven form) | Conformed (as background) | Baseline grep 2026-12-21 recorded verbatim in progress doc: pre-edit hit at `Deep-Review.md:56`; removed by `af27e80` | Informational section; establishes the defect being fixed |
| Mission | review step names the real consultation mechanism, consistent with `model-routing`'s current lane economy | Conformed | `.agents/workflows/Deep-Review.md:56` post-`af27e80`: "one full-group `ask_oracle` review over the diff summary — every configured lane answers, and the only override form is the lane-1 primary swap (`ask_oracle`'s `model` override, new conversation only), per `model-routing`'s lane economy." Quote-match vs `model-routing/SKILL.md` L20/L34/L36/L37 in progress doc § Mechanism quote-match | Each clause anchors to a verbatim SKILL.md line; full-group/override non-exclusivity preserved |
| Scenarios | S-001(a) Then: prescribes a full-group `ask_oracle` review over the diff summary | Conformed | Same sentence, `Deep-Review.md:56` | — |
| Scenarios | S-001(b) Then: names the lane-1 primary swap as the only override form | Conformed | Same sentence: "the only override form is the lane-1 primary swap (`ask_oracle`'s `model` override, new conversation only)" | Matches SKILL.md L36 lead-lane override definition |
| Scenarios | S-001(c) Then: contains no "single-lane" advice | Conformed | `grep -rn "single-lane" .agents/workflows/` → zero hits (exit 1), verbatim in progress doc § Green record | RED→GREEN: baseline had exactly 1 hit (the residue line) |
| Scenarios | S-001(d) Then: repo-wide grep for the disproven advice form returns no workflow hits | Conformed | CHECK 1: `single-lane` in workflows = 0. CHECK 2: `Review & Refine pick` in `.agents/` → sole residual `model-routing/SKILL.md:36`, a correct-mechanism usage outside workflows; workflow hits = 0 | Spec scopes the predicate to workflow hits — satisfied. The orchestration brief's stricter `.agents/`-wide zero-hit expectation is unsatisfiable without an out-of-scope skill edit → escalated as finding F-01 (progress doc), not a spec divergence |
| Proposed Surface | `Deep-Review.md` Standard preset bullet, review-step sentence only; no other section changes | Conformed | `git show af27e80 --stat`: 1 file, 1 insertion(+), 1 deletion(-); diff = exactly the review-step clause swap (full diff read end-to-end, progress doc § CHECK 4) | Single-sentence surface held; vendored markers untouched (line 56 outside BEGIN(93)/END(280)) |
| Open Questions | none declared | Conformed (vacuous) | Spec: "None." | Nothing to reconcile |

## Coverage proof

- **audited:** [Context, Mission, S-001 Then-clauses a–d, Proposed Surface (file + sentence-only scope), Open Questions]
- **unreconciled:** `[]` — no Diverged, no Not-built.

Every scenario and Proposed Surface element in the spec was checked against the implementation with recorded evidence; nothing was silently dropped.
