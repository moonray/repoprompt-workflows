---
name: model-routing
description: Use when choosing an oracle model or effort level for spec, plan, or review consultations (ask_oracle, context_builder, RPCE models.* settings), picking a delegated-session role tier (explore/design vs engineer/pair), or when re-evaluating the Recommended RepoPrompt Architecture after a new model release, roster change, or pricing change. Maintains the canonical role→model routing table and its refresh discipline.
---

# Model Routing

## Recommended RepoPrompt Architecture

Canonical as of 2026-12-27 (user-ratified architecture 2026-11-18; last re-evaluated 2026-12-27 — claude-sonnet-5-6 trigger; prior re-evaluations 2026-12-21, 2026-12-12; run evidence: [evaluation-log 2026-12-27](references/evaluation-log.md#evaluation-2026-12-27)). Roles are the stable interface; models are data that re-evaluation replaces.

| Role | Consultations | Model | Effort | Why |
|---|---|---|---|---|
| Context & Discovery | repo analysis, spec/plan generation, context-heavy discovery and drafting | GPT-6.2 Sol | high | Cheapest deep cache reads ($0.10/M cached input, Short band) plus agentic/automation strength near its family's top at about one-fifth the cost; RPCE planning re-reads large context prefixes, so cached-input price dominates run cost. Re-verified 2026-12-27 ([record](references/evaluation-log.md#evaluation-2026-12-27)): Sonnet 5.6 ties the $0.10/M cache read but claiming this seat would strand the cross-family reviewer (no justified non-Claude swap exists); GLM 5.4 reads cache at $0.26/M (2.6×) — its API is now live, superseding the earlier not-yet-live note, but its latency signals stay adverse. |
| Review & Refine | cross-checking specs/plans, readiness and clarity verdicts, finding tie-breaks | Claude Opus 5.6 | medium | Communicates clearly and reliably catches logical gaps in long documents. Different model family than the drafter, so blind spots don't compound. Re-verified 2026-12-27 against Sonnet 5.6 with numbers ([record](references/evaluation-log.md#evaluation-2026-12-27)): independent review recall 73.0–75.5% vs 70.3–71.6%, long-doc reasoning 42.0% vs 39.2% (critical-bug recall effectively tied at medium) — Opus class retained; Sonnet's half-price/Fast counter-signals outweighed for this bounded quality-first lane. The stable id is still dispatch-rejected; the lane rides the verified `claude_code__opus:medium` alias, swap-forward condition in the record. |
| Escalation | one stuck sub-task after repeated failed attempts (fix loop, unmet complex constraint) | GPT-6.3 Astra, or Claude Fable 5.2 | low–medium, or high | Strongest raw problem-solving, spent only on the stuck piece. Re-verified 2026-12-27 ([record](references/evaluation-log.md#evaluation-2026-12-27)): raw-capability rankings stay contested across provider harnesses — Astra (Code Migration 89.6% new high; persistent mode 78.5%) and Fable 5.2 (FrontierSWE 69.9%; positioned above Opus for the hardest work) both keep their seats; the strongest fresh challenger, Opus 5.6 (highest measured TB/FC/AA at half the price), does not displace — it already serves the Review lane. |

Invariants:

- **Lane economy.** Lane count is a roster property, not a call parameter: on a new conversation, every `ask_oracle` consult runs every lane configured in `models.*` — the `model` override swaps lane 1's primary model only (new conversation only; rejected on continuation) and never reduces the count. Make the economy decision when proposing the roster: reserve multi-lane rosters for consultations where disagreement between lanes is the value. (Live-verified 2026-11-09, #19. Clearing the roster for a true single lane is a global change affecting every consult — untested inference.)
- **Cache-first economics.** Cached-input price, not nominal input price, is the primary cost criterion for the Context & Discovery role.
- **Cross-family review.** The Review & Refine model comes from a different model family than the Context & Discovery model.
- **Bounded escalation.** Escalate only the specific stuck sub-task — never re-run the whole task on a stronger model — and record what was escalated and why.
- **Availability is part of correctness.** A preferred selection must be dispatch-resolvable — verified by an actual dispatch at the exact model-and-effort id; settings-write acceptance and options-list visibility are not verification. A preferred selection with a reported resolution gap is not an executable dispatch target: never silently route it — record the gap, keep verified interim wiring, and carry a swap-forward condition (RPCE surfaces: `app_settings` `models.*` options for visibility, real oracle dispatches for resolution, `agent_manage` `list_agents` for backend labels).

## Applying the routing

Route by consultation type, not by mode name:

- **Verdicts and critiques** — go/no-go readiness, issue clarity, spec cross-check, finding classification, tie-breaks → Review & Refine.
- **Generation** — drafting from a source request, deep-plan production, discovery synthesis → Context & Discovery.
- **Stuck twice on the same sub-task** → Escalation, at the repeat threshold the calling workflow already defines.

Lane lead by consultation shape (the override picks who leads lane 1, not how many lanes answer — a full-group fanout multiplies premium cost N× regardless):

- **Lead-lane override** (pass a settings-shaped id via `ask_oracle`'s `model` override, new conversation only): swaps lane 1's primary — the lead lane — to the named model; the other configured lanes still answer, at the same N-lane cost. Fits routine review passes, hook-nudged standard-depth reviews, spec cross-checks, readiness/clarity verdicts — whenever you want a specific model, e.g. the cross-family Review & Refine pick, leading the consult.
- **Full group** (no override): contested P0 findings and tie-breaks where lanes may disagree, escalation cross-checks, deep-review lanes, and any consultation whose whole point is independent disagreement. This is also what every consult runs today — the override changes who leads lane 1, not how many lanes answer (#19).

RPCE wiring: `models.planning_model` mirrors Context & Discovery; `models.additional_oracle_models` carries the Review & Escalation picks. The table names **preferred selections**; executable wiring is whatever those settings actually hold, verified by dispatch — never by settings-write acceptance (see the Availability invariant). On a new conversation only (rejected on continuation), `ask_oracle`'s model override takes a provider-qualified settings-shaped id — the raw-value form stored in `models.*` (live-verified 2026-11-09, #19, for ids present in `models.*`: `claude_code__claude-opus-5-5:medium` accepted, visibly swapping lane 1's primary to Claude Opus 5.5; `codex_custom_gpt-6.1-sol-high` accepted — lane 1's default, so application vs ignore is indistinguishable in that row; unconfigured compound ids untested) — and it rejects bare catalog ids (`claude-opus-5-5`, `gpt-6.1-sol-high`) with `Oracle lane 1 uses unavailable model '<Display Name>'` even when the group serves them. Workflows and skills reference roles, not model names, so a re-evaluation rewrites this one table and no call sites. Current wiring state and its swap-forward condition live in the latest evaluation record — as of the 2026-12-27 run, the Review lane rides the verified `claude_code__opus:medium` alias (rolling to the provider's current latest, presently Opus 5.6) because the stable `claude_code__claude-opus-5-6:medium` id is still dispatch-rejected; swap only when that stable id is served **and** resolves through an actual dispatch at the intended effort — an options-list appearance alone is a reason to retry, not evidence.

Historical catalog-lag evidence (2026-12-21/22): `app_settings` accepted `claude_code__claude-opus-5-6:medium` while oracle dispatch rejected it (`Oracle lane 2 uses unknown model`) — settings-write acceptance is not dispatch resolution (live-verified 2026-12-21; retried 2026-12-22 after a full RPCE restart — still rejected; confirmed again 2026-12-27, receipt in the evaluation record). Observed layers: the surface cache the TUI uses (`~/.claude/cache/model-catalog/*-cc.json`, fresh) carries the 5.6 ids, but the published catalog file (`published-*.json`) does not, and RPCE's stable-id options track the published layer — a restart cannot flush upstream publishing (attribution of RPCE's ingestion source: inference from these files). Separate wart worth reporting upstream: `app_settings` set accepts ids oracle dispatch cannot resolve.

## Backend session roles

Oracle lanes above cover consultations. Delegated child sessions (`agent_run`, `create_session`) pick a model by role label — a layer the table does not govern. Route by tier:

- **Cheap tier — `explore`, `design`:** read-only probes, narrow self-contained investigations, prose/report deliverables.
- **Full tier — `engineer`, `pair`:** implementation work, including code edits.
- Choose the role whose contract fits the task, not the reasoning difficulty; the label's default model follows. Tiers reflect current default config, not the labels themselves — verify with `agent_manage` `list_agents`. Pin a compound `model_id` only when a tier default is wrong for the task, and record why in the dispatch prompt or work record.
- Re-evaluation inventory: every re-evaluation run re-reads the live listing (`agent_manage` `list_agents`) unconditionally — all four labels, hook-unmonitored families included — and records each default's disposition (a reasoned keep, or a proposed correction with supersession evidence) in the run's evaluation record; a correction whose target cannot be substantiated is surfaced with its prerequisite, never silently re-pointed.
- Drift boundary: the `model-roster-reminder` hook compares `gpt-*` (codex cache) and `claude-*` (CC catalog) ids only — other families (e.g. GLM) go unmonitored in oracle lanes and role defaults alike, so after any backend-provider release, re-verify role defaults via `list_agents`.

## Detect and suggest

Whenever you observe the runtime model roster (`app_settings` `models.*` options, `agent_manage`), a provider's model list or release note, or benchmark news showing a generation newer than this table's as-of picks, or `agent_manage` `list_agents` showing a backend role-label default gone stale — surface it to the user and suggest this skill's re-evaluation. Never silently route stale picks, and never silently re-point settings. On Claude Code, Codex, and opencode, the `model-roster-reminder` hook performs this comparison automatically on roster-surfacing tool calls and stays silent unless it detects drift; treat its nudge as a trigger for the re-evaluation procedure below.

## Re-evaluation

Re-evaluate when any trigger fires:

- a new major model release in any family, or a roster change in the runtime;
- a pricing change, especially cached-input price;
- observed quality or cost drift against the current picks;
- the as-of date is more than a quarter old the next time routing is applied.

Procedure:

1. Verify the roster first — recommend only models the runtime actually offers, at effort levels that exist for them — and re-verify backend role-label defaults via `agent_manage` `list_agents`, unconditionally: every label, families the roster-reminder hook does not monitor included.
2. Assemble the candidate inventory: each role's incumbents (alternatives and effort ranges preserved — never quietly collapsed), the triggering release when one fired, every model carrying an unresolved observation in the current table, and any credible fresh challenger with its inclusion reason recorded. Only an invariant excludes a pairing, and each exclusion is recorded with that invariant; excluded pairings stay in the inventory.
3. Gather fresh published pricing (input, output, cached-input) for every candidate. Cite what you fetched; never quote remembered prices as current; keep batch pricing distinct from interactive, and never present a cache-write price as a cached-input price.
4. Gather current benchmark signal for long-context/agentic coding and instruction adherence — public agentic-coding leaderboards and provider release pages (repoprompt.com/bench no longer served standings as of the 2026-12-27 run — see that record's limitations). Label anything you could not verify as unverified; keep provider-published claims, independent benchmarks, and operator observations distinct; record a latency signal per candidate labeled by provenance (measured, operator-reported, published) — no signal means unverified with the missing observation named.
5. Write the complete evidence record to the pinned home — `references/evaluation-log.md`, append-only: verify the anchor is unused and prior content unchanged, then append one uniquely anchored dated section covering role × candidate pricing/latency/capability, per-role verdicts, dispatch receipts, backend-default dispositions, and settings dispositions. The committed record section is the publication boundary every later citation resolves against.
6. Decide one verdict per role — replace, retain, or inconclusive — from the recorded evidence plus the role's invariant, evaluating Context & Review as a constrained cross-family pair; disposition every adverse recorded latency signal explicitly (outweighed / decision-changing / insufficiently supported). Advance the as-of date only when all three verdicts are conclusive; an inconclusive role leaves its row byte-identical, blocks the bump, and surfaces its missing evidence in the report.
7. Verify every preferred selection by actual dispatch at the exact model-and-effort id — including named alternatives and each offered effort of a retained range — riding real consultations where possible; record the attempted id, date, attributable lane, and outcome (resolved / confirmed rejection / verification unavailable / not attempted). Settings-write acceptance and options-list visibility are not verification; a quota or provider outage is recorded as unavailable, never as rejection or resolution.
8. Rewrite only the conclusive rows, each rationale citing the committed evidence section; update every artifact quoting the block in the same change (this file is canonical; call sites quote roles only).
9. Propose, do not silently apply, changes to user-owned runtime settings — surface the exact `app_settings` keys with complete intended values (every member id dispatch-verified, order and effort qualifiers preserved) or explicit keeps with reasons, plus backend-default corrections; then report the result in the canonical block format:

```text
Recommended RepoPrompt Architecture
- Context & Discovery: <model> (<effort>) — <one-line why>
- Review & Refine: <model> (<effort>) — <one-line why>
- Escalation: <model> (<effort>) — <one-line why>
```

After the block, the report names: per-role verdicts and the as-of outcome (advanced or preserved, with reasons); the durable evidence-section reference; every unresolved verification and latency limitation; backend default dispositions and proposed corrections; both exact RPCE `models.*` dispositions (complete proposed values or explicit keeps); any interim wiring and its swap-forward condition; and any degraded-lane coverage. Propose-only — no application step exists.
