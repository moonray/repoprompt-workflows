---
name: model-routing
description: Use when choosing an oracle model or effort level for spec, plan, or review consultations (ask_oracle, context_builder, RPCE models.* settings), picking a delegated-session role tier (explore/design vs engineer/pair), or when re-evaluating the Recommended RepoPrompt Architecture after a new model release, roster change, or pricing change. Maintains the canonical role→model routing table and its refresh discipline.
---

# Model Routing

## Recommended RepoPrompt Architecture

Canonical as of 2026-12-21 (user-ratified architecture 2026-11-18; last re-evaluated 2026-12-21 — Sonnet 5.6, Opus 5.6, and GLM 5.4 releases; prior re-evaluation 2026-12-12). Roles are the stable interface; models are data that re-evaluation replaces.

| Role | Consultations | Model | Effort | Why |
|---|---|---|---|---|
| Context & Discovery | repo analysis, spec/plan generation, context-heavy discovery and drafting | GPT-6.2 Sol | high | Cheapest deep cache reads ($0.10/M cached input, priced identically to its 6.1 predecessor) plus stronger agentic/automation benchmarks. RPCE planning re-reads large context prefixes, so cached-input price dominates run cost. Re-verified 2026-12-21: Sonnet 5.6 ties the $0.10/M cache read but shares the reviewer's family; GLM 5.4 reads cache at $0.26/M and its API is not yet live — Sol holds the seat. Operator-reported reviews (2026-12-22): GLM 5.4 often runs slower than 5.3 and beats it only case-wise — weigh latency, not just price, at the next re-evaluation. |
| Review & Refine | cross-checking specs/plans, readiness and clarity verdicts, finding tie-breaks | Claude Opus 5.6 | medium | Communicates clearly and reliably catches logical gaps in long documents. Different model family than the drafter, so blind spots don't compound. Bumped 5.5 → 5.6 at identical published pricing ($4/$20 per MTok, $0.20/M cache reads; verified 2026-12-21); Sonnet 5.6 (half price, large agentic-coding gain) evaluated and deferred — Opus class kept for long-document review. |
| Escalation | one stuck sub-task after repeated failed attempts (fix loop, unmet complex constraint) | GPT-6.3 Astra, or Claude Fable 5.2 | low–medium, or high | Strongest raw problem-solving, spent only on the stuck piece; 6.3 Astra holds its predecessor's $8/$40 per MTok with a large agentic-coding jump, and Fable 5.2 costs $8/$40 (down from 5.1's $10/$50). |

Invariants:

- **Lane economy.** Lane count is a roster property, not a call parameter: on a new conversation, every `ask_oracle` consult runs every lane configured in `models.*` — the `model` override swaps lane 1's primary model only (new conversation only; rejected on continuation) and never reduces the count. Make the economy decision when proposing the roster: reserve multi-lane rosters for consultations where disagreement between lanes is the value. (Live-verified 2026-11-09, #19. Clearing the roster for a true single lane is a global change affecting every consult — untested inference.)
- **Cache-first economics.** Cached-input price, not nominal input price, is the primary cost criterion for the Context & Discovery role.
- **Cross-family review.** The Review & Refine model comes from a different model family than the Context & Discovery model.
- **Bounded escalation.** Escalate only the specific stuck sub-task — never re-run the whole task on a stronger model — and record what was escalated and why.
- **Availability is part of correctness.** A table entry naming a model absent from the runtime roster is a defect: verify against the roster before routing or publishing (RPCE: `app_settings` `models.*` options, `agent_manage` `list_agents`).

## Applying the routing

Route by consultation type, not by mode name:

- **Verdicts and critiques** — go/no-go readiness, issue clarity, spec cross-check, finding classification, tie-breaks → Review & Refine.
- **Generation** — drafting from a source request, deep-plan production, discovery synthesis → Context & Discovery.
- **Stuck twice on the same sub-task** → Escalation, at the repeat threshold the calling workflow already defines.

Lane lead by consultation shape (the override picks who leads lane 1, not how many lanes answer — a full-group fanout multiplies premium cost N× regardless):

- **Lead-lane override** (pass a settings-shaped id via `ask_oracle`'s `model` override, new conversation only): swaps lane 1's primary — the lead lane — to the named model; the other configured lanes still answer, at the same N-lane cost. Fits routine review passes, hook-nudged standard-depth reviews, spec cross-checks, readiness/clarity verdicts — whenever you want a specific model, e.g. the cross-family Review & Refine pick, leading the consult.
- **Full group** (no override): contested P0 findings and tie-breaks where lanes may disagree, escalation cross-checks, deep-review lanes, and any consultation whose whole point is independent disagreement. This is also what every consult runs today — the override changes who leads lane 1, not how many lanes answer (#19).

RPCE wiring: `models.planning_model` mirrors Context & Discovery; `models.additional_oracle_models` carries the Review & Escalation picks; on a new conversation only (rejected on continuation), `ask_oracle`'s model override takes a provider-qualified settings-shaped id — the raw-value form stored in `models.*` (live-verified 2026-11-09, #19, for ids present in `models.*`: `claude_code__claude-opus-5-5:medium` accepted, visibly swapping lane 1's primary to Claude Opus 5.5; `codex_custom_gpt-6.1-sol-high` accepted — lane 1's default, so application vs ignore is indistinguishable in that row; unconfigured compound ids untested) — and it rejects bare catalog ids (`claude-opus-5-5`, `gpt-6.1-sol-high`) with `Oracle lane 1 uses unavailable model '<Display Name>'` even when the group serves them. Workflows and skills reference roles, not model names, so a re-evaluation rewrites this one table and no call sites. Catalog lag bites: on 2026-12-21 `app_settings` accepted `claude_code__claude-opus-5-6:medium` while oracle dispatch rejected it (`Oracle lane 2 uses unknown model`) — the Review lane stays wired to `claude_code__claude-opus-5-5:medium` until the RPCE catalog serves 5.6; settings-write acceptance is not dispatch resolution (live-verified 2026-12-21). Retried 2026-12-22 after a full RPCE restart (catalog regenerated 05:04Z) — still rejected. Observed layers: the surface cache the TUI uses (`~/.claude/cache/model-catalog/*-cc.json`, fresh) carries the 5.6 ids, but the published catalog file (`published-*.json`, unchanged since 2026-12-09) does not, and RPCE's stable-id options track the published layer — a restart cannot flush upstream publishing (attribution of RPCE's ingestion source: inference from these files). Interim workaround, verified 2026-12-22 (3/3 lanes; lane 2 self-reported claude-opus-5-6): lane 2 wired to the `claude_code__opus:medium` alias, which the provider resolves to its current latest. Swap to the stable `claude_code__claude-opus-5-6:medium` once the options list serves it, so the lane stops silently rolling with `latest`. Separate wart worth reporting upstream: `app_settings` set accepts ids oracle dispatch cannot resolve.

## Backend session roles

Oracle lanes above cover consultations. Delegated child sessions (`agent_run`, `create_session`) pick a model by role label — a layer the table does not govern. Route by tier:

- **Cheap tier — `explore`, `design`:** read-only probes, narrow self-contained investigations, prose/report deliverables.
- **Full tier — `engineer`, `pair`:** implementation work, including code edits.
- Choose the role whose contract fits the task, not the reasoning difficulty; the label's default model follows. Tiers reflect current default config, not the labels themselves — verify with `agent_manage` `list_agents`. Pin a compound `model_id` only when a tier default is wrong for the task, and record why in the dispatch prompt or work record.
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

1. Verify the roster first — recommend only models the runtime actually offers, at effort levels that exist for them — and re-verify backend role-label defaults via `agent_manage` `list_agents`.
2. Gather fresh published pricing (input, output, cached-input) for candidates. Cite what you fetched; never quote remembered prices as current.
3. Gather current benchmark signal for long-context/agentic coding and instruction adherence — e.g. repoprompt.com/bench (JS-rendered; fetch via browser automation or search when a plain fetch returns a shell) and public SWE/agentic leaderboards. Label anything you could not verify as unverified.
4. Apply the invariants: cache-first for Context & Discovery, cross-family for Review & Refine, strongest raw capability for Escalation.
5. Rewrite the table, bump the as-of date, and update every artifact quoting the block in the same change (this file is canonical; call sites quote roles only).
6. Propose, do not silently apply, changes to user-owned runtime settings — surface the exact `app_settings` keys and values.
7. Report the result in the canonical block format:

```text
Recommended RepoPrompt Architecture
- Context & Discovery: <model> (<effort>) — <one-line why>
- Review & Refine: <model> (<effort>) — <one-line why>
- Escalation: <model> (<effort>) — <one-line why>
```
