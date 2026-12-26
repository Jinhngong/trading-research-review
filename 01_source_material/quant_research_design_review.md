# Quantitative Trading Research Project
## Design Review, Recommendations, and Decisions for Claude Code

**Prepared:** 26 December 2026  
**Purpose:** A decision brief to accompany the two research PDFs and two video subtitle transcripts when asking Claude to independently vet the proposed research workflow.  
**Status:** Proposal only. No strategy, vendor, framework, or date split is approved by this document.

---

## 1. Executive recommendation

Build a research system that treats Claude as a research and engineering assistant, while keeping actual backtest execution deterministic, separately controlled, and reproducible. Claude should not be allowed to change strategy rules while evaluating the results of those changes, and the final holdout should not be available to the ordinary research workspace.

The project should proceed in this order:

1. Read and reconcile all source materials: both PDFs, both video subtitle transcripts, original author code, and relevant follow-up research.
2. Freeze precise, versioned mathematical specifications for the initial candidates.
3. Establish whether suitable historical data can be obtained legally and reliably from public/free sources before considering paid subscriptions.
4. Agree the data schema, cross-source reconciliation method, execution model, experiment registry, and access boundaries.
5. Build and test the data-validation and execution harness before implementing the strategy logic.
6. Reproduce the published baselines before running any sensitivity experiments.
7. Run pre-registered robustness tests, with every trial recorded.
8. Evaluate a sealed holdout only after the candidate and evaluation code are frozen.
9. Consider forward paper trading only after independent audit and explicit user approval.

**Do not build the entire agent system or purchase data at the outset.** First produce the decision-review report requested in the prompt at the end of this document. Bring that report back for a final reconciliation before implementation.

## 2. Audit of the previous proposal and Google's suggestions

### 2.1 Retain

- Treat Claude as a research engineer, not a live trade caller or an autonomous alpha oracle.
- Keep research, strategy specification, implementation, execution simulation, auditing, and reporting as distinct responsibilities.
- Make the backtest runner deterministic and independent of the LLM's reasoning.
- Freeze datasets and record hashes, code commits, configurations, dependencies, and experiment outputs.
- Preserve failed experiments and log the complete number of trials, not only successful variants.
- Audit signal timestamps, bar completion, stop/target conflicts, gaps, costs, and position sizing.
- Treat Reddit as a source of practitioner hypotheses and implementation warnings—not as evidence that a strategy is profitable.
- Use a human approval gate before changing an approved strategy or promoting a candidate.

### 2.2 Modify

**Seven agents should be treated as optional roles, not a mandatory initial build.** Seven narrow agents can create duplicated work, more coordination, context overhead, and unclear ownership. Start with a small orchestration design and split roles only when it materially improves quality. A practical first version could have:

1. Research and source-review role (academic literature, author materials, and permitted practitioner sources).
2. Strategy/data specification role.
3. Implementation role.
4. Independent read-only audit role.
5. A reporting function performed by the orchestrator or a read-only analyst.

A dedicated Reddit researcher can be added only if a compliant, useful access method is established. A dedicated reporter can be added when the project grows.

**A custom event-driven engine is a candidate, not a foregone conclusion.** Compare a small custom engine with established engines using the project's actual needs. Do not add VectorBT, Backtrader, and NautilusTrader merely to have multiple frameworks. Select one primary implementation and, if justified, one independent execution cross-check.

**Data-provider comparison must come before vendor selection.** Begin with author-provided code/data instructions and public/free sources. Paid data is a last resort requiring a separate user decision. Publicly downloadable data is not necessarily open-licensed, complete, or permitted for redistribution.

**Use the highest-reasoning Claude configuration available for difficult reviews only where useful.** Do not hard-code a model name or assume a model alias stays current. Claude Code capabilities and aliases should be checked against current official documentation when this project is actually set up.

### 2.3 Reject or do not adopt as universal rules

**Do not adopt “50–60 trades minimum” as a universal pass/fail rule.** It is at most a rough sanity check. Sample adequacy depends on effect size, variability, serial dependence, clustering, number of trials, target false-positive rate, and desired statistical power. Fifty trades can be inadequate; a much larger sample can still be misleading if observations are dependent or the strategy was selected after many trials.

**Do not make CPCV mandatory for every strategy.** Distinguish chronological walk-forward evaluation, combinatorial purged cross-validation (CPCV), and combinatorially symmetric cross-validation (CSCV). They answer different questions. CPCV/CSCV can be useful diagnostics for model/variant selection under suitable assumptions, but they do not replace a final chronological, forward-looking holdout. For a simple fixed-rule intraday strategy, a chronological development/validation/holdout design may be clearer. If labels or holding periods overlap, purging and embargo rules must be designed to match the information interval.

**Do not treat Deflated Sharpe Ratio or Probability of Backtest Overfitting as guarantees.** They are diagnostics whose interpretation depends on valid input data, proper trial accounting, and assumptions. They do not repair look-ahead bias, survivorship bias, bad fills, faulty costs, or a contaminated holdout.

**Do not treat the Reddit example of 133 hypotheses, 68 variants, 11 paper-traded strategies, and zero live promotions as evidence of a universal workflow or expected conversion rate.** It is an anecdotal case study unless its author, underlying records, definitions, and methodology can be independently verified. It can illustrate a research funnel, not validate a strategy or establish a required number of agents.

## 3. Initial strategy candidates and specification discipline

The source materials currently attached are:

- `ssrn-4416622.pdf` — *Can Day Trading Really Be Profitable? Evidence of Sustainable Long-term Profits from Opening Range Breakout (ORB) Day Trading Strategy vs. Benchmark in the US Stock Market*.
- `ssrn-4824172.pdf` — *Beat the Market: An Effective Intraday Momentum Strategy for S&P500 ETF (SPY)*.
- Two video subtitle transcripts are expected to be attached by the user. Claude must identify them by filename, map each transcript to the corresponding paper/video, and record any discrepancies. If one or both transcripts are absent or ambiguous, report that instead of assuming their contents.

### 3.1 Strategy A: 5-minute QQQ ORB

Proposed candidate identities:

- **A1:** Original QQQ 5-minute ORB baseline.
- **A2:** TQQQ implementation as a separately specified instrument-level candidate—not a mechanical 3× scaling of QQQ P&L.

The paper's baseline describes direction from the first five-minute candle (long if close exceeds open; short if close is below open; no trade on a doji), entry at the opening of the second five-minute candle, a stop at the first candle's low/high, a 10R target or end-of-day exit, 1% risk budget, and a 4× leverage cap. The paper's stated commission is $0.0005 per share, and it assumes no slippage for its baseline. See the PDF's Strategy Definition and parameter table (printed pages 4–6), results (pages 7–11), further investigation (pages 13–14), and conclusion (pages 15–16).

Items that must be resolved explicitly:

- The paper describes the second-candle open as the entry. A real implementation cannot assume it both observes a completed first candle and receives a guaranteed fill at the exact same boundary print. Specify decision latency and a realistic executable price.
- Define positive risk consistently: `R_long = entry_price - first_bar_low`; `R_short = first_bar_high - entry_price`. Reject invalid or non-positive risk distances.
- Define what happens if the second bar opens beyond the intended stop, or if a gap/price jump makes the order invalid.
- Define stop-market versus stop-limit behaviour, gap-through-stop fills, spread and slippage.
- Define how 10R is measured for short trades and how corporate actions / split adjustments are applied.
- Define intrabar stop/target ambiguity. If both are touched in an OHLC bar and the order is unknown, use finer data or an adverse-first assumption; do not choose the favourable ordering.
- Treat the paper's later ATR-stop / no-fixed-target experiments as separate exploratory variants. They are not part of the original baseline.
- Test QQQ and TQQQ on their own instrument data, prices, liquidity, costs, and leverage constraints.

### 3.2 Strategy B: SPY intraday momentum / Noise Area

Proposed candidate identities:

- **B0:** Original opposite-band stop / fixed 100% sizing implementation.
- **B1:** Current-band plus VWAP trailing-stop implementation / fixed 100% sizing.
- **B2:** Current-band plus VWAP trailing-stop implementation / dynamic volatility sizing.

These are separate versions, not an interchangeable set of flags. The paper develops from the original opposite-band stop to current-band + VWAP and then volatility-targeted sizing. See the PDF's data and model specification (printed pages 6–10), performance progression (pages 11–16), statistical investigations (pages 17–25), and FAQ / later updates (pages 30–42).

Items that must be resolved explicitly:

- The paper's prose describes absolute intraday movements, while the displayed formula appears signed. Do not choose the interpretation that produces better results. Inspect original code and author documentation; if unresolved, label both interpretations as competing specifications and ask the user to decide before freezing.
- Precisely specify the prior-session close adjustment and whether the 14-day lookback includes only completed prior trading sessions.
- Specify exactly which price is used at each HH:00 and HH:30 checkpoint (previously completed minute close, current bar open, or another value).
- Specify when a signal becomes actionable and the first executable price after that decision.
- The paper discusses semi-hourly decision and stop checks. Do not silently interpret these as continuous intrabar stops. Implement the paper's stated sampling separately from any continuous-stop variant.
- Define VWAP start time, included trades, volume source, and whether it resets each regular session.
- Define the daily volatility estimate, its lag, annualisation or scaling convention, target volatility, exposure cap, and account equity timestamp.
- Define end-of-day close execution, early closes, halts, missing bars, and exceptional sessions.
- Reconcile discrepancies between the paper's abstract, main body, tables, FAQ, and any newer author updates.

### 3.3 Source reconciliation rule

The PDF, transcript, author code, article, and later update may disagree. Create a source-conflict table with:

- Rule or claim.
- PDF quotation / page.
- Video transcript quotation / timestamp if available.
- Author-code reference / line or file.
- Newer source and publication date.
- Nature of conflict.
- Proposed interpretations.
- Consequence for backtest results.
- Recommendation and reason.
- Whether user approval is required.

Never silently merge contradictory definitions. Treat video transcripts as source evidence for what the presenter said, not necessarily as proof that the code or paper implements that rule.

## 4. Data acquisition: public/free first, paid only by approval

### 4.1 Required data strategy

The default policy is:

1. Search original author repositories, notebooks, and documented data sources first.
2. Search official exchanges, public repositories, and documented free data plans.
3. Determine which portions of both historical samples can genuinely be obtained without payment.
4. Separate freely accessible data from open-licensed data and from data that can legally be retained or redistributed.
5. Test quality and licensing before designating a source as canonical.
6. Do not purchase a subscription or accept a paid API plan without an explicit user decision.
7. If complete free data does not exist for the required history, document the gap and propose options: reduce the replication scope, use a clearly labelled partial sample, seek an authorized academic/research dataset, or request user approval for paid data.

Do not represent a recent/free sample as a faithful replication of a longer published sample.

### 4.2 Data provider/source candidates to investigate

These are candidates for research, not pre-approved vendors:

- Original authors' public Python / MATLAB code, Colab notebooks, and stated vendor references.
- Alpaca historical market data and the authors' published Alpaca ORB implementation.
- Massive (formerly Polygon) historical stock aggregates, trades, and quotes.
- IQFeed, the provider identified in the SPY paper.
- Interactive Brokers historical data, with explicit examination of its historical filtering and availability constraints.
- Databento historical trades, quotes, and order-book data for targeted execution checks.
- Exchange-operated historical data products and any genuinely public archives.
- Public datasets on research repositories or GitHub, but only after checking provenance, completeness, timestamp conventions, data license, and redistribution rights.
- Other sources Claude identifies with current official documentation.

Do not assume Yahoo Finance, Stooq, Kaggle mirrors, a free broker tier, or a public GitHub repository provides complete, accurate, licensed one-minute US equity data for the entire 2007–2026 period. Verify instrument, date coverage, interval, venue coverage, adjustment policy, and terms separately.

### 4.3 Cross-source reconciliation

A major finding in newer author-published ORB research is that identical strategy logic and dates can yield materially different results across data providers. The authors discuss phantom highs/lows, stale bars, early-close leakage, tick-to-bar assignment, and venue coverage / trade aggregation differences. Their reported differences are the authors' findings and must be independently tested; do not treat their conclusion as independently established merely because it is published by the original authors.

For overlapping data, compare at minimum:

- Timestamp alignment and bar boundary convention.
- Open, high, low, close, volume and trade count where available.
- Missing and duplicated bars.
- Flat/stale sequences.
- Price spikes and outlier highs/lows.
- Early-close and regular-session boundaries.
- Trade-condition filters and venue coverage.
- Split/dividend adjustments and symbol history.
- VWAP derived from trades versus provider-supplied bars.
- Effects of discrepancies on signals, stops, sizing, fills and final metrics.

Preserve each provider's original raw data. Do not average bars across vendors or delete a print merely because it appears in only one feed. A one-source-only print may be valid; investigate trade conditions, venue, tape reporting and provider methodology before excluding it. Record every cleansing rule and the count/value of affected observations.

### 4.4 Data contract

For every dataset, record:

- Provider, product, feed/venue, subscription tier and retrieval date.
- Instrument and symbol mapping.
- Interval, time zone, timestamp meaning (bar start/end), session scope.
- Start/end dates and actual coverage per symbol.
- Adjustment policy and corporate-action handling.
- Trade-condition / quote filtering rules.
- Data terms, license, retention and redistribution restrictions.
- Raw file hashes, normalized file hashes, schema and transformation code commit.
- Missing/duplicate/stale/outlier statistics.

## 5. Research workflow and Reddit policy

### 5.1 Evidence hierarchy

1. Peer-reviewed academic papers.
2. Working papers such as SSRN, with status and revision date noted.
3. Original author code, notebooks, data notes and follow-up posts.
4. Official exchange, regulator, broker and market-data documentation.
5. Established books and practitioner research.
6. Practitioner discussion communities, including Reddit only where access and use are permitted.

For each source, record the author, title, URL/DOI, publication or revision date, market, instruments, sample period, frequency, methodology, transaction costs, key claims, limitations and relevance to a candidate.

Search for conflicting or null results, not only supportive sources. Distinguish peer-reviewed findings, working papers, author-reported performance, independent replications, practitioner anecdotes, and hypotheses.

### 5.2 Reddit: compliance gate

Reddit is a desired discovery source, but systematic scraping, API collection, or third-party bulk collection must not be assumed permissible. Reddit's current help documentation states that the Reddit for Researchers program is the official and authorized avenue for research using Reddit data; it also restricts research through developer APIs or unauthorized third-party tools. Its Data API terms separately restrict certain uses of user content, including AI/model training without express permission.

Therefore:

- Check current official Reddit policies and the user's eligibility before any programmatic collection or systematic research.
- Do not scrape, bulk-export, bypass rate limits, use unauthorized third-party data vendors, or train/fine-tune on Reddit content.
- If authorized access is unavailable, do not build a Reddit scraper. Explain the limitation and propose compliant alternatives, such as user-supplied post URLs/excerpts where permitted, the Reddit for Researchers program where eligible, or other forums with terms that explicitly permit the intended use.
- If individual Reddit threads are reviewed, capture the post URL, subreddit, date, context, and limitations. Do not infer consensus from a few comments.
- Use Reddit to discover potential hypotheses, edge decay, broker/data issues, execution pitfalls and research leads—not to select parameters or claim an edge.

### 5.3 Evidence ledger and hypothesis register

Every material claim should have a source-backed record. Every new strategy idea should have a unique hypothesis ID, economic rationale, falsifiable prediction, asset/timeframe, required data, proposed baseline, costs, test design, failure criteria, and source links.

No new hypothesis may silently alter A1, A2, B0, B1, or B2. It becomes a separately versioned candidate after user approval.

## 6. Backtest architecture and Claude Code controls

### 6.1 Primary separation

Claude may research, draft specifications, write implementation code, inspect completed runs, and prepare reports. Actual simulation must run through a standalone, deterministic Python entry point using approved versioned specifications and fixed inputs.

The runner must not ask an LLM to decide fills, change rules, select parameters, or adjudicate metrics. It should accept an explicit run configuration, validate it, execute it, and write immutable outputs.

Every run must identify:

- Strategy ID and specification version/hash.
- Dataset ID and data hash.
- Code commit and dependency lock hash.
- Full parameters and cost assumptions.
- Execution and fill model.
- Start/end dates and data split.
- Trial family and cumulative trial count.
- Seed, if stochastic components exist.
- Logs, metrics, trades, equity curve, and audit artifacts.

Completed runs are append-only. A new configuration, code commit or dataset creates a new run.

### 6.2 Claude Code features

Evaluate current Claude Code support for `CLAUDE.md`, subagents, skills, hooks, permissions, worktrees, MCP, and CI. Do not assume features work as security boundaries merely because they appear in project instructions.

Recommended principles:

- Keep `CLAUDE.md` concise and persistent; put detailed procedures in on-demand skills or referenced documentation.
- Use subagents only where responsibilities and access boundaries are clear.
- Make the independent auditor read-only.
- Use project hooks for deterministic checks and warnings, not as the only protection for critical data.
- Use Git branches/worktrees for review and isolation of concurrent code changes.
- Enforce protected paths with operating-system / repository permissions where possible.
- Keep credentials outside source control and restrict the tools that can read them.
- Review MCP server provenance, permissions and data access before connecting it.
- Avoid direct broker order permissions during the research phase.

The final holdout must be stored outside the normal Claude Code workspace and inaccessible to ordinary research/implementation agents. A separate evaluation process should have narrowly scoped access only after the user approves the frozen candidate and run manifest. Prompts alone do not constitute access control.

### 6.3 Candidate directory layout

This is a starting proposal; Claude should amend it if a simpler structure is safer:

```text
quant-research/
├── CLAUDE.md
├── README.md
├── pyproject.toml
├── uv.lock
├── configs/
│   ├── project.yaml
│   ├── data_sources.yaml
│   └── strategies/
├── research/
│   ├── sources/
│   ├── literature/
│   ├── practitioner_notes/
│   ├── evidence_ledger.csv
│   └── hypothesis_register.yaml
├── specs/
│   ├── drafts/
│   └── approved/
├── data/
│   ├── raw/
│   ├── normalized/
│   └── manifests/
├── src/
│   ├── data/
│   ├── features/
│   ├── strategies/
│   ├── execution/
│   ├── portfolio/
│   └── metrics/
├── tests/
│   ├── unit/
│   ├── data_quality/
│   ├── execution/
│   └── lookahead/
├── scripts/
├── experiments/
│   ├── registry.json
│   └── runs/
├── reports/
│   ├── source_review/
│   ├── data_feasibility/
│   ├── replication/
│   ├── robustness/
│   └── decisions/
└── .claude/
    ├── settings.json
    ├── agents/
    └── skills/
```

The sealed holdout is deliberately not shown in this tree.

## 7. Validation and anti-overfitting protocol

### 7.1 Validation order

1. Unit tests for indicators, signals, sizing, accounting and timestamps.
2. Synthetic edge-case fixtures with known expected outcomes.
3. Data-quality audit.
4. Look-ahead and causal-timing audit.
5. Execution-model audit.
6. Baseline replication attempt.
7. Pre-registered cost / slippage / market-impact stress.
8. Pre-registered parameter-neighbourhood sensitivity.
9. Year, regime, long/short and concentration analysis.
10. Statistical uncertainty and multiple-testing diagnostics.
11. Independent review.
12. Sealed chronological holdout, once.
13. Prospective paper trading, with paper/live divergence treated as a diagnostic problem.

### 7.2 Causal and execution tests

At minimum:

- Random dataset truncation and future-data perturbation: changing or appending future observations must not alter past features/signals.
- Feature timestamp audit: every feature must be available at the decision timestamp.
- Bar convention test: distinguish bar start from bar end and completed from incomplete bars.
- Same-bar stop/target test: resolve using finer data or adverse-first handling.
- Gap-through-stop test: do not fill at a stop price that was not executable.
- Entry latency and spread test.
- Position sizing causality test: use only known account equity and volatility estimates.
- Session, DST, holiday, early-close, halt and missing-data tests.
- Short borrow / locate / trading restrictions if relevant to the instrument and strategy.
- No future revisions, adjusted data, or survivorship assumptions may leak into the historical point-in-time simulation.

### 7.3 Statistical and robustness methods

Use daily portfolio returns as a primary portfolio-level series, and trade-level results as a complementary diagnostic. Intraday trades from the same session are not automatically independent observations.

Report at least: total and annualized return, annualized volatility, Sharpe, Sortino, Calmar, maximum drawdown, drawdown duration, profit factor, win/loss distribution, expectancy net of costs, turnover, trade count, holding duration, exposure, capacity proxies, cost breakdown, and result concentration.

Add appropriate confidence intervals, block/bootstrap methods that preserve time dependence, and statistical tests that state their assumptions. Consider HAC/Newey–West errors where applicable.

Use Deflated Sharpe Ratio when the trial structure and inputs support it. Consider PBO/CSCV or CPCV only when the number and structure of tested variants justify them. Clearly distinguish these methods and state what question each answers. Do not use them as substitutes for a chronological holdout.

Do not set a universal trade-count gate. Estimate the sample needed to detect a pre-defined minimum economically meaningful net effect, with stated assumptions for variance, dependence, significance level and statistical power. If a reliable estimate is impossible, label the evidence inconclusive. Report both the raw trade count and effective / clustered observation considerations.

### 7.4 Parameter testing

Do not optimise baseline parameters. First reproduce each specified baseline.

After baseline acceptance, pre-register a small number of economically motivated nearby variants. Report the full response surface or sensitivity table, including weak and negative outcomes. Look for stable regions, not isolated maxima. Count every attempted configuration, including failed runs and abandoned trials.

No LLM-generated “confidence score” may increase position size. Position sizing must be specified mathematically, based on information available at the time, and tested separately from signal quality.

## 8. Time splits and publication-aware holdout

Do not impose one fixed calendar split on both strategies before source review.

For each candidate, identify:

- Original published sample and endpoint.
- Any subsequent author updates, code or public backtests.
- The latest period already publicly analysed using the exact or materially similar method.
- A development period for implementation and diagnostics.
- A validation period for pre-registered decisions.
- A sealed chronological period not inspected by development agents.

The ORB authors have since published an Alpaca-based implementation described as using more than ten years of free SIP-quality intraday data, and a separate author-published cross-provider data-quality analysis describing substantial provider-dependent differences. These are important new source materials to review, but they are not independent third-party validation simply because they are newer. See the links in Section 11.

For the SPY strategy, inspect the paper's FAQ and later performance updates and search for more recent studies of the exact strategy and related variants. Do not assert a newer sample endpoint unless confirmed in the underlying source.

If no sufficiently long uncontaminated holdout remains, say so. Do not repeatedly inspect and retune against the same period. Use prospective paper trading as a forward validation path if needed.

## 9. Paper trading and promotion

No live broker execution code in this phase.

A candidate may be considered for paper trading only after:

- Approved frozen specification.
- Valid and traceable data.
- Passing causal and execution tests.
- Independently reviewed code.
- Replication report with discrepancies explained.
- Net-of-cost robustness results.
- Statistical uncertainty and trial count disclosed.
- Capacity and operational risks described.
- Explicit user approval.

Paper trading should compare expected versus simulated signal timestamps, prices, spreads, slippage, rejects, missed fills, fees, and realized exposure. Do not interpret divergence as a reason to tune the strategy immediately; first investigate data, code, and execution causes.

Paper trading is not evidence that live results will match simulated results.

## 10. Required report back to the user before implementation

Claude must produce a concise but complete, source-cited decision package and STOP. The user will send the report back to ChatGPT for reconciliation before the project is finalized and implementation begins.

Required files:

1. `DECISION_REVIEW_REPORT.md` — executive summary, key findings, proposed decisions, trade-offs, disagreements, and questions requiring user input.
2. `SOURCE_RECONCILIATION.md` — PDF/video transcript/author code/follow-up source differences with page or subtitle timestamps.
3. `STRATEGY_SPEC_AUDIT.md` — candidate-by-candidate rule table, exact mathematical proposals, ambiguities, and decisions required.
4. `DATA_FEASIBILITY_MATRIX.csv` — providers and public/open datasets, per-symbol/per-interval/date coverage, feed type, price, access requirements, license, retention/redistribution rules, quality risks, and evidence URL.
5. `DATA_RECONCILIATION_PLAN.md` — how overlapping datasets will be compared without blindly averaging or deleting prints.
6. `ARCHITECTURE_PROPOSAL.md` — candidate directory structure, runner design, Claude roles, permissions, and holdout isolation.
7. `VALIDATION_PROTOCOL.md` — leakage, execution, costs, statistical testing, sensitivity, trial accounting, and promotion gates.
8. `OPEN_DECISIONS.md` — each outstanding decision, its options, recommendation, impact, and whether user approval is required.
9. `SOURCE_REGISTER.csv` — bibliographic details, URL/DOI, source type, publication/revision date, and claims supported.

The main report must include:

- A one-page executive decision summary.
- A decision matrix with `ACCEPT`, `MODIFY`, `REJECT`, or `USER DECISION` status.
- Explicit treatment of Google's suggestions: retained, modified, rejected, or not verifiable.
- A distinction between established facts, author-reported claims, practitioner anecdotes, assumptions, and Claude's own recommendations.
- Cost-conscious options, including public/free data and what cannot be established without better data.
- Any missing source or inaccessible attachment.

Do not produce code, run backtests, create a live/paper broker connection, purchase subscriptions, or change source files. It is acceptable to create only the report files listed above if the user approves report-file creation; otherwise return the report in the conversation and provide the exact proposed file contents.

**STOP after delivering the decision package. Wait for the user to send the report for reconciliation and approval.**

## 11. Reference material and current verification links

### User-provided PDFs

- `ssrn-4416622.pdf` — ORB paper. Key printed pages: strategy rules pp. 4–6; results pp. 7–11; sensitivity and ATR stop discussion pp. 13–14; conclusion pp. 15–16.
- `ssrn-4824172.pdf` — SPY intraday momentum paper. Key printed pages: Noise Area formula and data pp. 6–10; stop progression and sizing pp. 11–16; volatility and pattern analysis pp. 17–25; FAQ, updates and data discussion pp. 30–42.
- Two subtitle transcripts to be attached later. Record actual filenames and timestamps; do not assume their content in advance.

### Current external sources to re-check at execution time

- Concretum Group, *ORB Strategy Backtest in Python Using Alpaca (10+ Years of Free Data)*: https://concretumgroup.com/orb-strategy-backtest-in-python-using-alpaca-10-years-of-free-data/
- Concretum Group, *Backtesting Data Quality: Can Your Data Provider Be Trusted?*: https://concretumgroup.com/backtesting-data-quality-can-your-data-provider-be-trusted/
- Claude Code documentation, subagents: https://code.claude.com/docs/en/sub-agents
- Claude Code documentation, extension features: https://code.claude.com/docs/en/features-overview
- Claude Code documentation, hooks: https://code.claude.com/docs/en/hooks
- Reddit Help, *Developer Platform & Accessing Reddit Data*: https://support.reddithelp.com/hc/en-us/articles/14945211791892-Developer-Platform-Accessing-Reddit-Data
- Reddit Data API Terms: https://redditinc.com/policies/data-api-terms
- Bailey et al., *The Probability of Backtest Overfitting* (2017): https://doi.org/10.21314/JCF.2016.322
- Bailey and López de Prado, *The Deflated Sharpe Ratio* (2014): https://ssrn.com/abstract=2460551

**All external capabilities, prices, access rules, policies, and data coverage must be re-verified from current official sources before a final decision.**
