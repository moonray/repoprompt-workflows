---
title: CI Push Gate Hook
issue: none
status: implemented
---

# CI Push Gate Hook

## Problem

Agents push to repos with GitHub Actions, the session ends before CI's asynchronous result exists, and the failure is never observed. Subsequent sessions keep landing work (and triggering deploys) on a red branch. Separately, deploy workflows that do not gate on CI ship while CI is red — that half is fixed in repo config (`needs:` / `workflow_run`), not here; this hook owns the agent-facing loop.

## Goals

1. Detect push-class shell acts (`git push`, `gh workflow run`, `gh release create|publish`) in PreToolUse and PostToolUse Bash events — and nothing else (`docker push`, `git log push`, ordinary commands must not fire).
2. Skip repos without `.github/workflows` **before any network call**.
3. On a push attempt, deny (once per session + repo + remote head sha) when the branch's remote head has a failed CI run, naming the failing workflows, the repo, and the inspect command; allow the retry as an explicit attestation (a fix push lands on the same red remote head and must not deadlock).
4. Allow silently on green, pending, or unknown (a run that has not started is never a reason to block).
5. Record each successful push as a pending (repo, branch, sha); resolve pendings at the next gate fire — a resolved failure blocks that push, a resolved success is consumed, and pendings that never see a run expire (24h / 5 tries).
6. Cost contract: one `gh run list` per push attempt at most, verdicts cached per (repo, sha) with a TTL, nothing on a timer.
7. Fail open on every error (no gh, no network, no origin, bad JSON, detached HEAD).

## Non-Goals

- Hard-blocking pushes (a fix push must pass; the deny is a forced read, the retry an attestation).
- Watching a run to completion in-turn (deferred resolution by design — no polling).
- Gating deploys (repo-config layer: `needs:`/`workflow_run` in the deploy workflows).
- Fetching logs (the reason names the command; the agent runs it if it needs detail).

## Constraints

- Wired `PreToolUse:Bash` (`…ci-push-gate.py gate`) and `PostToolUse:Bash` (`…ci-push-gate.py record`) — matchers are the coarse filter, the in-script regex is the precise gate.
- State at `$CI_GATE_STATE` or `~/.local/state/ci-push-gate/state.json`; atomic writes; cache capped at 200 entries.

## Scenarios

### Scenario: Push onto red remote head is denied once with evidence
- **Given** a repo with `.github/workflows`, branch `main`, whose remote head sha has a completed run with conclusion `failure`
- **When** a `git push` PreToolUse event arrives (new session)
- **Then** the hook denies with a reason naming the branch@sha, repo, failing workflow(s), and a `gh run` inspect command

### Scenario: Same-session retry attests; a new session re-arms
- **Given** the deny above fired for (session, repo, sha)
- **When** the same session retries the push
- **Then** it is allowed silently — and a different session hitting the same red sha is denied again

### Scenario: Green / pending / unknown heads pass silently
- **Given** the remote head's runs are all `success`, still running, or absent
- **When** a push is attempted
- **Then** no output, exit 0

### Scenario: A successful push is recorded and resolved later
- **Given** a push completed (PostToolUse) in a CI repo
- **When** the next gate fire runs with the recorded sha's terminal result available
- **Then** a failure denies that push and consumes the pending; a success passes and consumes it

### Scenario: Pendings that never see a run expire
- **Given** a recorded pending whose sha never gets a CI run (path-filtered workflow)
- **When** it is older than 24h or has seen 5 resolution attempts
- **Then** it is dropped from state

### Scenario: CI-less repos and non-push commands cost nothing
- **Given** a repo without `.github/workflows`, or a Bash command that is not push-class
- **When** the hook runs
- **Then** exit 0 with no output and no gh invocation

### Scenario: Every failure mode fails open
- **Given** gh missing/unauthorized, no network, no origin remote, malformed stdin, or a detached HEAD
- **When** the hook runs
- **Then** exit 0 with no output — the gate never traps the agent

## Proposed Surface

### Hook Payload / CLI

| Input | Required | Description |
|---|:---:|---|
| argv[1] | no | `gate` (default) or `record`. |
| `tool_input.command` | yes | Bash command; must match the push-class regex. |
| `cwd` | yes | Repo location (git root resolved from it). |
| `session_id` | for retry logic | Keys the once-per-red attestation marker. |

### Hook Output

| Caller | Output |
|---|---|
| gate, red head | `decision: block` + `hookSpecificOutput.permissionDecision: deny` + reason (workflows, repo, inspect command, attestation clause). |
| otherwise | no output; exit 0. |

## Open Questions

None.
