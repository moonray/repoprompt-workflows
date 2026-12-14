---
title: RPCE Tool Gotchas Skill — Conformance
issue: none
spec: rpce-tool-gotchas.md
audited: 2026-12-14
---

# RPCE Tool Gotchas Skill — Conformance Matrix

Implementation audited: `.agents/skills/rpce-tool-gotchas/SKILL.md` (guidance artifact; evidence = section/line citations), verified present on disk and symlinked into both runtime discovery dirs (`~/.claude/skills/`, `~/.agents/skills/`).

## Matrix

| Section | Item | Status | Evidence | Note |
|---|---|---|---|---|
| Goals | G1–G2 proactive trigger + Bash-first routing | Conformed | `SKILL.md:3` (description), `SKILL.md:10–14` | description demands proactive triggering ("not only after errors"); §1 Do-rule names heredoc/anchored-python with read-back |
| Goals | G3 boundary error ≠ missing file | Conformed | `SKILL.md:14` | "the failure reads as 'file does not exist' and invites recreating content that was never lost, or losing content that was never written" |
| Goals | G4 read-back is the state of record | Conformed | `SKILL.md:20` | "Treat the read-back, not the edit tool's success message, as the state of record" + cheapest-syntax-check list |
| Goals | G5 repair from observed state + full re-verify | Conformed | `SKILL.md:18, 20` | compounding-defects rationale; "repairing three stacked defects costs a full verification re-run" |
| Goals | G6 shared-checkout staged-set commits | Conformed | `SKILL.md` §3 (`:22–26`) | staged-set check, explicit staging of untracked files, SHAs observed before citing |
| Goals | G7 CLI identity + absence discipline | Conformed | `SKILL.md:3` (description), `SKILL.md` §4 (`:30–38`) | rpce-cli surface enumerated (`chat "…" --new`, `-w <id>`, `--launch-app`, `workspace list`); "check name variants first" in the trigger |
| Non-Goals | No editing of app-managed files | Conformed | `SKILL.md` (whole body) | no instruction anywhere to edit managed files; the skill itself was created by re-homing per the Externally Managed Files rule |
| Constraints | Runtime-generic, provenance-free | Conformed | `SKILL.md:8`, `SKILL.md:30–38` | provenance line cites incidents generically; §4 body carries only generalized mechanics (dead name, managed-copy version lag, variant-check protocol) — no workspace names, session IDs, or incident dates |
| Constraints | Four facts only | Conformed | `SKILL.md` §1–§4 | four numbered sections; §3 admitted on three incidents (2026-10-11 mining); §4 admitted on two incidents (2026-10-22 backlog investigation's wrong-name negative probe; 2026-12-14 absence incident) — meets the more-than-one-incident bar recorded in the spec |
| Scenarios | S-001 out-of-root plan routes through Bash | Conformed | `SKILL.md:14` | Bash-first, read-back verified, "no workspace-tool attempt precedes" implied by "Don't first try the workspace tool" |
| Scenarios | S-002 boundary error is not data loss | Conformed | `SKILL.md:14` | both failure-misreadings named (recreate-what-wasn't-lost; assume-what-wasn't-written) |
| Scenarios | S-003 read-back is the state of record | Conformed | `SKILL.md:20` | re-read changed regions + syntax check before the next file or conclusion |
| Scenarios | S-004 partial outcomes repaired from observed state | Conformed | `SKILL.md:18, 20` | duplicate definition / partial write / premature reference enumerated; verification re-run priced |
| Scenarios | S-005 shared-checkout commits from verified staged set | Conformed | `SKILL.md` §3 (`:22–26`) | `git diff --cached --stat` + staged-list confirm before commit; untracked staged explicitly; SHA-citation rule |
| Scenarios | S-006 CLI identity and absence discipline | Conformed | `SKILL.md` §4 (`:30–38`) | uses rpce-cli with the full spawn/bind surface; failed lookup under one name triggers variant + docstring/config check before any absence conclusion |
| Proposed Surface | Description triggers | Conformed | `SKILL.md:3` | all trigger families present (out-of-root failure/plan; chained edits over fresh files; shared checkouts; shell/scheduled chat control; CLI-existence questions), pushy per skill-creator guidance |
| Proposed Surface | Four operational rules §1–§4 | Conformed | `SKILL.md:10–14` (§1), `:16–20` (§2), `:22–26` (§3), `:30–38` (§4) | each rule's Do-behavior matches its spec scenario (S-001/S-003, S-003, S-005, S-006 respectively) |

## Coverage

audited: Goals 1–7, Non-Goals (3), Constraints (2), Scenarios S-001–S-006, Proposed Surface (2 items)
unreconciled: []
