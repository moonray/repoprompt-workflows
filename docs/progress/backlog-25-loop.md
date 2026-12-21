# Loop Progress — backlog/25-opencode-pi-rules-parity (rpw#25)

## Metadata

- **Lineage:** 25 (issue moonray/repoprompt-workflows#25)
- **Epoch:** E1
- **State:** live (working)
- **Pipeline phase:** readiness — inline gate passed; oracle verdict 1 = BLOCKED-as-written (2/3 lanes); contract maintenance invoked (authorized workflow-only) → revise → re-run readiness on new tuple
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
