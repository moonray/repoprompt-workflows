# Plan: decision-filing (keryx#49) — revision 3

Base: `backlog/49-decision-filing-hook` (E2 checkpoint `2ee082d`; this r3 commit is the new contract commit). Spec: `docs/spec/decision-filing.md` (r3). E1+E2 evidence in `docs/progress/backlog-49-loop.md` carries forward (family facts, CLI contract, transcript ground truth).

## Tasks (ordered)

1. **Re-verify cheaply**: branch/HEAD; the tw CLI surface lines; ci-push-gate state pattern (all recorded in the progress doc — confirm unchanged).
2. **Implement `decision-filing.py`** per spec r3:
   - Payload: `session_id`, `transcript_path`, `cwd`, `reason` (reason not gating).
   - Repo gate: track-work config detection; non-repo/untracked → exit 0 silent.
   - Transcript: tolerant JSONL read; collect (i) every ask tool_use with its position and input, (ii) every tool_result with `tool_use_id` + success classification (`timed_out`, `is_error`, parsed `skipped`), (iii) human text turns (exclusions per the Transcript model).
   - **Shape A**: an ask is unanswered iff no successful matching tool_result appears later in the file. Earliest unanswered ask anchors title (first question ≤80 chars) + signature; body lists any others.
   - **Shape B** (only if zero unanswered shape-A asks): final assistant text = assistant entries after the last human text turn / successful ask answer, concatenated. Option-line regex: `^[ \t]*(?:\*{0,2}\(?[a-z][).\s]|\d+[).])[ \t]+` requiring ≥2 CONSECUTIVE matches; recommendation lexicon: `/recommend|suggested|prefer/i` within two lines of the block; decision context: `?` before the block OR `/decide|decision|choose|pick|option/i` in the message. S-006(b) must fail this.
   - Signature: sha256(session_id + casefold(whitespace-collapse(ask text))).
   - Dedup: state (`$DECISION_FILING_STATE` else `~/.local/state/decision-filing/state.json`, flock sidecar) — ANY of `pending|filed|failed` dedup-positive; fallback-log lines dedup-positive.
   - **Write-ahead**: record `pending` before invoking; invoke `python3 <tw> create --title <t> --type decision --priority p3 --body-file <tmp> --noninteractive` (20s timeout); single-JSON-envelope `ok:true` → `filed` + item ref; else `failed` + append one JSON line to `<repo>/.agents/decisions-pending.log`.
   - CLI resolution: `$DECISION_FILING_TW` → `~/.claude/skills/track-work/scripts/tw.py` → `~/.agents/skills/track-work/scripts/tw.py`; none → fallback record + exit 0.
   - Whole main fails-open; no stdout on quiet paths.
3. **Tests (`decision-filing.test.mjs`)**: S-001 (unanswered ask; timed_out-only ask; ask followed by unrelated human text; multiple asks → one filing, earliest anchors), S-002 (answered; skipped), S-003 (untracked/non-repo), S-004 (CLI failure → one log line, exit 0; timeout → same), S-005 (pending/filed/failed/fallback-line all skip), S-006 (genuine text ask files; "Recommended next steps:" action list does not). Fabricated transcripts in the pinned JSONL shape; fake `tw` via `$DECISION_FILING_TW` capturing invocations; state via `$DECISION_FILING_STATE`; exact-outcome asserts (invocation count/args, log contents, stdout emptiness, exit codes). Name the defect each test catches.
4. **Wire-up**: install.sh `regs` SessionEnd entry; README Scripts row + runtime-support note + fallback-log gitignore-policy note.
5. **Verify**: `node --test .agents/hooks/decision-filing.test.mjs`; `node --test .agents/hooks/*.test.mjs` (full hooks suite green); `scripts/install.sh --dry-run`; **test-quality skill invocation after the last test edit** (mandatory); record all outputs verbatim.

## Risks / rollback

Over-filing → two-shape conservative detection + S-002/S-006 guards; crashed hook → fails open; double-file on ambiguous CLI outcome → write-ahead + no-retry. Branch-local; revert per concern.

First safe task: 1 (reads only).
