---
title: CI Push Gate Hook
issue: none
status: implemented
---

# CI Push Gate Hook

## Problem

Agents push to repos with GitHub Actions, the session ends before CI's asynchronous result exists, and the failure is never observed. Subsequent sessions keep landing work (and triggering deploys) on a red branch. Separately, deploy workflows that do not gate on CI ship while CI is red — that half is fixed in repo config (`needs:` / `workflow_run` + validated-sha pinning), not here; this hook owns the agent-facing loop.

## Goals

1. Detect push-class shell acts (`git push`, `gh workflow run`, `gh release create|publish`) in executable command position — quote-scrubbed so prose (`echo 'git push'`, commit messages) never fires; `--dry-run` never fires; `docker push` / `git log push` never fire.
2. Check the target the COMMAND acts on, never the ambient checkout: `git -C <path>` retargets the repo; a refspec naming another branch, `gh … -R <other-repo>`, or `gh … --ref <other-branch>` fails open (no verdict is better than a wrong-repo verdict).
3. Skip repos without `.github/workflows` **before any network call**.
4. On a push attempt, deny (once per session + repo + red sha) when the branch's remote head — resolved authoritatively via `ls-remote` — has a failed CI run, naming the failing workflows, the repo, and the inspect command; allow the retry as an explicit attestation (a fix push lands on the same red remote head and must not deadlock). A missing session identity fails open (no marker is possible → no attestation path → never a hard block).
5. Surface a previously recorded pending that resolved **failure** even when the remote head has since moved past it — a red CI result must reach the agent, not be silently consumed.
6. Verdict rules: a **completed** failure decides even while sibling workflows still run; only the **newest** run per workflow counts (a green re-run supersedes an old failure); green/pending/unknown allow silently; an inconclusive refresh **invalidates** an expired cache entry rather than reusing it.
7. Record each successful `git push` as a pending (repo, branch, sha); resolve pendings at the next gate fire **on that branch** — other-branch pendings are neither resolved nor charged tries; terminal resolutions (success or failure) consume the pending; pendings that never see a run expire (24h / 5 tries).
8. Cost contract: one `gh run list` per push attempt at most, verdicts cached per (repo, sha) with a TTL, nothing on a timer.
9. Fail open on every error (no gh, no network, no origin, bad JSON, detached HEAD, ambiguous target, missing session).
10. Optional repo-declared **preflight** (`.ci-gate.json` at repo root: `{"preflight": <cmd>, "timeout": <s≤60>}`): when outgoing commits exist, run the repo's own fast gate before allowing a `git push`; a non-zero exit denies once with the output tail (retry attests). Origins: the indy "Fix flaky CI" session found 8 of 13 red runs were commits pushed onto GREEN main with no local lint/typecheck — remote verdicts cannot catch the FIRST broken push. Absent/malformed config, no outgoing commits, missing session, or deploy-class acts skip it.

## Non-Goals

- Hard-blocking pushes (a fix push must pass; the deny is a forced read, the retry an attestation).
- Watching a run to completion in-turn (deferred resolution by design — no polling).
- Gating deploys (repo-config layer: `needs:`/`workflow_run` + validated-sha pinning in the deploy workflows).
- Fetching logs (the reason names the command; the agent runs it if it needs detail).
- `gh pr merge` (the merge commit is created remotely; the merge path's red-CI handling is Backlog E1, not this hook).

## Constraints

- Wired `PreToolUse:Bash` (`…ci-push-gate.py gate`) and `PostToolUse:Bash` (`…ci-push-gate.py record`) — matchers are the coarse filter, the in-script classification is the precise gate; downstream prefilter regexes are deliberately permissive to avoid drift.
- State at `$CI_GATE_STATE` or `~/.local/state/ci-push-gate/state.json` (observable persisted surface). Concurrent sessions mutating state never erase each other's records, and a slow remote fetch never causes a lost update; cache is bounded (at most 200 entries).
- Origin resolution is immune to URL-rewrite maps (`insteadOf`): the raw configured remote URL determines the owner/repo, so SSH↔HTTPS rewrites cannot silently disable the gate.
- A missing session identity cannot produce a hard block (no attestation path exists — see S-012).

## Scenarios

### Scenario: Push onto red remote head is denied once with evidence (S-001)
- **Given** a repo with `.github/workflows`, branch `main`, whose remote head sha has a completed run with conclusion `failure`
- **When** a `git push` PreToolUse event arrives (new session)
- **Then** the hook denies with a reason naming the branch@sha, repo, failing workflow(s), and a `gh run` inspect command; a same-session retry is allowed (attestation), a new session is denied again

### Scenario: Green / pending / unknown heads pass silently (S-002)
- **Given** the remote head's newest-per-workflow runs are all `success`, still running with no completed failure (in-progress verdict), or absent (unknown verdict)
- **When** a push is attempted
- **Then** no output, exit 0

### Scenario: A completed failure decides while a sibling workflow still runs (S-003)
- **Given** the remote head's `lint` run completed `failure` while `e2e` is `in_progress`
- **When** a push is attempted
- **Then** the hook denies citing `lint`

### Scenario: A recorded push that failed is surfaced even behind a newer green head (S-004)
- **Given** commit A was pushed and recorded (a recorded push awaiting resolution), A's CI failed, and the remote head has since advanced to green B
- **When** the next push is attempted
- **Then** the hook denies citing A's failure (once; retry attests) and consumes the pending

### Scenario: Command-target fidelity (S-005)
- **Given** a red repo R and a clean checkout elsewhere
- **When** the command is `git -C <R> push` (gate R), `git push origin HEAD:release` (ambiguous → allow), `gh workflow run x -R owner/other` (foreign target → allow), `echo 'git push'` / `git push --dry-run` (not a push)
- **Then** only the first is gated on R; the others exit 0 before any gh call

### Scenario: Recorded pushes resolve on their branch and expire (S-006)
- **Given** a recorded push awaiting resolution on `feature` and a gate fire on `main`
- **When** resolution runs
- **Then** the feature entry is untouched (no resolution try spent); an entry older than 24h or past 5 same-branch tries is dropped

### Scenario: Repo without GitHub Actions is skipped before any network call (S-007)
- **Given** a repo whose `.github/workflows` is absent or empty of workflow files
- **When** any push-class command is attempted
- **Then** exit 0 with no output and no remote API invocation

### Scenario: A green re-run supersedes an older failure for the same commit (S-008)
- **Given** the remote head has an older `failure` run and a newer `success` run for the same workflow
- **When** a push is attempted
- **Then** no output, exit 0 (the verdict is green)

### Scenario: An inconclusive refresh invalidates an expired verdict (S-009)
- **Given** a cached red verdict past its TTL and a remote response that no longer establishes a terminal verdict for that commit
- **When** a push is attempted
- **Then** the push is allowed and the stale entry is removed (never reused to deny)

### Scenario: A verdict answers re-checks within its TTL without a second remote call (S-010)
- **Given** a fresh cached verdict for the remote head
- **When** another push attempt occurs within the TTL
- **Then** the same decision is returned with zero additional remote API invocations

### Scenario: Repo-declared preflight denies the first broken outgoing push (S-011)
- **Given** a green remote head, outgoing local commits, and `.ci-gate.json` with a failing `preflight`
- **When** a `git push` is attempted
- **Then** the hook denies once with the command's output tail; the retry attests. No config, no outgoing commits, or a deploy-class act → unchanged behavior

### Scenario: Every failure mode fails open (S-012)
- **Given** gh missing/unauthorized, no network, no origin, malformed stdin, a detached HEAD, or a missing session identity
- **When** the hook runs
- **Then** exit 0 with no output — the gate never traps the agent

## Proposed Surface

### Hook Payload / CLI

| Input | Required | Description |
|---|:---:|---|
| argv[1] | no | `gate` (default) or `record`. |
| `tool_input.command` | yes | Bash command; must classify as push-class in executable position. |
| `cwd` | yes | Repo location (`-C` in the command retargets it). |
| `session_id` | for retry logic | Keys the once-per-red attestation marker; absent → fail open. |
| `.ci-gate.json` (repo root) | no | `{"preflight": cmd, "timeout": s}` — optional local gate for outgoing pushes. |

### Hook Output

| Caller | Output |
|---|---|
| gate, red head or surfaced red pending | `decision: block` + `hookSpecificOutput.permissionDecision: deny` + reason (workflows, repo, inspect command, attestation clause). |
| otherwise | no output; exit 0. |

## Open Questions

None.
