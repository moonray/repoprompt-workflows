# Spec Conformance — CI Push Gate Hook

- **Spec:** `docs/spec/ci-push-gate.md` (CI Push Gate Hook)
- **Implementation:** `.agents/hooks/ci-push-gate.py` (+ `ci-push-gate.test.mjs`)
- **Audited:** 2026-12-19
- **Method:** each Goal + scenario + Proposed Surface element mapped to its realization in the script/test; evidence = function / test name.

## Matrix

| Item | Status | Evidence |
|---|---|---|
| G1 detect push-class acts only | Conformed | `GIT_PUSH_RE` / `DEPLOY_RE` in `main()`; tests "non-push commands…", "gh workflow run and flagged git forms…" |
| G2 skip CI-less repos before network | Conformed | workflows-dir check in `repo_context()`; test "repo without .github/workflows…" |
| G3 one-shot deny on red remote head with evidence | Conformed | `gate()` deny path + reason string; test "red remote head is denied once…" |
| G3b retry attests, new session re-arms | Conformed | `ci-push-gate-<sha1(session\|repo\|sha)>` marker, O_EXCL; test "retry in the same session attests…" |
| G4 green/pending/unknown pass silently | Conformed | `verdict_for()` verdicts; tests "green remote head…", detached/unknown via missing runs |
| G5 record + resolve pendings | Conformed | `record()` append; `resolve_and_fetch()` consume; tests "record mode appends…", "recorded pending resolves red…", "resolved-green pending…" |
| G5b pending expiry | Conformed | `PENDING_MAX_AGE`/`PENDING_MAX_TRIES` prune; test "stale pendings… dropped" |
| G6 one gh call per push attempt, TTL cache | Conformed | `missing` set + `CACHE_TTL` in `resolve_and_fetch()`; test "green verdict is cached…" |
| G7 fail open on every error | Conformed | try/except in `main()`, `repo_context()` None paths; tests "gh unavailable…", "malformed stdin…", "detached HEAD…" |
| Scenario: push onto red denied once | Conformed | `gate()` + marker; e2e via tests above |
| Scenario: record→resolve loop | Conformed | `record()` → `resolve_and_fetch()` |
| Scenario: expiry | Conformed | prune branch |
| Scenario: zero-cost skips | Conformed | regex short-circuit in `main()`; workflows check before gh |
| Scenario: fail-open family | Conformed | exceptions → exit 0 |
| Surface: argv mode (gate/record) | Conformed | `main()` argv[1] default "gate" |
| Surface: payload (command, cwd, session_id) | Conformed | `tool_input.command`, `payload.cwd`, `session_id` |
| Surface: output (deny JSON / nothing) | Conformed | `deny()` shape mirrors chrome-gate; else no output |

## Coverage proof

- **audited:** Goals 1–7 (incl. G3b, G5b); all 7 scenarios; Proposed Surface (argv, payload, output)
- **unreconciled:** []

## Notes

The deny-once/retry-attests asymmetry is deliberate (spec Non-Goals): a fix push lands on the same red remote head, so a hard gate would deadlock recovery. Cross-file deploy gating (`needs:`/`workflow_run`) is repo config, out of this hook's scope; indy's deploy.yml conversion is the reference application.
