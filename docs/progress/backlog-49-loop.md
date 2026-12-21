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

**Last safe checkpoint:** post-T1 (HEAD `1c9ebcf`; only this progress doc dirty — the one disclosed owned path).
**Resume instruction (next epoch):** re-verify branch `backlog/49-decision-filing-hook` + HEAD; require NEW spec/plan blobs + new contract_commit (amended per blocked report) → new tuple key → fresh oracle readiness budget; then re-run Phase 2 gate. This epoch's T1 evidence above remains valid (read-only facts about family + CLI + issue pins) unless the amendment changes those surfaces.

## Context exception log

(empty)

## Amendment ledger

| id | issuer | classification | scope | auth before→after | status | evidence |
|---|---|---|---|---|---|---|
| (none) | | | | | | |
