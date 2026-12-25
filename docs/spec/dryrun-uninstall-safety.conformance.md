# Conformance — Codex global hooks uninstall safety (rpw#41)

- **Spec:** `docs/spec/dryrun-uninstall-safety.md` @ `9d12f5c` (blob `54932655f7e5b2f69a611321548379387037327c`)
- **Plan:** `docs/plans/dryrun-uninstall-safety.md` @ `9d12f5c` (blob `b54d0267f3d37653d0c776d037a812f5c48d0640`); base `45799d4`; implementation_base `9d12f5c`
- **Implementation:** `311a0d6` (T2 — uninstall branch rewrite) → `0cad332` (T3 evidence) → `98adf2b` (review guard — foreign fields on emptied entries) → `948a97f` (T4 — README + doc comment) → this matrix + status flip (T5)
- **Audited:** 2026-12-25 (Loop lineage moonray/repoprompt-workflows#41, epoch e1, orchestrated — stops at merge_ready)
- **Method:** the spec's fixture procedure, recorded re-runnable verbatim in `docs/progress/dryrun-uninstall-safety-loop.md` (fake HOMEs via mktemp, `env -i` containment wrapper, lstat+sha256 snapshots, hand-built expected survivor docs, path-scoped grep contracts). Pre-fix demonstration against the extracted base script proved the harness catches all three defects; final green run **PASS=185 FAIL=0**. Every installer invocation targeted a fixture HOME only; the real `~/.codex/hooks.json` sha was verified unchanged start→end.

## Matrix

| Section | Item | Status | Evidence |
|---|---|---|---|
| S-001 | Dry uninstall on all-ours file is read-only, previews deletion | Conformed | dry-onlyours + dry-prebak-only: whole-HOME snapshot identity; `would remove the file — 14 registrations, nothing else remains (nothing written)`; sentinel `.bak` untouched; negative greps on performed phrasings (path-scoped to this lane's line) |
| S-002 | Dry uninstall on mixed file previews the rewrite | Conformed | dry-mixed (`16`), dry-toplevel / dry-toplevel-falsey / dry-edge-* (`14`): byte-identical, `would remove N registrations, rewrite with foreign content preserved (backup: …) (nothing written)`, no performed phrasing |
| S-003 | Real uninstall on all-ours file removes it | Conformed | real-onlyours + real-prebak-only: file absent; `removed  {path} (14 hook registrations)`; no `.bak` created; pre-existing sentinel `.bak` byte-identical |
| S-004 | Real uninstall on mixed file persists removal, preserves foreign entries | Conformed | real-mixed + real-prebak-mixed: survivors equal the hand-built expected doc (order-exact: foreign-only matcher entry; Bash matcher retaining foreign-mixed + near-miss + unhashable `["echo"]`; Custom\|Matcher entry emptied→dropped); `.bak` byte-equal pre-run; count `16` = owned handlers actually gone; idempotent re-run = no-op, `.bak` unchanged |
| S-005 | Real uninstall preserves unrelated top-level config | Conformed | real-toplevel → file is exactly `{"model": "gpt-5.2-codex"}` + `.bak`; real-toplevel-falsey → `{"model": null}` + `.bak` (key presence, not value truthiness) |
| S-006 | Uninstall owning nothing mutates nothing | Conformed | foreign-only / `{}` / `{"hooks":{}}` / absent × dry+real: complete `.codex` tree snapshot-identical (hand-built fixtures carry only `hooks.json`); `nothing to remove` (marked, dry / plain, real); absent file stays absent |
| S-007 | Unparseable / wrong-shape file skips untouched | Conformed | invalid-json + top-level-array × dry+real: skip line on stderr (`skip     ~/.codex/hooks.json (registration failed)`), byte-identical, exit 0 (preamble exit-1 path unchanged) |
| S-008 | Install-path merge safety unchanged | Conformed | inst-minus1 (D1 seed): exactly `+1` re-added (the missing Stop handler), 14 owned + 3 foreign after, no duplicates, `.bak` byte-equal pre-run, merge reported; inst-mixedbase: `already registered`, no write, no `.bak`; install branch textually untouched (T2/T2b diffs confined to the `if uninst:` block + doc comment) |
| S-009 | Install-path dry-run stays read-only | Conformed | dryinst-minus1: `+1 hook registrations (nothing written)` preview, whole-HOME snapshot identity |
| S-010 | Maintained claims match fixed behavior | Conformed | `948a97f`: README exception clause retired — `--dry-run`/`--uninstall` "honored on every lane", owned-only removal, foreign + top-level preservation with backup, delete-only-when-nothing-else; doc comment extended to the same contract; grep gate: zero live occurrences of the exception phrasing (remaining hits are the immutable spec/plan quotations and #37's landed history, by design); `bash -n` clean |

## Proposed Surface reconciliation (fixture procedure — as run vs as specced)

| Spec step | Observed at implementation | Note |
|---|---|---|
| 1. Syntax gate | `bash -n` clean before T2, after T2, after guard, after T4 | Recorded per run in the progress doc |
| 2. Isolation | `run_install` wrapper: `env -i HOME=<fixture> PATH=/usr/bin:/bin:/usr/sbin:/sbin PYTHONDONTWRITEBYTECODE=1 bash <script> … </dev/null`, canonical-path assert; `python3` resolvability asserted; real `~/.codex/hooks.json` sha re-checked unchanged at close | A4 adds PYTHONDONTWRITEBYTECODE (oracle) |
| 3. Seeds | All spec seeds built + plan-added D3 enrichments + A2 edge seeds (owned-under-foreign-event, pre-existing-empty-event, falsey top-level key, junk entries/handlers) + review seed edge-entryfields | A1: the pre-fix demonstration used the spec-base mixed-entries (the D3 unhashable command would TypeError the pre-fix code and mask defect 3 — oracle-verified) |
| 4. Runs | Every seed × `--dry-run --uninstall` and × `--uninstall`; regressions mixed-minus-one × flagless/`--dry-run`; full-mixed flagless idempotence observation; uninstall re-run idempotence | |
| 5. Assertions | Byte-identity, absence, hand-built survivor equality (order-exact, never computed with the pruning logic), `.bak` byte-equality, path-scoped single-outcome-line, phrasing greps incl. negative performed-greps scoped to this lane's line, whole-HOME dry identity, exit 0 everywhere; pre-fix demonstration recorded showing all three defects | Tightened per review: real no-op line additionally rejects `[dry-run]` |

**Decisions recorded (plan D1–D3, amendments A1–A7):** D1 mixed-minus-one gives S-008's merge work to do (full-mixed flagless is `already registered` — observed and recorded); D2 uniform marked dry no-op; D3 seed enrichments; A1–A7 in the progress doc's amendment ledger. **A7 (review-driven):** an emptied matcher entry carrying foreign fields (beyond `matcher`/`hooks`) survives with `hooks: []` instead of being dropped — reconciles the Constraints pruning sentence with Goal 2 ("removes exactly the installer-owned registrations") and Goal 3's entire-content-ours deletion precondition; red→guard→green lifecycle in the progress doc.

## Hand-offs (fixed input — recorded, never fixed here)

- `register_claude_settings` on real `--uninstall` with no `~/.claude/settings.json` creates one containing `{"hooks": {}}` (outside `~/.codex`; plan Current-state observation).
- `generate_runtime_rules`' dry uninstall prints its `removed … (generated rules file)` line unconditionally after the rm preview — loose performed wording on that lane (out of spec scope; surfaced concretely when the harness's first unscoped negative-grep tripped on it).
- `json.load` keeps the last of duplicate JSON object keys — a crafted file could lose earlier duplicate-key content (parser limit, shared house-wide).
- `shutil.copy2` backup follows a pre-existing `.bak` symlink/hardlink; `mkstemp`+`os.replace` yields 0600 mode and replaces a symlinked `hooks.json`; a failed rewrite leaves the staging temp file — all identical to the untouched install branch and sibling lanes (house parity; hardening explicitly rejected in plan Non-goals, re-raised and re-rejected at task review).
- Non-UTF-8 output encoding could raise printing the `—` in report lines (pre-existing, house-wide exposure; also present in the install branch's vocabulary).

## Review record (task review, 3-lane oracle group, 2026-12-25)

All three lanes completed. One accepted finding, fixed with covering-test lifecycle: `P0/P2|scripts/install.sh|uninstall-drops-foreign-fields-on-emptied-matcher-entry|S-003/S-004` → run4 RED exactly on 4 new assertions → one-line guard (`98adf2b`) → run5 GREEN 185/0. Rejected with evidence: `.bak` symlink staging (house parity, 2nd re-raise), temp-file cleanup (house parity), write-failure fault-injection coverage (spec Non-Goals). Full reconciliation table in the progress doc.

## Numstat vs expected impact (diagnostic)

`git diff --numstat 9d12f5c..HEAD`: `scripts/install.sh` ~49+/~21- (plan: one function's uninstall branch ~20→~45 lines + doc comment extension + one-line review guard — matches), `.agents/hooks/README.md` 1+/1- (one sentence), new files: progress doc (T3 commit) + this matrix; spec status flip + index row (1+/1- each). No interface, flag, registration-table, or other-lane changes — verified by confining every code hunk to the `if uninst:` block, its doc comment, and the README sentence.

## Boundary + coverage proof

- **audited:** S-001..S-010 (each with green fixture evidence above); Proposed Surface in full (5-step fixture procedure as run); Constraints (owned-entries-only design incl. per-copy counting, exact-command ownership, container-dropping with pre-existing-empty survival, delete predicate, backup semantics, non-fatality, fixture-only verification, recorded-procedure locking evidence); Non-Goals (no new flags/report redesign — single-line-per-outcome kept; no behavior change outside the lane — S-008/S-009 green on the textually-untouched install branch; no JSONC tolerance — S-007 skip; no fault-injection; no test framework — harness is a recorded procedure, not a committed script; repo-level `.codex/hooks.json` untouched — outside every fixture and every edit).
- **unreconciled:** `[]`

## Landing record (Backlog layer — pending)

Landing, push, PR, issue status/close remain Backlog's per the responsibility map. This matrix and the branch stand `merge_ready`; the landing layer appends its record here when it lands (the #37 `7feb1a3` pattern).
