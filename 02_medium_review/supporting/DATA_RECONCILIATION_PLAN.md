# DATA_RECONCILIATION_PLAN.md

**Prepared:** 26 Dec 2026. A plan only. No data was downloaded and no account was opened.

## 1. Why this matters more than usual here

[AUTHOR-REPORTED, 12 Apr 2026] Concretum ran the ORB logic on Massive, Alpaca, IQFeed and Interactive Brokers for about ten years, plus Databento on a ~750-day overlap, and reports "final portfolio values ranging from $226k to $726k under identical strategy logic". Named causes: prints that appear in one feed only; stale bars (an IBKR re-download in March 2026 showed "more than 350 out of 390 one-minute bars" unchanged in some sessions, where their 2023 download of the same days did not); bars after the official close on half-days; trades assigned to different minutes; venue coverage. On Databento, 16 of 753 days (2.1%) gave a different trade direction.
https://concretumgroup.com/backtesting-data-quality-can-your-data-provider-be-trusted/

How to treat this:
- It is a credible warning and it is consistent with how ORB works (direction, stop and size all hang on five one-minute bars).
- It is the authors' own analysis of their own strategy. Per-vendor figures are in chart images only, the cleaning tool (`concretum_tests`) is internal, and the conclusion that cleaned data "confirm … our original paper" was reached with a cleaner the authors built while looking at this strategy's results.
- Their November 2026 update still shows an 11% (H/L stop) and 38% (ATR stop) gap between Alpaca and Massive **after** cleaning, "mostly from a handful of days".
- So: test it independently, and treat any cleaning rule as a degree of freedom that is fixed before strategy results are seen.

## 2. Principles

1. **Raw is immutable.** Each vendor's files are stored as delivered, hashed, never edited.
2. **No blending.** No averaging bars across vendors, no "consensus" series, no deleting a print because only one vendor has it.
3. **Filter by rule, not by outcome.** A cleansing rule is written down with its rationale and applied by code *before* any backtest on that data is viewed. Each rule reports how many bars and how much price it touched.
4. **Run the strategy on each vendor separately.** The comparison of interest is at the level of signals and trades, not only bars.
5. **Scripts read the data; the agent reads the reports.** See ARCHITECTURE_PROPOSAL §2 for the licence reason.

## 3. Proposed sources and overlap windows

Subject to OPEN_DECISIONS D-01 to D-03.

| Role | Source | Window | Cost |
|------|--------|--------|------|
| Primary for A (QQQ, TQQQ) and for B from 2016 | Alpaca free plan, `feed=sip`, `adjustment=raw` | 2016 → pinned end date | $0 |
| Overlap check | Massive Basic (free) | most recent 2 years | $0 |
| Deeper overlap, optional | Massive Developer (10 years, incl. trades) | ~Dec 2016 → | $79 for one month, delete after |
| SPY 2007–2015, optional | One-off purchase (Kibot or FirstRate) or Massive Advanced | 2007 → 2015 | paid; your decision |

With only free sources the overlap is two years of Alpaca vs Massive. That is enough to measure day-level disagreement rates and their effect on trades. It is not enough to certify either vendor for 2016–2023.

## 4. Normalisation (one canonical schema per vendor, kept separately)

`ts_utc_start, ts_et_start, session_date, open, high, low, close, volume, trade_count (if any), vwap_vendor (if any), vendor, feed, adjustment, retrieved_at, source_file_hash`

Steps, each a logged transformation:
1. Convert to bar-start timestamps in UTC; derive Eastern time with the tz database (DST-safe).
2. Attach the exchange calendar (`exchange_calendars`, XNYS): regular open/close per date, early closes, holidays.
3. Tag each bar `pre / regular / post / outside-calendar`. Keep all; analyses select `regular`.
4. Do **not** forward-fill missing minutes in the stored file. Record gaps. Any fill needed by a strategy (e.g. `σ[t, m]` for a missing minute) is a spec rule, not a data rule.
5. Corporate actions go in a separate table (splits, dividends, with ex-dates) from an independent source, cross-checked against the vendor's adjusted series.

**Bar-stamp proof.** For each vendor, check that on a normal day the bar stamped 09:30 ET has the day's largest opening volume and that the last regular bar is stamped 15:59; on a known half-day (e.g. 27 Nov 2026) the last regular bar is 12:59. A vendor that stamps bar *end* would show 16:00 and 13:00.

## 5. Bar-level comparison on overlapping dates

Per symbol, per vendor pair, per session and per minute:

| Check | Measure | Why it matters to these strategies |
|-------|---------|-------------------------------------|
| Presence | Minutes present in one vendor only; duplicated timestamps | Missing opening bars cancel an ORB trade; gaps distort VWAP |
| Session boundary | Any `regular`-tagged bar at or after the official close on early-close days | Authors' "early-close leakage"; affects end-of-day exit |
| OHLC difference | Signed and absolute difference in each field, in cents and in basis points; share of bars differing by ≥1¢, ≥2¢, ≥5¢ | Stop distance for A is first-candle high/low |
| Extreme prints | Bars whose high (low) exceeds the other vendor's by more than `k` × that minute's median range, with no confirming trade in adjacent minutes | "Phantom highs/lows" → false stop-outs or false 10R targets |
| Stale runs | Runs of ≥ `n` consecutive bars with `O=H=L=C` and unchanged from the previous close during regular hours for a liquid ETF | Authors' IBKR finding |
| Volume | Ratio of per-minute and per-day volume; compare day totals with an independent consolidated daily volume | Venue coverage; drives VWAP and the participation cap |
| Trade count | Where both report it | Aggregation and condition filtering differences |
| Open print | Vendor's 09:30 bar open vs official primary-exchange opening price (from daily data) | Anchors every Noise Area band; first-candle direction |
| Close print | Last regular bar close vs official close | Prior-close reference for B; end-of-day exit |
| Minute assignment | Cross-correlation of minute returns at lags −1, 0, +1 | Detects a systematic one-bar shift between vendors |
| Re-download stability | Pull the same past month twice, weeks apart; diff | Authors report the same vendor changing over time |
| Adjustment | Adjusted ÷ raw ratio constant between corporate actions and stepping only on ex-dates | Catches silent or revised adjustments |
| VWAP inputs | Bar-approximated VWAP (typical price × volume) per vendor; where trades are available, true trade VWAP | B1/B2 stop and entry gate |

`k` and `n` are fixed before looking at strategy results. Proposed starting values: `k = 5`, `n = 10`; both are sensitivity-tested.

**Investigating a one-vendor print.** Before any print is treated as bad: pull the trade-level record for that minute if a trades endpoint is available (Alpaca historical trades; Massive Developer); read its sale-condition codes and reporting venue; check whether it is flagged as late, out-of-sequence, odd-lot, average-price, derivatively priced or otherwise not eligible to update the consolidated high/low/last; check the vendor's documented bar-building rule. A print that was eligible under SIP rules is real, however inconvenient. The outcome is a labelled record (`eligible / ineligible-by-rule / unresolved`), not a deletion.

## 6. Strategy-level impact (the comparison that decides anything)

Run each frozen `-paper` spec on each vendor over the common window, same code commit, same costs.

1. **Signal table per day.** A: direction, `O1, C1, H1, L1, P, R, N`. B: at every decision time, `p, UB, LB, VWAP`, desired position.
2. **Disagreement rates.** Share of days with different direction (A); different `R` by more than 1¢ and by more than 5%; different share count; different exit type (stop/target/close); different position at each decision time (B).
3. **Attribution.** For each differing day, classify the cause using §5's checks: opening print, first-candle extreme, later extreme print, missing bar, calendar, VWAP/volume.
4. **P&L bridge.** Decompose the difference in total net R (and in final equity, shown separately because compounding amplifies early differences) into those cause buckets, and report how many days account for 50% and 90% of the gap.
5. **Metric spread.** Trade count, win rate, mean R, Sharpe, max drawdown per vendor, side by side, with bootstrap intervals so that a vendor gap can be compared with sampling noise.

Decision rule, fixed now: if vendors disagree on more than a pre-declared share of trade days, or if fewer than ten days explain most of the performance gap, the candidate's result is reported **as a range across vendors**, not a point.

## 7. Canonicalisation rules (proposed; each is a logged, counted transformation)

| Rule | Action | Rationale |
|------|--------|-----------|
| R1 | Drop bars outside the exchange calendar's regular session for regular-hours analyses | Removes early-close leakage; objective |
| R2 | Exact duplicate timestamps: keep one if identical, otherwise flag the session | Objective |
| R3 | Sessions missing any of the bars 09:30–09:34 (A) or the 09:30 bar (B): no trade, logged | A spec rule, applied identically to all vendors |
| R4 | Prints classified `ineligible-by-rule` under §5: create a **second** dataset version with the bar's high/low recomputed without them; keep both | Never silently replaces raw |
| R5 | Stale-run sessions: flag, do not repair. Exclude the session from that vendor's run and report the count | A repaired day is invented data |
| R6 | Nothing else | Anything further needs a written proposal and approval |

Every dataset version gets an ID and hash. Run manifests name the version. A result is always "A1-paper on Alpaca-SIP-raw-v1", never "A1".

## 8. What cannot be established

- **With free data:** anything about SPY in 2007–2015 (most of B's sample, including 2008, which carries much of the published return: +63.4% in 2008 per the paper's monthly table, p.31); cross-vendor agreement before the last two years.
- **With any data we can buy:** the papers' exact inputs. The ORB paper's Interactive Brokers download and the SPY paper's IQFeed database are not available, and the authors report IBKR history itself is not stable over time. Replication will be "same rules, different tape".
- **Without quotes:** what the spread was at 09:35:00 or at each half-hour. Bar data cannot answer the question Video 1 ends on (0.5¢ or 2¢ on TQQQ at the open). Free Alpaca historical quotes may cover it from 2016; that needs a small feasibility check under whatever data-handling rule you approve.

## 9. Retention and licence handling

Both free/cheap SIP vendors require deletion of stored data when the licence ends (Alpaca: within 5 business days; Massive: within 30 days). So:
- Keep the pull scripts, manifests and hashes in the repo; they are ours. Raw data lives outside the repo and can be deleted and re-pulled.
- Re-pulls may not be bit-identical (§5, re-download stability). Record the hash of every pull so a difference is at least detectable.
- Run outputs (trades, equity curves, metrics) are our derived work under both agreements as read, but confirm this with the vendor if results will ever be shared.
- Nothing vendor-sourced is committed to git or published.
