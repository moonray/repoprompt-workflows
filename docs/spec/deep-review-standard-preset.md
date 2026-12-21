# Spec: Deep-Review Standard preset review step (rpw#32)

## Context

#19's live probes (merged to main as 7df1869..18a5235; matrix passed) established that the direct single-lane `ask_oracle` override does not exist: a model override swaps lane-1 primary only and never yields a single-lane consultation. `model-routing`'s SKILL.md and its conformance row are already clean (lane-verified grep). Residue: `.agents/workflows/Deep-Review.md`'s **Standard preset** still prescribes the disproven form — "one single-lane `ask_oracle` review (Review & Refine pick, per `model-routing`'s lane economy) over the diff summary" (~line 56).

## Mission

The Standard preset's review step names the real consultation mechanism, consistent with `model-routing`'s current lane economy.

## Scenarios

### S-001 — Standard preset review step reflects the real consultation shape
- **Given** `.agents/workflows/Deep-Review.md`, Standard preset bullet
- **When** the review step is read
- **Then** it prescribes a full-group `ask_oracle` review over the diff summary, naming the lane-1 primary swap as the only override form
- And it contains no "single-lane" advice
- And a repo-wide grep for the disproven advice form (`single-lane` within the ask_oracle review-step context, "Review & Refine pick") returns no workflow hits

## Proposed Surface

- `.agents/workflows/Deep-Review.md` — Standard preset bullet, review-step sentence only. No other section of the file changes.

## Open Questions

None.
