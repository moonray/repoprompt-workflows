---
title: RPCE Tool Gotchas Skill — Conformance
issue: none
spec: rpce-tool-gotchas.md
audited: 2026-12-20
---

# RPCE Tool Gotchas Skill — Conformance Matrix

Implementation audited: `.agents/skills/rpce-tool-gotchas/SKILL.md` (guidance artifact; evidence = section/line citations), verified present on disk and symlinked into both runtime discovery dirs (`~/.claude/skills/`, `~/.agents/skills/`).

## Matrix

| Section | Item | Status | Evidence | Note |
|---|---|---|---|---|
| Goals | G1–G2 proactive trigger + Bash-first routing | Conformed | `SKILL.md:3` (description), `SKILL.md:10–14` | description demands proactive triggering ("not only after errors"); §1 Do-rule names heredoc/anchored-python with read-back |
| Goals | G3 boundary error ≠ missing file | Conformed | `SKILL.md:14` | "the failure reads as 'file does not exist' and invites recreating content that was never lost, or losing content that was never written" |
| Goals | G4 read-back is the state of record | Conformed | `SKILL.md:20` | "Treat the read-back, not the edit tool's success message, as the state of record" + cheapest-syntax-check list |
| Goals | G5 repair from observed state + full re-verify | Conformed | `SKILL.md:18, 20` | compounding-defects rationale; §2 now instructs the repair + required full-suite re-run ("not a priced option") |
| Goals | G6 shared-checkout staged-set commits | Conformed | `SKILL.md` §3 (`:26`) | staged-set check, explicit staging of untracked files, SHAs observed before citing |
| Goals | G7 CLI identity + absence discipline | Conformed | `SKILL.md:3` (description), `SKILL.md` §4 (`:32–40`) | rpce-cli surface enumerated (`chat "…" --new`, `-w <id>`, `--launch-app`, `workspace list`); "check name variants first" in the trigger |
| Goals | G8 shared-checkout state re-verification + isolation + issue-context | Conformed | `SKILL.md` §3 (`:28`) | branch/HEAD re-check before any write; per-session worktrees for concurrent sessions; issue comments + recent `git log` before diagnosing |
| Goals | G9 single-term history search | Conformed | `SKILL.md:3` (description), `SKILL.md` §5 (`:42–46`) | literal-substring matching named, boolean non-interpretation called out, single-term discipline for alternatives |
| Goals | G10 strand claims verify by content diff | Conformed | `SKILL.md` §3 (`:26`) | unmerged-SHA counts named as false-strand sources; content diff required before stranded/merge claims |
| Goals | G11 ledger-race message discipline | Conformed | `SKILL.md` §3 (`:30`) | re-read item before committing; messages claim only observed mutations; raced claims amended |
| Non-Goals | No editing of app-managed files | Conformed | `SKILL.md` (whole body) | no instruction anywhere to edit managed files; the skill itself was created by re-homing per the Externally Managed Files rule |
| Constraints | Runtime-generic, provenance-free | Conformed | `SKILL.md:8`, `SKILL.md:32–40`, `SKILL.md:42–46` | provenance line cites incidents generically; §4/§5 bodies carry only generalized mechanics (dead name, managed-copy version lag, variant-check protocol; substring matching, zero-result retry) — no workspace names, session IDs, or incident dates |
| Constraints | Five facts only | Conformed | `SKILL.md` §1–§5 | five numbered sections; §3 admitted on three incidents (2026-10-11 mining) with collision additions admitted on the 2026-11-09 sweep's recurring multi-workspace collision class; §4 admitted on two incidents; §5 admitted on two independent sweep probes — meets the more-than-one-incident bar recorded in the spec |
| Scenarios | S-001 out-of-root plan routes through Bash | Conformed | `SKILL.md:14` | Bash-first, read-back verified, "no workspace-tool attempt precedes" implied by "Don't first try the workspace tool" |
| Scenarios | S-002 boundary error is not data loss | Conformed | `SKILL.md:14` | both failure-misreadings named (recreate-what-wasn't-lost; assume-what-wasn't-written) |
| Scenarios | S-003 read-back is the state of record | Conformed | `SKILL.md:20` | re-read changed regions + syntax check before the next file or conclusion |
| Scenarios | S-004 partial outcomes repaired from observed state | Conformed | `SKILL.md:18, 20` | duplicate definition / partial write / premature reference enumerated; repair against observed state + full-suite re-run required in §2 |
| Scenarios | S-005 shared-checkout commits from verified staged set | Conformed | `SKILL.md` §3 (`:26`) | `git diff --cached --stat` + staged-list confirm before commit; untracked staged explicitly; SHA-citation rule |
| Scenarios | S-006 CLI identity and absence discipline | Conformed | `SKILL.md` §4 (`:32–40`) | uses rpce-cli with the full spawn/bind surface; failed lookup under one name triggers variant + docstring/config check before any absence conclusion |
| Scenarios | S-007 shared-checkout writes re-verify state, concurrent work isolates | Conformed | `SKILL.md` §3 (`:28`) | branch/HEAD re-verified before writes; per-session worktrees for concurrent sessions; latest issue comments + recent `git log` before diagnosing an allegedly active issue |
| Scenarios | S-008 history searches are single-term | Conformed | `SKILL.md` §5 (`:42–46`) | one literal term per query; multi-term results never trusted (false negative/false positive both named) |
| Scenarios | S-009 strand claims verify by content diff | Conformed | `SKILL.md` §3 (`:26`) | byte-identical content = already landed; "to be safe" merges called noise |
| Scenarios | S-010 ledger-state races verified at commit time | Conformed | `SKILL.md` §3 (`:30`) | re-read before commit; observed-mutation-only messages; amend-on-race |
| Scenarios | S-011 installs from verified official sources | Conformed | `SKILL.md` §6 (`:52–56`) | official-source-only Do; harvested link named as the trap |
| Scenarios | S-012 worktree-bound reviews carry own diff packet | Conformed | `SKILL.md` §7 (`:58–62`) | self-contained packet (worktree range diff, explicit attach), verify-what-was-seen; #42 dependency named |
| Scenarios | S-013 dispatch errors trigger silent-runner probe | Conformed | `SKILL.md` §8 (`:64–68`) | probe (list_sessions by name + git log fingerprint) before retry/inlining; reconstruct-not-redo |
| Scenarios | S-014 detached dispatches record recovery fingerprint | Conformed | `SKILL.md` §8 (`:68`) | tripwire: session name + commit fingerprint recorded on the tracking item at dispatch time |
| Proposed Surface | Description triggers | Conformed | `SKILL.md:3` | all trigger families present (out-of-root failure/plan; chained edits over fresh files; shared-checkout writes/commits/issue diagnosis; shell/scheduled chat control; CLI-existence questions; single-term history search), pushy per skill-creator guidance |
| Proposed Surface | Five operational rules §1–§5 | Conformed | `SKILL.md:10–14` (§1), `:16–20` (§2), `:22–30` (§3), `:32–40` (§4), `:42–46` (§5) | each rule's Do-behavior matches its spec scenario (S-001/S-003, S-003, S-005/S-007/S-009/S-010, S-006, S-008 respectively) |

## Coverage

audited: Goals 1–11, Non-Goals (3), Constraints (2), Scenarios S-001–S-010, Proposed Surface (2 items)
unreconciled: []
