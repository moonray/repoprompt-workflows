# Conformance — opencode/pi rules-loading parity (rpw#25)

- **Spec:** `docs/spec/opencode-pi-rules-parity.md` @ `1550ae6` (blob `5570807c`) — the tuple the oracle approved
- **Implementation:** `scripts/install.sh` (`generate_runtime_rules` + opencode/pi call sites) @ `71e52f6` + review fix @ `4859388`; `.agents/hooks/README.md` runtime-support section @ `71e52f6`; findings record `docs/progress/backlog-25-loop.md`
- **Audited:** 2026-12-21 (Loop lineage 25, epoch E1)
- **Method:** each Mission clause, scenario, Proposed Surface element, and Non-goal mapped to its realization, with live-probe/docs evidence for the investigation scenarios and fixture-run evidence for the installer guarantees; evidence excerpts recorded verbatim in `docs/progress/backlog-25-loop.md` (Findings record + Validation log).

## Matrix

| Section | Item | Status | Evidence | Note |
|---|---|---|---|---|
| Mission | opencode carries a documented/live-tested answer | Conformed | Findings record (progress doc): live probe v2.2.5 + storage `instruction_blob` forensics + opencode.ai docs (accessed 2026-12-21) — rules dirs never assembled; global `~/.config/opencode/AGENTS.md` loads | Both halves: method named, outcome precise |
| Mission | pi carries a documented/live-tested answer | Conformed | Findings record: repo-wiring grep (0 hits) + keryx AGENTS.md deferral cite + pi docs (agent-dir/cwd/parents context files; no rules-dir mechanism; accessed 2026-12-21) | Native discovery evidenced, not inferred from wiring absence |
| Mission | real gap wired into install.sh with usual guarantees, or non-goal with reason | Conformed | Both runtimes wired: `scripts/install.sh` `generate_runtime_rules` call sites (`~/.config/opencode/AGENTS.md`, `${PI_CODING_AGENT_DIR:-$HOME/.pi/agent}/AGENTS.md`); guarantees fixture-proven (Validation log) | Family guarantees: idempotent, backup-first (byte-exact `.bak`), dry-run non-mutation (snapshot diff), no duplicate entries, conflict-not-clobber, uninstall removes only owned files |
| S-001 | opencode answer names method + observed outcome | Conformed | Method: live marker probe (temp HOME) + storage forensics + cited docs. Outcome: `~/.agents/rules/` → no native mechanism; global AGENTS.md → loads (mechanism + path); `instructions` array → hangs v2.2.5 on macOS (3/3) | Verbatim evidence in Findings record |
| S-002 | pi answer, both halves evidenced | Conformed | (a) deferral cited + installer grep 0 hits; (b) pi docs cited — context files from agent dir/cwd/parents only | Probe imprecision (SYSTEM.md classification) noted in progress; outcome unaffected |
| S-003 | wiring for runtime with workable mechanism our homes don't load | Conformed | `generate_runtime_rules` (@ `71e52f6`, fix @ `4859388`): shared generator, marker `repoprompt_managed: true`, conflict policy, uninstall | Codex behavior preserved (review-verified; sole output delta: python3-skip message names the actual target — accepted, more accurate) |
| S-003 | non-goal/no-gap note for no-mechanism or already-loading runtimes | Conformed | `.agents/hooks/README.md` "Rules-loading parity per runtime (#25)": Claude Code documented as native rules-dirs (no wiring shipped); Codex documented as generated (#23, retained) | No wiring shipped where evidence said "loads already" (Claude Code) |
| S-003 | outcome matches evidence per runtime; rule applies identically to opencode and pi | Conformed | opencode + pi both wired (gap + mechanism); Claude Code untouched; diff touches no hooks/skills/workflows | Symmetric treatment per revised S-003 |
| S-004 | findings record under docs/progress/ + issue-links convention | Conformed | `docs/progress/backlog-25-loop.md` Findings record (method/evidence/outcome per runtime); metadata `issue: moonray/repoprompt-workflows#25` matches the convention used by sibling lane docs | Committed with implementation evidence |
| Surface | `docs/progress/backlog-25-loop.md` | Conformed | Exists, committed (`71e52f6`+) | Lane progress + findings record |
| Surface | `scripts/install.sh` conditional wiring | Conformed | Shipped only because S-003's evidence demanded it (both runtimes = confirmed gap + workable mechanism) | `bash -n` PASS; zero stale references |
| Surface | `.agents/hooks/README.md` runtime-support section | Conformed | New `### Rules-loading parity per runtime (#25)` subsection | Review-verified accurate vs code and spec |
| Surface | `docs/spec/opencode-pi-rules-parity.md` + `.conformance.md` | Conformed | Spec @ `1550ae6`; this matrix | Matrix is this artifact |
| Non-goals | no new runtime integrations beyond rules parity | Conformed | Diff: install.sh + hooks README section only; no hooks/skills/workflow changes | Verified on `1550ae6..4859388` |
| Non-goals | no pi hooks/`.ts` extension work | Conformed | pi involvement is exactly the generated `AGENTS.md` rules file | Extension surface untouched |
| Open Questions | none declared | Conformed | n/a — both outcomes were pre-pinned; the pi native-mechanism branch resolved as "gap → wire" | — |

## Coverage proof

- **audited:** Mission (3 clauses), S-001, S-002, S-003 (all four And-clauses), S-004, Proposed Surface (5 elements), Non-goals (2), Open Questions — every section and item in the spec.
- **unreconciled:** `[]`

## Notes (not unreconciled)

- Root `README.md` "Runtime compatibility" Rules-row cells for opencode/pi still read "portable" — contradicted by this issue's evidence and now inaccurate about how parity is achieved (generated AGENTS.md, not discovery). That file sat outside this issue's authorized write surface; correction proposed in the documentation drift audit (progress doc) for the overseer.
- Repo `AGENTS.md` Layout line and root README installer descriptions mention only the Codex generation; same follow-up class (proposed edits recorded, not applied — `doc_edits: false`).
