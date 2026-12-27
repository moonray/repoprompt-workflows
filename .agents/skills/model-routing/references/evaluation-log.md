# Model Routing — Evaluation Log

Append-only evidence log for the model-routing skill's re-evaluation runs (the pinned record home; see SKILL.md's re-evaluation procedure). One uniquely anchored dated section per run; prior sections are never rewritten. A factual error in a published section is remedied by a newly dated, explicitly superseding section — never an edit.

## Evaluation 2026-12-27

### Run identity

- **Date / anchor:** 2026-12-27 (UTC) — anchor slug `#evaluation-2026-12-27`. First section in this log (the log was created by this run; no prior content existed to preserve — no backfill of pre-spec runs per the run spec's Non-Goals).
- **Trigger:** new release — Claude Sonnet 5.6, released 2026-12-21 alongside Claude Opus 5.6 (S8), postdating every Claude pick in the canonical table. Trigger source: issue moonray/repoprompt-workflows#36; drift flagged three times by session hooks 2026-12-21/22.
- **Starting table / as-of:** 2026-12-21 (prior re-evaluation 2026-12-21, recorded anecdotally in SKILL.md prose — no log section exists for it). Rows: Context & Discovery → GPT-6.2 Sol (high); Review & Refine → Claude Opus 5.6 (medium); Escalation → GPT-6.3 Astra, or Claude Fable 5.2 (low–medium, or high).
- **Run scope:** all three consultation roles; the backend role-label defaults (unconditional live inventory); both governed RPCE `models.*` keys (propose-only). No runtime settings were written by this run, by design.
- **Global date outcome:** **advances to 2026-12-27** — all three role verdicts are conclusive (retain × 3).

### Candidate inventory

| Role | Candidate | Inclusion origin | State |
|---|---|---|---|
| Context & Discovery | GPT-6.2 Sol | incumbent | Included |
| Context & Discovery | Claude Sonnet 5.6 | trigger release | Included |
| Context & Discovery | GLM 5.4 | unresolved observation in the table's notes (latency; API status) | Included |
| Review & Refine | Claude Opus 5.6 | incumbent | Included |
| Review & Refine | Claude Sonnet 5.6 | trigger release | Included |
| Review & Refine | GLM 5.4 | unresolved observation | Included |
| Escalation | GPT-6.3 Astra | incumbent (alternative 1) | Included |
| Escalation | Claude Fable 5.2 | incumbent (alternative 2) | Included |
| Escalation | Claude Sonnet 5.6 | trigger release | Included |
| Escalation | GLM 5.4 | unresolved observation | Included |
| Escalation | Claude Opus 5.6 | fresh research (highest measured TB 4.1 / FC 2.0 / AA numbers at half the incumbents' price, S8) | Included — evaluated as challenger, not displacing (see verdict) |

Invariant-based exclusions: **none recorded** — no pairing was forbidden outright this run. The cross-family rule binds the Context/Review pair jointly (evaluated as a constrained combination, per the inventory discipline) rather than excluding any Context candidate; Escalation admits no family constraint. Every candidate above carries a comparison row in the next block.

### Sources

All retrieval dates 2026-12-27. Kind labels: provider-published · independent-benchmark · independent-report · press · community-report · live-observation. Items marked "(via delegated probe)" were fetched by a dispatched read-only research child and, where load-bearing, re-fetched and confirmed verbatim by the orchestrator.

| Label | Source | Kind | Applies to |
|---|---|---|---|
| S1 | https://platform.claude.com/docs/en/about-claude/models/overview | provider-published | Claude lineup, latency classes, default efforts, context windows, Fable positioning |
| S2 | https://platform.claude.com/docs/en/about-claude/pricing | provider-published | Claude pricing: base, cache writes, cache-read multipliers, batch, fast mode, tokenizer note |
| S3 | https://platform.claude.com/docs/en/models/sonnet-5-6/overview | provider-published | Sonnet 5.6 specs |
| S4 | https://platform.claude.com/docs/en/models/sonnet-5-6/whats-new-sonnet-5-6 | provider-published | Sonnet 5.6 behavior/breaking changes |
| S5 | https://developers.openai.com/api/docs/pricing | provider-published | gpt-6.2-sol, gpt-6.3-astra pricing, context bands, batch |
| S6 | https://docs.z.ai/guides/overview/pricing | provider-published | glm-5.4 pricing (and GLM 5.x family) |
| S7 | https://docs.z.ai/guides/llm/glm-5.4 | provider-published | glm-5.4 model card: context, throughput, marathon-thinking limitation, API |
| S8 | https://www.anthropic.com/claude-opus-5-6-and-sonnet-5-6 | provider-published | Opus/Sonnet 5.6 benchmarks + pricing (orchestrator re-fetched and confirmed verbatim) |
| S9 | https://artificialanalysis.ai/models/comparisons/claude-opus-5-6-vs-claude-sonnet-5-6 | independent-benchmark | AA intelligence, GDP.pdf long-doc reasoning, speeds, cost per task |
| S10 | https://www.coderabbit.ai/blog/claude-opus-sonnet-5-6-code-review | independent-benchmark | review recall, critical-bug recall, effort flatness, reviewer recommendation (orchestrator re-fetched and confirmed verbatim) |
| S11 | https://www.anthropic.com/claude-fable-and-mythos-5-2 | provider-published | Fable 5.2 benchmarks, positioning |
| S12 | https://www.rdworldonline.com/anthropic-says-fable-5-2-nearly-doubles-its-predecessors-hardware-design-score-token-prices-fell-20-but-the-cost-per-task-doubled-at-full-effort | independent-report | Fable 5.2 AA cost-per-task, hardware-design score |
| S13 | https://openai.com/index/introducing-gpt-6.3-astra | provider-published | Astra benchmarks |
| S14 | https://openai.com/index/introducing-gpt-6-2-astra-sol | provider-published | Sol positioning and pricing |
| S15 | https://z.ai/blog/glm-5.4 | provider-published | GLM 5.4 architecture, throughput |
| S16 | https://www.vals.ai/benchmarks/swebench | independent-benchmark | SWE-bench Verified retirement notice |
| S17 | https://www.felloai.com/glm-5-4 | press | GLM 5.4 latency, win-rate vs 5.3 |
| S18 | https://www.orcarouter.ai/blog/glm-5-4-aa-score-42 | press (citing Artificial Analysis) | GLM 5.4 AA index, TTFT, output speed |
| S19 | https://openrouter.ai/compare/z-ai/glm-5.3/z-ai/glm-5.4 | aggregator | GLM 5.4 vs 5.3 throughput / TTFT medians |
| S20 | https://snorkel.ai/blog/claude-opus-5-6-vs-sonnet-5-6 | independent-benchmark (via delegated probe, search-summary) | Senior SWE-Bench pass@1 |
| S21 | https://www.vals.ai model pages | independent-benchmark (via delegated probe, search-summary) | Vals Index figures |
| S22 | https://tbench.ai | independent-benchmark (via delegated probe, search-summary) | Terminal-Bench entries |
| S23 | https://neurohive.io (changelog: 2026-11-17 openai gpt-6.2 astra/sol) | community-report (via delegated probe) | Sol TB 4.0, context window |
| R1 | app_settings / oracle_utils reads (this run) | live-observation | governed settings values, catalog/options state |
| R2 | agent_manage list_agents roles_only=true (this run) | live-observation | backend role-label defaults |
| R3 | ~/.claude/cache/model-catalog/* files (this run) | live-observation | catalog layers (surface cache vs published) |
| R4 | ask_oracle dispatch receipts (this run) | live-observation | dispatch resolution evidence |

Unverified in effect: Reddit community threads (r/ZaiGLM, r/ClaudeAI) hard-blocked — snippet-level only, never cited as observed; vals/tbench/arcprize/neurohive figures carry the "(search-summary / community)" caveat inline; the Fable 5.2 system-card SWE-bench Pro 93.0% figure is secondhand and not cited. Pricing values are quoted only from S1–S7 (orchestrator-fetched); runtime reads (R1–R4) cover availability and verification only, never price.

### Role comparisons

Pricing units: USD per MTok as published by each source; tier/band noted per value. Latency labels: `published` (provider comparative class or spec), `measured` (independent measurement), `operator-reported` (attributed historical observation), `unverified` (no signal gathered; missing observation named).

**Context & Discovery** — role demands: context-heavy discovery/drafting where cached-input price dominates run cost; long-context handling; agentic/automation strength.

| Candidate | Input / Output / Cached-input (USD/MTok) | Tier / band | Latency signal | Capability verdict vs role demands |
|---|---|---|---|---|
| GPT-6.2 Sol | $2 / $10 / **$0.10** | Short ≤272K incl. cached; Long $4/$15/$0.20 above (S5) | unverified — no published comparative latency and no measured signal gathered for Sol | Holds: FC 2.0 "within 0.5 points of GPT-6.2 Astra at about one-fifth the cost" (S14); TB 4.0 60.61% at $1.13/test (S23, community); Vals Index 65.00%, #11/41 (S21, search-summary) |
| Claude Sonnet 5.6 | $2 / $10 / **$0.10** | 1M ctx at standard; batch −50% (S2/S3) | published "Fast" comparative class (S1/S3); measured 170 tok/s (S9) | Strong challenger: FC 2.0 52.1% xhigh, +9.9 vs 5.5 (S8); TB 4.1 67.9% (S8); AA 59 (S8); ties the cache-read price. Shares the reviewer's family (Anthropic) — binds only via the constrained pair, evaluated jointly in the verdict |
| GLM 5.4 | $1.4 / $4.4 / **$0.26** | 1M ctx; no cache-write fee listed ("Cached Input Storage: Limited-time Free") (S6) | operator-reported regression (2026-12-22, carried from the table, attribution preserved); published "70–80 tok/s at peak load" + self-admitted marathon-thinking loops (S7/S15); TTFT ≈2× slower than 5.3 (S18: 56.05s vs 32.66s; S19: 0.46s vs 0.24s); output throughput conflicting — OpenRouter median 203 vs 88 tok/s favoring 5.4 (S19) vs AA ≈equal 87 vs 84 (S18) | Loses on the role's primary criterion: cached-input 2.6× Sol's. Capability: AA Intelligence 42, 53rd of 98 (S18); win-rate vs GLM-5.3 51.1% (S17); API now live (S7) — drift vs the table's "not yet live" note |

**Review & Refine** — role demands: long-document review and gap-catching on specs/plans; cross-family relative to the Context pick.

| Candidate | Input / Output / Cached-input (USD/MTok) | Tier / band | Latency signal | Capability verdict vs role demands |
|---|---|---|---|---|
| Claude Opus 5.6 | $4 / $20 / **$0.20** (0.05×) | 1M ctx standard; batch $2/$10; fast mode $8/$40 (S2) | published "Moderate" (S1); measured 125 tok/s (S9) | Leads on the role's demand: independent real-PR review recall 73.0/73.8/75.5/74.3% Low→xHigh vs Sonnet 70.3/70.3/70.3/71.6% (S10); long-doc reasoning GDP.pdf 42.0% vs 39.2% (S9); AA 65 vs 59 (S8/S9); TB 4.1 73.0%, FC 57.6%, AutomationBench 63.0% (S8). Critical-bug recall at the lane's medium effort effectively tied (80.7 vs Sonnet's 81.4, S10) — recorded honestly |
| Claude Sonnet 5.6 | $2 / $10 / **$0.10** (0.05×) | 1M ctx standard; batch −50% (S2/S3) | published "Fast" (S3); measured 170 tok/s ≈36% faster than Opus (S9) | Closest challenger: review recall 70.3–71.6% (S10), critical-bug recall edges Opus at medium (81.4 vs 80.7) and xHigh; AA 59; half the price at every effort, cheapest per task (S9); CodeRabbit's own cost-efficiency verdict: "Sonnet 5.6 at Low or Medium as the default model for code generation and Opus 5.6 for planning and the long, build-heavy tasks" (S10) |
| GLM 5.4 | $1.4 / $4.4 / **$0.26** | 1M ctx (S6) | as recorded above (operator-reported + published TTFT/marathon signals) | Cross-family-valid but capability class below both Claude candidates: AA 42 mid-tier (S18); marathon-thinking loops adverse for long reviews (S7/S15); TB 44.2% (S22, search-summary) |

**Escalation** — role demands: strongest raw problem-solving spent only on a stuck sub-task; alternatives evaluated individually, both preserved when both remain justified.

| Candidate | Input / Output / Cached-input (USD/MTok) | Tier / band | Latency signal | Capability verdict vs role demands |
|---|---|---|---|---|
| GPT-6.3 Astra | $8 / $40 / **$0.40** | Short ≤272K; Long $16/$60/$0.80 (S5) | unverified — no comparative latency signal gathered | Provider-strongest OpenAI: TB 4.1 67.3% at $4.40/task, "scores higher than both Gemini 4 Neon and Claude Fable 5.2" as of its Dec 11 release (S13); Vals Code Migration 89.6% "sets a new high"; AA Intelligence v5.0.2 64.0; persistent mode 78.5% (S13) |
| Claude Fable 5.2 | $8 / $40 / **$0.20** (0.025×) | 1M ctx standard; batch $4/$20 (S2) | published "Moderate" (S1) | Anthropic's positioned ceiling: "demanding reasoning and long-horizon agentic work… when your evals on Claude Opus 5.6 at higher effort still fall short" (S1); FrontierSWE v2 69.9% vs GPT-6 Astra 65.5% (S11); hardware-design 83.5 ≈2× predecessor (S12); ARC-AGI 98.5/93.8 v1/v2 (S11, independent via search-summary); AA sweet spot 62 at High/Xhigh, $9.08–$14.83/task; cost-per-task doubles at Max ($26.54, S12) — row effort is high, so the sweet spot applies |
| Claude Sonnet 5.6 | $2 / $10 / **$0.10** | 1M ctx standard (S2/S3) | published "Fast" (S3) | Below the class on raw capability: FC 52.1 / TB 67.9 / AA 59 (S8) — a mid-tier; not an escalation-class jump |
| GLM 5.4 | $1.4 / $4.4 / **$0.26** | 1M ctx (S6) | as recorded above | Below the class: TB 44.2% (S22, search-summary); AA 42 (S18); no provider benchmark tables (S15) |
| Claude Opus 5.6 (fresh-research challenger) | $4 / $20 / **$0.20** | 1M ctx standard (S2) | published "Moderate" (S1) | Highest measured numbers on every cited harness at half the incumbents' price: FC 57.6%, TB 4.1 73.0%, AA 65 (S8); "at High effort it matches GPT-6.3 Astra's best score (61) for about one-third of the cost" (S8). Evaluated and not displacing — see verdict |

### Role verdicts

- **Context & Discovery: `retain` GPT-6.2 Sol (high).** Decisive invariant: cache-first economics. Sol's cached-input reads at $0.10/MTok (Short band, S5); Sonnet 5.6 ties at $0.10 (S2) but claiming the C&D seat would strand the cross-family Review invariant — evaluated as a constrained pair, no non-Claude reviewer candidate justifies the forced swap (GLM 5.4: cached-input $0.26, 2.6× Sol, S6, with adverse TTFT/loop signals) — so the pair resolves to Sol + a Claude-family reviewer, exactly the incumbents. GLM 5.4 loses the cache-price criterion outright. Sol's capability signal holds fresh (S14/S23). The row's rationale refreshes to cite this section; the stale "GLM 5.4 API not yet live" note is superseded by this run's observation (API live, S7). Adverse-signal dispositions: GLM's operator-reported + published latency signals — **outweighed** for this seat (GLM loses on the role's primary criterion regardless of latency); Sol latency — **unverified** (no signal gathered; no adverse Sol signal observed either; non-decisive for a cost-structure-driven role).
- **Review & Refine: `retain` Claude Opus 5.6 (medium).** Decisive invariant: cross-family (holds — C&D remains GPT-family) plus the role's long-document review demand. Fresh independent evidence puts Opus 5.6 ahead on overall review recall at every effort (73.0–75.5% vs 70.3–71.6%, S10) and long-doc reasoning (42.0% vs 39.2%, S9); critical-bug recall at the lane's medium effort is effectively tied (80.7 vs 81.4, S10) and Opus leads it at Low/High. Counter-signals for Sonnet (half price, $0.10 cache-read, Fast class, ~36% faster, cheapest per task, and CodeRabbit's cost-efficiency recommendation, S9/S10) are **outweighed**: this lane is a bounded consultation lane whose value is verdict quality; the lane's cost is unchanged by this verdict either way (the serving alias already resolves to Opus 5.6); and CodeRabbit's own mapping reserves Opus for "planning and the long, build-heavy tasks" — the shape of this lane's work. GLM 5.4 is cross-family-valid but rejected on capability class (AA 42; marathon loops adverse for long reviews). Sonnet 5.6 re-evaluated and deferred **with numbers this time** (FC 52.1 vs 57.6; TB 67.9 vs 73.0; recall 70.3 vs 73.8 at medium; S8/S10) — superseding the 2026-12-21 anecdotal deferral with cited evidence.
- **Escalation: `retain` GPT-6.3 Astra (low–medium), or Claude Fable 5.2 (high).** Decisive invariant: strongest raw capability — contested across incomparable provider harnesses, so both alternatives remain justified individually: Astra (Code Migration 89.6% new high, persistent mode 78.5%, TB 67.3% at $4.40/task, S13) and Fable 5.2 (FrontierSWE 69.9%, hardware-design 83.5, ARC-AGI 98.5/93.8, provider-positioned ceiling above Opus per S1's standing guidance). The fresh Opus 5.6 challenger — highest measured TB/FC/AA at half the incumbents' price (S8) — is **evaluated and not displacing**: it already occupies the Review & Refine seat, so escalating a stuck piece to a model class already consulted is a weaker escape than the named cross-family/capability-ceiling alternatives, Anthropic's current guidance explicitly positions Fable above Opus for the hardest work (S1), and cross-provider harness numbers are not directly comparable (limitations below). Sonnet 5.6 and GLM 5.4 evaluated, below the class on every measured axis. Adverse-signal disposition: Fable cost-per-task doubling at Max (S12) — **not decision-changing** at the row's high effort (the measured sweet spot: AA 62 at High, $9.08/task); recorded. Fable@high dispatch verification unavailable this run (see below) — non-decisive (capability evidence fresh; no proposed wiring carries Fable).

All three verdicts conclusive → the global as-of date advances (publication outcome below).

### Dispatch verification

Verification is by actual oracle dispatch at the exact model-and-effort id; settings-write acceptance and options-list visibility are not verification. Vehicle for all receipts: `ask_oracle` new-conversation dispatches on 2026-12-27 (the run's readiness and evaluation consultations), each running the full configured group; the `model` override identifies the lead lane (lane 1).

| # | Exact attempted id | Effort | Date | Vehicle / attributable lane | Outcome |
|---|---|---|---|---|---|
| 1 | `codex_custom_gpt-6.2-sol-high` | high | 2026-12-27 | readiness consult, lane 1 (group D5171BDA) | **resolved** — lane completed at gpt-6.2-sol-high |
| 2 | `claude_code__opus:medium` (interim alias for the Review pick) | medium | 2026-12-27 | readiness consult lane 2; re-observed in both evaluation consults (3 receipts total) | **resolved** — all attributable lanes completed at opus @ medium; lanes self-reported serving `claude-opus-5-6` (2 explicit self-reports); corroborated by the fresh claude-code surface catalog (R3: `opus` alias present, `claude-opus-5-6` its current latest). Rolling-alias limitation: the receipt does not attest the stable id, only the alias's current resolution |
| 3 | `codex_custom_gpt-6.3-astra-medium` | medium | 2026-12-27 | readiness consult lane 3; re-observed twice | **resolved** |
| 4 | `claude_code__claude-opus-5-6:medium` (the Review pick's stable id) | medium | 2026-12-27 | dedicated dispatch attempt (model override) | **confirmed rejection** — `invalidParams: "Model preset 'claude_code__claude-opus-5-6:medium' was not found"` (2026-12-27). Attributable to that exact id in a valid settings-shaped request. Matches the options/catalog state (R1/R3: no 5.6 stable ids served) |
| 5 | `codex_custom_gpt-6.3-astra-low` | low | 2026-12-27 | evaluation consult, lane 1 (group A5905F6F) | **resolved** — lane completed at gpt-6.3-astra-low, effort low |
| 6 | `claude_code__claude-fable-5-2:high` | high | 2026-12-27 | evaluation consult, lane 1 (group 7C9023D5) | **verification unavailable** — the id form resolved and the lane dispatched at claude-fable-5-2 @ high, but the provider refused: `invalidConfiguration: "Fable 5.2 requires usage credits. Switch to another model, or manage usage credits at https://claude.ai/settings/usage…"`. Quota/credits-class unavailability on an issued attempt; healthy lanes (2, 3) preserved. Not retried (deterministic until the account's credits change); not counted as rejection or resolution. No proposed wiring carries this id, so eligibility is unaffected |

Verification-set completeness: every model named as a preferred selection by the final verdicts — including both Escalation alternatives and each exact offered effort of the retained range (astra low + medium) — carries an issued attempt with a recorded outcome; no id had to go `not attempted`. Per the retained-range rule, the unverified variant (Fable @ high) is named above.

### Backend defaults (role-label live inventory — unconditional)

Observed via `agent_manage` → `list_agents` (`roles_only=true`) on 2026-12-27 (R2); re-read before publication — unchanged. The `model-roster-reminder` hook monitors `gpt-*`/`claude-*` only; all four labels sit on the GLM family (unmonitored), so this inventory is the compensation the run spec requires.

| Role label | Live default | Tier | Disposition |
|---|---|---|---|
| `explore` | CC Zai glm-5.3-flash (Haiku High) | cheap | **keep** — no superseding flash-tier GLM exists (S6: GLM-5.3-Flash / FlashX are the current flash tier; no 5.4-Flash listed) |
| `design` | CC Zai glm-5.3-flash (Haiku Max) | cheap | **keep** — same |
| `engineer` | CC Zai glm-5.3[1m] (Opus Max) | full | **keep** — GLM 5.4 (flagship) exists at identical token pricing with a marginal quality edge (51.1% win-rate vs 5.3, S17) **and** adverse latency signals (marathon loops self-admitted, S7; TTFT ≈2× slower, S18/S19; operator-reported regression carried forward), **and** RPCE-side servability of a glm-5.4 id through the CC Zai bridge is unverified (no glmzai:glm-5.4 form observed in any catalog layer, R1/R3). The corrective target is unsubstantiated; prerequisite for a concrete correction: verify bridge servability and disposition the latency regression first. Surfaced, not re-pointed |
| `pair` | CC Zai glm-5.3[1m] (Opus Max) | full | **keep** — same rationale as `engineer` |

### RPCE dispositions (governed keys — propose-only; nothing was applied)

| Key | Observed value (R1, re-read before publication — unchanged) | Disposition |
|---|---|---|
| `models.planning_model` | `"codex_custom_gpt-6.2-sol-high"` | **keep** — mirrors the retained Context & Discovery pick; the member id is dispatch-resolved this run (receipt 1). No change proposed |
| `models.additional_oracle_models` | `["claude_code__opus:medium", "codex_custom_gpt-6.3-astra-medium"]` (app_settings summary masks arrays; complete ordered value read via the runtime's configured-roster view — read-path noted) | **keep** — the complete desired executable value equals the observed value: `claude_code__opus:medium` is the interim wiring for the retained Review pick (its stable id is confirmed-rejected this run, receipt 4; the alias is resolved, receipt 2), and `codex_custom_gpt-6.3-astra-medium` is the retained Escalation pick (resolved, receipt 3). Per the identical-value rule, no identical write is proposed. **Swap-forward condition:** when the options list serves `claude_code__claude-opus-5-6:medium` **and** an actual dispatch at that exact id resolves, propose replacing the alias with the stable id so the lane stops rolling with `latest`. Until then: keep, with the rolling-alias limitation recorded (receipt 2's note) |

Dependency note: the two keys' dispositions are independent; no cross-key coupling this run.

### Publication outcome

- **As-of:** 2026-12-21 → **2026-12-27** (all three verdicts conclusive; the atomic machinery commit refreshes each row's rationale to cite this section).
- **Unresolved gaps / limitations (surfaced, none waiving a scenario):**
  1. `claude_code__claude-opus-5-6:medium` remains unservable at dispatch resolution (catalog lag; receipt 4) — the Review lane rides the rolling `opus` alias, which currently serves Opus 5.6 (self-report + fresh surface catalog, R3) but does not pin it. Swap-forward condition recorded above.
  2. Fable 5.2 dispatch requires account usage credits (receipt 6) — an operator-account state; surfaced here, not acted on by the run.
  3. Sol latency signal: unverified (no adverse signal observed either); non-decisive for a cost-structure-driven role.
  4. GLM 5.4 RPCE-side servability through the CC Zai bridge: unverified — recorded as the prerequisite for any future backend-default correction, not as a consultation-seat gap.
  5. Benchmark-signal limitations: SWE-bench Verified is retired/saturated (S16) — none of the candidates appear there; repoprompt.com/bench no longer serves standings ("page has moved"); provider-harness numbers are self-reported and cross-provider harnesses are not directly comparable (TB 4.0 vs 4.1; AA Elo vs Index); Claude 4.7+ tokenizer produces ~30% more tokens for the same text (S2), a caveat on effective cross-family cost comparisons.
  6. Unverifiable community claims (Reddit threads hard-blocked) were never cited as observed.
- **Backend recommendation:** all four role labels kept at GLM 5.3-family defaults with reasons + the correction prerequisite recorded above; surfaced propose-only.

## Evaluation 2026-12-27-2

**Superseding corrections section** (same day, ordinal `-2` per the anchor convention; earlier headings never renamed; nothing above is edited). The run's independent review group flagged the items below; each correction names what it supersedes, and the verdicts are re-derived from the same recorded evidence. No correction flips a verdict: all three retains stand and the as-of date 2026-12-27 stands (item 13).

1. **Escalation verdict wording superseded** — the base section's "Sonnet 5.6 and GLM 5.4 evaluated, below the class on every measured axis" is withdrawn: the record's own comparisons show Sonnet 5.6 LEADING both incumbents on shared harnesses (TB 4.1: Sonnet 67.9% vs Astra 67.3%; FC 2.0: Sonnet 52.1% vs Fable 49.1%). Corrected statement: Sonnet 5.6 trails the fresh challenger Opus 5.6 on every shared harness (FC 52.1 vs 57.6; TB 67.9 vs 73.0; AA 59 vs 65, S8) and was not measured on either incumbent's unique axes (Astra: Vals Code Migration 89.6%, persistent mode 78.5%; Fable: FrontierSWE v2 69.9%, hardware-design 83.5, ARC-AGI); it is not the strongest raw capability on any axis of the full set, but it is not "below the class on every measured axis." GLM 5.4 remains below the class on every axis it was measured on (TB 44.2, AA 42).
2. **Fable 5.2 FrontierCode figure added** (gathered in the run ledger but omitted from the base Escalation comparison row): FC 2.0 Main 49.1% @xhigh (S11) — Fable trails Opus 5.6 (57.6%) and Sonnet 5.6 (52.1%) on that coding harness. Disposition (adverse-to-Fable on a coding axis): outweighed — Fable's retention rests on open-ended/long-horizon positioning (S1's standing guidance: Fable "when your evals on Claude Opus 5.6 at higher effort still fall short"; S11/S12's FrontierSWE, hardware-design, ARC-AGI leads), not coding-harness primacy; the role's demand is strongest raw problem-solving.
3. **Escalation retain rationale re-grounded** — the base section's "it already occupies the Review & Refine seat" is demoted from a decisive rationale to an architectural note (it is not a standing invariant). The retain rests on the role's invariant (strongest raw capability): each incumbent holds unique-axis evidence the challenger was not measured on (Astra: Code Migration 89.6% "new high", persistent 78.5%, S13; Fable: FrontierSWE 69.9%, hardware-design 83.5, ARC-AGI 98.5/93.8, provider-positioned ceiling above Opus per S1), while the challenger leads only the shared harnesses (TB 73.0, FC 57.6, AA 65, S8) at half the incumbents' price. The shared-harness lead does not prove the challenger exceeds the incumbents' unique axes, and both providers' current positioning names these incumbents their capability ceilings; the alternatives are retained individually on that evidence. The challenger stays recorded as the strongest fresh signal for any future run whose evidence covers those axes.
4. **Context & Discovery verdict completed on two points:**
   a. *Long-band cache fact added:* Sol's cached-input price is $0.10/MTok only in the Short band (≤272K input including cached); above it, Sol's Long band is $0.20 vs Sonnet 5.6's flat $0.10 across its 1M window (S5 vs S2). At Short band the two are tied at $0.10 — "ties" is the correct statement there (the skill row's "cheapest" is corrected to tied-cheapest in the same change-set).
   b. *Constrained-pair completion:* the pair {C&D = Sonnet 5.6, R&R = a GPT-family reviewer} was not explicitly evaluated in the base section. Corrected here: the GPT-family reviewer candidates are Sol and Astra, and neither carries any review-role evidence (no review-recall, no long-document measurement — unverified for that role), while Opus 5.6 holds the strongest measured review evidence found (recall 73.0–75.5% vs Sonnet 70.3–71.6%, S10; long-doc 42.0% vs 39.2%, S9). The pair would trade an evidence-backed reviewer for an unverified one to gain a cache advantage that exists only in the >272K regime. Missing evidence named: the prompt-size distribution of C&D consultations (unmeasured this run) — non-decisive, because even in the >272K regime the pair's justification fails on the reviewer seat independently of the regime. Retain stands. Re-visit condition recorded: if C&D traffic is later measured to sit mostly above 272K, the pair argument re-opens (an observed-cost-drift trigger).
5. **Review & Refine wording corrected** — the base section's "the lane's cost is unchanged by this verdict either way" is withdrawn (a replace would move the lane to a half-price model). Corrected: the retain leaves the lane's cost where the verified interim alias already puts it; the challenger's cost case (half token price, $0.10 cache-read, ~36% faster, S9/S10) was weighed against the recall and long-document gaps and outweighed for this bounded quality-first lane. Conclusion unchanged.
6. **Astra AA figures reconciled** — the base section quotes Astra at AA Intelligence v5.0.2 = 64.0 (S13, OpenAI's page) and Anthropic's release page (S8) describing Opus 5.6 at High effort matching "GPT-6.3 Astra's best score (61)": the figures come from different AA index versions; both are real under their respective versions, and no identical-version head-to-head was published this run (recorded under the comparability limitations).
7. **Instruction-adherence signal, explicitly marked:** no direct instruction-adherence benchmark was gathered for any candidate this run; nearest proxies are the review-recall/critical-bug benchmarks (S10) for the reviewer role and provider positioning claims. Capability verdicts rest on the coding/long-context/reasoning axes recorded; instruction adherence is labeled unverified for all candidates.
8. **Astra latency signal, dispositioned:** unverified (no comparative latency signal gathered) — non-decisive for the Escalation role, which selects for raw capability on a stuck piece rather than throughput; no adverse Astra latency signal was observed either.
9. **Fable cost-per-task reclassified:** the doubling at Max effort (S12) is an economic signal, not a latency measurement; it is dispositioned under the verdict's cost consideration (the row effort is high, where the measured sweet spot applies), correcting the base section's placement of it under the latency-adverse disposition.
10. **S13 URL corrected:** https://openai.com/index/introducing-gpt-6-3-astra (hyphenated form, as fetched; re-verified loaded by the orchestrator on 2026-12-27 with the quoted numbers — TB 4.1 67.3% at $4.40/task; Vals Code Migration 89.6%). The base section's dot-form URL was an unverified normalization and is withdrawn.
11. **GLM AA output-speed order clarified:** AA-measured output speed — GLM-5.3 84 tok/s vs GLM-5.4 87 tok/s (S18) — approximately equal, 5.4 marginally faster on that axis; the base section's "87 vs 84" presentation was order-ambiguous. TTFT remains ≈2× slower for 5.4 (S18/S19).
12. **Trigger phrasing precision:** Sonnet 5.6 was released 2026-12-21, the same day the table's current Claude pick (Opus 5.6) was ratified — it does not postdate Opus 5.6's release. The trigger's substance: the table's Sonnet-5.6 disposition was anecdotal prose only (no durable evidence record existed) and the new release id fired the roster-reminder hooks — the evidence gap this run's spec closes.
13. **Verdict re-check after corrections:** C&D retain (item 4) — stands; R&R retain (item 5) — stands; Escalation retain (items 1–3) — stands with re-grounded rationale. All three conclusive; the as-of date 2026-12-27 stands. The reusable procedure's publication ordering was corrected in the same change-set (record publication now follows verdicts and dispatch verification), so the corrected discipline is what future runs inherit.

## Evaluation 2026-12-27-3

**Second superseding corrections section** (same day, ordinal `-3`; earlier headings unchanged). The remediation verification cycle — a follow-up round of the same review consultation — confirmed the `-2` corrections landed and flagged four residual/new items; each is corrected here.

14. **Item 1 narrowed** (supersedes the `-2` item 1's "LEADING both incumbents on shared harnesses" phrasing): Sonnet 5.6 leads both incumbents on the shared **coding** harnesses it was measured on (TB 4.1: 67.9% vs Astra 67.3%; FC 2.0: 52.1% vs Fable 49.1%) but trails on the AA Intelligence axis (59 vs Fable's 62 sweet spot and Astra's 64.0 on v5.0.2). The categorical statement is confined to the coding harnesses; the AA axis stays with the challenger comparison and the unique-axis discussion.
15. **AA reconciliation relabeled** (supersedes the `-2` item 6's version statement): "the figures come from different AA index versions" is **inference, not verified fact** — S13 names AA Intelligence v5.0.2 for Astra's 64.0; S8 does not name the index version behind its "best score (61)" for Astra. Both figures are recorded as published; the version difference is the working explanation, labeled inference; an identical-version head-to-head remains unpublished and stays under the comparability limitations.
16. **Reviewer-side pairings documented** (completes the `-2` item 4b inventory obligation): correction 4b evaluated two reviewer candidates outside the base inventory. Recorded here with inclusion origin "constrained-pair completion": (a) **GPT-6.2 Sol as Review & Refine candidate** — pricing/latency per its C&D row (S5: $2/$10/$0.10 cached, Short band; Long $4/$15/$0.20; latency unverified); review-role capability evidence: none gathered (no review-recall or long-document measurement — unverified for the role). (b) **GPT-6.3 Astra as Review & Refine candidate** — pricing/latency per its Escalation row (S5: $8/$40/$0.40; latency unverified); review-role capability evidence: none gathered (unverified for the role). Neither displaces the incumbent reviewer: neither GPT-family candidate has measured review-role evidence this run, and among the measured reviewers Opus 5.6 leads Sonnet 5.6 on overall recall (73.0–75.5% vs 70.3–71.6%, S10) and long-document reasoning (42.0% vs 39.2%, S9). Effective evaluated pairing count: **13** (base 11 + these 2 pair-constraint rows).
17. **Verdict re-check, second round:** no correction above touches a verdict — C&D retain, R&R retain, Escalation retain all stand; the as-of date 2026-12-27 stands.
