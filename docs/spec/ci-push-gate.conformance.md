# Spec Conformance — CI Push Gate Hook

- **Spec:** `docs/spec/ci-push-gate.md` (CI Push Gate Hook)
- **Implementation:** `.agents/hooks/ci-push-gate.py` (+ `ci-push-gate.test.mjs`)
- **Audited:** 2026-12-19 (v2 — post oracle review; the v1 matrix overstated G1/G3/G5/G6 and is superseded)
- **Method:** each Goal + scenario + Proposed Surface element mapped to its realization in the script/test; evidence = function / test name.

## Matrix

| Item | Status | Evidence |
|---|---|---|
| G1 push-class acts in executable position only | Conformed | `classify()`/`scrub()` in `main()`; tests "non-push commands and quoted prose…", "gh workflow run is gated…" |
| G2 command-target fidelity (-C retargets; refspec/-R/--ref fail open) | Conformed | `resolve_target()`; tests "gh workflow run is gated; -C, refspec, and -R ambiguity fails open" |
| G3 skip CI-less repos before network | Conformed | workflows check in `git_repo_for()`; test "repo without .github/workflows…" |
| G4 one-shot deny on red remote head with evidence | Conformed | `gate()` deny path + reason; test "red remote head is denied once…" |
| G4b retry attests, new session re-arms | Conformed | `ci-push-gate-<sha1(session\|repo\|red_sha)>` marker, O_EXCL; test "retry in the same session attests…" |
| G4c missing session fails open (no hard block) | Conformed | `if not session: return 0` in `gate()`; test "no session identity fails open…" |
| G5 resolved-red pending surfaced behind a newer head | Conformed | `terminal` map + `red_pendings` in `gate()`; test "a pending that failed while the remote head moved ON is still surfaced" |
| G6 verdict rules (failure-first; newest-per-workflow; expired invalidated) | Conformed | `verdict_for()` ordering; `missing`-key pop in `apply_resolution()`; tests "a completed failure decides…", "a green re-run supersedes…", "an expired red verdict is invalidated…" |
| G7 pendings: branch-scoped resolution, terminal consumption, expiry | Conformed | `apply_resolution()` mutate; tests "pendings on another branch…", "a resolved-green pending is consumed…", "stale pendings… dropped" |
| G8 one gh call per push attempt, TTL cache | Conformed | `missing` set + `CACHE_TTL` in `resolve_and_fetch()`; test "green verdict is cached…" |
| G9 fail open on every error | Conformed | try/except in `main()`, None paths; tests "gh unavailable…", "malformed stdin…", "detached HEAD…" |
| G10 repo-declared preflight denies first broken outgoing push | Conformed | `preflight_config()`/`preflight_check()` called from `gate()`'s green path (push kind only); tests "repo-declared preflight denies…", "passing preflight, no outgoing commits…" |
| Scenario: push onto red denied once (S-001) | Conformed | `gate()` + marker |
| Scenario: green/in-progress/unknown silent (S-002) | Conformed | `verdict_for()` verdicts |
| Scenario: failure while sibling runs (S-003) | Conformed | completed-failure-first ordering |
| Scenario: red recorded push behind green head (S-004) | Conformed | `red_pendings` surfacing |
| Scenario: command-target fidelity (S-005) | Conformed | `resolve_target()` branches |
| Scenario: recorded pushes resolve on their branch, expire (S-006) | Conformed | branch-scoped `n` bump + age prune |
| Scenario: CI-less repo skipped before network (S-007) | Conformed | workflows check in `git_repo_for()`; test "repo without .github/workflows…" |
| Scenario: green re-run supersedes old failure (S-008) | Conformed | newest-per-workflow dedupe in `verdict_for()`; test "a green re-run supersedes…" |
| Scenario: inconclusive refresh invalidates expired verdict (S-009) | Conformed | `missing`-key pop in `apply_resolution()`; test "an expired red verdict is invalidated…" |
| Scenario: TTL answers re-checks without a second call (S-010) | Conformed | `missing` set + `CACHE_TTL`; test "green verdict is cached…" |
| Scenario: fail-open family (S-012) | Conformed | exceptions → exit 0 |
| Scenario: repo-declared preflight (S-011) | Conformed | `preflight_check()` deny-once + tail; skip conditions tested |
| Surface: argv mode (gate/record) | Conformed | `main()` argv[1] default "gate"; record only for `kind == "push"` |
| Surface: payload (command, cwd, session_id) | Conformed | `tool_input.command`, `payload.cwd`, `session_id` |
| Surface: output (deny JSON / nothing) | Conformed | `deny()` shape mirrors chrome-gate; else no output |

## Coverage proof

- **audited:** Goals 1–10 (incl. G4b/G4c); all 12 scenarios (S-001–S-012); Proposed Surface (argv, payload, output, .ci-gate.json)
- **unreconciled:** []

## Notes

The deny-once/retry-attests asymmetry is deliberate (spec Non-Goals): a fix push lands on the same red remote head, so a hard gate would deadlock recovery. The v2 changes answer a three-lane oracle review: sessionless fail-open, command-target fidelity, resolved-red pending surfacing, failure-first verdicts, expired-verdict invalidation, branch-scoped pending tries, flock-serialized state, ls-remote-authoritative head, newest-run-per-workflow, raw-URL origin parsing (`remote get-url` applies insteadOf rewrites — caught by the test fixture). Cross-file deploy gating (`workflow_run` + validated-sha pinning) is repo config, out of this hook's scope; indy's deploy.yml is the reference application.
