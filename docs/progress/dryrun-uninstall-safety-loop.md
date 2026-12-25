# Loop Progress — dryrun-uninstall-safety (rpw#41)

## Metadata

- lineage: rpw#41
- epoch: e1
- lifecycle state: live
- pipeline phase: phase1_initialize
- invocation mode: orchestrated (escalation principal = orchestrator/backlog brief; never ask end-user)
- worktree: /Users/bala/Sites/.repoprompt-worktrees/repoprompt-workflows/rp-worktree-backlog-41-dryrun-uninstall-safety
- branch: backlog/41-dryrun-uninstall-safety
- HEAD at init: 9d12f5cddc5ca39b67bf34e628731db2e7644d0e
- base_sha: 45799d4
- implementation_base_sha: 9d12f5c
- issue: moonray/repoprompt-workflows#41
- Spec: docs/spec/dryrun-uninstall-safety.md @ blob 54932655f7e5b2f69a611321548379387037327c
- Plan: docs/plans/dryrun-uninstall-safety.md @ blob b54d0267f3d37653d0c776d037a812f5c48d0640
- contract_commit: 9d12f5c (both blobs verified present at this commit; worktree content equals blobs; commit reachable from branch HEAD)
- tuple_key: #41:spec=54932655;plan=b54d0267;base=45799d4
- maintenance_outcome (predecessor): none; predecessor_handoff: none
- authorization: revision 1, issuer backlog (operator "use defaults", 2026-12-24)
  - git_scope: the #41 worktree branch only (main checkout read-only; fixture HOMEs under mkdtemp)
  - contract_maintenance: workflow-only; contract_publication_scope: with-issue-only; doc_edits: true
  - issue_scope: [rpw#41]; conformance_acceptances: []; stop: false
- responsibility: preparation=backlog(done), deterministic_readiness=backlog(done), independent_readiness=loop, implementation_evidence=loop, publication/landing/status_close/replacement/cleanup=backlog
- oracle: up, 3 lanes (opus window reset), degraded_ok false
- pre-existing dirtiness snapshot (at init): EMPTY — `git status --porcelain=v1` returned nothing; only owned progress path (this file) is exempted thereafter

### Constraints (persisted from orchestrated brief — binding)

- Work ONLY in the bound worktree; all file writes via Bash into that path; all git via `git -C <worktree>`. Main checkout read-only. Never push/PR; never other worktrees.
- Execute T1→T5 per plan. Fix lives ONLY in register_codex_global's uninstall branch (+ its doc comment) and the hooks README exception retirement (S-010); no other behavior changes (S-008/S-009 regression guards).
- Fixture verification per plan §verification: fake HOMEs only (mkdtemp), NEVER the real HOME; seeded hooks.json variants per the plan's seed table; harness must demonstrably catch the three defects pre-fix (plan child's probe observed them at ebffda8 — reproduce pre-fix failing run as T3 evidence if plan requires, then post-fix green runs); observe real exit codes; bash -n before and after.
- Record every fixture run's command sequence + outcome in this progress doc (re-runnable).
- toolchain: bash -n scripts/install.sh; plan's fixture harness procedure (fake HOME + seeded variants + snapshot/grep assertions). No test framework in repo — recorded fixture procedure IS the locking evidence.
- No destructive git; fixtures are disposable mkdtemp trees — remove only own fixtures; commit only on this branch; never push/PR; never change issue #41 status/labels/comments; no AI-attribution lines.
- Minimalism: owned-entries-only design per spec, no backup machinery, no fault-injection.
- NEVER run install.sh against the real HOME or real ~/.codex; leave main checkout untouched.

## initialization_complete

Recorded 2026-12-25. Identity tuple verified (see Metadata). Dirtiness snapshot empty. Owned progress path created at docs/progress/dryrun-uninstall-safety-loop.md (this file, the only worktree-safety exemption). Constraints persisted above from the orchestrated brief. Proceeding to Phase 2 input reads.

## Task ledger

(populated after plan read)

## Review and escape ledger

(empty)

## Validation and resume log

- init: HEAD=9d12f5c, tree clean, blobs verified (spec 54932655, plan b54d0267 at contract commit 9d12f5c).

## Context exception log

(empty)

## Phase 2 — inputs and readiness

### Identity re-verification (worktree)

- `git hash-object docs/spec/dryrun-uninstall-safety.md` = 54932655f7e5b2f69a611321548379387037327c ✓
- `git hash-object docs/plans/dryrun-uninstall-safety.md` = b54d0267f3d37653d0c776d037a812f5c48d0640 ✓
- Tuple intact at contract commit 9d12f5c = implementation_base_sha.

### Code-anchor spot-check (orchestrator, narrow slices — gate grounding)

- `scripts/install.sh` 621 lines; `register_codex_global` spans :254-353 as the plan states.
- Uninstall branch :304-323: no `dry` check anywhere in the branch; `write = removed > 0 and all(not v for v in hooks.values())` at :318 tests only the hooks object; `os.remove(path)` at :320 with report at :320/:321-322 — all three spec defects visible.
- Entry filter :316 `isinstance(e, dict) and e.get("hooks")` drops pre-existing empty matcher entries; pruning iterates only `expected.items()` (:306) — the two folded divergences the plan names.
- `.agents/hooks/README.md:61` exception clause present verbatim; doc comment :258-260 present.
- Heredoc is quoted (`<<'PY'`), commands embed the literal `$HOME` string — cross-fixture seed copies stay `ours` (plan's planning evidence confirmed).

### Inline readiness gate (deterministic)

- Inputs readable; Open Questions: none; scenarios S-001..S-010 all have stable unique IDs + observable Then outcomes.
- Proposed Surface adequate: existing flags only; verification fixture procedure fully specified (seeds, runs, assertions).
- Plan: ordered T1→T5; expected files/surfaces per task; dependency order linear; validation commands concrete (bash -n, run_install wrapper, seed table); test strategy = recorded fixture procedure (matches repo reality — no test framework); success criteria = per-run assertion matrix; task→scenario map present; risk/rollback per task (T2 single-function revert; T3 harness-only; T4 two doc edits; T5 docs only).
- Bidirectional coverage: complete — every scenario S-001..S-010 → ≥1 task; every task → scenarios or explicit enabling role. No scenario lacks a task; no task untraceable.
- Spec–plan consistency: no contradiction found. Plan additions are labeled plan-added (D1 mixed-minus-one S-008 regression fixture, D2 uniform dry no-op marking, D3 seed enrichments) and recorded for the conformance matrix. D1 is the faithful reading of S-008's Then (a merge must have work to do).
- **Inline verdict: implementable.**

### Maps

- scenario→test (all at filesystem/fixture integration layer — the spec's chosen lowest faithful layer): S-001 only-ours×dry-uninst(+prebaked); S-002 mixed-entries+toplevel×dry-uninst(+prebaked); S-003 only-ours×uninst(+prebaked); S-004 mixed-entries×uninst(+prebaked, hand-built survivor doc, .bak=pre-run); S-005 mixed-toplevel×uninst; S-006 foreign-only/{}/{"hooks":{}}/absent×uninst+dry; S-007 invalid-json/array×uninst+dry; S-008 mixed-minus-one×flagless; S-009 mixed-minus-one×dry; S-010 T4 greps + README/doc-comment reconciliation.
- task→scenario: T1 enabling; T2 S-001..S-007 code + S-008/S-009 by non-interference; T3 S-001..S-009 verification; T4 S-010; T5 coverage proof 10/10.
- first_safe_task: **T1** (read-only prechecks).

### Delegation capability (persisted)

- explore: available (`agent_explore`, read-only children).
- oracle: up, 3 lanes (per brief).
- implementation/test-authoring/refactor sub-agents: **unavailable on this host** — RPCE session exposes read-only explore children only; no engineer/pair lanes exist here.
- Review independence: obtained via `ask_oracle` (separate model/context) at task and final gates.
- Assignment: the orchestrated brief (authorization revision 1, issuer backlog) directly assigns T1→T5 execution to this session with binding operational specifics (fixture containment, evidence recording). Execution proceeds under that assignment; every gate decision is evidence-recorded here. No substitution is performed beyond what the brief assigns.

### Oracle readiness consult

(budget: one substantive verdict / two attempts per tuple) — pending

### Oracle readiness consult — result (readiness key: 1 substantive verdict consumed)

- Transport history: `ask_oracle` ×2 refused (Connection closed; deterministic "agent mode only" gate) → corroborated alternates → `context_builder` response_type=question ×1 (Connection closed) → `oracle_send` (separate surface) succeeded after explicit tab-context binding (window 1, Backlog lineage tab). Roster: gpt-6.2-sol-high (high), opus (medium), gpt-6.3-astra-medium (medium) — matches the plan's planning-consult lanes.
- Lane verdicts: sol-high **blocked** (4 plan gaps); opus **implementable** (0 blockers, P1/P2 fixes); astra **blocked** (2 plan gaps). All: spec_quality ready; design (predicate, delete=not data, dry ordering) sound; all three authorize T1 now and gate only T3-evidence acceptance.

**Reconciliation inventory (every material claim, evidence-checked, dispositioned):**

| # | Claim (lanes) | Evidence check | Disposition |
|---|---|---|---|
| 1 | Pre-fix mixed-entries demo seed contains unhashable `["echo"]` (D3); pre-fix code `h.get("command") in ours` raises TypeError → demo shows skip, not defect 3 (astra; sol-high adj.) | Verified against base code :314 — set membership on a list raises. Spec's own mixed-entries seed has NO unhashable (it is plan-added D3) | **accepted** — A1: pre-fix demo uses spec-base mixed-entries; D3-enriched seed is post-fix-only |
| 2 | No seed exercises owned-under-foreign-EVENT, pre-existing empty containers, falsey foreign top-level value (sol-high, opus, astra) | Plan seed table checked — absent; design rules cover them but nothing locks them | **accepted** — A2: plan-added seed enrichments (see T3) |
| 3 | T2 predicate wording omits dict guard before h.get (sol-high; opus map note) | Design says non-dicts survive verbatim — requires the guard; plan line was shorthand | **accepted** — A3: keep `isinstance(h, dict)` guard in T2 |
| 4 | copy2 backup can follow .bak symlink / .bak-is-directory (sol-high) | Plan Non-goals explicitly rejected .bak-destination pre-checks + staged backup publication (house parity: install branch :344 uses plain copy2) | **rejected** — house-pattern parity governs; recorded hand-off |
| 5 | lstat snapshots lack content hashes (sol-high) | Plan T3: walker records "sha256 of regular files" — already present | **no change** (misread) |
| 6 | Real-run S-006 assertions scoped to hooks.json* can miss mutations elsewhere under .codex (sol-high, astra) | Plan scopes real runs to hooks.json* (AGENTS.md allowance); hand-built fixtures contain only hooks.json so full-tree == hooks.json*, but explicit is stronger | **accepted** — A5: hand-built no-op fixtures snapshot the complete .codex tree |
| 7 | PYTHONDONTWRITEBYTECODE=1; exclude atime (opus) | Cheap hardening; walker records no timestamps anyway | **accepted** — A4 |
| 8 | mkstemp/os.replace → 0600 mode; symlinked hooks.json replaced; remove temp on failure (opus) | Matches the UNTOUCHED install branch exactly (parity = S-008 non-interference); temp cleanup rejected in plan Non-goals | **rejected** as behavior change; recorded hand-off |
| 9 | T5 draft→implemented + index-row convention should be checked against #37 landing pattern (opus) | Plan cites 7feb1a3 as precedent | **accepted** — A6: verify convention at T5 before flipping |
| 10 | Non-list event values must survive verbatim (astra) | Design covers; A3 family | **accepted** — covered by A2/A3 seeds+guard |

**Reconciled verdict: implementable.** first_safe_task = T1. No unresolved items; no spec/plan blob modification required (corrections live in harness procedure + implementation detail, where the plan authorizes plan-added enrichments). All accepted amendments are BINDING for T2/T3.

### Amendment ledger

- A1 (oracle lanes 1+2+3, 2026-12-25): T3 pre-fix demonstration uses the spec-base mixed-entries seed (hashable commands only); the D3-enriched mixed-entries seed (unhashable command) is post-fix-only. Scope: T3 procedure. Status: binding.
- A2 (oracle lanes 1+2+3): plan-added seed enrichments — edge-owned-foreign-event, edge-preevent (pre-existing empty foreign event → rewrite-not-delete), edge-falsey-toplevel ("model": null), edge-junk-entries (non-dict entry, entry lacking hooks list, pre-existing empty matcher entry, non-dict handler, dict handler without command), plus falsey-key variant coverage in S-005. Scope: T3 seeds. Status: binding.
- A3 (oracle lanes 1+2): T2 keeps `isinstance(h, dict)` guard before command membership; membership additionally guarded by isinstance str. Scope: T2. Status: binding.
- A4 (oracle lane 2): wrapper exports PYTHONDONTWRITEBYTECODE=1; snapshot walker records no timestamps. Scope: T3. Status: binding.
- A5 (oracle lanes 1+3): S-006 real-run assertions snapshot the complete .codex tree on hand-built fixtures; hooks.json*-scoping applies only to install-derived fixtures (recorded AGENTS.md allowance). Scope: T3. Status: binding.
- A6 (oracle lane 2): T5 verifies the draft→implemented + docs/spec/README.md row convention against the #37 landing (7feb1a3) before flipping. Scope: T5. Status: binding.

## Phase 3 — preflight

- Worktree/branch confirmed (Phase 1); pre-existing dirtiness = none; owned progress path is the only exemption.
- implementation_base_sha = 9d12f5c recorded.
- Toolchain (resolved once, absolute):
  - syntax gate: `bash -n /Users/bala/Sites/.repoprompt-worktrees/repoprompt-workflows/rp-worktree-backlog-41-dryrun-uninstall-safety/scripts/install.sh`
  - fixture runs: the T3 `run_install` wrapper recorded below (env -i, minimal PATH + PYTHONDONTWRITEBYTECODE=1, </dev/null, canonical fixture assert), fixtures under canonicalized `mktemp -d /tmp/rpw41.XXXXXX` scratch, trap-cleanup.
  - No test framework in repo (per spec Non-Goals) — recorded fixture procedure IS the locking evidence.
- No CI lane in this repo; validation = the recorded procedure.

## Task ledger (live)

### T1 — read-only prechecks (mode: enabling; scenarios: none) — DONE

- `git status --porcelain=v1`: `?? docs/progress/dryrun-uninstall-safety-loop.md` only (the owned exemption). HEAD = 9d12f5c. Spec blob re-hash = 54932655… ✓.
- `bash -n scripts/install.sh` → exit 0 CLEAN.
- Containment baselines: real `~/.codex/hooks.json` sha256 = c3446bc1cf441eb9f7385835f85a5442aad0134c0d78263a02a445c55d172d95; porcelain baseline = owned progress path only. Re-checked at T3 close.
- Wrapper python3 under `env -i PATH=/usr/bin:/bin:/usr/sbin:/sbin`: /usr/bin/python3 (3.9.6) — precondition OK; fix code is 3.9-compatible.
- implementation_base_sha = 9d12f5c recorded (= plan commit, pre-fix script source for the T3 demo extraction).
- Harness scaffold decision (T1.3): **no committed harness file** — procedure recorded as re-runnable command blocks + the harness script verbatim in this progress doc; fixtures under canonicalized mktemp scratch with trap cleanup; every invocation through run_install.

### T2 — the fix (mode: Implement; scenarios S-001..S-007 code side, S-008/S-009 by non-interference)

- Red evidence: T3 §pre-fix demonstration (runs the harness against the extracted pre-fix script per plan T3.2 — the three defects observed; brief + plan sequence the demonstration inside T3, after the T2 commit, using `git show 9d12f5c:scripts/install.sh`).
- Edit: replace the whole `if uninst:` block (:304-323 at base) with the reconciled design (prune-all-events, isinstance-guarded exact-command ownership, emptied-by-this-run container dropping, removed==0 early no-op, delete = not data, one marked dry line per outcome, real rewrite copy2+atomic-write with report after mutation, real delete without backup).


### T3 — fixture harness + verification runs (mode: Implement-red/green; scenarios S-001..S-009) — DONE, GREEN

**Harness iteration record (honest accounting):** three harness revisions preceded the green run; every red assertion traced to harness-side defects, never to the code under test — the fixed script's observed behavior was correct on every seed it was actually given:
1. run1 (133P/42F): `mutate()` dropped its mode argument so every derived seed was an unmutated only-ours copy; `no_performed` grepped the whole installer output (matched the AGENTS.md lane's known loose dry wording — the plan's recorded hand-off) instead of the Codex lane's path-scoped line; no-op `: nothing to remove` assertions matched the opencode lane's line; idempotence checks vacuous on missing files.
2. run2 (169P/6F): dry no-op loop used a stale `fx`; hand-built junk expectation omitted the surviving non-dict ENTRY; S-008 owned-count predicate overlapped the near-miss (contains `/.claude/hooks/`); minus1 expectation missed `matcher: "*"`.
3. run3 (175P/0F): **GREEN** — the locking evidence below. Diagnosis pass also re-verified the minus1 survivor byte-for-byte in an isolated fixture (Stop entry carries `matcher: "*"` materialized by the install branch's `want.get("matcher", "*")` — expectation corrected, code unchanged).

**Re-runner:** `bash` the script below (self-contained: creates its own mktemp scratch, trap-cleans it; containment re-checks inside). It is the recorded procedure — no committed harness file (T1.3 decision).

```bash
#!/bin/bash
# rpw#41 T3 fixture harness — verbatim copy recorded in docs/progress/dryrun-uninstall-safety-loop.md
# Amendments applied: A1 (pre-fix demo uses spec-base mixed-entries), A2 (edge seeds), A4 (PYTHONDONTWRITEBYTECODE),
# A5 (full .codex snapshots on hand-built fixtures). NEVER run against the real HOME — fixtures only (mkdtemp).
set -u
WT=/Users/bala/Sites/.repoprompt-worktrees/repoprompt-workflows/rp-worktree-backlog-41-dryrun-uninstall-safety
IMPL_BASE=9d12f5cddc5ca39b67bf34e628731db2e7644d0e
SCRATCH=$(mktemp -d /tmp/rpw41.XXXXXX); SCRATCH=$(cd "$SCRATCH" && pwd -P)   # canonical (/private/tmp/...)
trap 'rm -rf "$SCRATCH"' EXIT
SEEDS=$SCRATCH/seeds; RUNS=$SCRATCH/runs; mkdir -p "$SEEDS" "$RUNS"
PASS=0; FAIL=0
check() { if [ "$2" = 1 ]; then PASS=$((PASS+1)); echo "PASS: $1"; else FAIL=$((FAIL+1)); echo "FAIL: $1"; fi; }
note() { echo; echo "===== $* ====="; }
run_install() { # <fixture-home> <script> <args...>  (containment contract)
  local home="$1" script="$2"; shift 2
  [ "$(cd "$home" && pwd -P)" = "$home" ] || { echo "fixture not canonical: $home"; exit 1; }
  env -i HOME="$home" PATH=/usr/bin:/bin:/usr/sbin:/sbin PYTHONDONTWRITEBYTECODE=1 bash "$script" "$@" </dev/null
}
run_case() { # <label> <fixture> <script> <args...> -> RC global, out/err under $SCRATCH/<label>.{out,err}
  local lbl="$1" fx="$2" script="$3"; shift 3
  run_install "$fx" "$script" "$@" >"$SCRATCH/$lbl.out" 2>"$SCRATCH/$lbl.err"; RC=$?
}
snapshot() { # <root> — os.lstat walker: path|type|mode|symlink-target|sha256 (no timestamps — A4)
  python3 - "$1" <<'PYW'
import os, sys, hashlib
root = sys.argv[1]
def sha(p):
    h = hashlib.sha256()
    with open(p, 'rb') as f:
        for c in iter(lambda: f.read(65536), b''): h.update(c)
    return h.hexdigest()
lines = []
def walk(d):
    for name in sorted(os.listdir(d)):
        p = os.path.join(d, name)
        st = os.lstat(p)
        if os.path.islink(p): lines.append(f"{p}|link|{oct(st.st_mode)}|{os.readlink(p)}")
        elif os.path.isdir(p): lines.append(f"{p}|dir|{oct(st.st_mode)}"); walk(p)
        else: lines.append(f"{p}|file|{oct(st.st_mode)}|{sha(p)}")
walk(root)
print("\n".join(lines))
PYW
}
expect_json() { # <file> <python dict literal> — order-exact structural equality via json.dumps
  python3 - "$1" "$2" <<'PYX'
import json, sys
actual = json.load(open(sys.argv[1])); expected = eval(sys.argv[2])
sys.exit(0 if json.dumps(actual) == json.dumps(expected) else 1)
PYX
}
outcome_line() { grep -F "$1/.codex/hooks.json" "$SCRATCH/$2.out" || true; }
hdr_ok() { grep -q '• Codex global hooks' "$SCRATCH/$1.out"; }
one_outcome() { [ "$(grep -cF "$1/.codex/hooks.json" "$SCRATCH/$2.out")" = 1 ]; }
no_performed() { ! grep -E '^  removed |: removed [0-9]+ registrations' "$SCRATCH/$1.out" | grep -qF "$2/.codex/hooks.json"; }
sha_of() { shasum -a 256 "$1" | cut -d' ' -f1; }
mkrun() { local fx; fx=$(mktemp -d "$SCRATCH/runs/$1.XXXXXX"); cp -a "$SEEDS/$2/." "$fx/"; echo "$fx"; }
mutate() { python3 - "$1" "$2" <<'PYM'
import json, sys, copy
p = sys.argv[1]; d = json.load(open(p)); ptu = d["hooks"]["PostToolUse"]
bash = next(e for e in ptu if e.get("matcher") == "Bash")
NEAR = {"type": "command", "command": 'TQ_HOOK_RUNTIME=codex python3 "$HOME/.claude/hooks/test-quality-reminder.py" extra-arg'}
FOR_MIX = {"type": "command", "command": "echo foreign-mixed"}
FOR_ENTRY = {"matcher": "Foreign|Tool", "hooks": [{"type": "command", "command": "echo foreign-only"}]}
mode = sys.argv[2] if len(sys.argv) > 2 else ""
if mode in ("mixed", "mixedbase", "minus1"):
    bash["hooks"] += [copy.deepcopy(FOR_MIX), copy.deepcopy(NEAR)]
    ptu.append(copy.deepcopy(FOR_ENTRY))
if mode == "mixed":  # plan-added D3 enrichments (post-fix only — A1)
    tq = copy.deepcopy(bash["hooks"][0])
    sq = copy.deepcopy(next(e for e in ptu if e.get("matcher") == "apply_patch|Edit|Write")["hooks"][0])
    bash["hooks"] += [{"type": "command", "command": ["echo"]}, tq]
    ptu.append({"matcher": "Custom|Matcher", "hooks": [sq]})
if mode == "minus1":
    d["hooks"]["Stop"][0]["hooks"] = []
if mode == "edge-event":
    tq = copy.deepcopy(bash["hooks"][0]); d["hooks"]["Notification"] = [{"hooks": [tq]}]
if mode == "edge-preevent":
    d["hooks"]["Weird"] = []
if mode == "edge-junk":
    bash["hooks"] += ["junk-handler-string", {"type": "command"}]
    ptu += ["raw-string-junk", {"matcher": "ForeignEmpty", "hooks": []}, {"matcher": "NoHooksList"}]
if mode == "toplevel":
    d = {"model": "gpt-5.2-codex", **d}
if mode == "toplevel-falsey":
    d = {"model": None, **d}
with open(p, "w") as f: json.dump(d, f, indent=2); f.write("\n")
PYM
}
hand_seed() { mkdir -p "$SEEDS/$1/.codex"; printf '%s' "$2" > "$SEEDS/$1/.codex/hooks.json"; }

note "T3.0 preconditions + containment baselines"
env -i PATH=/usr/bin:/bin:/usr/sbin:/sbin sh -c 'command -v python3 >/dev/null' && echo "python3: resolvable in wrapper env" || { echo "python3 MISSING in wrapper env"; exit 1; }
REAL_SHA_T0=$( [ -f "$HOME/.codex/hooks.json" ] && sha_of "$HOME/.codex/hooks.json" || echo ABSENT )
echo "real ~/.codex/hooks.json baseline sha: $REAL_SHA_T0"

note "T3.1 seeds"
FIXED=$WT/scripts/install.sh
SO=$SEEDS/onlyours; mkdir -p "$SO"
run_case seed-onlyours "$SO" "$FIXED"
check "seed: flagless install exits 0" $([ "$RC" = 0 ] && echo 1 || echo 0)
check "seed: lane header present" $(hdr_ok seed-onlyours && echo 1 || echo 0)
python3 - "$SO/.codex/hooks.json" <<'PYS'
import json, sys
d = json.load(open(sys.argv[1]))
hs = [h for ev in d["hooks"].values() for e in ev for h in e["hooks"]]
cmds = [h["command"] for h in hs]
ok = len(hs) == 14 and all(isinstance(c, str) and '/.claude/hooks/' in c for c in cmds)
ok = ok and sum('test-quality-reminder.py' in c for c in cmds) == 2 \
     and sum('ci-push-gate.py" gate' in c for c in cmds) == 1 \
     and sum('spec-conformance-gate.py' in c for c in cmds) == 1
sys.exit(0 if ok else 1)
PYS
check "seed only-ours: exactly 14 owned handlers, spot-grep 3 known commands" $([ $? = 0 ] && echo 1 || echo 0)
for s in mixed mixedbase minus1 edge-event edge-preevent edge-junk toplevel toplevel-falsey; do
  cp -a "$SO" "$SEEDS/$s"; mutate "$SEEDS/$s/.codex/hooks.json" "$s"
done
cp -a "$SO" "$SEEDS/prebak-only";  printf 'SENTINEL-BAKE-ONLY\n'  > "$SEEDS/prebak-only/.codex/hooks.json.bak"
cp -a "$SEEDS/mixed" "$SEEDS/prebak-mixed"; printf 'SENTINEL-BAKE-MIXED\n' > "$SEEDS/prebak-mixed/.codex/hooks.json.bak"
hand_seed foreign '{"hooks":{"PostToolUse":[{"matcher":"Foreign","hooks":[{"type":"command","command":"echo hi"}]}]}}'
hand_seed empty1 '{}'
hand_seed empty2 '{"hooks":{}}'
hand_seed invalid1 '{not json'
hand_seed invalid2 '[]'
mkdir -p "$SEEDS/absent/.codex"
echo "seeds built: onlyours mixed mixedbase minus1 edge-event edge-preevent edge-junk toplevel toplevel-falsey prebak-only prebak-mixed foreign empty1 empty2 invalid1 invalid2 absent"

note "T3.2 pre-fix demonstration (extracted implementation_base_sha script; spec-base seeds — A1)"
git -C "$WT" show "$IMPL_BASE:scripts/install.sh" > "$SCRATCH/install-prefix.sh"
DEMO=$SCRATCH/install-prefix.sh

fx=$(mkrun demo1-dryuninst-onlyours onlyours)
run_case demo1 "$fx" "$DEMO" --dry-run --uninstall
echo "-- demo1: exit=$RC outcome: $(outcome_line "$fx" demo1)"
check "D1 demo1: lane header present" $(hdr_ok demo1 && echo 1 || echo 0)
check "D1 demo1 (defect 1): dry-run REALLY deleted the file" $([ ! -e "$fx/.codex/hooks.json" ] && echo 1 || echo 0)

fx=$(mkrun demo2-uninst-mixedbase mixedbase); PRE_SHA=$(sha_of "$fx/.codex/hooks.json")
run_case demo2 "$fx" "$DEMO" --uninstall
echo "-- demo2: exit=$RC outcome: $(outcome_line "$fx" demo2)"
check "D3 demo2: lane header present" $(hdr_ok demo2 && echo 1 || echo 0)
check "D3 demo2 (defect 3): report claims ': removed 14 registrations'" $(grep -q ': removed 14 registrations' "$SCRATCH/demo2.out" && echo 1 || echo 0)
check "D3 demo2 (defect 3): file on disk UNCHANGED (removal not persisted)" $([ "$(sha_of "$fx/.codex/hooks.json")" = "$PRE_SHA" ] && echo 1 || echo 0)
check "D3 demo2 (defect 3): owned TQ command still present in file" $(grep -qF 'test-quality-reminder.py' "$fx/.codex/hooks.json" && echo 1 || echo 0)

fx=$(mkrun demo3-uninst-toplevel toplevel)
run_case demo3 "$fx" "$DEMO" --uninstall
echo "-- demo3: exit=$RC outcome: $(outcome_line "$fx" demo3)"
check "D2 demo3: lane header present" $(hdr_ok demo3 && echo 1 || echo 0)
check "D2 demo3 (defect 2): whole file deleted WITH foreign model key" $([ ! -e "$fx/.codex/hooks.json" ] && echo 1 || echo 0)

note "T3.3 post-fix matrix — dry --uninstall runs (whole-HOME identity)"
DRYSEEDS="onlyours prebak-only mixed prebak-mixed toplevel toplevel-falsey edge-event edge-preevent edge-junk minus1 foreign empty1 empty2 invalid1 invalid2 absent"
for s in $DRYSEEDS; do
  lbl="dry-$s"; fx=$(mkrun "$lbl" "$s"); SNAP=$(snapshot "$fx")
  run_case "$lbl" "$fx" "$FIXED" --dry-run --uninstall
  echo "-- $lbl: exit=$RC outcome: $(outcome_line "$fx" "$lbl")"
  check "$lbl: exits 0" $([ "$RC" = 0 ] && echo 1 || echo 0)
  check "$lbl: lane header present" $(hdr_ok "$lbl" && echo 1 || echo 0)
  if [ "$s" = invalid1 ] || [ "$s" = invalid2 ]; then
    check "$lbl (S-007): skip line on stderr" $(grep -q 'skip     ~/.codex/hooks.json (registration failed)' "$SCRATCH/$lbl.err" && echo 1 || echo 0)
    check "$lbl (S-007): no stdout outcome line (count 0)" $([ "$(grep -cF "$fx/.codex/hooks.json" "$SCRATCH/$lbl.out")" = 0 ] && echo 1 || echo 0)
  else
    check "$lbl: exactly one path-scoped outcome line" $(one_outcome "$fx" "$lbl" && echo 1 || echo 0)
    check "$lbl: dry marker + nothing written on outcome line" $(outcome_line "$fx" "$lbl" | grep -qE '\[dry-run\].*\(nothing written\)' && echo 1 || echo 0)
    check "$lbl: no performed phrasing" $(no_performed "$lbl" "$fx" && echo 1 || echo 0)
  fi
  check "$lbl: whole-HOME snapshot identity (dry writes nothing)" $([ "$SNAP" = "$(snapshot "$fx")" ] && echo 1 || echo 0)
done
check "dry-onlyours (S-001): would-remove-the-file preview with 14" $(grep -qF 'would remove the file — 14 registrations, nothing else remains (nothing written)' "$SCRATCH/dry-onlyours.out" && echo 1 || echo 0)
SENT_SHA_ONLY=$(printf 'SENTINEL-BAKE-ONLY\n' | shasum -a 256 | cut -d' ' -f1)
check "dry-prebak-only (S-001): sentinel .bak untouched" $([ "$(sha_of "$(ls "$SCRATCH"/runs/dry-prebak-only.*/.codex/hooks.json.bak)")" = "$SENT_SHA_ONLY" ] && echo 1 || echo 0)
check "dry-mixed (S-002): would-rewrite preview with 16" $(grep -qF 'would remove 16 registrations, rewrite with foreign content preserved (backup:' "$SCRATCH/dry-mixed.out" && echo 1 || echo 0)
check "dry-toplevel (S-002): would-rewrite preview with 14" $(grep -qF 'would remove 14 registrations, rewrite with foreign content preserved' "$SCRATCH/dry-toplevel.out" && echo 1 || echo 0)
check "dry-toplevel-falsey (A2): would-rewrite preview with 14" $(grep -qF 'would remove 14 registrations, rewrite with foreign content preserved' "$SCRATCH/dry-toplevel-falsey.out" && echo 1 || echo 0)
check "dry-edge-event (A2): would-remove-the-file preview with 15 (command-based ownership)" $(grep -qF 'would remove the file — 15 registrations' "$SCRATCH/dry-edge-event.out" && echo 1 || echo 0)
check "dry-edge-preevent (A2): would-rewrite preview with 14 (pre-existing empty event survives)" $(grep -qF 'would remove 14 registrations, rewrite with foreign content preserved' "$SCRATCH/dry-edge-preevent.out" && echo 1 || echo 0)
check "dry-edge-junk (A2): would-rewrite preview with 14" $(grep -qF 'would remove 14 registrations, rewrite with foreign content preserved' "$SCRATCH/dry-edge-junk.out" && echo 1 || echo 0)
check "dry-minus1: would-rewrite preview with 13" $(grep -qF 'would remove 13 registrations, rewrite with foreign content preserved' "$SCRATCH/dry-minus1.out" && echo 1 || echo 0)
for s in foreign empty1 empty2 absent; do
  check "dry-$s (S-006): marked no-op line" $(grep -F ': nothing to remove (nothing written)' "$SCRATCH/dry-$s.out" | grep -qF '/.codex/hooks.json' && echo 1 || echo 0)
done

note "T3.3 post-fix matrix — real --uninstall runs"
for s in onlyours prebak-only; do
  lbl="real-$s"; fx=$(mkrun "$lbl" "$s")
  run_case "$lbl" "$fx" "$FIXED" --uninstall
  echo "-- $lbl: exit=$RC outcome: $(outcome_line "$fx" "$lbl")"
  check "$lbl: exits 0" $([ "$RC" = 0 ] && echo 1 || echo 0)
  check "$lbl (S-003): file removed" $([ ! -e "$fx/.codex/hooks.json" ] && echo 1 || echo 0)
  check "$lbl (S-003): 'removed ... (14 hook registrations)' line" $(grep -qE "^  removed  .*hooks\.json \(14 hook registrations\)$" "$SCRATCH/$lbl.out" && echo 1 || echo 0)
done
check "real-onlyours (S-003): no .bak created" $([ ! -e "$(ls -d "$SCRATCH"/runs/real-onlyours.*/.codex)/hooks.json.bak" ] && echo 1 || echo 0)
check "real-prebak-only (S-003): pre-existing sentinel .bak untouched" $([ "$(sha_of "$(ls "$SCRATCH"/runs/real-prebak-only.*/.codex/hooks.json.bak)")" = "$SENT_SHA_ONLY" ] && echo 1 || echo 0)

EXP_MIXED="{'hooks': {'PostToolUse': [{'matcher': 'Bash', 'hooks': [{'type': 'command', 'command': 'echo foreign-mixed'}, {'type': 'command', 'command': 'TQ_HOOK_RUNTIME=codex python3 \"\$HOME/.claude/hooks/test-quality-reminder.py\" extra-arg'}, {'type': 'command', 'command': ['echo']}]}, {'matcher': 'Foreign|Tool', 'hooks': [{'type': 'command', 'command': 'echo foreign-only'}]}]}}"
for s in mixed prebak-mixed; do
  lbl="real-$s"; fx=$(mkrun "$lbl" "$s"); HJ="$fx/.codex/hooks.json"; PRE=$(sha_of "$HJ")
  run_case "$lbl" "$fx" "$FIXED" --uninstall
  echo "-- $lbl: exit=$RC outcome: $(outcome_line "$fx" "$lbl")"
  check "$lbl: exits 0" $([ "$RC" = 0 ] && echo 1 || echo 0)
  check "$lbl (S-004): survivors equal hand-built expected doc (order-exact)" $(expect_json "$HJ" "$EXP_MIXED" && echo 1 || echo 0)
  check "$lbl (S-004): .bak byte-equal pre-run file" $([ "$(sha_of "$HJ.bak")" = "$PRE" ] && echo 1 || echo 0)
  check "$lbl (S-004): removal count 16 matches owned gone" $(grep -qF ': removed 16 registrations (backup:' "$SCRATCH/$lbl.out" && echo 1 || echo 0)
  check "$lbl (S-004): foreign-preserved wording" $(grep -qF '— foreign content preserved' "$SCRATCH/$lbl.out" && echo 1 || echo 0)
done
fx=$(ls -d "$SCRATCH"/runs/real-mixed.*); HJ="$fx/.codex/hooks.json"; PRE_F=$(sha_of "$HJ"); PRE_B=$(sha_of "$HJ.bak")
run_case idem-mixed "$fx" "$FIXED" --uninstall
echo "-- idem-mixed: exit=$RC outcome: $(outcome_line "$fx" idem-mixed)"
check "idem (T3.5): re-run uninstall = no-op" $(grep -qF ': nothing to remove' "$SCRATCH/idem-mixed.out" && echo 1 || echo 0)
check "idem (T3.5): file exists + unchanged" $([ -f "$HJ" ] && [ "$(sha_of "$HJ")" = "$PRE_F" ] && echo 1 || echo 0)
check "idem (T3.5): .bak exists + unchanged" $([ -f "$HJ.bak" ] && [ "$(sha_of "$HJ.bak")" = "$PRE_B" ] && echo 1 || echo 0)

fx=$(mkrun real-toplevel toplevel); HJ="$fx/.codex/hooks.json"; PRE=$(sha_of "$HJ")
run_case real-toplevel "$fx" "$FIXED" --uninstall
echo "-- real-toplevel: exit=$RC outcome: $(outcome_line "$fx" real-toplevel)"
check "real-toplevel (S-005): file = hand-built {'model': 'gpt-5.2-codex'} exactly" $(expect_json "$HJ" "{'model': 'gpt-5.2-codex'}" && echo 1 || echo 0)
check "real-toplevel (S-005): .bak byte-equal pre-run" $([ "$(sha_of "$HJ.bak")" = "$PRE" ] && echo 1 || echo 0)
fx=$(mkrun real-toplevel-falsey toplevel-falsey); HJ="$fx/.codex/hooks.json"; PRE=$(sha_of "$HJ")
run_case real-toplevel-falsey "$fx" "$FIXED" --uninstall
echo "-- real-toplevel-falsey: exit=$RC outcome: $(outcome_line "$fx" real-toplevel-falsey)"
check "real-toplevel-falsey (A2/S-005): file = {'model': None} (key presence, not truthiness)" $(expect_json "$HJ" "{'model': None}" && echo 1 || echo 0)
check "real-toplevel-falsey (A2/S-005): .bak byte-equal pre-run" $([ "$(sha_of "$HJ.bak")" = "$PRE" ] && echo 1 || echo 0)

fx=$(mkrun real-edge-event edge-event)
run_case real-edge-event "$fx" "$FIXED" --uninstall
echo "-- real-edge-event: exit=$RC outcome: $(outcome_line "$fx" real-edge-event)"
check "real-edge-event (A2): owned under foreign event counted (15) and file deleted" $([ ! -e "$fx/.codex/hooks.json" ] && grep -qE '\(15 hook registrations\)$' "$SCRATCH/real-edge-event.out" && echo 1 || echo 0)
fx=$(mkrun real-edge-preevent edge-preevent); HJ="$fx/.codex/hooks.json"; PRE=$(sha_of "$HJ")
run_case real-edge-preevent "$fx" "$FIXED" --uninstall
echo "-- real-edge-preevent: exit=$RC outcome: $(outcome_line "$fx" real-edge-preevent)"
check "real-edge-preevent (A2): rewrite NOT delete — survivors = {'hooks': {'Weird': []}}" $(expect_json "$HJ" "{'hooks': {'Weird': []}}" && echo 1 || echo 0)
check "real-edge-preevent (A2): .bak present, byte-equal" $([ "$(sha_of "$HJ.bak")" = "$PRE" ] && echo 1 || echo 0)
EXP_JUNK="{'hooks': {'PostToolUse': [{'matcher': 'Bash', 'hooks': ['junk-handler-string', {'type': 'command'}]}, 'raw-string-junk', {'matcher': 'ForeignEmpty', 'hooks': []}, {'matcher': 'NoHooksList'}]}}"
fx=$(mkrun real-edge-junk edge-junk); HJ="$fx/.codex/hooks.json"; PRE=$(sha_of "$HJ")
run_case real-edge-junk "$fx" "$FIXED" --uninstall
echo "-- real-edge-junk: exit=$RC outcome: $(outcome_line "$fx" real-edge-junk)"
check "real-edge-junk (A2): survivors equal hand-built junk-expected doc" $(expect_json "$HJ" "$EXP_JUNK" && echo 1 || echo 0)
check "real-edge-junk (A2): .bak byte-equal pre-run" $([ "$(sha_of "$HJ.bak")" = "$PRE" ] && echo 1 || echo 0)

EXP_MINUS1="{'hooks': {'PostToolUse': [{'matcher': 'Bash', 'hooks': [{'type': 'command', 'command': 'echo foreign-mixed'}, {'type': 'command', 'command': 'TQ_HOOK_RUNTIME=codex python3 \"\$HOME/.claude/hooks/test-quality-reminder.py\" extra-arg'}]}, {'matcher': 'Foreign|Tool', 'hooks': [{'type': 'command', 'command': 'echo foreign-only'}]}], 'Stop': [{'matcher': '*', 'hooks': []}]}}"
fx=$(mkrun real-minus1 minus1); HJ="$fx/.codex/hooks.json"
run_case real-minus1 "$fx" "$FIXED" --uninstall
echo "-- real-minus1: exit=$RC outcome: $(outcome_line "$fx" real-minus1)"
check "real-minus1: survivors equal hand-built expected (13 removed)" $(expect_json "$HJ" "$EXP_MINUS1" && grep -qF ': removed 13 registrations (backup:' "$SCRATCH/real-minus1.out" && echo 1 || echo 0)

for s in foreign empty1 empty2 invalid1 invalid2 absent; do
  lbl="real-$s"; fx=$(mkrun "$lbl" "$s"); SNAP=$(snapshot "$fx/.codex")
  run_case "$lbl" "$fx" "$FIXED" --uninstall
  echo "-- $lbl: exit=$RC err: $(grep -hF '~/.codex/hooks.json' "$SCRATCH/$lbl.err" | head -1)out: $(grep -F ': nothing' "$SCRATCH/$lbl.out" | head -1)"
  check "$lbl: exits 0" $([ "$RC" = 0 ] && echo 1 || echo 0)
  check "$lbl (S-006): complete .codex tree unchanged" $([ "$SNAP" = "$(snapshot "$fx/.codex")" ] && echo 1 || echo 0)
  if [ "$s" = invalid1 ] || [ "$s" = invalid2 ]; then
    check "$lbl (S-007): skip line on stderr" $(grep -q 'skip     ~/.codex/hooks.json (registration failed)' "$SCRATCH/$lbl.err" && echo 1 || echo 0)
  else
    check "$lbl (S-006): 'nothing to remove' report" $(outcome_line "$fx" "$lbl" | grep -qF ': nothing to remove' && echo 1 || echo 0)
  fi
done

note "T3.4 install regressions (S-008/S-009)"
fx=$(mkrun inst-minus1 minus1); HJ="$fx/.codex/hooks.json"; PRE=$(sha_of "$HJ")
run_case inst-minus1 "$fx" "$FIXED"
echo "-- inst-minus1: exit=$RC outcome: $(outcome_line "$fx" inst-minus1)"
check "inst-minus1 (S-008): exactly +1 re-added, reported with backup" $(grep -qE '\+1 hook registrations \(backup:.*hooks\.json\.bak\)' "$SCRATCH/inst-minus1.out" && echo 1 || echo 0)
check "inst-minus1 (S-008): .bak byte-equal pre-run file" $([ "$(sha_of "$HJ.bak")" = "$PRE" ] && echo 1 || echo 0)
python3 - "$HJ" <<'PYS2'
import json, sys
d = json.load(open(sys.argv[1]))
hs = [h for ev in d["hooks"].values() for e in ev for h in e["hooks"]]
cmds = [h.get("command") for h in hs]
owned = sum(isinstance(c, str) and '/.claude/hooks/' in c and not c.endswith('extra-arg') for c in cmds)
foreign = sum(c in ("echo foreign-mixed", "echo foreign-only") or (isinstance(c, str) and c.endswith("extra-arg")) for c in cmds)
sys.exit(0 if (owned == 14 and foreign == 3) else 1)
PYS2
check "inst-minus1 (S-008): 14 owned + 3 foreign present, no duplicates added" $([ $? = 0 ] && echo 1 || echo 0)
fx=$(mkrun dryinst-minus1 minus1); SNAP=$(snapshot "$fx")
run_case dryinst-minus1 "$fx" "$FIXED" --dry-run
echo "-- dryinst-minus1: exit=$RC outcome: $(outcome_line "$fx" dryinst-minus1)"
check "dryinst-minus1 (S-009): previews exactly +1 with nothing written" $(grep -qE '\+1 hook registrations \(nothing written\)' "$SCRATCH/dryinst-minus1.out" && echo 1 || echo 0)
check "dryinst-minus1 (S-009): whole-HOME identity" $([ "$SNAP" = "$(snapshot "$fx")" ] && echo 1 || echo 0)
fx=$(mkrun inst-mixedbase mixedbase); SNAPF=$(sha_of "$fx/.codex/hooks.json")
run_case inst-mixedbase "$fx" "$FIXED"
echo "-- inst-mixedbase: exit=$RC outcome: $(outcome_line "$fx" inst-mixedbase)"
check "inst-mixedbase (idempotence observation): already registered" $(grep -qF ': already registered' "$SCRATCH/inst-mixedbase.out" && echo 1 || echo 0)
check "inst-mixedbase (idempotence observation): no write, no .bak" $([ "$(sha_of "$fx/.codex/hooks.json")" = "$SNAPF" ] && [ ! -e "$fx/.codex/hooks.json.bak" ] && echo 1 || echo 0)

note "T3.6 closeout — containment re-checks"
REAL_SHA_T1=$( [ -f "$HOME/.codex/hooks.json" ] && sha_of "$HOME/.codex/hooks.json" || echo ABSENT )
check "containment: real ~/.codex/hooks.json sha unchanged" $([ "$REAL_SHA_T0" = "$REAL_SHA_T1" ] && echo 1 || echo 0)
echo "scratch removed by trap on exit"

note "SUMMARY"
echo "PASS=$PASS FAIL=$FAIL"
[ "$FAIL" = 0 ] && echo "HARNESS: GREEN" || echo "HARNESS: RED"
exit $([ "$FAIL" = 0 ] && echo 0 || echo 1)
```

**Green run log (observed, 2026-12-25 — every `-- label: exit=N outcome:` line is a fixture case → observed lane outcome + exit code):**

```

===== T3.0 preconditions + containment baselines =====
python3: resolvable in wrapper env
real ~/.codex/hooks.json baseline sha: c3446bc1cf441eb9f7385835f85a5442aad0134c0d78263a02a445c55d172d95

===== T3.1 seeds =====
PASS: seed: flagless install exits 0
PASS: seed: lane header present
PASS: seed only-ours: exactly 14 owned handlers, spot-grep 3 known commands
seeds built: onlyours mixed mixedbase minus1 edge-event edge-preevent edge-junk toplevel toplevel-falsey prebak-only prebak-mixed foreign empty1 empty2 invalid1 invalid2 absent

===== T3.2 pre-fix demonstration (extracted implementation_base_sha script; spec-base seeds — A1) =====
-- demo1: exit=0 outcome:   removed  /private/tmp/rpw41.unoQR8/runs/demo1-dryuninst-onlyours.xy9FhD/.codex/hooks.json (14 hook registrations)
PASS: D1 demo1: lane header present
PASS: D1 demo1 (defect 1): dry-run REALLY deleted the file
-- demo2: exit=0 outcome:   settings /private/tmp/rpw41.unoQR8/runs/demo2-uninst-mixedbase.iy3JGL/.codex/hooks.json: removed 14 registrations
PASS: D3 demo2: lane header present
PASS: D3 demo2 (defect 3): report claims ': removed 14 registrations'
PASS: D3 demo2 (defect 3): file on disk UNCHANGED (removal not persisted)
PASS: D3 demo2 (defect 3): owned TQ command still present in file
-- demo3: exit=0 outcome:   removed  /private/tmp/rpw41.unoQR8/runs/demo3-uninst-toplevel.zMJ6oR/.codex/hooks.json (14 hook registrations)
PASS: D2 demo3: lane header present
PASS: D2 demo3 (defect 2): whole file deleted WITH foreign model key

===== T3.3 post-fix matrix — dry --uninstall runs (whole-HOME identity) =====
-- dry-onlyours: exit=0 outcome:     [dry-run] /private/tmp/rpw41.unoQR8/runs/dry-onlyours.zej4qM/.codex/hooks.json: would remove the file — 14 registrations, nothing else remains (nothing written)
PASS: dry-onlyours: exits 0
PASS: dry-onlyours: lane header present
PASS: dry-onlyours: exactly one path-scoped outcome line
PASS: dry-onlyours: dry marker + nothing written on outcome line
PASS: dry-onlyours: no performed phrasing
PASS: dry-onlyours: whole-HOME snapshot identity (dry writes nothing)
-- dry-prebak-only: exit=0 outcome:     [dry-run] /private/tmp/rpw41.unoQR8/runs/dry-prebak-only.8cOlzv/.codex/hooks.json: would remove the file — 14 registrations, nothing else remains (nothing written)
PASS: dry-prebak-only: exits 0
PASS: dry-prebak-only: lane header present
PASS: dry-prebak-only: exactly one path-scoped outcome line
PASS: dry-prebak-only: dry marker + nothing written on outcome line
PASS: dry-prebak-only: no performed phrasing
PASS: dry-prebak-only: whole-HOME snapshot identity (dry writes nothing)
-- dry-mixed: exit=0 outcome:     [dry-run] /private/tmp/rpw41.unoQR8/runs/dry-mixed.YAMNZs/.codex/hooks.json: would remove 16 registrations, rewrite with foreign content preserved (backup: /private/tmp/rpw41.unoQR8/runs/dry-mixed.YAMNZs/.codex/hooks.json.bak) (nothing written)
PASS: dry-mixed: exits 0
PASS: dry-mixed: lane header present
PASS: dry-mixed: exactly one path-scoped outcome line
PASS: dry-mixed: dry marker + nothing written on outcome line
PASS: dry-mixed: no performed phrasing
PASS: dry-mixed: whole-HOME snapshot identity (dry writes nothing)
-- dry-prebak-mixed: exit=0 outcome:     [dry-run] /private/tmp/rpw41.unoQR8/runs/dry-prebak-mixed.3BS5Lb/.codex/hooks.json: would remove 16 registrations, rewrite with foreign content preserved (backup: /private/tmp/rpw41.unoQR8/runs/dry-prebak-mixed.3BS5Lb/.codex/hooks.json.bak) (nothing written)
PASS: dry-prebak-mixed: exits 0
PASS: dry-prebak-mixed: lane header present
PASS: dry-prebak-mixed: exactly one path-scoped outcome line
PASS: dry-prebak-mixed: dry marker + nothing written on outcome line
PASS: dry-prebak-mixed: no performed phrasing
PASS: dry-prebak-mixed: whole-HOME snapshot identity (dry writes nothing)
-- dry-toplevel: exit=0 outcome:     [dry-run] /private/tmp/rpw41.unoQR8/runs/dry-toplevel.Oc3EOH/.codex/hooks.json: would remove 14 registrations, rewrite with foreign content preserved (backup: /private/tmp/rpw41.unoQR8/runs/dry-toplevel.Oc3EOH/.codex/hooks.json.bak) (nothing written)
PASS: dry-toplevel: exits 0
PASS: dry-toplevel: lane header present
PASS: dry-toplevel: exactly one path-scoped outcome line
PASS: dry-toplevel: dry marker + nothing written on outcome line
PASS: dry-toplevel: no performed phrasing
PASS: dry-toplevel: whole-HOME snapshot identity (dry writes nothing)
-- dry-toplevel-falsey: exit=0 outcome:     [dry-run] /private/tmp/rpw41.unoQR8/runs/dry-toplevel-falsey.IBNWVK/.codex/hooks.json: would remove 14 registrations, rewrite with foreign content preserved (backup: /private/tmp/rpw41.unoQR8/runs/dry-toplevel-falsey.IBNWVK/.codex/hooks.json.bak) (nothing written)
PASS: dry-toplevel-falsey: exits 0
PASS: dry-toplevel-falsey: lane header present
PASS: dry-toplevel-falsey: exactly one path-scoped outcome line
PASS: dry-toplevel-falsey: dry marker + nothing written on outcome line
PASS: dry-toplevel-falsey: no performed phrasing
PASS: dry-toplevel-falsey: whole-HOME snapshot identity (dry writes nothing)
-- dry-edge-event: exit=0 outcome:     [dry-run] /private/tmp/rpw41.unoQR8/runs/dry-edge-event.4svWg1/.codex/hooks.json: would remove the file — 15 registrations, nothing else remains (nothing written)
PASS: dry-edge-event: exits 0
PASS: dry-edge-event: lane header present
PASS: dry-edge-event: exactly one path-scoped outcome line
PASS: dry-edge-event: dry marker + nothing written on outcome line
PASS: dry-edge-event: no performed phrasing
PASS: dry-edge-event: whole-HOME snapshot identity (dry writes nothing)
-- dry-edge-preevent: exit=0 outcome:     [dry-run] /private/tmp/rpw41.unoQR8/runs/dry-edge-preevent.p8Ily4/.codex/hooks.json: would remove 14 registrations, rewrite with foreign content preserved (backup: /private/tmp/rpw41.unoQR8/runs/dry-edge-preevent.p8Ily4/.codex/hooks.json.bak) (nothing written)
PASS: dry-edge-preevent: exits 0
PASS: dry-edge-preevent: lane header present
PASS: dry-edge-preevent: exactly one path-scoped outcome line
PASS: dry-edge-preevent: dry marker + nothing written on outcome line
PASS: dry-edge-preevent: no performed phrasing
PASS: dry-edge-preevent: whole-HOME snapshot identity (dry writes nothing)
-- dry-edge-junk: exit=0 outcome:     [dry-run] /private/tmp/rpw41.unoQR8/runs/dry-edge-junk.5A5CWP/.codex/hooks.json: would remove 14 registrations, rewrite with foreign content preserved (backup: /private/tmp/rpw41.unoQR8/runs/dry-edge-junk.5A5CWP/.codex/hooks.json.bak) (nothing written)
PASS: dry-edge-junk: exits 0
PASS: dry-edge-junk: lane header present
PASS: dry-edge-junk: exactly one path-scoped outcome line
PASS: dry-edge-junk: dry marker + nothing written on outcome line
PASS: dry-edge-junk: no performed phrasing
PASS: dry-edge-junk: whole-HOME snapshot identity (dry writes nothing)
-- dry-minus1: exit=0 outcome:     [dry-run] /private/tmp/rpw41.unoQR8/runs/dry-minus1.5g6Yku/.codex/hooks.json: would remove 13 registrations, rewrite with foreign content preserved (backup: /private/tmp/rpw41.unoQR8/runs/dry-minus1.5g6Yku/.codex/hooks.json.bak) (nothing written)
PASS: dry-minus1: exits 0
PASS: dry-minus1: lane header present
PASS: dry-minus1: exactly one path-scoped outcome line
PASS: dry-minus1: dry marker + nothing written on outcome line
PASS: dry-minus1: no performed phrasing
PASS: dry-minus1: whole-HOME snapshot identity (dry writes nothing)
-- dry-foreign: exit=0 outcome:     [dry-run] /private/tmp/rpw41.unoQR8/runs/dry-foreign.zcLpyH/.codex/hooks.json: nothing to remove (nothing written)
PASS: dry-foreign: exits 0
PASS: dry-foreign: lane header present
PASS: dry-foreign: exactly one path-scoped outcome line
PASS: dry-foreign: dry marker + nothing written on outcome line
PASS: dry-foreign: no performed phrasing
PASS: dry-foreign: whole-HOME snapshot identity (dry writes nothing)
-- dry-empty1: exit=0 outcome:     [dry-run] /private/tmp/rpw41.unoQR8/runs/dry-empty1.1T8yla/.codex/hooks.json: nothing to remove (nothing written)
PASS: dry-empty1: exits 0
PASS: dry-empty1: lane header present
PASS: dry-empty1: exactly one path-scoped outcome line
PASS: dry-empty1: dry marker + nothing written on outcome line
PASS: dry-empty1: no performed phrasing
PASS: dry-empty1: whole-HOME snapshot identity (dry writes nothing)
-- dry-empty2: exit=0 outcome:     [dry-run] /private/tmp/rpw41.unoQR8/runs/dry-empty2.lm04QV/.codex/hooks.json: nothing to remove (nothing written)
PASS: dry-empty2: exits 0
PASS: dry-empty2: lane header present
PASS: dry-empty2: exactly one path-scoped outcome line
PASS: dry-empty2: dry marker + nothing written on outcome line
PASS: dry-empty2: no performed phrasing
PASS: dry-empty2: whole-HOME snapshot identity (dry writes nothing)
-- dry-invalid1: exit=0 outcome: 
PASS: dry-invalid1: exits 0
PASS: dry-invalid1: lane header present
PASS: dry-invalid1 (S-007): skip line on stderr
PASS: dry-invalid1 (S-007): no stdout outcome line (count 0)
PASS: dry-invalid1: whole-HOME snapshot identity (dry writes nothing)
-- dry-invalid2: exit=0 outcome: 
PASS: dry-invalid2: exits 0
PASS: dry-invalid2: lane header present
PASS: dry-invalid2 (S-007): skip line on stderr
PASS: dry-invalid2 (S-007): no stdout outcome line (count 0)
PASS: dry-invalid2: whole-HOME snapshot identity (dry writes nothing)
-- dry-absent: exit=0 outcome:     [dry-run] /private/tmp/rpw41.unoQR8/runs/dry-absent.YNpbYR/.codex/hooks.json: nothing to remove (nothing written)
PASS: dry-absent: exits 0
PASS: dry-absent: lane header present
PASS: dry-absent: exactly one path-scoped outcome line
PASS: dry-absent: dry marker + nothing written on outcome line
PASS: dry-absent: no performed phrasing
PASS: dry-absent: whole-HOME snapshot identity (dry writes nothing)
PASS: dry-onlyours (S-001): would-remove-the-file preview with 14
PASS: dry-prebak-only (S-001): sentinel .bak untouched
PASS: dry-mixed (S-002): would-rewrite preview with 16
PASS: dry-toplevel (S-002): would-rewrite preview with 14
PASS: dry-toplevel-falsey (A2): would-rewrite preview with 14
PASS: dry-edge-event (A2): would-remove-the-file preview with 15 (command-based ownership)
PASS: dry-edge-preevent (A2): would-rewrite preview with 14 (pre-existing empty event survives)
PASS: dry-edge-junk (A2): would-rewrite preview with 14
PASS: dry-minus1: would-rewrite preview with 13
PASS: dry-foreign (S-006): marked no-op line
PASS: dry-empty1 (S-006): marked no-op line
PASS: dry-empty2 (S-006): marked no-op line
PASS: dry-absent (S-006): marked no-op line

===== T3.3 post-fix matrix — real --uninstall runs =====
-- real-onlyours: exit=0 outcome:   removed  /private/tmp/rpw41.unoQR8/runs/real-onlyours.lBqQnu/.codex/hooks.json (14 hook registrations)
PASS: real-onlyours: exits 0
PASS: real-onlyours (S-003): file removed
PASS: real-onlyours (S-003): 'removed ... (14 hook registrations)' line
-- real-prebak-only: exit=0 outcome:   removed  /private/tmp/rpw41.unoQR8/runs/real-prebak-only.HluwGo/.codex/hooks.json (14 hook registrations)
PASS: real-prebak-only: exits 0
PASS: real-prebak-only (S-003): file removed
PASS: real-prebak-only (S-003): 'removed ... (14 hook registrations)' line
PASS: real-onlyours (S-003): no .bak created
PASS: real-prebak-only (S-003): pre-existing sentinel .bak untouched
-- real-mixed: exit=0 outcome:   settings /private/tmp/rpw41.unoQR8/runs/real-mixed.u6ut6l/.codex/hooks.json: removed 16 registrations (backup: /private/tmp/rpw41.unoQR8/runs/real-mixed.u6ut6l/.codex/hooks.json.bak) — foreign content preserved
PASS: real-mixed: exits 0
PASS: real-mixed (S-004): survivors equal hand-built expected doc (order-exact)
PASS: real-mixed (S-004): .bak byte-equal pre-run file
PASS: real-mixed (S-004): removal count 16 matches owned gone
PASS: real-mixed (S-004): foreign-preserved wording
-- real-prebak-mixed: exit=0 outcome:   settings /private/tmp/rpw41.unoQR8/runs/real-prebak-mixed.67Awj6/.codex/hooks.json: removed 16 registrations (backup: /private/tmp/rpw41.unoQR8/runs/real-prebak-mixed.67Awj6/.codex/hooks.json.bak) — foreign content preserved
PASS: real-prebak-mixed: exits 0
PASS: real-prebak-mixed (S-004): survivors equal hand-built expected doc (order-exact)
PASS: real-prebak-mixed (S-004): .bak byte-equal pre-run file
PASS: real-prebak-mixed (S-004): removal count 16 matches owned gone
PASS: real-prebak-mixed (S-004): foreign-preserved wording
-- idem-mixed: exit=0 outcome:   settings /private/tmp/rpw41.unoQR8/runs/real-mixed.u6ut6l/.codex/hooks.json: nothing to remove
PASS: idem (T3.5): re-run uninstall = no-op
PASS: idem (T3.5): file exists + unchanged
PASS: idem (T3.5): .bak exists + unchanged
-- real-toplevel: exit=0 outcome:   settings /private/tmp/rpw41.unoQR8/runs/real-toplevel.e7fSsy/.codex/hooks.json: removed 14 registrations (backup: /private/tmp/rpw41.unoQR8/runs/real-toplevel.e7fSsy/.codex/hooks.json.bak) — foreign content preserved
PASS: real-toplevel (S-005): file = hand-built {'model': 'gpt-5.2-codex'} exactly
PASS: real-toplevel (S-005): .bak byte-equal pre-run
-- real-toplevel-falsey: exit=0 outcome:   settings /private/tmp/rpw41.unoQR8/runs/real-toplevel-falsey.g4Tt8l/.codex/hooks.json: removed 14 registrations (backup: /private/tmp/rpw41.unoQR8/runs/real-toplevel-falsey.g4Tt8l/.codex/hooks.json.bak) — foreign content preserved
PASS: real-toplevel-falsey (A2/S-005): file = {'model': None} (key presence, not truthiness)
PASS: real-toplevel-falsey (A2/S-005): .bak byte-equal pre-run
-- real-edge-event: exit=0 outcome:   removed  /private/tmp/rpw41.unoQR8/runs/real-edge-event.1co9OU/.codex/hooks.json (15 hook registrations)
PASS: real-edge-event (A2): owned under foreign event counted (15) and file deleted
-- real-edge-preevent: exit=0 outcome:   settings /private/tmp/rpw41.unoQR8/runs/real-edge-preevent.jy07VB/.codex/hooks.json: removed 14 registrations (backup: /private/tmp/rpw41.unoQR8/runs/real-edge-preevent.jy07VB/.codex/hooks.json.bak) — foreign content preserved
PASS: real-edge-preevent (A2): rewrite NOT delete — survivors = {'hooks': {'Weird': []}}
PASS: real-edge-preevent (A2): .bak present, byte-equal
-- real-edge-junk: exit=0 outcome:   settings /private/tmp/rpw41.unoQR8/runs/real-edge-junk.lCqGwg/.codex/hooks.json: removed 14 registrations (backup: /private/tmp/rpw41.unoQR8/runs/real-edge-junk.lCqGwg/.codex/hooks.json.bak) — foreign content preserved
PASS: real-edge-junk (A2): survivors equal hand-built junk-expected doc
PASS: real-edge-junk (A2): .bak byte-equal pre-run
-- real-minus1: exit=0 outcome:   settings /private/tmp/rpw41.unoQR8/runs/real-minus1.Z10mhr/.codex/hooks.json: removed 13 registrations (backup: /private/tmp/rpw41.unoQR8/runs/real-minus1.Z10mhr/.codex/hooks.json.bak) — foreign content preserved
PASS: real-minus1: survivors equal hand-built expected (13 removed)
-- real-foreign: exit=0 err: out:   settings /private/tmp/rpw41.unoQR8/runs/real-foreign.LLd5v5/.config/opencode/opencode.jsonc: nothing to remove
PASS: real-foreign: exits 0
PASS: real-foreign (S-006): complete .codex tree unchanged
PASS: real-foreign (S-006): 'nothing to remove' report
-- real-empty1: exit=0 err: out:   settings /private/tmp/rpw41.unoQR8/runs/real-empty1.8PwKuC/.config/opencode/opencode.jsonc: nothing to remove
PASS: real-empty1: exits 0
PASS: real-empty1 (S-006): complete .codex tree unchanged
PASS: real-empty1 (S-006): 'nothing to remove' report
-- real-empty2: exit=0 err: out:   settings /private/tmp/rpw41.unoQR8/runs/real-empty2.YqHvjD/.config/opencode/opencode.jsonc: nothing to remove
PASS: real-empty2: exits 0
PASS: real-empty2 (S-006): complete .codex tree unchanged
PASS: real-empty2 (S-006): 'nothing to remove' report
-- real-invalid1: exit=0 err:   skip     ~/.codex/hooks.json (registration failed)out:   settings /private/tmp/rpw41.unoQR8/runs/real-invalid1.oulRQI/.config/opencode/opencode.jsonc: nothing to remove
PASS: real-invalid1: exits 0
PASS: real-invalid1 (S-006): complete .codex tree unchanged
PASS: real-invalid1 (S-007): skip line on stderr
-- real-invalid2: exit=0 err:   skip     ~/.codex/hooks.json (registration failed)out:   settings /private/tmp/rpw41.unoQR8/runs/real-invalid2.QpgZHX/.config/opencode/opencode.jsonc: nothing to remove
PASS: real-invalid2: exits 0
PASS: real-invalid2 (S-006): complete .codex tree unchanged
PASS: real-invalid2 (S-007): skip line on stderr
-- real-absent: exit=0 err: out:   settings /private/tmp/rpw41.unoQR8/runs/real-absent.iXiXI1/.config/opencode/opencode.jsonc: nothing to remove
PASS: real-absent: exits 0
PASS: real-absent (S-006): complete .codex tree unchanged
PASS: real-absent (S-006): 'nothing to remove' report

===== T3.4 install regressions (S-008/S-009) =====
-- inst-minus1: exit=0 outcome:   settings /private/tmp/rpw41.unoQR8/runs/inst-minus1.K9D4pX/.codex/hooks.json: +1 hook registrations (backup: /private/tmp/rpw41.unoQR8/runs/inst-minus1.K9D4pX/.codex/hooks.json.bak) — review/trust once via /hooks
PASS: inst-minus1 (S-008): exactly +1 re-added, reported with backup
PASS: inst-minus1 (S-008): .bak byte-equal pre-run file
PASS: inst-minus1 (S-008): 14 owned + 3 foreign present, no duplicates added
-- dryinst-minus1: exit=0 outcome:     [dry-run] /private/tmp/rpw41.unoQR8/runs/dryinst-minus1.pHohgh/.codex/hooks.json: +1 hook registrations (nothing written)
PASS: dryinst-minus1 (S-009): previews exactly +1 with nothing written
PASS: dryinst-minus1 (S-009): whole-HOME identity
-- inst-mixedbase: exit=0 outcome:   settings /private/tmp/rpw41.unoQR8/runs/inst-mixedbase.HohCIF/.codex/hooks.json: already registered
PASS: inst-mixedbase (idempotence observation): already registered
PASS: inst-mixedbase (idempotence observation): no write, no .bak

===== T3.6 closeout — containment re-checks =====
PASS: containment: real ~/.codex/hooks.json sha unchanged
scratch removed by trap on exit

===== SUMMARY =====
PASS=175 FAIL=0
HARNESS: GREEN
```

**Scenario → fixture evidence summary (from the green log):**
- S-001: dry-onlyours + dry-prebak-only — would-remove-file preview (14), whole-HOME identity, sentinel untouched.
- S-002: dry-mixed (16), dry-toplevel (14), dry-toplevel-falsey (14), +prebak — would-rewrite previews, byte-identical.
- S-003: real-onlyours + real-prebak-only — file removed, `(14 hook registrations)`, no new .bak, sentinel intact.
- S-004: real-mixed + real-prebak-mixed — survivors == hand-built expected (order-exact, near-miss/unhashable/foreign survive, Custom|Matcher emptied→dropped), .bak byte-equal pre-run, count 16, foreign-preserved wording; prebak variant's sentinel replaced by fresh backup (spec: fresh overwrites earlier).
- S-005: real-toplevel → `{'model': 'gpt-5.2-codex'}` + .bak; real-toplevel-falsey → `{'model': None}` + .bak (key presence, not truthiness).
- S-006: real+dry × foreign-only/{}/`{"hooks":{}}`/absent — complete .codex tree unchanged, marked/plain no-op reports; idem-mixed re-run no-op.
- S-007: real+dry × invalid-json/invalid-array — skip line on stderr, byte-identical, exit 0.
- S-008: inst-minus1 flagless — exactly +1 re-added (Stop handler), .bak byte-equal pre-run, 14 owned + 3 foreign, no duplicates.
- S-009: dryinst-minus1 — `+1 … (nothing written)` preview, whole-HOME identity.
- Pre-fix demonstration (defects 1/2/3, spec-base seeds per A1): dry-uninst on only-ours REALLY deleted the file; uninst on mixedbase reported `: removed 14 registrations` while the file stayed byte-identical with owned commands present; uninst on toplevel deleted the file with the foreign `model` key.
- Edge evidence (A2): owned-under-foreign-event counted (15) + deleted; pre-existing empty event forced rewrite-not-delete (`{'hooks': {'Weird': []}}`); junk entries/handlers (non-dict entry, no-hooks-list entry, pre-empty matcher, non-dict handler, command-less handler, unhashable command) all survive verbatim in the hand-built-expected survivor doc.
- Containment: real `~/.codex/hooks.json` sha `c3446bc1…` unchanged start→end; scratch trap-removed.

### Validation and resume log (append)

- T2 commit 311a0d6: `bash -n` clean before (9d12f5c) and after; heredoc python `py_compile` OK.
- T3 green run: PASS=175 FAIL=0, harness exit 0; containment re-checks green.
- Resume point: T4 (README + doc comment) next.


## Review and escape ledger

### Task review (after T2+T3; oracle 3 lanes: gpt-6.2-sol-high, opus, gpt-6.3-astra-medium — all completed)

**Reconciliation inventory (every material claim → disposition):**

| Claim (lanes) | Disposition |
|---|---|
| Emptied matcher entry carrying foreign fields (e.g. operator `note`) dropped whole; sole-survivor case deletes file without backup — violates "removes exactly the installer-owned registrations" + Goal 3 clean-deletion precondition (sol-high P0; opus P2) | **accepted — fixed.** Guard: drop an emptied entry only when it holds nothing beyond installer structure (`not (e.keys() - {"matcher", "hooks"})`); foreign-field entries survive with `hooks: []`. Signature: `P0/P2|scripts/install.sh|uninstall-drops-foreign-fields-on-emptied-matcher-entry|S-003/S-004` |
| copy2 backup follows a pre-existing .bak symlink/hardlink (sol-high P0) | **rejected** — identical `copy2` in the untouched install branch + register_claude_settings (house parity); .bak-destination pre-checks/staged backup publication explicitly rejected in plan Non-goals (2nd re-raise; deduped) |
| Temp/staging file leaks on write failure (sol-high P1; astra P2) | **rejected** — temp-file cleanup on failure explicitly rejected in plan Non-goals (house parity with install branch) |
| No recorded test of the mutation-failure path (opus P2) | **rejected** — spec Non-Goals: "No fault-injection scenarios for disk-write failures … pinned by convention, not a dedicated scenario" |
| Real-mode no-op assertion should reject `[dry-run]` phrasing (all lanes, grep false-green caution) | **accepted** — harness tightened in the same re-run |
| `[dry-run]` needs grep -F/escaping; count lines not occurrences; assert full path-scoped line | **no change needed** — harness already uses -F/escaped patterns, grep -c (line count), and full fixed-string outcome greps with counts |
| Duplicate-JSON-key parser limit; non-UTF-8 em-dash print hazard after replace | **recorded hand-offs** (not filed by lanes; pre-existing house-wide exposure) |

### Finding lifecycle — `uninstall-drops-foreign-fields-on-emptied-matcher-entry`

1. Covering test first (harness +seed `edge-entryfields`: only-ours + `note` on the all-ours Stop entry; real+dry assertions): run4 = **RED exactly on the finding** — 4 REVIEW-F1 assertions failed (file deleted, no .bak, no rewrite wording), PASS=181 FAIL=4, all other assertions green.
2. Fix: commit `fix: keep emptied matcher entries carrying foreign fields on codex uninstall (Refs #41)` — one-line guard; bash -n clean; heredoc py_compile OK.
3. Re-validate: run5 = **GREEN, PASS=185 FAIL=0** (harness exit 0, containment re-checks green). Fresh review evidence: the 3-lane review itself proposed exactly this guard; the red→green pair closes the finding per Review Quality (no model-opinion close).

### Amendment ledger (append)

- A7 (oracle review lanes 1+2, 2026-12-25): an emptied matcher entry is dropped only when it carries nothing beyond installer structure (`matcher`/`hooks`); entries with foreign fields survive the removal of their owned handlers with `hooks: []`, forcing rewrite-not-delete. Rationale: spec Goal 2 "removes exactly the installer-owned registrations" + Goal 3's "its entire content was ours" precondition; the Constraints sentence "matcher entries whose handler list emptied [are dropped]" reads on entries holding only installer structure. Conformance matrix records the reconciliation. Scope: T2 code + T3 seed. Status: binding, applied.

### T3 evidence — FINAL harness + green run (supersedes the run3 copy above; adds edge-entryfields seed, tightened no-op grep)

```bash
#!/bin/bash
# rpw#41 T3 fixture harness — verbatim copy recorded in docs/progress/dryrun-uninstall-safety-loop.md
# Amendments applied: A1 (pre-fix demo uses spec-base mixed-entries), A2 (edge seeds), A4 (PYTHONDONTWRITEBYTECODE),
# A5 (full .codex snapshots on hand-built fixtures). NEVER run against the real HOME — fixtures only (mkdtemp).
set -u
WT=/Users/bala/Sites/.repoprompt-worktrees/repoprompt-workflows/rp-worktree-backlog-41-dryrun-uninstall-safety
IMPL_BASE=9d12f5cddc5ca39b67bf34e628731db2e7644d0e
SCRATCH=$(mktemp -d /tmp/rpw41.XXXXXX); SCRATCH=$(cd "$SCRATCH" && pwd -P)   # canonical (/private/tmp/...)
trap 'rm -rf "$SCRATCH"' EXIT
SEEDS=$SCRATCH/seeds; RUNS=$SCRATCH/runs; mkdir -p "$SEEDS" "$RUNS"
PASS=0; FAIL=0
check() { if [ "$2" = 1 ]; then PASS=$((PASS+1)); echo "PASS: $1"; else FAIL=$((FAIL+1)); echo "FAIL: $1"; fi; }
note() { echo; echo "===== $* ====="; }
run_install() { # <fixture-home> <script> <args...>  (containment contract)
  local home="$1" script="$2"; shift 2
  [ "$(cd "$home" && pwd -P)" = "$home" ] || { echo "fixture not canonical: $home"; exit 1; }
  env -i HOME="$home" PATH=/usr/bin:/bin:/usr/sbin:/sbin PYTHONDONTWRITEBYTECODE=1 bash "$script" "$@" </dev/null
}
run_case() { # <label> <fixture> <script> <args...> -> RC global, out/err under $SCRATCH/<label>.{out,err}
  local lbl="$1" fx="$2" script="$3"; shift 3
  run_install "$fx" "$script" "$@" >"$SCRATCH/$lbl.out" 2>"$SCRATCH/$lbl.err"; RC=$?
}
snapshot() { # <root> — os.lstat walker: path|type|mode|symlink-target|sha256 (no timestamps — A4)
  python3 - "$1" <<'PYW'
import os, sys, hashlib
root = sys.argv[1]
def sha(p):
    h = hashlib.sha256()
    with open(p, 'rb') as f:
        for c in iter(lambda: f.read(65536), b''): h.update(c)
    return h.hexdigest()
lines = []
def walk(d):
    for name in sorted(os.listdir(d)):
        p = os.path.join(d, name)
        st = os.lstat(p)
        if os.path.islink(p): lines.append(f"{p}|link|{oct(st.st_mode)}|{os.readlink(p)}")
        elif os.path.isdir(p): lines.append(f"{p}|dir|{oct(st.st_mode)}"); walk(p)
        else: lines.append(f"{p}|file|{oct(st.st_mode)}|{sha(p)}")
walk(root)
print("\n".join(lines))
PYW
}
expect_json() { # <file> <python dict literal> — order-exact structural equality via json.dumps
  python3 - "$1" "$2" <<'PYX'
import json, sys
actual = json.load(open(sys.argv[1])); expected = eval(sys.argv[2])
sys.exit(0 if json.dumps(actual) == json.dumps(expected) else 1)
PYX
}
outcome_line() { grep -F "$1/.codex/hooks.json" "$SCRATCH/$2.out" || true; }
hdr_ok() { grep -q '• Codex global hooks' "$SCRATCH/$1.out"; }
one_outcome() { [ "$(grep -cF "$1/.codex/hooks.json" "$SCRATCH/$2.out")" = 1 ]; }
no_performed() { ! grep -E '^  removed |: removed [0-9]+ registrations' "$SCRATCH/$1.out" | grep -qF "$2/.codex/hooks.json"; }
sha_of() { shasum -a 256 "$1" | cut -d' ' -f1; }
mkrun() { local fx; fx=$(mktemp -d "$SCRATCH/runs/$1.XXXXXX"); cp -a "$SEEDS/$2/." "$fx/"; echo "$fx"; }
mutate() { python3 - "$1" "$2" <<'PYM'
import json, sys, copy
p = sys.argv[1]; d = json.load(open(p)); ptu = d["hooks"]["PostToolUse"]
bash = next(e for e in ptu if e.get("matcher") == "Bash")
NEAR = {"type": "command", "command": 'TQ_HOOK_RUNTIME=codex python3 "$HOME/.claude/hooks/test-quality-reminder.py" extra-arg'}
FOR_MIX = {"type": "command", "command": "echo foreign-mixed"}
FOR_ENTRY = {"matcher": "Foreign|Tool", "hooks": [{"type": "command", "command": "echo foreign-only"}]}
mode = sys.argv[2] if len(sys.argv) > 2 else ""
if mode in ("mixed", "mixedbase", "minus1"):
    bash["hooks"] += [copy.deepcopy(FOR_MIX), copy.deepcopy(NEAR)]
    ptu.append(copy.deepcopy(FOR_ENTRY))
if mode == "mixed":  # plan-added D3 enrichments (post-fix only — A1)
    tq = copy.deepcopy(bash["hooks"][0])
    sq = copy.deepcopy(next(e for e in ptu if e.get("matcher") == "apply_patch|Edit|Write")["hooks"][0])
    bash["hooks"] += [{"type": "command", "command": ["echo"]}, tq]
    ptu.append({"matcher": "Custom|Matcher", "hooks": [sq]})
if mode == "minus1":
    d["hooks"]["Stop"][0]["hooks"] = []
if mode == "edge-event":
    tq = copy.deepcopy(bash["hooks"][0]); d["hooks"]["Notification"] = [{"hooks": [tq]}]
if mode == "edge-preevent":
    d["hooks"]["Weird"] = []
if mode == "edge-entryfields":
    d["hooks"]["Stop"][0]["note"] = "operator annotation"
if mode == "edge-junk":
    bash["hooks"] += ["junk-handler-string", {"type": "command"}]
    ptu += ["raw-string-junk", {"matcher": "ForeignEmpty", "hooks": []}, {"matcher": "NoHooksList"}]
if mode == "toplevel":
    d = {"model": "gpt-5.2-codex", **d}
if mode == "toplevel-falsey":
    d = {"model": None, **d}
with open(p, "w") as f: json.dump(d, f, indent=2); f.write("\n")
PYM
}
hand_seed() { mkdir -p "$SEEDS/$1/.codex"; printf '%s' "$2" > "$SEEDS/$1/.codex/hooks.json"; }

note "T3.0 preconditions + containment baselines"
env -i PATH=/usr/bin:/bin:/usr/sbin:/sbin sh -c 'command -v python3 >/dev/null' && echo "python3: resolvable in wrapper env" || { echo "python3 MISSING in wrapper env"; exit 1; }
REAL_SHA_T0=$( [ -f "$HOME/.codex/hooks.json" ] && sha_of "$HOME/.codex/hooks.json" || echo ABSENT )
echo "real ~/.codex/hooks.json baseline sha: $REAL_SHA_T0"

note "T3.1 seeds"
FIXED=$WT/scripts/install.sh
SO=$SEEDS/onlyours; mkdir -p "$SO"
run_case seed-onlyours "$SO" "$FIXED"
check "seed: flagless install exits 0" $([ "$RC" = 0 ] && echo 1 || echo 0)
check "seed: lane header present" $(hdr_ok seed-onlyours && echo 1 || echo 0)
python3 - "$SO/.codex/hooks.json" <<'PYS'
import json, sys
d = json.load(open(sys.argv[1]))
hs = [h for ev in d["hooks"].values() for e in ev for h in e["hooks"]]
cmds = [h["command"] for h in hs]
ok = len(hs) == 14 and all(isinstance(c, str) and '/.claude/hooks/' in c for c in cmds)
ok = ok and sum('test-quality-reminder.py' in c for c in cmds) == 2 \
     and sum('ci-push-gate.py" gate' in c for c in cmds) == 1 \
     and sum('spec-conformance-gate.py' in c for c in cmds) == 1
sys.exit(0 if ok else 1)
PYS
check "seed only-ours: exactly 14 owned handlers, spot-grep 3 known commands" $([ $? = 0 ] && echo 1 || echo 0)
for s in mixed mixedbase minus1 edge-event edge-preevent edge-junk edge-entryfields toplevel toplevel-falsey; do
  cp -a "$SO" "$SEEDS/$s"; mutate "$SEEDS/$s/.codex/hooks.json" "$s"
done
cp -a "$SO" "$SEEDS/prebak-only";  printf 'SENTINEL-BAKE-ONLY\n'  > "$SEEDS/prebak-only/.codex/hooks.json.bak"
cp -a "$SEEDS/mixed" "$SEEDS/prebak-mixed"; printf 'SENTINEL-BAKE-MIXED\n' > "$SEEDS/prebak-mixed/.codex/hooks.json.bak"
hand_seed foreign '{"hooks":{"PostToolUse":[{"matcher":"Foreign","hooks":[{"type":"command","command":"echo hi"}]}]}}'
hand_seed empty1 '{}'
hand_seed empty2 '{"hooks":{}}'
hand_seed invalid1 '{not json'
hand_seed invalid2 '[]'
mkdir -p "$SEEDS/absent/.codex"
echo "seeds built: onlyours mixed mixedbase minus1 edge-event edge-preevent edge-junk toplevel toplevel-falsey prebak-only prebak-mixed foreign empty1 empty2 invalid1 invalid2 absent"

note "T3.2 pre-fix demonstration (extracted implementation_base_sha script; spec-base seeds — A1)"
git -C "$WT" show "$IMPL_BASE:scripts/install.sh" > "$SCRATCH/install-prefix.sh"
DEMO=$SCRATCH/install-prefix.sh

fx=$(mkrun demo1-dryuninst-onlyours onlyours)
run_case demo1 "$fx" "$DEMO" --dry-run --uninstall
echo "-- demo1: exit=$RC outcome: $(outcome_line "$fx" demo1)"
check "D1 demo1: lane header present" $(hdr_ok demo1 && echo 1 || echo 0)
check "D1 demo1 (defect 1): dry-run REALLY deleted the file" $([ ! -e "$fx/.codex/hooks.json" ] && echo 1 || echo 0)

fx=$(mkrun demo2-uninst-mixedbase mixedbase); PRE_SHA=$(sha_of "$fx/.codex/hooks.json")
run_case demo2 "$fx" "$DEMO" --uninstall
echo "-- demo2: exit=$RC outcome: $(outcome_line "$fx" demo2)"
check "D3 demo2: lane header present" $(hdr_ok demo2 && echo 1 || echo 0)
check "D3 demo2 (defect 3): report claims ': removed 14 registrations'" $(grep -q ': removed 14 registrations' "$SCRATCH/demo2.out" && echo 1 || echo 0)
check "D3 demo2 (defect 3): file on disk UNCHANGED (removal not persisted)" $([ "$(sha_of "$fx/.codex/hooks.json")" = "$PRE_SHA" ] && echo 1 || echo 0)
check "D3 demo2 (defect 3): owned TQ command still present in file" $(grep -qF 'test-quality-reminder.py' "$fx/.codex/hooks.json" && echo 1 || echo 0)

fx=$(mkrun demo3-uninst-toplevel toplevel)
run_case demo3 "$fx" "$DEMO" --uninstall
echo "-- demo3: exit=$RC outcome: $(outcome_line "$fx" demo3)"
check "D2 demo3: lane header present" $(hdr_ok demo3 && echo 1 || echo 0)
check "D2 demo3 (defect 2): whole file deleted WITH foreign model key" $([ ! -e "$fx/.codex/hooks.json" ] && echo 1 || echo 0)

note "T3.3 post-fix matrix — dry --uninstall runs (whole-HOME identity)"
DRYSEEDS="onlyours prebak-only mixed prebak-mixed toplevel toplevel-falsey edge-event edge-preevent edge-junk edge-entryfields minus1 foreign empty1 empty2 invalid1 invalid2 absent"
for s in $DRYSEEDS; do
  lbl="dry-$s"; fx=$(mkrun "$lbl" "$s"); SNAP=$(snapshot "$fx")
  run_case "$lbl" "$fx" "$FIXED" --dry-run --uninstall
  echo "-- $lbl: exit=$RC outcome: $(outcome_line "$fx" "$lbl")"
  check "$lbl: exits 0" $([ "$RC" = 0 ] && echo 1 || echo 0)
  check "$lbl: lane header present" $(hdr_ok "$lbl" && echo 1 || echo 0)
  if [ "$s" = invalid1 ] || [ "$s" = invalid2 ]; then
    check "$lbl (S-007): skip line on stderr" $(grep -q 'skip     ~/.codex/hooks.json (registration failed)' "$SCRATCH/$lbl.err" && echo 1 || echo 0)
    check "$lbl (S-007): no stdout outcome line (count 0)" $([ "$(grep -cF "$fx/.codex/hooks.json" "$SCRATCH/$lbl.out")" = 0 ] && echo 1 || echo 0)
  else
    check "$lbl: exactly one path-scoped outcome line" $(one_outcome "$fx" "$lbl" && echo 1 || echo 0)
    check "$lbl: dry marker + nothing written on outcome line" $(outcome_line "$fx" "$lbl" | grep -qE '\[dry-run\].*\(nothing written\)' && echo 1 || echo 0)
    check "$lbl: no performed phrasing" $(no_performed "$lbl" "$fx" && echo 1 || echo 0)
  fi
  check "$lbl: whole-HOME snapshot identity (dry writes nothing)" $([ "$SNAP" = "$(snapshot "$fx")" ] && echo 1 || echo 0)
done
check "dry-onlyours (S-001): would-remove-the-file preview with 14" $(grep -qF 'would remove the file — 14 registrations, nothing else remains (nothing written)' "$SCRATCH/dry-onlyours.out" && echo 1 || echo 0)
SENT_SHA_ONLY=$(printf 'SENTINEL-BAKE-ONLY\n' | shasum -a 256 | cut -d' ' -f1)
check "dry-prebak-only (S-001): sentinel .bak untouched" $([ "$(sha_of "$(ls "$SCRATCH"/runs/dry-prebak-only.*/.codex/hooks.json.bak)")" = "$SENT_SHA_ONLY" ] && echo 1 || echo 0)
check "dry-mixed (S-002): would-rewrite preview with 16" $(grep -qF 'would remove 16 registrations, rewrite with foreign content preserved (backup:' "$SCRATCH/dry-mixed.out" && echo 1 || echo 0)
check "dry-toplevel (S-002): would-rewrite preview with 14" $(grep -qF 'would remove 14 registrations, rewrite with foreign content preserved' "$SCRATCH/dry-toplevel.out" && echo 1 || echo 0)
check "dry-toplevel-falsey (A2): would-rewrite preview with 14" $(grep -qF 'would remove 14 registrations, rewrite with foreign content preserved' "$SCRATCH/dry-toplevel-falsey.out" && echo 1 || echo 0)
check "dry-edge-event (A2): would-remove-the-file preview with 15 (command-based ownership)" $(grep -qF 'would remove the file — 15 registrations' "$SCRATCH/dry-edge-event.out" && echo 1 || echo 0)
check "dry-edge-preevent (A2): would-rewrite preview with 14 (pre-existing empty event survives)" $(grep -qF 'would remove 14 registrations, rewrite with foreign content preserved' "$SCRATCH/dry-edge-preevent.out" && echo 1 || echo 0)
check "dry-edge-junk (A2): would-rewrite preview with 14" $(grep -qF 'would remove 14 registrations, rewrite with foreign content preserved' "$SCRATCH/dry-edge-junk.out" && echo 1 || echo 0)
check "dry-minus1: would-rewrite preview with 13" $(grep -qF 'would remove 13 registrations, rewrite with foreign content preserved' "$SCRATCH/dry-minus1.out" && echo 1 || echo 0)
for s in foreign empty1 empty2 absent; do
  check "dry-$s (S-006): marked no-op line" $(grep -F ': nothing to remove (nothing written)' "$SCRATCH/dry-$s.out" | grep -qF '/.codex/hooks.json' && echo 1 || echo 0)
done

note "T3.3 post-fix matrix — real --uninstall runs"
for s in onlyours prebak-only; do
  lbl="real-$s"; fx=$(mkrun "$lbl" "$s")
  run_case "$lbl" "$fx" "$FIXED" --uninstall
  echo "-- $lbl: exit=$RC outcome: $(outcome_line "$fx" "$lbl")"
  check "$lbl: exits 0" $([ "$RC" = 0 ] && echo 1 || echo 0)
  check "$lbl (S-003): file removed" $([ ! -e "$fx/.codex/hooks.json" ] && echo 1 || echo 0)
  check "$lbl (S-003): 'removed ... (14 hook registrations)' line" $(grep -qE "^  removed  .*hooks\.json \(14 hook registrations\)$" "$SCRATCH/$lbl.out" && echo 1 || echo 0)
done
check "real-onlyours (S-003): no .bak created" $([ ! -e "$(ls -d "$SCRATCH"/runs/real-onlyours.*/.codex)/hooks.json.bak" ] && echo 1 || echo 0)
check "real-prebak-only (S-003): pre-existing sentinel .bak untouched" $([ "$(sha_of "$(ls "$SCRATCH"/runs/real-prebak-only.*/.codex/hooks.json.bak)")" = "$SENT_SHA_ONLY" ] && echo 1 || echo 0)

EXP_MIXED="{'hooks': {'PostToolUse': [{'matcher': 'Bash', 'hooks': [{'type': 'command', 'command': 'echo foreign-mixed'}, {'type': 'command', 'command': 'TQ_HOOK_RUNTIME=codex python3 \"\$HOME/.claude/hooks/test-quality-reminder.py\" extra-arg'}, {'type': 'command', 'command': ['echo']}]}, {'matcher': 'Foreign|Tool', 'hooks': [{'type': 'command', 'command': 'echo foreign-only'}]}]}}"
for s in mixed prebak-mixed; do
  lbl="real-$s"; fx=$(mkrun "$lbl" "$s"); HJ="$fx/.codex/hooks.json"; PRE=$(sha_of "$HJ")
  run_case "$lbl" "$fx" "$FIXED" --uninstall
  echo "-- $lbl: exit=$RC outcome: $(outcome_line "$fx" "$lbl")"
  check "$lbl: exits 0" $([ "$RC" = 0 ] && echo 1 || echo 0)
  check "$lbl (S-004): survivors equal hand-built expected doc (order-exact)" $(expect_json "$HJ" "$EXP_MIXED" && echo 1 || echo 0)
  check "$lbl (S-004): .bak byte-equal pre-run file" $([ "$(sha_of "$HJ.bak")" = "$PRE" ] && echo 1 || echo 0)
  check "$lbl (S-004): removal count 16 matches owned gone" $(grep -qF ': removed 16 registrations (backup:' "$SCRATCH/$lbl.out" && echo 1 || echo 0)
  check "$lbl (S-004): foreign-preserved wording" $(grep -qF '— foreign content preserved' "$SCRATCH/$lbl.out" && echo 1 || echo 0)
done
fx=$(ls -d "$SCRATCH"/runs/real-mixed.*); HJ="$fx/.codex/hooks.json"; PRE_F=$(sha_of "$HJ"); PRE_B=$(sha_of "$HJ.bak")
run_case idem-mixed "$fx" "$FIXED" --uninstall
echo "-- idem-mixed: exit=$RC outcome: $(outcome_line "$fx" idem-mixed)"
check "idem (T3.5): re-run uninstall = no-op" $(grep -qF ': nothing to remove' "$SCRATCH/idem-mixed.out" && echo 1 || echo 0)
check "idem (T3.5): file exists + unchanged" $([ -f "$HJ" ] && [ "$(sha_of "$HJ")" = "$PRE_F" ] && echo 1 || echo 0)
check "idem (T3.5): .bak exists + unchanged" $([ -f "$HJ.bak" ] && [ "$(sha_of "$HJ.bak")" = "$PRE_B" ] && echo 1 || echo 0)

fx=$(mkrun real-toplevel toplevel); HJ="$fx/.codex/hooks.json"; PRE=$(sha_of "$HJ")
run_case real-toplevel "$fx" "$FIXED" --uninstall
echo "-- real-toplevel: exit=$RC outcome: $(outcome_line "$fx" real-toplevel)"
check "real-toplevel (S-005): file = hand-built {'model': 'gpt-5.2-codex'} exactly" $(expect_json "$HJ" "{'model': 'gpt-5.2-codex'}" && echo 1 || echo 0)
check "real-toplevel (S-005): .bak byte-equal pre-run" $([ "$(sha_of "$HJ.bak")" = "$PRE" ] && echo 1 || echo 0)
fx=$(mkrun real-toplevel-falsey toplevel-falsey); HJ="$fx/.codex/hooks.json"; PRE=$(sha_of "$HJ")
run_case real-toplevel-falsey "$fx" "$FIXED" --uninstall
echo "-- real-toplevel-falsey: exit=$RC outcome: $(outcome_line "$fx" real-toplevel-falsey)"
check "real-toplevel-falsey (A2/S-005): file = {'model': None} (key presence, not truthiness)" $(expect_json "$HJ" "{'model': None}" && echo 1 || echo 0)
check "real-toplevel-falsey (A2/S-005): .bak byte-equal pre-run" $([ "$(sha_of "$HJ.bak")" = "$PRE" ] && echo 1 || echo 0)

fx=$(mkrun real-edge-event edge-event)
run_case real-edge-event "$fx" "$FIXED" --uninstall
echo "-- real-edge-event: exit=$RC outcome: $(outcome_line "$fx" real-edge-event)"
check "real-edge-event (A2): owned under foreign event counted (15) and file deleted" $([ ! -e "$fx/.codex/hooks.json" ] && grep -qE '\(15 hook registrations\)$' "$SCRATCH/real-edge-event.out" && echo 1 || echo 0)
fx=$(mkrun real-edge-preevent edge-preevent); HJ="$fx/.codex/hooks.json"; PRE=$(sha_of "$HJ")
run_case real-edge-preevent "$fx" "$FIXED" --uninstall
echo "-- real-edge-preevent: exit=$RC outcome: $(outcome_line "$fx" real-edge-preevent)"
check "real-edge-preevent (A2): rewrite NOT delete — survivors = {'hooks': {'Weird': []}}" $(expect_json "$HJ" "{'hooks': {'Weird': []}}" && echo 1 || echo 0)
check "real-edge-preevent (A2): .bak present, byte-equal" $([ "$(sha_of "$HJ.bak")" = "$PRE" ] && echo 1 || echo 0)
EXP_JUNK="{'hooks': {'PostToolUse': [{'matcher': 'Bash', 'hooks': ['junk-handler-string', {'type': 'command'}]}, 'raw-string-junk', {'matcher': 'ForeignEmpty', 'hooks': []}, {'matcher': 'NoHooksList'}]}}"
fx=$(mkrun real-edge-junk edge-junk); HJ="$fx/.codex/hooks.json"; PRE=$(sha_of "$HJ")
run_case real-edge-junk "$fx" "$FIXED" --uninstall
echo "-- real-edge-junk: exit=$RC outcome: $(outcome_line "$fx" real-edge-junk)"
check "real-edge-junk (A2): survivors equal hand-built junk-expected doc" $(expect_json "$HJ" "$EXP_JUNK" && echo 1 || echo 0)
check "real-edge-junk (A2): .bak byte-equal pre-run" $([ "$(sha_of "$HJ.bak")" = "$PRE" ] && echo 1 || echo 0)

fx=$(mkrun real-edge-entryfields edge-entryfields); HJ="$fx/.codex/hooks.json"; PRE=$(sha_of "$HJ")
run_case real-edge-entryfields "$fx" "$FIXED" --uninstall
echo "-- real-edge-entryfields: exit=$RC outcome: $(outcome_line "$fx" real-edge-entryfields)"
check "real-edge-entryfields (REVIEW-F1): rewrite NOT delete — foreign note survives on emptied entry" $(expect_json "$HJ" "{'hooks': {'Stop': [{'matcher': '*', 'hooks': [], 'note': 'operator annotation'}]}}" && echo 1 || echo 0)
check "real-edge-entryfields (REVIEW-F1): .bak byte-equal pre-run" $([ "$(sha_of "$HJ.bak")" = "$PRE" ] && echo 1 || echo 0)
check "real-edge-entryfields (REVIEW-F1): removed 14, foreign-preserved wording" $(grep -qF ': removed 14 registrations (backup:' "$SCRATCH/real-edge-entryfields.out" && echo 1 || echo 0)
check "dry-edge-entryfields (REVIEW-F1): would-rewrite preview with 14" $(grep -qF 'would remove 14 registrations, rewrite with foreign content preserved' "$SCRATCH/dry-edge-entryfields.out" && echo 1 || echo 0)

EXP_MINUS1="{'hooks': {'PostToolUse': [{'matcher': 'Bash', 'hooks': [{'type': 'command', 'command': 'echo foreign-mixed'}, {'type': 'command', 'command': 'TQ_HOOK_RUNTIME=codex python3 \"\$HOME/.claude/hooks/test-quality-reminder.py\" extra-arg'}]}, {'matcher': 'Foreign|Tool', 'hooks': [{'type': 'command', 'command': 'echo foreign-only'}]}], 'Stop': [{'matcher': '*', 'hooks': []}]}}"
fx=$(mkrun real-minus1 minus1); HJ="$fx/.codex/hooks.json"
run_case real-minus1 "$fx" "$FIXED" --uninstall
echo "-- real-minus1: exit=$RC outcome: $(outcome_line "$fx" real-minus1)"
check "real-minus1: survivors equal hand-built expected (13 removed)" $(expect_json "$HJ" "$EXP_MINUS1" && grep -qF ': removed 13 registrations (backup:' "$SCRATCH/real-minus1.out" && echo 1 || echo 0)

for s in foreign empty1 empty2 invalid1 invalid2 absent; do
  lbl="real-$s"; fx=$(mkrun "$lbl" "$s"); SNAP=$(snapshot "$fx/.codex")
  run_case "$lbl" "$fx" "$FIXED" --uninstall
  echo "-- $lbl: exit=$RC err: $(grep -hF '~/.codex/hooks.json' "$SCRATCH/$lbl.err" | head -1)out: $(grep -F ': nothing' "$SCRATCH/$lbl.out" | head -1)"
  check "$lbl: exits 0" $([ "$RC" = 0 ] && echo 1 || echo 0)
  check "$lbl (S-006): complete .codex tree unchanged" $([ "$SNAP" = "$(snapshot "$fx/.codex")" ] && echo 1 || echo 0)
  if [ "$s" = invalid1 ] || [ "$s" = invalid2 ]; then
    check "$lbl (S-007): skip line on stderr" $(grep -q 'skip     ~/.codex/hooks.json (registration failed)' "$SCRATCH/$lbl.err" && echo 1 || echo 0)
  else
    check "$lbl (S-006): 'nothing to remove' report, no dry marker" $(outcome_line "$fx" "$lbl" | grep -qF ': nothing to remove' && ! outcome_line "$fx" "$lbl" | grep -qF '[dry-run]' && echo 1 || echo 0)
  fi
done

note "T3.4 install regressions (S-008/S-009)"
fx=$(mkrun inst-minus1 minus1); HJ="$fx/.codex/hooks.json"; PRE=$(sha_of "$HJ")
run_case inst-minus1 "$fx" "$FIXED"
echo "-- inst-minus1: exit=$RC outcome: $(outcome_line "$fx" inst-minus1)"
check "inst-minus1 (S-008): exactly +1 re-added, reported with backup" $(grep -qE '\+1 hook registrations \(backup:.*hooks\.json\.bak\)' "$SCRATCH/inst-minus1.out" && echo 1 || echo 0)
check "inst-minus1 (S-008): .bak byte-equal pre-run file" $([ "$(sha_of "$HJ.bak")" = "$PRE" ] && echo 1 || echo 0)
python3 - "$HJ" <<'PYS2'
import json, sys
d = json.load(open(sys.argv[1]))
hs = [h for ev in d["hooks"].values() for e in ev for h in e["hooks"]]
cmds = [h.get("command") for h in hs]
owned = sum(isinstance(c, str) and '/.claude/hooks/' in c and not c.endswith('extra-arg') for c in cmds)
foreign = sum(c in ("echo foreign-mixed", "echo foreign-only") or (isinstance(c, str) and c.endswith("extra-arg")) for c in cmds)
sys.exit(0 if (owned == 14 and foreign == 3) else 1)
PYS2
check "inst-minus1 (S-008): 14 owned + 3 foreign present, no duplicates added" $([ $? = 0 ] && echo 1 || echo 0)
fx=$(mkrun dryinst-minus1 minus1); SNAP=$(snapshot "$fx")
run_case dryinst-minus1 "$fx" "$FIXED" --dry-run
echo "-- dryinst-minus1: exit=$RC outcome: $(outcome_line "$fx" dryinst-minus1)"
check "dryinst-minus1 (S-009): previews exactly +1 with nothing written" $(grep -qE '\+1 hook registrations \(nothing written\)' "$SCRATCH/dryinst-minus1.out" && echo 1 || echo 0)
check "dryinst-minus1 (S-009): whole-HOME identity" $([ "$SNAP" = "$(snapshot "$fx")" ] && echo 1 || echo 0)
fx=$(mkrun inst-mixedbase mixedbase); SNAPF=$(sha_of "$fx/.codex/hooks.json")
run_case inst-mixedbase "$fx" "$FIXED"
echo "-- inst-mixedbase: exit=$RC outcome: $(outcome_line "$fx" inst-mixedbase)"
check "inst-mixedbase (idempotence observation): already registered" $(grep -qF ': already registered' "$SCRATCH/inst-mixedbase.out" && echo 1 || echo 0)
check "inst-mixedbase (idempotence observation): no write, no .bak" $([ "$(sha_of "$fx/.codex/hooks.json")" = "$SNAPF" ] && [ ! -e "$fx/.codex/hooks.json.bak" ] && echo 1 || echo 0)

note "T3.6 closeout — containment re-checks"
REAL_SHA_T1=$( [ -f "$HOME/.codex/hooks.json" ] && sha_of "$HOME/.codex/hooks.json" || echo ABSENT )
check "containment: real ~/.codex/hooks.json sha unchanged" $([ "$REAL_SHA_T0" = "$REAL_SHA_T1" ] && echo 1 || echo 0)
echo "scratch removed by trap on exit"

note "SUMMARY"
echo "PASS=$PASS FAIL=$FAIL"
[ "$FAIL" = 0 ] && echo "HARNESS: GREEN" || echo "HARNESS: RED"
exit $([ "$FAIL" = 0 ] && echo 0 || echo 1)
```

**Final green run log (run5, post-guard — the locking evidence of record):**

```

===== T3.0 preconditions + containment baselines =====
python3: resolvable in wrapper env
real ~/.codex/hooks.json baseline sha: c3446bc1cf441eb9f7385835f85a5442aad0134c0d78263a02a445c55d172d95

===== T3.1 seeds =====
PASS: seed: flagless install exits 0
PASS: seed: lane header present
PASS: seed only-ours: exactly 14 owned handlers, spot-grep 3 known commands
seeds built: onlyours mixed mixedbase minus1 edge-event edge-preevent edge-junk toplevel toplevel-falsey prebak-only prebak-mixed foreign empty1 empty2 invalid1 invalid2 absent

===== T3.2 pre-fix demonstration (extracted implementation_base_sha script; spec-base seeds — A1) =====
-- demo1: exit=0 outcome:   removed  /private/tmp/rpw41.qyaPPG/runs/demo1-dryuninst-onlyours.2zFMSy/.codex/hooks.json (14 hook registrations)
PASS: D1 demo1: lane header present
PASS: D1 demo1 (defect 1): dry-run REALLY deleted the file
-- demo2: exit=0 outcome:   settings /private/tmp/rpw41.qyaPPG/runs/demo2-uninst-mixedbase.B5JuWj/.codex/hooks.json: removed 14 registrations
PASS: D3 demo2: lane header present
PASS: D3 demo2 (defect 3): report claims ': removed 14 registrations'
PASS: D3 demo2 (defect 3): file on disk UNCHANGED (removal not persisted)
PASS: D3 demo2 (defect 3): owned TQ command still present in file
-- demo3: exit=0 outcome:   removed  /private/tmp/rpw41.qyaPPG/runs/demo3-uninst-toplevel.Nc4K1U/.codex/hooks.json (14 hook registrations)
PASS: D2 demo3: lane header present
PASS: D2 demo3 (defect 2): whole file deleted WITH foreign model key

===== T3.3 post-fix matrix — dry --uninstall runs (whole-HOME identity) =====
-- dry-onlyours: exit=0 outcome:     [dry-run] /private/tmp/rpw41.qyaPPG/runs/dry-onlyours.RgFGZd/.codex/hooks.json: would remove the file — 14 registrations, nothing else remains (nothing written)
PASS: dry-onlyours: exits 0
PASS: dry-onlyours: lane header present
PASS: dry-onlyours: exactly one path-scoped outcome line
PASS: dry-onlyours: dry marker + nothing written on outcome line
PASS: dry-onlyours: no performed phrasing
PASS: dry-onlyours: whole-HOME snapshot identity (dry writes nothing)
-- dry-prebak-only: exit=0 outcome:     [dry-run] /private/tmp/rpw41.qyaPPG/runs/dry-prebak-only.EA9Tiy/.codex/hooks.json: would remove the file — 14 registrations, nothing else remains (nothing written)
PASS: dry-prebak-only: exits 0
PASS: dry-prebak-only: lane header present
PASS: dry-prebak-only: exactly one path-scoped outcome line
PASS: dry-prebak-only: dry marker + nothing written on outcome line
PASS: dry-prebak-only: no performed phrasing
PASS: dry-prebak-only: whole-HOME snapshot identity (dry writes nothing)
-- dry-mixed: exit=0 outcome:     [dry-run] /private/tmp/rpw41.qyaPPG/runs/dry-mixed.r7uZ9J/.codex/hooks.json: would remove 16 registrations, rewrite with foreign content preserved (backup: /private/tmp/rpw41.qyaPPG/runs/dry-mixed.r7uZ9J/.codex/hooks.json.bak) (nothing written)
PASS: dry-mixed: exits 0
PASS: dry-mixed: lane header present
PASS: dry-mixed: exactly one path-scoped outcome line
PASS: dry-mixed: dry marker + nothing written on outcome line
PASS: dry-mixed: no performed phrasing
PASS: dry-mixed: whole-HOME snapshot identity (dry writes nothing)
-- dry-prebak-mixed: exit=0 outcome:     [dry-run] /private/tmp/rpw41.qyaPPG/runs/dry-prebak-mixed.2D5nxY/.codex/hooks.json: would remove 16 registrations, rewrite with foreign content preserved (backup: /private/tmp/rpw41.qyaPPG/runs/dry-prebak-mixed.2D5nxY/.codex/hooks.json.bak) (nothing written)
PASS: dry-prebak-mixed: exits 0
PASS: dry-prebak-mixed: lane header present
PASS: dry-prebak-mixed: exactly one path-scoped outcome line
PASS: dry-prebak-mixed: dry marker + nothing written on outcome line
PASS: dry-prebak-mixed: no performed phrasing
PASS: dry-prebak-mixed: whole-HOME snapshot identity (dry writes nothing)
-- dry-toplevel: exit=0 outcome:     [dry-run] /private/tmp/rpw41.qyaPPG/runs/dry-toplevel.8UGZgI/.codex/hooks.json: would remove 14 registrations, rewrite with foreign content preserved (backup: /private/tmp/rpw41.qyaPPG/runs/dry-toplevel.8UGZgI/.codex/hooks.json.bak) (nothing written)
PASS: dry-toplevel: exits 0
PASS: dry-toplevel: lane header present
PASS: dry-toplevel: exactly one path-scoped outcome line
PASS: dry-toplevel: dry marker + nothing written on outcome line
PASS: dry-toplevel: no performed phrasing
PASS: dry-toplevel: whole-HOME snapshot identity (dry writes nothing)
-- dry-toplevel-falsey: exit=0 outcome:     [dry-run] /private/tmp/rpw41.qyaPPG/runs/dry-toplevel-falsey.qRKW14/.codex/hooks.json: would remove 14 registrations, rewrite with foreign content preserved (backup: /private/tmp/rpw41.qyaPPG/runs/dry-toplevel-falsey.qRKW14/.codex/hooks.json.bak) (nothing written)
PASS: dry-toplevel-falsey: exits 0
PASS: dry-toplevel-falsey: lane header present
PASS: dry-toplevel-falsey: exactly one path-scoped outcome line
PASS: dry-toplevel-falsey: dry marker + nothing written on outcome line
PASS: dry-toplevel-falsey: no performed phrasing
PASS: dry-toplevel-falsey: whole-HOME snapshot identity (dry writes nothing)
-- dry-edge-event: exit=0 outcome:     [dry-run] /private/tmp/rpw41.qyaPPG/runs/dry-edge-event.THd7pA/.codex/hooks.json: would remove the file — 15 registrations, nothing else remains (nothing written)
PASS: dry-edge-event: exits 0
PASS: dry-edge-event: lane header present
PASS: dry-edge-event: exactly one path-scoped outcome line
PASS: dry-edge-event: dry marker + nothing written on outcome line
PASS: dry-edge-event: no performed phrasing
PASS: dry-edge-event: whole-HOME snapshot identity (dry writes nothing)
-- dry-edge-preevent: exit=0 outcome:     [dry-run] /private/tmp/rpw41.qyaPPG/runs/dry-edge-preevent.uTFaVX/.codex/hooks.json: would remove 14 registrations, rewrite with foreign content preserved (backup: /private/tmp/rpw41.qyaPPG/runs/dry-edge-preevent.uTFaVX/.codex/hooks.json.bak) (nothing written)
PASS: dry-edge-preevent: exits 0
PASS: dry-edge-preevent: lane header present
PASS: dry-edge-preevent: exactly one path-scoped outcome line
PASS: dry-edge-preevent: dry marker + nothing written on outcome line
PASS: dry-edge-preevent: no performed phrasing
PASS: dry-edge-preevent: whole-HOME snapshot identity (dry writes nothing)
-- dry-edge-junk: exit=0 outcome:     [dry-run] /private/tmp/rpw41.qyaPPG/runs/dry-edge-junk.d5GyHS/.codex/hooks.json: would remove 14 registrations, rewrite with foreign content preserved (backup: /private/tmp/rpw41.qyaPPG/runs/dry-edge-junk.d5GyHS/.codex/hooks.json.bak) (nothing written)
PASS: dry-edge-junk: exits 0
PASS: dry-edge-junk: lane header present
PASS: dry-edge-junk: exactly one path-scoped outcome line
PASS: dry-edge-junk: dry marker + nothing written on outcome line
PASS: dry-edge-junk: no performed phrasing
PASS: dry-edge-junk: whole-HOME snapshot identity (dry writes nothing)
-- dry-edge-entryfields: exit=0 outcome:     [dry-run] /private/tmp/rpw41.qyaPPG/runs/dry-edge-entryfields.6OGZvp/.codex/hooks.json: would remove 14 registrations, rewrite with foreign content preserved (backup: /private/tmp/rpw41.qyaPPG/runs/dry-edge-entryfields.6OGZvp/.codex/hooks.json.bak) (nothing written)
PASS: dry-edge-entryfields: exits 0
PASS: dry-edge-entryfields: lane header present
PASS: dry-edge-entryfields: exactly one path-scoped outcome line
PASS: dry-edge-entryfields: dry marker + nothing written on outcome line
PASS: dry-edge-entryfields: no performed phrasing
PASS: dry-edge-entryfields: whole-HOME snapshot identity (dry writes nothing)
-- dry-minus1: exit=0 outcome:     [dry-run] /private/tmp/rpw41.qyaPPG/runs/dry-minus1.zJE1BA/.codex/hooks.json: would remove 13 registrations, rewrite with foreign content preserved (backup: /private/tmp/rpw41.qyaPPG/runs/dry-minus1.zJE1BA/.codex/hooks.json.bak) (nothing written)
PASS: dry-minus1: exits 0
PASS: dry-minus1: lane header present
PASS: dry-minus1: exactly one path-scoped outcome line
PASS: dry-minus1: dry marker + nothing written on outcome line
PASS: dry-minus1: no performed phrasing
PASS: dry-minus1: whole-HOME snapshot identity (dry writes nothing)
-- dry-foreign: exit=0 outcome:     [dry-run] /private/tmp/rpw41.qyaPPG/runs/dry-foreign.MXXNQr/.codex/hooks.json: nothing to remove (nothing written)
PASS: dry-foreign: exits 0
PASS: dry-foreign: lane header present
PASS: dry-foreign: exactly one path-scoped outcome line
PASS: dry-foreign: dry marker + nothing written on outcome line
PASS: dry-foreign: no performed phrasing
PASS: dry-foreign: whole-HOME snapshot identity (dry writes nothing)
-- dry-empty1: exit=0 outcome:     [dry-run] /private/tmp/rpw41.qyaPPG/runs/dry-empty1.FiM89J/.codex/hooks.json: nothing to remove (nothing written)
PASS: dry-empty1: exits 0
PASS: dry-empty1: lane header present
PASS: dry-empty1: exactly one path-scoped outcome line
PASS: dry-empty1: dry marker + nothing written on outcome line
PASS: dry-empty1: no performed phrasing
PASS: dry-empty1: whole-HOME snapshot identity (dry writes nothing)
-- dry-empty2: exit=0 outcome:     [dry-run] /private/tmp/rpw41.qyaPPG/runs/dry-empty2.gYXByQ/.codex/hooks.json: nothing to remove (nothing written)
PASS: dry-empty2: exits 0
PASS: dry-empty2: lane header present
PASS: dry-empty2: exactly one path-scoped outcome line
PASS: dry-empty2: dry marker + nothing written on outcome line
PASS: dry-empty2: no performed phrasing
PASS: dry-empty2: whole-HOME snapshot identity (dry writes nothing)
-- dry-invalid1: exit=0 outcome: 
PASS: dry-invalid1: exits 0
PASS: dry-invalid1: lane header present
PASS: dry-invalid1 (S-007): skip line on stderr
PASS: dry-invalid1 (S-007): no stdout outcome line (count 0)
PASS: dry-invalid1: whole-HOME snapshot identity (dry writes nothing)
-- dry-invalid2: exit=0 outcome: 
PASS: dry-invalid2: exits 0
PASS: dry-invalid2: lane header present
PASS: dry-invalid2 (S-007): skip line on stderr
PASS: dry-invalid2 (S-007): no stdout outcome line (count 0)
PASS: dry-invalid2: whole-HOME snapshot identity (dry writes nothing)
-- dry-absent: exit=0 outcome:     [dry-run] /private/tmp/rpw41.qyaPPG/runs/dry-absent.98mE0o/.codex/hooks.json: nothing to remove (nothing written)
PASS: dry-absent: exits 0
PASS: dry-absent: lane header present
PASS: dry-absent: exactly one path-scoped outcome line
PASS: dry-absent: dry marker + nothing written on outcome line
PASS: dry-absent: no performed phrasing
PASS: dry-absent: whole-HOME snapshot identity (dry writes nothing)
PASS: dry-onlyours (S-001): would-remove-the-file preview with 14
PASS: dry-prebak-only (S-001): sentinel .bak untouched
PASS: dry-mixed (S-002): would-rewrite preview with 16
PASS: dry-toplevel (S-002): would-rewrite preview with 14
PASS: dry-toplevel-falsey (A2): would-rewrite preview with 14
PASS: dry-edge-event (A2): would-remove-the-file preview with 15 (command-based ownership)
PASS: dry-edge-preevent (A2): would-rewrite preview with 14 (pre-existing empty event survives)
PASS: dry-edge-junk (A2): would-rewrite preview with 14
PASS: dry-minus1: would-rewrite preview with 13
PASS: dry-foreign (S-006): marked no-op line
PASS: dry-empty1 (S-006): marked no-op line
PASS: dry-empty2 (S-006): marked no-op line
PASS: dry-absent (S-006): marked no-op line

===== T3.3 post-fix matrix — real --uninstall runs =====
-- real-onlyours: exit=0 outcome:   removed  /private/tmp/rpw41.qyaPPG/runs/real-onlyours.EJQQli/.codex/hooks.json (14 hook registrations)
PASS: real-onlyours: exits 0
PASS: real-onlyours (S-003): file removed
PASS: real-onlyours (S-003): 'removed ... (14 hook registrations)' line
-- real-prebak-only: exit=0 outcome:   removed  /private/tmp/rpw41.qyaPPG/runs/real-prebak-only.dcxDlW/.codex/hooks.json (14 hook registrations)
PASS: real-prebak-only: exits 0
PASS: real-prebak-only (S-003): file removed
PASS: real-prebak-only (S-003): 'removed ... (14 hook registrations)' line
PASS: real-onlyours (S-003): no .bak created
PASS: real-prebak-only (S-003): pre-existing sentinel .bak untouched
-- real-mixed: exit=0 outcome:   settings /private/tmp/rpw41.qyaPPG/runs/real-mixed.7EK33K/.codex/hooks.json: removed 16 registrations (backup: /private/tmp/rpw41.qyaPPG/runs/real-mixed.7EK33K/.codex/hooks.json.bak) — foreign content preserved
PASS: real-mixed: exits 0
PASS: real-mixed (S-004): survivors equal hand-built expected doc (order-exact)
PASS: real-mixed (S-004): .bak byte-equal pre-run file
PASS: real-mixed (S-004): removal count 16 matches owned gone
PASS: real-mixed (S-004): foreign-preserved wording
-- real-prebak-mixed: exit=0 outcome:   settings /private/tmp/rpw41.qyaPPG/runs/real-prebak-mixed.yMtYCv/.codex/hooks.json: removed 16 registrations (backup: /private/tmp/rpw41.qyaPPG/runs/real-prebak-mixed.yMtYCv/.codex/hooks.json.bak) — foreign content preserved
PASS: real-prebak-mixed: exits 0
PASS: real-prebak-mixed (S-004): survivors equal hand-built expected doc (order-exact)
PASS: real-prebak-mixed (S-004): .bak byte-equal pre-run file
PASS: real-prebak-mixed (S-004): removal count 16 matches owned gone
PASS: real-prebak-mixed (S-004): foreign-preserved wording
-- idem-mixed: exit=0 outcome:   settings /private/tmp/rpw41.qyaPPG/runs/real-mixed.7EK33K/.codex/hooks.json: nothing to remove
PASS: idem (T3.5): re-run uninstall = no-op
PASS: idem (T3.5): file exists + unchanged
PASS: idem (T3.5): .bak exists + unchanged
-- real-toplevel: exit=0 outcome:   settings /private/tmp/rpw41.qyaPPG/runs/real-toplevel.edisWG/.codex/hooks.json: removed 14 registrations (backup: /private/tmp/rpw41.qyaPPG/runs/real-toplevel.edisWG/.codex/hooks.json.bak) — foreign content preserved
PASS: real-toplevel (S-005): file = hand-built {'model': 'gpt-5.2-codex'} exactly
PASS: real-toplevel (S-005): .bak byte-equal pre-run
-- real-toplevel-falsey: exit=0 outcome:   settings /private/tmp/rpw41.qyaPPG/runs/real-toplevel-falsey.nCeTM7/.codex/hooks.json: removed 14 registrations (backup: /private/tmp/rpw41.qyaPPG/runs/real-toplevel-falsey.nCeTM7/.codex/hooks.json.bak) — foreign content preserved
PASS: real-toplevel-falsey (A2/S-005): file = {'model': None} (key presence, not truthiness)
PASS: real-toplevel-falsey (A2/S-005): .bak byte-equal pre-run
-- real-edge-event: exit=0 outcome:   removed  /private/tmp/rpw41.qyaPPG/runs/real-edge-event.qD15Af/.codex/hooks.json (15 hook registrations)
PASS: real-edge-event (A2): owned under foreign event counted (15) and file deleted
-- real-edge-preevent: exit=0 outcome:   settings /private/tmp/rpw41.qyaPPG/runs/real-edge-preevent.7bTaWk/.codex/hooks.json: removed 14 registrations (backup: /private/tmp/rpw41.qyaPPG/runs/real-edge-preevent.7bTaWk/.codex/hooks.json.bak) — foreign content preserved
PASS: real-edge-preevent (A2): rewrite NOT delete — survivors = {'hooks': {'Weird': []}}
PASS: real-edge-preevent (A2): .bak present, byte-equal
-- real-edge-junk: exit=0 outcome:   settings /private/tmp/rpw41.qyaPPG/runs/real-edge-junk.3ilTKJ/.codex/hooks.json: removed 14 registrations (backup: /private/tmp/rpw41.qyaPPG/runs/real-edge-junk.3ilTKJ/.codex/hooks.json.bak) — foreign content preserved
PASS: real-edge-junk (A2): survivors equal hand-built junk-expected doc
PASS: real-edge-junk (A2): .bak byte-equal pre-run
-- real-edge-entryfields: exit=0 outcome:   settings /private/tmp/rpw41.qyaPPG/runs/real-edge-entryfields.cUcyml/.codex/hooks.json: removed 14 registrations (backup: /private/tmp/rpw41.qyaPPG/runs/real-edge-entryfields.cUcyml/.codex/hooks.json.bak) — foreign content preserved
PASS: real-edge-entryfields (REVIEW-F1): rewrite NOT delete — foreign note survives on emptied entry
PASS: real-edge-entryfields (REVIEW-F1): .bak byte-equal pre-run
PASS: real-edge-entryfields (REVIEW-F1): removed 14, foreign-preserved wording
PASS: dry-edge-entryfields (REVIEW-F1): would-rewrite preview with 14
-- real-minus1: exit=0 outcome:   settings /private/tmp/rpw41.qyaPPG/runs/real-minus1.62D6vc/.codex/hooks.json: removed 13 registrations (backup: /private/tmp/rpw41.qyaPPG/runs/real-minus1.62D6vc/.codex/hooks.json.bak) — foreign content preserved
PASS: real-minus1: survivors equal hand-built expected (13 removed)
-- real-foreign: exit=0 err: out:   settings /private/tmp/rpw41.qyaPPG/runs/real-foreign.dxjS6i/.config/opencode/opencode.jsonc: nothing to remove
PASS: real-foreign: exits 0
PASS: real-foreign (S-006): complete .codex tree unchanged
PASS: real-foreign (S-006): 'nothing to remove' report, no dry marker
-- real-empty1: exit=0 err: out:   settings /private/tmp/rpw41.qyaPPG/runs/real-empty1.Qb7gE7/.config/opencode/opencode.jsonc: nothing to remove
PASS: real-empty1: exits 0
PASS: real-empty1 (S-006): complete .codex tree unchanged
PASS: real-empty1 (S-006): 'nothing to remove' report, no dry marker
-- real-empty2: exit=0 err: out:   settings /private/tmp/rpw41.qyaPPG/runs/real-empty2.sue7Cn/.config/opencode/opencode.jsonc: nothing to remove
PASS: real-empty2: exits 0
PASS: real-empty2 (S-006): complete .codex tree unchanged
PASS: real-empty2 (S-006): 'nothing to remove' report, no dry marker
-- real-invalid1: exit=0 err:   skip     ~/.codex/hooks.json (registration failed)out:   settings /private/tmp/rpw41.qyaPPG/runs/real-invalid1.zkmEbc/.config/opencode/opencode.jsonc: nothing to remove
PASS: real-invalid1: exits 0
PASS: real-invalid1 (S-006): complete .codex tree unchanged
PASS: real-invalid1 (S-007): skip line on stderr
-- real-invalid2: exit=0 err:   skip     ~/.codex/hooks.json (registration failed)out:   settings /private/tmp/rpw41.qyaPPG/runs/real-invalid2.iGfmcC/.config/opencode/opencode.jsonc: nothing to remove
PASS: real-invalid2: exits 0
PASS: real-invalid2 (S-006): complete .codex tree unchanged
PASS: real-invalid2 (S-007): skip line on stderr
-- real-absent: exit=0 err: out:   settings /private/tmp/rpw41.qyaPPG/runs/real-absent.iqBTeX/.config/opencode/opencode.jsonc: nothing to remove
PASS: real-absent: exits 0
PASS: real-absent (S-006): complete .codex tree unchanged
PASS: real-absent (S-006): 'nothing to remove' report, no dry marker

===== T3.4 install regressions (S-008/S-009) =====
-- inst-minus1: exit=0 outcome:   settings /private/tmp/rpw41.qyaPPG/runs/inst-minus1.OrxWCJ/.codex/hooks.json: +1 hook registrations (backup: /private/tmp/rpw41.qyaPPG/runs/inst-minus1.OrxWCJ/.codex/hooks.json.bak) — review/trust once via /hooks
PASS: inst-minus1 (S-008): exactly +1 re-added, reported with backup
PASS: inst-minus1 (S-008): .bak byte-equal pre-run file
PASS: inst-minus1 (S-008): 14 owned + 3 foreign present, no duplicates added
-- dryinst-minus1: exit=0 outcome:     [dry-run] /private/tmp/rpw41.qyaPPG/runs/dryinst-minus1.J8z64C/.codex/hooks.json: +1 hook registrations (nothing written)
PASS: dryinst-minus1 (S-009): previews exactly +1 with nothing written
PASS: dryinst-minus1 (S-009): whole-HOME identity
-- inst-mixedbase: exit=0 outcome:   settings /private/tmp/rpw41.qyaPPG/runs/inst-mixedbase.pobIdT/.codex/hooks.json: already registered
PASS: inst-mixedbase (idempotence observation): already registered
PASS: inst-mixedbase (idempotence observation): no write, no .bak

===== T3.6 closeout — containment re-checks =====
PASS: containment: real ~/.codex/hooks.json sha unchanged
scratch removed by trap on exit

===== SUMMARY =====
PASS=185 FAIL=0
HARNESS: GREEN
```

**run4 red evidence (finding demonstration, pre-guard):**
```
FAIL: real-edge-entryfields (REVIEW-F1): rewrite NOT delete — foreign note survives on emptied entry
FAIL: real-edge-entryfields (REVIEW-F1): .bak byte-equal pre-run
FAIL: real-edge-entryfields (REVIEW-F1): removed 14, foreign-preserved wording
FAIL: dry-edge-entryfields (REVIEW-F1): would-rewrite preview with 14
(PASS=181 FAIL=4 — all other assertions green)```

## Phase 6 — final review and closeout

### Final full-diff review (3-lane oracle group — ordinary verdict 2 of 2; ceiling reached)

All 3 lanes completed. Verdicts: sol-high "request changes" (1 P0), opus "approve with fixes" (1 P2), astra "no findings". Reconciliation:

| Claim | Disposition |
|---|---|
| `.bak`-as-directory redirects `copy2` into itself, overwriting `hooks.json.bak/hooks.json` (sol-high P0) | **rejected — 3rd re-raise of the backup-destination staging family** (symlink → hardlink → directory). Classified at PLANNING time by the oracle itself (plan Non-goals: ".bak-destination pre-checks" rejected as beyond spec; house parity — the untouched install branch :344 and register_claude_settings use the identical copy2); spec Constraints freeze house-pattern writes. Zero failed fix attempts (disposition was scope rejection, ratified three times); astra this round explicitly endorsed the rejection. Factual behavior recorded in the hand-off list. |
| "exactly ours" doc wording overclaims command-string ownership (opus P2) | **rejected** — the phrase is the spec's own canonical promise (spec Problem quotes it as the contract the code diverged from; Constraints: "differences in matcher, statusMessage, or timeout do not make an owned entry foreign"). Code, comment, and spec agree. |
| Lanes could not read the real diff/logs/matrix (attestation-only limitation); prescribed mechanical preconditions | **accepted and performed**: name-status + hunk-scope verification (below), final harness re-run at exact HEAD (GREEN 185/0), conformance matrix audited-set check (unreconciled: []). |

### Mechanical closeout evidence

- `git diff --no-renames --name-status 9d12f5c..HEAD`: M .agents/hooks/README.md, A docs/progress/dryrun-uninstall-safety-loop.md, M docs/spec/README.md, A docs/spec/dryrun-uninstall-safety.conformance.md, M docs/spec/dryrun-uninstall-safety.md, M scripts/install.sh — nothing else.
- install.sh hunks: exactly two — `@@ -257,7 +257,10` (doc comment) and `@@ -303,23 +306,51` (the uninst block). Scope confinement proven.
- Final harness at HEAD (post-T4): **PASS=185 FAIL=0, harness exit 0** (log: run-final).
- `bash -n scripts/install.sh`: clean before T2, after T2, after guard, after T4 (four gates).

### Documentation drift audit (document skill, code mode, change-driven, dry-run — no apply needed)

- **Affected docs reconciled in-change (T4, re-verified against final code):** `.agents/hooks/README.md` Automatic paragraph (exception clause retired; new claims match the code: dry honored every lane, owned-only removal, foreign entries + pre-existing empty containers + top-level config preserved, byte-exact backup beside the rewrite, delete only when nothing else remains); `scripts/install.sh` doc comment (same contract).
- **Claims scanned corpus-wide (uninstall/dry-run/codex-hooks surface: README.md, AGENTS.md, .agents/*/README.md, .agents/rules|workflows|skills, docs/README.md):** all remaining claims concern untouched lanes (symlinks, marker files, style guide, claude settings, opencode jsonc, ci-push-gate's own --dry-run) or the generic installer rows — no drift, no proposed edits.
- **Contract docs:** this issue's spec/plan quote the pre-fix defect as problem statements (blob-pinned contract text, by design); #37's records are frozen dated evidence. No contract conflicts with the final code.
- **Index:** docs/spec/README.md row updated in T5 (draft→active, #37 `7feb1a3` convention verified per A6). Progress/matrix follow #37 precedent (not indexed).
- **Unsupported claims:** none. **Volatile counts:** none in living docs (counts in the progress doc are frozen dated evidence). **Mission-echo / intent-lag:** no anchor candidates in scope; no new capability surface (no new flags per spec Non-Goals) → none.

### user_testing

n/a per brief (no UI — script + docs change only).

### Oracle budget accounting (final)

- readiness key: 1 substantive verdict (3-lane group) — consumed; transport history recorded (ask_oracle ×2 refused, context_builder ×1 dropped, oracle_send bound+sent).
- ordinary lineage (orchestrated ceiling 2): task review (1) + final review (2) — ceiling reached.
- classification: 0 consumed — the one triple-observed family (backup-destination staging) carries a planning-time oracle classification (beyond spec, plan Non-goals) cited at every disposition.

### Final state

- lifecycle state: **completed** (epoch e1); pipeline phase: **closeout — merge_ready**
- implementation commits: 311a0d6 → 0cad332 → 98adf2b → 948a97f → 641386a → (this final progress commit); final range **9d12f5c..HEAD**
- conformance matrix: `docs/spec/dryrun-uninstall-safety.conformance.md` (unreconciled: [])
- spec status: draft→active + index row (repo convention)
- Backlog-owned from here: publication, push, PR, landing, issue #41 status/close, replacement, cleanup. Never attempted here.
- Resume note: if re-entry is needed, HEAD on backlog/41-dryrun-uninstall-safety is merge_ready; the harness at the verbatim record re-runs green against this HEAD; the only outstanding items are Backlog-layer landing actions.
