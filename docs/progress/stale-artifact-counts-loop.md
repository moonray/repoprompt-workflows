# Loop progress — stale-artifact-counts (rpw#37)

- **Lineage:** moonray/repoprompt-workflows#37 — Fix stale artifact counts in READMEs (hooks/slash/workflows)
- **Epoch:** e1 (fresh loop, predecessor_handoff=none)
- **Invocation mode:** orchestrated — escalation principal: Backlog orchestrator; NEVER ask end-user; terminal blocked/handoff reports go to Backlog; steer only on live `paused`.
- **Lifecycle state:** live — pipeline phase: `initialize`
- **Maintenance outcome target:** committed_complete

## Authorization (persisted)

- revision 1; issuer: backlog-wizard (operator "defaults" reply, 2026-12-24); granted_at/effective_at: 2026-12-24
- git_scope: repoprompt-workflows tree + this worktree; contract_maintenance: workflow-only; contract_publication_scope: with-issue-only
- doc_edits: true; issue_scope: [rpw#37, rpw#39, keryx#102]; conformance_acceptances: none; stop: false
- **Responsibility:** preparation=backlog(done) · deterministic_readiness=backlog(done) · independent_readiness=loop · implementation_evidence=loop · publication/landing/status_close/replacement/cleanup=backlog
- **S-006 authorization recorded (revision 1, 2026-12-24):** the NEW progress doc (this file) and the NEW conformance matrix are authorized exceptions to the dated-record no-edit rule — S-006 forbids editing PRE-EXISTING dated records only.

## Worktree / branch / topology

- WT: `/Users/bala/Sites/.repoprompt-worktrees/repoprompt-workflows/rp-worktree-backlog-37-stale-artifact-counts-ed937049-0d05a47a`
- Branch: `backlog/37-stale-artifact-counts` (verified via `git rev-parse --abbrev-ref HEAD`)
- HEAD at init: `5a77fc9df7b4d37a438ca2ee66f00d6c621468eb` = contract_commit = implementation_base_sha (START per plan T1)
- base_sha (pinned): `d5ab7a3`; `d5ab7a3..HEAD` contains exactly: `5a77fc9` (plan prep), `b652797` (spec prep)
- **Topology:** RPCE session UNBOUND (primary-root-only binding, observed 2026-12-24). ALL writes/commits via shell `git -C $WT`; file content authored via heredoc/python in $WT. RPCE file tools NEVER touch rpw paths. Contract reads at exact blobs via `git -C $WT show`.

## Pre-existing dirtiness snapshot (at init)

- `git status --porcelain=v1` output: EMPTY — worktree clean at 5a77fc9. No pre-existing dirty or untracked paths.

## Constraints source (read before initialization_complete)

- Orchestrated brief constraints field (revision 1) + loaded global rules (`.agents/rules/global.md`, runtime-loaded) + repo AGENTS.md at blob `995d00543841d743d84d24ea8c30aa442deada9c` (HEAD). Applicable repo-AGENTS points for this run:
  - content repo, no build/test suite — verify by reading changed markdown end-to-end, grep cross-references, `git diff`;
  - never hand-edit between vendored BEGIN/END markers (maintainability-review lens);
  - never renumber stable identifiers (S-NNN);
  - don't weaken a gate or skip validation to make it pass.
- Brief hard constraints: pathspec-scoped commits only (one per task; T1 read-only); `scripts/install.sh` + hooks/workflows/skills/slash commands are fixed input — record-and-hand-off defects, never fix; NEVER execute install.sh in any mode incl. `--dry-run`; no issue status/label changes; no push/PR/merge — stop at merge_ready; no edits to pre-existing dated records (S-006) except this NEW progress doc + NEW conformance matrix.
- **Sibling rpw#39 (concurrent, separate worktree):** its edits are the README compat-matrix `Support tier` row, `**Support tiers**` block, and a hooks-README `### Runtime support tiers (#39)` subsection. Overlap point README.md:213 (compat Hooks row, opencode cell) is MINE as a wiring claim; tiers stay #39's. Keep every hunk line-local; never take a whole file or table from either branch.
- user_testing: N/A — no UI surface in this issue (per brief; recorded).
- Oracle: up, 3-lane group, degraded_ok=false; route per model-routing; Review & Refine lead-lane override `claude_code__opus:medium` for critiques.

## Contract identity (verified at init)

- Spec: `docs/spec/stale-artifact-counts.md` @ blob `6d17e2cf836634a25198df723eed3d1705ded33d` — verified at HEAD.
- Plan: `docs/plans/stale-artifact-counts.md` @ blob `f4086e40b0e820779cf12b5fc3ebf381b72307ed` — verified at HEAD.
- contract_commit: `5a77fc9` (spec `b652797` → plan `5a77fc9`); reachable from branch (`merge-base --is-ancestor` exit=0; HEAD == 5a77fc9).
- tuple_key: `#37:spec=6d17e2cf;plan=f4086e40;base=d5ab7a3`; base_sha=`d5ab7a3`; implementation_base_sha=`5a77fc9`.
- Both paths tracked + clean (porcelain empty; blobs at HEAD equal brief blobs; worktree content equals blobs).

## Oracle budgets (persisted before transport)

- Readiness key `#37:spec=6d17e2cf;plan=f4086e40;base=d5ab7a3`: 1 substantive verdict / 2 attempts.
- Ordinary-oracle lineage ceiling (orchestrated): 2 verdicts / 4 attempts. Planned allocation: 1 consolidated independent review of the full task diff; 1 held in reserve for post-fix revalidation.
- Classification per stable signature: 1 verdict / 2 attempts; lineage cap 3/6.

## initialization_complete

- Recorded 2026-12-24T22:06:13Z. Constraints source read (above). Next: Phase 2 — full contract reads at exact blobs, deterministic readiness gate, then oracle readiness verdict.

## Phase 2 — Inputs, deterministic readiness, maps (recorded 2026-12-24T22:07:54Z)

- Contract read in full at exact blobs (`6d17e2cf` spec, `f4086e40` plan). Identity verified: contract_commit `5a77fc9` = HEAD at init, worktree clean = blob content, both paths tracked, reachable. tuple_key `#37:spec=6d17e2cf;plan=f4086e40;base=d5ab7a3`.
- **Deterministic readiness gate: PASS (implementable):** inputs readable; Open Questions none; S-001..S-006 stable-IDed with observable Then outcomes; Proposed Surface complete (no tool surface; maintained-doc set + verified inventory 12 hooks / 5 slash / 6 workflows / 18 skills with member lists); plan has ordered T1–T7, per-task files/dependencies/validation commands/success criteria, task-to-scenario and scenario-to-validation maps, risks/rollback for shared-file tasks (T4/T5/T6 share README.md/AGENTS.md); no spec-plan contradiction found; ratified drop-or-derive rule resolves count-fix ambiguity; repo context matches (AGENTS.md "Verifying changes" = plan's manual layer, no test suite).
- **Scenario-to-validation map** (all manual/grep layer — no test suite for maintained docs):
  - S-001 -> T2 hooks-README stale greps empty + per-hook Scripts-table & manual-loop membership, each exactly once
  - S-002 -> T3 slash-README per-command table coverage (5, exactly once) + 'ships four' empty
  - S-003 -> T4 root-files five-workflow greps empty + six-member coverage (table rows x1 each, picker names all six, AGENTS workflows line complete)
  - S-004 -> T5 seven-doc sweep, every numeral hit judged; surviving numerals accurate + load-bearing
  - S-005 -> T6 installer read-through + section-scoped install-list membership checks + installer diff empty
  - S-006 -> T1/T7 name-status boundary diffs: no M/D/R on any pre-existing dated record
- **Task-to-scenario map:** T1 grounds S-001-S-006 (baseline); T2->S-001; T3->S-002; T4->S-003; T5->S-004; T6->S-005; T7->S-004/S-005 evidence + S-006 proof + S-001-S-003 re-verification. Bidirectional coverage complete.
- **first_safe_task:** T1 (read-only; plan and brief agree).
- **Plan-T7 progress-file note resolved:** the plan requires orchestrator authorization before adding a new Loop progress file — revision 1 explicitly grants `docs/progress/stale-artifact-counts-loop.md` (recorded at init); the matrix will disclose this authorization and the progress file's A-status in the boundary proof.
- START pin: to be recorded at T1 execution (= HEAD when T1 runs). Report range per brief: `5a77fc9..HEAD`.
- **Oracle transport:** readiness key `#37:spec=6d17e2cf;plan=f4086e40;base=d5ab7a3` — attempt 1 of 2, in flight now. Routing: Review & Refine, lead-lane override `claude_code__opus:medium` (model-routing's verified alias for the 5.6 catalog wart; brief mandates the same). Main checkout is at d5ab7a3 and lacks both blobs, so the contract is inlined verbatim in the oracle message.

## Phase 2 completion — oracle readiness verdict (recorded 2026-12-24T22:15:28Z)

- **Transport record (durable):** `ask_oracle` direct — refused (tool gated to discovery/agent-mode runs; this session type cannot call it; deterministic, not retried unchanged). `oracle_utils`/`context_builder` — refused pre-binding (multiple RPCE windows; connection unbound). Resolved: bound this MCP connection to window-1 current tab context (the Backlog orchestrator's tab — routing only; no prompt/selection mutations made; consult forced `new_chat`). Transport succeeded via `oracle_send`: 3-lane oracle group ran (lane 1 lead `claude_code__opus:medium` per brief override; lane 2 `opus` medium; lane 3 `gpt-6.3-astra-medium`).
- **Readiness key `#37:spec=6d17e2cf;plan=f4086e40;base=d5ab7a3`:** attempt 1 (ask_oracle) transport-refused; attempt 2 (bound oracle_send) SUCCEEDED — 1 substantive verdict rendered. Key budget closed with a verdict in hand.
- **VERDICT (unanimous 3/3): implementable · blocking_gaps: none · spec_quality: ready · first_safe_task: T1.**
- **Oracle reconciliation (every material claim dispositioned):**
  - Verdict, layer map (all scenarios -> filesystem/manual integration), task-to-scenario map, first-safe-task identical across lanes — **accepted** (matches inline deterministic gate).
  - T7 covers S-006 though the plan's task-to-scenario table omits it in T7's row (T7 body + scenario-to-validation map cover it) — **accepted**, verified against plan text.
  - T2/T3 `grep -q` proves presence, not exactly-once — **accepted**; validations add exact-once checks (`grep -c`) per the plan's success criteria.
  - T4 `grep -qw Backlog` also matches `Backlog-Overseer` (hyphen is a word boundary) — **accepted**; picker and AGENTS lines verified by read-back, not the grep alone.
  - T6 plan-mandated wording carries numerals ("9 of the 12 scripts", "three destinations") — **accepted-as-plan-contract**; implemented verbatim per plan; T7 re-audit judges them as scope qualifiers (not inventory claims) and its sweep covers post-T6 numerals; matrix discloses the review observation.
  - Write `~/.pi/agent/AGENTS.md` literally (the `${PI_CODING_AGENT_DIR:-...}` form fails the plan's `grep -qF` check) while still naming `PI_CODING_AGENT_DIR` — **accepted**; operational for T6.
  - Shell env does not persist between Bash calls — **accepted**; DOCS/START set inline in every validation command.
  - START pin — **resolved:** implementation_base `5a77fc9` (contract identity, per brief) AND `START` = head at T1 execution (plan's literal mechanism). T7 boundary validations run against START, `5a77fc9`, and `d5ab7a3`; all three recorded in the matrix.
  - Clean-tree check vs progress doc — moot: progress doc is committed; tree clean at each checkpoint.
  - No unresolved disagreements between lanes.

- **Oracle budgets after readiness:** ordinary-oracle lineage ceiling (orchestrated: 2 verdicts / 4 attempts) INTACT — the readiness consult was keyed separately. Planned allocation unchanged: 1 consolidated full-diff review + 1 reserve revalidation.

## Phase 3 preflight

- Branch `backlog/37-stale-artifact-counts` (worktree; never main). Dirtiness: clean — progress commits keep the tree clean. base_sha `d5ab7a3` preserved; implementation_base `5a77fc9`; START pinned at T1.
- **Toolchain (resolved once):** NO test suite (doc-only change). Validations = the plan's grep/ls/git-diff commands with exact success criteria, run via shell in $WT, variables set inline per invocation. NEVER execute `scripts/install.sh` in any mode (incl. `--dry-run`).
- Base freshness: branch cut from `d5ab7a3`; `d5ab7a3..HEAD` = contract commits (`b652797`, `5a77fc9`) + epoch progress commits only — no foreign landings; docs/installer verified unchanged since base (T1 re-proves).
- **Pipeline phase: implement — next: T1 (read-only baseline).**

## T1 — Baseline (read-only) — COMPLETE 2026-12-24T22:18:43Z

**Identity/validation (plan-verbatim, all PASS):** branch `backlog/37-stale-artifact-counts`; `git status --porcelain` empty; `merge-base --is-ancestor` true for d5ab7a3 and b652797; spec unchanged since b652797; DOCS + scripts/install.sh unchanged since d5ab7a3 (pinned line numbers valid). **START pinned: `8d841bf9a9c7ac5505f33dca3ae10d5e9f0a3f03`** (head at T1 execution).

**Inventory (tracked vs on-disk, member-level):**
- Hooks: 12 tracked `.py` — member set equals spec baseline exactly.
- Slash: 5 tracked (commit, document, pre-mortem, rp-bash-roots, session-end) — equals spec.
- Workflows: 6 tracked (Spec, Test, Loop, Deep-Review, Backlog, Backlog-Overseer) — equals spec.
- Skills: 18 shipped — 17 authored dirs on disk + `skill-creator` tracked symlink (mode 120000). **Worktree wrinkle (resolved):** this worktree's sparse submodule `.agents/skills/.anthropic-skills-skill-creator` is uninitialized (submodule status `-5754626…`) so the symlink dangles and the `*/` glob undercounts at 17; main checkout (read-only check) shows 18 dirs on disk with the symlink resolving. Tracked set is authoritative; no artifacts created/deleted (plan risk "uninitialized sparse submodule" hit and handled exactly as the plan prescribes).

**scripts/install.sh read-through (621 lines, NEVER executed) — behavior baseline for T6:**
- Scan-driven symlinks: workflows (excl. README) → `$HOME/Library/Application Support/RepoPrompt CE/Workflows` (incl. org-overlay workflows); skills → `~/.claude/skills` + `~/.agents/skills`; commands (excl. README) → `~/.claude/commands` **and** `~/.agents/slash`; rules (excl. README) → both rules homes (org overlay excl. README+global → both homes); hooks `.py` → `~/.claude/hooks`.
- Generated rules ×3 (sources: public core `global.md` + org overlay excl. README/global; `repoprompt_managed: true` marker; foreign content without marker = CONFLICT; uninstall marker-gated and dry-gated): `~/.codex/AGENTS.md` (32 KiB cap note), `~/.config/opencode/AGENTS.md`, `${PI_CODING_AGENT_DIR:-$HOME/.pi/agent}/AGENTS.md` (PI_CODING_AGENT_DIR honored at call site).
- Registrations: Claude `~/.claude/settings.json` — all 12 hooks (backup-before-write, dedup, dry/uninstall honored, python3-gated); Codex global `~/.codex/hooks.json` (`register_codex_global`) — **9 of 12** wired (no wiring for delegation-reminder, design-drift-reminder, decision-filing), one-time `/hooks` trust; **defect (hand-off, verified in code): uninstall branch runs before any dry check → `--dry-run --uninstall` really `os.remove`s the file; whole-file deletion discards unrelated top-level config; with foreign entries remaining it prints removals without persisting.** opencode: plugin PACKAGE path appended to `plugin` array in `~/.config/opencode/opencode.jsonc` (plain-JSON merge only; non-plain-JSON → skip with manual hint; backup-before-write).
- Style guide: `~/.agents/style-guide.md`; precedence explicit `--style-guide` flag > `STYLE_GUIDE` env > org conventional `<org>/docs/style-guide.md` (auto-link gated on resolved STYLE_GUIDE being EMPTY + org repo given + file exists); nothing ever created.
- Flags: `--dry-run`, `--uninstall`, `--org-repo`, `--style-guide`, `--help` (prints header lines); empty-value org/style flags refused (exit 2); `ORG_REPO`/`STYLE_GUIDE` env forms.
- Closing summary block (~:610-621) already names the three generated rules destinations, the Codex global layer, and the opencode plugin registration — the repo's own most-accurate wiring sentence (wording reference for T6).

**Per-doc claim classification (numerals + install lists; STALE = contradicts disk/plan):**
- `README.md`: :3 "Five orchestrated" (STALE→T4); :19 "The five workflows:" (STALE→T4); :21-27 5-row table (STALE→T4 append Backlog-Overseer); :58-66 What-it-links (STALE→T6: add opencode+pi generated rules, Codex global hooks layer (9/12, named exceptions), opencode plugin→opencode.jsonc, org rules+org workflows; keep existing bullets + style-guide pointer); :62 both slash dests ✓; :65 Codex-generated ✓ but list incomplete; :72 picker 5 names (STALE→T4 all six); :74 activation understated (STALE→T6 name Codex global layer + /hooks trust + opencode global plugin; keep restart guidance); :86 "(max 3 concurrent)" behavioral param, accurate, keep; :103 org section (STALE→T6 name rules+workflows+style-guide sources, drop "Nothing else in the org repo is touched;", keep org-private clause; org rules feed ALL THREE generated files not just Codex); :114 "Fully manual" (STALE→T6 qualify rules-overlay-only); :126-158 style guide (MISMATCH at :136 — env also suppresses conventional auto-link, flag wins over env → minimal correction); :168 "Five RPCE workflows" (STALE→T4); :169 "Seventeen" (STALE→T5, keep parenthetical); :170 slash row 4 cmds (STALE→T5 add /session-end); :174 installer row (STALE→T6 expand); :212 Rules row ✓ accurate; :213 Hooks row — Codex cell incomplete-not-wrong (keep), opencode cell `.opencode/plugins/*.mjs` WRONG (→T6 plugin package + opencode.jsonc); :211 Commands row ✓; :210 Skills row ✓; :55 uninstall comment shorthand, not-complete-list, keep; :215 standards ✓; :203 provenance ✓.
- `AGENTS.md`: :3 "five **workflows** … seventeen **skills**" (STALE→T4 workflow numeral; T5 seventeen); :11 five-workflow list (STALE→T4 drop five + append Backlog-Overseer, stems); :12 "seventeen skills" (STALE→T5); :13 4-file slash list (STALE→T5 add session-end.md); :17 installer row — already names 3 generated rules ✓ but "registers hook settings" vague + org workflows missing (STALE→T6 expand); rest ✓.
- `.agents/hooks/README.md`: :28 "Two are reminders..." (STALE→T2 delete sentence); :109 "delete those eleven symlinks" (STALE→T2 drop numeral; keep --uninstall alt + matching-entries clause); :59 blanket merge-safety (STALE→T6 narrow: Codex uninstall-before-dry + foreign-entries-not-persisted + opencode plain-JSON limit); :53 "All three generated files" accurate keep; :70 loop links 12 ✓; :77-107 regs mirror install.sh ✓; :118 old `.opencode/plugins/repoprompt-hooks.mjs` path — non-count, outside install sections, RECORD-ONLY; :42 package+plugin-array truth ✓; :61 "maintains the global layers for every OTHER repo" ✓ (the correct framing README:74 lacks).
- `.agents/slash/README.md`: :9-12 4-row table (STALE→T3 append session-end row derived from its frontmatter description, cross-checked docs/spec/session-end.md); :16 discovery ✓; :20 manual example = illustrative subset, keep (record); :23 "ships four commands" (STALE→T3 drop sentence, keep extraction note).
- `.agents/workflows/README.md`: CLEAN — 6-row table (:9-14), 6-name manual loop (:29), install section accurate; :14 is the source text for T4's Backlog-Overseer root row. No edit (audit recorded).
- `.agents/skills/README.md`: CLEAN — 18-row table, no numerals; discovery :40-45 dual-homed ✓; style-guide :53 ✓. No edit (audit recorded).
- `docs/README.md`: :5 "the five workflows" (STALE→T5 "the workflows"); "a subset of the skills" ✓ coverage-accurate; "All indexed specs are `implemented`" — NON-count staleness (this spec is draft), out of scope, RECORD-ONLY.

**session-end sources (T3):** frontmatter description — "Session closeout gate — verify nothing is left from evidence, then present numbered open items with lettered options (reply like "1 a, 2 c, 4 ignore")"; spec (implemented, issue 15) confirms trigger = operator's intent to end the session; gate-not-farewell; evidence-first; push-back with numbered items + lettered options.

**T1 success criteria: MET** (clean tree on named branch; ancestry + unchanged-input checks pass; tracked/on-disk inventories reconciled; per-doc + per-section baselines recorded incl. clean outcomes). No task commit (read-only); this progress commit is the evidence carrier. Next: T2 (hooks README, S-001).

## Task ledger — T2–T6 (recorded 2026-12-24T22:23:37Z)

| Task | Scenario | Commit | Validation evidence (red → green) |
|---|---|---|---|
| T2 hooks README | S-001 | `4541926` | RED: 2 stale hits. GREEN: `eleven\|Two are reminders` exit 1; 12/12 hooks exactly once in Scripts table AND manual loop (presence + DUP loops silent); "To remove:" content 0 digits; diff = 2 claim-local hunks. |
| T3 slash README | S-002 | `889f30f` | RED: MISSING session-end + ships-four hit. GREEN: 5/5 commands exactly once; `ships four` exit 1; session-end row text derived from session-end.md frontmatter, cross-checked docs/spec/session-end.md; extraction note kept. |
| T4 root README+AGENTS | S-003 | `8680318` | RED: 5 numeral sites + Backlog-Overseer missing (row x0, picker, list). GREEN: five-workflow grep exit 1; 6/6 table rows exactly once; picker read-back names all six distinctly; AGENTS :11 lists six stems; Backlog-Overseer row consistent with workflows README :14. |
| T5 residual sweep | S-004 | `afed75f` | RED: 4 hits (3x seventeen, five workflows). GREEN: `seventeen\|(five\|5) (RPCE )?workflows` exit 1 across all 7 DOCS; broad numeral sweep 5 residual hits judged non-inventory (#12/#14/#25 issue refs, verification dates, opencode v2.2.5, list-index "5."); workflows+skills READMEs re-read clean, zero edits. |
| T6 install claims | S-005 | `0cb9451` | Installer identity proven first (diff-exit 0 vs d5ab7a3 + sha256 `63678de5…`; T1 full read-through = current bytes). RED: 5 WIL MISSING + `Nothing else` + `.mjs` hits. GREEN: WIL 5/5 required strings present; `Nothing else` exit 1; `.mjs` exit 1; `git diff --exit-code START -- scripts/` clean; compat Hooks row changed opencode cell ONLY (Codex cell untouched — #39 boundary held); hooks README merge-safety narrowed to the two verified Codex uninstall behaviors + opencode plain-JSON limit; 9 claim-local edit sites (3 new WIL bullets, activation, org section, manual-block qualification, style-guide env-gating correction, installer row ×2, compat cell, merge-safety). |

- **Review cycle count:** 0 P0/P1 findings from per-task validations (all deterministic-green). Consolidated independent review scheduled at closeout per budget plan (ordinary-oracle: 1 full-diff review + 1 reserve revalidation).
- **Repeated-finding ledger:** empty.
- **Mode note:** all five tasks ran Implement mode (red confirmed before each edit; green validated per plan's exact success criteria plus exact-once additions from the readiness consult).

## Review and escape ledger (closeout, recorded 2026-12-24T22:32:13Z)

**Round 1 — full-diff review** (3-lane oracle group `7E2A55EA`, Review & Refine lead `claude_code__opus:medium`; ordinary verdict 1/2, attempt 1/4): unanimous verdict `findings`, no P0. Dispositions:
- F1 P2 `README.md` re-armed "9 of the 12" (lanes 1+2 fix, lane 3 accept) → **fixed** `5811280` — numeral dropped; subset + named exceptions carry the fact; spec's load-bearing test governs.
- F2 P2 `README.md` opencode activation unconditional (3/3) → **fixed** `5811280` — plain-JSON qualifier inline.
- F3 P2 `README.md` org-section style-guide condition (2 lanes) → **fixed** `5811280`.
- F4/F5 P2 installer-row auto-link unconditional (lane 3) → **fixed** `5811280` ("when present"), then **completed** `0d21e8c` with the revalidation panel's unanimously prescribed wording ("when present and no style guide is configured").
- F6 nit `.agents/hooks/README.md` :28 deletion removed rationale/backstops → **rejected with evidence**: backstop survives verbatim at Known limits (`:111`), classification at `:3` + 5 reminder table rows; spec S-001 Then permits "dropped"; plan chose drop with this exact rationale.
- F7 P1 `.agents/hooks/README.md` merge-safety lead clause → **rejected 2:1**: lanes 1+2 accepted the same sentence against ground truth; plan's required narrowing met (both Codex behaviors + opencode limit named inline).
- Q-check `docs/README.md` "the workflows" coverage → **verified accurate** (spec index lists all six workflow specs).

**Round 2 — revalidation** (3-lane group `1D8EE637`; ordinary verdict 2/2, attempt 2/4): F1–F3 **confirmed closed unanimously**; R1 upheld unanimously; F4/F5 judged partly closed (presence-only gate, inconsistent with the org section) → completed `0d21e8c` with the panel-prescribed wording; R2 **sustained rejected 2:1** (second consecutive round). R2 status: two observations of the same signature, zero fix attempts — below the classification trigger (2 failed fixes / 3 observations); classification budget untouched. **Disclosed to orchestrator at merge_ready:** lane 3's standing dissent (replace "Each merge is safe:" with a neutral lead); record-only: activation-conclusion breadth (qualifier in same sentence), the merge-safety "backup" item's whole-list-reading nuance (verified code fact recorded in the matrix: the Codex uninstall branch performs no backup).

**Repeated-finding policy:** no signature reached a trigger; no classification consult used.

## Oracle budget accounting (final)

- Readiness key `#37:spec=6d17e2cf;plan=f4086e40;base=d5ab7a3`: CLOSED with verdict (attempt 1 transport-refused, attempt 2 succeeded — 1 substantive verdict). Key budget fully consumed, verdict in hand.
- Ordinary-oracle lineage (orchestrated ceiling 2 verdicts / 4 attempts): **2/2 verdicts consumed, 2/4 attempts** (closeout review + revalidation). F4/F5 closure evidence = unanimous panel prescription + re-run mechanical gates; no third fresh review possible within the epoch (disclosed).
- Classification: 0 used (no trigger met).

## Closeout gates

- **Spec-conformance matrix:** `docs/spec/stale-artifact-counts.conformance.md` (committed `9a901df`, amended `a10b5c9` + review rounds `5811280`/`0d21e8c`). audited = Goals 1–3, S-001..S-006, full Proposed Surface, all seven maintained docs, Constraints, Non-Goals; **unreconciled = []**; landing-layer-owned dispositions disclosed (spec-index row; spec frontmatter status flip); new-artifact authorization (revision 1) disclosed.
- **Documentation drift audit (document-skill equivalent, inline — reasoning: the change is entirely documentation; the repo's document skill audits doc-vs-CODE drift and there is no changed code; the spec's Constraints already bound out-of-set findings to record-only):** repo-wide stale-phrase sweep outside the maintained set — every hit is a pre-existing **dated record** (`docs/spec/README.md:52` "5 workflows, 17 skills, and 7 hooks" — the spec's own named example; `docs/progress/backlog-30-loop.md:178`; `docs/progress/backlog-49-loop.md:560`; `docs/spec/generated-artifact-guardrails.conformance.md:32`) or this change's own contract artifacts. All record-only per S-006/Non-Goals; none fixed. No maintained doc carries a stale claim (final gates green).
- **User-testing:** N/A — no UI surface in this issue (per brief; recorded). A unit/contract-style grep validation is never labeled user-testing.
- **CI:** no push occurred (Loop stops at merge_ready; publication/landing Backlog-owned) — no CI observation due.
- **Amendment ledger:** none — the brief carried `amendments=none`; no amendment was presented during the epoch.

## Final state (merge_ready)

- **Lifecycle:** live `paused` (persisted; awaiting orchestrator steer — session NOT terminated).
- **Pipeline phase:** merge_ready. **Maintenance outcome: committed_complete.**
- **Implementation commit range (per brief): `5a77fc9..HEAD`** (HEAD = final progress commit of this epoch). Task-delta range vs pinned START `8d841bf`: docs commits `4541926`, `889f30f`, `8680318`, `afed75f`, `0cb9451`, review-fix commits `5811280`, `0d21e8c`; matrix commits `9a901df`, `a10b5c9`; progress commits `1b75cda`, `6f4b330`, `8d841bf`, `4042bc4`, `6c2ea38`, + this one.
- **Boundary (final, re-verified):** tree clean; `--no-renames --name-status START..HEAD` = exactly M×5 maintained docs + M progress doc (authorized) + A matrix; `d5ab7a3..HEAD` on docs/{spec,plans,progress} = **A-only** (spec, plan, matrix, progress doc) — zero M/D/R on pre-existing dated records; whitespace clean; untracked clean; `git diff --exit-code START -- scripts/` clean (installer untouched).
- **Hand-offs for the orchestrator:** (1) `register_codex_global` uninstall defect — in the matrix's Hand-offs section, to be filed as a script issue; (2) R2's standing lane-3 dissent on the merge-safety lead clause (matrix records it verbatim); (3) record-only observations (old `.mjs` path bullet; "All indexed specs are implemented"; AGENTS "no test suite" vs hook `*.test.mjs`; activation-conclusion breadth note); (4) landing-layer-owned: spec-index row + spec frontmatter status flip.
- **Resume instruction:** epoch is complete and paused at merge_ready; a steer either (a) directs publication/landing from Backlog's side, or (b) raises follow-ups — re-enter from this progress doc's Final state section; the worktree/branch remain as-is (no push/PR/merge/issue-status actions taken).

## Release record (epoch e1 TERMINATED, 2026-12-24T22:35:59Z)

**Release received from the landing layer (orchestrator, 2026-12-24):** verification complete — all review dispositions upheld (F1–F5 fixes verified on the combined tree; F6/F7 rejections accepted on the recorded evidence; the R2 lane-3 dissent noted for the operator rollup, correctly left unfixed below the classification trigger). This session is released; finalize and terminate.

**Landing sequence (orchestrator; ground-truth verified read-only by this session before recording):**
- Sibling #39 landed first; this branch rebased onto the updated default (main `e45daea`) — all 17 commits replayed, **zero conflicts** (line-local discipline held at the compat seam).
- Landing A: merge `fe9d865` ("Refs #37") on local+origin main.
- Closing set: `7feb1a3` ("Stale artifact counts: land spec-index row + conformance refresh (Fixes #37)") — spec-index row (linked #37, status `active`), spec frontmatter `draft` → `active`, matrix landing record appended. Both landing-layer-owned dispositions completed. GitHub auto-close fired; track-work close reconciled; close comment `issues/37#issuecomment-8048343182`.
- Combined-result revalidation re-run by the landing layer on the rebased branch: stale greps, membership checks, #39-insertion integrity, installer-untouched — all pass (attested by the orchestrator; the merged main content was independently spot-checked below).

**Verified on disk by this session (read-only, main checkout + this worktree):** main HEAD `7feb1a3` with `fe9d865` beneath it carrying the replayed lineage; my content live on main — `:3` "Orchestrated **workflows**" intro, `:28` Backlog-Overseer row, `:218` Hooks-row opencode plugin-package cell, "when present and no style guide is configured" present, `ships four` absent; spec-index row at `docs/spec/README.md:17` linked to #37 with status `active`; spec frontmatter `status: active`; matrix carries the Backlog-layer landing record (`## Landing record (Backlog layer, authorization revision 1)`); `scripts/` unchanged `d5ab7a3 → main`. This worktree: branch `backlog/37-stale-artifact-counts`, HEAD `d5ffe32` (rebased), tree clean.

**REBASE NOTE — read before chasing any SHA in this document:** every commit SHA cited in the sections above is **pre-rebase history** (the branch was rebased after the merge_ready report). Post-rebase equivalents (17 replays onto `e45daea`):

| Pre-rebase | Post-rebase | Commit |
|---|---|---|
| `b652797` | `27ab044` | spec prep |
| `5a77fc9` | `230b1d5` | plan prep |
| `1b75cda` | `e56d669` | loop e1 init |
| `6f4b330` | `1ecfd50` | phase 2 readiness |
| `8d841bf` | `dcda6df` | oracle readiness verdict + preflight (pinned START) |
| `4042bc4` | `27ff959` | T1 baseline |
| `4541926` | `e6e9c96` | T2 hooks README (S-001) |
| `889f30f` | `6d6ab95` | T3 slash README (S-002) |
| `8680318` | `f70a9b0` | T4 root README + AGENTS (S-003) |
| `afed75f` | `ff91696` | T5 residual sweep (S-004) |
| `0cb9451` | `37b8b3c` | T6 install claims (S-005) |
| `6c2ea38` | `7bb642c` | task ledger |
| `9a901df` | `0e9d3d1` | conformance matrix |
| `a10b5c9` | `3370ebb` | matrix numstat note |
| `5811280` | `77aeeb1` | review fixes round 1 (F1–F3, F4/F5 first pass) |
| `0d21e8c` | `1b843f0` | review fixes round 2 (F4/F5 completed) |
| `6ec8d46` | `d5ffe32` | closeout / merge_ready |

Durable anchors: main commits `fe9d865` (Refs #37) and `7feb1a3` (Fixes #37); issue #37 closed.

**Hand-offs — final state (accepted by the landing layer):** the `register_codex_global` uninstall defect is to be filed as a new tracked rpw issue by the orchestrator; the review-mode diff-scoping process finding and the record-only staleness items (old `.mjs` path bullet; "All indexed specs are `implemented`"; AGENTS "no test suite" vs hook `*.test.mjs`) go to the operator rollup.

**Lifecycle: TERMINATED** (released; epoch e1 closed; not steerable; worktree/branch preserved as-is; no push/PR/merge/issue-status action taken by this session at any point). This release record is the epoch's final artifact on this branch; carrying it to main, if desired, is landing-layer-owned.
