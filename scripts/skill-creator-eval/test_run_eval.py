"""Entrypoint tests for the rpw carried fork of the skill-creator eval harness.

Issue rpw#17 (eval harness isolation). Layer: provider/adapter/entrypoint —
cases either run the real fork CLI as a subprocess or assert the fork file's
provenance contract directly. No test makes a model call: probes are stubbed
via the SKILL_EVAL_CLAUDE_BIN seam (stub runners emit fake stream-json or
write evidence files), per the spec's Constraints.

Run: python3 -m unittest discover -s scripts/skill-creator-eval -p 'test_*.py'
"""
import subprocess
import sys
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


if __name__ == "__main__":
    unittest.main()
