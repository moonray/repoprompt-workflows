# Plan: deep-review-standard-preset (rpw#32)

Base: `backlog/32-deep-review-standard-preset` @ 18a5235. Spec: `docs/spec/deep-review-standard-preset.md`.

## Tasks (ordered)

1. **Reword** the Standard preset review sentence in `.agents/workflows/Deep-Review.md` (~line 56) to the real mechanism: a full-group `ask_oracle` review over the diff summary, with the lane-1 primary swap named as the only override form. One sentence; no other edits in the file.
2. **Verify**: repo-wide grep for the disproven advice form — `single-lane` in the review-step context and `Review & Refine pick` — returns zero workflow hits; the new sentence's mechanism matches `model-routing` SKILL.md's current lane-economy wording (quote both in evidence).
3. **Record** grep outputs and the before/after sentence in the loop progress doc. No test additions (doc-only change; the deterministic grep is the locking check).

## Risks / rollback

Doc-only, one commit on the issue branch; revert that commit if the wording is rejected.

First safe task: 1 (isolated single-sentence edit).
