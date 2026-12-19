// Unit tests for the ci-push-gate hook (2026-12-19; v2 covers the oracle
// review findings: sessionless fail-open, command-target fidelity, resolved-
// red pending surfacing, failure-first verdicts, expired-verdict
// invalidation, cross-branch pending isolation).
// Layer: payload -> stdout/exit contract of the python script, via real child
// processes against a real throwaway git repo. Fully offline: the github URL
// is rewritten with url.<base>.insteadOf to a LOCAL bare repo, so the
// authoritative `git ls-remote` path runs for real without network; gh is a
// PATH shim emitting fixture JSON and logging its calls.
import { test } from "node:test";
import assert from "node:assert/strict";
import { spawnSync } from "node:child_process";
import { chmodSync, existsSync, mkdtempSync, mkdirSync, readFileSync, writeFileSync } from "node:fs";
import { tmpdir } from "node:os";
import path from "node:path";

const SCRIPT = new URL("./ci-push-gate.py", import.meta.url).pathname;

function sh(cmd, cwd) {
  const r = spawnSync("bash", ["-c", cmd], { cwd, encoding: "utf8" });
  assert.equal(r.status, 0, `fixture cmd failed (${cmd}): ${r.stderr}`);
  return r.stdout.trim();
}

function fixture({ ci = true } = {}) {
  const dir = mkdtempSync(path.join(tmpdir(), "cigate-"));
  const repo = path.join(dir, "repo");
  mkdirSync(repo, { recursive: true });
  sh("git init -b main -q && git config user.email t@t.t && git config user.name Tester", repo);
  // Unique content per fixture: identical trees committed within the same second
  // produce IDENTICAL commit shas, so one test's attestation marker (keyed by sha)
  // would silence another test's expected deny.
  writeFileSync(path.join(repo, "f.txt"), path.basename(dir));
  sh("git add -A && git commit -qm init", repo);
  if (ci) {
    mkdirSync(path.join(repo, ".github/workflows"), { recursive: true });
    writeFileSync(path.join(repo, ".github/workflows/ci.yml"), "name: CI\non: [push]\n");
    sh("git add -A && git commit -qm ci", repo);
  }
  // Local stand-in for github.com/test/repo: url.insteadOf rewrites the fake
  // GitHub origin to a bare repo on disk, so ls-remote/push run for real offline.
  const bare = path.join(dir, "origin.git");
  sh(`git init -q --bare "${bare}"`, dir);
  sh(`git config url."${bare}".insteadOf "https://github.com/test/repo.git"`, repo);
  sh("git remote add origin https://github.com/test/repo.git", repo);
  sh("git push -q origin main", repo);
  const bin = path.join(dir, "bin");
  mkdirSync(bin);
  writeFileSync(
    path.join(bin, "gh"),
    `#!/bin/sh\necho "$@" >> "${dir}/gh-calls.log"\nif [ -n "$GH_FAKE_OUT" ]; then cat "$GH_FAKE_OUT"; else echo "[]"; fi\nexit 0\n`
  );
  chmodSync(path.join(bin, "gh"), 0o755);
  return {
    dir, repo, bin, bare,
    sha: sh("git rev-parse HEAD", repo),
    state: path.join(dir, "state.json"),
    ghlog: path.join(dir, "gh-calls.log"),
    session: "s-" + path.basename(dir),
  };
}

function runsFile(fx, entries) {
  const p = path.join(fx.dir, "runs.json");
  writeFileSync(p, JSON.stringify(entries));
  return p;
}

const RUN = (sha, o = {}) => ({
  databaseId: 1, status: "completed", conclusion: "success",
  headSha: sha, workflowName: "CI", createdAt: "2026-12-19T10:00:00Z", ...o,
});

function hook(fx, payload, { mode = "gate", session, fakeOut, dropGh = false } = {}) {
  const env = {
    PATH: dropGh ? "/usr/bin:/bin" : `${fx.bin}:${process.env.PATH}`,
    CI_GATE_STATE: fx.state,
    ...(fakeOut ? { GH_FAKE_OUT: fakeOut } : {}),
  };
  const body = session === null ? payload : { session_id: session ?? fx.session, ...payload };
  const r = spawnSync("python3", [SCRIPT, mode], {
    input: JSON.stringify(body),
    encoding: "utf8",
    env,
  });
  assert.equal(r.status, 0, `script exited ${r.status}: ${r.stderr}`);
  const out = r.stdout.trim();
  return out ? JSON.parse(out) : null;
}

const pushCmd = (cwd, command = "git push") => ({
  hook_event_name: "PreToolUse", tool_name: "Bash", tool_input: { command }, cwd,
});

const ghRunListCalls = (fx) => {
  try {
    return readFileSync(fx.ghlog, "utf8").split("\n").filter((l) => l.includes("run list")).length;
  } catch {
    return 0;
  }
};

const stateOf = (fx) => JSON.parse(readFileSync(fx.state, "utf8"));

test("non-push commands and quoted prose exit silently, never reach gh or state", () => {
  // Defect this guards: a loose \bpush\b matcher would gate `docker push` or
  // prose like `echo 'git push'` — a gate that fires everywhere is one agents
  // learn to ignore, and each false fire burns a gh call.
  const fx = fixture();
  for (const cmd of [
    "docker push myimg", "git log --oneline", "ls -la", "echo pushing soon",
    "echo 'git push origin main'", 'git commit -m "document git push behavior"',
    "grep 'gh workflow run' README.md", "git push --dry-run",
  ]) {
    assert.equal(hook(fx, pushCmd(fx.repo, cmd)), null, cmd);
  }
  assert.equal(ghRunListCalls(fx), 0);
  assert.ok(!existsSync(fx.state), "non-push commands must not even touch the state file");
});

test("repo without .github/workflows is skipped before any network call", () => {
  // Defect this guards: CI-less repos paying a gh round-trip (or failing
  // noisily) on every push — the zero-cost exit for the common case.
  const fx = fixture({ ci: false });
  assert.equal(hook(fx, pushCmd(fx.repo)), null);
  assert.equal(ghRunListCalls(fx), 0);
});

test("red remote head is denied once with failing workflow, repo, and inspect command", () => {
  // Defect this guards: the original failure — pushing onto a red branch
  // without ever seeing why it is red.
  const fx = fixture();
  const out = hook(fx, pushCmd(fx.repo), {
    fakeOut: runsFile(fx, [RUN(fx.sha, { conclusion: "failure", workflowName: "regression" })]),
  });
  assert.equal(out.decision, "block");
  assert.match(out.hookSpecificOutput.permissionDecisionReason, /CI is RED on main@/);
  assert.match(out.hookSpecificOutput.permissionDecisionReason, /test\/repo/);
  assert.match(out.hookSpecificOutput.permissionDecisionReason, /regression/);
  assert.match(out.hookSpecificOutput.permissionDecisionReason, /gh run/);
});

test("retry in the same session attests; a fresh session sees the deny again", () => {
  // Defect this guards: a hard gate deadlocking the FIX push (it lands on the
  // same red remote head), or a once-only gate that never re-arms for the
  // next red commit.
  const fx = fixture();
  const fake = { fakeOut: runsFile(fx, [RUN(fx.sha, { conclusion: "failure" })]) };
  assert.equal(hook(fx, pushCmd(fx.repo), fake).decision, "block");   // first sight
  assert.equal(hook(fx, pushCmd(fx.repo), fake), null);               // attested retry
  assert.equal(hook(fx, pushCmd(fx.repo), { ...fake, session: fx.session + "2" }).decision, "block"); // re-armed
});

test("no session identity fails open instead of deadlocking the fix push", () => {
  // Defect this guards (oracle v2): without a session there is no attestation
  // marker, so deny-on-every-call would hard-block recovery — the exact
  // deadlock the one-shot design exists to avoid.
  const fx = fixture();
  const fake = { fakeOut: runsFile(fx, [RUN(fx.sha, { conclusion: "failure" })]) };
  assert.equal(hook(fx, pushCmd(fx.repo), { ...fake, session: null }), null);
  assert.equal(hook(fx, pushCmd(fx.repo), { ...fake, session: null }), null);
});

test("green remote head passes silently", () => {
  const fx = fixture();
  assert.equal(hook(fx, pushCmd(fx.repo), { fakeOut: runsFile(fx, [RUN(fx.sha)]) }), null);
});

test("green verdict is cached per repo@sha — an immediate re-check makes no second gh call", () => {
  // Defect this guards: rapid retries each costing a gh round-trip — the
  // "don't overburden GitHub" budget is one call per push attempt.
  const fx = fixture();
  const fake = { fakeOut: runsFile(fx, [RUN(fx.sha)]) };
  hook(fx, pushCmd(fx.repo), { ...fake, session: "a" });
  hook(fx, pushCmd(fx.repo), { ...fake, session: "b" });
  assert.equal(ghRunListCalls(fx), 1);
});

test("an expired red verdict is invalidated by an inconclusive refresh, not reused", () => {
  // Defect this guards (oracle v2): a stale red entry surviving past its TTL
  // denied every new session's push even when GitHub now returns nothing for
  // the sha.
  const fx = fixture();
  const stale = { cache: {}, pending: [] };
  stale.cache[`test/repo@${fx.sha}`] = { v: "failure", wf: ["CI"], t: Math.floor(Date.now() / 1000) - 400 };
  writeFileSync(fx.state, JSON.stringify(stale));
  assert.equal(hook(fx, pushCmd(fx.repo), { fakeOut: runsFile(fx, []) }), null);
  assert.equal(stateOf(fx).cache[`test/repo@${fx.sha}`], undefined);
});

test("a completed failure decides while a sibling workflow still runs", () => {
  // Defect this guards (oracle v2): `pending` outranking a completed failure
  // let pushes through during the minutes between lint failing and e2e ending.
  const fx = fixture();
  const out = hook(fx, pushCmd(fx.repo), {
    fakeOut: runsFile(fx, [
      RUN(fx.sha, { conclusion: "failure", workflowName: "lint" }),
      RUN(fx.sha, { databaseId: 2, status: "in_progress", conclusion: null, workflowName: "e2e", createdAt: "2026-12-19T10:01:00Z" }),
    ]),
  });
  assert.equal(out.decision, "block");
  assert.match(out.hookSpecificOutput.permissionDecisionReason, /lint/);
});

test("a green re-run supersedes an older failure for the same sha", () => {
  // Defect this guards: verdicts aggregating every run ever kept a sha red
  // after someone re-ran CI and it passed.
  const fx = fixture();
  assert.equal(hook(fx, pushCmd(fx.repo), {
    fakeOut: runsFile(fx, [
      RUN(fx.sha, { databaseId: 1, conclusion: "failure", createdAt: "2026-12-19T10:00:00Z" }),
      RUN(fx.sha, { databaseId: 2, conclusion: "success", createdAt: "2026-12-19T11:00:00Z" }),
    ]),
  }), null);
});

test("record mode appends a pending entry for the pushed head", () => {
  const fx = fixture();
  hook(fx, pushCmd(fx.repo), { mode: "record" });
  const st = stateOf(fx);
  assert.equal(st.pending.length, 1);
  assert.equal(st.pending[0].repo, "test/repo");
  assert.equal(st.pending[0].sha, fx.sha);
});

test("record mode ignores deploy-class commands (no fictitious pendings)", () => {
  // Defect this guards (oracle v2): `gh workflow run`/`gh release` record the
  // local HEAD as pending, but no new run for that sha may ever exist — a
  // wasted resolution budget for a pending that cannot resolve.
  const fx = fixture();
  hook(fx, pushCmd(fx.repo, "gh workflow run deploy.yml"), { mode: "record" });
  assert.ok(!existsSync(fx.state) || stateOf(fx).pending.length === 0);
});

test("recorded pending resolves red at the next gate and blocks that push", () => {
  // The deferred loop: push recorded yesterday -> CI failed overnight -> the
  // NEXT session's first push is denied with the reason.
  const fx = fixture();
  hook(fx, pushCmd(fx.repo), { mode: "record" });
  const out = hook(fx, pushCmd(fx.repo), {
    session: "later",
    fakeOut: runsFile(fx, [RUN(fx.sha, { conclusion: "failure", workflowName: "CI" })]),
  });
  assert.equal(out.decision, "block");
  assert.equal(stateOf(fx).pending.length, 0, "resolved pending is consumed");
});

test("a pending that failed while the remote head moved ON is still surfaced", () => {
  // Defect this guards (oracle v2, P0): A pushed+recorded, A's CI failed,
  // someone else pushed B (green, now the head) — the old code consumed A's
  // failure silently and allowed the push. The whole point of the recorder is
  // that A's red reaches the agent.
  const fx = fixture();
  const shaA = fx.sha;
  writeFileSync(path.join(fx.repo, "g.txt"), "B");
  sh("git add -A && git commit -qm B", fx.repo);
  const shaB = sh("git rev-parse HEAD", fx.repo);
  sh("git push -q origin main", fx.repo); // remote head advances to B
  writeFileSync(fx.state, JSON.stringify({
    cache: {}, pending: [{ repo: "test/repo", branch: "main", sha: shaA, t: Math.floor(Date.now() / 1000) - 3600, n: 0 }],
  }));
  const fake = { fakeOut: runsFile(fx, [
    RUN(shaA, { databaseId: 1, conclusion: "failure", workflowName: "CI", createdAt: "2026-12-19T10:00:00Z" }),
    RUN(shaB, { databaseId: 2, conclusion: "success", createdAt: "2026-12-19T11:00:00Z" }),
  ]) };
  const out = hook(fx, pushCmd(fx.repo), fake);
  assert.equal(out.decision, "block");
  assert.match(out.hookSpecificOutput.permissionDecisionReason, new RegExp(shaA.slice(0, 8)));
  assert.equal(stateOf(fx).pending.length, 0, "surfaced pending is consumed");
  assert.equal(hook(fx, pushCmd(fx.repo), fake), null, "attested retry proceeds");
});

test("a resolved-green pending is consumed without blocking", () => {
  const fx = fixture();
  hook(fx, pushCmd(fx.repo), { mode: "record" });
  assert.equal(hook(fx, pushCmd(fx.repo), { session: "later", fakeOut: runsFile(fx, [RUN(fx.sha)]) }), null);
  assert.equal(stateOf(fx).pending.length, 0);
});

test("pendings on another branch are neither resolved nor charged tries", () => {
  // Defect this guards (oracle v2): a pending recorded on `feature` was
  // age/try-pruned by every `main` gate fire without its branch ever being
  // queried — burning the resolution budget for a pending that never had a
  // chance to resolve.
  const fx = fixture();
  writeFileSync(fx.state, JSON.stringify({
    cache: {}, pending: [{ repo: "test/repo", branch: "feature", sha: fx.sha, t: Math.floor(Date.now() / 1000), n: 0 }],
  }));
  assert.equal(hook(fx, pushCmd(fx.repo), { fakeOut: runsFile(fx, [RUN(fx.sha)]) }), null);
  const p = stateOf(fx).pending;
  assert.equal(p.length, 1);
  assert.equal(p[0].n, 0, "no try spent — the queried branch was main");
});

test("stale pendings that never saw a run are dropped, not hoarded", () => {
  // Defect this guards: path-filtered workflows (no run for the sha) leaving
  // eternal pending entries that each burn a resolution gh call forever.
  const fx = fixture();
  hook(fx, pushCmd(fx.repo), { mode: "record" });
  const st = stateOf(fx);
  st.pending[0].t = Math.floor(Date.now() / 1000) - 25 * 3600;
  writeFileSync(fx.state, JSON.stringify(st));
  hook(fx, pushCmd(fx.repo), { session: "later", fakeOut: runsFile(fx, [RUN(fx.sha)]) });
  assert.equal(stateOf(fx).pending.length, 0);
});

test("gh unavailable fails open — the push is allowed silently", () => {
  // Defect this guards: a GitHub outage or missing gh turning the gate into
  // an agent trap (denying every push because it cannot check).
  const fx = fixture();
  assert.equal(hook(fx, pushCmd(fx.repo), { dropGh: true }), null);
});

test("malformed stdin exits 0 with no output", () => {
  const r = spawnSync("python3", [SCRIPT], { input: "not json", encoding: "utf8" });
  assert.equal(r.status, 0);
  assert.equal(r.stdout.trim(), "");
});

test("detached HEAD is not gated", () => {
  const fx = fixture();
  sh("git checkout -q --detach", fx.repo);
  assert.equal(hook(fx, pushCmd(fx.repo), { fakeOut: runsFile(fx, [RUN(fx.sha, { conclusion: "failure" })]) }), null);
});

test("gh workflow run is gated; -C, refspec, and -R ambiguity fails open", () => {
  // Defect this guards (oracle v2): the gate checked the AMBIENT repo/branch
  // — `git -C <other-repo> push` from a clean repo bypassed the target's red
  // CI, and `git push origin HEAD:release` was judged by `main`'s state.
  const fx = fixture();
  const fake = { fakeOut: runsFile(fx, [RUN(fx.sha, { conclusion: "failure" })]) };
  assert.equal(hook(fx, pushCmd(fx.repo, "gh workflow run deploy.yml"), fake).decision, "block");
  // -C into a non-repo: no gate verdict is better than a wrong-repo verdict.
  assert.equal(hook(fx, pushCmd(fx.repo, "git -C /tmp/nonexistent-repo push origin main"), fake), null);
  // Refspec naming another branch: which branch's CI to check is unknowable here.
  assert.equal(hook(fx, pushCmd(fx.repo, "git push origin HEAD:release"), fake), null);
  // gh targeting another repo: not ours to gate by ambient state.
  assert.equal(hook(fx, pushCmd(fx.repo, "gh workflow run deploy.yml -R owner/other"), fake), null);
  // Plain flags still gate: distinct session so this is not an attested retry.
  assert.equal(hook(fx, pushCmd(fx.repo, "git -C " + fx.repo + " push origin main"),
    { ...fake, session: fx.session + "-c" }).decision, "block");
});

test("repo-declared preflight denies a broken OUTGOING push once; retry attests", () => {
  // Defect this guards (born from the indy "Fix flaky CI" session, 2026-12-19):
  // 8 of 13 red runs were commits pushed onto GREEN main with no local gate
  // run — remote-CI verdicts cannot catch the FIRST broken push. The repo's
  // own fast checks (.ci-gate.json preflight) can.
  const fx = fixture();
  writeFileSync(path.join(fx.repo, ".ci-gate.json"), JSON.stringify({ preflight: "echo boom >&2; exit 7" }));
  sh("echo wip > g.txt && git add -A && git commit -qm wip", fx.repo); // outgoing commits now exist
  const fake = { fakeOut: runsFile(fx, [RUN(fx.sha)]) }; // remote head GREEN
  const out = hook(fx, pushCmd(fx.repo), fake);
  assert.equal(out.decision, "block");
  assert.match(out.hookSpecificOutput.permissionDecisionReason, /preflight FAILED/);
  assert.match(out.hookSpecificOutput.permissionDecisionReason, /boom/);
  assert.equal(hook(fx, pushCmd(fx.repo), fake), null, "attested retry proceeds");
  assert.equal(hook(fx, pushCmd(fx.repo), { ...fake, session: fx.session + "-x" }).decision,
    "block", "a fresh session is denied again");
});

test("passing preflight, no outgoing commits, and deploy-class acts skip the preflight", () => {
  const fx = fixture();
  writeFileSync(path.join(fx.repo, ".ci-gate.json"), JSON.stringify({ preflight: "exit 7" }));
  const fake = { fakeOut: runsFile(fx, [RUN(fx.sha)]) };
  // No outgoing commits (local == remote head): nothing to vet.
  assert.equal(hook(fx, pushCmd(fx.repo), fake), null);
  // Deploy-class acts are CI-verdict-gated only.
  sh("echo wip > g.txt && git add -A && git commit -qm wip", fx.repo);
  assert.equal(hook(fx, pushCmd(fx.repo, "gh workflow run deploy.yml"), fake), null);
  // A passing preflight allows the outgoing push silently.
  writeFileSync(path.join(fx.repo, ".ci-gate.json"), JSON.stringify({ preflight: "exit 0" }));
  assert.equal(hook(fx, pushCmd(fx.repo), fake), null);
});
