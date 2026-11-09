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
        self.stub = self.tmp_path / "stub_probe.py"
        self.stub.write_text(STUB_PROBE)
        self.stub.chmod(0o755)

    def _fork_env(self):
        # Safety precondition, not the oracle: without the stub seam the fork
        # would invoke the real `claude` binary. Two independent guards:
        # (a) PATH is stripped to system dirs + the stub dir, so a seam-less
        #     fork cannot resolve `claude` at all (Popen fails, probe errors,
        #     zero model calls);
        # (b) the code seam must be present (checked against the code
        #     expression, not the provenance header that names it).
        fork_text = FORK.read_text()
        self.assertIn(
            'os.environ.get("SKILL_EVAL_CLAUDE_BIN"', fork_text,
            "fork lacks the stub seam code; refusing to trust PATH guard alone")
        env = dict(os.environ)
        env["SKILL_EVAL_CLAUDE_BIN"] = str(self.stub)
        env["SKILL_EVAL_EVIDENCE_DIR"] = str(self.evidence_dir)
        env["PATH"] = "/usr/bin:/bin:" + str(self.tmp_path)
        return env

    def _run_fork(self, queries, timeout=20):
        eval_set = self.tmp_path / "set.json"
        eval_set.write_text(
            json.dumps([{"query": q, "should_trigger": True} for q in queries]))
        skill_dir = self.tmp_path / "skill"
        skill_dir.mkdir(exist_ok=True)
        (skill_dir / "SKILL.md").write_text(
            "---\nname: demo\ndescription: a demo skill for tests\n---\n\n# demo\n")
        return subprocess.run(
            [sys.executable, str(FORK),
             "--eval-set", str(eval_set), "--skill-path", str(skill_dir),
             "--num-workers", "2", "--runs-per-query", "1",
             "--timeout", str(timeout)],
            capture_output=True, text=True, cwd=REPO_ROOT,
            env=self._fork_env(), timeout=120)

    def test_concurrent_probes_stage_into_disjoint_private_roots(self):
        proc = self._run_fork(["alpha probe", "beta probe"])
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
        self.assertIn("default: 150", proc.stdout)


if __name__ == "__main__":
    unittest.main()
