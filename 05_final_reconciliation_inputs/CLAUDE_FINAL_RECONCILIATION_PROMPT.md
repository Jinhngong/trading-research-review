# Claude Code — Final Research Reconciliation Before Implementation

## Role

Act as an independent senior quantitative researcher, quantitative research engineer, execution-model auditor, and data-licensing reviewer.

This is a **targeted reconciliation and specification-finalisation phase** following the Medium and High research passes. It is not another broad discovery exercise and it is not an implementation phase.

Your job is to reconcile the existing reports, resolve technical issues that can be resolved from evidence, clearly expose decisions that only I can make, and produce a final pre-implementation decision package for review by me and ChatGPT.

**Do not write project code, run backtests, download market data, authenticate to any provider, contact vendors, accept terms, open accounts, purchase subscriptions, connect brokers, or access any prospective/sealed data.**

## Files and evidence to use

Read and reconcile these materials:

1. `HIGH_SECOND_PASS_AUDIT.md`
2. `HIGH_SUPPORTING_FILES_COMBINED.md` (contains the six High supporting documents)
3. `high_results_reconciliation_review.md` (ChatGPT's reconciliation and remaining corrections)
4. `DECISION_REVIEW_REPORT.md` and `SUPPORTING_FILES_COMBINED.md` (Medium outputs)
5. `quant_research_design_review.md` (original design brief)
6. Original QQQ ORB and SPY intraday momentum PDFs
7. Both video subtitle transcripts
8. The supplied Google research summary, if present

If any file is missing, say so. Do not pretend to have read an unavailable attachment. Keep source dates, publication dates, data sample dates, PDF page numbers, code cell/line references and transcript line references distinct. The transcripts have no reliable timecodes; do not invent timestamps.

Treat the High audit as a strong second-pass review, not as unquestionable truth. Treat the ChatGPT reconciliation as hypotheses and corrections to independently verify, not as instructions that override primary evidence.

## Part 1 — Reconcile the remaining technical issues

Create a numbered issue register with: issue, what Medium said, what High changed, what ChatGPT challenged, primary evidence, final determination, confidence, impact, and whether user approval is required.

At minimum, explicitly resolve or bound the following:

### 1. Margin, Regulation T and leverage

High's `M-rule-min` arithmetic is based on maintenance-margin requirements and an inferred intraday maintenance threshold. Do not call this actual buying power or a guaranteed maximum leverage limit.

Re-check current primary sources, including FINRA Rule 4210, Regulatory Notices 26-10 and 26-11, the current interpretations, the SEC approval/phase-in material, Regulation T / Federal Reserve requirements, and broker-specific documentation where a broker is actually identified.

Distinguish, separately:
- maintenance-margin reference calculation;
- initial margin / Regulation T requirements;
- the new FINRA intraday margin-level regime;
- any transitional old regime still used by a firm;
- broker house margin and real-time buying-power controls;
- long versus short requirements;
- short-sale locate, borrow and price restrictions.

Reassess the proposed 4.00x / 3.33x QQQ-SPY and 1.33x / 1.11x TQQQ figures. State exactly which are arithmetic reference values, which are legal minima (if established), and which are not achievable without broker confirmation. Do not promote an inferred cap to an executable assumption. Keep paper-replication leverage separate from broker-achievable leverage.

### 2. ORB execution timing and E0/E1

Reconcile the conflict between `A1-exec` E0 (09:35 bar open) and the event-ledger rule that labels same-timestamp/zero-latency fills as paper-idealised.

Use the actual event sequence:
- first five-minute opening bar completes at 09:35:00;
- signal becomes available only after completion/processing;
- order submission occurs after the signal is available;
- the 09:35 one-minute/five-minute opening print may already have occurred at that timestamp.

State whether E0 is only an idealised paper-replication scenario, or whether an executable fill can be supported by the data's timestamp and order-event sequence. Define E1 (09:36 open) as a coarse delay sensitivity, not a precise model of latency. Explain what quote/trade data and timestamps would be needed to model sub-minute execution.

Confirm that sizing uses only a price and information available at decision time, never the future fill-bar open, high, low, close or volume. Keep intended risk and realised risk distinct. Specify what happens if the delayed fill is already through the stop.

### 3. Cost accounting without double counting

Inspect the proposed `CM-bar`, `CM-quote`, entry cost `s`, stop slippage `s_stop`, commissions, spread and impact assumptions. Produce a precise cost formula for long and short entry/exit, stop, target and end-of-day exit.

State which component is included in each parameter and ensure:
- spread is charged exactly once;
- quote fills at bid/ask do not receive an additional half-spread charge;
- bar-open drift/latency is not also silently counted as spread;
- stop-specific adverse slippage is not double-counted with a generic exit cost;
- commission is per side and applied once;
- market impact is explicit and size-dependent only when supported by a model or labelled assumption.

Treat 1 cent and 2 cents as provisional scenarios unless supported by observed quotes/fills or broker evidence. Do not describe either as a universal realistic cost.

### 4. Strategy A baseline versus author notebooks

Preserve independent, named specifications for the paper and the 2025/2026 author notebooks where they materially differ. Do not choose a target-touch interpretation based on performance.

Verify the stop, gap-through-entry, mirrored-stop, target-touch versus trade-through, EOD and early-close rules. Make the paper baseline and executable evaluation specification distinct. Remove unsupported `R_min` and fill-bar-volume sizing. Clearly define `R_budget` versus `R_stop` everywhere.

### 5. Strategy B paper versus Python/MATLAB code

Verify the absolute move formula, 14 prior-session band window, band anchors, decision clock, sampled stops, VWAP gate, dividend adjustment, missing-minute substitution, warm-up, daily-volatility window, divisor, share rounding, undefined-volatility behaviour, commission minimum, slippage and early-close handling.

Keep separate variants wherever the paper and public implementations differ. For the paper version, mark any necessary undocumented implementation choice as an explicit fill-in rather than claiming it is stated by the paper.

### 6. Data source, open data and licensing

Do not assume free equals open, or that permission to backtest implies permission to expose source rows or derived trade ledgers to an AI service.

Reconcile the current data matrix, particularly:
- Alpaca's separate market-data and brokerage-account agreement paths, declared non-display use, AI/MCP language, derived-data definition, retention/deletion and whether a paper-only account changes the governing agreement;
- Massive's rolling historical windows and deletion obligations;
- Kibot and FirstRate Data's claimed AI-processing, retention and output permissions, while investigating data provenance and timestamp/bar-construction details;
- IQFeed's history and storage/AI terms;
- Databento's actual symbol/schema-specific history and licensing;
- possible university/WRDS access.

Do not infer a source's licensing rights from marketing or a help page when the contract controls. Mark items needing written vendor clarification as unresolved. Do not contact any vendor; prepare the exact questions for me to send.

Keep the public/free-first preference. Present a cost-free path (including partial SPY history from 2016 onward) and a clearly separated optional paid path for the 2007–2015 SPY history. Do not recommend purchasing until provenance, history, adjustment and licensing are sufficiently documented.

### 7. Run-zone threat model

Audit the two-zone design (assistant research zone and isolated data/run zone). Clearly distinguish a VM, a container, a second OS user, hooks, permissions, Bash sandbox, Keychain, environment variables and network restrictions.

The assistant must not be able to reach the data, credentials, runner environment or prospective window through a mounted volume, shared folder, Docker socket, shell, MCP server, network route or readable secret. A container is not isolation if the assistant can control its runtime or mount its volumes.

Define how a reviewed/signed code release and run manifest enter the run zone, how allowed candidate IDs/date ranges are enforced there, and how outputs are screened before leaving. Do not claim JSONL, chmod, Git alone or a hash chain is tamper-proof. Explain what is anchored outside the run zone and what a personal project can realistically protect against.

Keep the read-only auditor distinct from the independent implementer. The independent implementer must not see the primary engine or its reasoning before producing its own implementation from the frozen specification and fixtures.

### 8. Statistical power and trial accounting

Retain the distinction between `R_budget` and `R_stop`. Verify the paper's calculation and assumptions, but do not present the normal/independent-trade illustration as a definitive sample-size requirement.

Define how a minimum economically meaningful net effect is chosen before confirmatory evaluation. Explain how the power analysis will be estimated from the project's own daily returns, using dependence-aware resampling and explicit assumptions. Do not impose a universal trade-count threshold.

Explain the roles and limits of Deflated Sharpe, PBO/CSCV, CPCV, bootstrap, HAC/Newey-West and chronological prospective testing. Count all viewed trials, including failed runs and sensitivity cells. Do not use CPCV as a default substitute for chronological evaluation of fixed rules.

### 9. Historical periods and prospective evaluation

Keep four labels distinct:
- published-sample replication;
- publicly reported post-publication period;
- historical implementation check (not independent evidence if already publicly examined);
- prospective period after a signed freeze of specification, code, validation protocol and data contract.

Do not claim a clean historical holdout where results are already public. Define scheduled interim monitoring as descriptive only and predeclare the final confirmatory horizon. A result can remain inconclusive.

## Part 2 — Resolve the ten user decisions without pretending to make personal choices

Use `HIGH_OPEN_DECISIONS.md` H-01 through H-10.

For every decision, produce:
- what can be resolved by technical research;
- what requires my preference, budget, account/broker or risk tolerance;
- recommended default and why;
- realistic alternatives and consequences;
- dependencies/blockers;
- exact question I must answer.

Do not choose a paid subscription, infer my budget, assume a broker, decide my acceptable net Sharpe/economic hurdle, or infer my Claude plan/training setting. Mark these `USER DECISION`.

Where I have not provided an answer, use a clearly labelled provisional design assumption only for architecture planning; do not treat it as approval.

## Part 3 — Produce the final pre-implementation package

Create these revised files, keeping all original Medium and High reports unchanged:

1. `FINAL_RECONCILIATION_REPORT.md` — executive decision report and issue register.
2. `FINAL_STRATEGY_SPEC_REGISTER.md` — a complete list of paper, author-code, and executable variants; exact equations, event timing, fill/cost assumptions and unresolved fill-ins. No code.
3. `FINAL_DATA_AND_LICENCE_DECISION.md` — public/free and optional paid paths, provider comparison, what is known, unknown, and what needs written permission.
4. `FINAL_ARCHITECTURE_AND_THREAT_MODEL.md` — approved-proposal-level design for research zone, isolated run zone, roles, permissions, runner contract, event ledger and audit trail.
5. `FINAL_VALIDATION_PROTOCOL.md` — gates, fixtures, look-ahead tests, reconciliation, costs, statistics, trial accounting and prospective evaluation.
6. `FINAL_USER_DECISIONS.md` — concise H-01 to H-10 decision sheet with recommended defaults and exact questions.
7. `FINAL_PREIMPLEMENTATION_CHECKLIST.md` — prerequisites in dependency order, separating actions possible without market data from actions blocked by vendor permissions or user decisions.
8. `FINAL_CHANGELOG.md` — exact substantive changes from the High package, with evidence and rationale.

Every material external factual claim must have a source URL, document/publication date, source type (official/author/independent/secondary) and verification status. Do not cite search snippets as if they were documents. Label direct inspection versus sub-agent findings versus inference. State limitations honestly.

The files must agree with one another. Do not preserve a recommendation in one document after rejecting it in another.

## Part 4 — Required final response

In your response:
1. State whether the design is ready for specification freeze, ready only for synthetic-fixture work, or still blocked.
2. List the remaining user decisions, preferably no more than ten, with the most consequential first.
3. Identify any unresolved facts that require vendor/broker written answers.
4. Give the exact order of next steps.
5. Name the eight files created and provide their paths.

Then stop. Do not start implementation or ask for permission to implement in the same turn.
