"""Entrypoint tests for the rpw carried fork of the skill-creator eval harness.

Issue rpw#17 (eval harness isolation). Layer: provider/adapter/entrypoint —
cases either run the real fork CLI as a subprocess or assert the fork file's
provenance contract directly. No test makes a model call: probes are stubbed
via the SKILL_EVAL_CLAUDE_BIN seam (stub runners emit fake stream-json or
write evidence files), per the spec's Constraints.

Run: python3 -m unittest discover -s scripts/skill-creator-eval -p 'test_*.py'
"""
import json
import os
import re
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

FORK_DIR = Path(__file__).resolve().parent
REPO_ROOT = FORK_DIR.parents[1]
FORK = FORK_DIR / "run_eval.py"


class ProvenanceTest(unittest.TestCase):
    """S-003: the carried fork names its vendored base and divergence points.

    Defect caught: a fork copy without (or with a stale) provenance header —
    upgrade drift at vendored-refresh time becomes unauditable, and the byte
    purity of the vendored tree loses its reference point.
    """

    def test_header_names_base_commit_and_all_divergences(self):
        text = FORK.read_text()
        self.assertIn("8e9ef74", text, "provenance header must name vendored base commit")
        self.assertIn("DIVERGENCE 1 (isolation)", text)
        self.assertIn("DIVERGENCE 2 (timeout semantics)", text)
        self.assertIn("DIVERGENCE 3 (AM-17-1, real-name Skill credit)", text)
        self.assertIn("DIVERGENCE 3b (AM-17-1b, probe-env sanitization)", text)
        self.assertIn(".anthropic-skills-skill-creator", text,
                      "header must name the vendored source path")

    def test_fork_runs_from_repo_home(self):
        # Defect caught: broken carry glue — without the sys.path seam the
        # vendored `scripts.utils` import fails and the CLI never starts.
        proc = subprocess.run(
            [sys.executable, str(FORK), "--help"],
            capture_output=True, text=True, cwd=REPO_ROOT, timeout=60,
        )
        self.assertEqual(proc.returncode, 0, proc.stderr)
        self.assertIn("--eval-set", proc.stdout)


STUB_PROBE = '''#!/usr/bin/env python3
import json, os, pathlib, time
time.sleep(0.4)  # hold both concurrent probes in-flight so staging overlaps
ev = os.environ.get("SKILL_EVAL_EVIDENCE_DIR")
if ev:
    cmds = sorted(p.name for p in (pathlib.Path.cwd() / ".claude" / "commands").glob("*.md"))
    strip_watch = ("ANTHROPIC_BASE_URL", "ANTHROPIC_AUTH_TOKEN", "CLAUDECODE",
                   "DISABLE_INTERLEAVED_THINKING", "SENTINEL_KEEP")
    rec = {"cwd": os.getcwd(), "commands": cmds,
           "dit": os.environ.get("DISABLE_INTERLEAVED_THINKING", "UNSET"),
           "env_seen": {k: os.environ.get(k) for k in strip_watch},
           "env_default_prefix": sorted(
               k for k in os.environ if k.startswith("ANTHROPIC_DEFAULT_"))}
    (pathlib.Path(ev) / f"probe.{os.getpid()}.json").write_text(json.dumps(rec))
print(json.dumps({"type": "result", "subtype": "success"}), flush=True)
'''

# Multi-behavior stub for timeout-semantics tests: the fork passes the query
# via `-p <query>`; the stub branches on it. Behaviors: THINK emits only
# thinking deltas until killed (the defect-2 shape), STALL stays silent,
# TRIGGER emits a Skill tool_use naming its own staged command file, else a
# quick no-trigger result event.
STUB_BEHAVIORS = '''#!/usr/bin/env python3
import json, pathlib, sys, time

query = sys.argv[sys.argv.index("-p") + 1] if "-p" in sys.argv else ""

def emit(obj):
    print(json.dumps(obj), flush=True)

if "STALL" in query:
    time.sleep(60)
elif "THINK" in query:
    end = time.time() + 60
    i = 0
    while time.time() < end:
        emit({"type": "stream_event", "event": {"type": "content_block_delta",
              "delta": {"type": "thinking_delta", "thinking": f"pondering {i}"}}})
        i += 1
        time.sleep(0.2)
elif "TRIGGER" in query:
    clean = sorted(pathlib.Path.cwd().joinpath(".claude", "commands").glob("*.md"))[0].stem
    emit({"type": "stream_event", "event": {"type": "content_block_start",
          "content_block": {"type": "tool_use", "id": "t1", "name": "Skill"}}})
    emit({"type": "stream_event", "event": {"type": "content_block_delta",
          "delta": {"type": "input_json_delta",
                     "partial_json": json.dumps({"skill": clean})}}})
    emit({"type": "stream_event", "event": {"type": "content_block_stop"}})
elif "REALSKILL" in query:
    # DIVERGENCE 3 shape: the model invokes the skill by its REAL name
    # (globally installed via ~/.claude/skills), never the staged uuid
    # command - E1's live run measured exactly this as no_trigger.
    # (Marker must not contain "TRIGGER"/"THINK"/"STALL" - branch order.)
    emit({"type": "stream_event", "event": {"type": "content_block_start",
          "content_block": {"type": "tool_use", "id": "t1", "name": "Skill"}}})
    emit({"type": "stream_event", "event": {"type": "content_block_delta",
          "delta": {"type": "input_json_delta",
                     "partial_json": json.dumps({"skill": "demo"})}}})
    emit({"type": "stream_event", "event": {"type": "content_block_stop"}})
elif "FOREIGN" in query:
    # foreign skill whose name is a SUPERSTRING of the probe name "demo":
    # substring credit would wrongly credit it; exact equality must not.
    emit({"type": "stream_event", "event": {"type": "content_block_start",
          "content_block": {"type": "tool_use", "id": "t1", "name": "Skill"}}})
    emit({"type": "stream_event", "event": {"type": "content_block_delta",
          "delta": {"type": "input_json_delta",
                     "partial_json": json.dumps({"skill": "demo-pro"})}}})
    emit({"type": "stream_event", "event": {"type": "content_block_stop"}})
elif "MSGSKILL" in query:
    # live-observed shape (E1 T5 capture + E2 T8): the tool_use arrives in
    # a full assistant message; the stream-event credit path never fires.
    # (Marker must not contain REALSKILL/TRIGGER/THINK/STALL - branch order.)
    emit({"type": "assistant", "message": {"content": [
        {"type": "tool_use", "id": "t1", "name": "Skill",
         "input": {"skill": "demo"}}]}})
else:
    emit({"type": "result", "subtype": "success"})
'''


def _write_stub(path, text):
    path.write_text(text)
    path.chmod(0o755)
    return path


def _stub_fork_env(stub):
    # Safety precondition, not the oracle: without the stub seam the fork
    # would invoke the real `claude` binary. Two independent guards:
    # (a) PATH is stripped to system dirs + the tmp dir, so a seam-less
    #     fork cannot resolve `claude` at all (Popen fails, probe errors,
    #     zero model calls);
    # (b) the code seam must be present (checked against the code
    #     expression, not the provenance header that names it).
    fork_text = FORK.read_text()
    assert 'os.environ.get("SKILL_EVAL_CLAUDE_BIN"' in fork_text, \
        "fork lacks the stub seam code; refusing to run (would call real claude)"
    env = dict(os.environ)
    env["SKILL_EVAL_CLAUDE_BIN"] = str(stub)
    env["PATH"] = "/usr/bin:/bin:" + str(stub.parent)
    return env


def _run_fork_cli(tmp_path, stub, queries, timeout=20, evidence_dir=None,
                  extra_env=None):
    eval_set = tmp_path / "set.json"
    eval_set.write_text(
        json.dumps([{"query": q, "should_trigger": True} for q in queries]))
    skill_dir = tmp_path / "skill"
    skill_dir.mkdir(exist_ok=True)
    (skill_dir / "SKILL.md").write_text(
        "---\nname: demo\ndescription: a demo skill for tests\n---\n\n# demo\n")
    env = _stub_fork_env(stub)
    if evidence_dir is not None:
        env["SKILL_EVAL_EVIDENCE_DIR"] = str(evidence_dir)
    if extra_env:
        env.update(extra_env)
    return subprocess.run(
        [sys.executable, str(FORK),
         "--eval-set", str(eval_set), "--skill-path", str(skill_dir),
         "--num-workers", "2", "--runs-per-query", "1",
         "--timeout", str(timeout)],
        capture_output=True, text=True, cwd=REPO_ROOT, env=env, timeout=180)


class IsolationTest(unittest.TestCase):
    """S-001: per-probe isolated staging, driven through the real fork CLI
    with a stub probe runner (no model calls).

    Defect caught: regression to the vendored shared-root staging — with a
    shared .claude/commands the model can pick a sibling probe's command and
    the uuid-matching detector records a miss (the all-zero-measurements bug
    this fork exists to fix).
    """

    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.tmp_path = Path(self.tmp.name)
        self.evidence_dir = self.tmp_path / "evidence"
        self.evidence_dir.mkdir()
        self.stub = _write_stub(self.tmp_path / "stub_probe.py", STUB_PROBE)

    def test_concurrent_probes_stage_into_disjoint_private_roots(self):
        proc = _run_fork_cli(self.tmp_path, self.stub, ["alpha probe", "beta probe"],
                             evidence_dir=self.evidence_dir)
        self.assertEqual(proc.returncode, 0, proc.stderr)

        records = [json.loads(p.read_text())
                   for p in sorted(self.evidence_dir.glob("probe.*.json"))]
        self.assertEqual(len(records), 2,
                         f"expected 2 probe evidence records, got {len(records)}")
        cwds = [r["cwd"] for r in records]
        self.assertNotEqual(cwds[0], cwds[1], "probes shared a project root")
        for rec in records:
            self.assertEqual(len(rec["commands"]), 1,
                             f"probe observed sibling command(s): {rec['commands']}")
            self.assertEqual(
                str(Path(os.path.realpath(rec["cwd"])).parent),
                str(Path(os.path.realpath(tempfile.gettempdir()))),
                "probe root is not a fresh mkdtemp dir")
            self.assertEqual(rec["dit"], "1",
                             "probe env must set DISABLE_INTERLEAVED_THINKING=1")
        self.assertNotIn(str(REPO_ROOT), cwds)
        self.assertNotIn(str(Path.home()), cwds)

    def test_default_timeout_is_at_least_150s(self):
        # Defect caught: default reverting to the vendored 30s — thinking-heavy
        # probes then time out wholesale, which S-002 exists to surface.
        proc = subprocess.run(
            [sys.executable, str(FORK), "--help"],
            capture_output=True, text=True, cwd=REPO_ROOT, timeout=60)
        self.assertEqual(proc.returncode, 0, proc.stderr)
        m = re.search(r"--timeout[^\n]*?\(default: (\d+)\)", proc.stdout)
        self.assertIsNotNone(m, f"no --timeout default shown in help:\n{proc.stdout}")
        self.assertGreaterEqual(int(m.group(1)), 150,
                                "fork default timeout must be >=150s (S-002)")


class TimeoutSemanticsTest(unittest.TestCase):
    """S-002: timeout is never recorded as no-trigger; rates count completed
    probes only; summary carries timeouts; an all-timeout run exits nonzero
    with a diagnostic naming the thinking-timeout cause.

    Defect caught: the vendored timeout fallback returned False, so a
    thinking-heavy model that never emitted tool_use measured as a genuine
    no-trigger — the all-zero-measurements failure mode.
    """

    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.tmp_path = Path(self.tmp.name)
        self.stub = _write_stub(self.tmp_path / "stub_probe.py", STUB_BEHAVIORS)

    def test_thinking_probe_records_timeout_and_run_exits_nonzero(self):
        proc = _run_fork_cli(self.tmp_path, self.stub, ["THINK about a wall"],
                             timeout=3)
        self.assertNotEqual(proc.returncode, 0,
                            "all-timeout run must exit nonzero")
        self.assertIn("thinking", proc.stderr.lower())
        self.assertIn("timed out", proc.stderr.lower())
        out = json.loads(proc.stdout)
        row = out["results"][0]
        self.assertEqual(row["outcomes"], ["timeout"])
        self.assertIsNone(row["trigger_rate"])
        self.assertFalse(row["pass"])
        self.assertEqual(row["timeouts"], 1)
        self.assertEqual(out["summary"]["timeouts"], 1)
        # additive schema: pre-existing fields keep their meaning
        for field in ("query", "should_trigger", "trigger_rate", "triggers",
                      "runs", "pass"):
            self.assertIn(field, row)
        self.assertEqual(row["runs"], 1)
        self.assertEqual(row["triggers"], 0)

    def test_mixed_run_denominator_excludes_timeouts_and_exits_zero(self):
        proc = _run_fork_cli(self.tmp_path, self.stub,
                             ["plain query", "STALL forever"], timeout=3)
        self.assertEqual(proc.returncode, 0, proc.stderr)
        out = json.loads(proc.stdout)
        by_query = {r["query"]: r for r in out["results"]}
        plain = by_query["plain query"]
        stalled = by_query["STALL forever"]
        self.assertEqual(plain["outcomes"], ["no_trigger"])
        self.assertEqual(plain["trigger_rate"], 0.0)
        # should_trigger=True with rate 0.0 -> fail; the stalled sibling does
        # not leak into this query's denominator
        self.assertFalse(plain["pass"])
        self.assertEqual(stalled["outcomes"], ["timeout"])
        self.assertIsNone(stalled["trigger_rate"])
        self.assertFalse(stalled["pass"])
        self.assertEqual(out["summary"]["timeouts"], 1)

    def test_trigger_outcome_recorded_for_skill_tool_use(self):
        proc = _run_fork_cli(self.tmp_path, self.stub, ["TRIGGER please"],
                             timeout=10)
        self.assertEqual(proc.returncode, 0, proc.stderr)
        out = json.loads(proc.stdout)
        row = out["results"][0]
        self.assertEqual(row["outcomes"], ["trigger"])
        self.assertEqual(row["trigger_rate"], 1.0)
        self.assertEqual(row["triggers"], 1)
        self.assertTrue(row["pass"])


class RealNameCreditTest(unittest.TestCase):
    """AM-17-1 / S-005: the detector credits a real-name Skill invocation
    whose skill name equals the probe skill's name (global-install shadowing
    makes real-name triggering the workspace norm), and does not credit a
    foreign skill - not even one whose name contains the probe name.

    Defect caught: E1's live run - probes genuinely invoked
    Skill {"skill": "bot-wall"} against the globally installed skill but
    measured no_trigger because only the staged uuid command was credited.
    """

    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.tmp_path = Path(self.tmp.name)
        self.stub = _write_stub(self.tmp_path / "stub_probe.py", STUB_BEHAVIORS)

    def test_real_name_skill_invocation_credits_trigger(self):
        proc = _run_fork_cli(self.tmp_path, self.stub,
                             ["REALSKILL via global install"], timeout=10)
        self.assertEqual(proc.returncode, 0, proc.stderr)
        out = json.loads(proc.stdout)
        row = out["results"][0]
        self.assertEqual(row["outcomes"], ["trigger"])
        self.assertEqual(row["trigger_rate"], 1.0)
        self.assertEqual(row["triggers"], 1)
        self.assertTrue(row["pass"])
        self.assertIn("real-name", proc.stderr,
                      "credit-mechanism diagnostic missing from stderr")

    def test_real_name_credit_on_assistant_message_path(self):
        # The live CLI (E1 T5 capture; E2 T8 run - zero stream-path
        # diagnostics in stderr while all probes credited) reaches the
        # detector through the full assistant-message path: the credit AND
        # its stderr diagnostic must work there too.
        proc = _run_fork_cli(self.tmp_path, self.stub,
                             ["MSGSKILL via assistant message"], timeout=10)
        self.assertEqual(proc.returncode, 0, proc.stderr)
        out = json.loads(proc.stdout)
        row = out["results"][0]
        self.assertEqual(row["outcomes"], ["trigger"])
        self.assertEqual(row["triggers"], 1)
        self.assertTrue(row["pass"])
        self.assertIn("real-name", proc.stderr,
                      "credit-mechanism diagnostic missing on the live-active path")

    def test_foreign_skill_invocation_is_not_credited(self):
        # "demo-pro" is a foreign skill whose name superstrings the probe
        # name "demo": substring credit would wrongly pass this probe.
        proc = _run_fork_cli(self.tmp_path, self.stub,
                             ["FOREIGN skill called demo-pro"], timeout=10)
        self.assertEqual(proc.returncode, 0, proc.stderr)
        out = json.loads(proc.stdout)
        row = out["results"][0]
        self.assertEqual(row["outcomes"], ["no_trigger"])
        self.assertEqual(row["trigger_rate"], 0.0)
        self.assertEqual(row["triggers"], 0)
        self.assertFalse(row["pass"])
        self.assertNotIn("credited", proc.stderr)


class EnvSanitizationTest(unittest.TestCase):
    """AM-17-1b (spec Constraints): the fork sanitizes the probe environment
    itself, so a run launched from an agent session - which exports provider
    overrides - needs no out-of-band env setup.

    Defect caught: E1 T5 run-1 invalidity - ANTHROPIC_BASE_URL /
    ANTHROPIC_AUTH_TOKEN / ANTHROPIC_DEFAULT_*_MODEL leaked from the agent
    session into the probes and pointed the nested CLI at a different
    backend, invalidating the measurement.
    """

    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.tmp_path = Path(self.tmp.name)
        self.evidence_dir = self.tmp_path / "evidence"
        self.evidence_dir.mkdir()
        self.stub = _write_stub(self.tmp_path / "stub_probe.py", STUB_PROBE)

    def test_fork_strips_provider_overrides_from_probe_env(self):
        leak = {
            "ANTHROPIC_BASE_URL": "http://leak.invalid/api",
            "ANTHROPIC_AUTH_TOKEN": "leak-token",
            "ANTHROPIC_DEFAULT_SONNET_MODEL": "leak-model",
            "CLAUDECODE": "1",
            "SENTINEL_KEEP": "kept",
        }
        proc = _run_fork_cli(self.tmp_path, self.stub, ["env probe"],
                             evidence_dir=self.evidence_dir, extra_env=leak)
        self.assertEqual(proc.returncode, 0, proc.stderr)
        records = [json.loads(p.read_text())
                   for p in sorted(self.evidence_dir.glob("probe.*.json"))]
        self.assertEqual(len(records), 1)
        seen = records[0]["env_seen"]
        self.assertIsNone(seen["ANTHROPIC_BASE_URL"],
                          "fork must strip ANTHROPIC_BASE_URL from probes")
        self.assertIsNone(seen["ANTHROPIC_AUTH_TOKEN"],
                          "fork must strip ANTHROPIC_AUTH_TOKEN from probes")
        self.assertIsNone(seen["CLAUDECODE"])
        self.assertEqual(records[0]["env_default_prefix"], [],
                         "fork must strip ANTHROPIC_DEFAULT_* model overrides")
        self.assertEqual(seen["DISABLE_INTERLEAVED_THINKING"], "1")
        self.assertEqual(seen["SENTINEL_KEEP"], "kept",
                         "sanitization must not strip unrelated env")


if __name__ == "__main__":
    unittest.main()
