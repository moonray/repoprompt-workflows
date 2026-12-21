# Conformance: generated-artifact-guardrails (rpw#30)

Audited 2026-12-21 (Loop lineage 30, epoch E1) against implementation commits `8b4473c` (S-001 amendment), `2e05ebc` (hook + tests), `4c545b8` (wire-up), `41140aa` (final-review fixes). Spec blob at contract commit `5ef3df3`: `67ef5cc29016deab41015af2bc0f9e3e72ea7e9a`. Evidence line numbers refer to `41140aa`.

## Matrix

| section | item | status | evidence | note |
|---|---|---|---|---|
| S-001 | parser-oracle rule in skill layer guidance | Conformed | `.agents/skills/test-quality/SKILL.md:68` (clause at end of Layer selection) | "cheapest available parser" + artifact classes JS/CSS/HTML/plist/config grammar verbatim |
| S-001 | named checker examples | Conformed | SKILL.md:68 | `node --check`; brace-balance + `var(--x)` defined-token; `plutil -lint` — all three, verbatim |
| S-001 | recorded-reason skip clause | Conformed | SKILL.md:68; mirrored `docs/spec/test-quality.md:49` | "recorded decision, not an unexamined default" |
| S-001 | spec row mirrored (keep-specs-in-sync) | Conformed | `docs/spec/test-quality.md:46–49` | scenario row follows the file's Given/When/Then row style |
| S-001 | Avoid/layer material non-contradiction | Conformed | SKILL.md Avoid list (reviewed, no pattern-test endorsement); clause itself names pattern tests insufficient | verified by content read + final-review lane 2 |
| S-001 | verification layer | Conformed | T6 grep assertions (progress doc, validation log) — no committed prose-presence test, per readiness lane consensus (a string-presence test of prose repeats the defect this change condemns) | — |
| S-002 | design-surface repo given | Conformed | `design-drift-reminder.py:189–191` (`DESIGN.md` file or `docs/design/` dir at `rev-parse --show-toplevel`) | `_repo_root` strips rev-parse newline (red-phase-caught defect) |
| S-002 | heuristic: segment (singular/plural) OR web-ext, outside docs/ | Conformed | `:54` `_SEGMENT_RE (^|/)(render\|serve\|page\|component\|ui)s?/`; `:55` `_WEBEXT_RE \.(html\|css\|js)$` (IGNORECASE); `:56`+`:178–181` docs/ excluded from BOTH arms | root-level and nested verified by tests incl. `components/x.tsx`, `ui/x.css`, `serves/r.py`, `app.html` |
| S-002 | no doc-touch in same commit | Conformed | `:57` `_DOC_TOUCH_RE ^DESIGN\.md$\|^docs/(design\|spec)/`; `:184` | tests cover all three surface shapes |
| S-002 | commit-success detection per sibling mechanism | Conformed | `:45–52` `_COMMIT_RE` (sibling flag grammar), `:78–94` `_succeeded` (failed-response suppression), `--dry-run` guard `:160` | strengthened to command-position matching (final-review F2) and scoped retarget detection (F4) — deltas recorded in plan T3 |
| S-002 | changed-file enumeration | Conformed | `:127–143` `_changed_files` — `diff-tree --no-commit-id --name-only -r --root -m --first-parent -z HEAD` | root-commit-safe; merge-safe (F3); quoting-safe (F1) — all red-proven |
| S-002 | exactly one nudge, `hookSpecificOutput.additionalContext` | Conformed | `:194–198` single print; tests parse WHOLE stdout as one JSON doc (double print would fail parse) | — |
| S-002 | directive: amend or record why not | Conformed | `NUDGE :59–68`; tests assert `--amend` and `record why not` separately (final-review F5 hardening) | — |
| S-002 | stated skip condition | Conformed | NUDGE "Skip with a stated reason when … design-neutral"; asserted by regex | — |
| S-002 | hook exits 0 | Conformed | `main :202–206` (bare except + `sys.exit(0)`); every test asserts `status === 0` | — |
| S-003 | doc-touched commit silent | Conformed | tests: docs/spec/, DESIGN.md, docs/design/ variants → `""` | — |
| S-003 | no design surface → silent | Conformed | test (neutral README repo) → `""` | — |
| S-003 | doc-only commit silent | Conformed | test incl. `docs/pages/x.md` (segment arm) and `docs/site/app.js` (extension arm) → `""` | both arms guarded (F5) |
| S-003 | failed/non-commit event silent | Conformed | tests: `is_error` response, `git status`, `git log`, `commit-tree`, `--dry-run`, non-shell tool, quoted `'git commit'` prose (F2) | — |
| S-004 | non-git cwd silent exit 0 | Conformed | `_changed_files` → `None` → return; test asserts `""` + status 0 | — |
| S-004 | unreadable diff silent exit 0 | Conformed | tests: corrupted `.git/HEAD`, unborn repo | — |
| S-004 | any internal error → no output, exit 0 | Conformed | `main` bare except; test: malformed JSON stdin | — |
| S-005 | install.sh regs entry | Conformed | `scripts/install.sh:160` (PostToolUse:Bash row, family command form) | — |
| S-005 | README manual-block entry | Conformed | `.agents/hooks/README.md:70` (JSON block) + `:52` (symlink loop) + `:88` ("eleven symlinks") | matches install.sh byte-for-byte (final-review lane 2) |
| S-005 | double-install idempotency → exactly one registration | Conformed | test: real `install.sh` ×2 into clean temp HOME (`ORG_REPO`/`STYLE_GUIDE` scrubbed), parse settings.json, exactly 1 hit, exact command string asserted | — |
| S-005 | README Scripts-table row + skip-condition note | Conformed | README:18 (row carries heuristic, wiring, and the skip condition verbatim) | — |
| S-005 | one nudge per event | Conformed | stateless per-event single print; whole-stdout parse oracle | — |
| Proposed Surface | all 7 elements exist as listed | Conformed | SKILL.md, docs/spec/test-quality.md, design-drift-reminder.py, design-drift-reminder.test.mjs, install.sh, README.md, this matrix | diff `aee945c..41140aa` touches exactly the authorized scope |
| Mission | reminder-altitude (never blocks) | Conformed | no `decision: block` anywhere; NUDGE ends "Reminder only; never blocks" | — |
| Mission | fails open | Conformed | see S-004 rows | — |
| Mission | runtime-agnostic hook (Python, JSON stdin) | Conformed | pure-python3, stdlib only, Claude-Code-compatible payload | registration is Claude Code-only this change — see unreconciled U1 |
| Non-goals | no blocking gate / no doc mapping / no framework mandate / no retrospective audit | Conformed | none present | — |

## Coverage proof

```json
{
  "audited": [
    "S-001 (5 sub-items: rule, named examples, skip clause, spec row, non-contradiction + verification layer)",
    "S-002 (10 sub-items: surface, heuristic both arms, doc-touch, detection, enumeration, one-nudge shape, directive, skip condition, exit 0)",
    "S-003 (4 quiet classes + exit-0 silence)",
    "S-004 (3 failure classes)",
    "S-005 (6 sub-items: regs, manual block, idempotency, Scripts row, skip note, one-per-event)",
    "Proposed Surface (7 elements)",
    "Mission (3 clauses)",
    "Non-goals (4 clauses)"
  ],
  "unreconciled": [
    {
      "id": "U1",
      "item": "Codex / opencode backend registration for design-drift-reminder (register_codex_global expected table, committed .codex/hooks.json, .opencode plugin branch)",
      "status": "Not-built",
      "disposition": "accepted-with-reason",
      "reason": "Spec S-005 pins the family wiring pair (install.sh regs + README manual block) exactly, and both are conformed; the Codex/opencode adapters are outside this change's authorized git_scope, and partial wiring (global-Codex only, project adapters unmodifiable) was rejected as inconsistent. Follow-up requires a scope expansion at publication (final-review lanes 1–3 all flagged; lane 2's waiver path adopted).",
      "principal": "backlog-overseer (publication-time)",
      "auth_revision": 1
    },
    {
      "id": "U2",
      "item": "docs/spec/test-quality.conformance.md row for the new 'Generated executable/parsed artifacts get a parser oracle' scenario",
      "status": "Not-built",
      "disposition": "accepted-with-reason",
      "reason": "File outside authorized git_scope; ships with the publication-time doc batch (docs/spec/README.md index rows). The scenario itself is Conformed here with grep evidence (S-001 rows).",
      "principal": "backlog-overseer (publication-time)",
      "auth_revision": 1
    },
    {
      "id": "U3",
      "item": "Capitalized segment variants (Components/, UI/, Pages/) are not matched by _SEGMENT_RE",
      "status": "Conformed-with-documented-residual",
      "disposition": "accepted-with-reason",
      "reason": "The spec pins these segment spellings; the regex matches the contract exactly (final-review lane 2: 'matches the plan exactly'). Accepted heuristic miss per plan Risks ('missed design-bearing changes → accepted').",
      "principal": "loop (contract-faithful)",
      "auth_revision": 1
    },
    {
      "id": "U4",
      "item": "A commit whose MESSAGE contains the literal '--dry-run' is skipped",
      "status": "Conformed-with-documented-residual",
      "disposition": "accepted-with-reason",
      "reason": "Sibling-parity residual of the pinned detection mechanism (oracle-review-reminder has the same behavior); reminder-altitude miss, documented in the hook source comments.",
      "principal": "loop (sibling-parity)",
      "auth_revision": 1
    }
  ]
}
```
