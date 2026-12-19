// Unit tests for the ci-push-gate hook (2026-12-19).
// Layer: payload -> stdout/exit contract of the python script, via real child
// processes against a real throwaway git repo (no network: @{push} resolves
// from a locally-created tracking ref; gh is a PATH shim emitting fixture JSON
// and logging its calls). The settings.json matcher is config, verified by the
// e2e probe, not here.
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
  sh("git remote add origin https://github.com/test/repo.git", repo);
  const sha = sh("git rev-parse HEAD", repo);
  sh(`git update-ref refs/remotes/origin/main ${sha} && git branch --set-upstream-to=origin/main main`, repo);
  const bin = path.join(dir, "bin");
  mkdirSync(bin);
  writeFileSync(
    path.join(bin, "gh"),
    `#!/bin/sh\necho "$@" >> "${dir}/gh-calls.log"\nif [ -n "$GH_FAKE_OUT" ]; then cat "$GH_FAKE_OUT"; else echo "[]"; fi\nexit 0\n`
  );
  chmodSync(path.join(bin, "gh"), 0o755);
  return { dir, repo, bin, sha, state: path.join(dir, "state.json"), ghlog: path.join(dir, "gh-calls.log"), session: "s-" + path.basename(dir) };
}

function runsFile(fx, entries) {
  const p = path.join(fx.dir, "runs.json");
  writeFileSync(p, JSON.stringify(entries));
  return p;
}

const RUN = (fx, o = {}) => ({
  databaseId: 1, status: "completed", conclusion: "success",
  headSha: fx.sha, workflowName: "CI", ...o,
});

function hook(fx, payload, { mode = "gate", session, fakeOut, dropGh = false } = {}) {
  session = session ?? fx.session;
  const env = {
    PATH: dropGh ? "/usr/bin:/bin" : `${fx.bin}:${process.env.PATH}`,
    CI_GATE_STATE: fx.state,
    ...(fakeOut ? { GH_FAKE_OUT: fakeOut } : {}),
  };
  const r = spawnSync("python3", [SCRIPT, mode], {
    input: JSON.stringify({ session_id: session, ...payload }),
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

test("non-push commands exit silently and never reach gh or the state file", () => {
  // Defect this guards: a loose \\bpush\\b matcher would gate `docker push`,
  // `git log push`, or ordinary commands — a gate that fires everywhere is a
  // gate agents learn to ignore, and it would burn a gh call per command.
  const fx = fixture();
  for (const cmd of ["docker push myimg", "git log --oneline", "ls -la", "echo pushing soon"]) {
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
    fakeOut: runsFile(fx, [RUN(fx, { conclusion: "failure", workflowName: "regression" })]),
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
  const fake = { fakeOut: runsFile(fx, [RUN(fx, { conclusion: "failure" })]) };
  assert.equal(hook(fx, pushCmd(fx.repo), fake).decision, "block");   // s1 first sight
  assert.equal(hook(fx, pushCmd(fx.repo), fake), null);               // s1 attested retry
  assert.equal(hook(fx, pushCmd(fx.repo), { ...fake, session: "s2" }).decision, "block"); // re-armed
});

test("green remote head passes silently", () => {
  const fx = fixture();
  assert.equal(hook(fx, pushCmd(fx.repo), { fakeOut: runsFile(fx, [RUN(fx)]) }), null);
});

test("green verdict is cached per repo@sha — an immediate re-check makes no second gh call", () => {
  // Defect this guards: rapid retries (hook re-fires, attested retry) each
  // costing a gh round-trip — the "don't overburden GitHub" budget is one
  // call per push attempt, TTL-absorbed.
  const fx = fixture();
  const fake = { fakeOut: runsFile(fx, [RUN(fx)]) };
  hook(fx, pushCmd(fx.repo), { ...fake, session: "a" });
  hook(fx, pushCmd(fx.repo), { ...fake, session: "b" });
  assert.equal(ghRunListCalls(fx), 1);
});

test("record mode appends a pending entry for the pushed head", () => {
  const fx = fixture();
  hook(fx, pushCmd(fx.repo), { mode: "record" });
  const st = JSON.parse(readFileSync(fx.state, "utf8"));
  assert.equal(st.pending.length, 1);
  assert.equal(st.pending[0].repo, "test/repo");
  assert.equal(st.pending[0].sha, fx.sha);
});

test("recorded pending resolves red at the next gate and blocks that push", () => {
  // The deferred loop: push recorded yesterday -> CI failed overnight -> the
  // NEXT session's first push is denied with the reason. This is the core
  // scenario the whole hook exists for.
  const fx = fixture();
  hook(fx, pushCmd(fx.repo), { mode: "record" });
  const out = hook(fx, pushCmd(fx.repo), {
    session: "later",
    fakeOut: runsFile(fx, [RUN(fx, { conclusion: "failure", workflowName: "CI" })]),
  });
  assert.equal(out.decision, "block");
  const st = JSON.parse(readFileSync(fx.state, "utf8"));
  assert.equal(st.pending.length, 0, "resolved pending is consumed");
});

test("a resolved-green pending is consumed without blocking", () => {
  const fx = fixture();
  hook(fx, pushCmd(fx.repo), { mode: "record" });
  assert.equal(hook(fx, pushCmd(fx.repo), { session: "later", fakeOut: runsFile(fx, [RUN(fx)]) }), null);
  assert.equal(JSON.parse(readFileSync(fx.state, "utf8")).pending.length, 0);
});

test("stale pendings that never saw a run are dropped, not hoarded", () => {
  // Defect this guards: path-filtered workflows (no run for the sha) leaving
  // eternal pending entries that each burn a resolution gh call forever.
  const fx = fixture();
  hook(fx, pushCmd(fx.repo), { mode: "record" });
  const st = JSON.parse(readFileSync(fx.state, "utf8"));
  st.pending[0].t = Math.floor(Date.now() / 1000) - 25 * 3600;
  writeFileSync(fx.state, JSON.stringify(st));
  hook(fx, pushCmd(fx.repo), { session: "later", fakeOut: runsFile(fx, [RUN(fx)]) });
  assert.equal(JSON.parse(readFileSync(fx.state, "utf8")).pending.length, 0);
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
  assert.equal(hook(fx, pushCmd(fx.repo), { fakeOut: runsFile(fx, [RUN(fx, { conclusion: "failure" })]) }), null);
});

test("gh workflow run and flagged git forms enter the gate", () => {
  const fx = fixture();
  const fake = { fakeOut: runsFile(fx, [RUN(fx, { conclusion: "failure" })]) };
  assert.equal(hook(fx, pushCmd(fx.repo, "gh workflow run deploy.yml"), fake).decision, "block");
  // Distinct session: same-session would be the attested retry (covered above), not a deny.
  assert.equal(hook(fx, pushCmd(fx.repo, "git -C /tmp/other push origin main"), { ...fake, session: fx.session + "-b" }).decision, "block");
});

