#!/usr/bin/env python3
"""decision-filing.py — SessionEnd hook (keryx#49; spec docs/spec/decision-filing.md r4).

When a session ends carrying an unanswered decision request — an ask_user-style
tool ask (shape A), or a decision ask in the session's final assistant text
(shape B) — file it as a track-work `type:decision` item via the tw CLI. Fails
open everywhere; silent on quiet paths. Dedup by session+ask signature behind a
write-ahead claim (flock-serialized); any filing failure appends exactly one
durable record to <repo>/.agents/decisions-pending.log and never retries.

Transcript model, resolution predicate, shape-B grammar and regexes, state and
fallback contracts are pinned in the spec; this file is their realization.
"""
import fcntl
import hashlib
import json
import os
import re
import subprocess
import sys
import tempfile
from datetime import datetime, timezone

ASK_TOOL_NAMES = {"mcp__RepoPromptCE__ask_user", "ask_user", "AskUserQuestion"}
STATE_DEFAULT = "~/.local/state/decision-filing/state.json"
FALLBACK_REL = os.path.join(".agents", "decisions-pending.log")
CONFIG_REL = os.path.join(".agents", "track-work.config.md")
CLI_CHAIN = ("~/.claude/skills/track-work/scripts/tw.py", "~/.agents/skills/track-work/scripts/tw.py")
CLI_TIMEOUT = 20
TITLE_MAX = 80
FALLBACK_ASK_MAX = 200

# Shape-B grammar (spec S-006; flags pinned in plan T2: option line via
# re.match per line — no MULTILINE; marker/verb via re.search; all IGNORECASE).
OPTION_RE = re.compile(
    r"^[ \t]*(?:\*\*(?:\((?:[A-Za-z]|\d+)\)|[A-Za-z][).]|\d+[).])\*\*"
    r"|(?:\((?:[A-Za-z]|\d+)\)|[A-Za-z][).]|\d+[).]))[ \t]+\S",
    re.IGNORECASE,
)
MARKER_RE = re.compile(r"\b(?:recommend(?:ed|s|ation)?|suggested|prefer(?:red)?)\b", re.IGNORECASE)
VERB_RE = re.compile(r"\b(?:decide|decision|choose|pick|option)s?\b", re.IGNORECASE)
ECHO_RE = re.compile(r"^/[A-Za-z0-9:_-]+$")


def now_iso():
    return datetime.now(timezone.utc).isoformat()


# ---------------------------------------------------------------- transcript

def blocks(entry):
    msg = entry.get("message") if isinstance(entry, dict) else None
    content = msg.get("content") if isinstance(msg, dict) else None
    if isinstance(content, str):
        return [{"type": "text", "text": content}]
    if isinstance(content, list):
        return content
    return []


def result_text(block):
    c = block.get("content")
    if isinstance(c, str):
        return c
    if isinstance(c, list):
        return "".join(p.get("text", "") for p in c if isinstance(p, dict) and p.get("type") == "text")
    return ""


def human_text(entry):
    """Non-empty human-authored text blocks of a user entry ([] when none)."""
    if not isinstance(entry, dict) or entry.get("type") != "user":
        return []
    if entry.get("isMeta") is True or entry.get("isCompactSummary") is True:
        return []
    out = []
    for b in blocks(entry):
        if not isinstance(b, dict) or b.get("type") != "text":
            continue
        t = str(b.get("text", "")).strip()
        if not t:
            continue
        if t.startswith(("<command-", "<local-command-", "[Request interrupted")):
            continue
        if ECHO_RE.match(t):
            continue
        out.append(t)
    return out


def payload_of(block):
    """JSON object parsed from the tool_result text after one optional fence strip."""
    t = result_text(block).strip()
    if t.startswith("```"):
        nl = t.find("\n")
        if nl != -1:
            t = t[nl + 1:]
            stripped = t.rstrip()
            if stripped.endswith("```"):
                t = stripped[: stripped.rfind("```")]
    try:
        obj = json.loads(t.strip())
    except Exception:
        return None
    return obj if isinstance(obj, dict) else None


def result_resolves(block):
    """One matched-result classifier, in the plan's pinned precedence order."""
    if block.get("is_error") is True:
        return False
    p = payload_of(block)
    if p is None:  # unparseable or not an object -> resolved
        return True
    if p.get("timed_out") is True:
        return False
    if p.get("skipped") is True:
        return True
    if p.get("answers"):
        return True
    return False


def scan_transcript(path):
    """Single tolerant JSONL pass. Returns (asks, results, human_pos, result_pos,
    asst_texts) or None when the transcript is unreadable."""
    asks, results, human_pos, asst_texts = [], [], [], []
    try:
        f = open(path, errors="replace")
    except OSError:
        return None
    with f:
        for pos, line in enumerate(f):
            try:
                e = json.loads(line)
            except Exception:
                continue
            if not isinstance(e, dict):
                continue
            for b in blocks(e):
                if not isinstance(b, dict):
                    continue
                if b.get("type") == "tool_use" and b.get("name") in ASK_TOOL_NAMES:
                    inp = b.get("input")
                    asks.append({
                        "pos": pos,
                        "id": b.get("id"),
                        "input": inp if isinstance(inp, dict) else {},
                    })
                elif b.get("type") == "tool_result":
                    results.append({"pos": pos, "tuid": b.get("tool_use_id"), "block": b})
            if e.get("type") == "user":
                if human_text(e):
                    human_pos.append(pos)
            elif e.get("type") == "assistant":
                for b in blocks(e):
                    if isinstance(b, dict) and b.get("type") == "text" and str(b.get("text", "")).strip():
                        asst_texts.append((pos, str(b.get("text", ""))))
    result_pos = {r["pos"] for r in results}
    return asks, results, human_pos, result_pos, asst_texts


def ask_resolved(ask, results, human_pos):
    """Spec's unified predicate: Result-resolved OR Human-resolved (rung 3)."""
    a_id = ask.get("id")
    if a_id:
        for r in results:
            if r["tuid"] == a_id and r["pos"] > ask["pos"] and result_resolves(r["block"]):
                return True
    return any(p > ask["pos"] for p in human_pos)


def ask_text_and_title(ask):
    """Ask text (joined questions or sorted-keys JSON fallback) + title."""
    inp = ask["input"]
    qs = inp.get("questions") if isinstance(inp.get("questions"), list) else None
    strs = []
    if qs:
        for q in qs:
            if isinstance(q, dict) and isinstance(q.get("question"), str) and q["question"]:
                strs.append(q["question"])
    if strs:
        first = qs[0].get("question") if isinstance(qs[0], dict) else ""
        return " · ".join(strs), (first or "")[:TITLE_MAX]
    fallback = json.dumps(inp, sort_keys=True)[:FALLBACK_ASK_MAX]
    return fallback, fallback[:TITLE_MAX]


def signature_of(session_id, ask_text):
    norm = " ".join(ask_text.split()).casefold()
    return hashlib.sha256((session_id + norm).encode("utf-8")).hexdigest()


# ------------------------------------------------------------------ shape B

def final_assistant_text(asst_texts, human_pos, result_pos):
    boundaries = set(human_pos) | set(result_pos)
    b = max(boundaries) if boundaries else -1
    return "\n".join(t for (p, t) in asst_texts if p > b)


def shape_b_fires(text):
    """Maximal option runs; fire iff one run has >=2 options, a marker in or
    within 2 physical lines after the run, and decision context."""
    if not text.strip():
        return False
    lines = text.split("\n")
    flags = [bool(OPTION_RE.match(l)) for l in lines]
    n = len(lines)
    i = 0
    while i < n:
        if not flags[i]:
            i += 1
            continue
        j = i
        while j + 1 < n and (flags[j + 1] or lines[j + 1].strip() == ""):
            j += 1
        last = j
        while last > i and not flags[last]:
            last -= 1
        count = sum(1 for k in range(i, last + 1) if flags[k])
        if count >= 2:
            window = "\n".join(lines[i:last + 1] + lines[last + 1:last + 3])
            if MARKER_RE.search(window):
                before = "\n".join(lines[:i])
                if "?" in before or VERB_RE.search(text):
                    return True
        i = j + 1
    return False


# ------------------------------------------------------- state / fallback log

def state_path():
    return os.environ.get("DECISION_FILING_STATE") or os.path.expanduser(STATE_DEFAULT)


def fallback_path(root):
    return os.path.join(root, FALLBACK_REL)


def log_signatures(root):
    try:
        f = open(fallback_path(root), errors="replace")
    except OSError:
        return set()
    with f:
        sigs = set()
        for line in f:
            try:
                rec = json.loads(line)
            except Exception:
                continue
            if isinstance(rec, dict) and rec.get("signature"):
                sigs.add(rec["signature"])
        return sigs


def append_fallback(root, session_id, signature, title, failure_class):
    rec = {
        "timestamp": now_iso(),
        "session_id": session_id,
        "signature": signature,
        "title": title,
        "repo": root,
        "failure_class": failure_class,
    }
    try:
        os.makedirs(os.path.dirname(fallback_path(root)), exist_ok=True)
        with open(fallback_path(root), "a") as f:
            f.write(json.dumps(rec) + "\n")
    except OSError:
        pass  # the durable record itself is unavailable — nothing left to do


def read_rows(path):
    try:
        with open(path) as f:
            data = json.load(f)
    except FileNotFoundError:
        return []
    except Exception:
        return None  # unreadable/corrupt
    if not isinstance(data, dict) or not isinstance(data.get("rows"), list):
        return None
    return [r for r in data["rows"] if isinstance(r, dict)]


def write_rows(path, rows):
    d = os.path.dirname(path)
    if d:
        os.makedirs(d, exist_ok=True)
    with open(path, "w") as f:
        json.dump({"version": 1, "rows": rows}, f, indent=2)
        f.write("\n")


def open_lock(path):
    try:
        d = os.path.dirname(path)
        if d:
            os.makedirs(d, exist_ok=True)
        return open(path + ".lock", "a")
    except OSError:
        return None


def claim(root, path, signature, session_id, title):
    """Atomic claim: under one flock, dedup-check (state rows + fallback log)
    and persist the pending row. True = we are the claim-holder."""
    lf = open_lock(path)
    if lf is None:
        rows = read_rows(path)
        if signature in {r.get("signature") for r in (rows or [])} or signature in log_signatures(root):
            return False
        append_fallback(root, session_id, signature, title, "state_error")
        return False
    with lf:
        try:
            fcntl.flock(lf.fileno(), fcntl.LOCK_EX)
        except OSError:
            rows = read_rows(path)
            if signature in {r.get("signature") for r in (rows or [])} or signature in log_signatures(root):
                return False
            append_fallback(root, session_id, signature, title, "state_error")
            return False
        rows = read_rows(path)
        if signature in {r.get("signature") for r in (rows or [])} or signature in log_signatures(root):
            return False
        if rows is None:  # corrupt/unreadable: record, never overwrite
            append_fallback(root, session_id, signature, title, "state_error")
            return False
        rows.append({
            "signature": signature,
            "status": "pending",
            "session_id": session_id,
            "title": title,
            "repo": root,
            "updated": now_iso(),
        })
        try:
            write_rows(path, rows)
        except OSError:
            append_fallback(root, session_id, signature, title, "state_error")
            return False
        return True


def terminal_update(path, signature, status, item_ref=None):
    lf = open_lock(path)
    if lf is None:
        return
    with lf:
        try:
            fcntl.flock(lf.fileno(), fcntl.LOCK_EX)
        except OSError:
            return  # pending stays a valid dedup guard on disk
        rows = read_rows(path)
        if rows is None:
            return
        for r in rows:
            if r.get("signature") == signature:
                r["status"] = status
                r["updated"] = now_iso()
                if item_ref:
                    r["item_ref"] = item_ref
        try:
            write_rows(path, rows)
        except OSError:
            pass  # keep whatever is on disk (pending stays a valid dedup guard)


# ---------------------------------------------------------------- invocation

def resolve_cli():
    env = os.environ.get("DECISION_FILING_TW")
    if env:
        return env
    for candidate in CLI_CHAIN:
        expanded = os.path.expanduser(candidate)
        if os.path.isfile(expanded):
            return expanded
    return None


def classify(proc):
    """(failure_class, item_ref) — None class means success. Plan precedence:
    timeout | nonzero_exit | no_envelope | not_ok | no_item_ref."""
    if proc is None:
        return "timeout", None
    if proc.returncode != 0:
        return "nonzero_exit", None
    try:
        obj = json.loads(proc.stdout.strip())
    except Exception:
        return "no_envelope", None
    if not isinstance(obj, dict):
        return "no_envelope", None
    if obj.get("ok") is not True:
        return "not_ok", None
    item = obj.get("item")
    ref = item.get("id") if isinstance(item, dict) else None
    if not isinstance(ref, str) or not ref:
        return "no_item_ref", None
    return None, ref


def file_candidate(root, path, session_id, signature, title, body):
    if not claim(root, path, signature, session_id, title):
        return
    cli = resolve_cli()
    if not cli:
        append_fallback(root, session_id, signature, title, "no_cli")
        terminal_update(path, signature, "failed")
        return
    tmp = None
    try:
        fd, tmp = tempfile.mkstemp(prefix="decision-filing-", suffix=".md")
        with os.fdopen(fd, "w") as f:
            f.write(body)
        try:
            proc = subprocess.run(
                [sys.executable, cli, "create", "--title", title,
                 "--type", "decision", "--priority", "p3",
                 "--body-file", tmp, "--noninteractive"],
                cwd=root, capture_output=True, text=True, timeout=CLI_TIMEOUT,
            )
        except subprocess.TimeoutExpired:
            proc = None
        failure_class, ref = classify(proc)
        if failure_class is None:
            terminal_update(path, signature, "filed", ref)
        else:
            append_fallback(root, session_id, signature, title, failure_class)
            terminal_update(path, signature, "failed")
    finally:
        if tmp:
            try:
                os.unlink(tmp)
            except OSError:
                pass


def build_body(session_id, signature, root, transcript_path, ask_text, others, from_final_text):
    lines = ["Unanswered decision ask (session final text):" if from_final_text else "Unanswered decision ask:", ""]
    lines.append(ask_text)
    if others:
        lines.append("")
        lines.append("Additional unanswered asks in this session:")
        lines.extend("- " + o for o in others)
    lines.append("")
    lines.append("Source: session %s | signature %s | repo %s | transcript %s"
                 % (session_id, signature, root, transcript_path))
    return "\n".join(lines) + "\n"


# ---------------------------------------------------------------------- main

def main():
    payload = json.loads(sys.stdin.read())
    if not isinstance(payload, dict):
        return
    session_id = payload.get("session_id")
    transcript_path = payload.get("transcript_path")
    cwd = payload.get("cwd")
    if not isinstance(session_id, str) or not session_id:
        return
    if not isinstance(transcript_path, str) or not transcript_path or not isinstance(cwd, str) or not cwd:
        return

    # Repo gate: the CLI's own tracked-repo rule, applied to the PAYLOAD cwd.
    try:
        probe = subprocess.run(["git", "-C", cwd, "rev-parse", "--show-toplevel"],
                               capture_output=True, text=True, timeout=10)
        root = probe.stdout.strip() if probe.returncode == 0 else ""
    except Exception:
        return
    if not root or not os.path.isfile(os.path.join(root, CONFIG_REL)):
        return

    scanned = scan_transcript(transcript_path)
    if scanned is None:
        return
    asks, results, human_pos, result_pos, asst_texts = scanned

    unanswered = [a for a in asks if not ask_resolved(a, results, human_pos)]
    if unanswered:
        anchor = min(unanswered, key=lambda a: a["pos"])
        text, title = ask_text_and_title(anchor)
        others = [ask_text_and_title(a)[0] for a in unanswered if a is not anchor]
        from_final = False
    else:
        final_text = final_assistant_text(asst_texts, human_pos, result_pos)
        if not shape_b_fires(final_text):
            return
        text = final_text
        title = next((l for l in final_text.split("\n") if l.strip()), "")[:TITLE_MAX]
        others = []
        from_final = True

    signature = signature_of(session_id, text)
    body = build_body(session_id, signature, root, transcript_path, text, others, from_final)
    file_candidate(root, state_path(), session_id, signature, title, body)


if __name__ == "__main__":
    try:
        main()
    except Exception:
        pass  # fails open, silently
    sys.exit(0)
