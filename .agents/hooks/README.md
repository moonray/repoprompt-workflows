# Hooks

Canonical hook scripts that enforce the rules in [`../rules/global.md`](../rules/global.md) at the tool-call lifecycle. Each `.py` is runtime-agnostic Python that reads a Claude-Code-compatible JSON payload on stdin and emits either a hard `decision: block` (a gate) or a `hookSpecificOutput.additionalContext` nudge (a reminder). The guarantee logic lives once here; each runtime registers it against its own lifecycle events.

## Scripts

| Script | Kind | Event(s) | Guarantee |
|---|---|---|---|
| `test-quality-reminder.py` | reminder + Stop gate | PostToolUse:Bash\|Skill, Stop | Records a run when a test command fires and a vet marker when the `test-quality` Skill is actually invoked (Claude Code) or explicitly attested via `--attest-vetted` (Codex — see runtime support below); at Stop, blocks if a test file was edited since the later of {last run, last vetting} — edit→run→vet→stop is allowed, edit→run→stop (vetting skipped or "applied from context") is not. |
| `spec-quality-reminder.py` | reminder | PostToolUse:edit | Nudges the matching quality skill when a spec (`docs/spec/`), a plan (`docs/plans/`), or a skill definition (`.agents/skills/**/SKILL.md`, recursive) is edited — one aggregated reminder per edit event; suppressed when the runtime reports the edit failed. Also nudges (detection-gated, #12) when a hook script (`.agents/hooks/*.py`) is edited without a spec of its own or an index-named covering spec — a hook without a spec is tracked debt; unverifiable coverage nudges. The spec-file nudge also carries the reverse-direction clause (#14): a spec edit that changes documented behavior directs the same-session check of the implementing operational docs (`.agents/slash/`, `docs/procedures/`, `docs/operations/`). |
| `spec-conformance-gate.py` | gate (block) | PostToolUse:edit | Blocks closing a spec (frontmatter `status` set to a terminal value) that has no conformance matrix; directs to the `spec-conformance` skill. |
| `delegation-reminder.py` | reminder | PostToolUse:delegation tools | Nudges independent verification when a delegated agent (`Task` / `TaskOutput` / `agent_run`) returns a report. |
| `chrome-gate.py` | gate (one-shot deny) | PreToolUse:mcp__chrome-devtools__* | Denies the session's **first** chrome-devtools MCP tool call with a reason directing to the `chrome` skill (own-app UI excepted — proceed under user-testing); every later call in the session passes silently. Fails open — a broken gate never disables browsing. |
| `ci-push-gate.py` | gate (one-shot deny) + recorder | PreToolUse:Bash, PostToolUse:Bash | On push-class commands (`git push`, `gh workflow run`, `gh release create/publish`) in repos with GitHub Actions, gated on the target the COMMAND names (`-C` retargets; foreign refspec/-R fails open): denies the FIRST push citing red CI — the remote head's failure (ls-remote-authoritative, newest-run-per-workflow) or a previously recorded pending that resolved red even behind a newer head — with failing workflows + inspect command in the reason (retry = attestation a fix is in flight; missing session identity fails open). Records pushes as CI-pending; the next gate fire on that branch resolves them. One `gh` call per push attempt, TTL-cached; state writes flock-serialized; CI-less repos, prose, and `--dry-run` exit before any network call. Optional repo-declared preflight (`.ci-gate.json`) runs the repo's own fast gate (e.g. lint+typecheck) on outgoing pushes — born from the indy "Fix flaky CI" session where 8/13 red runs were commits pushed onto green main unchecked. Fails open. |
| `model-roster-reminder.py` | reminder (detection-gated) | PostToolUse:mcp__RepoPromptCE__(app_settings\|agent_manage\|ask_oracle) | On roster/oracle tool calls, compares the `model-routing` skill's picks against the runtimes' available-model caches (`~/.codex/models_cache.json`, `~/.claude/cache/model-catalog/`); nudges ONLY when a pick is missing, a strictly newer provider generation exists, or (ask_oracle events) a lane in the just-run consultation's response reports `Failed`/`Error` — response-parsed, never probing, so every check costs zero premium tokens. Silent otherwise. Fails open. |
| `doc-freshness-reminder.py` | reminder | PostToolUse:Bash\|edit | Nudges the `document`-skill drift audit when a tracked work item is closed — shell close shapes (`tw.py`/`$TW`/`issue.sh`/`close.sh`/`gh issue close`) or a file-backend frontmatter flip to `status: closed` — so doc freshness is part of closeout, not a later user prompt. Fails open. |
| `oracle-review-reminder.py` | reminder (detection-gated, one-shot) | PostToolUse:Bash\|edit\|roster/oracle tools | At a successful `git commit`, nudges ONE oracle review pass when the session's change set is substantial (≥3 distinct non-doc files edited, or any `docs/spec`/`docs/plans/` write) and no `ask_oracle` call was observed — chat-mining showed ad-hoc sessions skip oracle unless a workflow gate forces it; this puts the trigger at the wrap-up moment. Registered on the roster/oracle matcher group but acts on `ask_oracle` names only (consult marker; any outcome counts — transport failure ≠ skip). Fails open. |
| `design-drift-reminder.py` | reminder | PostToolUse:Bash | At a successful `git commit` that changes design-bearing files (a render/serve/page/component/ui path segment, singular or plural, or a `.html`/`.css`/`.js` web artifact — outside `docs/`) while touching no design/spec surface (`DESIGN.md`, `docs/design/`, `docs/spec/`), in a repo that carries a design surface (`DESIGN.md` or `docs/design/`), nudges ONE same-commit design/spec doc check — amend the doc (`git commit --amend`) or record why not. Skip condition (stated in the nudge): skip with a stated reason when the change is genuinely design-neutral (mechanical rename, dependency bump, formatting). Fails open. |
| `spec-accuracy-reminder.py` | reminder | PostToolUse:edit | Nudges a same-session spec-accuracy check when an operational doc (`.agents/slash/*.md` runbook, `docs/procedures/*.md`, `docs/operations/*.md`) is edited in a repo with a `docs/spec/` dir — fix or flag any spec (or conformance matrix) still describing the OLD behavior, now, while the change context is fresh; silent on positively spec-less repos, READMEs, non-watched paths, and failed edits. Fills the change-time direction the sibling hooks leave open (spec-quality owns spec-edit quality, doc-freshness owns item-close audits). Fails open. |
| `decision-filing.py` | filer (fails open) | SessionEnd | When a session ends carrying an unanswered decision request — an ask_user-style tool ask left unanswered (per the resolution predicate in [`docs/spec/decision-filing.md`](../../docs/spec/decision-filing.md)), or a decision ask in the session's final assistant text (≥2 labelled options + recommendation marker + decision context) — files ONE `type:decision` track-work item via the tw CLI, and only in repos whose root carries `.agents/track-work.config.md` (the CLI's own tracked-repo rule). Dedup by session+ask signature behind a write-ahead flock claim (`~/.local/state/decision-filing/state.json`, `$DECISION_FILING_STATE` test seam); any filing failure appends exactly one durable record to `<repo>/.agents/decisions-pending.log` and never retries — the log's gitignore status is repo-owner policy. Silent on normal endings; fails open everywhere. |

### Runtime support for the test-quality Stop gate (#2)

- **Claude Code — enforced, skill marker.** PostToolUse matcher `Bash|Skill`: a real Skill-tool invocation of `test-quality` stamps the vet marker.
- **Codex — enforced, explicit attestation.** Codex routes `Stop` but emits no hook event for skill invocations, so its wiring (`.codex/hooks.json`) invokes the hook with `TQ_HOOK_RUNTIME=codex`. The vetting act is the deliberate attestation: `python3 "$(git rev-parse --show-toplevel)/.agents/hooks/test-quality-reminder.py" --attest-vetted` (honored only under that env; the Stop reason names it). On runtimes without the env, attestation is inert — a real Skill invocation stays the only path.
- **opencode — documented-unsupported.** Its Stop equivalent (`session.idle`) fires after the turn ends and cannot block; the plugin logs a reactive warn only. The absence of the gate is documented here, in the plugin mapping, and in the spec — never a silent run-only clear.

### Runtime support for the decision-filing SessionEnd hook (#49)

- **Claude Code — wired.** SessionEnd registration in `scripts/install.sh` and the manual block below; the hook is silent and needs no decision authority, so there is nothing to block.
- **Codex / opencode — not wired by this change.** Their hook adapters (`.codex/hooks.json`, the `.opencode/plugins/` package) have no session-end registration here: those adapter files are outside this change's scope, and no verified SessionEnd equivalent exists on those runtimes to register against. The script itself is runtime-agnostic Python on stdin — wiring it elsewhere later needs only a session-end event whose payload carries `session_id`, `transcript_path`, and `cwd`.
- **Fallback log policy.** `<repo>/.agents/decisions-pending.log` is the durable human/tooling pickup when filing fails; whether a repo gitignores or commits it is repo-owner policy — this change adds no ignore rules.

### Runtime support tiers (#39)

Hook changes are verified on Claude Code and Codex only, before landing; opencode and pi are best-effort (tiers defined in the root [README](../../README.md#reference)). This is a support-expectation policy, not new wiring facts: opencode's Stop equivalent (`session.idle`) fires after the turn ends and cannot block (documented above), and pi hooks are not yet supported (the root README's compatibility table records this).

## Scope: repo-scoped vs global

The `.py` scripts are invoked three ways, and that decides their scope:

- **Claude Code — global (cross-repo).** `scripts/install.sh` symlinks the scripts into `~/.claude/hooks/` and registers them in `~/.claude/settings.json`. Because that config is global, the hooks then apply in every repo.
- **Codex — global user layer + optional project layer.** Codex discovers hooks from every active config layer: `~/.codex/hooks.json` / `~/.codex/config.toml` (user level — loads for EVERY project, even untrusted ones) merges with `<repo>/.codex/hooks.json` (project level, trust-gated). `scripts/install.sh` maintains the user-level file (scripts via `$HOME/.claude/hooks/`); review/trust it once via `/hooks` after the first write. Verified live 2026-11-03: the user-level file alone fires in a brand-new repo with no project wiring — discovery → dispatch → nudge injection. The committed `.codex/hooks.json` in this repo remains for consumers who have not installed the global layer (it resolves scripts repo-relative via `git rev-parse --show-toplevel`).
- **opencode — project plugin with global fallback; package dir + config entry.** opencode 2.x loads plugin PACKAGES (directories with package.json) declared in a config `plugin` array — bare `.mjs` paths are rejected ("configured plugin path must be a directory", verified live 2026-11-03) and 2.x requires the v2 `export default Plugin.define({ id, setup })` API. The committed `.opencode/plugins/repoprompt-hooks/` package resolves scripts repo-relative first, then falls back to the global `~/.claude/hooks/` symlinks. `scripts/install.sh` appends the package path to `~/.config/opencode/opencode.jsonc`'s `plugin` array — the verified global mechanism (server hot-reloads it). Reminder hooks surface as structured warn logs — opencode has no model-visible `additionalContext` injection (see the plugin header).

### Rules-loading parity per runtime (#25)

The rules this repo installs (`~/.claude/rules` + `~/.agents/rules` symlinks) reach each runtime differently — investigated and live-verified 2026-12-21 (issue #25; method, verbatim evidence, and outcomes in `docs/progress/backlog-25-loop.md`):

- **Claude Code — reads the rules dirs natively.** Both linked homes load; nothing extra needed.
- **Codex — generated `~/.codex/AGENTS.md`.** No rules-dir mechanism (its `rules/` dir is a Starlark permission DSL, not markdown); the installer generates the one file from the same sources (#23).
- **opencode — generated `~/.config/opencode/AGENTS.md`.** opencode 2.x discovers no rules dirs (live-verified: a marker in `~/.agents/rules/` never reaches the assembled instructions; the storage `instruction_blob` table shows only the global file as a source), and the config `instructions` array hangs `opencode run` v2.2.5 on macOS (3/3 runs). Its documented global instruction file does load (live-verified) — the installer generates it, same sources and marker as Codex. Note: creating the global file supersedes opencode's `~/.claude/CLAUDE.md` fallback (documented precedence) — on a machine relying on that fallback for real content, fold that content into the rules sources first.
- **pi — generated `~/.pi/agent/AGENTS.md`.** pi loads `AGENTS.md`-family context files from the agent directory (default `~/.pi/agent`, `PI_CODING_AGENT_DIR` override), the working directory, and parents — no rules-dir discovery and no settings key for extra instruction files (pi docs, accessed 2026-12-21). The installer generates the agent-dir file (honoring `PI_CODING_AGENT_DIR` when set at install time), same sources and marker.

All three generated files carry the `repoprompt_managed: true` marker: regenerated on every installer run, never hand-edited (lessons belong in the source rules), existing foreign content without the marker is a reported CONFLICT rather than a clobber, and `--uninstall` removes exactly these files.

## Install

### Automatic (recommended)

`scripts/install.sh` symlinks every `.agents/hooks/*.py` into `~/.claude/hooks/`, idempotently merges the registrations into `~/.claude/settings.json` (Claude Code, global), writes the global Codex layer `~/.codex/hooks.json` (every repo — review/trust once via Codex's `/hooks`), and appends the plugin package to `~/.config/opencode/opencode.jsonc`'s `plugin` array (opencode 2.x global mechanism, verified live). Each merge is safe: JSON parsed with `python3`, backup written before changing anything, no duplicate entries, and `--dry-run` / `--uninstall` honored on every lane except the Codex global layer's uninstall branch — that branch runs before any dry check, so `--dry-run --uninstall` can delete `~/.codex/hooks.json` for real (whole-file deletion, so any unrelated top-level config in that file goes with it), and with foreign entries remaining it reports removals without persisting them. The opencode registration merges plain-JSON configs only — a config with comments is left untouched with a manual hint. Restart Claude Code after the first install; trust the Codex layer once via `/hooks`.

Codex and opencode need no extra step in this repo — their adapters (`.codex/hooks.json`, the `.opencode/plugins/repoprompt-hooks/` package) are committed here and load automatically; the installer additionally maintains the global layers for every OTHER repo.

### Manual (Claude Code)

Link each script, then merge the registration block into `~/.claude/settings.json`:

```bash
REPO="$(pwd)"   # run from the repo root
mkdir -p "$HOME/.claude/hooks"
for s in test-quality-reminder spec-quality-reminder spec-accuracy-reminder spec-conformance-gate delegation-reminder chrome-gate ci-push-gate model-roster-reminder doc-freshness-reminder oracle-review-reminder decision-filing design-drift-reminder; do
  ln -sfh "$REPO/.agents/hooks/$s.py" "$HOME/.claude/hooks/$s.py"
done
```

Then ensure `~/.claude/settings.json` contains these registrations (merge into any existing `hooks` object — don't duplicate matchers you already have). The file-edit matcher is anchored and MCP-qualified so bare names never substring-match other tools; commands quote `$HOME` so homes with spaces work; `scripts/install.sh` is the canonical source — this example mirrors it exactly:

```json
{
  "hooks": {
    "PreToolUse": [
      { "matcher": "^mcp__chrome-devtools__", "hooks": [{ "type": "command", "command": "python3 \"$HOME/.claude/hooks/chrome-gate.py\"" }] },
      { "matcher": "Bash", "hooks": [{ "type": "command", "command": "python3 \"$HOME/.claude/hooks/ci-push-gate.py\" gate" }] }
    ],
    "PostToolUse": [
      { "matcher": "Bash|Skill", "hooks": [{ "type": "command", "command": "python3 \"$HOME/.claude/hooks/test-quality-reminder.py\"" }] },
      { "matcher": "Bash", "hooks": [{ "type": "command", "command": "python3 \"$HOME/.claude/hooks/doc-freshness-reminder.py\"" }] },
      { "matcher": "Bash", "hooks": [{ "type": "command", "command": "python3 \"$HOME/.claude/hooks/oracle-review-reminder.py\"" }] },
      { "matcher": "Bash", "hooks": [{ "type": "command", "command": "python3 \"$HOME/.claude/hooks/design-drift-reminder.py\"" }] },
      { "matcher": "Bash", "hooks": [{ "type": "command", "command": "python3 \"$HOME/.claude/hooks/ci-push-gate.py\" record" }] },
      { "matcher": "^(?:Edit|Write|MultiEdit|apply_edits|file_actions|mcp__RepoPromptCE__(?:apply_edits|file_actions))$", "hooks": [{ "type": "command", "command": "python3 \"$HOME/.claude/hooks/spec-quality-reminder.py\"" }] },
      { "matcher": "^(?:Edit|Write|MultiEdit|apply_edits|file_actions|mcp__RepoPromptCE__(?:apply_edits|file_actions))$", "hooks": [{ "type": "command", "command": "python3 \"$HOME/.claude/hooks/spec-accuracy-reminder.py\"" }] },
      { "matcher": "^(?:Edit|Write|MultiEdit|apply_edits|file_actions|mcp__RepoPromptCE__(?:apply_edits|file_actions))$", "hooks": [{ "type": "command", "command": "python3 \"$HOME/.claude/hooks/spec-conformance-gate.py\"" }] },
      { "matcher": "^(?:Edit|Write|MultiEdit|apply_edits|file_actions|mcp__RepoPromptCE__(?:apply_edits|file_actions))$", "hooks": [{ "type": "command", "command": "python3 \"$HOME/.claude/hooks/doc-freshness-reminder.py\"" }] },
      { "matcher": "^(?:Edit|Write|MultiEdit|apply_edits|file_actions|mcp__RepoPromptCE__(?:apply_edits|file_actions))$", "hooks": [{ "type": "command", "command": "python3 \"$HOME/.claude/hooks/oracle-review-reminder.py\"" }] },
      { "matcher": "^Task$|^TaskOutput$|mcp__RepoPromptCE__(?:agent_run|session_admin|become_overseer)", "hooks": [{ "type": "command", "command": "python3 \"$HOME/.claude/hooks/delegation-reminder.py\"" }] },
      { "matcher": "^mcp__RepoPromptCE__(?:app_settings|agent_manage|ask_oracle)$", "hooks": [{ "type": "command", "command": "python3 \"$HOME/.claude/hooks/model-roster-reminder.py\"" }] },
      { "matcher": "^mcp__RepoPromptCE__(?:app_settings|agent_manage|ask_oracle)$", "hooks": [{ "type": "command", "command": "python3 \"$HOME/.claude/hooks/oracle-review-reminder.py\"" }] }
    ],
    "Stop": [
      { "matcher": "*", "hooks": [{ "type": "command", "command": "python3 \"$HOME/.claude/hooks/test-quality-reminder.py\"" }] }
    ],
    "SessionEnd": [
      { "matcher": "*", "hooks": [{ "type": "command", "command": "python3 \"$HOME/.claude/hooks/decision-filing.py\"" }] }
    ]
  }
}
```

To remove: delete those symlinks and strip the matching entries from `settings.json`, or run `bash scripts/install.sh --uninstall` (does both, and leaves any entries you added yourself untouched).

## Known limits

Hooks are a guardrail, not an absolute enforcement boundary — a model can occasionally route around them, several hooks fail open by design, and per-runtime gaps exist (e.g. opencode's Stop equivalent cannot block — see the runtime notes above). Treat them as strong default enforcement; the downstream closeout gates in [`../rules/global.md`](../rules/global.md) remain the backstop.

## Adding a hook

- Keep guarantee logic in Python here (runtime-agnostic, JSON on stdin).
- Wire it from each backend's adapter: add a matcher to `.codex/hooks.json` and a branch to `.opencode/plugins/repoprompt-hooks.mjs`; for Claude Code add a registration to `register_claude_settings`' `regs` list in `scripts/install.sh` **and** a `settings.json` entry in the manual block above. The installer symlinks any new `.py` automatically (it scans the dir).
- Prefer a reminder over a gate unless the guarantee is observably enforceable. A gate that can only be cleared by committing forces commits on mid-flight edits — avoid.
- Live-fire a newly registered hook without restarting: a fresh `agent_run` subagent session loads user-global registrations at its own start — run the control call (expect silence), inject a bounded drift probe into the hook's inputs, run again (expect the nudge), byte-compare against direct invocation, and revert the probe exactly (validated 2026-10-11 on the roster hook).
