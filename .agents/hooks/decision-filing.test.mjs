// Tests for the decision-filing SessionEnd hook (keryx#49; spec docs/spec/decision-filing.md r4).
// Layer: family hook layer — the real python script runs as a child process against
// fabricated Claude-Code-compatible JSONL transcripts in the pinned observed shapes,
// a throwaway git repo gated by .agents/track-work.config.md, a fake tw CLI behind
// $DECISION_FILING_TW that records argv/cwd/body and rejects any non-exact invocation
// shape, state behind $DECISION_FILING_STATE, and a temporary HOME (plus a fully
// reconstructed env) so the operator's installed CLI can never run. Every test names
// the plausible defect it catches.
import { test } from "node:test";
import assert from "node:assert/strict";
import { spawn, spawnSync } from "node:child_process";
import { chmodSync, existsSync, mkdirSync, mkdtempSync, readFileSync, realpathSync, rmSync, writeFileSync } from "node:fs";
import { tmpdir } from "node:os";
import path from "node:path";
import { createHash } from "node:crypto";

const SCRIPT = new URL("./decision-filing.py", import.meta.url).pathname;
const INSTALL = new URL("../../scripts/install.sh", import.meta.url).pathname;

// Fake tw: validates the EXACT invocation contract (spec S-001) and records it.
// Modes: ok (default) | nonzero | not_ok | no_item_ref | no_envelope | sleep | ok_slow.
// FAKE_TW_CHMOD_STATE=1 makes the CLI chmod the state file read-only before succeeding
// (terminal-write-failure fixture).
const FAKE_TW = [
  "import json, os, sys, time",
  "argv = sys.argv[1:]",
  "def bad(msg):",
  "    sys.stderr.write('fake tw rejecting invocation: ' + msg + '\\n')",
  "    sys.exit(3)",
  "if len(argv) < 2 or argv[0] != 'create':",
  "    bad('expected create subcommand, got %r' % (argv[:1],))",
  "flags = {}",
  "i = 1",
  "while i < len(argv):",
  "    a = argv[i]",
  "    if a == '--noninteractive':",
  "        flags['noninteractive'] = True",
  "    elif a in ('--title', '--type', '--priority', '--body-file'):",
  "        if i + 1 >= len(argv):",
  "            bad('missing value for ' + a)",
  "        flags[a] = argv[i + 1]",
  "        i += 1",
  "    else:",
  "        bad('unexpected argument ' + a)",
  "    i += 1",
  "for req in ('--title', '--type', '--priority', '--body-file'):",
  "    if req not in flags:",
  "        bad('missing ' + req)",
  "if not flags['--title']:",
  "    bad('empty --title')",
  "if flags['--type'] != 'decision':",
  "    bad('--type must be decision')",
  "if flags['--priority'] != 'p3':",
  "    bad('--priority must be p3')",
  "if 'noninteractive' not in flags:",
  "    bad('--noninteractive missing')",
  "try:",
  "    body = open(flags['--body-file']).read()",
  "except OSError:",
  "    bad('unreadable --body-file')",
  "rec = {'argv': argv, 'cwd': os.getcwd(), 'title': flags['--title'], 'body': body}",
  "st = os.environ.get('DECISION_FILING_STATE')",
  "if st:",
  "    try:",
  "        rec['state_at_invoke'] = open(st).read()",
  "    except OSError:",
  "        rec['state_at_invoke'] = None",
  "if os.environ.get('FAKE_TW_CHMOD_STATE') and st:",
  "    try:",
  "        os.chmod(st, 0o400)",
  "    except OSError:",
  "        pass",
  "with open(os.environ['FAKE_TW_LOG'], 'a') as f:",
  "    f.write(json.dumps(rec) + '\\n')",
  "mode = os.environ.get('FAKE_TW_MODE', 'ok')",
  "if mode == 'nonzero':",
  "    print(json.dumps({'ok': True, 'item': {'id': 'ISSUE-9'}}))",
  "    sys.exit(1)",
  "if mode == 'not_ok':",
  "    print(json.dumps({'ok': False}))",
  "    sys.exit(0)",
  "if mode == 'no_item_ref':",
  "    print(json.dumps({'ok': True}))",
  "    sys.exit(0)",
  "if mode == 'no_envelope':",
  "    print('not json at all')",
  "    print('second envelope-ish line')",
  "    sys.exit(0)",
  "if mode == 'sleep':",
  "    time.sleep(30)",
  "    sys.exit(0)",
  "if mode == 'ok_slow':",
  "    time.sleep(0.7)",
  "print(json.dumps({'ok': True, 'item': {'id': 'ISSUE-42'}}))",
  "sys.exit(0)",
].join("\n");

function sh(cmd, cwd) {
  const r = spawnSync("bash", ["-c", cmd], { cwd, encoding: "utf8" });
  assert.equal(r.status, 0, `fixture cmd failed (${cmd}): ${r.stderr}`);
  return r.stdout.trim();
}

function fixture() {
  const dir = mkdtempSync(path.join(tmpdir(), "decfile-"));
  const repo = path.join(dir, "repo");
  mkdirSync(repo, { recursive: true });
  sh("git init -b main -q && git config user.email t@t.t && git config user.name Tester", repo);
  mkdirSync(path.join(repo, ".agents"), { recursive: true });
  writeFileSync(path.join(repo, ".agents/track-work.config.md"), "# track-work\n\n```yaml\nbackend: file\n```\n");
  // git reports the physical root (/private/var/... on macOS); keep every
  // fixture path comparison on that resolved form.
  const resolvedRepo = realpathSync(repo);
  const home = path.join(dir, "home");
  mkdirSync(home);
  const tw = path.join(dir, "tw.py");
  writeFileSync(tw, FAKE_TW);
  chmodSync(tw, 0o755);
  return {
    dir, repo: resolvedRepo, home, tw,
    state: path.join(dir, "state.json"),
    twlog: path.join(dir, "tw-calls.jsonl"),
    session: "s-" + path.basename(dir),
  };
}

// ---- transcript builders (pinned observed shapes; E1-E3 ground truth) ----
const askEntry = (id, questions, name = "mcp__RepoPromptCE__ask_user") => ({
  type: "assistant",
  message: { content: [{ type: "tool_use", id, name, input: { questions } }] },
});
const resultEntry = (id, content, isError = false) => ({
  type: "user",
  message: {
    content: [{ type: "tool_result", tool_use_id: id, ...(isError ? { is_error: true } : {}), content }],
  },
});
const fenced = (obj) => [{ type: "text", text: "```json\n" + JSON.stringify(obj) + "\n```" }];
const humanText = (text) => ({ type: "user", message: { content: text } }); // plain string content
const humanBlock = (text, extra = {}) => ({ type: "user", ...extra, message: { content: [{ type: "text", text }] } });
const asstText = (text) => ({ type: "assistant", message: { content: [{ type: "text", text }] } });
const readTool = (id) => ({
  type: "assistant",
  message: { content: [{ type: "tool_use", id, name: "Read", input: { file_path: "/tmp/x" } }] },
});

function transcript(fx, entries) {
  const p = path.join(fx.dir, `t-${Math.random().toString(36).slice(2)}.jsonl`);
  writeFileSync(p, entries.map((e) => JSON.stringify(e)).join("\n") + "\n");
  return p;
}

// Signature formula mirror (ASCII test data; casefold == toLowerCase here):
// sha256(session_id + casefold(" ".join(ask_text.split())))
const SIG = (session, text) =>
  createHash("sha256").update(session + text.split(/\s+/).join(" ").trim().toLowerCase()).digest("hex");

function hook(fx, payload, { twMode, twGiven = true, chmodState, env = {} } = {}) {
  const e = {
    PATH: process.env.PATH,
    HOME: fx.home,
    DECISION_FILING_STATE: fx.state,
    FAKE_TW_LOG: fx.twlog,
    ...(twGiven ? { DECISION_FILING_TW: fx.tw } : {}),
    ...(twMode ? { FAKE_TW_MODE: twMode } : {}),
    ...(chmodState ? { FAKE_TW_CHMOD_STATE: "1" } : {}),
    ...env,
  };
  if (e.DECISION_FILING_STATE === undefined) delete e.DECISION_FILING_STATE;
  return spawnSync("python3", [SCRIPT], {
    input: typeof payload === "string" ? payload : JSON.stringify(payload),
    encoding: "utf8",
    env: e,
    cwd: fx.dir,
  });
}

const pay = (fx, { transcriptPath, cwd, session } = {}) => ({
  hook_event_name: "SessionEnd",
  session_id: session ?? fx.session,
  transcript_path: transcriptPath,
  cwd: cwd ?? fx.repo,
  // reason intentionally omitted: any (or no) reason files (spec S-001)
});

const calls = (fx) => {
  try {
    return readFileSync(fx.twlog, "utf8").split("\n").filter(Boolean).map((l) => JSON.parse(l));
  } catch {
    return [];
  }
};
const logLines = (fx) => {
  try {
    return readFileSync(path.join(fx.repo, ".agents/decisions-pending.log"), "utf8")
      .split("\n").filter(Boolean).map((l) => JSON.parse(l));
  } catch {
    return [];
  }
};
const stateRows = (fx) => {
  try {
    return JSON.parse(readFileSync(fx.state, "utf8")).rows;
  } catch {
    return null;
  }
};

// =====================================================================
// S-001 — unanswered ask at SessionEnd in a tracked repo files exactly one item
// =====================================================================

test("S-001 unanswered ask files one item: exact argv, repo cwd, write-ahead, filed+item ref, exit 0", () => {
  // Defect: any drift from the pinned CLI contract (argv shape, subprocess cwd,
  // claim-before-invoke ordering, success predicate) breaks filing silently —
  // the fake CLI rejects every non-exact invocation and records state at invoke.
  const fx = fixture();
  const t = transcript(fx, [humanText("please proceed"), askEntry("a1", [{ question: "Pick A or B?" }])]);
  const r = hook(fx, pay(fx, { transcriptPath: t }));
  assert.equal(r.status, 0, `hook exited ${r.status}: ${r.stderr}`);
  assert.equal(r.stdout, "", "filing path must stay silent on stdout");
  const cs = calls(fx);
  assert.equal(cs.length, 1, "exactly one CLI invocation");
  const c = cs[0];
  assert.deepEqual(
    c.argv,
    ["create", "--title", "Pick A or B?", "--type", "decision", "--priority", "p3", "--body-file", c.argv[8], "--noninteractive"],
    "exact argv per spec S-001"
  );
  assert.equal(c.cwd, fx.repo, "subprocess cwd must be the gated repo root");
  assert.ok(c.body.includes(fx.session), "body carries session id");
  assert.ok(c.body.includes(fx.repo), "body Source line carries repo");
  assert.ok(c.body.includes(t), "body Source line carries transcript path");
  assert.ok(c.body.includes(SIG(fx.session, "Pick A or B?")), "body Source line carries signature");
  const atInvoke = JSON.parse(c.state_at_invoke);
  assert.equal(atInvoke.rows.length, 1);
  assert.equal(atInvoke.rows[0].status, "pending", "signature claimed (pending) BEFORE invocation");
  const rows = stateRows(fx);
  assert.equal(rows.length, 1);
  assert.equal(rows[0].status, "filed");
  assert.equal(rows[0].item_ref, "ISSUE-42");
  assert.equal(rows[0].signature, SIG(fx.session, "Pick A or B?"));
  assert.equal(logLines(fx).length, 0, "no fallback record on success");
});

test("S-001 earliest unanswered ask is the sole anchor; later asks listed in body only", () => {
  // Defect: anchoring on the earliest ask (answered or not) or filing per-ask
  // would double-file or anchor on the wrong question.
  const fx = fixture();
  const t = transcript(fx, [
    askEntry("a1", [{ question: "First question?" }]),
    askEntry("a2", [{ question: "Second question?" }]),
  ]);
  const r = hook(fx, pay(fx, { transcriptPath: t }));
  assert.equal(r.status, 0, r.stderr);
  const cs = calls(fx);
  assert.equal(cs.length, 1);
  assert.equal(cs[0].title, "First question?");
  assert.ok(cs[0].body.includes("Second question?"), "additional unanswered ask listed in body");
});

test("S-001 answered first ask anchors to the earliest UNANSWERED ask", () => {
  // Defect: anchor computed before resolution would title the filed item with
  // an ask the human already answered.
  const fx = fixture();
  const t = transcript(fx, [
    askEntry("a1", [{ question: "Answered one?" }]),
    resultEntry("a1", fenced({ answers: { q: "yes" }, timed_out: false, skipped: false })),
    askEntry("a2", [{ question: "Open one?" }]),
  ]);
  hook(fx, pay(fx, { transcriptPath: t }));
  const cs = calls(fx);
  assert.equal(cs.length, 1);
  assert.equal(cs[0].title, "Open one?");
});

test("S-001 timed-out-only ask with no later human text files", () => {
  // Defect: a timed-out ask read as answered is the primary production false
  // negative (E2/E3 core finding) — the ask dies with the transcript.
  const fx = fixture();
  const t = transcript(fx, [
    askEntry("a1", [{ question: "Timed out?" }]),
    resultEntry("a1", fenced({ answers: {}, timed_out: true, skipped: false })),
  ]);
  const r = hook(fx, pay(fx, { transcriptPath: t }));
  assert.equal(r.status, 0, r.stderr);
  assert.equal(calls(fx).length, 1);
  assert.equal(calls(fx)[0].title, "Timed out?");
});

test("S-001 parseable payload with neither answers nor skip files", () => {
  // Defect: treating 'payload parsed, nothing decisive' as resolved silences
  // asks whose result envelope is empty.
  const fx = fixture();
  const t = transcript(fx, [
    askEntry("a1", [{ question: "Empty payload?" }]),
    resultEntry("a1", fenced({ answers: {}, timed_out: false, skipped: false, elapsed_seconds: 9 })),
  ]);
  hook(fx, pay(fx, { transcriptPath: t }));
  assert.equal(calls(fx).length, 1);
});

test("S-001 structural is_error with unparseable payload files (is_error precedence)", () => {
  // Defect: unparseable-payload-resolves checked before is_error would read an
  // errored ask as answered.
  const fx = fixture();
  const t = transcript(fx, [
    askEntry("a1", [{ question: "Errored?" }]),
    resultEntry("a1", [{ type: "text", text: "total garbage" }], true),
  ]);
  hook(fx, pay(fx, { transcriptPath: t }));
  assert.equal(calls(fx).length, 1);
});

test("S-001 fallback title when questions absent: stable sorted-keys JSON, first 80 chars", () => {
  // Defect: an arbitrary/crashing extraction for non-conforming ask input makes
  // the hook unfileable exactly where transcripts are weirdest.
  const fx = fixture();
  const t = transcript(fx, [
    { type: "assistant", message: { content: [{ type: "tool_use", id: "a1", name: "ask_user", input: { b: 1, a: 2 } }] } },
  ]);
  hook(fx, pay(fx, { transcriptPath: t }));
  const cs = calls(fx);
  assert.equal(cs.length, 1);
  assert.equal(cs[0].title, '{"a": 2, "b": 1}', "sorted-keys JSON realization (python json.dumps defaults)");
});

test("S-001 hook launched from a different cwd files against the payload cwd's repo", () => {
  // Defect: gating on the hook process's own cwd makes filing depend on where
  // the runtime happened to launch the hook from.
  const fx = fixture();
  const t = transcript(fx, [askEntry("a1", [{ question: "From elsewhere?" }])]);
  // hook() already runs with cwd = fx.dir (outside the repo); payload cwd = fx.repo
  const r = hook(fx, pay(fx, { transcriptPath: t, cwd: fx.repo }));
  assert.equal(r.status, 0, r.stderr);
  assert.equal(calls(fx).length, 1);
  assert.equal(calls(fx)[0].cwd, fx.repo);
});

test("S-001 later ask added to an already-filed session is not refiled (sole anchor)", () => {
  // Defect: re-anchoring on the newest ask would refile an already-filed
  // session on every new SessionEnd.
  const fx = fixture();
  const t1 = transcript(fx, [askEntry("a1", [{ question: "Original?" }])]);
  hook(fx, pay(fx, { transcriptPath: t1 }));
  assert.equal(calls(fx).length, 1);
  const t2 = transcript(fx, [
    askEntry("a1", [{ question: "Original?" }]),
    askEntry("a2", [{ question: "Added later?" }]),
  ]);
  hook(fx, pay(fx, { transcriptPath: t2 }));
  assert.equal(calls(fx).length, 1, "earliest unanswered anchor already filed -> silent");
});

test("S-001 install.sh registers the SessionEnd entry exactly once into a clean fixture (idempotent)", () => {
  // Defect: a registration that duplicates on re-run litters settings.json and
  // double-fires the hook; dry-run prints aggregates only, so assert the real file.
  const fx = fixture();
  const tempHome = path.join(fx.dir, "installhome");
  mkdirSync(tempHome);
  const run = () =>
    spawnSync("bash", [INSTALL], { env: { PATH: process.env.PATH, HOME: tempHome }, encoding: "utf8" });
  const r1 = run();
  assert.equal(r1.status, 0, `installer failed: ${r1.stderr}`);
  const count = () => {
    const settings = JSON.parse(readFileSync(path.join(tempHome, ".claude", "settings.json"), "utf8"));
    const entries = settings.hooks?.SessionEnd ?? [];
    return entries.flatMap((e) => e.hooks ?? []).filter((h) => (h.command ?? "").includes("decision-filing.py")).length;
  };
  assert.equal(count(), 1, "SessionEnd entry present exactly once after first install");
  const r2 = run();
  assert.equal(r2.status, 0, `second installer run failed: ${r2.stderr}`);
  assert.equal(count(), 1, "second registration run adds no duplicate");
});

test("S-001 state defaults to ~/.local/state/decision-filing/state.json under HOME when env unset", () => {
  // Defect: a hardcoded or wrongly-expanded default path would escape the test
  // HOME and share state across sessions/machines.
  const fx = fixture();
  const t = transcript(fx, [askEntry("a1", [{ question: "Default path?" }])]);
  const r = hook(fx, pay(fx, { transcriptPath: t }), { env: { DECISION_FILING_STATE: undefined } }); // undefined -> dropped below
  assert.equal(r.status, 0, r.stderr);
  assert.ok(existsSync(path.join(fx.home, ".local", "state", "decision-filing", "state.json")), "default state path used");
  assert.equal(calls(fx).length, 1);
});

// =====================================================================
// S-002 — resolved or absent decision requests stay silent
// =====================================================================

const assertSilent = (fx, r) => {
  assert.equal(r.status, 0, `hook exited ${r.status}: ${r.stderr}`);
  assert.equal(r.stdout, "");
  assert.equal(calls(fx).length, 0, "no CLI invocation");
  assert.equal(logLines(fx).length, 0, "no fallback record");
  assert.ok(!existsSync(fx.state), "no state write on silent paths");
};

test("S-002 answered ask stays silent", () => {
  // Defect: filing resolved asks is the mission-breaking noise case.
  const fx = fixture();
  const t = transcript(fx, [
    askEntry("a1", [{ question: "Answered?" }]),
    resultEntry("a1", fenced({ answers: { q: "yes" }, timed_out: false, skipped: false })),
  ]);
  assertSilent(fx, hook(fx, pay(fx, { transcriptPath: t })));
});

test("S-002 consciously skipped ask stays silent", () => {
  // Defect: the r3 skipped contradiction — skip must resolve everywhere.
  const fx = fixture();
  const t = transcript(fx, [
    askEntry("a1", [{ question: "Skipped?" }]),
    resultEntry("a1", fenced({ answers: {}, timed_out: false, skipped: true })),
  ]);
  assertSilent(fx, hook(fx, pay(fx, { transcriptPath: t })));
});

test("S-002 unparseable matched non-error payload resolves -> silent", () => {
  // Defect: crashing or filing on payloads that occur unparseable in practice
  // (E3 probe) would make the hook noisy on real transcripts.
  const fx = fixture();
  const t = transcript(fx, [
    askEntry("a1", [{ question: "Weird payload?" }]),
    resultEntry("a1", [{ type: "text", text: "not json at all" }]),
  ]);
  assertSilent(fx, hook(fx, pay(fx, { transcriptPath: t })));
});

test("S-002 timed-out ask followed by plain-string human text resolves -> silent", () => {
  // Defect: rung-3 pin — a slash-prefixed answer WITH prose is human-authored;
  // missing it re-files an ask the human answered in text.
  const fx = fixture();
  const t = transcript(fx, [
    askEntry("a1", [{ question: "Then answered in text?" }]),
    resultEntry("a1", fenced({ answers: {}, timed_out: true, skipped: false })),
    humanText("/tmp is fine"),
  ]);
  assertSilent(fx, hook(fx, pay(fx, { transcriptPath: t })));
});

test("S-002 absent asks and non-decision final text stay silent", () => {
  // Defect: any firing on ordinary endings is the zero-noise violation.
  const fx = fixture();
  const t = transcript(fx, [humanText("go"), asstText("All tests pass. Summary of changes below.")]);
  assertSilent(fx, hook(fx, pay(fx, { transcriptPath: t })));
});

test("S-001/S-002 timed-out ask then bare /exit echo does NOT resolve -> files", () => {
  // Defect (E1 gap 4 false green): reading a bare command echo as a human
  // answer silences the primary case — the user exiting during an ask.
  const fx = fixture();
  const t = transcript(fx, [
    askEntry("a1", [{ question: "Exited?" }]),
    resultEntry("a1", fenced({ answers: {}, timed_out: true, skipped: false })),
    humanText("/exit"),
  ]);
  const r = hook(fx, pay(fx, { transcriptPath: t }));
  assert.equal(r.status, 0, r.stderr);
  assert.equal(calls(fx).length, 1, "bare command echo must not resolve the ask");
});

test("S-001/S-002 timed-out ask then command wrapper entry does NOT resolve -> files", () => {
  // Defect: real /exit rides inside <command- wrappers; counting it as human
  // text would silence the primary case in production.
  const fx = fixture();
  const t = transcript(fx, [
    askEntry("a1", [{ question: "Wrapped exit?" }]),
    resultEntry("a1", fenced({ answers: {}, timed_out: true, skipped: false })),
    humanBlock("<command-message>exit</command-message>"),
  ]);
  const r = hook(fx, pay(fx, { transcriptPath: t }));
  assert.equal(r.status, 0, r.stderr);
  assert.equal(calls(fx).length, 1);
});

test("S-001/S-002 timed-out ask then interrupt marker does NOT resolve -> files", () => {
  // Defect: an interrupt marker is machinery, not a human answer.
  const fx = fixture();
  const t = transcript(fx, [
    askEntry("a1", [{ question: "Interrupted?" }]),
    resultEntry("a1", fenced({ answers: {}, timed_out: true, skipped: false })),
    humanBlock("[Request interrupted by user for tool use]"),
  ]);
  const r = hook(fx, pay(fx, { transcriptPath: t }));
  assert.equal(r.status, 0, r.stderr);
  assert.equal(calls(fx).length, 1);
});

test("S-001/S-002 isMeta entry does NOT resolve -> files", () => {
  // Defect: meta/synthetic entries are not human turns; treating them as
  // answers silences real unanswered asks.
  const fx = fixture();
  const t = transcript(fx, [
    askEntry("a1", [{ question: "Meta after?" }]),
    resultEntry("a1", fenced({ answers: {}, timed_out: true, skipped: false })),
    humanBlock("I choose A", { isMeta: true }),
  ]);
  const r = hook(fx, pay(fx, { transcriptPath: t }));
  assert.equal(r.status, 0, r.stderr);
  assert.equal(calls(fx).length, 1);
});

test("S-001/S-002 isCompactSummary entry does NOT resolve -> files", () => {
  // Defect: compact-summary entries are synthetic session recaps, not human
  // turns — counting them as answers would silence the primary case in
  // compacted sessions (exactly where long asks live).
  const fx = fixture();
  const t = transcript(fx, [
    askEntry("a1", [{ question: "Compacted?" }]),
    resultEntry("a1", fenced({ answers: {}, timed_out: true, skipped: false })),
    humanBlock("The user picked option A earlier in the session.", { isCompactSummary: true }),
  ]);
  const r = hook(fx, pay(fx, { transcriptPath: t }));
  assert.equal(r.status, 0, r.stderr);
  assert.equal(calls(fx).length, 1, "compact-summary recap must not resolve the ask");
});

test("S-001/S-002 payload with timed_out AND skipped both true -> timed_out precedence, files", () => {
  // Defect: classification order matters on mixed payloads — skipped checked
  // first would read a timed-out ask as consciously skipped (silent miss).
  const fx = fixture();
  const t = transcript(fx, [
    askEntry("a1", [{ question: "Both flags?" }]),
    resultEntry("a1", fenced({ answers: {}, timed_out: true, skipped: true })),
  ]);
  const r = hook(fx, pay(fx, { transcriptPath: t }));
  assert.equal(r.status, 0, r.stderr);
  assert.equal(calls(fx).length, 1, "timed_out must win over skipped");
});

test("S-001 unparseable JSONL lines mid-transcript are skipped; the ask still files", () => {
  // Defect: a single malformed transcript line aborting the scan would make
  // the hook silently unfile on real transcripts (unparseable lines occur).
  const fx = fixture();
  const p = path.join(fx.dir, "garbled.jsonl");
  writeFileSync(
    p,
    "this line is not json\n" +
      JSON.stringify(askEntry("a1", [{ question: "Amid garbage?" }])) + "\n" +
      "{ broken\n"
  );
  const r = hook(fx, pay(fx, { transcriptPath: p }));
  assert.equal(r.status, 0, r.stderr);
  assert.equal(calls(fx).length, 1);
  assert.equal(calls(fx)[0].title, "Amid garbage?");
});

// =====================================================================
// S-003 — untracked repos stay silent
// =====================================================================

test("S-003 git repo without track-work config stays silent, no state write", () => {
  // Defect: firing where tw itself would refuse to create (no config) guarantees
  // fallback-log noise (E3 drift finding).
  const fx = fixture();
  const repo2 = path.join(fx.dir, "repo2");
  mkdirSync(repo2);
  sh("git init -b main -q", repo2);
  const t = transcript(fx, [askEntry("a1", [{ question: "Untracked?" }])]);
  assertSilent(fx, hook(fx, pay(fx, { transcriptPath: t, cwd: repo2 })));
});

test("S-003 non-git cwd stays silent, no state write", () => {
  // Defect: gating open outside git repos logs noise into a nonexistent
  // repo-root fallback path.
  const fx = fixture();
  const t = transcript(fx, [askEntry("a1", [{ question: "No git?" }])]);
  assertSilent(fx, hook(fx, pay(fx, { transcriptPath: t, cwd: fx.dir })));
});

// =====================================================================
// S-004 — filing failure leaves one durable local record and fails open
// =====================================================================

const assertOneLine = (fx, r, failureClass) => {
  assert.equal(r.status, 0, `hook must fail open (exited ${r.status}): ${r.stderr}`);
  assert.equal(r.stdout, "");
  const lines = logLines(fx);
  assert.equal(lines.length, 1, `exactly one fallback line (got ${lines.length})`);
  assert.equal(lines[0].failure_class, failureClass);
  assert.equal(lines[0].session_id, fx.session);
  assert.ok(lines[0].signature, "line carries signature");
  assert.ok(lines[0].title, "line carries title");
  assert.ok(lines[0].repo, "line carries repo");
  assert.ok(lines[0].timestamp, "line carries timestamp");
};

test("S-004 CLI non-zero exit (even with ok:true envelope) -> nonzero_exit line, exit 0, no retry", () => {
  // Defect: envelope-first classification would misfile a nonzero exit as
  // success; retry-on-failure would spam the CLI.
  const fx = fixture();
  const t = transcript(fx, [askEntry("a1", [{ question: "Fail how?" }])]);
  assertOneLine(fx, hook(fx, pay(fx, { transcriptPath: t }), { twMode: "nonzero" }), "nonzero_exit");
  assert.equal(stateRows(fx)[0].status, "failed");
  const before = logLines(fx).length;
  hook(fx, pay(fx, { transcriptPath: t }), { twMode: "ok" });
  assert.equal(calls(fx).length, 1, "no retry after a recorded failure");
  assert.equal(logLines(fx).length, before, "no second fallback line");
});

test("S-004 stdout not exactly one JSON envelope -> no_envelope line", () => {
  // Defect: lenient stdout parsing accepts garbage as success.
  const fx = fixture();
  const t = transcript(fx, [askEntry("a1", [{ question: "Garbage out?" }])]);
  assertOneLine(fx, hook(fx, pay(fx, { transcriptPath: t }), { twMode: "no_envelope" }), "no_envelope");
});

test("S-004 ok:false envelope -> not_ok line", () => {
  // Defect: checking only exit code ignores the CLI's own failure report.
  const fx = fixture();
  const t = transcript(fx, [askEntry("a1", [{ question: "Not ok?" }])]);
  assertOneLine(fx, hook(fx, pay(fx, { transcriptPath: t }), { twMode: "not_ok" }), "not_ok");
});

test("S-004 ok:true without usable item.id -> no_item_ref line", () => {
  // Defect: a success-shaped envelope with no item ref cannot be recorded as
  // filed — dedup would then rely on a phantom record.
  const fx = fixture();
  const t = transcript(fx, [askEntry("a1", [{ question: "No ref?" }])]);
  assertOneLine(fx, hook(fx, pay(fx, { transcriptPath: t }), { twMode: "no_item_ref" }), "no_item_ref");
});

test("S-004 CLI exceeding the 20-second timeout -> timeout line, hook still exits 0", () => {
  // Defect: a hung CLI must not hang the SessionEnd hook (runtime kills hooks,
  // losing the record); the timeout must produce the durable line.
  const fx = fixture();
  const t = transcript(fx, [askEntry("a1", [{ question: "Hung?" }])]);
  const started = Date.now();
  assertOneLine(fx, hook(fx, pay(fx, { transcriptPath: t }), { twMode: "sleep" }), "timeout");
  const elapsed = Date.now() - started;
  assert.ok(elapsed < 29000, `hook must return shortly after the 20s timeout (took ${elapsed}ms)`);
});

test("S-004 no CLI anywhere in the chain -> no_cli line, zero invocations, claim-first", () => {
  // Defect: probing the real home instead of the temp HOME would run the
  // operator's installed CLI; skipping the claim would refile on retry.
  const fx = fixture();
  const t = transcript(fx, [askEntry("a1", [{ question: "No CLI?" }])]);
  const r = hook(fx, pay(fx, { transcriptPath: t }), { twGiven: false });
  assertOneLine(fx, r, "no_cli");
  assert.equal(calls(fx).length, 0, "no invocation possible without a CLI");
  assert.equal(stateRows(fx)[0].status, "failed", "claim-first: pending row terminal-failed");
  const lines = logLines(fx).length;
  hook(fx, pay(fx, { transcriptPath: t }), { twGiven: false });
  assert.equal(logLines(fx).length, lines, "no second line on rerun");
});

test("S-004 corrupt state file -> state_error line, file never overwritten, membership still honored", () => {
  // Defect: overwriting/ignoring a corrupt state file breaks dedup or destroys
  // evidence; skipping the log-membership check double-logs the same signature.
  const fx = fixture();
  const t = transcript(fx, [askEntry("a1", [{ question: "Corrupt state?" }])]);
  writeFileSync(fx.state, "not json {{{");
  const before = readFileSync(fx.state, "utf8");
  assertOneLine(fx, hook(fx, pay(fx, { transcriptPath: t }), { twMode: "ok" }), "state_error");
  assert.equal(readFileSync(fx.state, "utf8"), before, "corrupt file preserved byte-identical");
  assert.equal(calls(fx).length, 0, "no invocation on state_error");
  const lines = logLines(fx).length;
  hook(fx, pay(fx, { transcriptPath: t }), { twMode: "ok" });
  assert.equal(logLines(fx).length, lines, "log-line membership suppresses the second state_error");
});

test("S-004 failed reservation write -> state_error line, no invocation", () => {
  // Defect: proceeding to invoke without a durable claim loses the write-ahead
  // guarantee (double-file on crash); crashing outright would violate fail-open.
  const fx = fixture();
  const t = transcript(fx, [askEntry("a1", [{ question: "Unwritable state?" }])]);
  writeFileSync(fx.state, JSON.stringify({ version: 1, rows: [] }));
  chmodSync(fx.state, 0o400); // readable (membership check works), unwritable (claim fails)
  assertOneLine(fx, hook(fx, pay(fx, { transcriptPath: t }), { twMode: "ok" }), "state_error");
  assert.equal(calls(fx).length, 0, "no invocation when the claim cannot be persisted");
});

test("S-004 failed terminal write after CLI success keeps pending, writes NO fallback line", () => {
  // Defect: spec pins zero records here — a line would double-report a filed
  // item; losing pending would break dedup.
  const fx = fixture();
  const t = transcript(fx, [askEntry("a1", [{ question: "Terminal fails?" }])]);
  const r = hook(fx, pay(fx, { transcriptPath: t }), { chmodState: true });
  assert.equal(r.status, 0, r.stderr);
  assert.equal(calls(fx).length, 1, "CLI succeeded");
  assert.equal(logLines(fx).length, 0, "no extra record on a successful CLI outcome");
  const rows = stateRows(fx);
  assert.equal(rows[0].status, "pending", "pending claim preserved");
  assert.equal(rows[0].item_ref, undefined);
});

test("S-004 malformed stdin payload fails open silently", () => {
  // Defect: a non-JSON payload crashing the hook violates fail-open.
  const fx = fixture();
  const r = hook(fx, "this is not json");
  assert.equal(r.status, 0, `exited ${r.status}: ${r.stderr}`);
  assert.equal(r.stdout, "");
  assert.equal(calls(fx).length, 0);
});

test("S-004 missing transcript file fails open silently", () => {
  // Defect: a rotated/cleaned transcript path crashing the hook violates
  // fail-open at SessionEnd.
  const fx = fixture();
  const r = hook(fx, pay(fx, { transcriptPath: path.join(fx.dir, "gone.jsonl") }));
  assert.equal(r.status, 0, `exited ${r.status}: ${r.stderr}`);
  assert.equal(calls(fx).length, 0);
  assert.equal(logLines(fx).length, 0);
});

// =====================================================================
// S-005 — dedup: any recorded signature files nothing
// =====================================================================

test("S-005 filed signature suppresses refiling", () => {
  // Defect: refiling on every SessionEnd of a long-lived session spams the ledger.
  const fx = fixture();
  const t = transcript(fx, [askEntry("a1", [{ question: "Once?" }])]);
  hook(fx, pay(fx, { transcriptPath: t }));
  assert.equal(calls(fx).length, 1);
  assert.equal(stateRows(fx)[0].status, "filed");
  hook(fx, pay(fx, { transcriptPath: t }));
  assert.equal(calls(fx).length, 1, "filed signature is dedup-positive");
});

test("S-005 failed signature suppresses refiling", () => {
  // Defect: retrying a failed filing on every session end contradicts no-retry.
  const fx = fixture();
  const t = transcript(fx, [askEntry("a1", [{ question: "Failed once?" }])]);
  hook(fx, pay(fx, { transcriptPath: t }), { twMode: "not_ok" });
  assert.equal(stateRows(fx)[0].status, "failed");
  hook(fx, pay(fx, { transcriptPath: t }), { twMode: "ok" });
  assert.equal(calls(fx).length, 1, "no second invocation: failed row is dedup-positive");
});

test("S-005 pending signature (terminal-write failure) suppresses re-invocation", () => {
  // Defect: the lingering pending row is the only dedup guard when the terminal
  // write failed — re-invoking would double-file.
  const fx = fixture();
  const t = transcript(fx, [askEntry("a1", [{ question: "Pending?" }])]);
  hook(fx, pay(fx, { transcriptPath: t }), { chmodState: true });
  assert.equal(calls(fx).length, 1);
  assert.equal(stateRows(fx)[0].status, "pending");
  hook(fx, pay(fx, { transcriptPath: t }));
  assert.equal(calls(fx).length, 1, "pending row is dedup-positive even with no item ref");
});

test("S-005 fallback-log line alone (state deleted) suppresses refiling", () => {
  // Defect: log-line membership must stand alone or a wiped state file refiles
  // a failure the operator already saw.
  const fx = fixture();
  const t = transcript(fx, [askEntry("a1", [{ question: "Log only?" }])]);
  hook(fx, pay(fx, { transcriptPath: t }), { twMode: "nonzero" });
  assert.equal(logLines(fx).length, 1);
  rmSync(fx.state);
  hook(fx, pay(fx, { transcriptPath: t }), { twMode: "ok" });
  assert.equal(calls(fx).length, 1, "no second invocation: log line alone is dedup-positive");
  assert.equal(logLines(fx).length, 1, "no second line");
});

test("S-005 normalization-equivalent ask text (whitespace/case) skips", () => {
  // Defect: signature over raw text would refile the same ask re-asked with
  // different spacing or capitalization.
  const fx = fixture();
  const t1 = transcript(fx, [askEntry("a1", [{ question: "Pick  A   or B?" }])]);
  hook(fx, pay(fx, { transcriptPath: t1 }));
  assert.equal(calls(fx).length, 1);
  const t2 = transcript(fx, [askEntry("a1", [{ question: "pick a or b?" }])]);
  hook(fx, pay(fx, { transcriptPath: t2 }));
  assert.equal(calls(fx).length, 1, "whitespace-collapsed case-folded signature dedups");
});

test("S-005 distinct session ids with the same ask text both file", () => {
  // Defect: signature over ask text alone would collapse genuinely separate
  // sessions into one filing.
  const fx = fixture();
  const t = transcript(fx, [askEntry("a1", [{ question: "Same words?" }])]);
  hook(fx, pay(fx, { transcriptPath: t, session: "s-one" }));
  hook(fx, pay(fx, { transcriptPath: t, session: "s-two" }));
  assert.equal(calls(fx).length, 2);
  assert.deepEqual(stateRows(fx).map((r) => r.session_id).sort(), ["s-one", "s-two"]);
});

test("S-005 state-row membership honored even when the lock cannot be created", () => {
  // Defect: the lock-unavailable branch checking only the fallback log would
  // emit a spurious state_error line for an already-filed ask whenever the
  // state dir is transiently unwritable.
  const fx = fixture();
  const t = transcript(fx, [askEntry("a1", [{ question: "Filed earlier?" }])]);
  hook(fx, pay(fx, { transcriptPath: t }));
  assert.equal(calls(fx).length, 1);
  assert.equal(stateRows(fx)[0].status, "filed");
  rmSync(fx.state + ".lock");
  chmodSync(path.dirname(fx.state), 0o500); // no create/rename possible
  try {
    const r = hook(fx, pay(fx, { transcriptPath: t }));
    assert.equal(r.status, 0, r.stderr);
    assert.equal(calls(fx).length, 1, "state row alone suppresses even without a lock");
    assert.equal(logLines(fx).length, 0, "no spurious state_error for an already-filed signature");
  } finally {
    chmodSync(path.dirname(fx.state), 0o700);
  }
});

test("S-005 concurrent same-signature runs -> exactly one CLI invocation", () => {
  // Defect: a check-then-write split across two lock acquisitions double-files
  // when two hook processes race on one transcript (the atomic-claim pin).
  const fx = fixture();
  const t = transcript(fx, [askEntry("a1", [{ question: "Race?" }])]);
  const env = {
    PATH: process.env.PATH,
    HOME: fx.home,
    DECISION_FILING_STATE: fx.state,
    DECISION_FILING_TW: fx.tw,
    FAKE_TW_LOG: fx.twlog,
    FAKE_TW_MODE: "ok_slow",
  };
  const body = JSON.stringify(pay(fx, { transcriptPath: t }));
  const runOne = () =>
    new Promise((resolve) => {
      const p = spawn("python3", [SCRIPT], { env, cwd: fx.dir });
      p.stdin.write(body);
      p.stdin.end();
      p.on("exit", (code) => resolve(code));
    });
  return Promise.all([runOne(), runOne()]).then((codes) => {
    assert.deepEqual(codes, [0, 0], "both racers must exit 0");
    assert.equal(calls(fx).length, 1, "exactly one claim-holder invokes");
    const rows = stateRows(fx);
    assert.equal(rows.filter((r) => r.status === "filed").length, 1);
  });
});

// =====================================================================
// S-006 — shape B: text decision asks file; imperative next-step lists do not
// =====================================================================

test("S-006 genuine numbered text ask files with shape-A discipline (1. format)", () => {
  // Defect: a decision ask made in prose dying with the transcript is the
  // shape-B mission case; title/signature must follow the pinned projection.
  const fx = fixture();
  const text = "Which option?\n\n1. Cloudflare R2 - cheap\n2. Bunny CDN - fast\n\nI'd recommend 1.";
  const t = transcript(fx, [humanText("what do you suggest"), asstText(text)]);
  const r = hook(fx, pay(fx, { transcriptPath: t }));
  assert.equal(r.status, 0, r.stderr);
  const cs = calls(fx);
  assert.equal(cs.length, 1);
  assert.equal(cs[0].title, "Which option?", "title = first non-empty line");
  assert.equal(cs[0].cwd, fx.repo);
  const rows = stateRows(fx);
  assert.equal(rows[0].status, "filed");
  assert.equal(rows[0].signature, SIG(fx.session, text), "signature over the whole final text");
  assert.ok(cs[0].body.includes(t), "Source line carries transcript path");
});

test("S-006 lettered A) format files", () => {
  // Defect: grammar covering only numbered labels misses lettered options.
  const fx = fixture();
  const t = transcript(fx, [
    humanText("choose"),
    asstText("Choose:\n\nA) R2\nB) Bunny\n\nI recommend B."),
  ]);
  const r = hook(fx, pay(fx, { transcriptPath: t }));
  assert.equal(r.status, 0, r.stderr);
  assert.equal(calls(fx).length, 1);
  assert.equal(calls(fx)[0].title, "Choose:");
});

test("S-006 bold **A.** labels and decision-verb context file", () => {
  // Defect: unbalanced/bold label handling rejects whole-line-bold options that
  // occur in real replies.
  const fx = fixture();
  const t = transcript(fx, [
    asstText("Decision needed on storage:\n\n**A.** R2\n**B.** Bunny\n\nRecommended: B"),
  ]);
  const r = hook(fx, pay(fx, { transcriptPath: t }));
  assert.equal(r.status, 0, r.stderr);
  assert.equal(calls(fx).length, 1);
  assert.equal(calls(fx)[0].title, "Decision needed on storage:");
});

test("S-006 segmentation: any tool_result closes the segment; title = the closing ask's first line", () => {
  // Defect: joining the whole agentic turn would title the item with narration
  // instead of the decision ask.
  const fx = fixture();
  const t = transcript(fx, [
    asstText("Let me check the file first."),
    readTool("r1"),
    resultEntry("r1", [{ type: "text", text: "file contents" }]),
    asstText("Which do you want?\n\n1. X\n2. Y\n\nI recommend 1."),
  ]);
  const r = hook(fx, pay(fx, { transcriptPath: t }));
  assert.equal(r.status, 0, r.stderr);
  const cs = calls(fx);
  assert.equal(cs.length, 1);
  assert.equal(cs[0].title, "Which do you want?");
});

test("S-006 multiline 'Recommended next steps' action list stays silent", () => {
  // Defect: E3 lane-3 counterexample — the imperative action list with header
  // marker and 'optional' must not file (marker precedes run; no context).
  const fx = fixture();
  const t = transcript(fx, [
    asstText("Done. Recommended next steps:\n1. Install optional dependencies\n2. Run tests"),
  ]);
  assertSilent(fx, hook(fx, pay(fx, { transcriptPath: t })));
});

test("S-006 one-line 'Recommended next steps' form stays silent", () => {
  // Defect: a lenient per-fragment matcher would see '1) ...' inline and fire.
  const fx = fixture();
  const t = transcript(fx, [
    asstText("Done. Recommended next steps: 1) install optional deps 2) run tests"),
  ]);
  assertSilent(fx, hook(fx, pay(fx, { transcriptPath: t })));
});

test("S-006 marker in window but no decision context stays silent", () => {
  // Defect: recommendation language alone (no ? / decision verb) describes
  // plans, not open decisions — the marker is real ('Recommended'), so only
  // the missing context can keep this silent.
  const fx = fixture();
  const t = transcript(fx, [asstText("Plan:\n\n1. Do X\n2. Do Y\n\nRecommended: 1.")]);
  assertSilent(fx, hook(fx, pay(fx, { transcriptPath: t })));
});

test("S-006 decision context but marker only BEFORE the run stays silent", () => {
  // Defect: a marker before the options is a header, not an in-run recommendation.
  const fx = fixture();
  const t = transcript(fx, [asstText("I recommend one of these:\n\n1. X\n2. Y")]);
  assertSilent(fx, hook(fx, pay(fx, { transcriptPath: t })));
});

test("S-006 option run interrupted by prose is not a >=2 run -> silent", () => {
  // Defect: counting non-adjacent option lines as one run fires on scattered lists.
  const fx = fixture();
  const t = transcript(fx, [
    asstText("Which?\n\n1. X\nSome prose between\n2. Y\n\nI recommend 1."),
  ]);
  assertSilent(fx, hook(fx, pay(fx, { transcriptPath: t })));
});

test("S-006 marker 3 physical lines after the run is outside the window -> silent", () => {
  // Defect: an unbounded after-window lets distant prose arm the grammar.
  const fx = fixture();
  const t = transcript(fx, [asstText("Which?\n\n1. X\n2. Y\n\n\nI recommend 1.")]);
  assertSilent(fx, hook(fx, pay(fx, { transcriptPath: t })));
});

test("S-006 verb inside a larger word does not count as context; 'optional' is not 'option'", () => {
  // Defect: substring verb matching arms the grammar on ordinary prose — with a
  // REAL marker in the window and no '?', only the 'optional' != 'option' word
  // boundary keeps this silent (the E3 pin).
  const fx = fixture();
  const t = transcript(fx, [
    asstText("Sorting the optional dependencies\n\n1. X\n2. Y\n\nRecommended: 1."),
  ]);
  assertSilent(fx, hook(fx, pay(fx, { transcriptPath: t })));
});

test("S-006 multi-digit labels (10. and (10)) form valid runs -> files", () => {
  // Defect: single-digit-only grammar rejects long option lists (10+ items).
  const fx = fixture();
  const t1 = transcript(fx, [asstText("Which?\n\n10. X\n11. Y\n\nI recommend 10.")]);
  const r1 = hook(fx, pay(fx, { transcriptPath: t1 }));
  assert.equal(r1.status, 0, r1.stderr);
  assert.equal(calls(fx).length, 1);
  const fx2 = fixture();
  const t2 = transcript(fx2, [asstText("Which?\n\n(10) X\n(11) Y\n\nRecommended: 10")]);
  const r2 = hook(fx2, pay(fx2, { transcriptPath: t2 }));
  assert.equal(r2.status, 0, r2.stderr);
  assert.equal(calls(fx2).length, 1);
});

test("S-006 accepted precision cost: marker inside a bullet + decision verb elsewhere files", () => {
  // Documents the pinned boundary (oracle lane-1 note): an action list whose
  // bullet contains 'recommended' AND whose prose carries a decision verb
  // files. Pinning it keeps the accepted cost visible instead of accidental.
  const fx = fixture();
  const t = transcript(fx, [
    asstText("Plan for the release - pick the order:\n1. Ship the recommended defaults\n2. Run tests"),
  ]);
  const r = hook(fx, pay(fx, { transcriptPath: t }));
  assert.equal(r.status, 0, r.stderr);
  assert.equal(calls(fx).length, 1);
});

test("S-006 shape B only fires when shape A found nothing: unanswered ask wins over text ask", () => {
  // Defect: double-filing (one per shape) or shape-B precedence would file two
  // items for one session.
  const fx = fixture();
  const t = transcript(fx, [
    humanText("hi"),
    askEntry("a1", [{ question: "Unanswered tool ask?" }]),
    asstText("Also, which?\n\n1. X\n2. Y\n\nI recommend 1."),
  ]);
  const r = hook(fx, pay(fx, { transcriptPath: t }));
  assert.equal(r.status, 0, r.stderr);
  const cs = calls(fx);
  assert.equal(cs.length, 1, "exactly one filing");
  assert.equal(cs[0].title, "Unanswered tool ask?", "shape A anchors when present");
});
