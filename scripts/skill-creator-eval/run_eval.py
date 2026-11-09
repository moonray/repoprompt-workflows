#!/usr/bin/env python3
# ---------------------------------------------------------------------------
# rpw carried fork - eval harness isolation (repoprompt-workflows#17)
#
# Provenance: carried from the vendored skill-creator tree at
#   .agents/skills/.anthropic-skills-skill-creator/skills/skill-creator/scripts/run_eval.py
#   (vendored base commit: 8e9ef74 of anthropics/skills)
# and diverging from that base at exactly these points:
#
#   DIVERGENCE 1 (isolation): per-probe mkdtemp project roots replace the
#     shared find_project_root() staging, so concurrent probes can never
#     observe a sibling probe's command file.
#
#   DIVERGENCE 2 (timeout semantics): probe outcomes are labeled
#     trigger / no_trigger / timeout - a probe that exhausts the per-query
#     timeout is never recorded as no_trigger; trigger rates count completed
#     probes only; the summary carries a timeouts count; an all-timeout run
#     exits nonzero with a diagnostic naming the thinking-timeout cause.
#
#   DIVERGENCE 3 (AM-17-1, real-name Skill credit): the detector also
#     credits a real-name Skill invocation whose skill basename equals the
#     probe skill's basename - install.sh symlinks rpw skills into
#     ~/.claude/skills/, so the model can invoke the real, globally
#     installed skill and the vendored uuid-only detector measured those
#     as no_trigger. Measurement caveat: real-name credit reads the
#     INSTALLED skill's description; valid when the staged candidate
#     equals the installed description (as in spec S-005), confounding
#     otherwise.
#
#   DIVERGENCE 3b (AM-17-1b, probe-env sanitization): the fork sanitizes
#     the probe environment itself - strips the provider-override variables
#     observed in agent sessions (at minimum ANTHROPIC_BASE_URL,
#     ANTHROPIC_AUTH_TOKEN, CLAUDECODE, and ANTHROPIC_DEFAULT_* model
#     overrides) and sets DISABLE_INTERLEAVED_THINKING=1 - so a
#     verification run launched from an agent session needs no
#     out-of-band env setup.
#
# Carry glue (not a behavioral divergence): the sys.path seam below makes the
# vendored `scripts` package importable from this fork's rpw-owned location,
# and the probe binary is overridable via SKILL_EVAL_CLAUDE_BIN so tests can
# stub the process layer without model calls.
#
# The vendored tree is externally managed and stays byte-identical. To
# upgrade: re-copy from the new vendored base, re-apply the marked
# divergences, and update this header's base commit.
# ---------------------------------------------------------------------------
"""Run trigger evaluation for a skill description.

Tests whether a skill's description causes Claude to trigger (read the skill)
for a set of queries. Outputs results as JSON.
"""

import argparse
import json
import os
import select
import shutil
import subprocess
import sys
import tempfile
import time
import uuid
from concurrent.futures import ProcessPoolExecutor, as_completed
from pathlib import Path

# --- rpw carry glue (not a behavioral divergence): make the vendored ---
# --- skill-creator package importable from this fork's rpw-owned path. ---
_REPO_ROOT = Path(__file__).resolve().parents[2]
_VENDORED_SKILL_CREATOR = (
    _REPO_ROOT / ".agents" / "skills" / ".anthropic-skills-skill-creator"
    / "skills" / "skill-creator"
)
if _VENDORED_SKILL_CREATOR.is_dir() and str(_VENDORED_SKILL_CREATOR) not in sys.path:
    sys.path.insert(0, str(_VENDORED_SKILL_CREATOR))

from scripts.utils import parse_skill_md


# DIVERGENCE 1 (isolation): the vendored find_project_root() that walked up
# from cwd toward $HOME to find one shared .claude/ dir is deliberately
# removed - each probe now creates its own private root (see run_single_query).


# --- DIVERGENCE 3 (AM-17-1, real-name Skill credit): global installs ---
# --- (~/.claude/skills symlinks) let the model invoke the skill by its ---
# --- real name; the detector credits that invocation like the staged ---
# --- uuid command. Comparison is exact on basenames, never a substring: ---
# --- a foreign "bot-wall-pro" must not credit "bot-wall". ---
def _skill_basename(skill_ref: str) -> str:
    return skill_ref.rsplit("/", 1)[-1]


def _real_name_skill_hit(accumulated: str, skill_name: str) -> bool:
    """True when a COMPLETE Skill tool input names exactly this probe's
    skill (basename equality). Called only on completed blocks/inputs,
    never on partial input_json_delta chunks (which may be truncated)."""
    try:
        parsed = json.loads(accumulated)
    except json.JSONDecodeError:
        return False
    if not isinstance(parsed, dict):
        return False
    invoked = parsed.get("skill")
    return (
        isinstance(invoked, str)
        and _skill_basename(invoked) == _skill_basename(skill_name)
    )


def _credit_trigger(clean_name: str, mechanism: str) -> str:
    """Stderr-only credit diagnostic (additive; no output-schema change):
    names how a trigger was credited, keyed by the probe's staged name."""
    print(f"[{clean_name}] trigger credited via {mechanism}", file=sys.stderr)
    return "trigger"


# --- DIVERGENCE 3b (AM-17-1b, probe-env sanitization): provider overrides ---
# --- observed leaking from agent sessions (E1 T5 run-1 evidence). Explicit ---
# --- list - do not add unobserved vars: normal auth (e.g. ANTHROPIC_API_KEY) ---
# --- must survive sanitization. ---
_ENV_STRIP_EXACT = frozenset({
    "ANTHROPIC_BASE_URL",
    "ANTHROPIC_AUTH_TOKEN",
    "CLAUDECODE",
})
_ENV_STRIP_PREFIX = "ANTHROPIC_DEFAULT_"


def run_single_query(
    query: str,
    skill_name: str,
    skill_description: str,
    timeout: int,
    model: str | None = None,
) -> str:
    """Run a single query and return the outcome string.

    DIVERGENCE 2 (timeout semantics): returns "trigger" | "no_trigger" |
    "timeout" — the vendored base returned a bool, so a probe that spent the
    whole timeout emitting thinking tokens was indistinguishable from a
    genuine no-trigger.

    Creates a command file in .claude/commands/ so it appears in Claude's
    available_skills list, then runs `claude -p` with the raw query.
    Uses --include-partial-messages to detect triggering early from
    stream events (content_block_start) rather than waiting for the
    full assistant message, which only arrives after tool execution.
    """
    unique_id = uuid.uuid4().hex[:8]
    clean_name = f"{skill_name}-skill-{unique_id}"
    # --- DIVERGENCE 1 (isolation): per-probe mkdtemp project root. The ---
    # --- vendored base staged every probe's command into one shared root ---
    # --- (find_project_root walking up toward $HOME), so concurrent probes ---
    # --- observed sibling command files and the uuid detector misfired. ---
    project_root = Path(tempfile.mkdtemp(prefix="skill-eval-"))
    project_commands_dir = project_root / ".claude" / "commands"
    command_file = project_commands_dir / f"{clean_name}.md"

    try:
        project_commands_dir.mkdir(parents=True, exist_ok=True)
        # Use YAML block scalar to avoid breaking on quotes in description
        indented_desc = "\n  ".join(skill_description.split("\n"))
        command_content = (
            f"---\n"
            f"description: |\n"
            f"  {indented_desc}\n"
            f"---\n\n"
            f"# {skill_name}\n\n"
            f"This skill handles: {skill_description}\n"
        )
        command_file.write_text(command_content)

        # rpw test seam (carry glue): unit tests stub the probe binary via
        # SKILL_EVAL_CLAUDE_BIN; default is the real claude CLI, unchanged.
        probe_bin = os.environ.get("SKILL_EVAL_CLAUDE_BIN", "claude")
        cmd = [
            probe_bin,
            "-p", query,
            "--output-format", "stream-json",
            "--verbose",
            "--include-partial-messages",
        ]
        if model:
            cmd.extend(["--model", model])

        # DIVERGENCE 3b (AM-17-1b, probe-env sanitization): strip the
        # provider-override variables observed leaking from agent sessions
        # (E1 T5 run-1: ANTHROPIC_BASE_URL / ANTHROPIC_AUTH_TOKEN redirected
        # the nested CLI at a different backend; ANTHROPIC_DEFAULT_*_MODEL
        # overrode its models; CLAUDECODE blocks nesting claude -p inside a
        # Claude Code session - that guard is for interactive terminal
        # conflicts; programmatic subprocess usage is safe). The fork owning
        # this means a verification run launched from an agent session needs
        # no out-of-band env setup.
        env = {
            k: v for k, v in os.environ.items()
            if k not in _ENV_STRIP_EXACT
            and not k.startswith(_ENV_STRIP_PREFIX)
        }
        # S-002 clause (set with DIVERGENCE 1's run environment): thinking-
        # heavy router models can spend the whole per-query timeout emitting
        # thinking_tokens with no tool_use.
        env["DISABLE_INTERLEAVED_THINKING"] = "1"

        process = subprocess.Popen(
            cmd,
            stdout=subprocess.PIPE,
            stderr=subprocess.DEVNULL,
            cwd=project_root,
            env=env,
        )

        triggered = False
        start_time = time.time()
        buffer = ""
        # Track state for stream event detection
        pending_tool_name = None
        accumulated_json = ""
        timed_out = False

        try:
            while time.time() - start_time < timeout:
                if process.poll() is not None:
                    remaining = process.stdout.read()
                    if remaining:
                        buffer += remaining.decode("utf-8", errors="replace")
                    break

                ready, _, _ = select.select([process.stdout], [], [], 1.0)
                if not ready:
                    continue

                chunk = os.read(process.stdout.fileno(), 8192)
                if not chunk:
                    break
                buffer += chunk.decode("utf-8", errors="replace")

                while "\n" in buffer:
                    line, buffer = buffer.split("\n", 1)
                    line = line.strip()
                    if not line:
                        continue

                    try:
                        event = json.loads(line)
                    except json.JSONDecodeError:
                        continue

                    # Early detection via stream events
                    if event.get("type") == "stream_event":
                        se = event.get("event", {})
                        se_type = se.get("type", "")

                        if se_type == "content_block_start":
                            cb = se.get("content_block", {})
                            if cb.get("type") == "tool_use":
                                tool_name = cb.get("name", "")
                                if tool_name in ("Skill", "Read"):
                                    pending_tool_name = tool_name
                                    accumulated_json = ""
                                else:
                                    return "no_trigger"

                        elif se_type == "content_block_delta" and pending_tool_name:
                            delta = se.get("delta", {})
                            if delta.get("type") == "input_json_delta":
                                accumulated_json += delta.get("partial_json", "")
                                if clean_name in accumulated_json:
                                    return _credit_trigger(clean_name, "staged uuid command")

                        elif se_type in ("content_block_stop", "message_stop"):
                            if pending_tool_name:
                                # DIVERGENCE 3 (AM-17-1): credit either the
                                # staged uuid command or a real-name Skill
                                # invocation of this probe's skill (complete
                                # input only - never a partial delta chunk).
                                if clean_name in accumulated_json:
                                    return _credit_trigger(clean_name, "staged uuid command")
                                if (pending_tool_name == "Skill"
                                        and _real_name_skill_hit(accumulated_json, skill_name)):
                                    return _credit_trigger(clean_name, "real-name Skill invocation")
                                return "no_trigger"
                            if se_type == "message_stop":
                                return "no_trigger"

                    # Fallback: full assistant message
                    elif event.get("type") == "assistant":
                        message = event.get("message", {})
                        for content_item in message.get("content", []):
                            if content_item.get("type") != "tool_use":
                                continue
                            tool_name = content_item.get("name", "")
                            tool_input = content_item.get("input", {})
                            # DIVERGENCE 3 (AM-17-1) applies to the assistant
                            # fallback too: staged uuid OR real-name credit.
                            # Live streams reach the detector HERE (E2 T8:
                            # every live credit fired on this path, zero on
                            # the stream-event path), so the mechanism
                            # diagnostic is emitted from it as well.
                            credit = None
                            if tool_name == "Skill" and isinstance(tool_input.get("skill"), str):
                                skill_ref = tool_input["skill"]
                                if clean_name in skill_ref:
                                    credit = "staged uuid command"
                                elif _skill_basename(skill_ref) == _skill_basename(skill_name):
                                    credit = "real-name Skill invocation"
                            elif tool_name == "Read" and clean_name in tool_input.get("file_path", ""):
                                credit = "Read of staged command file"
                            if credit:
                                return _credit_trigger(clean_name, credit)
                            return "no_trigger"

                    elif event.get("type") == "result":
                        return "trigger" if triggered else "no_trigger"
            else:
                # DIVERGENCE 2: the deadline expired without a terminal event.
                timed_out = True
        finally:
            # Clean up process on any exit path (return, exception, timeout)
            if process.poll() is None:
                process.kill()
                process.wait()

        # DIVERGENCE 2: a timed-out probe is a timeout, never a no-trigger.
        return "timeout" if timed_out else ("trigger" if triggered else "no_trigger")
    finally:
        # DIVERGENCE 1 (isolation): remove the whole private root; the
        # vendored base unlinked only the single command file.
        shutil.rmtree(project_root, ignore_errors=True)


def run_eval(
    eval_set: list[dict],
    skill_name: str,
    description: str,
    num_workers: int,
    timeout: int,
    runs_per_query: int = 1,
    trigger_threshold: float = 0.5,
    model: str | None = None,
) -> dict:
    """Run the full eval set and return results."""
    results = []

    with ProcessPoolExecutor(max_workers=num_workers) as executor:
        future_to_info = {}
        for item in eval_set:
            for run_idx in range(runs_per_query):
                future = executor.submit(
                    run_single_query,
                    item["query"],
                    skill_name,
                    description,
                    timeout,
                    model,
                )
                future_to_info[future] = (item, run_idx)

        query_triggers: dict[str, list[str]] = {}
        query_items: dict[str, dict] = {}
        for future in as_completed(future_to_info):
            item, _ = future_to_info[future]
            query = item["query"]
            query_items[query] = item
            if query not in query_triggers:
                query_triggers[query] = []
            try:
                query_triggers[query].append(future.result())
            except Exception as e:
                print(f"Warning: query failed: {e}", file=sys.stderr)
                # a crashed probe did not trigger (S-002 keeps outcomes tri-state)
                query_triggers[query].append("no_trigger")

    for query, triggers in query_triggers.items():
        item = query_items[query]
        should_trigger = item["should_trigger"]
        # DIVERGENCE 2 (timeout semantics): denominator counts completed
        # probes only; a query whose every probe timed out has an undefined
        # rate (null) and fails conservatively.
        timeouts = sum(1 for t in triggers if t == "timeout")
        hits = sum(1 for t in triggers if t == "trigger")
        completed = len(triggers) - timeouts
        if completed:
            trigger_rate = hits / completed
            did_pass = (trigger_rate >= trigger_threshold) if should_trigger else (trigger_rate < trigger_threshold)
        else:
            trigger_rate = None
            did_pass = False
        results.append({
            "query": query,
            "should_trigger": should_trigger,
            "trigger_rate": trigger_rate,
            "triggers": hits,
            "runs": len(triggers),
            "pass": did_pass,
            "outcomes": triggers,
            "timeouts": timeouts,
        })

    passed = sum(1 for r in results if r["pass"])
    total = len(results)
    total_timeouts = sum(r["timeouts"] for r in results)

    return {
        "skill_name": skill_name,
        "description": description,
        "results": results,
        "summary": {
            "total": total,
            "passed": passed,
            "failed": total - passed,
            # DIVERGENCE 2 (additive schema): timeout probe count.
            "timeouts": total_timeouts,
        },
    }


def main():
    # rpw: surface real argparse defaults in --help (generated, not hand-written)
    # so the raised timeout default is user-visible.
    parser = argparse.ArgumentParser(
        description="Run trigger evaluation for a skill description",
        formatter_class=argparse.ArgumentDefaultsHelpFormatter,
    )
    parser.add_argument("--eval-set", required=True, help="Path to eval set JSON file")
    parser.add_argument("--skill-path", required=True, help="Path to skill directory")
    parser.add_argument("--description", default=None, help="Override description to test")
    parser.add_argument("--num-workers", type=int, default=10, help="Number of parallel workers")
    # DIVERGENCE 1 run environment (S-002 clause): 150s floor as default -
    # the vendored 30s default expired while router models were still
    # emitting thinking tokens.
    parser.add_argument("--timeout", type=int, default=150, help="Timeout per query in seconds")
    parser.add_argument("--runs-per-query", type=int, default=3, help="Number of runs per query")
    parser.add_argument("--trigger-threshold", type=float, default=0.5, help="Trigger rate threshold")
    parser.add_argument("--model", default=None, help="Model to use for claude -p (default: user's configured model)")
    parser.add_argument("--verbose", action="store_true", help="Print progress to stderr")
    args = parser.parse_args()

    eval_set = json.loads(Path(args.eval_set).read_text())
    skill_path = Path(args.skill_path)

    if not (skill_path / "SKILL.md").exists():
        print(f"Error: No SKILL.md found at {skill_path}", file=sys.stderr)
        sys.exit(1)

    name, original_description, content = parse_skill_md(skill_path)
    description = args.description or original_description

    if args.verbose:
        print(f"Evaluating: {description}", file=sys.stderr)

    output = run_eval(
        eval_set=eval_set,
        skill_name=name,
        description=description,
        num_workers=args.num_workers,
        timeout=args.timeout,
        runs_per_query=args.runs_per_query,
        trigger_threshold=args.trigger_threshold,
        model=args.model,
    )

    if args.verbose:
        summary = output["summary"]
        print(f"Results: {summary['passed']}/{summary['total']} passed", file=sys.stderr)
        for r in output["results"]:
            status = "PASS" if r["pass"] else "FAIL"
            rate_str = f"{r['triggers']}/{r['runs']}"
            print(f"  [{status}] rate={rate_str} expected={r['should_trigger']}: {r['query'][:70]}", file=sys.stderr)

    print(json.dumps(output, indent=2))

    # DIVERGENCE 2 (timeout semantics): an all-timeout run is a failed
    # measurement, not a zero-trigger result — exit nonzero with a
    # diagnostic naming the thinking-timeout cause (spec S-002).
    probes_run = sum(r["runs"] for r in output["results"])
    if probes_run and output["summary"]["timeouts"] == probes_run:
        print(
            f"Error: all {probes_run} probes timed out - no trigger "
            "measurement was taken. A thinking-heavy model can spend the "
            "whole per-query timeout emitting thinking tokens without any "
            "tool_use; raise --timeout and keep DISABLE_INTERLEAVED_THINKING=1 "
            "(this fork sets it by default).",
            file=sys.stderr,
        )
        sys.exit(1)


if __name__ == "__main__":
    main()
