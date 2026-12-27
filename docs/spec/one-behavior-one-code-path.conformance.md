# Conformance — One Behavior, One Code Path

- **Spec:** `docs/spec/one-behavior-one-code-path.md` (blob `903516b1d5146d9981907f4da8a5dbcddb342ad8`, verified at contract commit `c760699` and in worktree)
- **Implementation:** commits `478777e` (C2a record), `55d34cb` (C1 rule), `55871d2` (C2b landing evidence), `59bc70b` (coordination advance), C3 (this matrix + status flips) on branch `backlog/34-one-behavior-one-code-path`, base `bff00d4`
- **Audited:** every scenario (S-001–S-012), every Proposed Surface element (7 corollary-bullet elements, 3 disposition surfaces, 5 changed-artifact rows), Goals 1–3, Constraints, Non-Goals, and the buy/reuse-first scan record
- **Method:** structural probes (git diff/numstat/cmp/wc/sed/grep, recorded in `docs/progress/backlog-34-loop.md`), semantic counterexample review (8-case table), discovery searches (fresh + post-landing, invocation-bound), distribution evidence (home-free diff + pending rows), independent oracle review (3-lane group `D0CE334D`, unanimous value-conformance)
- **Status:** Conformed — `unreconciled: []`

## Matrix

| Item | Status | Evidence | Note |
|---|---|---|---|
| G1 corollary lands naming the discipline | Conformed | `.agents/rules/global.md:60` (C1 `55d34cb`): obligation + defect + remedy clauses present | Single-routine routing with full effect ownership; entry-point-keyed choices named divergence defect; deletion remedy |
| G2 convention altitude | Conformed | S-007/S-008 rows below; oracle group `D0CE334D` value-conformance unanimous | No consumer specifics, no interface/stack presumption |
| G3 propagation dispositions decided + recorded | Conformed | `docs/progress/backlog-34-loop.md` propagation-dispositions table + generated-homes rows | S-009–S-011 evidence below |
| S-001 one-bullet diff, byte-restorable | Conformed | numstat vs `bff00d4` = `1 0`; neighbors :59/:60/:61 = Reuse / new / Net; `sed '60d'` restores base bytes (cmp rc=0, 29030=29030) | Entire global.md diff is exactly the one added line |
| S-002 obligation: single routine owning every effect | Conformed | landed words "route same-state-change entry points through one shared routine owning every required effect"; semantic table row S-002 | Shared code without ownership does not satisfy |
| S-003 defect: entry-point-keyed effect selection + drift | Conformed | "entry-point-keyed choices that skip any … silently fork the behavior"; semantic rows S-003/S-006 | Location-agnostic "choices", not only flags/arguments |
| S-004 remedy: delete, never per-site updates | Conformed | "delete them, never update each"; companion case rejected by ownership clause | Text never prescribes updating each choice |
| S-005 distinct operations out of scope | Conformed | "same-state-change" trigger; semantic row S-005 (preview/dry-run, no-op reconciliation) | No explicit exception text needed |
| S-006 compression retains source defect class | Conformed | semantic row S-006: shared routine + caller-selected skip → defect identified, deletion = fix | No incident specifics named |
| S-007 no consumer specifics survive | Conformed | denied-terms sweep re-run: only `ui`-containing token is `required` (false positive); manual read decisive; oracle-conformed | Incident inventory (panel, button, outside click, Escape, restore-on-load, identifiers) absent |
| S-008 no interface or stack presumption | Conformed | semantic row S-008: CLI/API/scheduler dismissal case reads verbatim | Entry points / routine / effects / choices only |
| S-009 four workflow dispositions recorded | Conformed | `backlog-34-loop.md` propagation table: Spec, Test, Loop, Deep-Review each `not-propagated` with BOTH facts (zero inlines today + accepted delivery gap); Backlog/Backlog-Overseer rows for completeness | Each is a decision with reason, not bare observation |
| S-010 fresh search re-verifies surface | Conformed | `backlog-34-loop.md` fresh-search table (10 queries, per-query exits, path:line hits, every hit dispositioned) + invocation-bound post-landing recheck (12 queries, exits, per-file counts; workflows exit 1) | No-copy finding explicit, never silence |
| S-011 generated homes inherit without hand edits | Conformed | landing: diff vs `bff00d4` contains no generated home/installer/managed file; closeout: three `inherits-by-regeneration` rows `pending` with reason + remaining action (permitted branch) | No unobserved regeneration claimed as done; symlink source-visibility recorded as such |
| S-012 relocated divergence still barred | Conformed | "choices … wherever made"; semantic row S-012 (identity passed in, routine branches = still defect) | Defect noun is "choices", never only "flags" |
| Surface: Position | Conformed | line 60, immediately after Reuse-before-create (:59) | S-001 evidence |
| Surface: Shape | Conformed | one `Label: normative text` bullet; whole-line `wc -w` = 34 ≤ 34 cap; no sub-list/narrative/heading; 0 em-dashes | At sibling cap like the Economy bullet |
| Surface: Obligation clause | Conformed | quoted in S-002 row | — |
| Surface: Defect clause | Conformed | quoted in S-003/S-012 rows | — |
| Surface: Remedy clause | Conformed | quoted in S-004 row | — |
| Surface: Boundary | Conformed | "same-state-change" trigger | — |
| Surface: Entry-point terms | Conformed | interface-neutral, consumer-free (S-007/S-008) | Parenthetical generalized away per constraint |
| Surface: disposition records — four workflows | Conformed | S-009 row | `not-propagated` + both facts each |
| Surface: disposition records — other quoters | Conformed | every search hit dispositioned (`excluded` with class-level reasons; canonical `updated`) | `docs/spec/README.md:21` index row excluded as run's own |
| Surface: disposition records — generated homes | Conformed | `inherits-by-regeneration`, no hand edit ever; pending closeout recorded | S-011 row |
| Artifact: spec + index row | Conformed | spec landed by spec run; `docs/spec/README.md:21` row exists, status flipped `active` in C3 | — |
| Artifact: `global.md` edit | Conformed | C1 `55d34cb`, one added line, nothing else | S-001 |
| Artifact: change records | Conformed | `docs/progress/backlog-34-loop.md` (C2a/C2b/C3) carries dispositions, search queries + results | S-009–S-011 |
| Artifact: workflow files (conditional) | Conformed | row stays empty — all four workflows `not-propagated`; no workflow file touched (diff vs `bff00d4` names none) | Conforms by staying empty per spec |
| Artifact: conformance matrix | Conformed | this file, landed in C3 | — |
| Constraints: insertion point / baseline / cap / altitude / amendment / naming freedom / propagation decision / evidence re-verification | Conformed | T1 baseline probes (section 54–63 pinned, counts 32/23/29/34); D1 candidate within all constraints; landing is the compressed corollary per amendment authorization; spec-time search re-run at implementation | `backlog-34-loop.md` contract identity + landing-wording sections |
| Non-Goals (none violated) | Conformed | no new section/heading; no consumer-workspace change; no vendored-skill edit; no generated-home hand edit; no enforcement tooling; no implementation code; no first-ever inline | whole change-set vs `bff00d4` = rule + docs records only |
| Buy/reuse-first scan record | Conformed | vacuous gate recorded honestly in the spec itself; nothing in scope changed that assessment | — |
| User-testing closeout item | N/A (recorded, not skipped) | rules-text change, no user-facing/frontend surface; brief `user_testing: tool none` | Recorded with reason per spec D7 |

## Coverage proof

**audited:** [G1, G2, G3, S-001, S-002, S-003, S-004, S-005, S-006, S-007, S-008, S-009, S-010, S-011, S-012, Surface.Position, Surface.Shape, Surface.Obligation, Surface.Defect, Surface.Remedy, Surface.Boundary, Surface.EntryPointTerms, Surface.Dispositions.Workflows, Surface.Dispositions.OtherQuoters, Surface.Dispositions.GeneratedHomes, Artifact.SpecAndIndexRow, Artifact.GlobalMdEdit, Artifact.ChangeRecords, Artifact.WorkflowFilesConditional, Artifact.ConformanceMatrix, Constraints (all eight auditable constraint items), Non-Goals, BuyReuseScanRecord, UserTestingCloseoutItem]

**unreconciled:** []

## Notes

- Evidence commands and outputs live in `docs/progress/backlog-34-loop.md` (fresh search, landing wording, rechecks, home dispositions) and `docs/progress/one-behavior-one-code-path-loop.md` (Loop coordination, oracle groups `2898E805` readiness and `D0CE334D` final review).
- S-011 conforms on the spec-permitted recorded-pending branch: landing half proven by the home-free diff; regeneration pending with reason and exact remaining action (authorized installer run + per-home read-back).
- The D6 status flips (spec frontmatter + `docs/spec/README.md` #34 row) land atomically with this matrix in the same commit; byte-proof recorded in `backlog-34-loop.md`.
