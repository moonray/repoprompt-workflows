# Loop Progress — backlog-49 decision-filing hook

## Metadata

- **Lineage:** 49
- **Epoch:** E1
- **Lifecycle state:** `blocked` (oracle readiness verdict: blocked — new epoch required after spec/plan amendment)
- **Pipeline phase:** phase2_readiness_complete_blocked
- **Invocation mode:** orchestrated (escalation principal = orchestrator/Backlog; terminal reports returned to overseer, never end-user asks)
- **Repo root:** /Users/bala/Sites/repoprompt-workflows
- **Branch / worktree:** `backlog/49-decision-filing-hook` (shared checkout with operator — re-verify branch + tree before ANY git write)
- **base_sha:** `c552eb3` (pinned current base; verified ancestor of contract commit)
- **implementation_base_sha:** `1c9ebcf`
- **HEAD at init:** `1c9ebcf6cff7603951276177043e154b06cb744b` (= contract commit; branch tip)
- **Issue:** keryxsolutions/keryxsolutions#49 (tracked there; implementation homes in repoprompt-workflows per repo-placement rule — recorded in run doc)
- **Spec identity:** docs/spec/decision-filing.md @ blob `2fc255f1db31a3867046ff3f29e5333f325c680d`
- **Plan identity:** docs/plans/decision-filing.md @ blob `475afdffdd4496db3943c09b7cb8ef2d02eab5d0`
- **contract_commit:** `1c9ebcf` (691bb22 + amendment 1c9ebcf; both commits verified present)
- **tuple_key:** `rpw49:dfh@1c9ebcf`
- **Authorization revision:** 1 — issuer `backlog-overseer-launch`, granted_at 2026-12-21
  - git_scope: `.agents/hooks/decision-filing.py`, `.agents/hooks/decision-filing.test.mjs`, `.agents/hooks/README.md`, `scripts/install.sh`, `docs/spec/decision-filing.md`, `docs/plans/decision-filing.md`, `docs/progress/backlog-49-loop.md` (all under /Users/bala/Sites/repoprompt-workflows)
  - contract_maintenance: workflow-only; contract_publication_scope: with-issue-only; doc_edits: false (nothing beyond spec'd surface + progress/matrix artifacts); issue_scope: keryx#49; stop: false
- **Responsibility:** preparation/deterministic_readiness/publication/landing/status_close/replacement/cleanup = overseer; independent_readiness/implementation_evidence = loop. Orchestrated Loop stops at `merge_ready`.
- **Constraints source:** brief constraints field (orchestrated), grounded in rpw AGENTS.md blob `7643181e7da7b64e14081cc10ab7cab1ade1ea33` (hooks rule at line 26). Applicable content:
  - Hooks are runtime-agnostic Python. Guarantee logic in `.agents/hooks/*.py` (JSON on stdin); register per backend. Prefer a reminder over a gate unless the guarantee is observably enforceable. This hook FILES rather than reminds (ratified design's act); must fail open like siblings.
  - Inline-sync contract: no workflow inlines this behavior; if any workflow references decision filing, report it.
  - Stable identifiers: S-NNN.
  - Spec ships in this change; conformance matrix at closeout per family practice.
  - Branch-local commits authorized by this orchestrated run; push/PR/merge NOT.
  - Ratified design pins (keryx#49 comment 2026-12-20): only repos with a track-work config; SessionEnd-type events only; durable local fallback record on filing failure; dedup by session+ask signature; zero new reading systems.
  - Global hard rules: minimalism, no AI-attribution lines in commits, stable identifiers.
- **Pre-existing dirtiness:** NONE — `git status --porcelain` empty at init (full snapshot: clean tree, no untracked).
- **Predecessor handoff:** none. **maintenance_outcome:** none. **amendments:** [] (ledger below).
- **Delegation capabilities (verified this run per brief):**
  - explore-role (agent_explore): `available` (resume probe E41D84DB + lane-96 usage)
  - writer sub-agent channel: `unproven` — ratified fallback = lane-direct implementation by this orchestrator
  - review independence: preserved via ask_oracle + read-only explore children (coordinator never self-reviews)
- **Oracle budget:** key `rpw49:dfh@1c9ebcf` → 1 substantive verdict / 2 transport attempts (readiness). Lineage ceilings orchestrated: 2 verdicts/4 attempts ordinary, classification 3/6.

## initialization_complete

Recorded 2026-12-21. Branch/worktree inspected without change; HEAD `1c9ebcf`; tree clean; both contract blobs verified present at contract commit `1c9ebcf` (= HEAD); base `c552eb3` ancestor-verified. Constraints read from brief + rpw AGENTS.md (blob `7643181…`) and persisted above. Next: Phase 2 — full Spec/Plan reads, tuple identity confirmation, inline readiness gate, oracle verdict.

## Phase 2 — tuple identity + inline readiness gate

**Tuple confirmation (observed):** HEAD `1c9ebcf` = contract commit; tree clean ⇒ worktree content equals blobs; spec blob `2fc255f1db31a3867046ff3f29e5333f325c680d` and plan blob `475afdffdd4496db3943c09b7cb8ef2d02eab5d0` both verified via `ls-tree 1c9ebcf`; `1c9ebcf` reachable from branch tip (is HEAD); base `c552eb3` ancestor-verified. Identity matches brief — no mismatch.

**Inline readiness gate: GO** (no blockers):
- Inputs readable; Open Questions: none (design ratified 2026-12-20).
- Scenarios S-001..S-005: stable unique IDs, observable Then outcomes (CLI invocation shape, file contents, stdout emptiness, exit codes).
- Proposed Surface complete: hook file, test file, install.sh entry, README row, spec — payload fields and paths pinned (session id, transcript path, cwd; `.agents/decisions-pending.log`; `--type decision --priority p3` noninteractive).
- Plan: ordered tasks 1–5, files/components, dependency order, validation commands, test strategy, success criteria, risk/rollback present, first safe task = 1 (pure reads).
- Repo-context alignment verified: siblings exist (`.agents/hooks/{doc-freshness-reminder,test-quality-reminder,ci-push-gate}.py` + `.test.mjs` suites + README Scripts table + install.sh registration block); track-work CLI exists (`.agents/skills/track-work/scripts/tw.py`); install.sh has 0 existing SessionEnd refs (entry is net-new, consistent).
- No spec↔plan contradictions found.

**Scenario→test map** (all at family test layer: real child process, fabricated JSONL transcripts, temp repos, fake track-work CLI on PATH/env):
- S-001 → filesystem integration — positive filing path incl. install.sh dry-run listing
- S-002 → same layer — answered/absent ask silence
- S-003 → same layer — untracked repo silence
- S-004 → same layer — CLI non-zero → fallback log + exit 0
- S-005 → same layer — repeated signature files nothing (both dedup sources)

**Task→scenario map:** T1 (family study, read-only prep → all); T2 (implement hook → S-001..S-005); T3 (tests → S-001..S-005); T4 (wire-up → S-001 install.sh clause + README surface); T5 (verify → all). **Bidirectional coverage: complete** — every scenario has ≥1 task; every task traces to scenarios or explicit prep/validation role.

**first_safe_task:** 1 (pure reads).

**Oracle budget key persisted BEFORE transport:** `rpw49:dfh@1c9ebcf` — readiness: 1 substantive verdict / 2 transport attempts. Routing: Review & Refine → Claude Opus 5.5 (medium), roster-verified via `models.*` catalog; lead-lane override id `claude_code__claude-opus-5-5:medium`.

## Phase 2 — Oracle readiness verdict (consumed budget)

**Transport:** 1 attempt, success. **Verdict delivered:** 3 lanes completed (claude-opus-5-5 ×2 lead+lane, gpt-6.3-astra-medium ×1) — **UNANIMOUS: `blocked`, spec_quality `needs_revision`**. Budget key `rpw49:dfh@1c9ebcf` consumed (1 substantive verdict / 1 transport attempt used of 1/2 permitted). No further readiness verdict possible for this tuple — correctly terminal, since amendment creates a new tuple.

### Lane reconciliation (inventory → disposition)

1. **Verdict blocked/needs_revision** — lanes 1,2,3 → `accepted` (unanimous; gates T2+).
2. **Shape-2 detection grammar unpinned** (option-line syntaxes, recommendation-marker lexicon, same-block requirement) — lanes 1,2,3 → `accepted`: verified against spec text — "at least two enumerated options plus a recommendation marker" carries no grammar. Tests would encode whatever regex the implementer picks (pass-by-construction).
3. **Transcript schema + ask tool name unspecified** ("ask_user" vs runtime-real AskUserQuestion; JSONL line grouping into turns) — lanes 1,2,3 → `accepted`: spec names no schema. Mitigating family fact (observed): README.md line 3 already pins the family standard "reads a Claude-Code-compatible JSON payload on stdin" — amendment should cite it explicitly for the transcript too.
4. **Resolution definition vs non-human user entries** (/exit echo, isMeta, local-command-stdout, interrupt) — lanes 1,2 → `accepted`: real determinism hole; a /exit-as-resolution bug would make S-001 never fire in production while fabricated tests stay green (false green). Needs spec pin + /exit-after-ask fixture.
5. **Dedup/fallback semantics** (state path/format unpinned; fallback-recorded ⇒ retry-or-skip undefined; state-write vs CLI-call ordering under crash/timeout) — lanes 1,2,3 → `accepted`. T1 evidence supplies the family precedent (below) but spec/plan must pin all three.
6. **Fallback log dirties tree + has no consumer** — lanes 1,2 → `accepted-with-nuance`: in-repo path `<repo>/.agents/decisions-pending.log` is operator-ratified (visibility is the point); "no consumer under zero-new-reading-systems" is real — amendment must state plainly whether fallback is terminal (operator reads the visible log) or retried on later runs, and rest S-005 to match.
7. **CLI contract unverified; plan invocation omits required `--title`** — lanes 1,2,3 → `accepted` **and resolved by T1 evidence** (below): plan defect confirmed — `tw create` requires `--title`.
8. **SessionEnd timeout/reason semantics; which reasons file** — lanes 1,2 → `accepted` as open: host-side timeout not verifiable from this repo; amendment must pin reason set (or state all file) and note the timeout constraint (motivates write-ahead ordering per lane 1).
9. **Spec↔plan contradiction: per-runtime availability note home** (spec: install.sh bullet; plan: README runtime-support note) — lane 2 → `accepted` as minor: family precedent (README "Runtime support…" section, lines 20-34) homes such notes in README; amendment picks one home explicitly.
10. **Conformance matrix path missing from git_scope** — lane 2 → `unresolved` (authorization-level, not spec-level): Loop Spec treats progress+conformance as mandatory operational artifacts not requiring doc_edits, but brief git_scope omits `docs/spec/decision-filing.conformance.md`. Escalated to overseer in blocked report.
11. **"Spec stays `implemented`" references a status field specs lack** — lane 2 → `accepted-as-minor` (verified: no `Status:` frontmatter exists anywhere in docs/spec/); plan-wording nit only, fix in amendment pass.

No unresolved model-level disagreements; all material claims either verified against repo/spec text or scoped into the amendment list. Lanes' enriched scenario→test maps (boundary fixtures, contract-faithful fake CLI rejecting any non-exact argv, /exit-after-ask fixture, concurrent dedup under flock, malformed-stdin fail-open cases) recorded here for the amended epoch.

## Task 1 (first_safe_task) — family study (read-only): DONE

Executed as pure reads after the blocked verdict (authorized by all three lanes' `first_safe_task`: "1 — pure reads… can run now"). No tests, code, or implementation delegations occurred.

### Verbatim ratified pins — keryx#49 comment (2026-12-20, moonray)

> Operator decision (2026-12-20): design **ratified — option (a)** — file session-ending decision requests as `type:decision` issues automatically.
>
> Scope pins (as recommended in DR-A, docs/progress/backlog-2026-11-09.md):
> - Only repos with a track-work config
> - SessionEnd-type events only
> - Durable local fallback record on filing failure
> - Dedup by session+ask signature
> - Zero new reading systems
>
> Unblocking → queued for implementation.

Cross-ref note in same thread (2026-10-22): #50 is the same observe-but-never-demand-a-decision class at the pipeline layer; kept independent — borrow, don't merge.

### CLI contract (tw.py — verified against source)

- Commands: `resolve | list | create | status | close | migrate` (tw.py:27).
- `create` flags: `--title` (REQUIRED — "create requires --title", tw.py:596-597), `--type`, `--priority`, `--label`, `--body-file` (tw.py:579-592). **Plan's invocation string omitted `--title` — plan defect.**
- Global flags: `--noninteractive` (tw.py:69) or `TW_NONINTERACTIVE=1` env (docstring); `--gh <path>` test seam (tw.py:71).
- Valid values: type `decision` ∈ {bug, feature, enhancement, decision} (tw.py:396 area `_DEFAULT_LABEL_VALUES`); priority `p3` ∈ {p0..p3}.
- Output contract: exactly ONE JSON envelope on stdout `{"ok":…}`; exit 0 success / 1 failure / 2 usage (docstring, tw.py:4-9). `create` reads the body from `--body-file` path (tw.py:621-626).
- Repo resolution: tw.py itself runs `git rev-parse --show-toplevel` (tw.py:110) — hook can pass cwd through.

### State-recording precedent (ci-push-gate.py — verified)

> State: `$CI_GATE_STATE` or `~/.local/state/ci-push-gate/state.json`; read-modify-write serialized via a flock sidecar so concurrent sessions cannot erase each other's pendings. (ci-push-gate.py:49-51; STATE_DEFAULT :78; flock LOCK_EX :130)

⇒ Family answer for dedup state: user-state-dir JSON **outside the repo**, env-overridable for tests, flock-serialized. Resolves the "where" half of gap 5; spec must still pin path + format + ordering.

### Install/wire-up precedent (verified)

- `install.sh --dry-run` exists (install.sh:6,25); merges are JSON-parsed via python3, backup-first, "never duplicates an entry" (install.sh:143); dry-run prints `[dry-run] <path>: +N -M hook registrations (nothing written)` (:235,:338).
- Claude Code registration lives in `register_claude_settings`' regs loop (install.sh:51: `for s in test-quality-reminder spec-quality-reminder … ci-push-gate …`). No SessionEnd registrations exist today (0 refs) — entry is net-new.
- README wiring rule (README.md:95): new hook ⇒ add registration in install.sh `regs` **and** a settings.json entry in README's manual block; symlink is automatic (installer scans dir).
- Runtime-support notes home: README "Runtime support…" sections (README.md:20-34) — precedent for the Codex/opencode SessionEnd availability note (gap 9's answer: README, per family practice).
- Family payload standard (README.md:3): "runtime-agnostic Python that reads a Claude-Code-compatible JSON payload on stdin".

### Inline-sync constraint check (verified)

`grep -rniE 'decision-filing|decisions-pending'` over `.agents/` + `scripts/`: **NONE** outside the spec+plan themselves. No workflow or skill inlines/references decision filing — constraint satisfied; nothing to report.

## Task ledger

| task | source | status | evidence |
|---|---|---|---|
| T1 family study | Plan task 1 | `done` (read-only) | verbatim pins + CLI contract + state/install/README precedents above; inline-sync check clean |
| T2 implement hook | Plan task 2 | `blocked` | oracle gaps 2-6, 8 unresolved in spec/plan |
| T3 tests | Plan task 3 | `blocked` | same — tests would encode unpinned choices (pass-by-construction) |
| T4 wire-up | Plan task 4 | `blocked` | depends on T2; gap 9 (note home) needs amendment pick |
| T5 verify | Plan task 5 | `blocked` | depends on T2-T4 |

## Review and escape ledger

(populated per task)

## Validation and resume log

| when | command | result |
|---|---|---|
| init | `git -C /Users/bala/Sites/repoprompt-workflows status --porcelain` | clean (empty) |
| E1 | `git ls-tree 1c9ebcf -- docs/spec/decision-filing.md docs/plans/decision-filing.md` | blobs 2fc255f1 / 475afdff — match brief |
| E1 | `gh issue view 49 -R keryxsolutions/keryxsolutions --comments` | ratified pins captured verbatim (above) |
| E1 | `grep add_argument tw.py` + main() read | empty (no argparse) → manual dispatch; create surface verified :579-608 |
| E1 | `grep -rniE 'decision-filing\|decisions-pending' .agents/ scripts/` | NONE outside spec+plan (constraint satisfied) |
| E1 | `grep -rn SessionEnd scripts/install.sh` | 0 existing refs — registration entry net-new |
| E1 | ask_oracle readiness (3 lanes, Opus 5.5 lead) | verdict: blocked / needs_revision — unanimous |
| E2 | `git ls-tree 455b17d -- docs/spec/decision-filing.md docs/plans/decision-filing.md` | blobs e0806efc / 76dca799 — match brief |
| E2 | T1 re-verify greps (tw.py create surface; ci-push-gate state/flock; install.sh SessionEnd count; README pins) | all unchanged from E1 record; install.sh SessionEnd refs = 0 |
| E2 | ask_oracle readiness attempt 1 (3 lanes) | FAILED DELIVERY — contract docs not in oracle context; 0 substantive verdicts; 1/2 transports used |
| E2 | ask_oracle readiness attempt 2 (3 lanes, docs inlined verbatim) | verdict: blocked / needs_revision — unanimous; 1 substantive verdict consumed; 2/2 transports used — budget exhausted |
| E2 | transcript probes (`~/.claude/projects/-Users-bala-Sites-keryxsolutions/*.jsonl`, read-only python3 -I) | ask_user input = questions[].question; answer rides in user-type tool_result; assistant entries single-block 868/0; timed_out observed ×2 |

**Last safe checkpoint:** post-T1 (HEAD `1c9ebcf`; only this progress doc dirty — the one disclosed owned path).
**Resume instruction (next epoch):** re-verify branch `backlog/49-decision-filing-hook` + HEAD; require NEW spec/plan blobs + new contract_commit (amended per blocked report) → new tuple key → fresh oracle readiness budget; then re-run Phase 2 gate. This epoch's T1 evidence above remains valid (read-only facts about family + CLI + issue pins) unless the amendment changes those surfaces.

## Context exception log

(empty)

## Amendment ledger

| id | issuer | classification | scope | auth before→after | status | evidence |
|---|---|---|---|---|---|---|
| (none) | | | | | | |

---

# Epoch E2

## Metadata (E2)

- **Lineage:** 49
- **Epoch:** E2 (predecessor E1 blocked at readiness on tuple `rpw49:dfh@1c9ebcf`; amendment landed as contract r2 commit `455b17d` — spec+plan REV 2)
- **Lifecycle state:** `blocked` (oracle readiness verdict: blocked — unanimous, 3/3 lanes; spec r3 amendment required, new epoch E3 after it)
- **Pipeline phase:** phase2_readiness_complete_blocked
- **Invocation mode:** orchestrated (escalation principal = orchestrator/Backlog; terminal reports returned to overseer, never end-user asks)
- **Repo root:** /Users/bala/Sites/repoprompt-workflows
- **Branch / worktree:** `backlog/49-decision-filing-hook` (shared checkout with operator — re-verify branch + tree before ANY git write)
- **base_sha:** `c552eb3` (unchanged; ancestor-verified against contract commit again this epoch)
- **implementation_base_sha:** `455b17d` (= contract r2 commit; branch tip)
- **HEAD at E2 init:** `455b17dbf1bd469afc3bee7eaaded533538d580f` (observed; tree clean — full porcelain snapshot empty)
- **Issue:** keryxsolutions/keryxsolutions#49 (unchanged)
- **Spec identity:** docs/spec/decision-filing.md REV 2 @ blob `e0806efc5f267a0de73ca423424cabba93291d5e` (verified via ls-tree 455b17d)
- **Plan identity:** docs/plans/decision-filing.md REV 2 @ blob `76dca799adf6d482ca29823ef9a01780b7005adc` (verified via ls-tree 455b17d)
- **contract_commit:** `455b17d`; **tuple_key:** `rpw49:dfh2@455b17d`
- **Authorization revision:** 1 — issuer `backlog-overseer-launch`, granted_at 2026-12-21 (carried forward from E1; no amendments since)
  - git_scope: `.agents/hooks/decision-filing.py`, `.agents/hooks/decision-filing.test.mjs`, `.agents/hooks/README.md`, `scripts/install.sh`, `docs/spec/decision-filing.md`, `docs/spec/decision-filing.conformance.md`, `docs/plans/decision-filing.md`, `docs/progress/backlog-49-loop.md` — all under /Users/bala/Sites/repoprompt-workflows (E1's gap-10 escalation resolved: conformance matrix path now in scope)
  - contract_maintenance: workflow-only; contract_publication_scope: with-issue-only; doc_edits: false (nothing beyond spec'd surface + progress/matrix artifacts); issue_scope: keryx#49; stop: false
- **Responsibility:** preparation/deterministic_readiness/publication/landing/status_close/replacement/cleanup = overseer; independent_readiness/implementation_evidence = loop. Orchestrated Loop stops at `merge_ready`.
- **Constraints source:** brief constraints field (orchestrated), grounded in rpw AGENTS.md blob `7643181e7da7b64e14081cc10ab7cab1ade1ea33` (re-verified unchanged this epoch). Applicable content identical to E1's persisted copy (hooks rule, inline-sync contract, stable identifiers S-NNN, branch-local-commits-only, ratified design pins, global hard rules).
- **Pre-existing dirtiness:** NONE — `git status --porcelain` empty at E2 init.
- **Predecessor handoff:** E1 blocked report (this doc, above) — T1 family-study evidence verbatim therein; still valid, re-verify cheaply per plan task 1. **maintenance_outcome:** none. **amendments:** [] (E2 ledger below).
- **Delegation capabilities (carried from brief, verified E1):** explore-role `available`; writer sub-agent `unproven` — ratified fallback = lane-direct implementation by this orchestrator; review independence via ask_oracle + read-only explore children (coordinator never self-reviews).
- **Oracle budget:** key `rpw49:dfh2@455b17d` → 1 substantive verdict / 2 transport attempts (readiness; fresh tuple, fresh budget). E1's `rpw49:dfh@1c9ebcf` budget spent, does not carry over. Lineage ceilings orchestrated: 2 verdicts/4 attempts ordinary, classification 3/6 (E1 used 1 verdict/1 attempt).
- **Toolchain (resolved from brief):** `node --test .agents/hooks/decision-filing.test.mjs`; `node --test .agents/hooks/*.test.mjs`; `scripts/install.sh --dry-run`. TEST-QUALITY GATE mandatory after last test-file edit (affected suite + test-quality skill in-session, outputs verbatim).

## initialization_complete (E2)

Recorded 2026-12-21. Branch/worktree inspected without change: branch `backlog/49-decision-filing-hook`, HEAD `455b17d`, porcelain empty. Both contract blobs verified at contract commit `455b17d` (= HEAD); `c552eb3` base ancestor-verified; `455b17d` reachable from branch tip (is HEAD). AGENTS.md constraints blob unchanged (`7643181`). Identity matches brief — no mismatch. Next: Phase 2 — full Spec/Plan reads (REV 2), inline readiness gate, oracle verdict on fresh budget.

## Phase 2 (E2) — tuple identity + inline readiness gate

**Tuple confirmation (observed):** HEAD `455b17d` = contract commit; tree clean ⇒ worktree equals blobs; spec blob `e0806efc…` + plan blob `76dca799…` verified via `ls-tree 455b17d`; base `c552eb3` ancestor-verified; identity matches brief.

**Inline readiness gate: GO.** E1's eleven reconciled gaps checked against r2 text:
- gap 2 (shape-B grammar) → pinned: option-line regex `^\s*(?:[-*•]|\d+[.)])\s+\S`, ≥2 consecutive, marker lexicon recommend/recommended/recommendation/suggested/prefer (case-insensitive), same message.
- gap 3 (transcript schema + tool names) → pinned: JSONL one object/line; entries with `type` + `message.content` array of `{type:"text"|"tool_use"|"tool_result"}` blocks; tool names `ask_user`, `mcp__RepoPromptCE__ask_user`.
- gap 4 (resolution rule) → pinned in S-002: answer = user-type entry with non-empty human-authored text block; excludes isMeta, command/local-command wrappers + `/command`-echo-only text, tool_result-only, system/summary.
- gap 5 (dedup/fallback/state/ordering) → pinned: state at `$DECISION_FILING_STATE` else `~/.local/state/decision-filing/state.json` (flock sidecar); write-ahead signature before invocation; sha256(session_id + whitespace-collapsed case-folded ask text).
- gap 6 (fallback terminal vs retry) → pinned: no automatic retry; log is the durable human/tooling pickup; timed-out call never re-invoked.
- gap 7 (CLI `--title`) → pinned in S-001 invocation; re-verified vs tw.py source this epoch.
- gap 8 (reason set + timeout) → pinned: any reason value; 20-second subprocess timeout.
- gap 9 (runtime-note home) → pinned: README ("README is the family's home for it").
- gap 10 (matrix path scope) → resolved in brief git_scope (`docs/spec/decision-filing.conformance.md` now listed).
- gap 11 (spec-status wording) → gone from plan r2.
- E1 lanes' enriched fixtures (boundary shapes, contract-faithful fake CLI, /exit-after-ask, concurrent dedup, malformed stdin) carry into T3.

**Minor non-blocking observations (surfaced to oracle):** (a) shape-A "ask text" extraction (tool_use input → `questions[].question`) not field-level pinned; natural resolution exists and tests will pin it. (b) plan pins CLI default `~/.claude/skills/track-work/scripts/tw.py` vs spec's generic "runtime-discovery location" — plan resolves spec generality; path verified to exist on this machine.

**Task 1 (plan r2, first_safe_task) — re-verify E1 evidence: DONE (read-only).** tw.py create surface (`--title` required + flags + `--noninteractive`), ci-push-gate state pattern (env override + `~/.local/state/` + flock LOCK_EX), install.sh 0 SessionEnd refs, README payload/runtime-support/wiring pins — all re-verified this epoch, unchanged from E1's record.

**Scenario→test map** (single family layer: real child process, fabricated JSONL transcripts, temp repos, fake `tw` via `$DECISION_FILING_TW`, fake state via `$DECISION_FILING_STATE`):
- S-001 → filesystem integration: positive filing, exact argv (`create --title … --type decision --priority p3 --body-file <tmp> --noninteractive`), write-ahead ordering, state ref on success, exit 0; + install.sh --dry-run registration listing
- S-002 → same: answered (human text) / absent / non-answer (isMeta, command echo, tool_result-only) → silent
- S-003 → same: untracked repo + non-git cwd → silent
- S-004 → same: CLI exit-nonzero / non-envelope stdout / >20s timeout (one ~20s test) → fallback line + exit 0, no retry
- S-005 → same: state `filed` + state `failed` + fallback-log line → no second call/line

**Task→scenario map:** T1 re-verify (prep → all; done); T2 implement → S-001..S-005; T3 tests → S-001..S-005; T4 wire-up → S-001 install.sh clause + README surface; T5 verify → all. **Bidirectional coverage: complete.**

**first_safe_task:** 1 — executed (above).

**Oracle budget key persisted BEFORE transport:** `rpw49:dfh2@455b17d` — readiness: 1 substantive verdict / 2 transport attempts. Routing per model-routing skill (verified this epoch): verdict → Review & Refine → Claude Opus 5.5 (medium); lead-lane override id `claude_code__claude-opus-5-5:medium` (verdict, not contested tie-break → lead-lane override, not full-group fanout).

### Oracle verdict — BLOCKED (unanimous, substantive; budget exhausted)

**Transport attempt 2 (final permitted): SUCCESS** — both r2 documents inlined verbatim in the message + added to selection; 3 lanes completed (opus-5-5 lead+lane, astra lane), all read the contract. **Verdict: `blocked` / `needs_revision` — UNANIMOUS.** Budget `rpw49:dfh2@455b17d`: 1 substantive verdict consumed / 2 transport attempts used — **exhausted**. Lineage totals (orchestrated ceilings 2 verdicts/4 attempts): 2/2 verdicts, 3/4 attempts. No further oracle work possible this lineage; a new tuple needs a fresh overseer-issued budget.

### Lane reconciliation (attempt-2 group; attempt-1 record preserved below)

1. **Verdict blocked/needs_revision** — lanes 1,2,3 → `accepted` (unanimous; authoritative — T2–T5 stay blocked).
2. **Shape-A turn-boundary + answer-transport contradiction (the core defect)** — lanes 1,2 (blocking) → `accepted`, **verified against observed transcripts this epoch** (see T1-extension below): S-002 excludes tool_result-only entries as answers, but the ask_user answer IS a tool_result in a user-type entry; and assistant entries are single-block, so "final assistant turn" is undefined across the split. Either reading fails: last-assistant-entry-only misses the timed-out-ask→halt-text pattern (the primary case); everything-since-last-human-text files answered asks (mission-breaking noise). Proposed r3 pin (lanes 1+2 agree): final assistant turn = all assistant entries after the last answer-qualifying entry; shape-A ask resolved by its `tool_use_id`-matched tool_result carrying an answer (not `timed_out:true`, not error); S-002's tool_result exclusion applies to everything except that matched result.
3. **Shape-A ask-text extraction unpinned** — lane 3 (blocking) vs lanes 1,2 (non-blocking, fold into r3) → `accepted` as fold-in (split moot under blocked verdict). Observed schema pins the natural reading: `input.questions[].question` (keys header/id/options/question observed). r3 should pin: multi-question join (both lanes propose `\n`-join, title = first line/first question), fallback chain for non-conforming input, and whether native `AskUserQuestion` is in/out of scope.
4. **Write-ahead `pending` state absent from S-005's dedup enumeration** — lane 3 (blocking) vs lanes 1,2 (non-blocking note: "any state row must count as dedup hit") → `accepted` as fold-in: S-005 enumerates only `filed`/`failed`, but S-004's "unknown-state calls must not double-file" implies pending suppresses. r3 pin: any recorded signature (pending/filed/failed) is dedup-positive; pending row carries recovery info (title, session, signature, repo).
5. **Non-blocking notes carried for r3/implementation records** — shape-B precision risk ("Recommended next steps:" summaries can match shape B; consider question-mark/decision-wording guard or accept as known precision cost) [lane 2]; fallback log inside repo dirties the tree → r3 decides gitignore vs committed artifact [lane 2]; install.sh dry-run assertion belongs to T4/T5 [lane 1 — already mapped]; optional extra CLI discovery path `~/.agents/skills/…` for Codex/opencode + README note [lane 1].
6. **Overseer-ledger side-notes (outside this run's git_scope — report only)** — keryx ledger row read "E2 dispatched/implementing" while readiness was pending; tuple prefix `rpw49` vs sibling rows' keryx-issue prefixes [attempt-1 lanes + lane 2].

### Task 1 extension (read-only, post-verdict) — transcript ground-truth capture: DONE

Bounded probes of `~/.claude/projects/-Users-bala-Sites-keryxsolutions/*.jsonl` (read-only; grounds the r3 amendment in observation, not inference):
- **Observed ask_user tool_use** (file 29bd84c2…jsonl line 166): entry `type:"assistant"`, name `mcp__RepoPromptCE__ask_user`, single-block content `['tool_use']`, input keys `['questions']`, `questions[0]` keys `['header','id','options','question']`.
- **Observed answer transport**: matching entry `type:"user"`, content `[{tool_use_id, type:"tool_result", content:[{type:"text", text:"```json\n{ \"answers\" …"}]}]` — the human's answer rides inside a tool_result. **Contradiction confirmed as observed fact.**
- **Observed entry structure**: assistant entries single-block 868 / multi-block 0 — assistant replies split one block per JSONL entry; "final assistant turn" genuinely needs a segmentation pin.
- `timed_out` observed in 2 tool_result entries (occurs in practice).

## Task ledger (E2)

| task | source | status | evidence |
|---|---|---|---|
| T1 re-verify E1 evidence | Plan task 1 | `done` (read-only) | tw/ci-push-gate/install.sh/README pins re-verified unchanged; + transcript ground-truth capture above |
| T2 implement hook | Plan task 2 | `blocked` | oracle gap 2 (shape-A turn/resolution contradiction) — spec r3 required |
| T3 tests | Plan task 3 | `blocked` | same — tests would lock in an arbitrary turn reading (pass-by-construction) |
| T4 wire-up | Plan task 4 | `blocked` | depends on T2; r3 also carries shape-B/CLI-discovery notes |
| T5 verify | Plan task 5 | `blocked` | depends on T2–T4 |

**Lifecycle state (E2):** `blocked` — new epoch (E3) required after spec r3 amendment. Pipeline phase: `phase2_readiness_complete_blocked`. No tests, code, implementation delegations, or wire-up edits were made this epoch; only the owned progress doc was written.

**E2 close-out (git):** progress doc committed branch-local (see validation log); no push/PR/issue-status changes (overseer-owned).

**Resume instruction (E3):** overseer amends spec (r3) — required pins: (1) final-assistant-turn segmentation over single-block entries; (2) shape-A resolution via `tool_use_id`-matched tool_result (answer, not timed_out/error), S-002 exclusion narrowed to unmatched/foreign tool_results; (3) shape-A ask-text extraction (`input.questions[].question`, multi-question join, fallback chain, AskUserQuestion in/out); (4) pending-state dedup-positive pin; optionally (5) shape-B precision guard, (6) fallback-log gitignore decision, (7) extra CLI discovery path. New contract commit → new tuple key → fresh oracle budget → re-run Phase 2. This epoch's transcript observations and T1 evidence remain valid for r3 drafting.

### Transport attempt 1 — FAILED DELIVERY (no substantive verdict consumed)

3 lanes completed (opus-5-5 lead+lane, astra lane); **all three returned `blocked` on missing inputs only** — neither r2 contract document reached oracle context (selection carried keryxsolutions run docs; rpw git-diff machinery failed), and lanes have no file-read tool. All three explicitly declined to verdict the contract (empty maps by design, "needs_revision" = unreadable, not a defect) and requested re-dispatch with full document contents. **Budget accounting: 0 substantive verdicts used; 1 of 2 transport attempts used.** Lane guidance carried into attempt 2: (a) shape-A extraction pin likely blocking if unpinned (ask-text feeds the dedup signature — pass-by-construction risk) + pin multi-question rule + state AskUserQuestion in/out; (b) CLI default path non-blocking given the env override exists. Lane side-notes on the overseer's keryx ledger (E2 row wording, a4aa43a-vs-1c9ebcf) resolve without action: `a4aa43a` IS E1's progress-doc commit (log-verified); keryx-repo ledger edits are outside this run's git_scope — noted for the overseer report only. **Remediation for attempt 2:** add both contract files to the shared selection AND inline both documents verbatim in the message (deterministic delivery).
