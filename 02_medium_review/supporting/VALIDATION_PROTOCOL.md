# VALIDATION_PROTOCOL.md

**Status:** proposal for review, 26 Dec 2026. Nothing here has been run. No backtest, code or data pull was performed to write it.
**Scope:** A1, A2 (QQQ/TQQQ ORB) and B0, B1, B2 (SPY Noise Area momentum). Later hypotheses reuse the same gates.

Labels used: **[FACT]** verifiable from a cited source, **[AUTHOR]** author-reported and not independently verified, **[ANECDOTE]** practitioner/video claim, **[ASSUMPTION]**, **[REC]** my recommendation.

---

## 1. Order of work (gates)

A gate is passed only when its artefact exists in the run registry. A later gate never repairs an earlier one.

| # | Gate | Artefact | Blocks |
|---|------|----------|--------|
| G0 | Frozen spec per candidate (hash) | `specs/approved/<ID>-vN.md` | everything |
| G1 | Data contract + quality audit per dataset | data manifest, audit report | G3+ |
| G2 | Engine correctness on synthetic fixtures | fixture test report | G3+ |
| G3 | Causality (look-ahead) tests | perturbation/truncation report | G4+ |
| G4 | Baseline replication on the paper's sample | replication report with tolerance verdict | G5+ |
| G5 | Pre-registered cost/execution stress | stress table (all cells) | G6+ |
| G6 | Pre-registered parameter neighbourhood | full response surface | G7+ |
| G7 | Breakdown + concentration + capacity | breakdown report | G8 |
| G8 | Statistical inference + trial-adjusted diagnostics | stats report | G9 |
| G9 | Independent read-only audit | audit memo | G10 |
| G10 | Sealed holdout, **once**, by separate evaluator | holdout report | G11 |
| G11 | Forward shadow/paper tracking (later phase, separate approval) | — | promotion |

Replication tolerance (G4) is declared **before** the run. Proposed [REC]: trade count within ±2%, win rate within ±2 percentage points, Sharpe within ±0.15, and same-sign yearly returns in at least 6 of 7 years (A) / 14 of 17 (B). A miss is not a failure of the strategy; it is a finding to explain (data vendor, timing convention, or spec ambiguity) before anything else proceeds. Note the papers' own data (IBKR for ORB, IQFeed for SPY) will probably not be the data we use, so an exact match is not expected. [FACT: ORB PDF p.6; SPY PDF p.6]

---

## 2. Synthetic fixtures (G2)

Hand-built minute series with known answers. Each fixture is a tiny CSV plus an expected trade list. The engine must match exactly.

**ORB fixtures**
1. Green first candle → long at 09:35 open; red → short; open = close → no trade.
2. First candle with open = close to the cent but high ≠ low (doji with range) → no trade.
3. Entry price already at/through the stop (09:35 open ≤ first-candle low for a long) → `R ≤ 0` → trade rejected and logged, not sized.
4. `R` tiny (one cent) → share count hits the 4× cap; verify `floor(min(0.01·A/R, 4·A/P))`.
5. Stop hit inside a minute bar → fill at stop price minus slippage (stop-market model).
6. Bar **opens** beyond the stop (gap through) → fill at the bar open, not the stop price.
7. Stop and 10R target inside the **same** minute bar → adverse-first: stop fills. Flag the trade as `ambiguous_bar=1`.
8. Target touched exactly (high = target) → pre-declared rule (proposed: touch is not a fill; require trade-through by one tick) and a sensitivity run with touch = fill.
9. No stop, no target → exit at the session's last regular bar. Early-close day (13:00 ET) → exit at 13:00, not 16:00.
10. Short-side mirror of 3–8.
11. Split day for TQQQ (e.g. a 2:1 split) → sizing uses as-traded prices; no phantom gap.
12. Missing 09:30–09:34 minutes (halt/outage) → no trade, logged.

**Noise Area fixtures**
1. 14 identical prior days → σ at each minute equals the known constant; bands equal `ref × (1 ± σ)`.
2. Gap up → lower band anchored to prior close, upper band to today's open; gap down mirrored.
3. Price crosses the band at 10:17 and stays out → entry happens at the 10:30 decision, not earlier.
4. Price outside at 10:30, back inside at 10:42, outside again at 11:00 → sampled-stop spec holds through; continuous-stop variant exits at 10:42. Both expected results are stored, one per spec.
5. Long position, price below VWAP but above upper band at a checkpoint → B1/B2 exit; B0 holds.
6. Direct flip (above upper band at 11:00, below lower band at 11:30) → B0 reverses in one step; B1/B2 exit then enter per the frozen rule.
7. Fewer than 14 prior sessions available → no trading.
8. Half-day inside the lookback → that day contributes only the minutes it has; define and test the averaging denominator.
9. Volatility sizing: known 14 daily returns → known σ → known share count; cap at 4×; `AUM` taken from prior close.
10. Final exit at the close; early-close day handled.

---

## 3. Causality tests (G3)

1. **Future perturbation.** Multiply every price after timestamp `T` by random noise. All signals, bands, sizes and fills with timestamp ≤ `T` must be bit-identical. Run for ≥200 random `T`, including mid-session.
2. **Truncation.** Run on data ending at day `D`; then on data ending at `D+k`. The first run's trades must be a prefix of the second's.
3. **Decision-time ledger.** Every trade row stores `decision_ts`, `last_input_ts`, `fill_ts`. Assert `last_input_ts < decision_ts ≤ fill_ts`. A fill at the *same* price print used to make the decision is a violation unless the spec explicitly labels it "paper-idealised" (see STRATEGY_SPEC_AUDIT §A-timing, §B-timing).
4. **Bar-stamp convention.** For each vendor, a test that proves whether a bar stamped 09:30 covers 09:30:00–09:30:59 or 09:29:00–09:29:59. A one-minute shift silently converts a causal backtest into a look-ahead one.
5. **Adjusted-data leak.** Re-download a past window on two dates; adjusted prices must not change in a way that alters historical signals. For sizing and cent-denominated costs, use as-traded prices (see §5.4).
6. **Sizing causality.** `A` (equity) and σ used for sizing must be computable from data through the prior close only.
7. **Session calendar.** DST transitions, holidays, early closes (day after Thanksgiving, 24 Dec, 3 Jul), unscheduled closes, market-wide circuit-breaker days (9, 12, 16, 18 Mar 2020) each get an explicit expected-behaviour row.

---

## 4. Execution and cost stress (G5) — pre-registered grid

The papers' cost assumptions are optimistic and differ from each other. [FACT] ORB: $0.0005/share commission, zero slippage (ORB PDF p.5–6, Table 1). [FACT] SPY: $0.0035/share commission + $0.001/share slippage (SPY PDF p.10, p.24–25). [AUTHOR] the $0.001 figure comes from ~1,000 $100k market orders over "a few trading days in April 2024", measured against the minute-bar open (SPY PDF p.24–25). That is a small, single-regime sample on one account size and it does not include the half-spread relative to mid in any transparent way.

**Why slippage dominates for A.** Cost per trade in R-units = `2·s / R` where `s` is per-share one-way slippage and `R` the stop distance in dollars. With the paper's own example (TQQQ, 5%-ATR stop ≈ $0.08, ORB PDF p.14), one cent each way costs 0.25R per trade against a claimed edge of well under that. [ANECDOTE] Video 1 reports the 5%-ATR TQQQ variant going from +$6.6M at zero slippage to a 26% loss at 2¢ (transcript lines 127–137). This is arithmetic we can verify once an engine exists; it is the single most important stress for A2.

Grid (every cell reported, none dropped):

| Dimension | Levels |
|-----------|--------|
| One-way slippage, $/share | 0, 0.0025, 0.005, 0.01, 0.015, 0.02, 0.03 |
| Slippage model | fixed cents; half quoted spread at decision time (needs NBBO); spread + size-proportional impact |
| Commission, $/share | paper value; 0.0035 (IBKR fixed entry tier); 0.005 |
| Entry latency | fill at next bar open (paper-idealised); +1 s; +5 s; next-minute close |
| Stop fill | at stop price (optimistic); stop + slippage; next trade print after trigger; worst price of trigger bar (pessimistic bound) |
| Same-bar ambiguity | adverse-first (baseline); 1-second/trade data resolution where available |
| Short side | no borrow cost; with ETF borrow fee and SSR-day uptick restriction (Rule 201) |
| Account size | $25k, $100k, $1M, $10M — with a participation cap (e.g. ≤1% of that minute's consolidated volume) |

[ANECDOTE] Video 1 notes that the compounded TQQQ account eventually sends single orders larger than the whole Nasdaq-venue minute volume (lines 114–121). A participation cap must be in the baseline engine, otherwise compounded equity curves are fiction at the right-hand end.

**Regulatory/margin realism to model or explicitly waive** [FACT, verify at freeze]: FINRA day-trading buying power of 4× applies to maintenance-margin *excess* and is lower for leveraged ETFs (3× ETF requirement is 3× the standard 25%, i.e. 75%, so the effective cap on TQQQ is ~1.33×, not 4×). The ORB paper applies 4× to TQQQ (ORB PDF p.10). This needs checking against current FINRA Rule 4210 and broker practice; if confirmed it changes A2 sizing materially and is listed as a user decision. Also note FINRA's 2025–26 changes to the pattern-day-trader $25,000 rule — verify current status at freeze.

---

## 5. Data-source sensitivity (links to DATA_RECONCILIATION_PLAN.md)

1. Run the frozen baseline on each available vendor over the common window. Report trade-level diffs, not just headline metrics.
2. Classify every differing trade by cause: direction flip (first-candle open/close differ), stop distance change (first-candle high/low differ), exit path change (later bar high/low differ), calendar/session difference.
3. A1/A2 are unusually sensitive: one phantom print in the first five minutes changes the stop distance, hence size, hence the whole day's P&L. B is less sensitive to single prints at checkpoints but sensitive to the 09:30 open print and to VWAP inputs.
4. **Adjustment policy [REC].** Signals that are ratios (B's `close/open − 1`, bands) are invariant to split adjustment within a day but not to dividend adjustment of the *prior close* on ex-dividend days. Cent-denominated costs and share counts need as-traded prices. Baseline: store raw as-traded bars plus a corporate-action table; derive adjusted views in code. Never mix adjusted prices with cents-per-share costs.

---

## 6. Parameter neighbourhood (G6)

No optimisation. One-at-a-time and small two-way grids around the published value, fixed in advance, every cell reported.

| Candidate | Parameter | Published | Pre-registered neighbourhood |
|-----------|-----------|-----------|-------------------------------|
| A1/A2 | Opening range length | 5 min | 3, 5, 10, 15 |
| A1/A2 | Target | 10R | 5R, 10R, none (EoD) |
| A1/A2 | Risk budget | 1% | 0.5%, 1% |
| A1/A2 | Leverage cap | 4× | 1×, 2×, 4× (A2 also the Reg-T-correct cap) |
| B0–B2 | Lookback | 14 days | 7, 10, 14, 20, 30 |
| B0–B2 | Volatility multiplier | 1.0 | 0.8, 1.0, 1.2, 1.5 |
| B0–B2 | Decision spacing | 30 min | 15, 30, 60 |
| B2 | σ target / cap | 2% / 4× | 1%, 2% / 2×, 4× |

That is 10 + 12 cells before interactions. Every cell increments the trial counter. The ATR-stop family from the ORB paper's §4 (ORB PDF p.13–15) is **not** in this grid: it is a separate hypothesis (H-A3) with its own registration, because the authors selected it from a heatmap after seeing results.

Pass criterion [REC]: the published cell is not an isolated maximum; sign of net expectancy is stable across adjacent cells; no cliff between neighbours.

---

## 7. Breakdowns, concentration, capacity (G7)

Report for every candidate, net of the central cost assumption:

- By calendar year, by long/short, by day of week, by VIX tercile at the open, by overnight-gap tercile.
- Concentration: share of total P&L from the best 1, 5, 10, 20 days; P&L with those days removed; longest stretch without a new equity high; worst rolling 12 months. [ANECDOTE] Video 2 reports that removing the 10 best of ~1,700 days cuts NQ profit from ~$19.4k to ~$7.3k and that 2025 was essentially one month (lines 91–96, 185–187). Treat this as a hypothesis about the SPY version to test, not as a result.
- Beta and correlation to buy-and-hold on daily returns, with HAC standard errors.
- Capacity: median and 5th-percentile ratio of the minute's consolidated volume to order size at each account size; fraction of trades breaching the participation cap.
- Leverage-cap incidence: share of trades sized by the 4× cap rather than the 1% risk rule. [AUTHOR] 60% of QQQ trades (ORB PDF p.10). [ANECDOTE] 85% in Video 1's wider-stop variant (lines 203–206). When the cap binds, "1% risk" is not what is being tested; broker margin is.

---

## 8. Statistics (G8)

### 8.1 Unit of observation
Primary: **daily** portfolio return series (zero on no-trade days). Secondary: trade-level R-multiples. Trades within a day in B are not independent (same trend day, flip trades), so trade-level t-stats overstate evidence. A is one trade per day, so the two views coincide.

### 8.2 Uncertainty
- Sharpe ratio standard error with Lo's (2002) autocorrelation adjustment, and the non-normal form `SE(SR) ≈ sqrt((1 − γ₃·SR + (γ₄−1)/4·SR²)/T)` in per-period units. Skew matters here: both strategies are positively skewed lottery-like payoffs (A wins 24% of the time; B 37–43%). [AUTHOR: ORB PDF p.8; SPY PDF p.16, Table A1]
- Stationary bootstrap (Politis & Romano 1994) on daily returns, block length chosen by the automatic rule and also reported at 5, 10, 20 days. Report 90% and 95% intervals for mean daily return, Sharpe, max drawdown and CAGR.
- HAC/Newey–West errors for alpha/beta regressions.
- Sign-randomisation placebo (keep entries/exits, randomise direction, ≥1,000 draws). This tests whether direction carries information separately from the stop/exit structure. [ANECDOTE] Both videos report doing this (V1 lines 79–90; V2 lines 151–159); we should reproduce it rather than rely on it.

### 8.3 Why "50–60 trades" is not a rule — a power calculation instead

Required sample for a one-sided test at level α with power 1−β, effect δ (mean per-trade net result) and per-trade standard deviation s, assuming independence:

`n = ((z_{1−α} + z_{1−β}) · s / δ)²`

Illustration with the ORB paper's own numbers [ASSUMPTION: s back-solved from the reported figures]. Mean = 0.13R per trade, annual Sharpe 1.12, one trade per day → per-trade mean/sd = 1.12/√252 ≈ 0.071 → s ≈ 1.84R.

| Minimum net effect δ | n at α=5%, power 80% | Years at 1 trade/day |
|---------------------|----------------------|----------------------|
| 0.13R (paper's gross claim) | ≈ 1,240 | ≈ 4.9 |
| 0.08R | ≈ 3,280 | ≈ 13 |
| 0.05R | ≈ 8,400 | ≈ 33 |

With 60 trades the standard error is 1.84/√60 ≈ 0.24R; the smallest effect detectable at 80% power is ≈ 0.59R, more than four times the claimed edge. Sixty trades can neither confirm nor reject this strategy.

Equivalent in Sharpe terms: expected t-statistic ≈ `SR_annual × √years`. A true Sharpe of 1.0 observed for 1.5 years gives an expected t of 1.22 and roughly a one-in-three chance of clearing 1.645. A true Sharpe of 0.5 needs about 25 years for 80% power. **Consequence: any holdout of one to two years is too short to confirm these strategies on its own. It can only catch gross failure.** [REC]

Adjustments that all push the required sample **up**:
- Positive serial correlation or volatility clustering → effective sample smaller than n.
- Multiple trials → the hurdle is higher than 1.645 (Harvey, Liu & Zhu 2016 argue for t > 3 for newly proposed factors).
- Fat right tail (a few 10R or trend days carry the mean) → s is poorly estimated and the normal approximation is weak; use the bootstrap.
- Post-publication decay: McLean & Pontiff (2016) find anomaly returns fall materially out of sample and further after publication, so δ should be set below the published figure.

**Procedure [REC].** Before G4, the user fixes for each candidate a *minimum economically meaningful net effect* (e.g. "net Sharpe ≥ 0.5 after 1¢ slippage" or "net expectancy ≥ 0.05R"). We then report: achieved n, effective n, the power to detect that effect, and a three-way verdict — **supported / inconclusive / contradicted**. "Inconclusive" is an acceptable and likely outcome.

### 8.4 DSR, PBO/CSCV, CPCV — what each answers and whether to use it

| Method | Question it answers | Needs | Use here? |
|--------|--------------------|-------|-----------|
| **Deflated Sharpe Ratio** (Bailey & López de Prado 2014) | Is the best observed Sharpe still significant after allowing for the number of independent trials, sample length, skew and kurtosis? | An honest count of effective independent trials and the variance of trial Sharpes | **Yes, as a diagnostic**, for our own trials. Caveat: we cannot count the authors' trials (heatmaps in ORB §4; VM/lookback sweeps and 33 futures in the SPY FAQ) nor the wider community's. Report DSR under several assumed trial counts (ours only; ours + authors' disclosed; ×10) rather than one number. |
| **PBO via CSCV** (Bailey, Borwein, López de Prado & Zhu 2017) | When I pick the best of N configurations in-sample, how often does it land below the median out of sample? It assesses the *selection process*, across combinatorially symmetric splits of a T×N performance matrix. | A matrix of returns for many configurations | **Only for G6**, and only if we actually select among variants. For a single frozen baseline there is no selection, so PBO is undefined/uninformative. |
| **CPCV** (López de Prado 2018, ch. 12) | What is the *distribution* of out-of-sample performance across many train/test paths, with purging and embargo to stop label leakage? Designed for fitted models with overlapping labels. | A model that is trained; label horizons | **Not by default.** These are fixed rules with nothing fitted and positions flat overnight. The only cross-day dependence is the 14-day lookback (B) / ATR (A-variants) and equity compounding. CPCV adds complexity without answering a question we have. Revisit if a later hypothesis involves fitting. |
| **White's Reality Check / Hansen's SPA** | Does the best of N rules beat a benchmark after data-snooping across the N? | Full set of rules tried | Optional for G6 if a grid winner is ever proposed for promotion. |

CSCV and CPCV are different things: CSCV is a symmetric split of a *performance matrix* to estimate overfitting probability of a selection rule; CPCV is a *cross-validation scheme* generating multiple backtest paths for a trained model. Neither replaces a chronological holdout, and none of these repairs look-ahead, bad fills, wrong costs or a contaminated holdout.

### 8.5 Trial accounting
Append-only registry. A trial is any run whose metrics someone could look at: every config, every vendor, every cost cell, crashed and abandoned runs included. Fields: trial ID, family (replication / stress / neighbourhood / hypothesis), spec hash, data hash, code commit, who/what launched it, whether results were viewed. Family-wise counts feed the DSR. Stress cells applied to a frozen rule are counted but flagged as non-selection trials.

---

## 9. Time splits and holdout (summary; detail in DECISION_REVIEW_REPORT §7)

No single calendar split. Per candidate:

| Period | A1/A2 | B0/B1/B2 |
|--------|-------|----------|
| Replication (in-sample for the authors) | 2016-01-01 → 2023-02-17 [FACT ORB PDF p.6] | 2007-05 → 2024-04 [FACT SPY PDF p.6] |
| Post-publication, already publicly summarised | 2023-02-18 → ~Oct 2026 (author updates; Video 1) | 2024-05 → Aug 2025 (author FAQ Q24, SPY PDF p.41–42); futures analogue to Oct 2026 (Video 2) |
| Proposed validation window (we look, pre-registered tests only) | 2023-02-18 → 2025-12-31 | 2024-05-01 → 2025-12-31 |
| Proposed sealed window (we never look until G10) | 2026-01-01 → freeze date | 2026-01-01 → freeze date |
| Forward | freeze date onward | freeze date onward |

**Honest status: no pristine holdout exists.** The reason these two strategies are on the table is that a public video series reported them as survivors through October 2026. That is selection on the outcome. The sealed 2026 window therefore tests *our implementation and cost model* against data we have not tuned on; it is not independent evidence of the edge, and at roughly one year it is underpowered (§8.3). The only fully clean evidence available is forward data collected after the spec is frozen. [REC]

Holdout mechanics: see ARCHITECTURE_PROPOSAL.md §5. One evaluation, by a separate program and OS account, after a signed run manifest. A second look requires a new candidate version and is reported as a second look.

---

## 10. Promotion gates and prohibited shortcuts

A candidate may be proposed for forward shadow tracking only if: G0–G10 artefacts exist; net expectancy is positive at the central cost assumption **and** at the pre-declared pessimistic one; the result is not carried by fewer than a pre-declared number of days; power/verdict stated; trial counts disclosed; user approves in writing.

Prohibited:
- Choosing between spec interpretations by which performs better.
- Adding a filter after seeing a drawdown (that is a new hypothesis ID).
- Any LLM-produced "confidence" entering position size. Sizing is a formula in the spec.
- Re-opening the sealed window.
- Reporting compounded dollar outcomes without the participation cap and without the non-compounded (fixed-fraction, additive R) view beside them.

---

## References

- Bailey, D. & López de Prado, M. (2014). The Deflated Sharpe Ratio. *J. Portfolio Management* 40(5). https://ssrn.com/abstract=2460551
- Bailey, D., Borwein, J., López de Prado, M. & Zhu, Q. (2017). The Probability of Backtest Overfitting. *J. Computational Finance* 20(4). https://doi.org/10.21314/JCF.2016.322
- López de Prado, M. (2018). *Advances in Financial Machine Learning*, ch. 7 and 12. Wiley.
- Harvey, C., Liu, Y. & Zhu, H. (2016). …and the Cross-Section of Expected Returns. *RFS* 29(1). https://doi.org/10.1093/rfs/hhv059
- Lo, A. (2002). The Statistics of Sharpe Ratios. *FAJ* 58(4). https://doi.org/10.2469/faj.v58.n4.2453
- Politis, D. & Romano, J. (1994). The Stationary Bootstrap. *JASA* 89(428). https://doi.org/10.1080/01621459.1994.10476870
- White, H. (2000). A Reality Check for Data Snooping. *Econometrica* 68(5). https://doi.org/10.1111/1468-0262.00152
- Hansen, P. R. (2005). A Test for Superior Predictive Ability. *JBES* 23(4). https://doi.org/10.1198/073500105000000063
- McLean, R. D. & Pontiff, J. (2016). Does Academic Research Destroy Stock Return Predictability? *J. Finance* 71(1). https://doi.org/10.1111/jofi.12365
