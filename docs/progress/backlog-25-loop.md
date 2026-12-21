# Loop Progress — backlog/25-opencode-pi-rules-parity (rpw#25)

## Metadata

- **Lineage:** 25 (issue moonray/repoprompt-workflows#25)
- **Epoch:** E1
- **issue:** moonray/repoprompt-workflows#25 — status/labels NEVER touched (overseer-owned)
- **State:** completed (merge_ready) — all tasks done, evidence committed branch-local
- **Pipeline phase:** implement — readiness PASSED (tuple rpw25:opr@1550ae6); T1+T2 dispatched as parallel read-only explore probes
- **Invocation mode:** orchestrated (escalation principal = orchestrator; terminal blocked/handoff → Backlog; never ask end-user)
- **Branch/worktree:** backlog/25-opencode-pi-rules-parity @ /Users/bala/Sites/repoprompt-workflows (shared checkout — re-verify branch + HEAD before every git write; operator active tonight)
- **base_sha:** c552eb3
- **implementation_base_sha:** 42f143e
- **contract_commit:** 42f143e (= HEAD at init; reachable from issue branch by identity)
- **Spec:** docs/spec/opencode-pi-rules-parity.md @ blob feb3b7e30a4077d25b8dab883da932050a46a2ad (tracked, clean)
- **Plan:** docs/plans/opencode-pi-rules-parity.md @ blob f8fa70adbda2d9dae1fdca21b90bbec3fdbb5c87 (tracked, clean)
- **Tuple key:** rpw25:opr@42f143e
- **Authorization:** revision 1, issuer backlog-overseer-launch, granted_at 2026-12-21; git_scope: [docs/progress/backlog-25-loop.md, scripts/install.sh, .agents/hooks/README.md, docs/spec/opencode-pi-rules-parity.md, docs/spec/opencode-pi-rules-parity.conformance.md, docs/plans/opencode-pi-rules-parity.md — all under /Users/bala/Sites/repoprompt-workflows]; contract_maintenance: workflow-only; contract_publication_scope: with-issue-only; doc_edits: false (nothing beyond spec'd surface + progress/matrix artifacts); issue_scope: rpw#25; stop: false
- **Responsibility:** preparation / deterministic_readiness / publication / landing / status_close / replacement / cleanup = overseer; independent_readiness / implementation_evidence = loop
- **Constraints source:** brief constraints (verbatim below) + repo AGENTS.md @ blob 7643181e7da7b64e14081cc10ab7cab1ade1ea33 (read 2026-12-21, 43 lines — inline-sync contract, stable identifiers, don't-edit-vendored-markers, don't-weaken-gates, no-commit-without-ask, content-repo verification method)
- **Pre-existing dirtiness at init:** none — clean tree on backlog/25-opencode-pi-rules-parity @ 42f143e9b268c4322999c5d80405eee31316da06; only this progress file created after snapshot
- **Delegation capabilities:** explore-role = available (brief-verified); writer sub-agent = unproven — lane-direct ratified fallback (brief); review independence via ask_oracle + read-only explore children
- **Oracle budget:** key `rpw25:opr@42f143e` → readiness: 1 substantive verdict / 2 transport attempts. Lineage ceilings (orchestrated): 2 verdicts / 4 attempts ordinary; classification cap 3/6. TRANSPORT DISCIPLINE: inline both contract docs verbatim in oracle messages; verify blob ids from git.

### Constraints (brief, verbatim)

- VERBATIM repo AGENTS.md: runtime-compatibility section is the authority on current wiring state (opencode plugin verified 2026-11-03; pi deferred — not yet wired)
- "Don't commit, push, or open PRs unless explicitly asked" — branch-local commits authorized; push/PR/merge NOT
- Stable S-NNN identifiers; minimalism
- Live probes of opencode are allowed read-only (config inspection, marker-rule test with cleanup) — never mutate the operator's live opencode config; use temp HOME/config copies
- Global hard rules apply
- Issue instruction: investigation-first — verify opencode/pi rules loading; wire installer parity ONLY if a confirmed gap has a workable mechanism; record non-goals otherwise

### Toolchain (resolved from brief; authoritative for all runs)

- `scripts/install.sh --dry-run` (smoke, if wiring ships)
- double-install idempotency fixture (temp HOME) if wiring ships
- README greps for the answers; record ALL outputs verbatim
- No test files expected — if any are added, the TEST-QUALITY GATE applies (run suite + invoke the skill in-session)

## initialization_complete

Recorded 2026-12-21. Branch/HEAD verified: backlog/25-opencode-pi-rules-parity @ 42f143e9b268c4322999c5d80405eee31316da06, clean tree. Spec + Plan exist at HEAD with blobs above; AGENTS.md constraints source read (blob 7643181e). Both inputs present → proceed to Phase 2 (load inputs + readiness). No external handoff needed.

## Readiness (Phase 2)

**Identity verified:** contract_commit 42f143e = HEAD; Spec blob feb3b7e / Plan blob f8fa70a both from `git ls-tree HEAD`; worktree clean → content equals blobs; commit reachable from issue branch (is its HEAD). Tuple `rpw25:opr@42f143e` locked.

**Inline readiness gate — verdict: pass (no blockers).**

- Inputs readable; Open Questions: "None" (both outcomes pre-pinned by S-003).
- Scenarios S-001..S-004: stable unique IDs, observable Then outcomes, non-redundant.
- Proposed Surface sufficient: progress path, conditional install.sh wiring, README runtime-support section, spec + conformance matrix.
- Plan: ordered tasks 1–5, expected files, dependency order (investigate → gap handling → verify → matrix), validation commands, success criteria, risk/rollback present; wiring is single-file + README, revert-per-concern.
- Plan base c552eb3 matches brief base_sha; HEAD 42f143e = base + contract docs. Consistent with repo context (AGENTS.md layout, #23 Codex pattern).
- No spec/plan contradictions found.

**Scenario-to-test/validation map** (content repo — tests are recorded observable validations, not test files):

| Scenario | Validation layer | Evidence |
|---|---|---|
| S-001 | end-to-end/live probe or cited authoritative doc | opencode findings entry: method + verbatim output/citation + outcome |
| S-002 | documentation/inspection | pi findings entry citing AGENTS.md deferral + absence of wiring in install.sh (grep) |
| S-003 | filesystem/smoke (only if wiring ships) | install.sh --dry-run output + double-install temp-HOME idempotency fixture; else README grep of non-goal |
| S-004 | filesystem | findings record exists at docs/progress/backlog-25-loop.md; issue-links convention followed |

**Task-to-scenario map:** T1→S-001; T2→S-002; T3→S-003; T4→S-003+S-004 (verification + findings); T5→closeout matrix (all).

**Bidirectional coverage:** every task traces to ≥1 scenario; every scenario covered by ≥1 task. No orphans either direction.

**first_safe_task:** T1 (pure read-only investigation — plan-declared).

**Oracle:** verdict 1 recorded below; key `rpw25:opr@42f143e` exhausted (1/1 verdict, 1/2 attempts). Lineage ordinary budget: 1/2 verdicts, 1/4 attempts used.

### Oracle verdict 1 — tuple rpw25:opr@42f143e (2026-12-21)

Transport: 1 ask_oracle call (review mode), both contract docs inlined verbatim, blob ids cited from git ls-tree. 3/3 lanes completed.

- Lane gpt-6.2-sol-high: **blocked** — 2 gaps. Lane claude-opus-5-5: **implementable** — same 2 themes as non-blocking notes. Lane gpt-6.3-astra-medium: **blocked** (request changes) — same 2 gaps.
- Reconciliation inventory (all material claims):
  1. "T2/S-002 prove repo-wiring absence only, not pi native rules discovery" — lanes 1,2,3 — checked against Spec S-002 text ("grounded in its current unwired state… unless investigation shows otherwise") + Plan T2 (checks AGENTS.md + install.sh only) — **accepted**: mission is runtime-level; repo sources alone cannot ground it.
  2. "Pi-branch unresolved: workable pi mechanism + rules not loading — S-003 says wire, Non-goals reads as forbidding pi work" — lanes 2,3 — checked Non-goals ("no pi implementation… the `.ts` extension remains its own future work") vs S-003 — **accepted**: genuine ambiguity changing behavior interpretation.
  3. "Clean fixture can't prove backup-first / dry-run non-mutation / existing-config preservation" — lanes 1,3 (lane 2 similar, non-blocking) — checked Plan T4 — **accepted**: validation gap, conditional on wiring shipping.
  4. "'README runtime-support section' vs Proposed Surface `.agents/hooks/README.md` — treat Proposed Surface as binding" — lane 2 only — **accepted** as a wording clarification to fold into the revision.
  5. Lane-2 execution notes (probe via temp HOME/XDG, no quota-spending model call unless needed, JSONC comment survival if merging) — **accepted as plan execution guidance**, not contract changes.
- Effective verdict: **blocked as written** (2/3 lanes; both gaps evidence-validated by reconciliation).

### Decision — contract maintenance (authorized)

`contract_maintenance: workflow-only` + spec/plan in authorization git_scope → revise both docs in-workflow, minimal edits closing gaps 1–2 (+ README naming clarification), branch-local commit, then re-run full readiness (inline gate + oracle verdict 2 on the new tuple). Lineage ceiling allows verdict 2 of 2 (orchestrated). If verdict 2 blocks → terminal blocked report to Backlog.

Model-routing drift (surfaced to operator per hook, out of scope here): `claude-sonnet-5-6` postdates the roster's Claude picks — model-routing re-evaluation recommended.

### Contract maintenance record (2026-12-21)

- Edits: spec S-002 (both-halves evidence: repo wiring + native discovery), S-003 (pi branch pinned, doc target named `.agents/hooks/README.md` runtime-support section, no-gap case includes "rules already loading"), Non-goals (narrowed to pi hooks/`.ts` surface); plan header revision note, T1 (candidate mechanisms named), T2 (both halves), T3 (both runtimes, `generate_codex_rules` pattern), T4 (seeded fixture: dry-run non-mutation, byte-exact backup, preservation, no-drift double install), risk note (root README outside authorized surface → follow-up, not edit).
- Stable IDs unchanged (S-001..S-004); no renumbering.
- **Contract-only commit:** 1550ae6 (local; not pushed) — spec blob 5570807cb028622a9789f400f22ddf46f14d2274, plan blob c1f0ec5bc298a42b31454ceb319c34dfe4c902ef, tree clean after.
- **New tuple:** rpw25:opr@1550ae6. Oracle budget interpretation recorded: brief's per-tuple grant named 42f143e; verdict 2 for the revised tuple draws on the workflow's orchestrated lineage ceiling (2 verdicts / 4 attempts ordinary) — this is the lineage-final readiness verdict. Key persisted before transport.

### Readiness round 2 — inline gate (2026-12-21)

Re-checked against revised docs: inputs readable; Open Questions still "None" (both outcomes per runtime pinned, now including pi's native-mechanism branch); S-001..S-004 stable with observable outcomes; S-002 now demands cited native-discovery evidence (not wiring absence alone); S-003's branch resolution removes the Non-goals contradiction (wiring in scope for either runtime; exclusion narrowed to hooks/.ts); Proposed Surface unambiguous (`.agents/hooks/README.md` named); plan T1–T5 ordered, files/validation/risk present, T4 now proves the full guarantee set conditionally; task↔scenario coverage unchanged (T1→S-001, T2→S-002, T3→S-003, T4→S-003+S-004, T5→matrix); first_safe_task = T1. Oracle verdict 1's two blocking gaps each traced to a closing edit. **Inline verdict: pass.**

### Oracle verdict 2 — tuple rpw25:opr@1550ae6 (2026-12-21)

Transport: follow-up on the same 3-lane group (re-ran all lanes), both revised docs inlined verbatim, blob ids cited (spec 5570807 / plan c1f0ec5). Lanes: gpt-6.2-sol-high **blocked** (2 method deltas), claude-opus-5-5 **implementable** (corrected its record: prior verdict was implementable), gpt-6.3-astra-medium **implementable** (approve-with-fixes, 1 P2).

Reconciliation inventory:
1. "Dry-run output alone cannot prove non-mutation → compare filesystem snapshots before/after" — lanes 1,2,3 — **accepted as execution guidance** (all lanes prescribe the same check; contract intent unchanged). Folded into T4 execution.
2. "Verify backup-before-write ordering via implementation inspection" — lane 1 — **accepted as execution guidance** for T4 (code-read of the wiring's write path).
3. "T2 must check the EFFECTIVE gap on this machine (current setup may already supply rules via a discovered path) before feeding T3; unverified = inconclusive" — lane 1 — **accepted as probe instructions** (inspect live user-level paths read-only), **rejected as contract blocker**: S-003's Given ("our shared homes do not already load") and T2's "feeds T3" clause already encode the effective-gap condition; no behavior/scope/surface change.
4. "Never overwrite a user-owned AGENTS.md; JSONC merges must preserve comments; merge one marked entry or generate a referenced file" — lane 2 — **accepted as T3 implementation constraints**.
5. "Record per-source outcomes separately; record producer exit status not pipe status; cite doc version + access date" — lanes 1,2 — **accepted as evidence-discipline for all task reports**.

**Effective verdict: implementable (2/3 lanes; lane-1 deltas are execution-method clarifications subsumed by the contract's outcome requirements).** Spec quality: ready (all lanes).

**Budget:** lineage ordinary oracle EXHAUSTED — 2/2 verdicts, 2/4 attempts. No further readiness/ordinary verdicts this lineage; classification budget (3/6) untouched. Never invent a verdict after exhaustion.

## Task ledger

| Task | Source | Files (expected) | Owner | Status | Evidence |
|---|---|---|---|---|---|
| T1 | Plan item 1 | none (read-only; temp-HOME scratch only) | explore probe A | **done** | report received + spot-checked 2026-12-21 — see Findings |
| T2 | Plan item 2 | none (read-only) | explore probe B | **done** | report received + spot-checked 2026-12-21 — see Findings |
| T3 | Plan item 3 | scripts/install.sh + .agents/hooks/README.md (conditional) | orchestrator (lane-direct ratified) | **done** | generalized generator + 2 call sites + README section — see Validation |
| T4 | Plan item 4 | none (validation runs) | orchestrator | **done** | seeded temp-HOME fixture, all assertions PASS — see Validation |
| T5 | Plan item 5 | docs/spec/opencode-pi-rules-parity.conformance.md | orchestrator | **done** | matrix written 2026-12-21, path recorded below |

Mode note: T1/T2 are Verify-mode investigations (no implementation exists to test); any T3 wiring is Implement mode (validation = recorded fixture runs, no test files expected).

## Findings record — rules-loading per runtime (S-001/S-002, 2026-12-21)

### opencode — S-001

- **Method:** live binary probe (temp HOME via mktemp, real config copied, marker files, storage forensics on opencode.db `instruction_blob`) + official docs + real-config inspection. Probe A session `A50CAD8B-42B6-41A3-B1B6-1EEDC9CC4971`.
- **Evidence:**
  - `opencode v2.2.5` at `/Users/bala/.opencode/bin/opencode`.
  - Live config `~/.config/opencode/opencode.jsonc` top-level keys: `$schema, google, mcp, model, plugin, provider, rp` — **no `instructions` key** (orchestrator spot-check re-verified).
  - Docs (accessed 2026-12-21): https://opencode.ai/docs/rules/ (pub 2026-11-06) + https://opencode.ai/docs/config/ — project `AGENTS.md` walks up from workspace; global `~/.config/opencode/AGENTS.md`; `CLAUDE.md` only a fallback ("Without a global `~/.config/opencode/AGENTS.md`, it reads `~/.claude/CLAUDE.md`"); `instructions` array accepts files/globs/URLs; **zero mentions of `~/.agents/rules/` or `~/.claude/rules/`** (orchestrator re-fetched and confirmed).
  - Live probe run 1 (markers in BOTH temp `~/.agents/rules/keryx25-probe.md` and temp global `AGENTS.md`): model replied `AGENTS-LOADED`; storage manifest row contained exactly one source — the global AGENTS.md marker — and **no row anywhere contained the rules-probe marker** → `~/.agents/rules/` is never assembled.
  - `instructions` array (tilde glob → absolute glob → absolute file): 3/3 runs hung `opencode run` v2.2.5 on this Mac (control without the key returned fast; runs stopped by task ID per retry discipline). Classification: deterministic hang, root cause unattributed → **do not wire via `instructions`**.
  - Repo plugin `.opencode/plugins/repoprompt-hooks/` is hooks-only; its header states opencode has no model-visible `additionalContext` injection.
- **Outcome:** `~/.agents/rules/` → **no native mechanism (gap confirmed live + docs)**. Global `~/.config/opencode/AGENTS.md` → **loads (mechanism + path, live-verified)** — absent on this machine today. `instructions` array → mechanism documented but broken-in-practice on v2.2.5/this Mac. Claude-compat → `~/.claude/CLAUDE.md` fallback only (this machine's copy is **empty**, 0 bytes — supersession displaces nothing here); rules dirs are NOT a compat path.
- **T3 branch: WIRE** — generate `~/.config/opencode/AGENTS.md` (same concat/marker/backup pattern as Codex).

### pi — S-002

- **Method:** read-only grep + live config read + official docs fetch. Probe B session `958A67EE-14D3-4CB7-A3EF-FF9FF53AFC10`.
- **Evidence:**
  - Half (a): `install.sh` pi-wiring grep → **0 hits** (orchestrator re-ran: exit 1, no matches). Keryx AGENTS.md deferral verbatim: "...and pi deferred (planned as a `.ts` extension, not yet wired)". Root README Runtime compatibility: pi Rules = "portable" (no note), pi Hooks = "not yet supported".
  - Half (b): pi installed — `/Users/bala/.local/bin/pi`, `1.1.0`, "pi - AI coding assistant" (badlogic/pi-mono, now earendil-works/pi). `~/.pi/agent/` exists with NO AGENTS.md/CLAUDE.md/SYSTEM.md (orchestrator re-listed: auth.json, bin, crashes.json, extensions, install, models-store.json, npm, pi-subagents, sessions, settings.json, skills, trust.json). Docs (orchestrator re-fetched raw, accessed 2026-12-21): https://github.com/badlogic/pi-mono/blob/main/packages/coding-agent/docs/configuration.md — "Pi loads them from the agent directory, the working directory, and its parent directories"; agent dir defaults to `~/.pi/agent`, overridable via `PI_CODING_AGENT_DIR`; **no rules-directory mechanism, no settings key for extra instruction files**. Probe imprecision noted: SYSTEM.md/APPEND_SYSTEM.md are system-prompt modifiers, not context files (does not change the outcome).
- **Outcome:** workable native mechanism exists (`~/.pi/agent/AGENTS.md`, user-global context file) but our shared homes (`~/.agents/rules/`) are **not** loaded — **effective gap**. Nothing wired today and no user context file present.
- **T3 branch: WIRE** — generate `~/.pi/agent/AGENTS.md` (honor `PI_CODING_AGENT_DIR` when set at install time).

### Probe hygiene + follow-ups

- Probe A deviations: one temp breadcrumb `/tmp/.keryx25-tmphome-path` (disclosed, removed, orchestrator verified gone); three hung probe runs stopped by task ID. No repo/home mutations; temp HOMEs removed.
- **Follow-up (out of authorized surface):** root `README.md` Runtime compatibility Rules-row claims "portable" for opencode and pi — contradicted by both findings (neither runtime discovers rules dirs). Recorded here per the plan's scope-boundary note; overseer decides the edit.
- **Follow-up (operator):** `instructions`-array hang on opencode v2.2.5 — candidate upstream report to sst/opencode.
- **Operator note:** the generated global AGENTS.md supersedes opencode's `~/.claude/CLAUDE.md` fallback (empty on this machine — no content displaced); documented in the README runtime-support note shipped with T3.

## Validation log (T3/T4, 2026-12-21)

**T3 changes:** `scripts/install.sh` — `generate_codex_rules` generalized to `generate_runtime_rules <target> [cap-bytes] [cap-hint]` (env `RULES_TARGET`/`CAP_BYTES`/`CAP_HINT`; Codex call unchanged in behavior, cap note string preserved byte-for-byte); new call sites for opencode (`~/.config/opencode/AGENTS.md`) and pi (`${PI_CODING_AGENT_DIR:-$HOME/.pi/agent}/AGENTS.md`); summary line names all three generated files. `.agents/hooks/README.md` — new `### Rules-loading parity per runtime (#25)` subsection (S-003 documentation). `bash -n` PASS; zero stale references (grep exit 1).

**T4 — seeded temp-HOME fixture** (fresh mktemp HOME; seeded: opencode.jsonc with unrelated keys `model: fixture/model`, `theme: fixture-dark`; opencode AGENTS.md = marker-owned STALE body; pi settings.json `{ "fixture": true }`; codex AGENTS.md = foreign no-marker content; run with `--org-repo=/Users/bala/Sites/keryxsolutions`). Backup-before-write ordering verified by code-read: content composed in memory → `copy2` to `.bak` → atomic `os.replace`.

Assertions (all PASS):
1. `--dry-run` exit 0 + **filesystem snapshot identical before/after** (not output-only) — dry-run non-mutation.
2. run 1 exit 0 — verbatim: `CONFLICT …/.codex/AGENTS.md (existing content without our marker — merge it elsewhere first) — resolve manually`; `generated …/.config/opencode/AGENTS.md (3 rules, 33393 bytes) (backup: ….bak)`; `generated …/.pi/agent/AGENTS.md (3 rules, 33393 bytes)`; Summary `already-correct=0 linked-or-fixed=69 conflicts=1`.
3. `cmp` seed vs `.config/opencode/AGENTS.md.bak` → **backup byte-exact**.
4. Foreign codex file byte-identical (no clobber); pi settings.json byte-identical; opencode.jsonc unrelated keys preserved + plugin entry appended once.
5. Generated pi file sources = global.md + keryx-private.md + output-format.md (3 rules, matching the linked homes).
6. run 2 exit 0 — **snapshot identical to post-run-1 (no drift)**; rules lines all `ok …`; marker count stable (2 lines: header + global.md's own marker example citation).
7. `--uninstall` exit 0 — generated pi + opencode files removed; foreign codex file and unrelated pi settings.json left in place.

Not exercised in fixture: the Codex cap-note branch (fixture codex target was in CONFLICT, so no generation; the refactor passes the identical cap string — pure parameter rename). Temp fixtures removed, removal verified. Full verbatim outputs captured in session (30.8 KB persisted blob `tool-results/bxrkrdz3h.txt`); rules-relevant lines recorded above.

## Review and escape ledger

- **R1 — independent full-diff review** (read-only explore child, session `551C9113-E6E5-47F2-913A-486EC03C5C63`, diff `1550ae6..71e52f6`): **2 findings, both P2, no P0/P1.** Verdicts: refactor Codex-preserving, shell-correct, no regression risk, README accurate, minimalism clean, S-003 guarantees held. Inspected: full diff, generator old+new, main flow, spec, README, stale-ref greps, bash -n.
  - `P2 + scripts/install.sh + summary line ignores PI_CODING_AGENT_DIR + S-003` → **fixed @ 4859388** (reviewer-prescribed one-line echo fix; `bash -n` PASS; echo-only change, no behavioral surface — fixture guarantees unaffected). Closed on reviewer-prescription + syntax validation, recorded here honestly (no fresh re-review dispatched for a one-line mechanical echo fix).
  - `P2 + scripts/install.sh + python3-skip message path no longer byte-identical + S-003/T3` → **accepted with reason**: degraded path (python3 missing) only; new message names the actual target — strictly more accurate than the old literal `~/.codex/AGENTS.md`.
- Repeated-signature count: 0 (no finding seen twice). Oracle classification budget untouched (3/6).

## Documentation drift audit (document-skill dry-run equivalent — `doc_edits: false`, nothing applied)

Affected docs + proposed edits (all **recorded, NOT applied** — root README/AGENTS.md sit outside this issue's authorized surface; hooks-README Install paragraph is beyond the spec'd surface):
1. Root `README.md` "Runtime compatibility" Rules row: opencode/pi cells say "portable" — **now contradicted by evidence** (neither discovers rules dirs; parity is the generated AGENTS.md). Proposed: "portable (installer generates ~/.config/opencode/AGENTS.md)" / "portable (installer generates ~/.pi/agent/AGENTS.md)".
2. Root `README.md` repo-layout `scripts/install.sh` row + repo `AGENTS.md` Layout line: mention only the Codex generation — propose extending to "+ opencode/pi global AGENTS.md".
3. `.agents/hooks/README.md` Install/Automatic paragraph: could name the three generated rules files (the new parity section already documents them) — optional clause.
4. (Other repo) `keryxsolutions/AGENTS.md` Runtime compatibility: "pi deferred" now needs "pi rules parity shipped via installer; hooks extension still deferred" — overseer follow-up.
Unsupported claims found: item 1 (pre-existing, now falsified by this issue's evidence). Contract conflicts: none.

## Closeout

- **Commits (branch-local, NOT pushed — push/PR/merge/issue-status are overseer-owned):** `1550ae6` (contract revision), `71e52f6` (implementation + README + findings), `4859388` (review fix), + final artifact commit (progress + matrix).
- **Conformance matrix:** `docs/spec/opencode-pi-rules-parity.conformance.md` — audited = all Mission clauses, S-001..S-004 (incl. S-003 sub-clauses), 5 surface elements, 2 non-goals; **unreconciled = []**.
- **Amendments:** none (brief `amendments=[]`; no amendment requests arrived).
- **Test-quality gate:** no test files added (none expected — content repo; validation = reading + greps + fixture runs per repo AGENTS.md "Verifying changes").
- **User testing:** N/A (no user-facing/frontend surface — CLI installer + docs; per brief).
- **Oracle budget final:** tuple `rpw25:opr@42f143e` 1/1 verdict; tuple `rpw25:opr@1550ae6` (lineage draw) 1/1 verdict — lineage ordinary 2/2 verdicts, 2/4 attempts, exhausted; classification 0/3.
- **Model-routing drift (surfaced per hook, twice):** `claude-sonnet-5-6` postdates the oracle roster's Claude picks — recommend a `model-routing` re-evaluation pass (overseer/operator scope, not this issue).
- **Follow-ups handed to overseer:** root README + AGENTS.md doc corrections (above); keryx AGENTS.md pi note; optional upstream report to sst/opencode for the `instructions`-array hang on v2.2.5/macOS; operator's next `install.sh --org-repo=…` run wires their live machine (this lane validated on fixtures only — live config deliberately untouched per constraints).
- **Resume instruction:** none required — clean tree, all work committed on `backlog/25-opencode-pi-rules-parity`. If a new epoch is needed, start from HEAD.
