# ChatGPT Audit of Claude Fable Medium Decision Review

**Prepared:** 26 December 2026  
**Purpose:** Targeted review notes to accompany the Medium decision report and supporting files during a Fable High second pass.  
**Status:** Research-methodology audit only. No data was downloaded, no backtest was run, no broker or data account was connected, and no purchase was made.

## Overall verdict

The Medium report is a strong first-pass research package and materially improves the original project design. Preserve its source reconciliation, paper-versus-executable distinction, public-data-first approach, deterministic runner, and scepticism about the published performance claims.

It is **not implementation-ready**. Several decisions need another evidence pass, and some statements inside the supporting documents are inconsistent or insufficiently supported. In particular, the report's power calculation, TQQQ margin conclusion, ORB participation cap, fill/slippage definitions, and historical holdout dates require correction before the specifications can be frozen.

The High pass should be a targeted audit, not a wholesale rewrite. It should preserve the Medium files and produce a correction log showing exactly what changed and why.

## 1. Findings worth preserving

1. The supplied SPY PDF's Noise Area formula uses absolute-value bars. The text extractor dropped the visual notation; the rendered PDF and author code agree. The earlier claim that the displayed formula was signed should be withdrawn.
2. The two videos are not equivalent replications of the two papers. The ORB video uses different dates/data coverage; the momentum video tests ES/NQ futures rather than the original SPY ETF candidate.
3. A1/A2 and B0/B1/B2 need separate published-paper and executable variants. A paper's idealised fills should not be mistaken for a tradable result.
4. Free historical access is not the same as an open licence, a right to redistribute, or permission to provide market data to an AI tool.
5. The authors' cross-vendor data-quality investigation is an important warning, but its cleaning methods and charts need independent examination. Do not adopt cleaning rules selected after viewing strategy performance.
6. The project should start with a small number of responsibilities and a deterministic Python runner, not seven agents and multiple overlapping backtest frameworks.
7. The strategy set itself is selected: the candidates were surfaced because the presenter titled videos around strategies they could not break. This is a source-selection limitation that no later backtest statistic removes.
8. The ORB paper's 9,350% figure and $6.4 million terminal-value statement do not reconcile arithmetically from a $25,000 start. Do not use that ATR variant as a baseline or replication target.

## 2. Critical corrections required

### 2.1 FINRA margin analysis is outdated and over-generalised

The report relies on FINRA Regulatory Notice 09-53 to infer that a 3x leveraged ETF necessarily has a universal 1.33x intraday buying-power cap. The notice did describe a 75% maintenance requirement for a 300%-leveraged ETF and an old day-trading buying-power example using 1.333 times maintenance excess.

However, **FINRA Regulatory Notice 26-10**, published 20 April 2026, adopted new intraday margin standards effective 4 June 2026, with member-firm phase-in through 20 October 2027. It replaced the former day-trading margin provisions and states that it does not change ordinary maintenance-margin requirements. Therefore:

- The 75% standard maintenance requirement for a 3x long ETF remains relevant, subject to the applicable account, instrument and firm rules.
- The old 09-53 day-trading buying-power calculation must not be presented as the current universal intraday cap.
- Current intraday treatment depends on the amended Rule 4210, the firm's phase-in/implementation, house margin and the user's actual broker/account.
- A2 should retain a paper-replication case at the paper's 4x assumption, plus clearly labelled margin scenarios. A “broker-true” cap cannot be finalised without the specific broker, legal entity, account type and current written margin schedule.

Official sources: FINRA Regulatory Notice 26-10 (20 Apr 2026), https://www.finra.org/rules-guidance/notices/26-10 ; FINRA Regulatory Notice 09-53, https://www.finra.org/rules-guidance/notices/09-53 .

### 2.2 The power calculation is not derivable from the paper as presented

The report back-solves a per-trade standard deviation of approximately 1.84R by combining the paper's mean 0.13R per trade with annualised portfolio Sharpe 1.12, using `mean/sd = SR/sqrt(252)`. That conversion is not justified by the paper's published statistics.

The Sharpe is calculated on portfolio daily returns, while R-multiples are normalised trade P&L. The mapping is affected by changing stop distances, leverage caps, partial risk deployment, equity compounding and the distinction between notional exposure and risk budget. It cannot be assumed that the portfolio-return Sharpe maps directly to the trade-level R distribution.

Consequently, the displayed sample requirements (about 1,240 trades / 4.9 years for 0.13R, etc.) must be withdrawn as paper-derived estimates unless the raw daily return and trade-level series are obtained and reconciled. They can only be shown as a hypothetical illustration under explicit assumptions.

Better approach:
- Define the minimum economically meaningful net effect before testing.
- Use actual daily strategy returns for portfolio inference and trade-level returns as a secondary analysis.
- Estimate dependence, skew, tail behaviour and effective sample size.
- Use block-bootstrap or simulation-based power under explicit dependence assumptions.
- If only published summary statistics are available, report a scenario range and state that empirical power cannot yet be estimated.

Do not replace this with a universal 50–60 trade rule.

### 2.3 ORB's participation cap contains look-ahead bias

A1-exec currently proposes `N <= kappa * V[09:35]`, with an entry at the 09:35 bar open. The final volume of the 09:35 one-minute bar is not known at the 09:35 open. Using it to size the order leaks future information.

Replace it with one of:
- A precomputed expected-volume estimate based only on information available before the order (e.g. a predeclared historical time-of-day profile); or
- A quote/order-book liquidity constraint available at order submission; or
- A post-fill, realised participation/capacity diagnostic that does not feed back into the original order size.

The High pass must inspect every volume-based capacity rule for the same problem.

### 2.4 A1 execution and cost definitions are internally inconsistent

Resolve all of the following before freezing A1-exec:

- The proposed `O[09:35] + d*s` fill does not model a positive latency `lambda` if it still references the same 09:35 bar open. If only 1-minute bars are available, use an explicitly labelled coarse latency proxy (e.g. next-minute open) or obtain finer trade/quote data. Do not imply a one-second fill can be reconstructed from 1-minute OHLCV.
- If a fill uses the ask/bid, the spread is already embedded. Do not then charge half-spread a second time. Define whether slippage is measured from mid, bar open, quote, or execution price, and separate spread, latency, market impact and commission.
- Sizing uses the planned entry while the actual fill may differ. Report planned R, realised stop distance and realised account risk separately.
- The paper-replication rule may count a target touch as a fill, while the execution variant requires trade-through by a tick. The synthetic fixture currently mixes these conventions. Give each execution model its own explicit test expectations.
- `R_min = 0.02% of price` is a newly introduced rule, not part of the published baseline. Do not silently add it. The paper baseline should reject only invalid/non-positive risk or impossible tick/price conditions. Any additional minimum-distance filter is a separate registered variant with a stated rationale.

### 2.5 Timestamp assertions need event ordering, not a simplistic strict inequality

The validation protocol says `last_input_ts < decision_ts <= fill_ts`. At a valid bar boundary, a completed bar may become available at exactly the same timestamp as the decision (e.g. the 09:34 bar completes at 09:35:00). A strict timestamp inequality can incorrectly fail a causal implementation.

Record at least:
- `bar_start_ts`
- `bar_end_ts`
- `data_available_ts` (when the completed value could actually be consumed)
- `decision_ts`
- `order_submit_ts`
- `fill_ts`

Require `data_available_ts <= decision_ts`, order submission after the decision, and an executable fill after order submission. Same-print/same-close fills should remain separately labelled paper-idealised assumptions.

### 2.6 The historical “sealed holdout” dates are inconsistent

The report says nothing before 26 December 2026 is uncontaminated, because the candidates and their later-period performance have been publicly discussed. Yet it also lists a sealed window beginning 1 January 2026. That historical window cannot honestly be described as sealed after reading author updates and public analyses through late 2026.

Separate:
- Published-sample replication.
- Publicly known post-publication evaluation.
- A historical implementation check whose outcomes are already public (not independent OOS evidence).
- Genuine prospective evaluation beginning only after the approved specification/code/data protocol is frozen.

The true forward holdout starts after the freeze date, not 1 January 2026. If the project is frozen after the market closes on 26 December 2026, the first eligible session is the next actual US exchange session. The report may still use 2026 data for a disclosed historical diagnostic, but it must not call that a pristine holdout.

### 2.7 Replication tolerances need redesign

The proposed fixed tolerances (trade count ±2%, win rate ±2 percentage points, Sharpe ±0.15, and same-sign yearly returns in 6/7 or 14/17 years) appear arbitrary, especially when the original raw vendor datasets are unavailable and provider bars may differ.

Do not make a strategy pass/fail based on those thresholds. Use a reconciliation tree:
1. Verify identical rule semantics on synthetic fixtures.
2. Compare raw data and session/calendar coverage.
3. Compare signal days, side, entry, stop, target and exit independently.
4. Attribute differences to feed, bar construction, timestamp, corporate action, or fill model.
5. Compare resulting portfolio metrics as a range with an explained bridge.

A mismatch from the paper is a replication finding; it does not by itself refute the economic hypothesis.

## 3. High-priority source/code checks

The Medium report acknowledges that the SPY Python notebook was not read end-to-end. This must be corrected before any B specification is frozen. Retrieve and inspect the original `.ipynb` directly, preserving cell order and source, and compare it with the MATLAB implementation and paper. In particular, verify:

- `rolling(window=14, min_periods=13).mean().shift(1)` versus a strict 14-observation rule.
- The exact indexing in the daily-volatility slice (reported as `spy_ret.iloc[d-15:d-1]`), including whether it ends at `t-2` rather than `t-1`.
- Whether daily volatility uses 14 or 15 returns and how the first valid day is handled.
- `round()` versus floor share rounding.
- VWAP entry gating versus the paper's text description.
- The 1-minute decision index, `min_from_open` offset, `trade_freq`, exposure forward-fill and `.shift(1)`; reconstruct exact timestamps and fills.
- Commission minimums and whether slippage is actually charged.
- Dividend handling and prior-close adjustment.

For ORB, inspect the full author notebook and earlier Polygon implementation, but retain the paper as the source of the original QQQ baseline where the notebook is a later TQQQ-only variant. Do not allow notebook behaviour to silently overwrite explicit paper rules.

Inspect the images/charts embedded in the authors' data-quality article. The Medium report says the chart images were not read, so the per-provider values and axis labels have not yet been independently checked.

## 4. Data licensing and free-source precision

The report is right to distinguish free from open. Strengthen this further:

- “Free access” means an API/feed may cost $0; it does not establish an open licence or right to retain/redistribute.
- The exact Alpaca agreement governing the user's intended Trading API/free-market-data access needs to be established. The report identifies an AI-tool clause in the 19 Oct 2026 Master Market Data Services User Agreement, but does not prove that this is the agreement governing every relevant free-plan setup. Ask Alpaca for written clarification on local script processing, AI coding agents, derived output and retention before relying on it.
- “Scripts read data; Claude reads reports” is not automatically compliant. Derived trade-level outputs may themselves contain licensed information or be capable of reconstructing it. Define an approved output schema with the vendor or choose an appropriately licensed source.
- Massive's Developer plan is a rolling 10-year window. On 26 Dec 2026, it would not reach all the way back to January 2016. Advanced advertises all history, but is paid and subject to non-professional eligibility and deletion/retention terms.
- Databento EQUS.SIP documentation states that pre-1 June 2026 data comes from third-party packet captures with known coverage gaps. Do not treat it as an automatic gold-standard 2007+ source.
- No-source-found wording should remain bounded (“none found in the reviewed sources”), not presented as proof that no public dataset exists anywhere.
- Before any download, obtain a written data contract: access, allowed use, local storage, derived outputs, AI exposure, deletion, redistribution and post-cancellation rights.

Official sources to re-check:
- Alpaca data API: https://docs.alpaca.markets/docs/about-market-data-api
- Alpaca agreement cited in the Medium report: https://files.alpaca.markets/disclosures/library/Alpaca+-+Market+Data+-+Master+Services+Agreement.pdf
- Massive pricing: https://massive.com/pricing?product=stocks
- Massive market-data terms: https://massive.com/legal/market-data-terms-of-service
- Massive history windows: https://massive.com/knowledge-base/article/how-much-historical-stock-data-does-massive-have
- Databento EQUS.SIP: https://databento.com/docs/datasets/equs-sip

## 5. Architecture issues to resolve

1. Raw data outside the Git repo is not enough if it remains readable by the same OS user running Claude Code. A script that can read it can potentially be invoked or modified by Claude. The data/runner process needs a real boundary, e.g. separate service/container/user with narrowly defined inputs and outputs, and no raw-data mount or API key in Claude's environment.
2. A separate OS user is meaningful only if the research user cannot read the evaluator user's files or credentials. Do not claim isolation if the Claude process can access the path, keychain item, mounted disk or network endpoint.
3. `chmod a-w` is not an immutable audit trail; the owner can change permissions. JSONL is append-oriented but not inherently tamper-proof. Define whether the goal is accidental-change prevention or protection against a compromised agent, and use Git-signed commits, hashes and/or remote append-only/WORM logs accordingly.
4. The runner must enforce an allowed date range and candidate list. It must not allow the development Claude process to request arbitrary dates through a vendor API key.
5. There is tension between “auditor has Read/Grep/Glob only” and “auditor writes/runs an independent implementation.” Decide whether to keep a strictly read-only auditor and rely on deterministic fixtures/CI, or create a separate independent implementation role with controlled access. Do not describe both as the same role.
6. Avoid estimating engine size in lines of code before specifications are settled. The priority is a small auditable engine, not an arbitrary 40-line or 500–800-line target.

## 6. Research/Reddit claims

The Medium report correctly labels Reddit policy as not first-hand verified. Keep that uncertainty explicit. “Manual only” is a prudent temporary default, not a proven universal rule. Do not claim programmatic access is categorically unavailable based on secondary reports when the primary terms were blocked. The next pass should identify the current official policy, permitted access route and intended-use restrictions. Until verified, no scraper/API integration should be built.

The original Google summary was not supplied as a file to the Medium run. The next pass must receive `GOOGLE_RESEARCH_SUMMARY_FOR_AUDIT.md` and verify its claims, especially the “133 hypotheses / 68 variants / 11 paper-traded / zero live promotions” anecdote and all linked Reddit/Claude threads. Treat anecdotal build metrics as unverifiable unless the underlying post and context support them.

## 7. Recommended High-pass outcome

The High pass should not implement or backtest. It should produce:

- A correction matrix: Medium finding, High verification, correction, evidence, impact.
- A revised open-decision list, no more than 10 genuine user decisions.
- A revised strategy-spec audit preserving distinct paper/code/execution variants.
- A revised data and licensing matrix, separating free access, open licence, paid access, retention and AI-use rights.
- A revised architecture and validation protocol.
- A changelog of all material edits; retain the original Medium files unchanged.

The project remains in design review. No code, data downloads, subscriptions, API credentials, broker connections, backtests, paper trading or live execution should be initiated until the user and the second reviewer reconcile the decision package.
