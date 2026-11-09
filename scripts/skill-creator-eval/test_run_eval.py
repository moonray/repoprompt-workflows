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

    def test_header_names_base_commit_and_both_divergences(self):
        text = FORK.read_text()
        self.assertIn("8e9ef74", text, "provenance header must name vendored base commit")
        self.assertIn("DIVERGENCE 1 (isolation)", text)
        self.assertIn("DIVERGENCE 2 (timeout semantics)", text)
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
    rec = {"cwd": os.getcwd(), "commands": cmds,
           "dit": os.environ.get("DISABLE_INTERLEAVED_THINKING", "UNSET")}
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


def _run_fork_cli(tmp_path, stub, queries, timeout=20, evidence_dir=None):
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


if __name__ == "__main__":
    unittest.main()
