# SUPPORTING_FILES_COMBINED.md

**Companion to `DECISION_REVIEW_REPORT.md`** (not included here). Compiled 26 Dec 2026 from the eight supporting files, verbatim and unedited. Research and architecture review only: no code, backtests, accounts or purchases.

## Contents

1. SOURCE_RECONCILIATION.md
2. STRATEGY_SPEC_AUDIT.md
3. DATA_FEASIBILITY_MATRIX.csv (raw CSV, 25 rows)
4. DATA_RECONCILIATION_PLAN.md
5. ARCHITECTURE_PROPOSAL.md
6. VALIDATION_PROTOCOL.md
7. OPEN_DECISIONS.md
8. SOURCE_REGISTER.csv (raw CSV, 55 rows)


---
---

<!-- ===== PART 1 OF 8: SOURCE_RECONCILIATION.md ===== -->

# SOURCE_RECONCILIATION.md

**Prepared:** 26 Dec 2026. Research only; nothing was run.

## 0. How to read this

- **Verified by me** = I read it in the supplied file. **Verified by research agent** = a web page fetched on 26 Dec 2026 through a summarising fetch tool, so quotes from web pages are as relayed. The exceptions are the authors' ORB Colab notebook, whose raw file was read directly, and the supplied PDFs.
- Evidence classes: **PAPER** (author-reported, working paper, not peer reviewed), **CODE** (author-published executable), **AUTHOR-UPDATE** (later author post), **VIDEO** (third-party presenter statement), **INDEPENDENT** (third-party replication, unaudited by us).
- Confidence: H / M / L. "Decision" = needs your ruling before a spec is frozen.

## 1. Attachment inventory and mapping

| # | File | What it is | Status |
|---|------|-----------|--------|
| 1 | `ssrn-4416622.pdf` | Zarattini & Aziz, *Can Day Trading Really Be Profitable?* 18 pages. "First Version: April 24, 2023 / This Version: September 22, 2025" (p.1) | Read in full. Printed page = PDF page. |
| 2 | `ssrn-4824172.pdf` | Zarattini, Aziz & Barbon, *Beat the Market*. 43 pages incl. cover. "First Version: May 10, 2024 / This Version: September 22, 2025" (p.2) | Read in full. Printed page = PDF page. Research agent reports it is byte-identical to the PDF on concretumgroup.com. |
| 3 | `[English (auto-generated)] I Hate That I Couldn't Break This Day Trading Strategy [DownSub.com].txt` (245 lines) | **Video 1 (V1)** → ORB paper (#1). Channel: Algovibes; https://www.youtube.com/watch?v=hrsyFccgOOE (11:00). Upload date not verified; data runs to Oct 2026. | Read in full. |
| 4 | `[English (auto-generated)] The Only Day Trading Strategy I Couldn't Break [DownSub.com].txt` (236 lines) | **Video 2 (V2)** → SPY paper (#2), **but tested on ES/NQ futures, not SPY**. Channel: Algovibes; https://www.youtube.com/watch?v=rnk-u1Wcn2A (10:24). Upload date not verified. | Read in full. |
| 5 | `quant_research_design_review.md` | Design brief | Read in full. |

**Problems with the attachments**

1. **Neither transcript has timestamps.** They are plain auto-caption text. I cite **file line numbers** instead. If you need timecodes, re-export with timings.
2. **V1 is truncated at lines 63–66**: "On TQQQ from 2018 to the end of their test, $25,000 turned into" — the figure is missing.
3. **V2 is truncated at lines 211–213**: "So what does it actually make? With one micro" — the summary sentence and drawdown figure are missing.
4. Auto-caption errors: "Carlos Zarattini" (V1 l.34–35) for Carlo; "sharp ratio"; "% " spacing.
5. The brief describes the PDFs by their original dates. Both supplied PDFs are the **September 2025 revisions**, which include post-publication material (notably the SPY FAQ, pp.30–42). What changed between versions of the ORB paper could not be determined; SSRN returned HTTP 403 to automated access.
6. A "Google research summary" is referred to in your prompt but was **not attached**. I audited only what the brief reports of it (brief §2).

---

## 2. Strategy A — ORB (QQQ / TQQQ)

Author code status: **the original MATLAB code has not been published.** The only author code is a Python/Colab notebook published 23 Apr 2026 (modified 11 May 2026) by Concretum, which states "This is not the original code used in the paper". It runs **TQQQ only**, on Alpaca SIP 1-minute bars. An earlier Polygon notebook (11 Mar 2025) also exists. Sources: https://concretumgroup.com/orb-strategy-backtest-in-python-using-alpaca-10-years-of-free-data/ ; https://concretumgroup.com/backtesting-the-opening-range-breakout-orb-strategy-using-polygon-io/

| ID | Rule / claim | PAPER (page) | VIDEO 1 (line) | CODE (Alpaca notebook, 2026-04) | Conflict | Interpretations | Impact | Recommendation (confidence) | Decision? |
|----|--------------|--------------|----------------|----------------------------------|----------|-----------------|--------|------------------------------|-----------|
| A-01 | Headline QQQ return | "$192,806 … total return of 675%" (p.6); Table 2 "676%" (p.13) | "$25,000 turned into $192,000" (l.7–8) | n/a (TQQQ only) | 192,806/25,000 − 1 = 671%, not 675% or 676% | Rounding/typo across revisions | None on rules; sets replication target loosely | Target the equity figure $192,806, tolerance band per VALIDATION_PROTOCOL §1 (H) | No |
| A-02 | QQQ annual return and Sharpe | Text: "annualized rate of return was 31%", Sharpe 1.12 (p.8). Table 2: 33%, 1.13 (p.13). Abstract/conclusion: "alpha of 33%" | "Their sharp ratio was 1.12" (l.61) | n/a | 31% vs 33%; 1.12 vs 1.13 | Text may quote CAGR, table arithmetic mean; or stale numbers | Replication target ambiguous by ~2 pts | Report both CAGR and arithmetic annualised mean; state which matches (M) | No |
| A-03 | TQQQ annual return | Text "46%" (p.11); Table 2 "48%"; alpha 48% | — | — | 46% vs 48% | As A-02 | As A-02 | As A-02 (M) | No |
| A-04 | 5%-ATR TQQQ outcome | "increased by 9,350% … A $25,000 trading account would therefore have grown to $6,400,000" (p.13) | "+9,350%" (l.14); "$25,000 turn into 6.6 million" on 2018–Oct 2026 (l.108–110) | Notebook prints $17,863,265 (+71,353%) for 2016–Apr 2026 | **Arithmetic conflict inside the paper:** +9,350% on $25,000 is $2.36M, not $6.4M. $6.4M would be about +25,500% | One of the two numbers is from a different run/period/revision | Headline for the most-quoted variant is unreliable as a target | Do not use either as a replication target. Treat the ATR family as hypothesis H-A3, not baseline (H) | No |
| A-05 | Table numbering | Inputs table is labelled "Table 1" (p.6) but text and captions cite "Table 2" for conditions (p.5, Figs 2–8); Table 2 is performance | — | — | Mislabel | Editorial | None | Note only (H) | No |
| A-06 | Risk distance | "$R = P − StopPrice" (p.5) | "Your stop goes at the low … or the high" (l.44–46) | `stop = abs(min(low)/entry − 1)` | Paper formula is negative for shorts | Obvious intent is absolute distance | Sizing breaks for shorts if taken literally | `R = |P − Stop|`; reject `R ≤ 0` (H) | No |
| A-07 | Doji / no-trade days | "No positions were opened when the first 5-minute candle was a doji (open = close)" (p.5); "1,795 trades" (p.8) | "about 2,000 trades" on May 2018–Oct 2026 (l.58) | `if side == 0 …` skips day | By my count there are about 1,795 NYSE sessions between 4 Jan 2016 and 17 Feb 2023, so the paper traded **every** session: zero dojis, zero skipped days | (a) the authors' IBKR data never had open = close; (b) doji rule not actually applied; (c) my session count is off by a few | Small on P&L; useful diagnostic of data differences | Record doji count per vendor as a replication diagnostic (M) | No |
| A-08 | Direction input | First 5-minute candle from 5-min bars (p.4–5); data "aggregated data … Interactive Brokers" (p.6) | "first 5-minute candle" (l.41–42) | Close of 5th 1-min bar vs open of 1st 1-min bar | Equivalent only if 1-min bars aggregate identically to the vendor's 5-min bars | Vendor 5-min bars can differ from aggregated 1-min bars (trade-condition filters) | Direction flips on some days. Authors report 16 of 753 days (2.1%) differ between providers (AUTHOR-UPDATE, data-quality article) | Build 5-min from 1-min ourselves; log days where open = close ± 1¢ (H) | No |
| A-09 | Entry price and timing | "Open of the second 5-minute candle. We assumed no slippage in fills." (p.6) | "you buy at 9:35" (l.43) | `entry = OHLC[or_candles, 0]` (09:35 bar open) | **Timing collision:** the first candle closes at 09:35:00 and the fill is the first print at 09:35:00 | Paper-idealised fill vs. executable fill after latency at the quote | With stops of cents (ATR variants) or tens of cents, 1–2¢ is a large share of R | Keep **A1-paper** (idealised) for replication and define **A1-exec** (latency + spread) for evaluation; never mix (H) | **Yes** (latency/price model) |
| A-10 | Entry already through stop | Silent | Silent | `np.isnan` guard only | Undefined when 09:35 open ≤ first-candle low (long) | Skip vs. enter with tiny R (→ 4× cap) | Rare, but creates maximal-size trades | Skip and log if `R < R_min` (H on skip; `R_min` value is a choice) | **Yes** (`R_min`) |
| A-11 | Same-bar stop and target | Silent | Silent | Target wins only if its bar index is strictly earlier; tie → stop | Paper silent | Adverse-first vs. favourable-first | Small at 10R on 1-min bars; larger at low R targets | Adverse-first, flag the trade (H) | No |
| A-12 | Stop fill price | "stop" only; no slippage (p.6). Paper concedes large size "the stop will likely be exceeded" (p.14) | Models 0.5–3¢; "between 0 and 2 cents, this goes from early retirement to…" (l.127–137) | Long: `min(stop_price, bar open)` → honours gaps, otherwise exact stop price | Paper: exact; code: gap-aware; reality: stop-market slips | — | First-order for A2 | Gap-aware baseline plus slippage grid (H) | No (grid is pre-registered) |
| A-13 | End-of-day exit | "liquidated the position at market closure" (p.5) | "you close at the end of the day" (l.47–48) | Last bar's close (15:59 bar); early-close bars filtered with `exchange_calendars` | Closing auction price vs. last 1-min close | Differ by cents on most days | Small | Last regular 1-min close; record official close if available (M) | No |
| A-14 | Leverage cap on TQQQ | 4× applied to TQQQ: "a $25,000 account may be exposed to the same $ daily moves obtained by a $300,000 account fully invested in QQQ" (p.10) | "you use up to four times leverage because that's what most brokers give day traders" (l.49–51) | `max_Lev = 4` on TQQQ | **Possible conflict with margin rules.** FINRA Regulatory Notice 09-53 raises maintenance margin on leveraged ETFs in proportion to their leverage (3× long ETF → 75%), which reduces day-trading buying power to about 1.33× equity | (a) paper's 4× is not obtainable at a US retail broker for TQQQ; (b) portfolio-margin or non-US accounts differ | **Large.** At 1.33× the A2 result cannot "track the unconstrained QQQ version". This is the premise of A2 | Verify against current FINRA Rule 4210 and your broker before freezing. Specify A2-paper (4×) and A2-regT (broker-true cap) separately (M — I did not re-fetch the rule text today) | **Yes** |
| A-15 | Commission | "$0.0005/share" (p.5–6) | not stated | `0.0005`, charged ×2 | AUTHOR-UPDATE of 29 Nov 2026 uses **$0.0035/share** | Authors silently moved to a 7× higher commission | Authors' ten-year H/L result falls from $731k (Apr 2026 notebook) to $177–196k (Nov 2026 post; also different start date and cleaning) | Baseline replication at 0.0005; evaluation at 0.0035 (H) | No |
| A-16 | Share of trades capped by leverage | "60% of the trades were conducted with an exposure 40% below the optimal" (p.10); TQQQ "only 10% of days" (p.11) | "in 85% of the trades, it's the four times leverage limit that sets the size" (l.203–206) — for a 10%-range stop on QQQ | — | Not a true conflict: different variants | — | Shows sizing is governed by margin, not the 1% rule | Report cap incidence in every run (H) | No |
| A-17 | ATR stop definition | "a fraction of the 14-day average true range (ATR)"; 5% ≈ $0.08 on TQQQ in Feb 2023 (p.13–14) | "5 % of the average daily range … about 15 cents" (l.97–99) | SMA(14) of true range ÷ daily open, lagged one day, × today's open; no Wilder smoothing; uses **adjusted** daily bars for ATR and **raw** minute bars for prices | Three definitions: ATR (paper), "daily range" (video), SMA-TR% on adjusted data (code) | — | Stop width differs; the result is hypersensitive to it | Not baseline. If H-A3 is ever registered, define ATR exactly and test all three (H) | Later |
| A-18 | Target in H/L mode | 10R (p.5) | 10× (l.46–47) | 10R in H/L mode; but the Polygon notebook (Mar 2025) ran H/L stop with **no target** | Author code versions disagree with each other | — | Author-reported series are not comparable across posts | Paper controls: 10R (H) | No |
| A-19 | Data source | Interactive Brokers (p.6) | "Nasdaq exchange data, every minute" from May 2018 (l.54–58) — single-venue, not consolidated | Alpaca SIP, raw | Three different feeds | — | AUTHOR-UPDATE (12 Apr 2026): identical logic gives "final portfolio values ranging from $226k to $726k" across providers; also reports IBKR re-downloads of the same days differ over time | No dataset is "the" paper dataset. Faithful replication of the paper's exact numbers is not achievable in principle (H) | See data decisions |
| A-20 | V1 replication claim | Win rate 24%, Sharpe 1.12 over 2016–Feb 2023 (p.8) | "Their win rate was 24%. Mine is 24%. Their sharp ratio was 1.12. Mine is 1.17." (l.59–62) on a sample starting May 2018 | — | Different sample period and venue; "replicates" is loose | — | V1 is corroboration of shape, not a replication | Classify as INDEPENDENT/anecdotal (H) | No |
| A-21 | Post-publication performance | n/a (ends Feb 2023) | "after the paper came out, it kept making money on QQQ, just less" (l.66–67); wider-stop QQQ variant: "2023 was minus nine and this year is flat" (l.202–203) | Notebook hard-codes `OOS_DATE = "2023-02-17"` | AUTHOR-UPDATE 29 Nov 2026 (TQQQ, $0.0035, no slippage): H/L+10R last 12 months **−11% / −19%** (Alpaca / Massive); last 24 months +52% / +39%; full period Sharpe 0.71–0.74, max drawdown ≈ −40% vs paper's 1.19 and 28% | Evidence of weaker post-publication results from the authors themselves | Sets expectations; contaminates any holdout through 2026 | Record in evidence ledger; see holdout section of main report (H) | No |
| A-22 | Independent net-of-cost tests | — | QQQ, 10%-range stop, 2¢/side: $25k → $105k, ≈18%/yr, max DD 33%, ≈ buy-and-hold (l.181–203) | — | INDEPENDENT (MQL5 blog, 25 Sep 2026, index CFDs 2015–Jun 2026): gross NQ +0.131R matches the paper; net of spread/slippage +0.002R. INDEPENDENT (QuantInsti, ~Nov 2026): 43 sessions, +0.32R ± 0.39R | Mixed; instruments and costs differ from the paper | Null/negative evidence exists and must be in the ledger | Unaudited; use as hypotheses about failure modes only (M) | No |
| A-23 | Coin-flip control | — | "I ran it 200 times and the coin got to the real result at most once … direction … carries about 80% of the edge" (l.86–89) | — | No paper counterpart | — | — | Reproduce as a pre-registered placebo; do not cite as evidence (H) | No |

**Which source controls the A baseline?** The **paper text**, because no original code exists and the 2026 notebook disclaims being it. The notebook is used only to fill points on which the paper is silent (A-11, A-12, A-13), and each such fill is recorded as "code-informed, not paper-stated".

---

## 3. Strategy B — SPY Noise Area momentum

Author code: Python/Polygon Colab and MATLAB, both linked from the paper's FAQ Q1 (p.30); a later Python/Alpaca version that **adds an overnight gap-reversal component** and is therefore not a replication. Sources: https://concretumgroup.com/python-backtesting-beat-the-market-an-effective-intraday-momentum-strategy-for-the-sp500-etf-spy/ ; https://concretumgroup.com/backtesting-riding-intraday-trends-in-us-markets-using-matlab/ . Code lines below were relayed as verbatim by the fetch tool; the full notebook was not read end to end. **Re-read the notebook directly before freezing.**

| ID | Rule / claim | PAPER (page) | VIDEO 2 (line) | CODE | Conflict | Interpretations | Impact | Recommendation (confidence) | Decision? |
|----|--------------|--------------|----------------|------|----------|-----------------|--------|------------------------------|-----------|
| B-01 | Absolute vs signed move | Prose: "calculate the absolute move from Open" and the displayed formula **has absolute-value bars**: `move = |Close/Open − 1|` (p.6, checked on the rendered page) | "how far does the Nasdaq normally move by this time of day" (l.36–37) | `(close/open_price − 1).abs()`; MATLAB `abs(ohlc(:,4)./open − 1)` | **No conflict in the supplied PDF.** The brief's claim that the formula "appears signed" is wrong for this version; plain-text extraction drops the bars, which is the likely origin | — | A signed mean would be near zero and collapse the bands | Absolute. Close this item (H) | No |
| B-02 | Lookback | 14 prior days, `i = [1,14]` (p.6) | "last 14 days" (l.35–36) | `rolling(window=14, min_periods=13)` then `shift(1)` | Code trades with only 13 observations; paper says 14 | — | First tradable day and any day after a data gap | Strict 14 completed sessions for baseline (H) | No |
| B-03 | Prior close in gap adjustment | `max(Open_t, Close_{t−1,16:00})` (p.7); no mention of dividends | "the band starts at yesterday's close on that side" (l.50–52) | `prev_close_adjusted = prev close − dividend` on ex-dividend days; prior close = last regular 1-min bar close (15:59 bar) | Code subtracts the dividend; paper formula does not. "16:00 close" (paper) vs last 1-min close (code) vs official auction close | — | Four ex-dividend days a year; a few cents otherwise | Use dividend-adjusted last regular 1-min close (code), record the paper-literal alternative (M) | **Yes** (minor) |
| B-04 | Decision price and clock | "trading is restricted to semi-hourly intervals, specifically at HH:00 and HH:30" (p.9); first position "at 10:00" (p.21); slippage study benchmarks fills to "the Open price of minute HH:MM" (p.25) | "Every 30 minutes, starting at 10:00, you check the price" (l.46–47) | Decision on the **close of the bar stamped HH:29 / HH:59**; exposure shifted one bar; P&L on close-to-close changes → the fill is effectively **the same close that generated the signal** | Paper implies fill ≈ open of minute HH:MM; code fills at the prior bar's close. Both are zero-latency | (a) fill at decision close (code); (b) fill at next bar open (paper's slippage framing); (c) realistic: next bar open plus spread/latency | Close(HH:29) and open(HH:30) differ by a tick or two; QuantConnect users report real spread is "a drag" (INDEPENDENT) | B-paper: decision on close of the bar ending HH:00/HH:30, fill at that price (matches code). B-exec: fill at next bar open ± cost. Keep separate (H) | **Yes** (execution model) |
| B-05 | Sampled vs continuous stops | "Stop losses can also be triggered only on semi-hourly intervals." (p.9) **but** "as soon as the price crosses either the current band or the VWAP, the position is closed" (p.13) | "You get out when the price falls back into the band or when it crosses the VWAP" (l.53–56) — timing unspecified | Exposure set only at 30-minute indices, forward-filled → **sampled** | Paper contradicts itself | Sampled (p.9, code) vs continuous (p.13 wording) | Large: continuous stops change trade count and tail losses | **Sampled** is baseline (two of three sources). Continuous is a separately named variant, not a flag (H) | No |
| B-06 | Entry condition in B1/B2 | Entry described on band only (p.9); VWAP introduced only as a *stop* (p.13) | "If it's above the upper band, you buy" (l.48) | `signal = +1 if close > UB and close > VWAP` → **VWAP also gates entry** | Under sampled checks these differ: text reading enters when price > UB but < VWAP and holds 30 minutes; code never enters | — | Changes trade list | Code controls (the paper's FAQ Q1/Q10 direct readers to the code as the reference). Record the text-literal variant (M) | **Yes** |
| B-07 | B0 (opposite-band) logic | "Positions are unwound either at market Close or if there is a crossover to the opposite boundary … a new one is initiated in the opposite direction" (p.9) | — (V2 does not test it) | **Not published** on the pages read | No executable reference for B0 | — | B0 replication rests on the paper text alone | Specify from text; lower confidence in matching Table 1's 5,494 trades (M) | No |
| B-08 | Volatility window (B2) | 14 daily returns, sample std with 1/13 (p.15) | — (V2 uses one fixed contract) | MATLAB: 15 returns incl. yesterday. Python: 14 returns apparently ending two days back (agent's inference) | Three versions | — | Changes daily leverage modestly | Paper text: 14 returns through `t−1`. Note code variants (M) | No |
| B-09 | Share rounding and margin | Floor brackets (p.10, p.15) | — | `round(...)`; no margin check; **if volatility is NaN the code uses 4× leverage** | Paper floor vs code round; warm-up behaviour undefined in paper | — | Tiny, except warm-up days at 4× | Floor; no trading until 14 returns exist (H) | No |
| B-10 | Slippage | "$0.001 per share" (p.10, p.25); FAQ Q15 I-Star model gives Sharpe 1.17 vs 1.33 (p.36–37) | "I lose one tick of slippage on every entry and on every exit" on futures (l.64–66); four-tick stress still +5.3 pts (l.170–173) | **No slippage term**; commission `0.0035` with `$0.35` minimum per order | Paper says slippage included; public code omits it. A third party relays an author reply suggesting "$0.005 per share" (unverified, QuantConnect forum) | — | 7,668 trades × 2 sides × shares: a 5× change in slippage is material at 1–4× leverage | Paper value for replication; grid for evaluation (H) | No |
| B-11 | Commission tiers | "on approximately 20% of the days, we benefit from lower commission fees" ($0.0020) (p.24) | — | Flat 0.0035 with minimum | Unclear whether the paper's backtest applied tiering | — | Small | Flat 0.0035 + $0.35 minimum (M) | No |
| B-12 | Headline numbers drift across the same PDF | Table 3: 1,985%, Sharpe 1.33, 7,668 trades, to Apr 2024 (p.15–16). FAQ Q6: 14-day lookback 2,108%, Sharpe 1.35 (p.31). FAQ Q22: 2,382%, 1.35, 7,964 trades, to Dec 2024 (p.40) | "+1,985% … sharp ratio of 1.33" (l.8–11) | Polygon page: 79%, Sharpe 2.42 for May 2022–Apr 2024 only | Different end dates inside one document | — | Replication target must name its end date | Target Table 3 with data ending April 2024 (H) | No |
| B-13 | Table 5/6 observation count | "Unconditional 2620" observations, Sharpe 1.7, t 5.34 (p.19, p.21) | — | — | About 4,270 sessions exist May 2007–Apr 2024; Table 4 says 1.8 trades per day over 7,668 trades (≈4,260 days). 2,620 is unexplained, and Sharpe 1.7 ≠ 1.33 | Probably days with at least one trade; Sharpe then conditional on trading | Daily t-stats in §4 of the paper are conditional and overstate | Do not use Table 5/6 statistics as targets (M) | No |
| B-14 | Parameter choice | 14 days, VM = 1; FAQ Q14 argues not optimised because 90 days and VM 1.5 do better (p.36) | "look back anywhere from 7 to 30 days … Every combination makes somewhere between 6 and 9 points per trade" (l.161–165) | `band_mult = 1` | Q6 table shows 10-day lookback at 1,570% and 90-day at 2,757% (p.31): a 1.75× spread in total return from one parameter | — | The authors' "not optimised" argument is fair on Sharpe, weaker on total return; the *structure* (VWAP stop, vol target, gap adjustment) was iterated on the full sample (pp.11–15) | Count the three-step progression B0→B1→B2 as in-sample design choices when discounting (H) | No |
| B-15 | Futures evidence | FAQ Q13: S&P 500 future Sharpe 1.32, Nasdaq 1.23, Russell 0.45, Jan 2007–Sep 2024; "only 2 instruments produced a negative total return" (p.35) | S&P 2020–2026: "half a point per trade. The T statistic is about one … pretty much dead" (l.69–74). Nasdaq: 1,564 trades, +6.8 pts, t 2.6 (l.75–80). "On the Dow, it loses money. On the Russell 2000, it loses money too, and that one's even statistically significant" (l.197–199) | — | Author long-sample positives vs presenter recent-sample nulls on ES, YM, RTY | Period (2007–24 vs 2020–26), costs (author costs unstated in Q13 vs one tick/side), sizing (vol-target vs one contract) | **V2 is evidence against the paper's own market in recent years, and for a different market (NQ).** It is not a test of B0/B1/B2 on SPY | Do not treat V2 as support for the SPY candidates (H) | No |
| B-16 | What V2 actually tested | B2 is the headline (p.15) | "I trade one contract" (l.64); exit on band or VWAP (l.53–56) | — | V2 ≈ **B1 logic, fixed size, on futures**. Not B0, not B2 | — | Mapping matters for what the video can and cannot support | Record V2 as a separate hypothesis (H-B4: NQ futures) (H) | No |
| B-17 | Post-publication performance | FAQ Q24 (p.42): 2024 +32.2%; **2025 Jan–Aug: −1.2, 7.6, −0.2, 4.3, −2.1, −2, −2, −2.9 → +1.0% YTD** | NQ 2025: "+$4,026 … 3,779 of that came from April alone" (l.90–96); ES 2026 "clearly in the red" (l.72) | — | INDEPENDENT (GitHub PazSheimy, IQFeed): out-of-sample May 2024–Mar 2026 Sharpe 0.39 vs 1.34 in-sample. INDEPENDENT (GitHub nikolaosntinas18, Alpaca): Sharpe 1.07 (2016–21) → 0.75 (2022–26), "does not clearly beat" buy-and-hold. QuantConnect user: Sharpe 0.40 at 1× leverage | Authors (Q16, p.37): "we believe the risk of alpha decay is minimal" | Post-May-2024 results look materially weaker than the sample; unaudited | Ledger entries; drives the holdout discussion (M) | No |
| B-18 | Free-data claim | FAQ Q2: Polygon "2 years of free intraday data", Alpaca "7 years of free intraday data" (p.30) | — | Later article title: "10+ Years of Free Data" (Apr 2026) | Stale FAQ | — | See DATA_FEASIBILITY_MATRIX.csv for current facts | Use current vendor docs, not the FAQ (H) | No |
| B-19 | Authors' live version | "We do trade a slightly modified version of this strategy" (FAQ Q11, p.34); "disclosure of specific trading rules that we utilize to enhance strategy efficiency" withheld (p.30) | — | — | Published rules are not what the authors trade | — | Limits what author track-record claims can support | Note in ledger (H) | No |
| B-20 | Coin-flip and reversal controls | — | "Four out of a thousand reached the real result … do the exact opposite … you lose 7.4 points per trade" (l.155–159) | — | No paper counterpart | — | — | Reproduce as placebo on SPY (H) | No |
| B-21 | Concentration | Best trade +9.1%, worst −2.9% (p.15) | "take out the 10 best days … $19,000 drop to about $7,300" (l.185–187); 550 losing days vs 443 winning of 1,667 (l.110–113) | — | Paper does not report concentration | — | Central to interpretation and to holdout power | Mandatory report item (H) | No |

**Which source controls the B baseline?** The paper's FAQ sends readers to the code as the reference implementation (Q1, Q10). So: **code controls where the paper is silent or self-contradictory** (B-04, B-05, B-06); **paper text controls where it is explicit and the code differs** (B-02, B-08, B-09, B-10), with the code behaviour kept as a named alternative so we can also reproduce the notebook. B0 has no code and rests on text alone.

---

## 4. Cross-cutting observations

1. **Both videos come from one channel that sells a paid community** (V1 l.229–241; V2 l.229–234), and V1 gates follow-up analysis on likes (l.174–176). The presenter's business depends on engagement. That does not make the numbers wrong; it makes them unaudited.
2. **Both papers are SSRN working papers by authors with commercial interests** (Bear Bull Traders, Peak Capital Trading, Concretum's paid research). Neither was found in a peer-reviewed journal. The SPY paper is also listed as Swiss Finance Institute Research Paper 24-97.
3. **Selection on the outcome.** These two strategies are in front of us because a presenter who usually reports failures titled two videos "couldn't break". Strategies that the same channel broke are not on the table. This is survivorship at the level of what we chose to study, and no statistical correction inside the backtest removes it.
4. **The data-quality article is double-edged.** It is good that the authors published it. It also means the authors' own headline numbers move by a factor of three with the data vendor, and its conclusion ("independent data sources confirm … our original paper") depends on a cleaning tool (`concretum_tests`) described as internal. Cleaning rules chosen after seeing which prints hurt the backtest are a degree of freedom.
5. **Not found:** any Reddit thread (none was collected; see main report §6), any peer-reviewed critique of either paper, the original ORB MATLAB code, B0 code.


---
---

<!-- ===== PART 2 OF 8: STRATEGY_SPEC_AUDIT.md ===== -->

# STRATEGY_SPEC_AUDIT.md

**Prepared:** 26 Dec 2026. Draft specifications for review. Nothing was run and no interpretation was chosen by performance.

Conventions used throughout:
- Times are US Eastern. A one-minute bar is identified by its **start** time: bar `09:30` covers 09:30:00–09:30:59.999. Each vendor's convention must be proven by test before use (all three main candidates document bar-start stamps; see DATA_FEASIBILITY_MATRIX.csv).
- `O, H, L, C, V` with a time subscript are that bar's values. Prices are **as-traded (unadjusted)** unless stated.
- A *session* is a regular NYSE trading day; `T_close` is 16:00 or the early-close time.
- Each candidate has a **-paper** form (reproduces the published idealisations) and an **-exec** form (adds only executable timing and costs). The signal logic is identical between the two. They are different spec files and are never blended.
- Source IDs such as A-09 refer to rows in SOURCE_RECONCILIATION.md.

---

# Part A — Opening Range Breakout

## A1-paper — QQQ, 5-minute ORB (published baseline)

**Inputs.** QQQ one-minute bars for the session; account equity `A` at the prior session's close.

**Opening range.** Bars 09:30–09:34.
```
O1 = O[09:30]        C1 = C[09:34]
H1 = max(H[09:30..09:34])      L1 = min(L[09:30..09:34])
```
If any of the five bars is missing → no trade (logged).

**Direction.** `d = sign(C1 − O1)`. `d = 0` → no trade. (ORB PDF p.5)

**Entry.** Decision time 09:35:00. `P = O[09:35]`. Zero slippage. (PDF p.6, Table 1; A-09)

**Stop.** `S = L1` if `d = +1`; `S = H1` if `d = −1`. (PDF p.5)

**Risk.** `R = d·(P − S)`, i.e. `P − L1` for longs and `H1 − P` for shorts. The paper's `$R = P − StopPrice` (p.5) is negative for shorts; absolute distance is the evident intent (A-06). If `R < R_min` → no trade (A-10).

**Target.** `T = P + 10·d·R`. (PDF p.5)

**Size.** `N = floor( min( 0.01·A / R , 4·A / P ) )`. If `N = 0` → no trade. (PDF p.5)

**Exit**, scanning bars from 09:35 (the entry bar included) to the last regular bar, first event wins:
1. Stop: long if `L[b] ≤ S`; short if `H[b] ≥ S`. Fill at `S`, or at `O[b]` if the bar opens through the stop.
2. Target: long if `H[b] ≥ T`; short if `L[b] ≤ T`. Fill at `T`.
3. If both occur in the same bar → stop (adverse-first).
4. Otherwise exit at `C` of the last regular bar.

**Costs.** Commission `$0.0005 × N` per side. (PDF p.5)

**Compounding.** `A` updates daily with net P&L. Starting `A = $25,000`.

**Points the paper does not state, and how this draft fills them**

| Point | Fill-in | Basis | Alternative kept on file |
|-------|---------|-------|--------------------------|
| Same-bar stop/target | Stop first | Authors' 2026 notebook; conservative | 1-second or trade data where available |
| Gap through stop | Fill at bar open | Authors' 2026 notebook | Worst price of trigger bar (bound) |
| Target touch | Touch = fill (`≥`) | Authors' 2026 notebook | Require trade-through by one tick |
| Stop in entry bar | Allowed | Authors' 2026 notebook | — |
| End-of-day price | Last regular 1-min close | Authors' 2026 notebook | Official closing auction price |
| `R_min` | **Undecided** | — | $0.01; $0.05; 0.02% of price |
| Equity timestamp | Prior close | Implied | — |

**Replication target.** $25,000 → $192,806 between 1 Jan 2016 and 17 Feb 2023; 1,795 trades; win rate 24%; mean 0.13R; Sharpe 1.12–1.13; max drawdown 22% (PDF pp.6–8, 13). The paper's data came from Interactive Brokers, which we will not have in the same form, and the authors themselves report a threefold spread across vendors for the TQQQ version (A-19). **An exact match is not expected.**

## A1-exec — same signal, executable timing

Changes from A1-paper only:
- **Entry.** Order sent at 09:35:00 + `λ` (latency). Fill at the prevailing ask (long) or bid (short) if quote data exists; otherwise `O[09:35] + d·s` with one-way slippage `s`.
- **Stop.** Stop-market: fill at `min(S, O[b])` for longs (mirror for shorts), then worsened by `s`.
- **Target.** Resting limit: fill at `T` only if the bar trades through `T` by at least one tick.
- **R and N** are computed from the *intended* entry price `O[09:35]`, because the order size must be fixed before the fill is known. The stop stays at `L1/H1`. (V1 notes this choice matters: anchoring the stop to the planned price rather than the fill gave $43k versus a 26% loss at 2¢ in the tight-stop variant, lines 150–156.)
- **Commission.** $0.0035/share (IBKR fixed tier; the authors themselves moved to this in Nov 2026, A-15).
- **Participation cap.** `N ≤ κ × V[09:35]` with `κ` pre-declared (proposed 1%).
- **Shorting.** Borrow fee accrual is zero intraday; Rule 201 short-sale restriction days are flagged and the short entry is modelled at the ask or skipped per a pre-declared rule.

`λ`, `s`, `κ` are parameters of the cost model, fixed in the run manifest. The stress grid is in VALIDATION_PROTOCOL §4.

## A2-paper — TQQQ

Identical to A1-paper with every price taken from **TQQQ's own bars**, including direction. This is not a 3× scaling of QQQ:
- TQQQ's first-candle open/close can disagree in sign with QQQ's on near-flat opens.
- TQQQ's stop distance in cents is roughly `3 × R_QQQ × (P_TQQQ / P_QQQ)`, so with TQQQ trading at a fraction of QQQ's price the stop is fewer cents wide and a fixed cents-per-share cost is a larger share of R. (V1 makes the same point, lines 143–149.)
- TQQQ has split several times; sizing and cents-based costs need as-traded prices and a corporate-action table. Verify the split history from ProShares before freezing.
- Shorting a 3× ETF intraday: check locate availability and fees.

Replication target: +1,484%, Sharpe 1.19, max drawdown 28%, mean 0.18R (PDF pp.10–13).

## A2 leverage — an unresolved premise (A-14)

The paper applies a 4× cap to TQQQ notional (p.10). FINRA Regulatory Notice 09-53 (2009) increased maintenance margin for leveraged ETFs in proportion to their leverage: for a 3× long ETF, 75% rather than 25%. Day-trading buying power is equity excess divided by the maintenance requirement, which gives about **1.33×**, not 4×. If that still holds at your broker, the cap in the size formula for A2 becomes `1.33·A / P` and A2 can no longer "track the unconstrained QQQ version" as the paper describes. I did not re-fetch the current rule text today. FINRA has also been revising its day-trading margin rules in 2025–26; the current status must be checked.

Proposal: two spec files, **A2-paper** (4×, to replicate the paper) and **A2-regT** (the cap your broker actually applies), and only the second is eligible for evaluation. **User decision.**

## Not part of A1/A2 — the ATR-stop family (H-A3)

The paper's §4 (pp.13–15) swaps the stop for a fraction of the 14-day ATR and sweeps targets from 1R to EoD, then highlights the best cell (5% ATR, no target). That is a selected variant. It is also the variant behind the 9,350% headline, whose two stated values contradict each other (A-04). If you want it studied it needs its own hypothesis ID with: an exact ATR definition (three exist, A-17), stop anchored at `P ∓ k·ATR`, and the slippage grid as the primary outcome. It must not be folded into A1/A2.

---

# Part B — Noise Area intraday momentum (SPY)

## Shared definitions (B0, B1, B2)

For session `t` and each minute bar `m` from 09:30 to the last regular bar:

**Move from open.** `move[d, m] = | C[d, m] / O[d, 09:30] − 1 |` (SPY PDF p.6; absolute value confirmed on the rendered page and in author code, B-01).

**Average move.** `σ[t, m] = (1/14) · Σ_{i=1..14} move[t−i, m]`, over the 14 most recent completed sessions that have bar `m`. Fewer than 14 → no trading that day. (PDF p.6; strict 14 rather than the code's `min_periods=13`, B-02.) Early-close days in the window contribute only the minutes they contain; for minutes after 13:00 the window reaches back to the 14 most recent sessions that have that minute. *This rule is my proposal; neither paper nor code addresses it.*

**Reference prices.** `PC[t]` = prior session's last regular one-minute close, minus the cash dividend if `t` is an ex-dividend date (code; the paper's formula on p.7 has no dividend term, B-03).
```
UB[t, m] = max(O[t, 09:30], PC[t]) · (1 + σ[t, m])
LB[t, m] = min(O[t, 09:30], PC[t]) · (1 − σ[t, m])
```
(PDF p.7; volatility multiplier fixed at 1, p.22.)

**VWAP.** `VWAP[t, m] = Σ_{j ≤ m} TP[j]·V[j] / Σ_{j ≤ m} V[j]`, `TP = (H + L + C)/3`, summed from the 09:30 bar, regular hours only. (PDF p.13 fn 2; code. This is a bar approximation of true trade VWAP.)

**Decision clock.** Decisions at `τ ∈ {10:00, 10:30, …, 15:30}`. The price at decision `τ` is `p[τ] = C` of the bar that **ends** at `τ` (bar stamped `τ − 1 min`). Bands and VWAP are taken at that same bar. (Code; consistent with "first position at 10:00", PDF p.21.) No decision at 09:30. A decision at 16:00 cannot be acted on. On early-close days the last decision is 30 minutes before the close.

**Final exit.** Any open position is closed at `C` of the last regular bar.

## B0 — opposite-band stop, 100% sizing

State `pos ∈ {−1, 0, +1}`, starts at 0. At each decision `τ`:
```
if p[τ] > UB:  pos = +1
elif p[τ] < LB: pos = −1
else:           pos unchanged
```
So a long is held until the price is below the *lower* band at a decision time, at which point it reverses to short in one step (PDF p.9). There is no return to flat before the close.

Size: `N = floor( AUM[t−1] / O[t, 09:30] )`, fixed for the day (PDF p.10).

No author code was found for B0 (B-07). Replication target: 178% total, Sharpe 0.61, 5,494 trades, May 2007–Apr 2024 (PDF Table 1, Table 4).

## B1 — current band + VWAP, 100% sizing

Two readings exist. They produce different trade lists under sampled checks (B-06).

**B1-code (proposed baseline).** At each decision `τ`:
```
if p[τ] > UB and p[τ] > VWAP:   pos = +1
elif p[τ] < LB and p[τ] < VWAP: pos = −1
else:                            pos = 0
```
Equivalently, a long is held only while `p > max(UB, VWAP)` at each check, and the same condition gates entry.

**B1-text (alternative).** Entry on the band alone (`p > UB` → long); exit when `p < max(UB, VWAP)` at a later check (PDF p.9, p.13). When `p > UB` but `p < VWAP` this version enters and holds for 30 minutes; B1-code does not enter.

Recommendation: B1-code controls, because the paper's FAQ names the code as the reference (Q1, Q10). **User decision**, since it changes the trade list and the code was relayed to me rather than read line by line.

Stops are evaluated **only at decision times** (PDF p.9; code; B-05). The sentence on p.13, "as soon as the price crosses", is not implemented by the authors. A continuous-stop version is a separate variant (B1-cont), not a setting.

Size as B0. Replication target: 380% total, Sharpe 1.24, 7,668 trades (PDF Table 2, Table 4).

## B2 — B1 signal + volatility-target sizing

Signal identical to B1.
```
ret[d]  = PCraw[d] / PCraw[d−1] − 1          (close-to-close, last regular bar)
μ       = (1/14) · Σ_{i=1..14} ret[t−i]
σ_d[t]  = sqrt( (1/13) · Σ_{i=1..14} (ret[t−i] − μ)² )
lev[t]  = min( 4 , 0.02 / σ_d[t] )
N       = floor( AUM[t−1] · lev[t] / O[t, 09:30] )
```
(PDF p.15.) No trading until 14 returns exist (the code instead uses 4× when volatility is undefined, B-09). The window ends at `t−1` as the paper writes; the MATLAB code uses 15 returns and the Python code appears to end at `t−2` (B-08).

Open question on `ret`: on ex-dividend days an unadjusted close-to-close return is biased by the dividend. Proposed: total-return daily series for `σ_d` only. Minor; flagged.

Replication target: 1,985% total, 19.6% annualised, volatility 14.3%, Sharpe 1.33, max drawdown 25%, to April 2024 (PDF Table 3).

## Execution and costs for B

**B*-paper.** Fill at `p[τ]` (the decision bar's close) for every position change; final exit at the last bar's close. Commission `$0.0035 × N` per order with a `$0.35` minimum (code); slippage `$0.001 × N` per order (PDF p.10; absent from the public code, B-10). A reversal is two orders.

**B*-exec.** Fill at `O` of the next bar (the bar stamped `τ`) worsened by slippage `s`; if quotes exist, at the ask/bid at `τ + λ`. Final exit by a market-on-close-style assumption at the last bar's close worsened by `s`. Margin check: if `N·P` exceeds 4× equity (or the broker's actual intraday limit) the order is reduced. Participation cap as in A1-exec.

The paper's slippage figure was measured against "the Open price of minute HH:MM" (p.25), which matches the B*-exec reference price better than the B*-paper one. That is a reason to expect B*-paper to be slightly optimistic relative to what the authors measured.

## Timing audit (both families)

| Candidate | Last information used | Decision | Fill in -paper form | Causal? | Executable? |
|-----------|----------------------|----------|---------------------|---------|-------------|
| A1/A2 | `C[09:34]`, known at 09:35:00 | 09:35:00 | `O[09:35]`, the first print at/after 09:35:00 | Yes | Only with zero latency and no spread |
| B0–B2 | `C` of bar ending `τ`, bands, VWAP | `τ` | That same close | Yes (no future data) | No: the order cannot be filled at the print that triggered it |

Neither published baseline uses future information. Both assume a fill at the decision print. For A that assumption is about one to two cents; for B it is about a tick, 7,668 times.

## Things neither paper specifies that the specs must

1. Early closes, unscheduled closes, circuit-breaker halts (four in March 2020), and sessions with missing opening minutes.
2. Daylight-saving handling for vendors that deliver UTC.
3. Whether a bar with zero volume exists or is absent (Alpaca and Massive emit no bar; forward-fill rules affect `σ[t, m]` and VWAP).
4. Corporate actions: SPY and QQQ dividends (quarterly), TQQQ splits.
5. Equity compounding conventions when commission minimums bind at small size.
6. For B: whether the 09:30 "open" is the first one-minute bar's open or the official opening auction print. These can differ by cents and every band of the day is anchored to it. Independent replicators report SPY opens differing by "a couple cents" across sources (QuantConnect forum, unaudited).

## Decisions this audit needs from you

| # | Decision | Options | My recommendation |
|---|----------|---------|-------------------|
| S-1 | A: minimum risk distance `R_min` | $0.01; $0.05; 0.02% of price | 0.02% of price (scale-free across QQQ and TQQQ) |
| S-2 | A2: leverage cap | 4× (paper); broker-true (≈1.33× if RN 09-53 applies) | Both specs; evaluate only the broker-true one |
| S-3 | A/B: execution model for -exec | next-bar open + fixed cents; quote-based where data exists | Fixed-cents grid first (free), quote-based if you approve quote data |
| S-4 | B1: entry gated by VWAP? | B1-code; B1-text | B1-code, after re-reading the notebook directly |
| S-5 | B: prior close on ex-dividend days | dividend-adjusted (code); raw (paper formula) | Dividend-adjusted |
| S-6 | Is the ATR-stop family in scope? | Register H-A3 now; defer | Defer until A1/A2 are replicated |
| S-7 | Is the futures (NQ) version in scope? | Register H-B4; defer | Defer; it needs different data and a different cost model |


---
---

<!-- ===== PART 3 OF 8: DATA_FEASIBILITY_MATRIX.csv ===== -->

# DATA_FEASIBILITY_MATRIX.csv

````csv
source,product_or_plan,feed_type,spy_1min_coverage,qqq_1min_coverage,tqqq_1min_coverage,five_min_bars,trades_history,quotes_nbbo_history,price_usd,account_or_eligibility,timestamp_convention,session_scope,adjustment_policy,bar_construction_and_filters,api_limits,license_retention_redistribution,quality_risks,suitability,evidence_url,evidence_date,official_or_secondary,verification_status
Alpaca,Basic (free) historical via Market Data API,SIP consolidated for historical queries when end is at least 15 minutes old; IEX only for real time,2016 to present (exact first date not verified),2016 to present (exact first date not verified),2016 to present (exact first date not verified),Aggregated by API from same trades or build from 1-min,Plan-level since 2016; per-endpoint depth not verified,Plan-level since 2016; free-plan quote depth not separately verified,0,Market Data Account; brokerage account not required per agreement s2(a); personal non-commercial use,Bar start (left side of interval); RFC-3339; UTC inferred,Extended-hours trades included in minute bars; filter to regular session yourself,raw (default) / split / dividend / spin-off / all; asof parameter,Aggregated from trades with per-condition rules; no bar when no eligible trade; full condition table not extracted,200 historical calls per minute,Master Market Data Services User Agreement (19 Oct 2026): personal non-commercial use; no redistribution; delete all stored data within 5 business days of termination except Customer Output; s9(i) restricts making data available to AI tools or MCP-type interfaces. Whether this agreement or the older Brokerage Agreement governs a free brokerage-linked plan was not verified,"Authors report cross-vendor differences (phantom prints, early-close bars); no pre-2016 data so cannot cover SPY 2007-2015",Faithful for A1/A2 sample period (2016-2023) and post-publication; prototype only for B (misses 2007-2015),https://docs.alpaca.markets/docs/about-market-data-api ; https://docs.alpaca.markets/docs/market-data-faq ; https://files.alpaca.markets/disclosures/library/Alpaca+-+Market+Data+-+Master+Services+Agreement.pdf,Docs updated about Nov 2026; agreement 2026-10-19,official,Read by research agent 2026-12-26; exact start date and governing agreement not verified
Alpaca,Algo Trader Plus,SIP consolidated real time and historical,2016 to present,2016 to present,2016 to present,As above,Since 2016,Since 2016,99 per month,As above,As above,As above,As above,As above,"10,000 historical calls per minute",As above,As above; no added history,Not needed for research (adds speed and real time only),https://docs.alpaca.markets/docs/about-market-data-api,About Nov 2026,official,Read 2026-12-26
Massive (formerly Polygon.io; renamed 30 Oct 2025),Basic (free),SIP-derived aggregates; end of day recency,Last 2 years only,Last 2 years only,Last 2 years only,Any multiple via aggregates endpoint,Not included,Not included,0,Individual; personal non-commercial,Bar start; Unix ms; UTC,"Overnight, pre-market, regular and after-hours bars; filter yourself",adjusted=true default (splits only); adjusted=false for raw,Built from qualifying trades; no bar when no eligible trade; condition rules page not read,5 calls per minute; no flat files,Market Data Terms (3 Nov 2026): may store and use personally; must delete promptly and within 30 days when licence ends; no redistribution,Same vendor-difference caveats; authors name it for phantom prints,Secondary check on the most recent 2 years only,https://massive.com/stocks ; https://massive.com/blog/polygon-is-now-massive ; https://massive.com/legal/market-data-terms-of-service,Terms 2026-11-03; rebrand post 2025-10-30,official,Read 2026-12-26
Massive,Stocks Starter,SIP-derived aggregates; 15-min delayed,Last 5 years,Last 5 years,Last 5 years,Yes,Not included,Not included,29 per month,As above,As above,As above,As above; flat files unadjusted,As above,Unlimited calls; flat files (minute_aggs_v1),As above (delete on cancel),As above,Does not reach 2007 or 2016,https://massive.com/stocks,Undated,official,Read 2026-12-26
Massive,Stocks Developer,SIP-derived; 15-min delayed,Last 10 years,Last 10 years (covers from about Dec 2016),Last 10 years,Yes,Yes (10 years),Not included,79 per month,As above,As above,As above,As above,As above,Unlimited calls; flat files,As above (delete on cancel),As above,Second source for A (2017 onward) with trade prints for stop resolution; not for B 2007-2015,https://massive.com/stocks,Undated,official,Read 2026-12-26
Massive,Stocks Advanced,SIP consolidated; real time,2003-09-10 to present,2003-09-10 to present,From listing (Feb 2010) to present,Yes,2003-09-10 to present,NBBO 2003-09-10 to present,199 per month (20% off annual),Individual non-professional only,As above; quotes carry SIP and participant timestamps,As above,As above,As above,Unlimited calls; flat files incl. trades_v1 and quotes_v1,As above: data must be deleted within 30 days of cancelling so a one-month download-and-keep is not permitted as written,Large downloads for trades and quotes,Faithful for all candidates incl. B 2007+ and quote-based execution checks while subscribed; paid; needs user decision,https://massive.com/stocks ; docs under https://massive.com/docs/rest/stocks/,Undated,official,Read 2026-12-26
IQFeed (DTN),Core service plus exchange fees,Consolidated (vendor-processed),May 2007 to present (minute bars),May 2007 to present,From listing to present (not separately verified),Yes,180 calendar days of tick only,Not verified,108.15 per month plus 50 start-up plus 7.35 per exchange (NYSE / NASDAQ / NYSE American) non-pro,Subscription; non-professional rates,Not verified,Not verified,Not verified,Vendor-built bars; filters not verified,Not verified,Not verified; paper authors state contractual limits prevent sharing their IQFeed database,Paper's own B source so closest match; long tick history unavailable,Closest to the SPY paper's data; paid; terms unverified,https://www.iqfeed.net/index.cfm?displayaction=data&section=services ; https://www.iqfeed.net/index.cfm?displayaction=data&section=fees,Fees as of 2025-12-01,official,Read 2026-12-26; several fields not verified
Interactive Brokers,TWS API historical bars,Consolidated but filtered,Earliest date not verified (use reqHeadTimestamp),Not verified,Not verified,Yes,Limited,BID_ASK bars (double pacing cost),Free with funded account plus Level 1 market-data subscription,IBKR account; real-time subscription needed for API history (from search snippet of current docs),Time zone chosen at TWS login; bar-start not verified,useRTH flag,TRADES split-adjusted not dividend-adjusted; ADJUSTED_LAST both,"Filtered for some trade types (combos, blocks, derivatives) so volume is lower than unfiltered feeds",No identical request within 15 s; max 60 requests per 10 minutes; 1 D per request for 1-min bars,Not verified,Authors report a 2026 re-download of the same days differed from their 2023 download with over 350 of 390 one-minute bars stale in some sessions; the ORB paper's original source,Not recommended as primary: slow to pull and not reproducible over time per the authors' own report,https://interactivebrokers.github.io/tws-api/historical_bars.html ; https://interactivebrokers.github.io/tws-api/historical_limitations.html ; https://concretumgroup.com/backtesting-data-quality-can-your-data-provider-be-trusted/,Deprecated docs page undated; author article 2026-04-12,official (deprecated page) plus author-reported,Current IBKR docs returned 403; partly unverified
Databento,EQUS.SIP (US Equities Consolidated SIP),SIP consolidated (CTA and UTP) with official NBBO,History start not stated on pages read,Not stated,Not stated,Build from trades (ohlcv-1m availability not verified),Yes,Yes (CMBP-1 / TBBO / BBO-1s / BBO-1m),"Usage-based, from 0.40 per GB for equities; 125 free credit expiring 6 months after signup; exact cost of a pull not verified",Account signup,ts_event marks bar start; UTC nanoseconds,All sessions in feed; pre-2026-06 data has nothing after 20:00 ET,None (raw); corporate actions separate,Vendor recommends building bars from trades; corrections not reflected in OHLCV,Usage-based,Historical licence and retention terms not verified,Data before 2026-06-01 was generated from third-party packet captures with known coverage gaps,Candidate for narrow-window quote checks around 09:30-09:40 within the free credit; needs start-date check first,https://databento.com/docs/datasets/equs-sip ; https://databento.com/catalog/us-equities,Undated,official,Read 2026-12-26; start date and terms not verified
Databento,XNAS.ITCH (Nasdaq TotalView),Single venue (Nasdaq only),2018-05-01 to present (Nasdaq prints only),2018-05-01 to present,2018-05-01 to present,Build from trades or ohlcv,Yes (Nasdaq only),Nasdaq book only; not NBBO,Usage-based,Account signup,Bar start,Venue hours,Raw,Venue trades only,Usage-based,Not verified,Not consolidated: highs/lows and volume differ from SIP. Start date matches Video 1's stated May 2018 start (my inference that the video used this dataset),Secondary check only,https://databento.com/catalog/us-equities,Undated,official,Read 2026-12-26
Databento,EQUS.MINI,Proprietary blend of venues; synthetic NBBO,2023-03-28 to present,2023-03-28 to present,2023-03-28 to present,Yes,Yes (subset),Synthetic mini NBBO,Usage-based; no licence fees,Account signup,Bar start,As feed,Raw,Subset of venues,Usage-based,Not verified,Authors report 16 of 753 days (2.1%) give a different ORB direction versus other providers,Not suitable as primary,https://databento.com/blog (2025-02-01) ; https://concretumgroup.com/backtesting-data-quality-can-your-data-provider-be-trusted/,2025-02-01; 2026-04-12,official plus author-reported,Read 2026-12-26
Kibot,One-off purchase,Vendor-compiled (provenance not verified),1998 to present,1998 to present (start not separately verified),Not verified,Derive,Tick with bid/ask from Sep 2009 (Top 50 ETFs bundle 1350),Bid/ask from Sep 2009,125 one-off for SPY plus QQQ full 1-minute history; TQQQ price not verified,Purchase,Not verified,Not verified,"Unadjusted, split-adjusted and fully adjusted files",Not verified,Download,Licence terms not verified,Provenance and filters undocumented in what was read; free samples cover only IBM / OIH / IVE / WDC,Cheapest one-off route to SPY 2007-2015 that you may be able to keep; verify licence before buying,https://www.kibot.com/buy.aspx ; https://www.kibot.com/free_historical_data.aspx,Undated,official,Read 2026-12-26; licence and conventions not verified
FirstRate Data,One-off purchase,Vendor-compiled from 25 exchanges including dark pools,2000-01-03 to present,Not verified,Not verified,Provided,Not verified,Not verified,Purchase price not shown in page text; updates about 99.95 per year per ticker,Purchase; two-week free sample per ticker,Bar start; US Eastern,04:00-20:00 ET (23-hour from 2026-12-06),"Unadjusted, split-only and split-plus-dividend files",No empty bars,Download,Stated as perpetual licence; derivative and commercial use allowed; no raw redistribution,Provenance beyond the vendor description not audited,Candidate one-off route with the clearest keep-forever licence; price to confirm,https://firstratedata.com/about/FAQ ; https://firstratedata.com/i/etf/SPY,Undated,official,Read 2026-12-26; price not verified
EODHD,EOD plus Intraday plan,Not stated as SIP,2004 to present (1-min),2004 to present,Not verified,Yes,No,No,29.99 per month,Subscription; free plan has no intraday,UTC,Includes pre-market and after-hours,Raw,Not verified,120 days per request,Not verified,Feed provenance unclear,Cheap but unverifiable provenance: secondary check at most,https://eodhd.com/financial-apis/intraday-historical-data-api ; https://eodhd.com/pricing,Undated,official,Read 2026-12-26
Alpha Vantage,Premium,Not verified,2000-01 to present via month parameter,2000-01 to present,Not verified,Yes,No,No,From 49.99 per month; free tier 25 requests per day and no historical intraday,Subscription,Not verified,extended_hours=true default,adjusted=true default (split and dividend),Not verified,75 requests per minute on entry premium,Not verified,Adjusted by default which is unsafe for cents-based costs; provenance unverified,Not recommended as primary,https://www.alphavantage.co/documentation/ ; https://www.alphavantage.co/premium/,Undated,official,Read 2026-12-26
Tiingo,Free / Power,IEX only,Depth not verified,Depth not verified,Depth not verified,Yes,No,No,0 or 30 per month,Personal internal use,Not verified,Not verified,Not verified,IEX volume only,50 requests per hour free,Internal personal use,Single venue with a small share of volume,Not suitable,https://www.tiingo.com,Undated,official,Read 2026-12-26
Twelve Data,Basic / paid,Not verified,Depth not verified,Depth not verified,Depth not verified,Yes,No,No,0 or from 29 per month,Free tier not for commercial use,Not verified,Not verified,Not verified,Not verified,8 credits per minute free,Not verified,Unknown provenance,Not suitable without verification,https://twelvedata.com/pricing,Undated,official,Read 2026-12-26
Yahoo Finance,Chart endpoint via yfinance,Not consolidated-grade; undocumented,Last 30 days only (7 days per request),Last 30 days only,Last 30 days only,About 60 days,No,No,0,No official API; terms not verified,Not verified,Not verified,Adjusted variants,Undocumented,Unofficial,Terms not verified,No history; undocumented; used by one small independent test (43 sessions),Not usable for replication,https://github.com/ranaroussi/yfinance/wiki,Undated,secondary,Read 2026-12-26
Stooq,Free downloads,Not verified,Not verified (page returned empty),Not verified,Not verified,Not verified,No,No,0,None,Not verified,Not verified,Not verified,Not verified,Not verified,Not verified,Could not be read,Not established,https://stooq.com,n/a,official,Not verified
Kaggle / GitHub mirrors,Community uploads,Unknown,Varies; none verified,Varies,Varies,Varies,No,No,0,None,Unknown,Unknown,Unknown,Unknown,n/a,"Usually re-uploads of vendor data without redistribution rights; no open-licensed SPY, QQQ or TQQQ minute dataset was found (search not exhaustive)",Provenance and licence problems,Do not use as canonical,n/a,n/a,secondary,Not verified
WRDS TAQ,Academic subscription,SIP consolidated (NYSE TAQ),Daily TAQ from 2003-09-10; monthly TAQ 1993-2014,As SPY,From listing,Derive,Yes,Yes (NBBO),Institutional subscription,University affiliation,Exchange timestamps,Full,Raw,Full tape with condition codes,n/a,Institutional licence,Gold standard but access-gated,Best quality if you have university access; ask your institution (cost-free route worth checking),https://wrds-www.wharton.upenn.edu,Undated,official,Read 2026-12-26; eligibility text not read
NYSE Daily TAQ,Direct from exchange,SIP consolidated,1993 to present,1993 to present,From listing,Derive,Yes,Yes (NBBO),3800 per month with 12-month minimum; back history 3800 per data month for first 12 then 500 per data month,Commercial contract; academic pricing by enquiry,Exchange timestamps,Full,Raw,Full tape,Bulk files,Exchange licence,Cost,Not viable for an individual,https://www.nyse.com/publicdocs/nyse/data/NYSE_Historical_Market_Data_Pricing.pdf,Copyright 2026,official,Read 2026-12-26
Dukascopy,CFD price history,Broker CFD quotes (not exchange trades),Not exchange data,Not exchange data,Not exchange data,n/a,n/a,n/a,0,None,n/a,n/a,n/a,n/a,n/a,Not verified,CFD prices are not the ETF tape,Not suitable,https://www.dukascopy.com,Undated,official,Homepage only
Databento,GLBX.MDP3 (CME futures; relevant only to the Video 2 futures variant),Exchange direct,n/a (ES and NQ futures from 2010-06-06),n/a,n/a,ohlcv-1m provided,Yes,Yes (MBP-1 / TBBO),Usage-based; 125 free credit applies,Account signup,Bar start,Globex hours,Raw contracts; continuous series must be built,Exchange trades,Usage-based,Not verified,Does not cover 2007 to mid-2010,Only if the futures hypothesis (H-B4) is approved,https://databento.com/catalog/cme/GLBX.MDP3,Undated,official,Read 2026-12-26
Author-provided data,None,n/a,Not shared,Not shared,Not shared,n/a,n/a,n/a,n/a,n/a,n/a,n/a,n/a,n/a,n/a,"SPY paper FAQ Q2: due to contractual agreements, we are unable to share the specific database",n/a,Not available,ssrn-4824172.pdf p.30,2025-09-22,official (author),Read by me
````


---
---

<!-- ===== PART 4 OF 8: DATA_RECONCILIATION_PLAN.md ===== -->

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


---
---

<!-- ===== PART 5 OF 8: ARCHITECTURE_PROPOSAL.md ===== -->

# ARCHITECTURE_PROPOSAL.md

**Status:** proposal for review, 26 Dec 2026. No code, repo, account or service was created.
Claude Code facts below were read from the official docs at code.claude.com on 26 Dec 2026; each carries its page. Items I could not confirm are marked **not verified**.

---

## 1. Principles

1. **The runner does not know Claude exists.** A plain Python command takes a run manifest, validates it, executes, writes outputs. No LLM call anywhere in the path from manifest to metrics.
2. **Specs are data, not prose.** A frozen spec is a versioned file with a hash. The runner refuses a manifest whose spec hash is not in `specs/approved/`.
3. **Real restrictions come from the operating system.** Claude Code's own controls are useful for workflow and context hygiene. They are not what protects the holdout.
4. **Smallest thing that works.** One engine, one repo, three roles. Add parts only when a named problem requires them.

---

## 2. What each Claude Code feature actually gives you

| Feature | What it is good for | Is it an access control? | Source (official, read 26 Dec 2026) |
|---------|--------------------|--------------------------|--------------------------------------|
| `CLAUDE.md` | Persistent project conventions. Docs suggest keeping each file under ~200 lines. | **No.** Docs: Claude "treats CLAUDE.md files … as context. They aren't enforced configuration." | https://code.claude.com/docs/en/memory.md |
| Subagents | Separate context window per role; only a summary returns. Per-agent `tools` / `disallowedTools`, `model`, `effort`, `isolation: worktree`. | **No.** A tool list removes tools, but docs note a subagent "can still change files through Bash." Path-scoped restriction per subagent: **not verified**. | https://code.claude.com/docs/en/sub-agents.md |
| Skills | On-demand procedures (body loads only when invoked). | **No.** `allowed-tools` grants, it does not restrict. | https://code.claude.com/docs/en/skills.md |
| Hooks | Deterministic checks around tool calls; `PreToolUse` can block (exit code 2 or a `deny` decision). | **Partial.** Docs advise using the permission system "rather than a hook to enforce an allow or deny"; a timed-out `PreToolUse` hook does not block. | https://code.claude.com/docs/en/hooks.md |
| Permission rules (`deny`/`ask`/`allow`) | Blocking specific tool calls; deny wins in every scope and still applies in bypass mode. | **Partial.** `Read(...)` deny covers the Read tool and recognised file commands (`cat`, `head`…), but docs say other commands (e.g. a Python subprocess) "can still read or change a denied file", and Bash patterns are "fragile". | https://code.claude.com/docs/en/permissions.md |
| Bash sandbox (Seatbelt on macOS) | OS-level limits on shell commands: `sandbox.filesystem.denyRead`, network allow-list. | **Partial.** Docs: "Bash sandboxing isn't a security boundary." Read/Edit/Write tools, hooks and local MCP servers run outside it. | https://code.claude.com/docs/en/sandboxing.md |
| Worktrees | Parallel code changes without collisions. | **No.** Isolates edits, not access. | https://code.claude.com/docs/en/worktrees.md |
| MCP | External tools. | **No**, and a risk: docs warn servers that fetch external content expose you to prompt injection; Read-deny rules do not cover files an MCP server opens itself. | https://code.claude.com/docs/en/mcp.md , https://code.claude.com/docs/en/security.md |
| Model aliases | Convenience. | n/a. Docs: "Aliases update over time"; pin a full model name if a version matters. | https://code.claude.com/docs/en/model-config.md |
| Headless `claude -p` / CI | Scripted Claude runs. `--bare` skips hooks, skills, MCP, CLAUDE.md. | n/a | https://code.claude.com/docs/en/headless.md |
| **Separate OS user, container or VM** | Keeping files out of reach of the whole Claude process. | **Yes** — the strongest option the docs describe. | https://code.claude.com/docs/en/sandbox-environments.md |

Two consequences the design brief understates:

- **Anything Claude can read is sent to the model provider.** Docs: "Your prompts and the files Claude reads are transmitted to the Anthropic API". So a holdout the agent *can* read is not sealed even if the agent is told not to read it. Isolation has to be physical absence, not a rule.
- **Vendor-licensed data in the workspace has the same property, and at least one vendor's terms address it directly.** Alpaca's Master Market Data Services User Agreement (last updated 19 Oct 2026), §9(i), bars making market data available "to any AI Tool that may retain, train on or use Market Data for its own purposes" or through an MCP-type interface unless expressly permitted. Whether that agreement or the older Brokerage Agreement governs a free-plan account was **not verified**. Design consequence regardless: **raw vendor bars are processed by scripts, never opened by the agent.** The agent sees manifests, hashes, summary statistics, run outputs (trades, equity) and synthetic fixtures. Deny rules on `~/quant-data/raw/**` and `normalized/**` support this; they are a guard-rail, and the real control is that scripts, not the agent, do the reading. This is a user decision (OPEN_DECISIONS D-07) because run outputs are derived from the data and the line needs your judgement and, ideally, a question to the vendor.

---

## 3. Roles — three, not seven

**Verdict on the seven-agent proposal: REJECT as an initial build.** Each extra agent adds a hand-off where detail is lost, and none of the seven boundaries is enforced by Claude Code anyway. Context separation is the real benefit of a subagent; that is worth having in exactly one place — the auditor, who should not inherit the implementer's reasoning.

| Role | Does | Tools | Why separate |
|------|------|-------|--------------|
| **Main session** (researcher + spec writer + implementer) | Source review, draft specs, write code and tests, launch runs via the runner CLI, draft reports | Normal dev tools, sandbox on, deny rules for raw data and secrets | One context keeps spec and code consistent |
| **Auditor subagent** | Reviews a diff or a completed run against the frozen spec; produces a findings memo | `Read, Grep, Glob` only — **no Bash** (Bash is the documented write bypass) | Fresh context, not anchored on the author's reasoning |
| **Evaluator** — *not a Claude agent* | Runs the sealed holdout once from a signed manifest | A Python CLI under a different OS user | Must be outside Claude's reach entirely |

Add later, only on a named trigger:
- *Literature/practitioner researcher* — when source volume makes the main context unwieldy.
- *Data engineer* — when a second vendor is added and reconciliation becomes its own workstream.
- *Reporter* — when reports are produced on a schedule.
- A dedicated Reddit agent is **not** recommended; see DECISION_REVIEW_REPORT §6.

Model choice: do not hard-code a model name in agent files. Use `inherit` or an alias, and record the *resolved* model ID in each audit memo for traceability. Use the highest-effort setting for spec audits and look-ahead reviews; default effort elsewhere.

---

## 4. Engine: custom runner vs. existing frameworks

Requirements, from the specs: 1–3 symbols; 1-minute bars (optionally 1-second or trades around stops); at most a few trades a day; flat overnight; explicit, auditable fill rules (gap-through, same-bar stop/target, entry latency, participation cap); as-traded prices with cents-per-share costs; calendar-aware sessions; deterministic output.

Versions and fill rules below were read from PyPI, GitHub and each project's docs or source on 26 Dec 2026.

| Engine | Latest release / status | Licence | How it resolves stops inside a bar | Fit |
|--------|------------------------|---------|-------------------------------------|-----|
| **Custom loop** | n/a | ours | Whatever the spec says, in ~40 readable lines | **Best**: every fill rule is explicit and testable against fixtures |
| NautilusTrader | 1.231.0 (2 Aug 2026); 2.0 in release-candidate (rc12 on 26 Dec 2026). Very active | LGPL-3.0+ | Splits each bar into synthetic O→H→L→C ticks; "The first visited level determines which order can fill first"; docs say there is no native next-bar-open fill mode | Powerful, heavy; API churn during the 2.0 transition; its bar heuristic is not our spec |
| vectorbt (open source) | 1.2.3 (24 Dec 2026). Active again | Apache-2.0 + Commons Clause | Stop checked first; "If hit before open, returns open"; stop beats target in the same bar | Good for fast sweeps; price-level stops such as a band/VWAP need custom order functions |
| VectorBT PRO | v2026.10.5; paid ($25/month or $500 lifetime), private source | Proprietary | Not examined (docs gated) | Not justified |
| Backtrader | 1.9.78.123 (19 Apr 2023); no commits since | GPLv3+ | Stop gaps fill at the open; same-bar stop/target decided by order-processing order | Unmaintained; avoid for new work |
| backtesting.py | 0.6.6 (22 Jul 2026). Low cadence | AGPL-3.0 | Stop-market fills at the worse of open and stop; warns that same-bar outcomes are "somewhat dubious"; single asset | Fine for a quick look, not for audit |
| zipline-reloaded | 3.2.1 (25 Oct 2026). One maintainer | Apache-2.0 | Triggers tested on the bar **close** only; no intrabar stop | Poor fit |
| QuantConnect LEAN (local) | Continuous builds; CLI 1.0.237 (21 Dec 2026) | Apache-2.0 | Stop-market fills at `min(open, stop)` minus slippage for sells; no fill on the submission bar | Capable; Docker and data plumbing overhead; ties to their ecosystem |
| bt | 1.4.1 (10 Oct 2026) | MIT | No order-level stops | Wrong tool (portfolio rebalancing) |

No engine resolves same-bar stop-versus-target ordering from one-minute data; each applies its own convention. So the convention has to be ours and written in the spec regardless of engine.

**Recommendation: a small custom event loop (roughly 500–800 lines including the fill model), pandas/NumPy + `exchange_calendars`, no framework.** Reasons:
- The hard part of these strategies is the fill model, and every framework hides it behind its own conventions. Auditing someone else's intrabar logic costs more than writing forty lines we fully control.
- The published author code for both strategies is plain pandas loops, so a like-for-like comparison is simplest in the same style.
- Nothing here needs portfolio-scale vectorisation, order-book simulation or live adapters.

**Independent cross-check (optional, recommended once):** rather than a second framework, a second *implementation* — the auditor role (or a fresh session) writes a ~150-line vectorised recomputation of the trade list from the written spec alone, never seeing the main engine. Agreement trade-by-trade is strong evidence the spec is unambiguous. Both videos describe doing exactly this ("independent rebuild", V1 lines 111–113, V2 lines 176–180) and it is the cheapest high-value control available.

Rejected: running VectorBT + Backtrader + NautilusTrader side by side. Three sets of fill semantics produce three answers and no way to say which is right.

---

## 5. Holdout isolation (real controls)

1. **Location.** The sealed window is never downloaded into the research repo. It lives under a different macOS user account (e.g. `quant-eval`), in a directory with mode `700` owned by that user, or on an encrypted disk image/external volume that is unmounted during research.
2. **Acquisition.** The data-pull script takes an explicit `--end-date`. The research user's config pins that date to the day before the sealed window starts. The sealed pull is run by the evaluator account only, at G10.
3. **Evaluator program.** A separate small repo or a tagged, read-only checkout of the runner. Input: a run manifest (spec hash, code commit, data hash, cost model) signed off by the user. It verifies hashes, runs once, writes a report and an entry in an append-only log, and refuses a second run with the same candidate ID.
4. **Belt and braces inside Claude Code** (convenience, not the boundary): `permissions.deny` for `Read(//<abs path to sealed dir>/**)`; `sandbox.filesystem.denyRead` for the same path; sandbox network allow-list limited to the data vendor's API host so an agent cannot pull the sealed dates itself; no vendor API key in the research user's environment — the pull script reads it from the macOS keychain or a file the agent is denied.
5. **The honest weak point.** Data vendors serve the sealed dates to anyone with the API key. The key is therefore the thing to protect. If the agent's shell can read the key, the holdout is only sealed by convention.
6. **What is recorded.** Date/time, manifest hash, operator, outputs hash. A second look requires a new candidate version and is reported as such.

---

## 6. Directory layout (amended from the brief)

Changes from the brief's tree: `experiments/registry.json` becomes an append-only JSONL (a single JSON file gets rewritten, which defeats append-only); raw data is moved out of the repo; `src/features` and `src/portfolio` are dropped until something needs them; `.claude/agents` holds one file.

```text
quant-research/                  # git repo, research user
├── CLAUDE.md                    # <200 lines: conventions, forbidden actions, where things live
├── README.md
├── pyproject.toml
├── uv.lock
├── specs/
│   ├── drafts/
│   └── approved/                # frozen; change = new version file, never edit
├── configs/
│   ├── data_sources.yaml        # vendors, feeds, end-date pin
│   └── runs/                    # run manifests (one file per run)
├── research/
│   ├── source_register.csv
│   ├── evidence_ledger.csv
│   ├── hypothesis_register.yaml
│   └── practitioner_notes/      # user-supplied links/excerpts only
├── src/qr/
│   ├── data/                    # loaders, normalisation, calendar, quality checks
│   ├── engine/                  # event loop, fill model, cost model, sizing
│   ├── strategies/              # one module per approved spec ID
│   ├── metrics/
│   └── cli.py                   # `qr run <manifest>`  — the only way to run
├── tests/
│   ├── fixtures/                # synthetic CSVs + expected trades
│   ├── unit/
│   ├── execution/
│   ├── lookahead/
│   └── data_quality/
├── experiments/
│   ├── registry.jsonl           # append-only trial log
│   └── runs/<run_id>/           # manifest copy, trades, equity, metrics, logs; chmod a-w after write
├── reports/
│   ├── decisions/               # this package lives here
│   ├── replication/
│   ├── robustness/
│   └── audits/
└── .claude/
    ├── settings.json            # deny rules, sandbox config
    ├── agents/auditor.md
    └── skills/                  # run-backtest, register-hypothesis, audit-run

~/quant-data/                    # OUTSIDE the repo, research user
├── raw/<vendor>/<dataset>/      # immutable, hashed, never edited
├── normalized/
└── manifests/

/Users/quant-eval/…              # other OS user: sealed data + evaluator checkout
```

---

## 7. Runner contract

`qr run configs/runs/<id>.yaml` does, in order:
1. Load manifest; reject unknown keys.
2. Verify: spec file hash is in `specs/approved/`; git tree is clean and commit matches; `uv.lock` hash matches; every data file hash matches its data manifest; date range lies inside the allowed (non-sealed) range.
3. Append a `started` line to `registry.jsonl` (so crashed and abandoned runs are counted).
4. Execute deterministically (no wall-clock, no unseeded randomness; stochastic tests take an explicit seed).
5. Write trades (with `decision_ts`, `last_input_ts`, `fill_ts`, fill rule used, ambiguity flags), daily equity, metrics, environment info; make the run directory read-only; append a `finished` line with output hashes.

A manifest contains: strategy ID + spec version/hash; dataset ID + hashes; code commit; lock hash; all parameters; cost and fill model IDs with parameters; start/end; split label (replication/validation); trial family; seed; free-text purpose written **before** the run.

Hooks worth having (as guard-rails, not security): a `PreToolUse` check that blocks edits under `specs/approved/` and `experiments/runs/`; a `PostToolUse` formatter/test trigger. Put the equivalent protection in git too (a pre-commit check and, if hosted, branch protection on `specs/approved/`).

---

## 8. Explicitly out of scope for this phase

No broker SDK in dependencies. No order code. No account connection, paper or live. No MCP server with market or account access. No scheduled jobs. No purchases.


---
---

<!-- ===== PART 6 OF 8: VALIDATION_PROTOCOL.md ===== -->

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


---
---

<!-- ===== PART 7 OF 8: OPEN_DECISIONS.md ===== -->

# OPEN_DECISIONS.md

**Prepared:** 26 Dec 2026. Each item: options, my recommendation, impact, and whether your approval is required. Nothing below has been acted on.

| ID | Decision | Options | Recommendation | Impact if wrong | Approval |
|----|----------|---------|----------------|-----------------|----------|
| **D-01** | Primary data source for A (QQQ, TQQQ 2016 →) and for SPY 2016 → | (a) Alpaca free plan, SIP, raw; (b) Massive Developer $79/month; (c) one-off purchase | (a), after you read the Alpaca market-data agreement yourself | Wrong vendor → re-pull and re-audit; licence breach risk if terms are misread | **Required** (account creation and terms acceptance are yours to do) |
| **D-02** | Scope of Strategy B given no free SPY data for 2007–2015 | (a) Partial replication 2016 →, labelled partial, compared with the paper's monthly table; (b) check university WRDS access; (c) buy: Kibot $125 one-off / FirstRate (price to confirm, perpetual licence) / Massive Advanced $199 for a month (delete after) / IQFeed ≈ $180 first month; (d) defer B | (a) now, decide (c) after A is done | (a) cannot test 2008–2015, where much of the published return sits | **Required** for any spend |
| **D-03** | Second vendor for cross-checking | (a) Massive Basic free, last 2 years; (b) Massive Developer for one month; (c) none | (a) | Without overlap, vendor error is invisible | Required for (b) |
| **D-04** | Minimum economically meaningful net effect, per candidate | e.g. net Sharpe ≥ 0.5 at 1¢/share slippage; or net expectancy ≥ 0.05R (A); or net annual return ≥ buy-and-hold at lower drawdown | You choose. I suggest net Sharpe ≥ 0.5 at the central cost and > 0 at the pessimistic cost | Sets power statements and the supported/inconclusive/contradicted verdict; chosen after results it is worthless | **Required, before any run** |
| **D-05** | Central and pessimistic cost assumptions | Slippage per share one-way: 0.5¢ / 1¢ / 2¢; commission 0.0035 or 0.005; account size $25k / $100k; participation cap 1% of minute volume | Central: 1¢, $0.0035, $25k, 1%. Pessimistic: 2¢ | Decisive for A2; important for A1 and B | **Required, before any run** |
| **D-06** | A2 leverage cap on TQQQ | (a) 4× as in the paper; (b) broker-true intraday buying power (≈1.33× if FINRA RN 09-53 applies); (c) both, evaluate only (b) | (c). Please confirm the figure with your broker | (a) overstates achievable size by up to 3× | **Required** |
| **D-07** | How the agent may touch licensed data | (a) Scripts only; agent sees hashes, summaries, run outputs; (b) agent may read normalised bars; (c) ask the vendor in writing first | (a), and (c) if results will ever be shared | Possible breach of Alpaca §9(i) (AI-tool clause); data sent to the model provider | **Required** |
| **D-08** | Execution model for `-exec` specs | (a) Next-bar open ± fixed cents (free); (b) quote-based using historical NBBO where obtainable; (c) both | (a) first; (b) only if D-13 is approved | (a) may misstate 09:35 costs in either direction | Required for (b) |
| **D-09** | `R_min` for ORB (reject trades with tiny stop distance) | $0.01; $0.05; 0.02% of price | 0.02% of price | Tiny-R trades are always max-size; a few of them can dominate | Required |
| **D-10** | B1/B2 entry rule | (a) Authors' code: enter only if beyond band **and** VWAP; (b) paper text: band only | (a), after re-reading the notebook directly | Different trade list; replication target may not be reachable with the wrong one | Required |
| **D-11** | Prior close used in B on ex-dividend days | (a) Dividend-adjusted (code); (b) raw (paper formula) | (a) | About four days a year | Advisory |
| **D-12** | Replication tolerance | Proposed: trades ±2%, win rate ±2 pts, Sharpe ±0.15, same-sign years 6 of 7 (A) / 14 of 17 (B) | As proposed, fixed before the run | Too tight → chasing vendor noise; too loose → false comfort | Required |
| **D-13** | Quote-data feasibility check | (a) Test whether Alpaca free historical quotes cover 09:30–09:40 from 2016; (b) Databento free credit; (c) skip | (a) | Without quotes the central question for A2 stays on assumptions | Required |
| **D-14** | Holdout isolation | (a) Separate macOS user for evaluator and vendor key; (b) encrypted volume unmounted during research; (c) convention only | (a) | (c) is not a holdout | **Required** (you create the account) |
| **D-15** | Sealed window start | 2026-01-01; or a later date | 2026-01-01 | Longer sealed window → less validation data, slightly more power | Required |
| **D-16** | Hypotheses outside the five candidates | Register now or defer: H-A3 (ATR-stop ORB), H-B4 (Noise Area on NQ futures), H-B5 (continuous-stop B1) | Defer all until baselines are replicated | Scope creep; more trials to account for | Required |
| **D-17** | Reddit and practitioner input | (a) Manual reading, user-pasted link + excerpt + date; (b) apply for approved API access; (c) none | (a). Read Reddit's four policy pages yourself before considering (b) | Terms and litigation exposure | Required |
| **D-18** | Engine | (a) Small custom loop + blind second implementation; (b) existing framework | (a) | (b) ties results to a framework's bar heuristics | Required |
| **D-19** | Agent roles | (a) Main session + read-only auditor + non-Claude evaluator; (b) seven agents | (a) | — | Required |
| **D-20** | Where raw data lives | (a) Outside the repo (`~/quant-data`), never in git; (b) in-repo `data/raw` | (a) | Licence and accidental-commit risk | Advisory |
| **D-21** | Report-file location | These nine files are in the working folder root. Move to `reports/decisions/` when the repo is created? | Yes | — | Advisory |

## Items I could not resolve and that need a human to look

1. Reddit's current Help article, Data API Terms, Public Content Policy and User Agreement (blocked to automation).
2. Whether Alpaca's Master Market Data agreement or its Brokerage Agreement governs a free-plan account, and the exact first date of free SIP history.
3. Current FINRA Rule 4210 treatment of leveraged ETFs and the status of FINRA's day-trading margin rule changes; your broker's actual TQQQ intraday buying power.
4. Kibot and FirstRate licence terms and prices; IQFeed storage terms.
5. Databento `EQUS.SIP` history start and the cost of a narrow quote pull.
6. The SPY authors' Colab notebook, read line by line (it was relayed by a fetch tool).
7. What changed in the September 2025 revisions of both papers.
8. Upload dates of the two videos; timecoded transcripts.
9. TQQQ's split history, from ProShares.


---
---

<!-- ===== PART 8 OF 8: SOURCE_REGISTER.csv ===== -->

# SOURCE_REGISTER.csv

````csv
id,title,author_or_publisher,url_or_doi,source_type,evidence_class,publication_or_revision_date,period_of_data_studied,official_or_secondary,how_verified,claims_supported
S01,Can Day Trading Really Be Profitable? Evidence of Sustainable Long-term Profits from Opening Range Breakout (ORB) Day Trading Strategy vs. Benchmark in the US Stock Market,C. Zarattini; A. Aziz,https://papers.ssrn.com/abstract=4416622 (local file ssrn-4416622.pdf),Working paper (SSRN; not peer reviewed),Author-reported,First version 2023-04-24; this version 2025-09-22,2016-01-01 to 2023-02-17,official (author),Read in full by me from the supplied PDF,ORB rules; QQQ 675-676% and TQQQ 1484%; costs 0.0005 per share and no slippage; IBKR data; 9350% ATR variant
S02,Beat the Market: An Effective Intraday Momentum Strategy for S&P500 ETF (SPY),C. Zarattini; A. Aziz; A. Barbon,https://papers.ssrn.com/abstract=4824172 (local file ssrn-4824172.pdf); also Swiss Finance Institute Research Paper 24-97 https://ideas.repec.org/p/chf/rpseri/rp2497.html,Working paper (SSRN / SFI; not peer reviewed),Author-reported,First version 2024-05-10; this version 2025-09-22,2007-05 to 2024-04 (FAQ tables to 2024-12; monthly returns to 2025-08),official (author),Read in full by me; formula page checked on rendered image,Noise Area definition (absolute move); B0/B1/B2 results; costs; FAQ updates incl. 2025 YTD +1.0%; futures table
S03,I Hate That I Couldn't Break This Day Trading Strategy (video; transcript supplied),Algovibes (YouTube channel),https://www.youtube.com/watch?v=hrsyFccgOOE,Video / practitioner,Anecdote (independent rebuild; unaudited),Upload date not verified (after Oct 2026),2018-05 to 2026-10 (Nasdaq venue minute data),secondary,Transcript read in full by me (no timestamps; truncated at lines 63-66); channel via YouTube oEmbed by research agent,ORB rebuild; slippage sensitivity of tight-stop TQQQ; coin-flip control; 85% leverage-capped trades
S04,The Only Day Trading Strategy I Couldn't Break (video; transcript supplied),Algovibes (YouTube channel),https://www.youtube.com/watch?v=rnk-u1Wcn2A,Video / practitioner,Anecdote (independent rebuild; unaudited),Upload date not verified (after Oct 2026),2020 to 2026-10 (ES and NQ futures minute data),secondary,Transcript read in full by me (no timestamps; truncated at lines 211-213),Noise Area on futures: ES near zero; NQ +6.8 pts per trade t 2.6; concentration in top days; Dow and Russell lose
S05,quant_research_design_review.md,User / prior assistant,local file,Design brief,Proposal,2026-12-26,n/a,n/a,Read in full by me,Proposed workflow under audit
S06,ORB Strategy Backtest in Python Using Alpaca (10+ Years of Free Data),Concretum Group (M. Gabriel),https://concretumgroup.com/orb-strategy-backtest-in-python-using-alpaca-10-years-of-free-data/ ; notebook https://colab.research.google.com/drive/1OpAfxEMCTG_ZxmFL3nqr0u5hF_ZaSp3Q,Author code and article,Author-reported,Published 2026-04-23; modified 2026-05-11,2016-01-04 to 2026-04-20 (TQQQ only),official (author firm),Page fetched and notebook file read by research agent 2026-12-26,Not the original code; TQQQ only; Alpaca SIP raw; entry at 09:35 bar open; tie goes to stop; gap-aware stop fill; no slippage; 731k (H/L) and 17.9M (ATR) results
S07,Backtesting the Opening Range Breakout (ORB) Strategy Using Polygon.io,Concretum Group,https://concretumgroup.com/backtesting-the-opening-range-breakout-orb-strategy-using-polygon-io/,Author code and article,Author-reported,Published 2025-03-11,2016-01-01 to 2025-02-21 (TQQQ; H/L stop; no target),official (author firm),Fetched by research agent 2026-12-26,Earlier author notebook uses no target; 2327.8% Sharpe 1.07 max DD -37.1%
S08,Backtesting Data Quality: Can Your Data Provider Be Trusted?,Concretum Group,https://concretumgroup.com/backtesting-data-quality-can-your-data-provider-be-trusted/,Author article,Author-reported,Published 2026-04-12; modified 2026-04-24,About 2016 to 2026; Databento overlap about 750 days,official (author firm),Fetched by research agent 2026-12-26 (per-vendor figures are in images and were not read),226k to 726k spread across vendors; phantom prints; stale IBKR bars; early-close leakage; 16 of 753 days direction differs on Databento; original paper used IBKR
S09,Opening Range Breakout on TQQQ: The Last 2 Years,Concretum Group (Substack),https://concretumgroup.substack.com/p/opening-range-breakout-on-tqqq-the,Author update,Author-reported,2026-11-29,2016-12-21 to 2026-11-24,official (author firm),Fetched by research agent 2026-12-26,Commission raised to 0.0035; no slippage; H/L last 12 months -11% / -19%; full-period Sharpe 0.71-0.74 max DD about -40%; 11% and 38% vendor gaps after cleaning
S10,Python backtesting: Beat the Market (Polygon version),Concretum Group,https://concretumgroup.com/python-backtesting-beat-the-market-an-effective-intraday-momentum-strategy-for-the-sp500-etf-spy/ ; notebook https://colab.research.google.com/drive/1sYvAU_c9gLpc7hXtbrn2TBFIAVg9KulQ,Author code and article,Author-reported,About May 2024 (page undated),2022-05-09 to 2024-04-22,official (author firm),Fetched by research agent 2026-12-26; code lines relayed by fetch tool; notebook not read end to end,abs() in move; 14-day rolling with min_periods 13 and shift 1; dividend-adjusted prior close; decisions on closes every 30 minutes; sampled stops; VWAP gates entry; no slippage term; round() shares
S11,Backtesting: Riding Intraday Trends in US Markets Using MATLAB,Concretum Group,https://concretumgroup.com/backtesting-riding-intraday-trends-in-us-markets-using-matlab/,Author code and article,Author-reported,About May 2024 (page undated),Polygon sample,official (author firm),Fetched by research agent 2026-12-26,MATLAB abs() move; 15-return volatility window
S12,Designing a Profitable Intraday Strategy Using Python and Alpaca (7 years of free data),Concretum Group,https://concretumgroup.com/backtesting-7-years-of-free-data-beat-the-market-an-effective-intraday-momentum-strategy-for-the-sp500-etf-spy/,Author code and article,Author-reported,Undated (data to 2024-06-05),2018-01-01 to 2024-06-05,official (author firm),Fetched by research agent 2026-12-26,Alpaca SIP raw version; adds a gap-reversal component so not a pure replication
S13,A Profitable Day Trading Strategy For The U.S. Equity Market (Stocks in Play ORB),C. Zarattini; A. Barbon; A. Aziz,https://papers.ssrn.com/abstract=4729284 ; https://abarbon.com/papers/a-profitable-day-trading-strategy-for-the-u-s-equity-market,Working paper,Author-reported,2024-02; revised 2024-05-28,2016 to 2023,official (author),Co-author page fetched; SSRN text not read,Related later paper with different rules (stop-order entry; 10% ATR stop; relative-volume filter)
S14,spy-intraday-momentum-oos (GitHub),PazSheimy,https://github.com/PazSheimy/spy-intraday-momentum-oos,Independent replication,Independent (unaudited),Undated,In-sample 2015-2024; out-of-sample 2024-05 to 2026-03,secondary,README fetched by research agent 2026-12-26,OOS Sharpe 0.39 vs 1.34 in-sample on IQFeed data
S15,spy-intraday-momentum (GitHub),nikolaosntinas18,https://github.com/nikolaosntinas18/spy-intraday-momentum,Independent replication,Independent (unaudited),Undated,2016-01 to 2026-09,secondary,README fetched by research agent 2026-12-26,Sharpe 1.07 (2016-21) and 0.75 (2022-26); does not clearly beat buy-and-hold
S16,QuantConnect forum thread 17091: Beat the Market,Various users,https://www.quantconnect.com/forum/discussion/17091/beat-the-market-an-effective-intraday-momentum-strategy-for-s-amp-p500-etf-spy/p1,Forum discussion,Practitioner anecdote,About 2024-2025,Various,secondary,Fetched by research agent 2026-12-26,Authors' Colab fills at bar close and ignores spread; real spread is a drag; Sharpe 0.40 at 1x leverage in one user's run; relayed author slippage of 0.005 (unverified)
S17,The paper is right about the pattern and wrong about the trade (ORB on index CFDs),T.-P. Krueger (MQL5 blog),https://www.mql5.com/en/blogs/post/776235,Independent test,Independent (unaudited; author sells products),2026-09-25,2015-01 to 2026-06,secondary,Fetched by research agent 2026-12-26,Gross NQ +0.131R matches paper; net +0.002R
S18,Opening Range Breakout Strategy,QuantInsti,https://www.quantinsti.com/articles/opening-range-breakout-strategy/,Secondary article with small test,Independent (unaudited),About 2026-11,2026-08-04 to 2026-10-02 (43 sessions),secondary,Fetched by research agent 2026-12-26,+0.32R with SE 0.39R; leverage cap binds on 21 of 43; about 1100 trades needed to detect 0.13R
S19,Opening Range Breakout on Nasdaq-100 futures: pre-registered replication,L. J. Marx (QuantConnect forum),https://www.quantconnect.com/forum/discussion/21814/opening-range-breakout-on-nasdaq-100-futures-pre-registered-replicated-with-real-orders-failed-out-of-sample/,Independent test (draft),Independent (unaudited),Undated; data to 2026-11,2015 to 2026-11,secondary,Fetched by research agent 2026-12-26,Close variant failed on held-out 2015-2019; ten best trades are 66% of profit
S20,Improvements to Intraday Momentum Strategies Using Parameter Optimization and Different Exit Strategies,A. Maroy,https://doi.org/10.2139/ssrn.5095349,Working paper,Independent (unaudited; optimised),2025-01,Not established,secondary,Forum announcement only; paper not read,Optimised variants claim Sharpe above 3 (treat as overfitting risk example)
S21,Market intraday momentum,L. Gao; Y. Han; S. Z. Li; G. Zhou,https://doi.org/10.1016/j.jfineco.2018.05.009,Peer-reviewed (JFE 129(2)),Peer-reviewed,2018,1993 to 2013 (SPY),official,Citation confirmed via RePEc,Prior literature: first half-hour predicts last half-hour
S22,Hedging demand and market intraday momentum,G. Baltussen; Z. Da; S. Lammers; M. Martens,https://doi.org/10.1016/j.jfineco.2021.04.029,Peer-reviewed (JFE 142(1)),Peer-reviewed,2021,Multi-asset futures,official,Citation confirmed via RePEc,Prior literature: gamma hedging and intraday momentum
S23,Understanding intraday momentum strategies,C. Rosa,https://ideas.repec.org/a/wly/jfutmk/v42y2022i12p2218-2234.html,Peer-reviewed (J. Futures Markets 42(12)),Peer-reviewed,2022,Post-2013 extension,official,Citation confirmed; article not read (described in S02 p.3-4),Decline in intraday momentum predictability after 2013
S24,The Deflated Sharpe Ratio,D. Bailey; M. Lopez de Prado,https://doi.org/10.3905/jpm.2014.40.5.094 ; https://ssrn.com/abstract=2460551,Peer-reviewed (JPM 40(5)),Peer-reviewed,2014,n/a,official,Citation confirmed via Crossref,Selection-bias-adjusted Sharpe significance
S25,The Probability of Backtest Overfitting,D. Bailey; J. Borwein; M. Lopez de Prado; Q. Zhu,https://doi.org/10.21314/JCF.2016.322,Peer-reviewed (J. Computational Finance),Peer-reviewed,2016-2017,n/a,official,DOI confirmed via Crossref (volume and pages not confirmed),CSCV and PBO
S26,Advances in Financial Machine Learning (ch. 12),M. Lopez de Prado,Wiley 2018,Book,Established practitioner text,2018,n/a,official,From knowledge; not re-verified,CPCV
S27,...and the Cross-Section of Expected Returns,C. Harvey; Y. Liu; H. Zhu,https://doi.org/10.1093/rfs/hhv059,Peer-reviewed (RFS 29(1)),Peer-reviewed,2016,n/a,official,Citation confirmed via Crossref,Multiple-testing hurdle
S28,A Reality Check for Data Snooping,H. White,https://doi.org/10.1111/1468-0262.00152,Peer-reviewed (Econometrica 68(5)),Peer-reviewed,2000,n/a,official,Citation confirmed via Crossref,Data-snooping test
S29,A Test for Superior Predictive Ability,P. R. Hansen,https://doi.org/10.1198/073500105000000063,Peer-reviewed (JBES 23(4)),Peer-reviewed,2005,n/a,official,Citation confirmed via Crossref,SPA test
S30,The Stationary Bootstrap,D. Politis; J. Romano,https://doi.org/10.1080/01621459.1994.10476870,Peer-reviewed (JASA 89(428)),Peer-reviewed,1994,n/a,official,Citation confirmed via Crossref,Dependence-preserving resampling
S31,The Statistics of Sharpe Ratios,A. Lo,https://doi.org/10.2469/faj.v58.n4.2453,Peer-reviewed (FAJ 58(4)),Peer-reviewed,2002,n/a,official,Citation confirmed via Crossref,Sharpe standard errors
S32,Does Academic Research Destroy Stock Return Predictability?,R. D. McLean; J. Pontiff,https://doi.org/10.1111/jofi.12365,Peer-reviewed (J. Finance 71(1)),Peer-reviewed,2016,97 cross-sectional equity predictors,official,Citation confirmed via Crossref; magnitudes from memory,Post-publication decay prior (not intraday-specific)
S33,Alpaca Market Data API documentation and FAQ,Alpaca,https://docs.alpaca.markets/docs/about-market-data-api ; https://docs.alpaca.markets/docs/market-data-faq ; https://docs.alpaca.markets/reference/stockbars,Vendor documentation,Official documentation,Updated about 2026-11,n/a,official,Fetched by research agent 2026-12-26,Free plan: historical since 2016; SIP if end is 15+ minutes old; 200 calls per minute; adjustment options; bar-start timestamps
S34,Alpaca Master Market Data Services User Agreement,Alpaca,https://files.alpaca.markets/disclosures/library/Alpaca+-+Market+Data+-+Master+Services+Agreement.pdf,Vendor terms,Official terms,2026-10-19,n/a,official,PDF text read by research agent 2026-12-26,Personal non-commercial use; delete within 5 business days of termination; s9(i) AI-tool restriction
S35,Massive (formerly Polygon.io) pricing; rebrand notice; Market Data Terms of Service,Massive,https://massive.com/stocks ; https://massive.com/blog/polygon-is-now-massive ; https://massive.com/legal/market-data-terms-of-service,Vendor documentation and terms,Official,Rebrand 2025-10-30; terms 2026-11-03,n/a,official,Fetched by research agent 2026-12-26,Plan tiers and history depth; data from 2003-09-10 on Advanced; delete within 30 days of licence end
S36,IQFeed services and fees,DTN,https://www.iqfeed.net/index.cfm?displayaction=data&section=services ; https://www.iqfeed.net/index.cfm?displayaction=data&section=fees,Vendor documentation,Official,Fees as of 2025-12-01,n/a,official,Fetched by research agent 2026-12-26,Minute history from May 2007; 180 days of tick; pricing
S37,TWS API historical bars and limitations (deprecated docs),Interactive Brokers,https://interactivebrokers.github.io/tws-api/historical_bars.html ; https://interactivebrokers.github.io/tws-api/historical_limitations.html,Vendor documentation (deprecated page),Official,Undated,n/a,official,Fetched by research agent 2026-12-26; current docs returned 403,Filtered historical feed; pacing limits; adjustment
S38,Databento US equities catalog; EQUS.SIP dataset docs; GLBX.MDP3,Databento,https://databento.com/catalog/us-equities ; https://databento.com/docs/datasets/equs-sip ; https://databento.com/catalog/cme/GLBX.MDP3,Vendor documentation,Official,Undated,n/a,official,Fetched by research agent 2026-12-26,EQUS.SIP exists; pre-2026-06 data from third-party captures; XNAS.ITCH from 2018-05-01; GLBX from 2010-06-06; 125 free credit
S39,Kibot purchase and free-data pages,Kibot,https://www.kibot.com/buy.aspx ; https://www.kibot.com/free_historical_data.aspx,Vendor documentation,Official,Undated,n/a,official,Fetched by research agent 2026-12-26,SPY plus QQQ 1-minute full history 125; minute history from 1998; no free SPY
S40,FirstRate Data FAQ and SPY page,FirstRate Data,https://firstratedata.com/about/FAQ ; https://firstratedata.com/i/etf/SPY,Vendor documentation,Official,Undated,n/a,official,Fetched by research agent 2026-12-26,SPY 1-minute from 2000-01-03; perpetual licence stated; bar-start Eastern timestamps
S41,NYSE Historical Market Data Pricing,NYSE,https://www.nyse.com/publicdocs/nyse/data/NYSE_Historical_Market_Data_Pricing.pdf,Exchange price list,Official,2026,n/a,official,PDF read by research agent 2026-12-26,Daily TAQ pricing (not viable for an individual)
S42,Claude Code documentation,Anthropic,https://code.claude.com/docs/en/memory.md ; https://code.claude.com/docs/en/sub-agents.md ; https://code.claude.com/docs/en/skills.md ; https://code.claude.com/docs/en/hooks.md ; https://code.claude.com/docs/en/permissions.md ; https://code.claude.com/docs/en/sandboxing.md ; https://code.claude.com/docs/en/sandbox-environments.md ; https://code.claude.com/docs/en/worktrees.md ; https://code.claude.com/docs/en/mcp.md ; https://code.claude.com/docs/en/security.md ; https://code.claude.com/docs/en/model-config.md ; https://code.claude.com/docs/en/headless.md,Product documentation,Official,Read 2026-12-26 (pages undated),n/a,official,Fetched by research agent 2026-12-26,CLAUDE.md is context not enforcement; subagents have separate context but Bash can write; hooks and sandbox are not security boundaries; aliases change over time; containers or separate users are the strongest isolation
S43,Reddit Help: Developer Platform & Accessing Reddit Data,Reddit,https://support.reddithelp.com/hc/en-us/articles/14945211791892-Developer-Platform-Accessing-Reddit-Data,Platform policy,Official,Not read,n/a,official,NOT VERIFIED (HTTP 403 to automation),None directly; user should read manually
S44,Reddit Data API Terms,Reddit,https://redditinc.com/policies/data-api-terms,Platform terms,Official,Not read,n/a,official,NOT VERIFIED (blocked),None directly; user should read manually
S45,Reddit Public Content Policy,Reddit,https://support.reddithelp.com/hc/en-us/articles/26410290525844-Public-Content-Policy,Platform policy,Official,Not read,n/a,official,NOT VERIFIED (blocked),None directly
S46,Reddit User Agreement,Reddit,https://redditinc.com/policies/user-agreement,Platform terms,Official,Not read,n/a,official,NOT VERIFIED (blocked),None directly
S47,Reddit locks down its public data in new content policy,TechCrunch,https://techcrunch.com/2024/05/09/reddit-locks-down-its-public-data-in-new-content-policy-says-use-now-requires-a-contract/,News,Secondary,2024-05-09,n/a,secondary,Fetched by research agent 2026-12-26,Contract required for commercial use; non-commercial researchers keep access
S48,Reddit API access in 2026: how to get started,Activepieces,https://www.activepieces.com/blog/reddit-api-access-in-2026-how-to-get-started,Developer guide,Secondary,2026-12-10,n/a,secondary,Fetched by research agent 2026-12-26,Approval required with stated use case; 100 requests per minute free; ML-training restriction
S49,Reddit v. Anthropic and Reddit v. Perplexity / SerpApi case summaries,Loeb & Loeb; Bloomberg Law,https://www.loeb.com/en/insights/publications/2026/04/reddit-inc-v-anthropic-pbc ; https://news.bloomberglaw.com/ip-law/reddit-advances-ai-scraping-suit-against-perplexity-serpapi,Legal press,Secondary,2026-04; 2026-07-31,n/a,secondary,Fetched by research agent 2026-12-26,Active litigation over automated collection of Reddit content for AI use
S50,QuantConnect Terms of Service v1.5,QuantConnect,https://www.quantconnect.com/terms/,Platform terms,Official,2026-10-08,n/a,official,Fetched by research agent 2026-12-26,Automated access to the site prohibited; manual reading only
S51,arXiv API Terms of Use,arXiv,https://info.arxiv.org/help/api/tou.html,Platform terms,Official,Undated,n/a,official,Fetched by research agent 2026-12-26,Programmatic access permitted at one request per three seconds
S52,Hacker News API; Y Combinator Terms of Use,Y Combinator,https://github.com/HackerNews/API ; https://www.ycombinator.com/legal/,Platform API and terms,Official,Undated,n/a,official,Fetched by research agent 2026-12-26,Official API is the sanctioned automated route
S53,"Backtesting engine sources: NautilusTrader, vectorbt, Backtrader, backtesting.py, zipline-reloaded, LEAN, bt",Respective projects,https://nautilustrader.io/docs/latest/concepts/backtesting/ ; https://github.com/polakowo/vectorbt ; https://www.backtrader.com/docu/order-creation-execution/order-creation-execution/ ; https://kernc.github.io/backtesting.py/doc/backtesting/backtesting.html ; https://github.com/stefan-jansen/zipline-reloaded ; https://www.quantconnect.com/docs/v2/writing-algorithms/reality-modeling/trade-fills/supported-models/equity-model ; https://pmorissette.github.io/bt/,Project documentation and source,Official,Versions as of 2026-12-26,n/a,official,PyPI / GitHub / docs fetched by research agent 2026-12-26,Release status; licences; intrabar fill conventions
S54,FINRA Regulatory Notice 09-53: Increased margin requirements for leveraged exchange-traded funds,FINRA,https://www.finra.org/rules-guidance/notices/09-53,Regulatory notice,Official,2009-08,n/a,official,From my knowledge; NOT re-fetched today,Leveraged ETF maintenance margin scales with leverage; implies about 1.33x day-trading buying power on a 3x ETF
S55,Google research summary referred to in the user's prompt,Unknown,Not supplied,Unknown,Not verifiable,n/a,n/a,n/a,NOT SUPPLIED,None
````
