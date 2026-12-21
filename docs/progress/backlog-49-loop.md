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
| E3 | `git ls-tree e5ed6cd` + `git hash-object` (spec+plan) | blobs 3a83a68f / 804321ab — match brief; worktree equals blobs |
| E3 | ask_oracle readiness (3 lanes: opus-5.5 lead+lane, astra; docs inlined verbatim) | verdict: blocked / needs_revision — UNANIMOUS; budget rpw49:dfh3@e5ed6cd 1/1 verdicts, 1/2 transports — exhausted |
| E3 | tw.py greps + reads (:62-79, :188-230, :562-670) | --noninteractive anywhere in argv; config detection = `.agents/track-work.config.md` only (no AGENTS.md/CLAUDE.md alternative); create envelope item ref = `item.id` |
| E3 | transcript payload probe (36 files, keys only) | timed_out ×9 + skipped ×23 = payload TOP-LEVEL keys (fenced JSON `{answers,elapsed_seconds,skipped,timed_out}`), never structural; is_error ×1492 = structural block key; unparseable payloads occur |
| E3 | `grep -cn SessionEnd scripts/install.sh`; README.md:95 re-read | 0 refs (net-new confirmed); wiring rule verbatim (regs + manual-block entry) |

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

---

# Epoch E3

## Metadata (E3)

- **Lineage:** 49
- **Epoch:** E3 (predecessor E2 blocked at readiness on tuple `rpw49:dfh2@455b17d`; r3 amendment landed as contract commit `e5ed6cd` — spec+plan REV 3, "observed-schema turn/resolution/extraction pins")
- **Lifecycle state:** `blocked` (oracle readiness verdict: blocked — unanimous 3/3; spec+plan r4 amendment required, new epoch E4 after it)
- **Pipeline phase:** phase2_readiness_complete_blocked
- **Invocation mode:** orchestrated (escalation principal = orchestrator/Backlog; terminal reports returned to overseer, never end-user asks)
- **Repo root:** /Users/bala/Sites/repoprompt-workflows
- **Branch / worktree:** `backlog/49-decision-filing-hook` (shared checkout with operator — re-verify branch + tree before ANY git write)
- **base_sha:** `c552eb3` (ancestor-verified against e5ed6cd this epoch)
- **implementation_base_sha:** `e5ed6cd` (= contract r3 commit; branch tip; no implementation exists yet — E1/E2 blocked pre-implementation)
- **HEAD at E3 init:** `e5ed6cdbc4de816090d97126beeea9340a7dedfe` (observed; tree clean — full porcelain snapshot empty)
- **Issue:** keryxsolutions/keryxsolutions#49 (unchanged)
- **Spec identity:** docs/spec/decision-filing.md REV 3 @ blob `3a83a68f99b72b907868df4f60cfa760f60abe4e` (verified via ls-tree e5ed6cd + worktree hash-object)
- **Plan identity:** docs/plans/decision-filing.md REV 3 @ blob `804321ab405ea6d333b7f3ec46495fac2c3041f5` (same verification)
- **contract_commit:** `e5ed6cd`; **tuple_key:** `rpw49:dfh3@e5ed6cd`
- **Authorization revision:** 1 — issuer `backlog-overseer-launch`, granted_at 2026-12-21 (carried forward; no amendments since E1)
  - git_scope: `.agents/hooks/decision-filing.py`, `.agents/hooks/decision-filing.test.mjs`, `.agents/hooks/README.md`, `scripts/install.sh`, `docs/spec/decision-filing.md`, `docs/spec/decision-filing.conformance.md`, `docs/plans/decision-filing.md`, `docs/progress/backlog-49-loop.md` — all under /Users/bala/Sites/repoprompt-workflows
  - contract_maintenance: workflow-only; contract_publication_scope: with-issue-only; doc_edits: false (nothing beyond spec'd surface + progress/matrix artifacts); issue_scope: keryx#49; stop: false
- **Responsibility:** preparation/deterministic_readiness/publication/landing/status_close/replacement/cleanup = overseer; independent_readiness/implementation_evidence = loop. Orchestrated Loop stops at `merge_ready`.
- **Constraints source:** brief constraints field (orchestrated), grounded in rpw AGENTS.md (hooks rule line 26). Applicable content identical to E1/E2 persisted copies: runtime-agnostic Python hooks (JSON on stdin, register per backend, fail open like siblings); inline-sync contract (re-check cheaply at wire-up); stable identifiers S-NNN; branch-local commits authorized, push/PR/merge NOT; ratified pins (track-work-config repos only; SessionEnd-type events only; durable local fallback on filing failure; dedup by session+ask signature; zero new reading systems); minimalism; no AI-attribution lines.
- **Pre-existing dirtiness:** NONE — `git status --porcelain` empty at E3 init.
- **Predecessor handoff:** E2 blocked report (above) — transcript ground-truth + T1 family evidence verbatim therein; valid unless r3 changed those surfaces (re-verify cheaply). **maintenance_outcome:** none (r3 amendment was overseer contract maintenance outside Loop, landed as e5ed6cd before E3 init). **amendments:** [] (E3 ledger below).
- **Delegation capabilities (per brief, carried):** explore-role (agent_explore) `available`; writer sub-agent channel `unproven` — ratified fallback = lane-direct implementation by this orchestrator; review independence via ask_oracle + read-only explore children (coordinator never self-reviews its own authored work).
- **Oracle budget:** key `rpw49:dfh3@e5ed6cd` → 1 substantive verdict / 2 transport attempts (readiness; fresh tuple, fresh overseer-issued grant — prior budgets spent, do not carry). Lineage accounting note: E1+E2 consumed 2 verdicts / 3 transport attempts; this tuple's grant is recorded and spent per-key. **TRANSPORT DISCIPLINE (E2 lesson, mandatory):** INLINE both contract documents verbatim in the oracle message — never rely on selection/context machinery for delivery.
- **Toolchain (from brief):** `node --test .agents/hooks/decision-filing.test.mjs`; `node --test .agents/hooks/*.test.mjs` (full hooks suite green); `scripts/install.sh --dry-run`. TEST-QUALITY GATE mandatory after last test-file edit: run affected suite AND invoke test-quality skill in-session; record ALL outputs verbatim herein.

## initialization_complete (E3)

Recorded 2026-12-21. Branch/worktree inspected without change: branch `backlog/49-decision-filing-hook`, HEAD `e5ed6cd`, porcelain empty. Both contract blobs verified at contract commit `e5ed6cd` (= HEAD) via ls-tree AND worktree hash-object (worktree equals blobs); paths tracked+clean; `c552eb3` base ancestor-verified; `e5ed6cd` reachable from branch tip (is HEAD). Identity matches brief — no mismatch. Next: Phase 2 — full Spec/Plan reads (REV 3), inline readiness gate, oracle verdict on fresh tuple budget (docs inlined verbatim).

## Phase 2 (E3) — tuple identity + inline readiness gate

**Tuple confirmation (observed):** HEAD `e5ed6cd` = contract commit; tree clean ⇒ worktree equals blobs (hash-object verified both); spec blob `3a83a68f…` + plan blob `804321ab…` verified via ls-tree; base `c552eb3` ancestor-verified. Identity matches brief.

**Inline readiness gate: GO.** E2's r3-required pins checked against r3 text:
1. final-assistant-turn segmentation → pinned (Transcript model + S-006: assistant entries after the last human text turn or successful ask answer, concatenated; single-block-entry reality grounded in observed 868:0).
2. shape-A resolution → pinned (ask answer = `tool_use_id`-matched tool_result, successful payload — not `timed_out:true`, not `is_error:true`, parsed answer not `skipped:true`; skipped resolves; S-001 files timed_out-only; S-002 silent on answered/skipped).
3. shape-A ask-text extraction → pinned (`questions[].question` joined `" · "`; fallback stable sorted-keys JSON first 200 chars; title = earliest unanswered ask's first question ≤80 chars; `AskUserQuestion` in scope as ask tool name).
4. pending-state dedup → pinned (S-005: `pending|filed|failed` + fallback-log line all dedup-positive).
5. shape-B precision guard → pinned (S-006: ≥2 consecutive option lines + recommendation marker within two lines + decision context (`?` before block OR decision verb); imperative "Recommended next steps:" list fails context ⇒ silent).
6. fallback-log gitignore → pinned (README note: repo-owner policy; this change adds no ignore rules).
7. extra CLI discovery path → pinned (`$DECISION_FILING_TW` → `~/.claude/skills/track-work/scripts/tw.py` → `~/.agents/skills/track-work/scripts/tw.py`; none → fallback record + exit 0).

Open Questions: none. Scenarios S-001..S-006: stable unique IDs, observable Then outcomes. Proposed Surface complete (hook, tests, install.sh entry, README row + runtime note + gitignore-policy note, spec, conformance matrix; payload fields + env seams pinned). Plan: ordered tasks 1–5, expected files, dependency order, validation commands, test strategy, risk/rollback, success criteria. No spec↔plan contradiction found (plan's `python3 <tw>` prefix is the invocation realization of spec's `tw create …` string; ask-text join separator pinned `" · "` in both roles).

**Scenario→test map** (single family layer: real child process, fabricated JSONL transcripts in pinned shape, fake `tw` via `$DECISION_FILING_TW` capturing invocations, state via `$DECISION_FILING_STATE`):
- S-001 → positive filing: exact argv (`create --title … --type decision --priority p3 --body-file <tmp> --noninteractive`), earliest-unanswered anchor, multiple asks → one filing, write-ahead ordering, state `filed` + item ref, exit 0; + `install.sh --dry-run` SessionEnd listing
- S-002 → answered / skipped (`skipped:true`) → silent (no invocation, empty stdout, exit 0)
- S-003 → untracked repo / non-git cwd → silent
- S-004 → CLI non-zero / no single-JSON envelope / >20s timeout → exactly one fallback line (title, session, signature, repo, timestamp, failure class), exit 0, no retry
- S-005 → state pending/filed/failed + fallback-log line → no second invocation, no second line
- S-006 → genuine final-assistant-text decision ask files; imperative "Recommended next steps:" action list silent

**Task→scenario map:** T1 re-verify (prep → all, read-only); T2 implement → S-001..S-006; T3 tests → S-001..S-006; T4 wire-up → S-001 install.sh clause + README surface; T5 verify → all. **Bidirectional coverage: complete** — every scenario ≥1 task; every task traces to scenarios or explicit prep/validation role.

**first_safe_task:** 1 (pure reads).

**Oracle budget key persisted BEFORE transport:** `rpw49:dfh3@e5ed6cd` — readiness: 1 substantive verdict / 2 transport attempts. Routing carried from E1/E2 model-routing verification (Review & Refine → Claude Opus 5.5 medium; lead-lane override `claude_code__claude-opus-5-5:medium`). **Transport:** both r3 documents INLINED VERBATIM in the oracle message + files added to selection (E2 attempt-2 success formula).

## Phase 2 (E3) — Oracle readiness verdict (consumed budget)

**Transport attempt 1 of 2: SUCCESS** — both r3 docs inlined verbatim in the message + in selection; 3 lanes completed (opus-5.5 lead + lane, astra lane), all read the contract. **Verdict: `blocked` / `needs_revision` — UNANIMOUS (3/3).** Budget key `rpw49:dfh3@e5ed6cd`: 1 substantive verdict consumed / 1 transport attempt used — **tuple budget exhausted**. Lineage accounting (per-key, reported separately): E1 `rpw49:dfh@1c9ebcf` 1 verdict/1 attempt; E2 `rpw49:dfh2@455b17d` 1 verdict/2 attempts; E3 `rpw49:dfh3@e5ed6cd` 1 verdict/1 attempt — all spent; no further oracle work without a fresh overseer-issued budget.

### Lane reconciliation (inventory → disposition)

1. **Verdict blocked/needs_revision** — lanes 1,2,3 → `accepted` (unanimous, authoritative; T2–T5 stay blocked).
2. **Shape-B filing projection undefined** (ask text, title, signature for S-006(a); and how single-block assistant entries join into the final assistant text) — lanes 1,2,3 → `accepted`: verified against text — S-001/S-005 define extraction + signature only via tool_use input (shape A); S-006(a) says "files exactly one item" with no projection; plan T2 gives detection grammar only. Tests would assert whatever title/signature the implementer invents (pass-by-construction).
3. **skipped semantics contradiction** — lane 3 → `accepted`: verified — Transcript model defines an ask answer as "not `timed_out:true`, not `is_error:true`, and its parsed answer JSON not `skipped:true`" yet parenthesizes "(a conscious skip resolves the ask)"; S-002 counts "`skipped:true` skips" as successful answers (silent) while S-001 files on "no successful answer anywhere later" — a skipped-only transcript satisfies both rules. r4 needs one resolved predicate (matched non-error non-timeout result carrying an answer OR a conscious skip) used consistently by S-001, S-002, plan T2, and final-text segmentation.
4. **timed_out/skipped field location + payload parsing unpinned** — lanes 1,2 → `accepted`: spec names no field location (block field vs key inside the fenced payload), no fence-stripping rule for the observed ```` ```json ```` answer text, no unparseable-payload default, no AskUserQuestion native (non-JSON) result handling. E2 observation shows answers ride as fenced JSON text inside `tool_result.content` but did NOT locate `timed_out`. False-green risk on the primary production case (timed-out ask read as answered). Ground-truth probe run this epoch — see Task 1 extension below.
5. **Human-text-answers ambiguity** — lane 1 (blocking) vs lane 2 (model-only reading acceptable as recorded precision cost) → `accepted` as ambiguity; resolution choice `unresolved` for r4 to pick: S-001's "the case where later human text turns never answer it" and plan T3's "ask followed by unrelated human text" imply a related/unrelated judgment nothing pins; under the formal Transcript model human text never resolves an ask (clause vacuous). Lane 1 proposes pinning human-text-resolves; lane 2 records never-resolves as a known accepted precision cost. Both proposals preserved for r4.
6. **Shape-B grammar underspecified; S-006(b) guarantee broken** — lanes 1,3 (blocking) + lane 2 (non-blocking caveat) → `accepted`: regex flags unstated (uppercase `A.` unmatched without case-insensitivity); `\*{0,2}\(?[a-z][).\s]` cannot match `**A.** text` (closing `**` precedes the space); decision verbs lack word boundaries (`optional`, `picked`, `pick up`, `decisions-pending.log` all match `/option|pick|decide/`) so lane 3's counterexample — "Recommended next steps: 1. Install optional dependencies 2. Run tests" — passes decision-context and files, contradicting S-006(b); "within two lines of the option block" side (before/after) unstated.
7. **tw.py `--noninteractive` placement after `create` subcommand unverified** (manual dispatch) — lanes 1,2 (T1 prechecks) → probed this epoch (below).
8. **Plan T4 omits README manual settings.json block entry** (family wiring rule README.md:95: new hook ⇒ install.sh regs AND README manual-block settings entry) — lane 1 → `accepted` (rule E1-verified); r4 T4 addition.
9. **Plan lacks explicit success-criteria section; no task names the conformance matrix** — lane 1 → `accepted-as-minor` (Loop workflow owns the closeout matrix at Phase 6 regardless; r4 should name both).
10. **Dry-run assertion must verify the actual SessionEnd entry, not aggregate counts** — lane 3 → `accepted` as r4/T3 test detail.

No unresolved model-level disagreements beyond item 5's resolution choice (both proposals recorded). Lanes' enriched fixture guidance carried for r4: contract-faithful fake `tw` rejecting any non-exact argv; fixtures copied from observed shapes (incl. timed_out/skip); boundary fixtures (interrupted option lines, recommendation-distance, split assistant entries); S-005 concurrency/flock + normalization-equivalence (whitespace/case) + distinct-session cases; S-006 negative containing `optional dependencies`; positive fixtures in `1.` / `A)` / `**A.**` formats.

## Task 1 (E3, first_safe_task) — re-verify + ground-truth extension: DONE (read-only)

Executed after the blocked verdict (all three lanes authorized first-safe-task reads pre-amendment). Probes orchestrator-direct per plan task 1 ("re-verify cheaply") and E2's T1-extension precedent; structural keys only, no content values read out.

- **tw CLI surface (re-verified vs E1/E2 records):** `--noninteractive` is pulled from ANYWHERE in argv (`split_global_flags`, tw.py:62-79 — "Pull global flags (--noninteractive, --gh PATH) from anywhere") ⇒ placement after the `create` subcommand is ACCEPTED (lane precheck (a) resolved; spec argv stands). `create` requires `--title`/`--type`/`--priority` (tw.py:596-604); body read from `--body-file`, staged, unlinked after (tw.py:621-651); exactly one envelope printed (tw.py:391).
- **Create success envelope shape (pinned):** `{"ok":true,"command":"create","backend":"file","issues_dir":…,"item":{"id":"ISSUE-NNN","path":…},"labels":[…],"redaction":…}` — the item ref key is **`item.id`** (`_item_envelope`, tw.py:562-570; used at :647). Lane precheck (c) resolved.
- **Tracked-repo detection (tw.py:188-230 `_read_config`):** reads `.agents/track-work.config.md` (first ```yaml fence) ONLY — **no AGENTS.md/CLAUDE.md block alternative exists in tw**. ⇒ **NEW drift finding for r4 (E3-discovered, no lane caught it):** spec S-003's Given "or a `track-work` block in `AGENTS.md`/`CLAUDE.md`" names a rule tw does not implement — a repo passing only that alternative would gate-open the hook then guarantee CLI failure → fallback-log noise. r4 should narrow the gate to tw's own rule (config file existence at repo root).
- **Transcript payload ground truth (read-only probes, `~/.claude/projects/-Users-bala-Sites-keryxsolutions/*.jsonl`, 36 files; keys only):**
  - `timed_out`: 9 hits — NEVER a structural JSON key; lives at TOP LEVEL of the JSON payload parsed from the tool_result content text, inside an optional ```json fence. Observed payload keys: `{answers, elapsed_seconds, skipped, timed_out}`. tool_result block structural keys: `{content, tool_use_id, type}`.
  - `skipped`: 23 hits — same payload location; several payloads UNPARSEABLE (fence-less/other text), some of those blocks carrying structural `is_error`.
  - `is_error`: 1,492 structural BLOCK-KEY occurrences — `is_error` IS a tool_result block field.
  - ⇒ observed pin for r4: `is_error` = block field; `timed_out`/`skipped` = top-level keys of the JSON parsed from the concatenated tool_result text (strip optional ```json fence); an unparseable matched non-error payload → counts as answered/resolved (quieter; unparseable payloads occur in practice — lanes 1+2 recommendation, now grounded in observation). Lane precheck (d) resolved.
- **install.sh SessionEnd refs = 0** (net-new entry confirmed); **README wiring rule re-verified verbatim** (README.md:95: install.sh `regs` entry AND manual-block settings.json entry) — plan T4 omission (item 8 above) stands confirmed.

## Task ledger (E3)

| task | source | status | evidence |
|---|---|---|---|
| T1 re-verify + ground truth | Plan task 1 | `done` (read-only) | this section — --noninteractive anywhere; item.id ref; config-file-only detection (new drift); payload field locations observed; install.sh/README re-checks |
| T2 implement hook | Plan task 2 | `blocked` | oracle gaps 2-6 (reconciliation items 2-6) unresolved in r3 |
| T3 tests | Plan task 3 | `blocked` | same — tests would encode unpinned projections/choices (pass-by-construction) |
| T4 wire-up | Plan task 4 | `blocked` | depends on T2; also carries item 8 (manual-block entry) into r4 |
| T5 verify | Plan task 5 | `blocked` | depends on T2-T4; carries items 9-10 into r4 |

**Lifecycle state (E3):** `blocked` — new epoch (E4) required after spec+plan r4 amendment. Pipeline phase: `phase2_readiness_complete_blocked`. No tests, code, implementation delegations, or wire-up edits were made this epoch; only the owned progress doc was written. All oracle budgets spent (tuple 1/1 verdicts; lineage grants E1+E2+E3 exhausted) — E4 needs a fresh overseer-issued tuple budget.

**E3 close-out (git):** progress doc committed branch-local (validation log); no push/PR/issue-status changes (overseer-owned).

**Resume instruction (E4):** overseer amends spec+plan (r4) — required pins, all grounded in observed evidence above: (1) single resolved predicate for asks (matched tool_result, structurally not `is_error`, parsed payload not `timed_out:true`, carrying answers OR `skipped:true` skip → resolved) used by S-001, S-002, T2, and final-text segmentation — fixes the skipped contradiction; (2) field locations per E3 probe (is_error block field; timed_out/skipped payload top-level keys after optional-fence strip; unparseable matched non-error → resolved); (3) shape-B filing projection (ask text, title ≤80, signature = same sha256 formula, body Source line, single-block join rule: text blocks only, '\n'); (4) shape-B grammar completion (flags, `**A.**` labels, word-bounded decision verbs, "within two lines" side; negative fixture with `optional`/`pick up`); (5) human-text-answers decision (pick lane 1's resolves or lane 2's never-resolves; delete S-001's vacuous clause either way); (6) S-003 gate narrowed to `.agents/track-work.config.md` existence (tw's own rule); (7) plan T4 + README manual-block entry; T5 success criteria + conformance-matrix task; dry-run asserts the actual SessionEnd entry; (8) S-001 may name the item ref key `item.id`. New contract commit → new tuple key → fresh oracle budget → re-run Phase 2. E1+E2+E3 evidence above remains valid unless r4 changes those surfaces.

---

# Epoch E4

## Metadata (E4)

- **Lineage:** 49
- **Epoch:** E4 (predecessor E3 blocked at readiness on tuple `rpw49:dfh3@e5ed6cd`; r4 amendment authored by a dedicated Spec-workflow lane, landed as contract commit `b3be85c` — "E3 findings resolved; authorship-review folds (#49)"; overseer-gated ready/implementable — deterministic_readiness [overseer] done)
- **Lifecycle state:** `completed` (merge_ready — see Phase 6)
- **Pipeline phase:** phase6_merge_ready
- **Invocation mode:** orchestrated (escalation principal = orchestrator/Backlog; terminal reports returned to overseer, never end-user asks)
- **Repo root:** /Users/bala/Sites/repoprompt-workflows
- **Branch / worktree:** `backlog/49-decision-filing-hook` (shared checkout with operator — re-verify branch + tree before ANY git write)
- **base_sha:** `c552eb3` (ancestor-verified against HEAD this epoch)
- **implementation_base_sha:** `b3be85c` (= contract r4 commit, per brief). **HEAD at E4 init:** `29441d6` — one commit past the contract commit, tree clean; delta `b3be85c..29441d6` = `.agents/rules/global.md` +1 line only (operator's minimalism one-behavior-one-code-path corollary; outside all contract paths — spec/plan worktree hashes still equal the r4 blobs, hash-object verified). Implementation commits land on top of the observed tip.
- **Issue:** keryxsolutions/keryxsolutions#49 (unchanged)
- **Spec identity:** docs/spec/decision-filing.md REV 4 @ blob `8330cfcdf0bdb57462157a837867fc1f1e9a9d36` (verified via rev-parse b3be85c + worktree hash-object)
- **Plan identity:** docs/plans/decision-filing.md REV 4 @ blob `b92e0d15000299e6e5f5557695212ccd409d7379` (same verification)
- **contract_commit:** `b3be85c`; **tuple_key:** `rpw49:dfh4@b3be85c`
- **Authorization revision:** 1 — issuer `backlog-overseer-launch`, granted_at 2026-12-21 (carried forward; no amendments since E1)
  - git_scope: `.agents/hooks/decision-filing.py`, `.agents/hooks/decision-filing.test.mjs`, `.agents/hooks/README.md`, `scripts/install.sh`, `docs/spec/decision-filing.md`, `docs/spec/decision-filing.conformance.md`, `docs/plans/decision-filing.md`, `docs/progress/backlog-49-loop.md` — all under /Users/bala/Sites/repoprompt-workflows
  - contract_maintenance: workflow-only; contract_publication_scope: with-issue-only; doc_edits: false (nothing beyond spec'd surface + progress/matrix artifacts; docs/spec/README.md index row remains OUT of scope — noted for publication); issue_scope: keryx#49; stop: false
- **Responsibility:** preparation/deterministic_readiness/publication/landing/status_close/replacement/cleanup = overseer; independent_readiness/implementation_evidence = loop. Orchestrated Loop stops at `merge_ready`.
- **Constraints source:** brief constraints field (orchestrated), grounded in rpw AGENTS.md blob `7643181e7da7b64e14081cc10ab7cab1ade1ea33` (hash re-verified unchanged at E4 init). Applicable content identical to E1's persisted copy (hooks rule; inline-sync contract; stable identifiers S-NNN; branch-local commits authorized, push/PR/merge NOT; ratified design pins — E1 verbatim capture above; global hard rules: minimalism incl. the one-behavior-one-code-path corollary landed in `29441d6`, no AI-attribution lines, stable identifiers).
- **Pre-existing dirtiness:** NONE — `git status --porcelain` empty at E4 init (full porcelain snapshot: `## backlog/49-decision-filing-hook`, nothing else).
- **Predecessor handoff:** E3 blocked report (above) + r4 authorship record (Spec-lane contract commit `b3be85c`; overseer gate). E3's ground-truth probes remain valid unless r4 changed those surfaces (re-verify cheaply during readiness). **maintenance_outcome:** none. **amendments:** [] (ledger below).
- **Delegation capabilities (per brief, carried):** explore-role (agent_explore) `available`; writer sub-agent channel `unproven` — ratified fallback = lane-direct implementation by this orchestrator; review independence via ask_oracle + read-only explore children (coordinator never self-reviews its own authored work).
- **Oracle budget:** key `rpw49:dfh4@b3be85c` → 1 substantive verdict / 2 transport attempts (readiness; fresh tuple, fresh overseer-issued grant — prior tuple budgets spent, do not carry; per-key history: E1 `rpw49:dfh@1c9ebcf` 1/1, E2 `rpw49:dfh2@455b17d` 1/2, E3 `rpw49:dfh3@e5ed6cd` 1/1). **TRANSPORT DISCIPLINE (E2 lesson, mandatory):** INLINE both contract documents verbatim in the oracle message — never rely on selection/context machinery alone for delivery.
- **Toolchain (from brief):** `node --test .agents/hooks/decision-filing.test.mjs`; `node --test .agents/hooks/*.test.mjs` (full hooks suite green — no sibling regressions); `scripts/install.sh --dry-run` (smoke); real-install idempotency test into a clean settings fixture per plan T3. TEST-QUALITY GATE mandatory after last test-file edit: run affected suite AND invoke test-quality skill in-session; record ALL outputs verbatim herein.

## initialization_complete (E4)

Recorded 2026-12-21. Branch/worktree inspected without change: branch `backlog/49-decision-filing-hook`, HEAD `29441d6` (observed; brief named `b3be85c` as tip — one later commit `29441d6`, global.md-only, outside contract paths; tree clean ⇒ worktree equals blobs, hash-object verified both files). Both contract blobs verified at contract commit `b3be85c` via rev-parse; `b3be85c` reachable from branch tip; `c552eb3` base ancestor-verified. AGENTS.md constraints blob unchanged (`7643181e`). Identity otherwise matches brief — the HEAD advance is recorded, not a mismatch (implementation_base_sha stays `b3be85c` as the pinned contract base). Next: Phase 2 — full Spec/Plan reads (REV 4), inline readiness gate (E3's reconciliation items + config-gate drift finding checked against r4), scenario/task maps, oracle verdict on fresh budget with both documents inlined verbatim.

## Phase 2 (E4) — tuple identity + inline readiness gate

**Tuple confirmation (observed):** contract commit `b3be85c` touched only docs/spec + docs/plans (`git show --stat`: 2 files, 75 insertions); spec blob `8330cfcdf…` + plan blob `b92e0d15…` verified via rev-parse at `b3be85c` AND worktree hash-object (worktree equals blobs; tree clean); `b3be85c` reachable from branch tip (immediate predecessor of HEAD `29441d6`); base `c552eb3` ancestor-verified. Identity matches brief.

**Inline readiness gate: GO.** E3's r4-required pins checked against r4 text:
1. unified resolution predicate → pinned (Transcript model: Result-resolved OR Human-resolved rung-3; used by S-001/S-002/plan T2; skipped contradiction gone — `skipped:true` resolves everywhere).
2. payload field locations → pinned (`is_error` structural block field; `timed_out`/`skipped`/`answers` payload top-level keys after one optional ```json fence strip; unparseable matched non-error → resolved; string `message.content` = one text block).
3. shape-B projection + segmentation → pinned (ask text = final assistant text; title = first non-empty line ≤80; same sha256 formula; boundary = human text turn or any-`tool_result` user entry, none → all assistant entries; joined `\n`).
4. shape-B grammar → pinned (exact regexes in plan T2; flags stated — `re.match` per line, `re.search` marker/verb, IGNORECASE; balanced `**`; `10.`/`(10)`; word-bounded verbs; marker window after the run only; `optional` boundary; S-006(b) both failure modes stated).
5. human-text-answers → decided (rung-3, recorded 2026-12-21: any later human text turn resolves; under-filing an abandoned ask accepted; S-001's vacuous clause gone).
6. S-003 gate narrowed → `.agents/track-work.config.md` only (the CLI's own rule; the AGENTS.md/CLAUDE.md alternative — E3's drift finding — removed).
7. plan T4 manual-block README entry → present; T5 success criteria + T6 conformance-matrix task → present; dry-run limitation resolved via real-install clean-fixture idempotency test (authorship-verified: dry-run prints aggregate counts only).
8. S-001 item ref key `item.id` → named.

E2/E1 pins re-checked in r4: state path + flock + write-ahead + pending-dedup (S-005), no-retry fallback (S-004), any-reason, 20s timeout, README runtime-note home, CLI chain incl. `~/.agents` fallback path — all carried.

**Minor non-blocking observation (surfaced to oracle):** spec's human-authored text-block definition names only the bare-command-echo exclusion; plan T2's classifier additionally excludes `<command-`/`<local-command-` wrappers and `[Request interrupted` markers. Read as plan-realizes-spec-generality (same "human-authored" concept, operational precision in the plan; wrappers were pinned from E1), flagged for the verdict, not blocking.

Open Questions: none. Scenarios S-001..S-006 stable IDs + observable outcomes. Proposed Surface complete (hook payload/gate/CLI-chain/fail-open; family test layer; install.sh event-keyed entry; README row + runtime note + gitignore-policy note + manual block; spec + matrix). Plan: tasks 1–6 ordered, expected files, validation commands, test strategy, success criteria, risks/rollback. No spec↔plan contradiction found (argv, signature formula, join separators, segmentation, marker window, failure-class set, timeout, state, success predicate, CLI chain cross-checked).

**Scenario→test map** (family layer, per plan T3: real child process, fabricated JSONL, fake `tw` via `$DECISION_FILING_TW` rejecting non-exact argv, `$DECISION_FILING_STATE`, temp-HOME isolation):
- S-001 → positive filing (exact argv + subprocess cwd, earliest-unanswered sole anchor, multi-ask → one filing + body list, write-ahead ordering, `filed` + `item.id`, exit 0; timed-out-only; parseable-empty; `is_error`+unparseable; fallback-path title; payload-cwd pin) + real-install clean-fixture idempotency (SessionEnd entry exactly once)
- S-002 → answered / skipped / unparseable-non-error / timed-out-then-human-text silence; `/exit` echo, wrappers, interrupt markers do NOT resolve (file)
- S-003 → no-config repo + non-git cwd silence, no state write
- S-004 → nonzero (incl. ok:true-nonzero), no_envelope, not_ok, no_item_ref, timeout, no_cli, corrupt state, failed reservation, failed terminal → exactly one fallback line, right class, exit 0, no retry, corrupt file preserved, `pending` kept
- S-005 → pending/filed/failed/fallback-line skip; whitespace/case normalization equivalence; distinct session files; concurrent race → one invocation
- S-006 → `1.`/`A)`/`**A.**` positives; segmentation fixture (non-ask tool_use + tool_result boundary) title = ask's first line; multiline + one-line "Recommended next steps:" silent; one-guard-only fixtures; boundary fixtures (prose-interrupted run, marker 3 lines after, verb-in-larger-word, `10.`/`(10)`)

**Task→scenario map:** T1 re-verify (prep → all; done this epoch, below); T2 implement → S-001..S-006; T3 tests → S-001..S-006 (+install idempotency → S-001); T4 wire-up → S-001 install.sh + README surface; T5 verify → all; T6 matrix → all. **Bidirectional coverage: complete.**

**first_safe_task:** 1 — executed (read-only, this epoch): `b3be85c` stat (spec+plan only); install.sh SessionEnd refs 0; tw.py :62 global-flag split, :597-601 create required flags, :562 `_item_envelope`/item ref, :194 config path; ci-push-gate :49-51/:130 flock pattern; README wiring rule (install.sh `regs` + manual-block entry, both required); inline-sync grep — NONE outside spec/plan/progress. All match E1-E3 records; r4 changed none of these surfaces.

**Oracle budget key persisted BEFORE transport:** `rpw49:dfh4@b3be85c` — readiness: 1 substantive verdict / 2 transport attempts. Routing carried from E1/E2/E3 model-routing verification (Review & Refine → Claude Opus 5.5 medium; lead-lane override `claude_code__claude-opus-5-5:medium`; `additional_oracles` omitted → all configured lanes run, reproducing the 3-lane topology). **Transport:** both r4 documents INLINED VERBATIM in the oracle message + files added to selection (E2 attempt-2 success formula).

## Phase 2 (E4) — Oracle readiness verdict (consumed budget)

**Transport attempt 1 of 2: SUCCESS** — both r4 documents inlined verbatim in the message + in selection; 3 lanes completed (claude-opus-5.5 lead + lane, gpt-6.3-astra-medium lane). **Verdict: `implementable` / `ready` — UNANIMOUS (3/3).** Budget key `rpw49:dfh4@b3be85c`: 1 substantive verdict consumed / 1 transport attempt used — **tuple budget exhausted** (correctly terminal). No further oracle work on this tuple; Phase 5/6 review independence shifts to read-only explore children (per brief's delegation capabilities).

### Lane reconciliation (inventory → disposition)

1. **Verdict implementable/ready** — lanes 1,2,3 → `accepted` (unanimous; T2-T5 unblocked).
2. **Spec blob id malformed (42 hex chars, not 40)** — lanes 1,2,3 → `accepted` and **resolved this epoch**: authoritative `git rev-parse b3be85c:docs/spec/decision-filing.md` re-measured (40 chars; worktree hash-object byte-equal); the malformed string originated in the brief's transcription (difflib: 2 chars inserted after position 37) and had been copied into the E4 metadata. Progress doc corrected **programmatically** (python replace; 1 occurrence; hand retyping proven unsafe — typed ≠ real). Plan blob verified correct (40 chars, byte-equal). Tuple binding stands: contract_commit `b3be85c` + spec blob (corrected value in Metadata above) + plan blob; the verdict's inlined content equals those blobs.
3. **Wrapper/interrupt exclusions (orchestrator's observation)** — lanes 1,2,3 → `accepted` as non-blocking plan-realizes-spec-generality; lanes 1+2 caveat: real `/exit` rides inside `<command-` wrappers, so the exclusions are load-bearing (E1 gap-4 false-green guard). Recorded for the conformance matrix as the plan's realization of "human-authored"; spec-clause addition = contract maintenance → carried to overseer report, not edited by Loop.
4. **Corrupt-state dedup ordering** — lanes 1,2,3 → `accepted` into T3: fallback-log signature membership is checked (read-only) even on the `state_error` path, before appending — a second run with the same signature appends no second line. Test pinned.
5. **`no_cli` claim ordering** — lanes 1,2 → `accepted`: claim-first (write-ahead before CLI resolution; `no_cli` discovered at invocation, last in precedence) — matches plan T2's precedence order; test pins via zero invocations + pending→failed state.
6. **Envelope parsing** — lane 1 → `accepted` into T3: parse ALL of stdout (whitespace-stripped) as exactly one JSON object (tw prints a trailing newline).
7. **Precision-cost fixture** — lane 1 → `accepted`: one extra fixture documenting that "recommended" inside a bullet + a decision verb elsewhere in an action list can still file (accepted precision cost).
8. **Runtime-note content** — lanes 1,2 → `accepted` into T4: README note states WHY Codex/opencode lack SessionEnd wiring (their registration surfaces are outside this change's git_scope), not just whether supported.
9. **S-002-traced filing negatives** — lane 1 → `accepted` into T6: `/exit`/wrapper/interrupt-after-timed-out-ask "files" fixtures trace to S-001 in the matrix.
10. **timed_out + skipped both true** — lane 2 → `accepted`: classification order → `timed_out` wins → not resolving (spec and plan agree).
11. **Terminal-write-failure + CLI success** — lanes 2,3 → `accepted` into T3: zero fallback lines (spec settles; plan T3's blanket "each yields exactly one line" carved).
12. **Test-pinnable details** — lanes 1,2 → `accepted`: whitespace-collapse also trims; missing state file = empty; lock failure = `state_error`; fallback-log/state field names pinned in tests but dedup seeds prefer real prior runs; empty first question → `nonzero_exit` path (acceptable).
13. **Under-filing costs to list** — lane 2 (`?` after the options; marker only before the run) → recorded as notes; Risks-section additions are contract edits — outside Loop scope, carried to overseer report.
14. **Not-verified-by-lane claims** (tw.py line refs, regs event-keying, dry-run format) → re-verified this epoch by T1/init batch — all confirmed.

No unresolved model-level disagreements.

## Phase 3 (E4) — worktree/toolchain preflight

- **Branch/worktree:** `backlog/49-decision-filing-hook`, HEAD `29441d6`; porcelain = only this progress doc (the one disclosed owned path) — no unrelated dirtiness; Implement mode authorized.
- **Base freshness:** `c552eb3` ancestor-verified at init (recorded above); no rebase/rewrite (Git Safety); implementation commits land atop the observed tip.
- **Toolchain (resolved from brief, absolute):**
  - `node --test /Users/bala/Sites/repoprompt-workflows/.agents/hooks/decision-filing.test.mjs`
  - `node --test /Users/bala/Sites/repoprompt-workflows/.agents/hooks/*.test.mjs` (full suite; shell glob)
  - `bash /Users/bala/Sites/repoprompt-workflows/scripts/install.sh --dry-run`
  - real-install idempotency into a clean settings fixture (temp HOME) per plan T3
- **Delegation plan:** writer lane-direct (ratified fallback); review independence via read-only explore children (oracle budget spent); test-quality skill in-session after the last test edit.
- **Task carving (per plan, Loop red→green):** T3 test authoring first (red: hook absent), then T2 implement (green), T4 wire-up (install test green), T5 verify, T6 matrix. T1 done (init batch + this epoch's re-verifications).

## Phase 5 (E4) — implementation (Implement mode, lane-direct per ratified fallback)

**Mode:** Implement — no prior implementation existed (E1-E3 all blocked pre-implementation). Writer work performed lane-direct in this session (writer sub-agent channel unproven; overseer-ratified fallback; progress-recorded). Review independence: delegated (below), never self-reviewed.

**Red (T3 first):** `decision-filing.test.mjs` authored (54 tests; every test names its plausible defect; family layer: real child process, fabricated JSONL in the observed pinned shapes, fake tw via `$DECISION_FILING_TW` validating the exact argv contract, `$DECISION_FILING_STATE` seam, temp-HOME isolation). Red run verbatim: TAP `# tests 54 / # pass 0 / # fail 54 / # cancelled 0` — every failure = `can't open file '…/.agents/hooks/decision-filing.py': [Errno 2]` (red for the right reason: hook absent).

**Green (T2):** `decision-filing.py` implemented per spec r4 + plan T2 (unified resolution predicate; payload fence-strip parse; human-text classifier incl. wrapper/interrupt/echo exclusions; sole-anchor shape A; maximal-run shape-B grammar with the plan's exact regexes/flags; sha256(session+casefold(collapse(text))) signature; flock-serialized atomic claim with write-ahead pending; failure-class precedence `timeout|nonzero_exit|no_envelope|not_ok|no_item_ref|no_cli` + `state_error`; 20s timeout; subprocess cwd = gated repo root; fails open everywhere). First run: 48/54 — six failures diagnosed: three fixture artifacts (macOS `/var`→`/private/var` symlink — fixture now stores git's physical root), two TEST bugs (dedup totals asserted 0 where run 1's invocation makes the floor 1 — test 21's pattern was correct), one expected red (install.sh entry pending T4). No hook defects among them.

**Wire-up (T4):** install.sh `regs` + one `SessionEnd` entry (matcher `*`); README — Scripts-table row, `### Runtime support for the decision-filing SessionEnd hook (#49)` (Claude Code wired; Codex/opencode NOT wired, adapters outside this change's scope, payload fields named for later wiring), fallback-log gitignore-policy note, manual-block `for` list + `settings.json` SessionEnd entry + uninstall count eleven.

**Green (after fixes + wire-up):** TAP `# tests 54 / # pass 54 / # fail 0 / # cancelled 0`.

**Full hooks suite (no sibling regressions):** `node --test .agents/hooks/*.test.mjs` → `tests 186 / pass 186 / fail 0 / cancelled 0 / skipped 0 / duration_ms 40186.5`.

**Installer dry-run smoke:** `[dry-run] /Users/bala/.claude/settings.json: +1 -0 hook registrations (nothing written)`; `Summary: already-correct=64 linked-or-fixed=1 conflicts=0` — the +1 is exactly the new SessionEnd entry; nothing else drifts.

**TEST-QUALITY GATE (after last test edit):** `node --test .agents/hooks/decision-filing.test.mjs` re-run green (above) AND test-quality skill invoked in-session; checklist applied to all 54: per-test named defects; exact-outcome asserts (argv deep-equal, invocation counts, state-row status/item_ref/signature, log-line class + fields, stdout emptiness, exit codes, byte-identical corrupt state, elapsed bound); lowest faithful layer = family process boundary (sibling ci-push-gate precedent; grammar edge cases asserted through the real hook — one oracle for detection+projection); fixtures derived independently (transcript shapes from E2/E3 observed probes; fake-tw envelope from E1's tw.py source read; SIG helper from the spec-pinned formula — no fixture manufactures both sides); trust boundaries covered: process-exec, filesystem (state atomicity/corruption/permissions), concurrency (flock race), user-input (malformed stdin/transcript/payload), serialization (envelope), external-api (all CLI failure modes); deterministic/isolated (fresh env per run, temp HOME, no network). Noted-acceptable: 29s elapsed bound (load margin) on the timeout test; field-presence asserts only where the contract pins no exact value (timestamp/signature inside log lines); three envelope-failure tests kept separate (not table-folded) for defect-name visibility. **Verdict: keep all 54; no low-value tests.**

## Task ledger (E4)

| task | source | status | evidence |
|---|---|---|---|
| T1 re-verify | Plan task 1 | `done` (read-only) | init batch + Phase 2 section (tw/install/README/config-gate/flock precedents; inline-sync grep NONE) |
| T3 tests | Plan task 3 | `done` | 54 tests; red 0/54 (ENOENT) → green 54/54; test-quality skill vetted (above) |
| T2 implement | Plan task 2 | `done` | decision-filing.py; green incl. write-ahead/concurrency/failure-class fixtures; py_compile OK |
| T4 wire-up | Plan task 4 | `done` | install.sh SessionEnd reg (+1 -0 dry-run); README row + runtime note + gitignore note + manual block; install idempotency test green |
| T5 verify | Plan task 5 | `done` | targeted 58/58 + full 190/190 + dry-run smoke + real-install idempotency + test-quality skill; two delegated reviews + revalidation (below) |
| T6 matrix | Plan task 6 | `done` | docs/spec/decision-filing.conformance.md authored via spec-conformance skill; audited set complete; unreconciled [] (below) |

## Review and escape ledger (E4)

**Round 1 — full-diff delegated review** (explore child `9A12EDC5`, read-only; evidence contract met: files inspected = hook+tests+spec+plan+diffs+tw.py/ci-push-gate/install.sh sources; validation evidence = 54/54, 186/186, dry-run +1 -0; regex/fence probes live):

| signature | severity | disposition | evidence/notes |
|---|---|---|---|
| `P1\|.agents/hooks/decision-filing.py\|post-claim exception leaves pending claim with no fallback record\|S-004` | P1 | `declined` — plan Risks explicitly accepts "a crash after the claim leaving only the state-side pending row (no repo record — consistent with no-retry)"; failure-class taxonomy is spec-enumerated with no class for an in-process body-write error | revalidated `decline_upheld` (plan r4 Risks clause quoted; spec S-004 taxonomy checked) |
| `P2\|.agents/hooks/decision-filing.py\|write_rows truncate-then-write leaves permanent corruption window\|S-004` | P2 | `declined` — corrupt state degrades through the pinned `state_error` path (never overwrite; dedup-by-log); in-place write under flock is the tested mechanism for the reservation/terminal failure fixtures | revalidated `decline_upheld` (spec S-004 clause + code path cited) |
| `P2\|.agents/hooks/decision-filing.py\|claim lock-failure branch omits state-row membership\|S-005` | P2 | `fixed` — lf-None + flock-OSError branches now read rows and check membership before any state_error line | revalidated `fixed` (py:311-316, :320-327); covering test added |
| `P2\|.agents/hooks/decision-filing.py\|unhandled flock OSError bypasses state_error recording\|S-004` | P2 | `fixed` — claim() flock guarded → state_error path; terminal_update() flock raise → return (pending preserved) | revalidated `fixed` (py:320-327, :354-356) |
| `P2\|.agents/hooks/decision-filing.py\|OPTION_RE missing plan-pinned IGNORECASE flag\|S-006` | P2 | `fixed` — flag added (py:35-40); behaviorally inert ([A-Za-z] classes only) | revalidated `fixed` + inert-proof |
| `P2\|.agents/hooks/decision-filing.test.mjs\|missing fixtures: isCompactSummary exclusion, timed_out+skipped precedence, mid-transcript garbage line\|S-002` | P2 | `fixed` — three fixtures added (t:504, t:519, t:532) + one for the membership fix (t:781) | revalidated `fixed` (exact-outcome asserts verified) |

**Round 2 — fix-delta revalidation** (explore child `E8764A5A`): 6/6 verdicts — 4 `fixed`, 2 `decline_upheld`; **no new findings**; suite 58/58 re-run green by the reviewer. Review cycle closed per review-quality (fresh review no longer finds the findings + targeted validation passes: 58/58, full 190/190).

Reviewer's explicitly-not-verifiable items (recorded): real-tw end-to-end run not executed (family layer uses the contract-faithful fake; tw.py source independently verified E1 + authorship epoch); shape-B precision on real LLM output is empirical (accepted costs documented in plan Risks + matrix notes).

## Phase 6 (E4) — closeout

- **Delegated full-diff review:** done (two explore children, above; coordinator never self-reviewed — all findings independently revalidated against source before disposition).
- **Spec-conformance matrix:** `docs/spec/decision-filing.conformance.md` authored via the spec-conformance skill — every scenario S-001..S-006, every Transcript-model pin, every Proposed Surface element, and the Non-goals mapped **Conformed** with file:line + test evidence; `audited` set complete; `unreconciled: []`. Recorded notes: plan-realizes-spec wrapper exclusions (overseer docs-pass follow-up); family-layer fake-tw verification basis; accepted under-filing/precision costs.
- **Documentation drift audit (document skill, code mode, change-driven): DRY-RUN ONLY (doc_edits:false).** Findings — (1) proposed edit, `.agents/hooks/README.md` intro: the "hard decision:block (a gate) or additionalContext nudge (a reminder)" dichotomy now excludes the silent filer kind (basis: decision-filing.py emits nothing); (2) optional proposed edit, `AGENTS.md` layout line "Python hook scripts enforcing those rules" under-describes the filer (low priority); (3) volatile-count item: "those eleven symlinks" in the uninstall note — replacement "the symlinks listed above" (count drifts per hook addition); (4) index update: `docs/spec/README.md` row for the new spec+matrix — **deliberately out of scope this change per brief; deferred to publication (overseer)**. No contract conflicts; no unsupported claims; no mission-echo; no intent-lag (in-class hooks addition). None applied.
- **User-testing:** N/A per brief (non-UI hook; brief `user_testing={N/A}`) — recorded, not skipped silently.
- **Authorization/responsibility observed:** branch-local commits only (pre-authorized); NO push, PR, merge, issue status/label changes (overseer-owned). Orchestrated Loop stops at `merge_ready`.

## Validation and resume log (E4) — verbatim outputs

| when | command | result |
|---|---|---|
| E4 init | `git status --porcelain -b` (rpw) | `## backlog/49-decision-filing-hook` only — clean |
| E4 init | `git rev-parse b3be85c:docs/spec/…` + `hash-object` | blobs verified; worktree==contract; **brief's spec string 42 chars — corrected programmatically to the authoritative 40-char id** (1 occurrence; typed≠real proven) |
| E4 oracle | ask_oracle readiness (3 lanes, docs inlined verbatim) | **implementable / ready — unanimous 3/3**; budget `rpw49:dfh4@b3be85c` 1 verdict / 1 transport — exhausted |
| T3 red | `node --test .agents/hooks/decision-filing.test.mjs` (TAP) | `# tests 54 / # pass 0 / # fail 54` — all `can't open file '…decision-filing.py'` (ENOENT — red for the right reason) |
| T2 first green | same | `# tests 54 / # pass 48 / # fail 6` (3 symlink fixture artifacts, 2 test-expectation bugs, 1 expected install red) |
| T4 green | same | `# tests 54 / # pass 54 / # fail 0 / # cancelled 0` |
| T5 | `node --test .agents/hooks/*.test.mjs` | `tests 186 / pass 186 / fail 0 / cancelled 0 / skipped 0 / duration_ms 40186.5` |
| T5 | `bash scripts/install.sh --dry-run` (tail) | `[dry-run] /Users/bala/.claude/settings.json: +1 -0 hook registrations (nothing written)`; `Summary: already-correct=64 linked-or-fixed=1 conflicts=0` |
| T5 gate | test-quality Skill invoked in-session | checklist applied to all tests (see Phase 5 section); verdict: keep all; re-applied to the 4 post-review tests |
| review fixes | same targeted suite (TAP) | `# tests 58 / # pass 58 / # fail 0 / # cancelled 0` |
| review fixes | `node --test .agents/hooks/*.test.mjs` | `tests 190 / pass 190 / fail 0 / cancelled 0 / skipped 0 / duration_ms 44565.2` |
| T6 | spec-conformance skill | matrix written (above); audited complete; unreconciled [] |
| T6 | document skill (code mode, dry-run) | 4 findings reported, none applied (doc_edits:false) |

**Last safe checkpoint:** every commit below (working tree clean after each; only disclosed owned paths ever dirty pre-commit).

**Mid-epoch external change (shared checkout):** at the first implementation commit, HEAD was observed back at `b3be85c` — the operator's `29441d6` (global.md corollary, recorded at init) had left this branch between E4 init and that commit. Implementation commits therefore sit directly on `b3be85c` = `implementation_base_sha` (exact alignment with the brief). No action taken — an operator-owned move; restoring it would rewrite shared history.
**Resume instruction:** none required — epoch completed `merge_ready`. If the overseer's publication amends anything, a new epoch + fresh tuple/budget applies per lineage rules.

## Context exception log (E4)

- Round-1 review findings spot-checked against source in-lane before disposition (claims verified by direct reads of decision-filing.py — the two garbled quote blocks in the delegate report were model artifacts; the underlying facts held). Enabled the fix/decline gate decisions above. No other orchestrator context absorption: exploration stayed in delegated sessions per the ratified lane-direct writer fallback.
