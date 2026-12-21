# Conformance matrix — rpce-cli-getlog-json (rpw#28)

- **Spec:** `docs/spec/rpce-cli-getlog-json.md` @ blob `cc94b681fbc9531f1bafa08a9f073f887798dac8`
- **Tuple:** `rpw28:rgj@bb24ef7` · branch `backlog/28-rpce-cli-getlog-json` · base `c552eb3` · implementation base `bb24ef7`
- **Audited:** 2026-12-21, Loop lineage 28 epoch E1 (orchestrated). Method: two independent review channels (3-lane oracle group + read-only explore probe), paired live read-only repro, fresh closure review (round 2, findings `[]`), targeted greps/diff.

## Section-by-section

| Spec section | Status | Evidence |
|---|---|---|
| Context | **Conformed** | Entry records the observed rejection, the verbatim live error text, observation dates (2026-12-15 forms; 2026-12-21 re-confirmations) and issue #28 — `SKILL.md` §4 L42. *Recorded observation:* the Context's inference "documented read path … unreachable from the CLI" was superseded by the 2026-12-21 paired repro (`call agent_manage '{"op":"get_log",…}'` routes to the multi-window bind notice); the entry carries the corrected, shape-scoped diagnosis. Spec-context refresh owed at publication (`doc_edits=false` bars it in-loop); no implementation-side divergence exists. |
| Mission | **Conformed** | The skill agents consult for this failure class now carries the gotcha: rejection + working alternative present in `SKILL.md` §4 (L42–44). |
| S-001 (a) rejection before routing + error quoted | **Conformed** | L42: bare-word form "`rpce-cli call agent_manage get_log '<json>'` … is rejected before routing" with the error quoted in live-verbatim bytes (U+2019 apostrophes — byte-verified round 2; double period `format..` preserved). Verified by oracle lanes 1–3, probe round 1 (char-compare vs spec), closure review round 2. |
| S-001 (b) `@file` escape does not bypass | **Conformed** | L42: "the suggested `@file` multiline escape does not bypass the rejection (observed 2026-12-15 in inline, `@file`, and post-`bind_context` chained forms, issue #28)". |
| S-001 (c) identical call mechanism works for `agent_run` | **Conformed** | L42: op-inside-JSON `agent_manage` call and the `agent_run` control `call agent_run '{"op":"poll",…}'` both "parses and routes … both live-verified 2026-12-21: each reached the multi-window bind notice rather than a JSON rejection". |
| S-001 (d) documented alternative + Output + `bind_context` | **Conformed** | L44: "`rpce-cli call agent_run '{"op":"poll","session_id":"<session-id>"}'` — its snapshot carries the session's final Output text" (attributed to issue #28's documented alternative, not claimed as this run's observation); prerequisite worded as "the prerequisite #28 recorded for `agent_run` routing" — scoped, not universal. |
| S-002 discoverable | **Conformed** | `grep -n "get_log"` → L42, L44 (exit 0); `grep -n "session log"` → L44 (exit 0). Run independently by orchestrator and probe round 1. |
| Proposed Surface | **Conformed** | One new entry inside existing §4; `git diff` = exactly one hunk `@@ -39,6 +39,10 @@`, 4 insertions, 0 deletions, one file; frontmatter (L1–4) outside the hunk — unchanged. No other file changed beyond authorized operational artifacts (progress doc, this matrix). |
| Open Questions | **Conformed** | Spec declares none; nothing to reconcile. |

## Coverage proof

`{ audited: [Context, Mission, S-001(a), S-001(b), S-001(c), S-001(d), S-002, Proposed Surface, Open Questions], unreconciled: [] }`

## Handled to publication (overseer scope, `doc_edits=false`)

- `docs/spec/rpce-tool-gotchas.md` §4 surface line + scenario row for the get_log entry (finding R-F5, P2).
- Spec-index README row (deferred by brief).
- Optional Context-narrative refresh in this spec reflecting the shape-scoped diagnosis.
