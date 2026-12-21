// Unit tests for the design-drift reminder hook (rpw#30).
// Layer: payload -> stdout contract of the python script, driven through real
// temp git repos with real commits (commit enumeration runs real git; the
// command classification is exercised with the payload shapes runtimes deliver).
// Fixtures are two-commit repos: commit 1 lays the design surface, commit 2
// (HEAD, the one the fabricated PostToolUse event rides) carries the change
// under test — so doc-touch and design-bearing never alias in one commit.
// S-005 installer idempotency lives in the wire-up block appended with T5.
import { test } from "node:test";
import assert from "node:assert/strict";
import { spawnSync } from "node:child_process";
import { mkdtempSync, mkdirSync, writeFileSync, readFileSync, rmSync } from "node:fs";
import { tmpdir } from "node:os";
import path from "node:path";

const SCRIPT = new URL("./design-drift-reminder.py", import.meta.url).pathname;

function sh(cmd, cwd) {
  const r = spawnSync("bash", ["-c", cmd], { cwd, encoding: "utf8" });
  assert.equal(r.status, 0, `fixture cmd failed (${cmd}): ${r.stderr}`);
  return r.stdout.trim();
}

function commit(dir, files) {
  for (const [rel, content] of Object.entries(files)) {
    const full = path.join(dir, rel);
    mkdirSync(path.dirname(full), { recursive: true });
    writeFileSync(full, content);
  }
  sh("git add -A && git commit -qm c", dir);
}

// Real repo whose FIRST commit lays the design surface (default DESIGN.md).
function repo(surface = { "DESIGN.md": "# design" }) {
  const dir = mkdtempSync(path.join(tmpdir(), "designdrift-"));
  sh("git init -b main -q && git config user.email t@t.t && git config user.name Tester", dir);
  commit(dir, surface);
  return dir;
}

// Runs the hook and returns the additionalContext string ("" when silent).
// JSON.parse over the WHOLE stdout is the exactly-one-nudge oracle: a second
// print would concatenate two objects and fail the parse.
function run(payload) {
  const r = spawnSync("python3", [SCRIPT], {
    input: JSON.stringify(payload), encoding: "utf8", cwd: payload.cwd,
  });
  assert.equal(r.status, 0, `hook exited ${r.status}: ${r.stderr}`);
  const out = r.stdout.trim();
  return out ? JSON.parse(out).hookSpecificOutput.additionalContext : "";
}

const commitEvt = (command = 'git commit -m "x"', tool_response, cwd) => ({
  hook_event_name: "PostToolUse",
  tool_name: "Bash",
  cwd,
  tool_input: { command },
  ...(tool_response !== undefined ? { tool_response } : {}),
});

// --- S-002: design-bearing commit without a doc touch nudges exactly once ---

test("root-level segment commit nudges exactly once with the doc-check directive", () => {
  // Defect this guards: the plan's original `[./](…)[s]?/` prefix never matched
  // root-level dirs (git paths are repo-relative) — the most common layout
  // (components/, ui/ at repo root) would have sailed through silently.
  const r = repo();
  commit(r, { "components/x.tsx": "x", "lib/util.go": "u" }); // mixed commit, no doc touch
  const nudge = run(commitEvt(undefined, undefined, r));
  assert.match(nudge, /DESIGN DRIFT/);
  assert.match(nudge, /design\/spec doc/);
  assert.match(nudge, /--amend/);           // S-002: amend option (asserted separately —
  assert.match(nudge, /record why not/);    // and the record option — so neither can silently disappear)
  assert.match(nudge, /[Ss]kip with a stated reason/); // S-002: stated skip condition
  const raw = JSON.parse(spawnSync("python3", [SCRIPT], {
    input: JSON.stringify(commitEvt(undefined, undefined, r)), encoding: "utf8", cwd: r,
  }).stdout.trim());
  assert.equal(raw.hookSpecificOutput.hookEventName, "PostToolUse"); // exact emitted event name
});

test("design-bearing path matrix fires (segments with any extension, and web artifacts)", () => {
  // Segment arm must fire regardless of file extension (serves/r.py proves the
  // segment arm is not keyed to web extensions); extension arm must fire with
  // no design-ish segment at all; docs/design/ is a design surface like DESIGN.md.
  const cases = [
    ["ui/x.css"], ["src/pages/y.js"], ["serves/r.py"],
    ["app.html"], ["assets/main.css"], ["scripts/app.js"],
  ];
  for (const [changed] of cases) {
    const r = repo();
    commit(r, { [changed]: "x" });
    assert.match(run(commitEvt(undefined, undefined, r)), /DESIGN DRIFT/, `no nudge for ${changed}`);
  }
  const d = repo({ "docs/design/note.md": "x" });
  commit(d, { "scripts/app.js": "x" });
  assert.match(run(commitEvt(undefined, undefined, d)), /DESIGN DRIFT/);
});

// --- S-003: quiet paths stay silent ---

test("same commit touching a design/spec surface stays silent", () => {
  // Defect this guards: a doc-touch check keyed on only one surface shape would
  // let commits touching the other shapes still nudge.
  const a = repo();
  commit(a, { "components/x.tsx": "x", "docs/spec/s.md": "s" });
  assert.equal(run(commitEvt(undefined, undefined, a)), "");
  const b = repo();
  commit(b, { "ui/x.css": "x", "DESIGN.md": "# amended" });
  assert.equal(run(commitEvt(undefined, undefined, b)), "");
  const c = repo({ "DESIGN.md": "# d" });
  commit(c, { "components/x.tsx": "x", "docs/design/touched.md": "t" });
  assert.equal(run(commitEvt(undefined, undefined, c)), "");
});

test("repo without any design surface stays silent", () => {
  const r = repo({ "README.md": "# neutral" });
  commit(r, { "components/x.tsx": "x" });
  assert.equal(run(commitEvt(undefined, undefined, r)), "");
});

test("doc-only commit stays silent — docs/ excluded from BOTH heuristic arms", () => {
  // Defect this guards: a segment arm without the docs/ exclusion fires on
  // docs/pages/x.md (segment "pages") and breaks S-003's doc-only silence.
  const r = repo();
  commit(r, { "docs/pages/x.md": "x", "README.md": "r", "docs/site/app.js": "x" });
  assert.equal(run(commitEvt(undefined, undefined, r)), "");
});

test("lookalike paths stay silent (segment boundaries are exact)", () => {
  // foo.ui/ and building/ and renderer/ contain the letters but are not
  // render/serve/page/component/ui segments; none carries a web extension.
  const r = repo();
  commit(r, { "foo.ui/x.py": "x", "building/x.py": "x", "renderer/x.py": "x" });
  assert.equal(run(commitEvt(undefined, undefined, r)), "");
});

test("failed commit tool_response stays silent", () => {
  const r = repo();
  commit(r, { "components/x.tsx": "x" });
  assert.equal(run(commitEvt('git commit -m "x"', { is_error: true }, r)), "");
});

test("non-commit and dry-run shell commands stay silent", () => {
  const r = repo();
  commit(r, { "components/x.tsx": "x" });
  for (const cmd of ["git status", "git log --oneline", 'git commit-tree HEAD^{tree} -m x', 'git commit --dry-run -m "x"']) {
    assert.equal(run(commitEvt(cmd, undefined, r)), "", `nudged on: ${cmd}`);
  }
});

test("non-shell tool events stay silent", () => {
  const r = repo();
  commit(r, { "components/x.tsx": "x" });
  assert.equal(run({
    hook_event_name: "PostToolUse", tool_name: "Edit", cwd: r,
    tool_input: { file_path: path.join(r, "components/x.tsx") },
  }), "");
});

// --- S-004: detection and internal failures fail open (silent, exit 0) ---

test("non-git cwd stays silent with exit 0", () => {
  const dir = mkdtempSync(path.join(tmpdir(), "designdrift-nogit-"));
  assert.equal(run(commitEvt(undefined, undefined, dir)), "");
});

test("corrupted .git/HEAD stays silent with exit 0", () => {
  const r = repo();
  commit(r, { "components/x.tsx": "x" });
  writeFileSync(path.join(r, ".git/HEAD"), "garbage-not-a-ref\n");
  assert.equal(run(commitEvt(undefined, undefined, r)), "");
});

test("unborn repo (no commits yet) stays silent with exit 0", () => {
  const dir = mkdtempSync(path.join(tmpdir(), "designdrift-unborn-"));
  sh("git init -b main -q && git config user.email t@t.t && git config user.name Tester", dir);
  mkdirSync(path.join(dir, "components"), { recursive: true });
  writeFileSync(path.join(dir, "components/x.tsx"), "x");
  writeFileSync(path.join(dir, "DESIGN.md"), "# d");
  sh("git add -A", dir); // staged but never committed — HEAD unborn
  assert.equal(run(commitEvt(undefined, undefined, dir)), "");
});

test("malformed JSON on stdin stays silent with exit 0", () => {
  const r = spawnSync("python3", [SCRIPT], { input: "{not json", encoding: "utf8" });
  assert.equal(r.status, 0, `hook exited ${r.status}: ${r.stderr}`);
  assert.equal(r.stdout.trim(), "");
});

test("commit provably landed elsewhere (-C / cd) stays silent", () => {
  // Defect this guards: enumerating cwd's HEAD when the commit ran in another
  // repo attributes the wrong commit's files — a real false-positive class
  // (the same blind spot oracle-review-reminder guards).
  const r = repo();
  commit(r, { "components/x.tsx": "x" });
  assert.equal(run(commitEvt('git -C /elsewhere commit -m "x"', undefined, r)), "");
  assert.equal(run(commitEvt('cd /elsewhere && git commit -m "x"', undefined, r)), "");
});

test("classification is by command, not message prose", () => {
  // Guards over-matching: the trigger surface is the command shape; a
  // design-heavy message on a real commit still classifies by `git commit`.
  const r = repo();
  commit(r, { "components/x.tsx": "x" });
  assert.match(run(commitEvt('git commit -m "redesign the page render path"', undefined, r)), /DESIGN DRIFT/);
});

// --- review-fix regressions (final-review findings F1–F4) ---

test("non-ASCII design-bearing path still nudges (git quoting defeated the anchors)", () => {
  // Defect this guards: without -z, git quotes non-ASCII paths
  // ("components/caf\303\251.tsx") and both the (^|/) segment anchor and the
  // extension anchor fail on the quote characters — a silent miss.
  const r = repo();
  commit(r, { "components/caf\u00e9.tsx": "x" });
  assert.match(run(commitEvt(undefined, undefined, r)), /DESIGN DRIFT/);
});

test("non-ASCII doc-only path stays silent (quoted docs/ must not become design-bearing)", () => {
  // The mirror of the previous defect: a quoted "docs/pages/caf….md" failed the
  // ^docs/ prefix check, matched the /pages/ segment, and NUDGED a doc-only commit.
  const r = repo();
  commit(r, { "docs/pages/caf\u00e9.md": "x" });
  assert.equal(run(commitEvt(undefined, undefined, r)), "");
});

test("git log with 'git commit' in a --grep argument stays silent (command-position match)", () => {
  // Defect this guards: re.search found the quoted literal 'git commit' inside
  // the argument and enumerated HEAD — a phantom nudge with no commit event.
  const r = repo();
  commit(r, { "components/x.tsx": "x" });
  assert.equal(run(commitEvt("git log --grep='git commit'", undefined, r)), "");
  assert.equal(run(commitEvt("echo 'git commit'", undefined, r)), "");
});

test("merge completed via git commit nudges on the merged design-bearing files", () => {
  // Defect this guards: plain diff-tree shows no diff for merge commits, so a
  // merge completed with `git commit` (conflict resolution / --no-commit path)
  // enumerated an empty file set and never reminded. Bare `git merge` commands
  // stay unclassified (sibling-parity residual, documented).
  const r = repo();
  sh("git checkout -qb feat", r);
  commit(r, { "feat/app.js": "x" });
  sh("git checkout -q main", r);
  sh("git merge --no-commit --no-ff -q feat && git commit -qm merge", r);
  assert.match(run(commitEvt('git commit -m "merge"', undefined, r)), /DESIGN DRIFT/);
});

test("merge completed via git commit bringing only doc changes stays silent", () => {
  const r = repo();
  sh("git checkout -qb feat", r);
  commit(r, { "docs/design/more.md": "x" });
  sh("git checkout -q main", r);
  sh("git merge --no-commit --no-ff -q feat && git commit -qm merge", r);
  assert.equal(run(commitEvt('git commit -m "merge"', undefined, r)), "");
});

test("git commit -C <rev> (message reuse flag after commit) still fires", () => {
  // Defect this guards: the -C repo-retarget check scanned the whole command,
  // so `git commit -C HEAD` (a message-reuse flag) was misread as "commit
  // landed elsewhere" and silenced a real commit.
  const r = repo();
  commit(r, { "components/x.tsx": "x" });
  assert.match(run(commitEvt("git commit -C HEAD", undefined, r)), /DESIGN DRIFT/);
});

// --- S-005: wiring is complete and idempotent ---

test("real install into a clean fixture twice registers the hook exactly once", () => {
  // Defect this guards: a registration merge that appends per run duplicates
  // the entry on every install (and a missing regs row leaves the hook
  // unregistered entirely) — the family wiring rule (install.sh regs entry
  // AND README manual block) only holds when the merge is idempotent.
  const INSTALL = new URL("../../scripts/install.sh", import.meta.url).pathname;
  const REPO = path.resolve(path.dirname(INSTALL), "../..");
  const home = mkdtempSync(path.join(tmpdir(), "designdrift-home-"));
  for (let i = 0; i < 2; i++) {
    const r = spawnSync("bash", [INSTALL], {
      cwd: REPO, encoding: "utf8", timeout: 120000,
      // Scrub optional installer inputs so an operator-exported ORG_REPO or
      // STYLE_GUIDE cannot redirect the fixture (test-quality rule 9: ambient state).
      env: { ...process.env, HOME: home, ORG_REPO: "", STYLE_GUIDE: "" },
    });
    assert.equal(r.status, 0, `install.sh run ${i + 1} failed: ${r.stderr}`);
  }
  const settings = JSON.parse(readFileSync(path.join(home, ".claude", "settings.json"), "utf8"));
  const cmds = (settings.hooks?.PostToolUse || []).flatMap((e) => (e.hooks || []).map((h) => h.command));
  const hits = cmds.filter((c) => c.includes("design-drift-reminder.py"));
  assert.equal(hits.length, 1, `expected exactly 1 registration, got ${hits.length}: ${JSON.stringify(hits)}`);
  assert.equal(hits[0], 'python3 "$HOME/.claude/hooks/design-drift-reminder.py"');
  rmSync(home, { recursive: true, force: true }); // installer fixture is the heavy artifact — clean it
});
