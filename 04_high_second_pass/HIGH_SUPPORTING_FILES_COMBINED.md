# HIGH_SUPPORTING_FILES_COMBINED.md

**Companion to `HIGH_SECOND_PASS_AUDIT.md`** (not included here). Compiled 26 Dec 2026 from the six supporting files of the High second pass, verbatim and unedited. Audit and design corrections only: no code, backtests, data downloads, purchases, accounts or broker connections. The Medium package is separate and unchanged (`DECISION_REVIEW_REPORT.md` and `SUPPORTING_FILES_COMBINED.md`).

## Contents

1. HIGH_SOURCE_AND_CODE_VERIFICATION.md
2. HIGH_STRATEGY_SPEC_CORRECTIONS.md
3. HIGH_DATA_AND_LICENCE_REVIEW.csv (raw CSV, 17 rows)
4. HIGH_ARCHITECTURE_AND_VALIDATION_REVISIONS.md
5. HIGH_OPEN_DECISIONS.md
6. HIGH_CHANGELOG.md


---
---

<!-- ===== PART 1 OF 6: HIGH_SOURCE_AND_CODE_VERIFICATION.md ===== -->

# HIGH_SOURCE_AND_CODE_VERIFICATION.md

**High second pass — what was checked, where, and how.** Prepared 26 December 2026.
No code was written for the project, no backtest was run, no market data was downloaded, no account was opened, no authenticated API call was made. The Medium files are unchanged.

## 0. How to read this file

Every item carries one of these labels.

| Label | Meaning |
|---|---|
| **DIRECT** | I read the primary text, the source code or the rendered page myself in this pass |
| **AGENT** | A research sub-agent read the primary document and returned pinpoints; I did not re-read it |
| **RELAYED** | Seen only through a summarising fetch tool or a search-result snippet |
| **AUTHOR** | A claim made by the strategy authors; unaudited |
| **INDEP** | A claim by an unaffiliated third party; unaudited |
| **INFERENCE** | My own derivation from sources that were read |
| **NOT VERIFIED** | Could not be read or confirmed |

Quotations are kept to short code fragments and a few words. Prose from papers, FINRA, Alpaca and Reddit is paraphrased with a pinpoint so it can be checked against the original.

Publication date and data period are given separately wherever both matter.

### Attachments

All nine attachments listed in the prompt were found and opened. The two reference files named with a `Downloads` path were not there; identical filenames are in the project folder and those were read.

| Attachment | Location | Status |
|---|---|---|
| ORB paper `ssrn-4416622.pdf` (version dated 22 Sep 2025, 23 pages) | `untitled folder/` | Text read in the Medium pass; pages 5, 8, 13 rendered and viewed in this pass |
| SPY paper `ssrn-4824172.pdf` (version dated 22 Sep 2025, 43 pages) | `untitled folder/` | Text read in the Medium pass; pages 6, 7, 15 rendered and viewed in this pass; text re-searched |
| Video 1 transcript (ORB), 245 lines | `untitled folder/` | Re-read in full |
| Video 2 transcript (Noise Area on futures), 236 lines | `untitled folder/` | Re-read in full |
| `DECISION_REVIEW_REPORT.md` | project root | Re-read in full |
| `SUPPORTING_FILES_COMBINED.md` | project root | The underlying files were re-read: strategy spec, validation protocol, architecture, open decisions, data matrix in full; source reconciliation and reconciliation plan by search |
| `quant_research_design_review.md` | `untitled folder/` | Read in the Medium pass; not re-read line by line |
| `GOOGLE_RESEARCH_SUMMARY_FOR_AUDIT.md` | project root | Read in full |
| `CHATGPT_AUDIT_OF_MEDIUM_REVIEW.md` | project root | Read in full; treated as hypotheses |

---

## 1. ORB paper — rendered-page checks (DIRECT)

| Item | Page | What the rendered page shows | Consequence |
|---|---|---|---|
| Size formula | p.5 | `Shares = int[min(A×0.01/$R, 4×A/P)]`; P is the open of the second 5-minute candle; `$R = P − StopPrice`; commission $0.0005 per share; no trade on a doji (open = close) | Medium's A1-paper formula is right. The page gives no minimum-distance rule |
| Meaning of "R" in the results | p.8, Figure 3 and footnote 3 | The histogram is titled "History of PnL (in R)" with an average of 0.13. The text says many trades were not full size because of the leverage cap, so the result was a fraction of R; the footnote says losses were usually a fraction of 1R | In the paper's results, **R is the 1% risk budget**, not the per-share stop distance. A stopped trade loses less than 1R whenever the 4× cap binds. See §1.1 |
| Table 2 | p.13 | ORB TQQQ: 1,484% total, 48% yearly, 39% volatility, Sharpe 1.19, MDD 28%. ORB QQQ: 676%, 33%, 29%, 1.13, 22%. Buy and hold TQQQ 438% / QQQ 169% | Confirms Medium's targets |
| ATR headline | p.13 | 9,350% and "$6,400,000" from $25,000 appear in the same paragraph | 9,350% of $25,000 is about $2.36M. Medium's finding stands |
| Small inconsistency not in Medium | p.6–8 vs p.13 | $25,000 → $192,806 is +671%; Table 2 prints 676% | Five points. Name which figure is the target (I suggest the dollar figure) |

### 1.1 The R-unit finding and the power calculation

- **INFERENCE, from DIRECT sources.** Under the p.8 convention, a day's PnL in R equals that day's portfolio return divided by 1%. The authors' 2026 notebook defines it exactly that way (cell 12, `pnl_R` = change in AUM ÷ (risk × prior AUM)); that notebook is later code, not the paper's.
- Cross-checks using only paper figures:
  - 0.13R a day × 252 ≈ 32.8% a year arithmetic. After the volatility drag this compounds to about 33%, which is Table 2's yearly return, and $192,806 over 7.12 years is 33.2% a year.
  - Table 2 volatility of 29% a year is 1.83% a day, so the daily standard deviation is about **1.83R**. Medium's back-solved 1.84R is the same number reached by a longer route.
  - My count of NYSE sessions from 4 Jan 2016 to 17 Feb 2023 is **1,795**, equal to the paper's 1,795 trades. So the strategy traded every session and "per trade" equals "per day" in this sample.
- **What this does to the ChatGPT criticism (item B).** The criticism that R-multiples and portfolio Sharpe are different units is correct in general. In this paper they are the same unit by the authors' own definition, so the mapping holds arithmetically. Medium did not say so, and its spec file uses R for the per-share stop distance, which is a different quantity. That conflation is the real defect.
- **What still cannot be derived.** The distribution of trade outcomes in stop-distance units; skew and tail weight; serial dependence. The figures below assume independent, roughly normal daily results, which is wrong for a 24%-win-rate payoff. The 0.13R is gross of slippage and in-sample.

Scenario table, `n = ((1.645 + 0.842) × s / δ)²`, one-sided 5%, 80% power:

| s (daily sd, in R) | δ = 0.13R | δ = 0.08R | δ = 0.05R |
|---|---|---|---|
| 1.80 | 1,185 | 3,130 | 8,013 |
| **1.83 (Table 2)** | **1,225** | 3,235 | 8,282 |
| 1.86 | 1,266 | 3,342 | 8,556 |

Rounding of the published inputs (0.125–0.135R, 28.5–29.5% volatility) moves the first column between about 1,100 and 1,370 trades, 4.4 to 5.4 years. For TQQQ (0.18R, 39% volatility, sd ≈ 2.46R) the same formula gives about 1,150. These are **illustrations under stated assumptions**, to be replaced by bootstrap or simulation power on real daily returns once they exist.

---

## 2. SPY paper — rendered-page checks (DIRECT)

| Item | Page | What the rendered page shows | Consequence |
|---|---|---|---|
| Move from open | p.6 | Absolute-value bars around `Close/Open − 1`; `i = [1, 14]` | Confirms Medium and the ChatGPT audit: not signed |
| Average move | p.6 | `(1/14) × Σ` over `i = 1…14` | Strict 14 prior days in the paper |
| Bands | p.7 | `max(Open, Close[t−1, 16:00]) × (1 + σ)` and `min(…) × (1 − σ)` | No dividend term in the paper |
| Size | p.15 | Floor brackets around `AUM[t−1] × min(4, σtarget/σSPY) / Open[t, 9:30]` | **Paper floors; both code versions round** (§3). Not in Medium |
| Daily volatility | p.15 | `1/13` times the sum over `i = 1…14` of squared deviations of `ret[t−i]` | 14 returns ending at t−1 in the paper |
| Table 3 | p.15 | 178% / 0.61; 380% / 1.24; 1,985% / 19.6% / 14.3% / 1.33 / MDD 25%; hit ratios 54%, 43%, 43% | Confirms Medium's targets |
| Stop timing | p.9 and p.13 | p.9 says stops are checked only at half-hours; p.13 says the position closes as soon as price crosses | Text re-searched, not re-rendered. Medium's finding stands |
| Costs | p.10, p.24–25 | $0.0035 commission and $0.001 slippage; slippage measured against the minute's open | Text re-searched |
| Early closes | whole text | No mention of half-days or early closes in the extracted text | Text search only. The paper is silent |

---

## 3. SPY author code — read end to end

### 3.1 Python notebook (Polygon) — DIRECT

- **Article:** <https://concretumgroup.com/python-backtesting-beat-the-market-an-effective-intraday-momentum-strategy-for-the-sp500-etf-spy/>, published 23 May 2024, modified 29 Oct 2024.
- **Notebook:** Colab ID `1sYvAU_c9gLpc7hXtbrn2TBFIAVg9KulQ`, raw `.ipynb` retrieved from the public link and read cell by cell (13 cells; SHA-256 `dacc1cda…c8ec8c`). Static reading only; nothing was executed.
- **Data period in the notebook:** from 9 May 2022 (cell 5), about two years. It is a demonstration on a short window, not the paper's 2007–2024 run.

| # | Point to verify | Where | What the code does | Versus the paper |
|---|---|---|---|---|
| 1 | Raw or adjusted bars | cell 3 L18 | Request uses `adjusted=false` | Paper silent |
| 2 | Session filter | cell 3 L64 | Keeps bars stamped 09:30 to 15:59 ET. No calendar, no early-close handling | Paper silent. On a half-day any bars a vendor reports after 13:00 stay in |
| 3 | Move from open | cell 7 L41–42 | First available bar's open; `(close / open_price - 1).abs()` | Matches p.6 |
| 4 | VWAP | cell 7 L30–38 | `(high + low + close) / 3`, volume-weighted, cumulative from the first kept bar | Matches the paper's description |
| 5 | Daily return | cell 7 L45 | Last kept bar's close over the previous day's last kept close; unadjusted, so ex-dividend days carry the dividend drop | Paper silent |
| 6 | **Daily volatility slice** | cell 7 L49 | `spy_ret.iloc[d - 15:d - 1].std(skipna=False)` under `if d > 14` | **14 returns ending at t−2, not t−1.** Sample standard deviation (1/13) agrees with p.15; the end point does not |
| 7 | First valid volatility | same | At d = 15 the slice includes the undefined first return, so the result is NaN; first valid value at d = 16 | — |
| 8 | Minute index | cell 7 L52–53 | `min_from_open` = minutes since midnight − 570 + 1, so the 09:30 bar is 1, 09:59 is 30, 15:59 is 390 | — |
| 9 | **Average move** | cell 7 L59–60 | Per minute-of-day group: `rolling(window=14, min_periods=13).mean()` then `.shift(1)` | 14 prior days once available; **first tradable day uses 13**. Because the group contains only rows that exist, a day missing that minute is skipped and an older day takes its place without any flag |
| 10 | Dividend | cell 7 L63–65, cell 9 L43 | Dividend joined on the ex-dividend date; prior close reduced by the cash amount | Not in the paper's formula (p.7) |
| 11 | Parameters | cell 9 L3–10 | AUM 100,000; commission 0.0035; minimum 0.35 per order; band multiplier 1; `trade_freq = 30`; volatility target 0.02; leverage cap 4 | Paper: same commission, cap and target; the $0.35 minimum is not in the paper |
| 12 | Bands | cell 9 L51–52 | `max(open, adjusted prev close) × (1 + σ)`; mirror for the lower band | Matches p.7 apart from the dividend |
| 13 | **Entry rule** | cell 9 L56–57 | Long only if close is above the upper band **and** above VWAP; short only if below both. Strict inequalities | Paper text enters on the band alone. Code and text differ |
| 14 | **Share rounding** | cell 9 L65–70 | `round(...)` in every branch | Paper prints a floor (p.15) |
| 15 | **Undefined volatility** | cell 9 L63–65 | If volatility is NaN, size is AUM × 4 ÷ open | Paper silent. Days 14 and 15 of any run trade at 4× |
| 16 | Decision times | cell 9 L73 | Rows where `min_from_open % 30 == 0`: bars stamped 09:59, 10:29 … 15:29, 15:59 | Closes at 10:00, 10:30 … 15:30. The 15:59 signal has no effect (item 17) |
| 17 | Fill timing | cell 9 L74–94 | Signal forward-filled, then `.shift(1)`; P&L is exposure × one-minute close-to-close change | The position earns from the decision bar's close onward: **fill at the same close that triggered the decision** |
| 18 | Stops | same | Exposure only changes at decision rows | Sampled stops, as p.9; the p.13 "as soon as" wording is not implemented |
| 19 | Trade count and commission | cell 9 L90, L95 | Sum of absolute exposure changes (a reversal counts as two); each costs the greater of 0.35 and 0.0035 × shares | — |
| 20 | **Slippage** | cell 9 L94–96 | **No slippage term anywhere** | Paper states $0.001 per share (p.10) |
| 21 | Sharpe | cell 11 L54–55 | Mean ÷ sample standard deviation × √252; no risk-free rate | — |

### 3.2 MATLAB code — DIRECT (page text)

- **Article:** <https://concretumgroup.com/backtesting-riding-intraday-trends-in-us-markets-using-matlab/>, published 13 May 2024, modified 1 Jun 2024. The code is printed in the page; no separate file was downloaded.

| Point | MATLAB | Python | Paper |
|---|---|---|---|
| Daily volatility window | `std(spy_return(d-15:d-1))` under `d > 15`: **15 returns ending at t−1** (inclusive indexing), divisor 14 | 14 returns ending at **t−2** | 14 returns ending at t−1, divisor 13 |
| Page prose | Describes a 14-day window that starts on the 16th day | — | — |
| Average move | Moving mean over 14 with the first 13 blanked, then lagged one day | Same effect: first tradable day uses 13 observations | Strict 14 |
| Undefined volatility | `min(target/vol, 4)` ignores NaN, so 4× | Explicit 4× branch | Silent |
| Share rounding | `round(…, 0)` | `round(…)` | Floor |
| Entry | Band and VWAP together | Same | Band only in the text |
| Fill | Exposure lagged one minute; comment says the signal at the end of minute t trades t+1; P&L is close-to-close | Same | Same idealisation |
| Slippage | None | None | $0.001 |
| Dividend-adjusted prior close | Yes | Yes | No |

**Reading of the three-way disagreement (INFERENCE).** The Python port appears to have copied MATLAB's `d-15:d-1` literally. MATLAB slices are inclusive and Python slices exclude the end, so the port lost one observation and shifted the window back a day. None of the three agree with each other. The paper's formula is the only one that is both stated and internally consistent.

### 3.3 Third implementation (Alpaca data, with an extra overnight-gap trade) — DIRECT (page text only)

- **Article:** <https://concretumgroup.com/backtesting-7-years-of-free-data-beat-the-market-an-effective-intraday-momentum-strategy-for-the-sp500-etf-spy/>, published 5 Jun 2024, modified 29 Oct 2024. Code printed in the page was read; the linked notebook file was not located.
- Same `d - 15:d-1` slice, same rolling mean, same VWAP-gated entry, same `round`, no slippage. Requests use `feed: sip`, `adjustment: raw`.
- It adds a "night gap reversal" trade at the open. That is a different strategy and is outside B0–B2.

### 3.4 What is still not available

- No public code for B0 (opposite-band stop) was found. NOT VERIFIED that none exists.
- The paper's own MATLAB run on IQFeed data, and the "slightly modified version" the authors say they trade, are not public (AUTHOR, SPY paper pp.30, 34 as cited by Medium).

---

## 4. ORB author code — both notebooks read

Neither is the paper's code. The 2026 notebook says so itself. Both are TQQQ only.

- **2026 Alpaca notebook:** article <https://concretumgroup.com/orb-strategy-backtest-in-python-using-alpaca-10-years-of-free-data/>, published 23 Apr 2026, modified 11 May 2026; Colab ID `1OpAfxEMCTG_ZxmFL3nqr0u5hF_ZaSp3Q`; 23 cells; data 1 Jan 2016 to 20 Apr 2026. DIRECT.
- **2025 Polygon notebook:** article <https://concretumgroup.com/backtesting-the-opening-range-breakout-orb-strategy-using-polygon-io/>, published 11 Mar 2025; Colab ID `1y21S7jr43BlCOGztVAeS2qoDgtXTI4CJ`; 7 cells; data from 2016 to February 2025 per the article. DIRECT.

| Point | Paper (QQQ and TQQQ) | Polygon notebook, Mar 2025 | Alpaca notebook, Apr 2026 |
|---|---|---|---|
| Direction | Sign of first 5-minute close minus open | Same (cell 4 L261) | Same |
| Entry | Open of the 09:35 bar | Same (L262) | Same |
| Stop distance | Entry to first-candle low or high | `abs(min low / entry − 1)` (L266–268) | Same (cell 12 L49–51) |
| **Entry already beyond the stop** | Not addressed | The `abs()` makes the distance positive, so the stop is **mirrored to the other side of the entry**. Only an exactly zero distance gives zero shares (L277) | Same |
| Minimum stop distance | None stated | None | None |
| Size | `int[min(...)]` | `math.floor(min(...))` (L280) | Same |
| **Target default** | 10R | **No target** (`target_R = inf`, cell 6 L5) | 10R for the H/L stop; a markdown cell says "no profit target", which contradicts the code |
| **Target test** | Not stated | **Strictly through**: high `>` target, low `<` target (L294, L315) | **Touch**: `>=` and `<=` (cell 12 L77, L99) |
| Stop test | Not stated | Touch: `<=` and `>=` (L293, L314) | Same |
| Scan starts | Not stated | Entry bar included (L288) | Same |
| Same bar hits both | Not stated | Earlier bar index wins; a tie goes to the stop (L299–302) | Same |
| Gap through the stop | Not stated | Fill at the worse of stop and bar open | Same |
| Gap through the target | Not stated | Fill at the better of target and bar open | Same |
| End of day | "Market closure" | Last bar's close | Same; bars after an early close are removed first using `exchange_calendars` (cell 9) |
| Early-close handling | Not stated | **None**: keeps 09:30–15:59 on every day (L101) | Present |
| Commission | $0.0005 | 0.0005 (cell 6 L6) | 0.0005 |
| Slippage | None, stated | None | None |
| R per day | Risk-budget units (§1.1) | Change in AUM ÷ (risk × prior AUM) (L334) | Same |
| First day | Trades from the first session (1,795 trades = 1,795 sessions) | Loop starts at the second day (L245) | Same |
| ATR | "14-day ATR", not defined | Simple mean of true range, `min_periods=1`, lagged one day, on adjusted daily bars, rescaled to raw prices (L72–87, L259–260) | ATR as a percentage of the daily open, lagged; stop multiplier default 0.05 in the settings and 0.075 in the function signature |
| Sharpe | Not defined | Population standard deviation, no risk-free rate (L205–206) | Same |

**Consequences.**
1. The authors' own two notebooks disagree on the target rule. The paper cannot be read as settling touch versus trade-through.
2. The mirrored-stop behaviour is a notebook artefact. It is not "the stop at the low of the first candle". The paper baseline must not inherit it silently.
3. Neither notebook rejects small stop distances. Medium's `R_min` has no source.
4. The Polygon notebook's missing early-close handling plus the data-quality article's Christmas Eve chart (§5) means its published curve includes post-close bars on half-days.

### 4.1 Later author update — DIRECT

- <https://concretumgroup.substack.com/p/opening-range-breakout-on-tqqq-the>, published 29 Nov 2026; data to 24 Nov 2026.
- Confirms what Medium relayed: commission now $0.0035 per share each way; slippage not modelled; H/L version −11% (Alpaca) and −19% (Massive) over 25 Nov 2025–24 Nov 2026; full common period Sharpe 0.71–0.74 and worst drawdown about −40%.
- Added detail Medium did not have:
  - The common period for the two vendors starts **21 Dec 2016**, 2,495 sessions, with the notebook's Massive history set to 10 years. So the authors' own ten-year comparison does **not** include most of 2016.
  - Over that period Alpaca ends 1.11× Massive with the H/L stop and 1.38× with the ATR stop. One day (9 Feb 2023, a single extra high print on one vendor) is said to explain 58% of the ATR gap.
  - On 15 Jul 2026 a two-cent difference in the first bar's open flipped the direction between vendors.
  - Cleaning removed 2,211 post-close half-day bars on Alpaca and 20 on Massive, and rebuilt 4 and 42 "phantom" highs or lows. The cleaning tool is the authors' own.
  - TQQQ split in November 2025 is mentioned; the ATR variant there uses 5% of ATR.
  - The authors suggest futures for live trading on execution grounds. That is a different instrument (out of baseline).

---

## 5. Data-quality article — text and charts (DIRECT)

- <https://concretumgroup.com/backtesting-data-quality-can-your-data-provider-be-trusted/>, published 12 Apr 2026, modified 24 Apr 2026. Period: "last 10 years" (charts run from about spring 2016 to spring 2026), $25,000 start, TQQQ.
- All seven distinct chart images on the page were downloaded and viewed. Two files (`image-11.png`, `image-12.png`) are byte-identical.

| Chart | Title and axes | Legend values | Approximate end values |
|---|---|---|---|
| A | "5m-ORB, TQQQ, Stop H/L, Target 10R"; y = account value, log scale $12,500 to $800,000; x = 2016–2026 | CAGR: Polygon 36.8%, Alpaca 35.4%, IQFeed 37.9%, **IBKR 17.8%** | About $570k, $520k, $620k and **$130k** (computed from the CAGRs over ten years; read off the chart they agree) |
| B | "Stop 7.5% ATR, No Target"; log scale to $25.6M | Polygon 79.7%, Alpaca 81.7%, **IQFeed 90.3%**, IBKR 80.4% | About $8–9M for three vendors, about $14–15M for IQFeed |
| C | H/L 10R, IBKR "downloaded 2023" versus "downloaded 2026", 2016–Feb 2023 | No CAGR shown | 2023 download ends near $380–400k (matching the paper's TQQQ result); 2026 re-download ends near $68k |
| D | H/L 10R, spring 2023 to spring 2026, five vendors | Polygon 34.7%, Alpaca 34.3%, IQFeed 34.1%, IBKR 32.6%, **Databento 42.4%** | About $58–61k for four; about $72k for Databento |
| E | 7.5% ATR, same window, five vendors | Polygon 60.4%, Alpaca 59.8%, IQFeed 47.8%, IBKR 64.6%, Databento 75.7% | About $85k to $130k |
| F | "Alpaca vs IBKR, December 24, 2018 (early close at 13:00 ET)"; y = close in dollars, x = time | IBKR 210 bars, last 12:59; Alpaca 340 bars, last 15:57 | — |
| G | The paper's Figure 5, reproduced | — | — |

**Findings not in Medium.**
1. **The article's text and its chart disagree.** The text gives an H/L range of $226k to $726k. Chart A's legend implies about $130k to $620k. Neither figure should be quoted as "the" vendor spread. The article was modified twelve days after publication; I cannot tell which is current.
2. **The H/L spread is mostly one vendor.** Polygon, Alpaca and IQFeed sit within 35.4–37.9% a year. The outlier is the 2026 IBKR re-download with stale bars. Medium's "threefold vendor spread" overstates the disagreement among the three feeds a retail user would actually choose between.
3. **Under the ATR stop the outlier changes** (IQFeed over ten years; Databento and IQFeed over three). Vendor ranking is not stable across stop rules.
4. **Three different ATR fractions appear in the authors' material**: 5% in the paper and the November 2026 update, 7.5% in this article and as a function default, 5% as the notebook setting.
5. The article states that full reproducibility details will be published separately. The cleaning rules are therefore not yet auditable (AUTHOR claim; I found no such publication, NOT VERIFIED that none exists).
6. The article's conclusion that independent sources confirm the paper rests on chart C's 2023 download, which is the authors' own file.

---

## 6. Transcripts — line references and what cannot be reconstructed

Neither transcript has timestamps. No timecode is cited anywhere in this package.

| Transcript | Gap | Lines | What is missing |
|---|---|---|---|
| Video 1 (ORB) | Sentence cut off | 64–66 | The TQQQ dollar result from 2018 to the end of the paper's sample |
| Video 2 (futures) | Sentence cut off | 211–213 | The summary result "with one micro" and the start of the drawdown description |

Checked claims (all ANECDOTE; presenter's own tests, not reproducible from the transcript):

| Claim | Lines | Note |
|---|---|---|
| Data from May 2018, Nasdaq exchange data only, about 2,000 trades | V1 54–58 | Single venue, different period: not a replication of the paper |
| Win rate 24% versus 24%, Sharpe 1.17 versus 1.12 | V1 59–62 | — |
| Coin-flip direction test, 200 runs | V1 79–90 | — |
| 5% ATR variant: $6.6M at zero slippage; 0.5¢ → $1.1M; 1¢ → $268k; 1.5¢ → $88k; 2¢ → −26% with a 96% drawdown; 3¢ → −95% | V1 93–134 | — |
| Largest order about three times the Nasdaq-venue volume in that minute | V1 114–121 | Refers to the compounded ATR variant, not the baseline |
| Independent rebuild anchoring the stop to the planned price: $43k at 2¢, 90% drawdown | V1 150–156 | — |
| QQQ, 10% ATR stop, 2¢ slippage: $105k; 85% of trades sized by the 4× cap; 2023 −9%, 2026 flat | V1 181–210 | A different variant from A1 |
| Futures test 2020 to Oct 2026; S&P "pretty much dead"; Nasdaq 1,564 trades, t ≈ 2.6 | V2 22–28, 67–80 | Different instrument from B0–B2 |
| Ten best days removed: about $19.4k → $7.3k; 2025 was essentially April | V2 91–96, 182–189 | — |
| 549 trades since May 2024 called too short to prove anything | V2 206–210 | The presenter's own view on sample size |

Medium's line references were re-checked against the files and are accurate.

---

## 7. FINRA margin sources

| Source | Date | How checked | What it establishes |
|---|---|---|---|
| Regulatory Notice 26-10, <https://www.finra.org/rules-guidance/notices/26-10> | Published 20 Apr 2026; effective 4 Jun 2026; phase-in ends 20 Oct 2027 | DIRECT | New intraday margin standards replace the day-trading margin provisions entirely, including the pattern-day-trader designation and the $25,000 minimum. Regular maintenance margin is unchanged and is supplemented |
| Attachment A (rule text), <https://www.finra.org/sites/default/files/2026-04/Regulatory-Notice-26-10-Attachment-A.pdf> | 20 Apr 2026 | DIRECT, 15 pages | Intraday margin level (IML) is the cash that could be withdrawn while still meeting maintenance margin under the rest of Rule 4210. A deficit is at least the largest negative IML after any IML-reducing trade that day. Deficits must be met promptly; outstanding up to 15 business days; a 90-day restriction follows a practice of non-payment; de minimis carve-out at the lesser of 5% of equity or $1,000; good-faith and portfolio-margin accounts excluded; real-time monitoring optional; house margin retained; old "multiplied by four" buying-power text deleted |
| Rule 4210 as currently published, <https://www.finra.org/rules-guidance/rulebooks/finra-rules/4210> | Shows "Amended by SR-FINRA-2025-017 eff. June 4, 2026" | DIRECT for the amended paragraphs | The amended text is in force. Paragraph (f)(8)(A) (FINRA may prescribe higher margin) is unchanged. The rule text itself does not mention leveraged ETFs |
| SEC approval order, Release 34-105226, 91 FR 20731, <https://www.finra.org/sites/default/files/2026-04/SR-FINRA-2025-017-91-FR-20731.pdf> | 14 Apr 2026 (published 17 Apr 2026) | AGENT (Federal Register copy read in full; the sec.gov copy refused automated access) | Firms may keep applying the old requirements during the phase-in, including account by account, or move earlier; firms may always set higher house requirements |
| Regulatory Notice 26-11, <https://www.finra.org/rules-guidance/notices/26-11> | 19 May 2026 | AGENT | Interpretive guidance; the old day-trading buying-power interpretation is deleted |
| Rule 4210 interpretations, <https://www.finra.org/rules-guidance/guidance/interps-4210> | Dated 26 Oct 2026 | AGENT (relevant sections) | Interpretation 4210(c)/13 keeps the leveraged-product requirement: 3× long 75%, 3× short 90%; longs capped at 100%, shorts not capped. A worked example confirms IML = equity − maintenance requirement |
| Regulatory Notice 09-53, <https://www.finra.org/rules-guidance/notices/09-53> | Published 31 Aug 2009; effective 1 Dec 2009 | DIRECT | Maintenance margin for leveraged ETFs scales with leverage: 25% × leverage long, 30% × leverage short. Its day-trading example multiplies excess by 1.333 for a 3× fund. That example belongs to the repealed regime |
| Broker pages (Schwab, E*TRADE, Interactive Brokers; Fidelity relayed) | Mid to late 2026 | AGENT; Fidelity RELAYED | Schwab and E*TRADE describe having moved to the new regime in June–July 2026; Interactive Brokers describes some accounts still on the old one. No broker's house rate for TQQQ was found |

**INFERENCE (mine and the agent's, reached independently): the arithmetic under the new rule.**
For an account holding only cash E that opens a position of value N with maintenance rate m, IML after the trade is `E − m × N`. No deficit arises while `N ≤ E / m`.

| Position | m | Largest deficit-free position |
|---|---|---|
| Long QQQ or SPY | 25% | 4.00 × E |
| **Short QQQ or SPY** | 30% | **3.33 × E** |
| Long TQQQ | 75% | **1.33 × E** |
| **Short TQQQ** | 90% | **1.11 × E** |

What this is and is not:
- It is a rule-minimum threshold, not a universal cap. A firm may block the trade in real time or let it through and issue a deficit call.
- It depends on reading the leveraged-product requirement as part of "maintenance margin required by Rule 4210". The interpretation page supports that; no FINRA document gives a post-2026 worked example for a leveraged ETF.
- A given broker may still be on the old regime until 20 Oct 2027. House requirements can only be stricter.
- Regulation T was not read. Short-sale details under $5 a share and borrow availability were not checked.
- The short-side rows are **new in this pass**. The strategies short on roughly half of all days.

---

## 8. Claude Code documentation — AGENT, with exact wording returned

Pages fetched as raw markdown from `code.claude.com/docs/en/` on 26 Dec 2026: memory, sub-agents, skills, hooks, permissions, sandboxing, sandbox-environments, data-usage, mcp, model-config, headless, worktrees, settings.

Medium statements that hold: CLAUDE.md is context and not enforcement; subagents have their own context and return a summary; a subagent can still change files through Bash; deny rules win and apply in bypass mode; file-tool deny rules do not cover a script that opens files itself; the Bash sandbox is described as not a security boundary; file tools, hooks and local MCP servers run outside it; aliases move over time; `--bare` skips hooks, skills, MCP and CLAUDE.md.

Corrections needed to `ARCHITECTURE_PROPOSAL.md` §2 (details in `HIGH_ARCHITECTURE_AND_VALIDATION_REVISIONS.md`):

| # | Medium said | Docs say |
|---|---|---|
| 1 | A separate OS user is "the strongest option the docs describe" | The docs describe a dedicated virtual machine as the strongest separation, and containers. A separate OS user is **not** presented as an isolation option. It is my proposal |
| 2 | Hooks: docs advise using permissions "rather than a hook" | That sentence is about one best-effort Bash sub-command filter. Elsewhere the docs recommend a PreToolUse hook to block an action regardless of what the model decides, and say it holds in every permission mode |
| 3 | Sandbox as partial control | Add: environment variables, the macOS Keychain and credentials stored elsewhere are **not** covered by the sandbox by default; a separate credentials setting exists |
| 4 | Path-scoped subagent restriction "not verified" | No such frontmatter field exists; a subagent inherits the parent's permission rules |
| 5 | Removing Bash from the auditor | Possible with a disallowed-tools entry. A narrow Bash allow-list is described as fragile |
| 6 | Quoted transmission sentence | The full sentence adds "or your configured provider with or without a sandbox" |
| 7 | Not mentioned | Consumer plans may be used for training when the setting is on; retention differs by setting; local transcripts are stored in plain text for 30 days |
| 8 | Not mentioned | Without `--bare`, a headless run still loads project hooks and MCP servers |
| 9 | `chmod`-style protection implied | The shell can still change protected paths; the docs offer no tamper-evident log, signed commit or immutable store |
| 10 | Not mentioned | Managed settings sit above all others and can disable bypass mode |

No statement was found that a higher effort setting improves factual accuracy.

---

## 9. Reddit and the Google summary

### 9.1 What could be read

| Item | Result | Label |
|---|---|---|
| All seven Reddit threads cited in the Google summary | Fetch refused; not found by title or ID search | NOT VERIFIED |
| Reddit's live policy pages (User Agreement, Data API Terms, Developer Terms, Public Content Policy, Responsible Builder Policy, researcher programme, robots.txt) | Refused or HTTP 403 | NOT VERIFIED |
| Reddit User Agreement as reproduced in Reddit's own filing with the New York Attorney General, <https://ag.ny.gov/sites/default/files/social-media-policy-report/2026-q1q2-reddit-inc-policy-1.pdf> | Read. Version headed effective 1 Jul 2026 | AGENT. A regulator-hosted copy of a Reddit-authored document; the live page may have changed since October 2026 |
| No mirrors, caches, archives or `.json` endpoints were used | — | — |

What that one text says (paraphrase, AGENT): a personal, revocable licence to use the service (§3); no accessing, searching or collecting data by any means, automated or otherwise, except as the terms or a separate agreement allow, and scraping without prior written consent is prohibited (§7); API use requires the separate Developer Terms (§16), which were not read. It does not address pasting content into an AI tool.

Secondary reporting (RELAYED; TechCrunch 30 Sep 2026, Decrypt 1 Oct 2026, PPC Land 4 Oct 2026, Reddit Watch 20 Oct 2026): approval-only API access since about November 2025; a September 2026 announcement that public API access will be wound down in 2027; a researcher programme limited to university affiliates. All trace to Reddit posts that could not be read.

### 9.2 Google summary — claim by claim

| Claim in the summary | Finding | Label |
|---|---|---|
| "133 hypotheses, 68 backtested variants, 11 paper-traded strategies, 0 live promotions" | The thread could not be opened. The only support is the URL slug, which contains "quant_research_lab_133". Author, date, definitions and context are unknown | NOT VERIFIED. Treat as an unverified anecdote with no weight |
| "50–60+ trades can be a basic sanity check", attributed to a discussion | Thread not readable; attribution unverified. On the merits it is far too small here (§1.1: 60 trades can detect only about 0.59R at 80% power) | NOT VERIFIED; rejected on the merits |
| LinkedIn reference on choosing a Claude model | An official Claude post exists; a general model-choice guide with nothing on trading | RELAYED. Supports nothing specific to this project |
| Facebook "fb-answers" reference | Page returned no content. A secondary source describes that directory as machine-generated topic pages | NOT VERIFIED; not a primary source; discard |
| claude.com financial-industry guide (Japanese and English) | Exists. Vendor marketing that says finance firms use Claude Code to write and audit quantitative code. No model advice | RELAYED. Not independent evidence |
| "Keep Claude out of the execution loop", deterministic runner, append-only logs, look-ahead audits | Sound, and adopted by Medium on independent grounds | Recommendation; no Reddit support needed |
| "Freeze datasets locally" | Conflicts with vendor deletion terms (Alpaca 5 business days, Massive 30 days after the licence ends) | See `HIGH_DATA_AND_LICENCE_REVIEW.csv` |
| "CPCV splits" | Not applicable to fixed rules with nothing fitted | Medium's rejection stands |
| "Regime stress tests including 2008" | Not possible without pre-2016 SPY data | Open decision |
| "Forward paper-trade", "broker APIs or bridges" | Out of scope for this phase | — |
| "Use Claude Code or MCP to scaffold data loaders" | An MCP route to market data is specifically named in Alpaca's market-data agreement §9(i) and its definition of a machine context interface | DIRECT (agreement text) |

---

## 10. Vendor agreements read directly

### 10.1 Alpaca Master Market Data Services User Agreement — DIRECT

<https://files.alpaca.markets/disclosures/library/Alpaca+-+Market+Data+-+Master+Services+Agreement.pdf>, "Last Updated: Oct 19, 2026", 15 pages.

| Clause | Paraphrase | Why it matters |
|---|---|---|
| Preamble | Binds anyone who registers a Market Data Account, accepts the agreement, or accesses or uses the services | — |
| §2(a) | Market-data services only; no brokerage account is needed | — |
| **§2(b)** | If you also hold a brokerage account, market data provided through or in connection with it, including under a "Basic" or "Pro" plan, **remains governed by the brokerage agreements** until Alpaca notifies you otherwise | Which agreement applies depends on how the key was obtained. Medium left this open; the text now shows it is a real fork |
| §1 "Non-Display Use" | Any processing by a machine other than to show a person a display, expressly including automated trading, analytics and use by any AI tool | A backtest script is non-display use |
| §6(b), §8(a) | Licence is limited to the uses in your use declaration; you certify status and intended uses, including non-display use; individuals get personal non-commercial use only | A declaration is part of the licence, not a formality |
| §1 "Market Data" and "Customer Output" | Market data includes anything derived from it that can identify, recalculate or substitute for it. Customer output is your analysis that contains no market data and cannot be used to recover it | **A trade list with entry and exit prices and times is very likely market data, not customer output** (INFERENCE). Aggregate statistics are more likely customer output |
| §9(i) | No making market data available through a machine context interface or to an AI tool that may retain, train on or use it for its own purposes, and no using it to train, fine-tune, evaluate or distil an AI tool, unless product terms or an order form permit | The clause Medium identified. Read in full |
| §9(h) | No extraction other than by the documented access methods; no bypassing rate limits | — |
| §20(d) | On termination, delete all affected market data within 5 business days except customer output | No "download once, keep for ever" |
| §3(c) | Third-party and product terms take precedence over the master agreement | Exchange terms may be stricter |

### 10.2 "Alpaca Terms and Conditions" (brokerage side) — DIRECT

Four-page PDF saved in the Medium run; no date in the text. It describes the "Basic" (free) and "Pro" data plans chosen at onboarding; limits use to personal and non-commercial purposes; and forbids copying, uploading, transmitting or distributing content to another computer or medium for publication, distribution or commercial use without written consent. **It contains no AI-specific clause.** The Alpaca Customer Agreement was not read. Whether a paper-trading-only login counts as a brokerage account is NOT VERIFIED.

### 10.3 Other vendor terms — AGENT, key clauses spot-checked by me on the saved page text

| Vendor | Finding | Source and date |
|---|---|---|
| Massive | Plan history is a **rolling window** counted back from the moment of the request; Developer is 10 years, so about 26 Dec 2016 on the review date. Archive starts 10 Sep 2003. Terms allow a tool that processes data only on your behalf, bar model training, and require deletion within 30 days when the licence ends | <https://massive.com/knowledge-base/article/how-much-historical-stock-data-does-massive-have> (undated); Market Data Terms, last updated 3 Nov 2026 |
| Databento `EQUS.SIP` | Data before 1 Jun 2026 came from third-party packet captures with known gaps (confirmed). Catalogue lists the dataset as **available from 30 Jun 2025**, so it cannot serve any part of either paper's sample | <https://databento.com/docs/datasets/equs-sip> (undated); catalogue read in a browser by the agent |
| Kibot | Licence allows processing by AI tools and assistants acting only for the licensee, and says delivered data may be kept permanently. Data source and whether bars are consolidated-tape are not stated | <https://www.kibot.com/license.html> (undated, © 2026) |
| FirstRate Data | Perpetual licence; derivative works and AI use permitted; no raw redistribution | <https://firstratedata.com/about/license> (undated) |
| Alpaca MCP server | Alpaca publishes its own MCP server exposing market-data tools to AI clients including Claude Code, usable with a free paper account. Its pages do not mention the market-data agreement's AI clause | <https://docs.alpaca.markets/us/docs/trading-api-mcp> (updated December 2026). AGENT only |

Full rows are in `HIGH_DATA_AND_LICENCE_REVIEW.csv`.

---

## 11. Other facts checked

| Fact | Finding | Label |
|---|---|---|
| TQQQ split history | Eight forward splits since inception on 9 Feb 2010; five fall inside or after the ORB sample: 2-for-1 on 12 Jan 2017, 3-for-1 on 24 May 2018, 2-for-1 on 21 Jan 2021, 2-for-1 on 13 Jan 2022, and 2-for-1 effective 20 Nov 2025 (ProShares release dated 4 Nov 2025; SEC 8-K exhibit) | RELAYED (search results quoting ProShares, the SEC filing and data sites). Confirm from the ProShares page before any corporate-action table is frozen |
| 26 Dec 2026 is a Saturday; the next US session is Monday 28 Dec 2026 | Computed | INFERENCE |
| Massive Developer "10 years" is a rolling window | Authors' November 2026 notebook settings and the 21 Dec 2016 start are consistent with it | INFERENCE from an AUTHOR source; vendor page status in the CSV |

---

## 12. Still not verified

1. Every Reddit thread in the Google summary, and Reddit's live developer, data-API and public-content terms.
2. Which Alpaca agreement governs a given free-plan key; the first date of Alpaca's free SIP history (would need an authenticated request, which was not made).
3. Any broker's actual intraday treatment of TQQQ or of short positions under the new FINRA rule.
4. Regulation T; the sec.gov copy of the approval order.
5. The paper's original code and data for either strategy; any public B0 code.
6. The reproducibility details the authors promised for their data-cleaning rules.
7. What changed in the September 2025 revisions of both papers.
8. Upload dates and timecodes of the two videos.
9. Independent replications cited by Medium (MQL5 blog, two GitHub repositories) were not re-read in this pass and remain RELAYED.


---
---

<!-- ===== PART 2 OF 6: HIGH_STRATEGY_SPEC_CORRECTIONS.md ===== -->

# HIGH_STRATEGY_SPEC_CORRECTIONS.md

**High second pass — corrections to `STRATEGY_SPEC_AUDIT.md`.** Prepared 26 December 2026.
This file changes specifications on paper only. Nothing was run. No reading was chosen because of how it performs; where two readings exist, both are kept as separate spec files.

Evidence for every code and page statement is in `HIGH_SOURCE_AND_CODE_VERIFICATION.md` (cited as V§n). Medium's file is unchanged; where this file is silent, Medium's text stands.

---

## 1. Spec register

Each row is its own versioned file with its own hash. A change to any rule creates a new version. Nothing is shared by reference between rows except the definitions each file restates.

| Spec ID | Instrument | Source of rules | Purpose | Eligible for evaluation? |
|---|---|---|---|---|
| `A1-paper` | QQQ | ORB paper text; silences filled by declared defaults (§2.1) | Reproduce the published QQQ result | No. Idealised fills |
| `A1-exec` | QQQ | Same signal; executable timing and costs (§2.2) | Evaluation | Yes |
| `A2-paper` | TQQQ | ORB paper text, 4× cap as published | Reproduce the published TQQQ result | No |
| `A2-exec` | TQQQ | Own file. Does **not** inherit `A1-exec` (§2.4) | Evaluation under a stated margin scenario | Yes, one result per scenario |
| `A-nb2025`, `A-nb2026` | TQQQ | Authors' two notebooks, described rule by rule (V§4) | Reconciliation aid only | No |
| `B0-paper` | SPY | SPY paper text. No public code exists | Reproduce Table 1 | No |
| `B1-paper` | SPY | Paper text: band-only entry | Reproduce Table 2 as written | No |
| `B1-code` | SPY | Authors' public code: band-and-VWAP entry | Reproduce the authors' implementation | No |
| `B2-paper` | SPY | `B1-paper` signal plus the p.15 sizing formula | Reproduce Table 3 as written | No |
| `B2-code-py` | SPY | Python notebook exactly, including its t−2 volatility window | Reconciliation | No |
| `B2-code-matlab` | SPY | MATLAB code exactly, including its 15-return window | Reconciliation | No |
| `B1-exec`, `B2-exec` | SPY | Executable timing and costs on a signal reading named in the file | Evaluation | Yes |

Outside every baseline, each needing its own hypothesis ID before any run: the ATR-stop family; any futures version; the overnight-gap reversal trade in the authors' third SPY implementation; continuous (non-sampled) stops; any minimum-stop-distance filter; the "slightly modified version" the SPY authors say they trade.

Which signal reading the `B*-exec` files use is an open decision (`HIGH_OPEN_DECISIONS.md`, H-05). My default is to evaluate both and report both, with no winner chosen.

---

## 2. Strategy A corrections

### 2.1 `A1-paper` — changes from Medium

| # | Medium | Correction | Basis |
|---|---|---|---|
| A-1 | "If `R < R_min` → no trade", `R_min` undecided; recommended 0.02% of price | **Delete `R_min`.** Reject a trade only when: direction is zero; any of the five opening bars is missing; `R ≤ 0` (the 09:35 open is at or through the stop); or the share count is zero. Each rejection is logged with its reason | The paper states no minimum (p.5). Neither notebook has one (V§4). A minimum-distance filter is a new rule and becomes a registered variant if wanted |
| A-2 | Not noticed | Record that the authors' notebooks do something else when `R ≤ 0`: the `abs()` in the stop calculation mirrors the stop to the far side of the entry. `A1-paper` does **not** copy this. It is described in `A-nb2025/2026` and the number of affected days is reported | V§4. The paper says the stop is the first candle's low or high |
| A-3 | Target touch = fill "per the authors' 2026 notebook" | The authors' two notebooks disagree: 2025 requires price strictly through the target, 2026 fills on a touch. The paper does not say. Keep two files, `A1-paper` (touch) and `A1-paper-strict` (through), both in the replication family; report the difference in trades. Neither is chosen by result | V§4 |
| A-4 | Target: "$192,806 … Sharpe 1.12–1.13" | Name the dollar figure as the target and note Table 2's 676% implies about $194,000. Sharpe convention is unknown (population or sample deviation; risk-free rate) | V§1 |
| A-5 | "mean 0.13R" as a target | State the unit: R in the paper's results is the 1% risk budget. Report both that and stop-distance R, under different names (§2.3) | V§1.1 |
| A-6 | Early close: exit at the early close | Keep, and state it is a fill-in. The paper is silent; it traded all 1,795 sessions, half-days included. The session end comes from an exchange calendar, never from the last bar a vendor happens to supply | V§4, V§5 chart F |
| A-7 | First session | The paper trades the first session; both notebooks start on the second. Note for trade-level matching | V§4 |
| A-8 | Leverage cap 4× | Unchanged in the paper file. See §2.5 for what a broker may actually allow | — |

Other fill-ins in Medium's table (same-bar stop before target; gap through the stop fills at the bar open; stop can trigger in the entry bar; end-of-day price is the last regular one-minute close) are confirmed against both notebooks and stay as declared defaults.

### 2.2 `A1-exec` — rewritten

Medium's version contained a look-ahead rule and several definitions that could not be implemented as written. Replace it with the following.

**Information available at the decision (09:35:00).** Bars 09:30–09:34 are complete. `C[09:34]` is known. `O[09:35]` is **not** known.

**Sizing reference price.**
- Medium sized on `O[09:35]`, calling it the intended entry. That price does not exist when the order is sent. This is a second, smaller look-ahead in Medium's draft, in addition to the volume one.
- Correction: `P_ref = C[09:34]` when only bars are available, or the quote midpoint at the decision when quotes are available. `R_plan = d × (P_ref − S)`. Because the first candle closes strictly inside its own range on the side of the trade, `R_plan > 0` always.
- `N = floor(min(0.01 × A / R_plan, cap × A / P_ref))`, with `cap` from the margin scenario (§2.5).

**Entry fill.** Two discrete levels. No "seconds of latency" parameter exists when only one-minute bars are available.

| Level | Fill reference | What it represents |
|---|---|---|
| `E0` | Open of the 09:35 bar | A market order that arrives with no delay. The baseline for `A1-exec` |
| `E1` | Open of the 09:36 bar | A coarse bound for a delay of up to one minute. A stress case, not a model of any particular delay |
| Finer | First quote or trade at or after `order_submit_ts` | Only if quote or trade data is approved; then delays of seconds become meaningful |

If, at the `E1` fill, the price is already through the stop, the trade is rejected and logged.

**Cost components. Each is charged once.**

| Component | Bar-only cost model (`CM-bar`) | Quote cost model (`CM-quote`) |
|---|---|---|
| Reference price | Open of the fill bar | Quote midpoint at the fill time |
| Half-spread | Inside `s` | The fill is at the ask (buy) or bid (sell); **no further spread charge** |
| Sub-minute drift after the decision | Inside `s` for `E0`; captured by the bar choice for `E1` | Captured by the quote time |
| Market impact | Inside `s`; zero by assumption at $25,000 | Separate term, default zero, used in the account-size stress |
| Commission | Separate, per share, per side | Same |
| Stop-order slippage | Separate parameter `s_stop` | Separate |

`s` is therefore "all-in one-way cost in dollars per share measured against the fill bar's open". This is the same yardstick the SPY paper used for its own slippage estimate (p.24–25), which keeps the two families comparable. The two cost models are alternatives and are never added together.

**Stop.** Stop-market order resting from the fill. Triggered when a bar's low (long) or high (short) reaches `S`. Fill at the worse of `S` and that bar's open, then worsened by `s_stop`. The scan starts at the fill bar.

**Target.** Resting limit at `T = P_fill + 10 × d × R_real`, so the target is ten times the risk actually taken (a declared choice; the paper has no separate fill price). Filled at `T` only if the bar trades through `T` by at least one tick. If the bar opens beyond `T`, fill at `T` (a limit order does not get price improvement in this model; the notebooks give it the better open, which is recorded as a difference).

**Same bar reaches stop and target.** Stop first, flagged `ambiguous_bar`.

**End of day.** Last regular bar's close per the exchange calendar, worsened by `s`.

**Risk fields recorded on every trade.** `P_ref`, `R_plan`, `N`, `P_fill`, `R_real = d × (P_fill − S)`, realised account risk at the stop `N × R_real / A`, realised exit price, and result in both R units (§2.3).

**Participation.** Medium's `N ≤ κ × V[09:35]` is **deleted**: the 09:35 bar's volume is not known until 09:36. Replacement:
- No volume-based sizing rule in the $25,000 baseline.
- Realised participation `N / V[fill bar]` is reported after the fact for every trade and never feeds back into size.
- In the account-size stress only, an order may be capped by a figure known beforehand: the median volume of the same minute over the previous 20 sessions. The window and the fraction are fixed in the manifest before the run.

The same correction applies to every other volume-based cap in Medium (`VALIDATION_PROTOCOL.md` §4 and §10; `B*-exec`). VWAP in Strategy B uses volume only up to the completed decision bar and is causal.

**Short side.** Short-sale-restriction days and locate availability are flagged, with the handling rule fixed before the run. Unchanged from Medium.

### 2.3 Two R units, two names

| Name | Definition | Use |
|---|---|---|
| `R_budget` | Daily result ÷ (1% × prior equity) | Comparison with the paper's 0.13R and 0.18R |
| `R_stop` | Trade result per share ÷ planned stop distance | Trade-level diagnostics; a stopped full trade is about −1 |

They coincide only when the leverage cap does not bind. The paper reports that the cap set the size on about 60% of QQQ trades (AUTHOR, p.10 as cited by Medium), so they usually differ.

### 2.4 `A2-paper` and `A2-exec` — TQQQ stands alone

- `A2-exec` is written out in full. It does not say "as `A1-exec`". Direction, range, stop and entry come from TQQQ's own bars.
- **Splits.** Five forward splits fall in or after the sample: 12 Jan 2017 (2:1), 24 May 2018 (3:1), 21 Jan 2021 (2:1), 13 Jan 2022 (2:1), 20 Nov 2025 (2:1). RELAYED; confirm from ProShares before the corporate-action table is frozen. Sizing and cents-based costs use as-traded prices.
- **Cost scale.** A fixed cost in cents is a larger fraction of the stop distance than on QQQ. The slippage grid is the primary outcome for A2, as Medium said.
- **Vendor sensitivity is higher.** The authors report a direction flip from a two-cent difference in the first bar's open, and one extra high print accounting for more than half of a ten-year gap between two vendors (AUTHOR, V§4.1).
- **Shorting.** Availability and cost of borrowing a 3× fund intraday are NOT VERIFIED.

### 2.5 Margin — what replaces Medium's "≈1.33×"

Medium's number is right for a long position. Its stated mechanism is repealed, it missed the short side, and it presented a broker-specific question as a rule.

| Fact | Status |
|---|---|
| FINRA's old day-trading buying-power formula, the pattern-day-trader designation and the $25,000 minimum were removed with effect from 4 June 2026 | DIRECT, V§7 |
| Firms may stay on the old regime, by account, until 20 Oct 2027 | AGENT (SEC order) |
| Maintenance margin is unchanged; for a 3× fund it is 75% long and 90% short | DIRECT (RN 09-53) and AGENT (current interpretation) |
| Under the new rule a position larger than equity ÷ maintenance rate creates an intraday deficit | INFERENCE from the rule text |
| Whether a broker blocks such a trade or issues a call, and what house rate it applies | NOT VERIFIED; broker-specific |

Margin scenarios, as a named parameter of every `-exec` file:

| Scenario | Long cap | Short cap | Applies to | Status |
|---|---|---|---|---|
| `M-paper` | 4.00 | 4.00 | `A1`, `A2`, `B2` paper files only | As published |
| `M-rule-min` QQQ / SPY | 4.00 | **3.33** | `A1-exec`, `B2-exec` | INFERENCE |
| `M-rule-min` TQQQ | **1.33** | **1.11** | `A2-exec` | INFERENCE |
| `M-broker` | From the broker's written schedule | Same | All `-exec` | **Unresolved until a broker is named** |
| `M-cash` | 1.00 | No shorting | Sensitivity | — |

Notes:
- The 3.33× short cap on QQQ and SPY is new in this pass. It touches `A1-exec` on short days and `B2-exec` whenever volatility is low enough for the 4× cap to bind on a short.
- With TQQQ capped near 1.33×, the cap rather than the 1% risk rule will set the size on most days (INFERENCE). In that case A2 no longer tests "1% risk per trade"; it tests a roughly fixed-notional day trade. The report must say which rule set the size on each trade.
- Do not state 1.33× as a universal current cap, and do not assume 4× is available.

---

## 3. Strategy B corrections

### 3.1 Three sources, three definitions

| Rule | Paper | MATLAB code | Python notebook | Goes into |
|---|---|---|---|---|
| Entry | Beyond the band | Beyond the band **and** VWAP | Same as MATLAB | `B1-paper` vs `B1-code` |
| Average-move window | 14 prior days | 14, but 13 on the first tradable day | Same as MATLAB | Paper: strict 14. Code: as coded |
| Daily-volatility window | 14 returns to t−1, divisor 13 | **15 returns to t−1**, divisor 14 | **14 returns to t−2**, divisor 13 | `B2-paper`, `B2-code-matlab`, `B2-code-py` |
| Size when volatility is undefined | Silent | 4× | 4× | Paper file: no trade (a declared fill-in). Code files: 4× |
| Share rounding | Floor | Round | Round | Paper: floor. Code: round |
| Prior close on ex-dividend days | Raw | Less the dividend | Less the dividend | Paper: raw. Code: adjusted |
| Slippage | $0.001 a share | None | None | Paper: charged. Code: none |
| Commission minimum | None stated | $0.35 an order | $0.35 an order | As each source |
| Stops | p.9 sampled; p.13 "as soon as" | Sampled | Sampled | Sampled in every baseline |
| Early closes | Silent | No handling | No handling | §3.3 |

Medium's B2 block said the Python code "appears to end at t−2". That is now confirmed, and the MATLAB count of 15 is confirmed. Medium's B1 recommendation was conditional on re-reading the notebook; that condition is met and the VWAP gate is confirmed in all three public implementations.

**Using trade counts to identify the authors' reading.** Which of `B1-paper` and `B1-code` lands nearer the published 7,668 trades and 43% hit ratio is a legitimate replication finding, declared here in advance. It identifies what the authors ran. It does not select the evaluation candidate.

### 3.2 Decision clock — confirmed

Twelve decisions a day at 10:00, 10:30 … 15:30, each using the close of the bar stamped one minute earlier (09:59 … 15:29). In the paper and code forms the position starts earning from that same close. In the `-exec` form the fill is the open of the next bar (stamped 10:00 … 15:30) worsened by `s`. Medium's description was right.

Strict inequalities: a close exactly on the band or on VWAP gives no signal.

### 3.3 Missing minutes and early closes — Medium's rule withdrawn as a silent default

Medium wrote that, for minutes after 13:00, "the window reaches back to the 14 most recent sessions that have that minute", and called it its own proposal that neither paper nor code addresses.

- That is in fact what both public code versions do, implicitly: they average over rows that exist for that minute, so a session without that minute is skipped and an older date is used. Nothing records that it happened.
- The paper says "previous 14 days" and nothing more.
- Scale: three scheduled half-days a year each sit inside the following 14 sessions' windows, so roughly one session in six has an afternoon window affected.

Replacement. The handling is an explicit, pre-registered parameter with three allowed values, and every affected decision is flagged in the trade ledger with the dates actually used.

| Value | Rule | Used in |
|---|---|---|
| `W-substitute` | 14 most recent sessions that contain the minute. Flag `sigma_window_substituted` and list the dates | `B*-code` files (it is what the code does). Proposed default for `B*-paper` and `B*-exec`, declared in the spec |
| `W-strict` | The 14 immediately preceding sessions. If any lacks the minute, the band is undefined, no position is held at that decision, and the event is logged | Pre-registered sensitivity for every B file |
| `W-partial` | The 14 immediately preceding sessions, averaging those that contain the minute, minimum 13 | Not proposed; listed so it is not introduced later without registration |

Separate from the window rule:
- **Session bounds come from an exchange calendar.** Bars a vendor reports after an early close are excluded before anything is computed. The authors' own chart shows one vendor reporting about three hours of bars after a 13:00 close (V§5 chart F), and the SPY code has no protection against it.
- **A missing regular-session minute in SPY is a data-quality event**, logged and counted, not quietly bridged.
- On an early-close day the last decision is the last half-hour mark at least one bar before the close; the final exit is the last regular bar's close.

### 3.4 Other B points

| # | Point | Correction |
|---|---|---|
| B-1 | `B*-exec` participation cap "as in A1-exec" | Deleted with the A1 cap; same replacement (§2.2) |
| B-2 | `B*-exec` margin check at "4× equity" | Uses the margin scenario (§2.5); shorts at rule minimum are 3.33× |
| B-3 | B0 trade count | The code counts a reversal as two trades. How the paper counted its 5,494 and 7,668 is unknown. Report both conventions |
| B-4 | The day's open | Code uses the first bar that survives the session filter. If the 09:30 bar is missing, the "open" is a later bar's open. Flag any session whose first bar is not 09:30 |
| B-5 | Daily return for volatility | Unadjusted close-to-close in the code, so ex-dividend days carry the dividend. Paper silent. Paper file: as written, unadjusted; note the bias. Medium's total-return proposal becomes a registered alternative, not a default |
| B-6 | `B2-paper` warm-up | "No trade until 14 returns exist" is a fill-in; the code trades at 4×. Affects two sessions at the start of a run and matters only for trade-level matching |
| B-7 | Costs in `B*-paper` | Commission $0.0035 and slippage $0.001 per share as the paper states, without the code's $0.35 minimum. Medium mixed the two sources |

---

## 4. Fixture corrections

Medium's fixtures mixed conventions. Each fixture now stores one expected trade list **per spec file**.

| Fixture | Medium | Correction |
|---|---|---|
| ORB 3 (entry at or through the stop) | Rejected | `A1-paper`: rejected and logged. `A-nb2025/2026`: mirrored stop, trade taken. `A1-exec`: cannot occur at sizing; tested at the `E1` fill |
| ORB 4 (tiny R) | Checks the cap | Unchanged. Add: no minimum-distance rejection |
| ORB 5 (stop inside a bar) | "Stop price minus slippage" for all | `A1-paper`: at the stop, no slippage. `A1-exec`: stop less `s_stop` |
| ORB 8 (high equals target) | Proposed "touch is not a fill" with a touch sensitivity | `A1-paper`: fill. `A1-paper-strict`: no fill. `A-nb2025`: no fill. `A-nb2026`: fill. `A1-exec`: no fill unless through by a tick |
| ORB new 13 | — | Bar opens beyond the target: paper and notebooks fill at the open; `A1-exec` fills at the limit price |
| ORB new 14 | — | Sizing causality: change `O[09:35]` only; `A1-exec` share count must not change |
| ORB new 15 | — | Change the 09:35 bar's volume only; no order size changes in any spec |
| ORB 9 (early close) | Exit at 13:00 | Add a version with vendor bars after 13:00 present; they must be ignored |
| Noise 7 (fewer than 14 sessions) | No trading | Paper files: no trading. Code files: trading starts with 13 observations |
| Noise 8 (half-day in the window) | "Define and test the denominator" | Three expected outputs, one per window rule in §3.3, with the substitution flag checked |
| Noise 9 (sizing) | One expected share count | Three: paper (t−1, 14 returns, floor), MATLAB (15 returns, round), Python (t−2, round) |
| Noise new 11 | — | Volatility undefined: paper file no trade; code files 4× |
| Noise new 12 | — | Close exactly on the band: no signal |
| Noise new 13 | — | Close above the band but below VWAP: `B1-paper` enters, `B1-code` does not |
| Noise new 14 | — | Ex-dividend day: band anchor differs between paper and code files |

---

## 5. What stays unresolved in the specs

1. The broker margin scenario (`M-broker`).
2. Which B signal reading the `-exec` files use, or both.
3. The values of `s`, `s_stop` and the commission tier.
4. Whether quote or trade data will exist; without it only `E0` and `E1` are available.
5. Short-sale handling on restriction days and locate assumptions for TQQQ.
6. The paper's original Sharpe and trade-count conventions.


---
---

<!-- ===== PART 3 OF 6: HIGH_DATA_AND_LICENCE_REVIEW.csv ===== -->

# HIGH_DATA_AND_LICENCE_REVIEW.csv

Raw CSV follows, exactly as in the file. Copy the block into a `.csv` file to open it as a table.

```csv
source,product_or_plan,price_usd,free_access,open_licence,licence_scope,history_window,spy_1min_earliest,qqq_tqqq_1min_earliest,covers_orb_sample_2016_01_to_2023_02,covers_spy_sample_2007_05_to_2024_04,feed_or_provenance,retention_after_licence_ends,redistribution,ai_tool_terms,derived_output_terms,governing_document_and_date,evidence_url,checked_on,how_verified,change_from_medium,question_to_put_to_vendor_in_writing,high_pass_assessment
Alpaca,Basic (free) historical bars - access through a standalone Market Data Account,0,Yes. Historical SIP bars if the query end is at least 15 minutes old; 200 historical calls per minute; real time is IEX only,No,Individual: personal non-commercial use only; limited to uses in your Use Declaration; a backtest script is Non-Display Use and must be declared (s1; s6(b); s8(a)),Fixed start: 'since 2016' (year only),2016; exact first date NOT VERIFIED (would need an authenticated request; not made),2016; exact first date NOT VERIFIED,Probably; depends on the unverified first date in January 2016,No. Nothing before 2016,SIP consolidated for historical queries; vendor reports bars after the close on early-close days (authors removed 2211 such TQQQ bars),Delete all market data within 5 business days of termination except Customer Output (s20(d)),Prohibited (s6(b); s9(a)),s9(i): no making market data available through a machine context interface (MCP and similar) or to an AI tool that may retain / train on / use it for its own purposes; no training or evaluating an AI tool with it; unless product terms or an order form permit. No product terms are published,Customer Output (analysis containing no market data and unable to recover it) is yours. Market Data includes derived data that can identify or recalculate it. INFERENCE: summary metrics qualify; a trade list with fill prices probably does not,Alpaca Master Market Data Services User Agreement; Last Updated 2026-10-19,https://files.alpaca.markets/disclosures/library/Alpaca+-+Market+Data+-+Master+Services+Agreement.pdf ; https://docs.alpaca.markets/us/docs/about-market-data-api ; https://docs.alpaca.markets/us/docs/market-data-faq,2026-12-26,DIRECT for the agreement (PDF text read by me); AGENT for the docs pages,Split into two rows by access route. Added Non-Display Use declaration and the Customer Output boundary. Medium's 'scripts read data; assistant reads reports' is not sufficient,Which agreement governs my key? May a local script backtest the data (Non-Display Use) on the free plan? May an AI coding assistant read (a) summary statistics (b) a trade list without prices (c) a trade list with prices? What must be deleted and when?,Best free coverage for A. Not usable until the rights question is answered in writing
Alpaca,Basic (free) historical bars - access through a brokerage or paper-trading (Trading API) account,0,Yes. Basic is the default plan for paper and live accounts,No,Personal and non-commercial; no copying / uploading / transmitting content to another computer or medium for publication distribution or commercial use without written consent,As above,As above,As above,As above,No,As above,No deletion clause found in the Terms and Conditions or in Customer Agreement s30,Prohibited without written consent,No AI clause in the Terms and Conditions (read in full) or Customer Agreement s30. Master Agreement s2(b) says data provided through a brokerage account stays under the brokerage agreements until Alpaca notifies otherwise. Whether a paper-only account is a 'Brokerage Account' is NOT VERIFIED,Not addressed,Alpaca Terms and Conditions (undated in text); Alpaca Customer Agreement (footer V26.2026.07),https://files.alpaca.markets/disclosures/library/TermsAndConditions.pdf ; https://files.alpaca.markets/disclosures/library/AcctAppMarginAndCustAgmt.pdf,2026-12-26,DIRECT for the Terms and Conditions and for Master Agreement s2(b); AGENT for the Customer Agreement (s30 and preamble only),New row. Medium flagged the governing-agreement question as not verified; the fork is now shown from the text but which side applies to a paper-only key remains open,Does a paper-trading-only login count as a Brokerage Account under s2(b)? If so do the brokerage agreements alone govern the free Basic data?,Cannot be relied on until Alpaca states which agreement applies
Alpaca,Alpaca MCP server (official),0,Yes with a paper account per the docs page,No,Not stated on the pages read,n/a,n/a,n/a,n/a,n/a,Exposes Trading API and Market Data API tools (bars / quotes / trades / snapshots) to AI clients including Claude Code,n/a,n/a,The pages do not mention the market-data agreement or s9(i). In tension with a strict reading of s9(i); documentation ranks last in the agreement's order of precedence,n/a,Docs page updated about December 2026; GitHub README,https://docs.alpaca.markets/us/docs/trading-api-mcp ; https://github.com/alpacahq/alpaca-mcp-server,2026-12-26,AGENT,New row,Does offering this server mean s9(i) does not apply to free-plan Trading API users?,Do not connect in this project: it also exposes trading tools and this phase has no broker connection
Massive (formerly Polygon.io),Stocks Basic (free),0,Yes. 5 calls per minute; minute aggregates; no flat files; no trades or quotes,No,Personal non-business non-commercial use; own research with any tools you choose,ROLLING 2 years counted back from the moment of each request,About 2024-12-26 on the review date; moves forward daily,Same,No,No,SIP-derived aggregates; authors report 20 post-close half-day TQQQ bars and 42 phantom highs/lows,Delete within 30 days when the licence to that data ends including caches and copies held by tools; after a downgrade the licence covers only what the new plan can reach on that date,Prohibited (s5(c)),A tool or service that processes data only on your behalf is allowed but may not use it for its own purposes or pass it on; no training / fine-tuning / distilling a model (s5(c); s5(g)); AI tools named among third-party services you are responsible for,You may keep analyses code and results that contain no licensed data and cannot reasonably recreate it (s5(c); s8),"Market Data Terms of Service, Last Updated 2026-11-03; Individuals Terms, Last Updated 2026-11-24",https://massive.com/pricing?product=stocks ; https://massive.com/knowledge-base/article/how-much-historical-stock-data-does-massive-have ; https://massive.com/legal/market-data-terms-of-service,2026-12-26,AGENT; rolling-window sentence and s5(c) / s5(g) / s8 spot-checked by me on the saved page text,Window confirmed as rolling. AI-tool terms added (more permissive than Alpaca's),Does an AI coding assistant on a consumer plan count as a tool acting only on my behalf if the provider retains inputs?,Free second source for the most recent two years only
Massive,Stocks Starter,29 per month,No,No,As Basic,ROLLING 5 years,About 2021-12-26 on the review date,Same,No,No,As Basic; 15-minute delayed; flat files,As Basic,Prohibited,As Basic,As Basic,As Basic,https://massive.com/pricing?product=stocks,2026-12-26,AGENT (plan data embedded in the page),Rolling window stated,-,Not useful here
Massive,Stocks Developer,79 per month (768 per year),No,No,As Basic,ROLLING 10 years (bars and trades),About 2016-12-26 on the review date; later for any later subscription date. Exact boundary rule not stated,Same,NO. Misses almost all of 2016 and loses a further day every day. The authors' own two-vendor comparison starts 2016-12-21,No,As Basic; includes trade prints,As Basic,Prohibited,As Basic,As Basic,As Basic,https://massive.com/pricing?product=stocks ; https://massive.com/knowledge-base/article/how-much-historical-stock-data-does-massive-have ; https://concretumgroup.substack.com/p/opening-range-breakout-on-tqqq-the,2026-12-26,AGENT plus my spot-check; authors' start date DIRECT,Medium's matrix said 'from about Dec 2016' but OPEN_DECISIONS D-01 offered this plan as a primary source for A from 2016. That option is withdrawn,-,Cannot be the primary source for the ORB sample. Possible second source for 2017 onward with trade prints
Massive,Stocks Advanced,199 per month (1920 per year),No,No,As Basic; non-professional status required,Fixed archive floor 2003-09-10,2003-09-10,QQQ 2003-09-10; TQQQ from listing (Feb 2010),Yes,Yes,SIP consolidated; trades and NBBO quotes,As Basic: a one-month subscription does NOT give a right to keep the download; after reverting to Basic anything outside Basic's reach must be deleted within 30 days,Prohibited,As Basic,As Basic,As Basic,https://massive.com/pricing?product=stocks ; https://massive.com/legal/market-data-terms-of-service,2026-12-26,AGENT; s8 deletion sentence spot-checked by me,Confirmed,-,Only reviewed source with NBBO quotes across both samples. Paid; delete on leaving
Databento,EQUS.SIP (consolidated SIP),Usage-based; 12 per GB listed for OHLCV-1m on the equities service (whether that rate is for this dataset NOT VERIFIED); 125 sign-up credit expiring after six months,No free tier; one-time credit,No,Internal business purposes while the account is in good standing (User Agreement s1.1),Fixed start,2025-06-30 per the catalogue (may vary by schema),Same,NO,NO,Data before 2026-06-01 was generated from third-party packet captures with known coverage gaps (nothing after 20:00 ET; about 534K messages lost on 2026-01-21),No use after termination (s9.3); no deletion deadline stated,Only with permission and a higher plan,None; the agreement does not mention AI,Not addressed,"Databento User Agreement, Effective 2024-01-31; dataset docs page undated",https://databento.com/docs/datasets/equs-sip ; https://databento.com/catalog/us-equities ; https://databento.com/legal/user-agreement,2026-12-26,AGENT (browser); the pre-2026-06-01 sentence spot-checked by me on the saved page text,Medium left the start date unverified and proposed this dataset for 09:35 quote checks across the sample. It starts in mid-2025 so that proposal is withdrawn. The ChatGPT audit's caution is confirmed and understated,-,Useful only for execution checks on mid-2025 onward (inside the public post-publication window)
Databento,XNAS.ITCH and EQUS.MINI,Usage-based,No,No,As EQUS.SIP,Fixed start,XNAS.ITCH 2018-05-01; EQUS.MINI 2023-03-28 (carried from Medium),Same,No,No,Single venue (ITCH) or a proprietary venue blend (MINI); authors report 16 of 753 days with a different ORB direction on MINI and a visibly higher equity curve (chart read by me),As EQUS.SIP,As EQUS.SIP,None stated,Not addressed,As EQUS.SIP,https://databento.com/catalog/us-equities ; https://concretumgroup.com/backtesting-data-quality-can-your-data-provider-be-trusted/,2026-12-26,"Dates carried from Medium, not re-checked; author chart DIRECT",Chart values added,-,Not consolidated. Not a primary source
Kibot,One-off purchase; 1-minute full history,SPY 99; SPY+QQQ 125; SPY+QQQ+TQQQ 145; TQQQ alone 79 (before tax; price calculator read 2026-12-26),Samples only (not the three ETFs),No,Own internal use on two computers; non-transferable; backtesting and trading on the results expressly allowed,Fixed start,1998-01-02,QQQ start not separately checked; TQQQ 2010-02-11,Yes,Yes,NOT STATED on the pages read: data source and whether bars are built from the consolidated tape are unknown. Pre-market and after-hours included by default,PERMANENT: delivered data may be kept and used after a subscription lapses or the licence ends; backups allowed,Prohibited for prices and any series that carries or rebuilds prices; aggregate results / statistics / backtest summaries / equity curves may be shared or sold,EXPRESSLY PERMITTED: the licensee may process their own copy with AI tools and services locally or in the cloud including AI assistants that run analysis scripts for them; not treated as redistribution,Results and software built with the data are yours provided the data is not included and cannot be reproduced from them,Kibot licence page; undated (copyright 2026),https://www.kibot.com/license.html ; https://www.kibot.com/buy.html ; https://www.kibot.com/custom-order.html,2026-12-26,AGENT; the AI-tool and permanent-retention clauses spot-checked by me on the saved page text,Medium had licence 'not verified'. Now read: the only reviewed source whose licence clearly allows AI-assisted processing AND permanent retention AND covers 2007-2015,What is the source of the bars (consolidated tape or specific venues)? Which trade conditions are excluded? What timestamp convention (bar start or end; time zone)? Does a virtual machine count as one of the two computers?,Strongest licence fit. Weakest documented provenance. A purchase is the user's decision; cross-check against a second source before relying on it
FirstRate Data,One-off purchase per ticker; 1-minute history,"Displayed 213.95 per ticker in the agent's session (local and tax-inclusive per the FAQ; US pre-tax price NOT VERIFIED, probably 199.95); updates 99.95 per year per ticker",Samples only,No,Private use of the subscriber; commercial use and derivative works allowed,Fixed start,2000-01-03,QQQ 2000-01-03; TQQQ 2010-02-11,Yes,Yes,Vendor states aggregation from 25 exchanges including dark pools; bars with no trades omitted. Not independently audited,PERPETUAL once downloaded; download links stop working without an active subscription so files must be fetched within the first month,No resale or redistribution of raw data; charts / research / backtest results / derived statistics may be published,No restriction; service providers may host and operate the data on your behalf; the FAQ lists AI use as permitted,Permitted,FirstRate licence page; undated,https://firstratedata.com/about/license ; https://firstratedata.com/about/FAQ ; https://firstratedata.com/i/etf/SPY,2026-12-26,AGENT; the perpetual-licence sentence spot-checked by me,Price and AI terms added,Timestamp convention and trade-condition filters; US price,Same licence advantages as Kibot at about three to four times the cost for three tickers
IQFeed (DTN),Subscription,About 108 per month plus start-up and exchange fees (carried from Medium; fees as of 2025-12-01),No,No,NOT VERIFIED,Fixed start,May 2007 (carried from Medium),May 2007 / from listing (carried),Yes,Yes (it is the paper's source),Vendor-built bars. In the authors' charts IQFeed is the outlier under the ATR stop over ten years,NOT VERIFIED: no subscriber agreement with storage terms was found,NOT VERIFIED; the SPY authors say contractual limits stop them sharing their IQFeed database,NOT VERIFIED,NOT VERIFIED,Not found,https://www.iqfeed.net/index.cfm?displayaction=data&section=services,2026-12-26,NOT VERIFIED in this pass (two searches and one fetch found no terms),None; still unverified,Storage / retention / AI-tool terms,Closest to the SPY paper's data but terms unknown
Interactive Brokers,TWS API historical bars,Needs a funded account and a market-data subscription (carried),No,No,NOT VERIFIED,Not verified,Not verified,Not verified,Not verified,Not verified,The ORB paper's original source. Authors' chart: the same days re-downloaded in 2026 end near 68k against about 390k from the 2023 download; text reports sessions with over 350 of 390 flat bars,NOT VERIFIED,NOT VERIFIED,NOT VERIFIED,NOT VERIFIED,-,https://concretumgroup.com/backtesting-data-quality-can-your-data-provider-be-trusted/,2026-12-26,Author chart DIRECT; vendor facts not re-checked,Chart values added. Out of scope anyway: this phase connects to no broker,-,Do not use
WRDS TAQ,Academic subscription,Institutional,Only through a university,No,Institutional licence,Fixed start,Daily TAQ from 2003-09-10 (carried),As SPY / from listing,Yes,Yes,Full consolidated tape with condition codes,Per institution; NOT VERIFIED,No,NOT VERIFIED,NOT VERIFIED,-,https://wrds-www.wharton.upenn.edu,2026-12-26,Carried from Medium; not re-checked,None,Ask your institution whether personal research and AI-assisted processing are allowed,Best quality if you have access; terms would need checking
Open-licence datasets,Any SPY / QQQ / TQQQ 1-minute set under CC0 / CC-BY / public domain,0,n/a,NONE FOUND IN THE SOURCES REVIEWED (five web queries and two metadata lookups; not exhaustive),n/a,n/a,Nearest hit: a Zenodo record (published 2026-04-10) under CC BY 4.0 for the compilation only; IEX venue only (about 2-3% of volume); from 2022-03-07; downloads paused per an October 2026 notice,n/a,No,No,Single venue; also subject to the venue's own historical-data terms,n/a,n/a,n/a,n/a,-,Zenodo record 19501605,2026-12-26,AGENT (record metadata read); other hits RELAYED,"Wording bounded as the ChatGPT audit asked: 'none found in the sources reviewed', not proof that none exists",-,No usable open dataset identified
Strategy authors,Original datasets,n/a,Not shared,No,n/a,n/a,n/a,n/a,n/a,n/a,ORB: Interactive Brokers (2023 download). SPY: IQFeed,n/a,Authors state contractual limits prevent sharing,n/a,n/a,SPY paper FAQ (version 2025-09-22),ssrn-4824172.pdf p.30 (as cited by Medium),2026-12-26,Carried from Medium,None,-,Not available
Other sources in Medium's matrix,EODHD; Alpha Vantage; Tiingo; Twelve Data; Yahoo; Stooq; Kaggle or GitHub mirrors; NYSE Daily TAQ; Dukascopy; Databento GLBX.MDP3,See DATA_FEASIBILITY_MATRIX.csv,See Medium,No (none shown to be open),Not re-checked,Not re-checked,Not re-checked,Not re-checked,Not re-checked,Not re-checked,Not re-checked,Not re-checked,Not re-checked,Not checked,Not checked,-,DATA_FEASIBILITY_MATRIX.csv rows 15-25,Medium pass 2026-12-26,NOT RE-CHECKED in the High pass,None. Medium's assessments (not suitable or secondary at most) stand,-,Unchanged
```


---
---

<!-- ===== PART 4 OF 6: HIGH_ARCHITECTURE_AND_VALIDATION_REVISIONS.md ===== -->

# HIGH_ARCHITECTURE_AND_VALIDATION_REVISIONS.md

**High second pass — revisions to `ARCHITECTURE_PROPOSAL.md` and `VALIDATION_PROTOCOL.md`.** Prepared 26 December 2026.
Design only. No repository, account, user, container, hook or setting was created. Evidence is in `HIGH_SOURCE_AND_CODE_VERIFICATION.md` (cited as V§n). Where this file is silent, Medium's text stands.

---

# Part 1 — Architecture

## 1.1 Decide the threat model first

Medium described controls without saying what they were meant to stop. The controls that are worth their cost depend on that.

| Threat | Example | Counts as in scope? |
|---|---|---|
| **T1 Accident** | The assistant or you open the wrong file, re-run with the wrong dates, or overwrite a result | Yes |
| **T2 Assistant working around a rule** | Following an injected instruction, or reaching a goal by running a script that reads data it was told not to open | Yes. Claude Code's own documentation says its file rules and Bash sandbox do not stop this (V§8) |
| **T3 Researcher's own second look** | Re-running the forward window after seeing a poor result; quietly changing a spec | Yes. It is the commonest way holdouts fail |
| **T4 Outside attacker** | Someone else on the machine or network | No. Out of scope for a personal research project |

Proposed default: design for T1 and T3 fully, and for T2 to the extent that licensed raw data, the vendor key and prospective data are **not present** in the environment the assistant runs in. This is an open decision (`HIGH_OPEN_DECISIONS.md`, H-08).

## 1.2 A real process boundary

Medium put raw data outside the Git repository but under the same macOS user, read by scripts the assistant writes and launches. That is a convention. A script the assistant can edit and run can read anything that user can read.

**Two zones.**

| | Research zone | Run zone |
|---|---|---|
| Who works here | The assistant and you | You, and an unattended runner. Never the assistant |
| Holds | Specs, engine source, tests, synthetic fixtures, approved reports | Vendor API key, raw and normalised bars, the deployed runner, the authoritative trial log, prospective data |
| Does not hold | Any vendor key, any licensed bar, any prospective data | — |
| Network | No route to the vendor's data API | Only the vendor's data host |

**Ways to build the run zone, strongest first.**

| Option | Source | Holds against T2? | Cost |
|---|---|---|---|
| A separate machine or a virtual machine | Claude Code docs describe a dedicated VM as the strongest separation (V§8) | Yes | Highest setup |
| A container whose data volume and secrets are never mounted into the assistant's environment | Docs describe containers | Yes, if the assistant cannot reach the container runtime | Moderate |
| A second macOS user | **My proposal. The docs do not present this as an isolation option** | Only if all of these are true: the research user cannot read the other home folder, mounted volumes or Keychain; has no `sudo` or `su` route; and shares no group-readable paths | Lowest |

Medium called the second OS user "the strongest option the docs describe". That is withdrawn.

**What crosses the boundary.**

- **In:** a run manifest. The run zone validates it against a schema and against two lists it holds itself and the research zone cannot write: the allowed candidate IDs and the allowed date range. A manifest asking for anything else is refused and the refusal is logged.
- **In:** runner code, only as a Git tag you have reviewed and signed. The run zone checks out that tag by hash. It never executes working-tree code from the research zone. Without this, the assistant could edit the runner to print bars or widen the dates.
- **Out:** files that match an approved output schema, nothing else.

**Output schema tiers.** Which tier may leave the run zone depends on the data licence (`HIGH_DATA_AND_LICENCE_REVIEW.csv`).

| Tier | Contents | Likely status under Alpaca's market-data agreement | Under Kibot or FirstRate licences |
|---|---|---|---|
| O1 | Summary metrics, daily return series, equity curve, counts of data-quality flags | Customer output (INFERENCE) | Allowed |
| O2 | Trade ledger without prices: timestamps, side, share count as a fraction of equity, result in R and in percent, rule flags | Grey; ask the vendor | Allowed |
| O3 | Trade ledger with fill prices; any bar values | Very likely still market data (INFERENCE, V§10.1) | Allowed for your own AI-assisted processing; no redistribution |

Medium's rule "scripts read raw data; the assistant reads reports" did not distinguish these tiers and treated trade lists as safe. That is withdrawn. The schema is agreed with the vendor in writing, or a source whose licence already permits AI processing is chosen.

**Consequences to accept.**
- The assistant cannot debug against real rows. It gets counts and flags; you look at rows.
- Iteration is slower: a real-data run needs you, or a queue the run zone watches.
- Everything the assistant does read is transmitted to the model provider, and consumer plans may be used for training if that setting is on (V§8). Check your plan and setting before any licensed output is shown to it.

## 1.3 Corrections to Medium's feature table (`ARCHITECTURE_PROPOSAL.md` §2)

| Row | Change |
|---|---|
| Subagents | Replace "path-scoped restriction: not verified" with: no such option exists; a subagent inherits the parent's permission rules. Bash can be removed with a disallowed-tools entry; a narrow Bash allow-list is described by the docs as fragile |
| Hooks | Replace the "partial" note. A `PreToolUse` hook is the documented way to block an action regardless of what the model decides and it holds in every permission mode. Limits: a hook that times out does not block unless configured to; hooks run outside the sandbox; a headless run started with the bare flag skips them. Still a guard-rail for T1, not a boundary for T2, because the shell can change files hooks are meant to protect |
| Bash sandbox | Add: environment variables, the macOS Keychain and other stored credentials are not covered by default. So "the pull script reads the key from the Keychain" does **not** keep the key from the assistant if both run as the same user |
| Separate OS user, container or VM | Split into two rows: VM or container (docs); second OS user (my proposal, conditions in 1.2) |
| Data transmission | Use the full wording: files the assistant reads go to the model provider or your configured provider, with or without a sandbox. Add retention and training settings, and that local transcripts are kept in plain text for 30 days |
| New row: managed settings | Sit above all other settings and can disable bypass mode. Optional; probably more than a single-user project needs |
| New row: audit | Claude Code offers no tamper-evident log, signed history or immutable store. Any such property has to come from outside it (1.4) |

## 1.4 Audit trail — what "append-only" can honestly mean

Medium relied on a JSONL trial log and `chmod a-w` on run folders. A JSONL file can be rewritten, and the owner of a file can restore its write permission. Neither is immutable.

| Goal | Mechanism | Stops |
|---|---|---|
| Catch accidental edits | Read-only permissions; Git history | T1 |
| Make silent edits detectable | Each log line carries the SHA-256 of the previous line, and each run folder's file hashes are in its log line | T1, and T2/T3 unless the whole chain is rebuilt |
| Make a rebuilt chain detectable | The authoritative log lives in the run zone, written only by the runner. Its latest hash is anchored somewhere the research zone cannot write: a signed Git tag on a remote with protected tags, or a note you keep off the machine | T2, T3 |
| Fix what was frozen and when | Signed commits and signed tags for every spec freeze, engine release and protocol version | T3 |
| Write-once storage | Only if T4 or a compliance need appears. Not proposed | — |

The research zone receives a read-only copy of the log. "Immutable" is not claimed anywhere.

## 1.5 Roles — the auditor conflict resolved

Medium gave the auditor only read tools and no Bash, then suggested the same role might write and run an independent implementation. Those cannot be one role.

| Role | Runs as | Tools | Sees | Produces |
|---|---|---|---|---|
| Main session | Assistant, research zone | Normal development tools | Specs, engine, tests, approved outputs | Specs, code, tests, draft reports |
| **Read-only auditor** | Assistant subagent, research zone | Read, search. No Bash, no write, no edit | A diff or a finished run's approved outputs, and the frozen spec | A findings memo |
| **Independent implementer** | A fresh assistant session in its own working copy, or a person | Development tools inside that copy only | The frozen spec and the fixtures. Never the main engine | A second implementation of the trade-list logic |
| Runner | Not an assistant. Run zone | — | Everything in the run zone | Runs, the trial log, approved outputs |

Comparison of the two implementations on real data happens in the run zone. Agreement trade by trade is the gate (2.3).

"Three roles" in Medium becomes two assistant roles, one optional independent implementer, and a non-assistant runner that handles **all** real-data runs, not only the holdout. The seven-agent rejection stands.

## 1.6 Smaller corrections

| Medium | Correction |
|---|---|
| "~40 readable lines", "roughly 500–800 lines", "~150-line" second implementation | Withdrawn. No size estimates before the specs are settled. The requirement is that every fill rule is one named, testable function |
| Runner step 2: "date range lies inside the allowed range" | The allowed range and candidate list are held and enforced in the run zone, not read from a manifest or a config the assistant can edit |
| Holdout item 4: key "from the macOS keychain or a file the agent is denied" | Withdrawn as a control. The key exists only in the run zone |
| Layout: `~/quant-data` under the research user; `/Users/quant-eval` only for sealed data | All licensed data moves to the run zone. The research zone has `tests/fixtures/` with synthetic data only |
| Engine choice: small custom loop, no framework | Stands. Framework version facts in Medium's table were not re-checked in this pass and are dated 26 Dec 2026 |
| Model names not hard-coded | Stands |
| No broker code, no MCP server with market or account access | Stands, with a sharper reason: an MCP route to market data is named in Alpaca's agreement (V§10.1), and Alpaca's own MCP server exists and should **not** be connected in this project (V§10.3) |

---

# Part 2 — Validation protocol

## 2.1 Gate changes

| Gate | Medium | Revised |
|---|---|---|
| **New G-1** | — | **Data rights in writing** before any download: which agreement applies, permitted use, storage, derived outputs, AI exposure, deletion, redistribution, rights after cancellation. Blocks everything that touches real data |
| G2 | Fixtures, one expected output each | One expected output per spec file (`HIGH_STRATEGY_SPEC_CORRECTIONS.md` §4) |
| G3 | Causality with `last_input_ts < decision_ts ≤ fill_ts` | Event-time ledger (2.2) |
| G4 | Replication "with tolerance verdict" | **Reconciliation report with an explained bridge** (2.3). No pass or fail against the paper |
| G5 | Cost grid including a participation cap on the bar's own volume and "+1 s, +5 s" latency | Corrected grid (2.5) |
| G8 | Power table from the paper | Scenario table now; simulation-based power once our own daily returns exist (2.6) |
| G10 | "Sealed holdout, once" on 2026 data | **Historical implementation check**, once, clearly labelled as not independent evidence (2.4) |
| G11 | Forward tracking, later phase | **Prospective evaluation**, the only clean window (2.4). Still a later phase needing separate approval |

## 2.2 Event-time ledger

Medium's assertion `last_input_ts < decision_ts ≤ fill_ts` fails a correct implementation: the 09:34 bar completes at exactly 09:35:00, the same instant as the decision.

Every signal input and every order records:

| Field | Meaning |
|---|---|
| `bar_start_ts`, `bar_end_ts` | The interval the bar covers, from the proven vendor convention |
| `data_available_ts` | Earliest time the completed value could be used. In a backtest this is `bar_end_ts` plus a declared feed delay (default zero, stated in the manifest) |
| `decision_ts` | When the rule is evaluated |
| `order_submit_ts` | `decision_ts` plus any declared delay |
| `fill_ts` | Time of the price used for the fill |
| `fill_price_source` | Which bar field or quote supplied the price |
| `event_seq` | Integer order of events that share a timestamp |
| `fill_class` | `paper_idealised` or `executable` |

Assertions:
1. For every input: `data_available_ts ≤ decision_ts`. Equality is allowed.
2. `decision_ts ≤ order_submit_ts`.
3. For `executable` fills: the fill price comes from a bar whose `bar_start_ts ≥ order_submit_ts`, or from a quote or trade at or after `order_submit_ts`; and the fill price is not one of the decision's inputs.
4. For `paper_idealised` fills: the row must carry that label and one of two sub-labels, `zero_latency_next_print` (Strategy A: the 09:35 open) or `same_print_as_decision` (Strategy B: the decision bar's own close). These rows never appear in an evaluation result.
5. Order size depends on nothing with `data_available_ts > decision_ts`. This is the test that catches both look-aheads found in Medium's `A1-exec` (the 09:35 bar's volume and the 09:35 open).

Additions to the causality tests: perturb only the volume of the fill bar and confirm no size changes; perturb only the open of the fill bar and confirm no size changes in `-exec` specs.

## 2.3 Reconciliation tree, replacing fixed tolerances

Medium proposed trade count ±2%, win rate ±2 points, Sharpe ±0.15 and same-sign years. Those numbers have no basis when the original data is unavailable and the authors' own vendors disagree. They are withdrawn, along with decision D-12.

| Step | Compare | Hard gate? |
|---|---|---|
| 1. Rule semantics | Engine against fixtures, per spec file | **Yes: exact match** |
| 2. Independent implementation | Main engine against the second implementation on identical real data | **Yes: identical trade lists.** Any difference is a spec ambiguity or a bug and is resolved before anything else |
| 3. Coverage | Sessions present, early closes, bars per session, first and last bar, against the exchange calendar | No. Reported |
| 4. Signals | Per session: direction (A); per decision: signal and band values (B). Compared across vendors, and against the specific dated examples the authors have published (V§4.1, V§5) | No. Reported |
| 5. Entry, stop, target, exit | Each compared separately, per trade | No. Reported |
| 6. Attribution | Every differing trade assigned one cause: feed or venue coverage; bar construction; timestamp convention; session or calendar; corporate action; fill model; spec reading; **unexplained** | The unexplained set is listed in full and investigated. No numeric threshold |
| 7. Metric bridge | Published figure → our figure, as a waterfall by cause, shown as a range across vendors and spec readings | No |

A difference from the paper is a replication finding. It neither confirms nor refutes the trading hypothesis.

## 2.4 Time windows relabelled

Medium listed a "sealed window" from 1 Jan 2026 while also stating that nothing before the review date is uncontaminated. Both cannot hold. Author updates run to 24 Nov 2026 and the videos to October 2026.

| Label | Strategy A | Strategy B | What it can support |
|---|---|---|---|
| **W1 Published-sample replication** | 4 Jan 2016 → 17 Feb 2023 | May 2007 → Apr 2024, or 2016 → Apr 2024 labelled partial | A replication finding |
| **W2 Public post-publication period** | 18 Feb 2023 → freeze | 1 May 2024 → freeze | Description only. Results for this period are already published and are why these strategies were picked |
| **W3 Historical implementation check** (an unseen slice of W2, for example calendar 2026) | Run once from a pre-registered manifest, after the cost stress | Same | Whether our engine and cost model behave on data we did not tune on. **Not** independent evidence of an edge |
| **W4 Prospective** | First US session after the freeze record | Same | The only clean evidence. Years, not months |

- **Freeze record:** one signed tag covering the spec hashes, the engine commit, the protocol version and the data contract, with its timestamp. W4 starts at the next NYSE session after that timestamp.
- 26 Dec 2026 is a Saturday. Had everything been frozen today the first eligible session would be Monday 28 Dec 2026. Nothing is frozen today, because no engine or data contract exists, so W4 starts later.
- **Looks at W4** are scheduled in advance (for example at fixed session counts), each is logged by the runner, and no spec changes follow a look. Interim looks are descriptive; only the pre-declared final horizon is confirmatory.
- W3 still runs in the run zone, once. A second run needs a new candidate version and is reported as a second look.

Medium decision D-15 ("sealed window start") is replaced by the freeze-record rule.

## 2.5 Cost and execution grid

| Dimension | Medium | Revised |
|---|---|---|
| Slippage model | Fixed cents; half spread; spread plus impact, as three levels of one dimension | Two exclusive cost models, `CM-bar` and `CM-quote`, each with its own parameters. Spread is never charged twice (`HIGH_STRATEGY_SPEC_CORRECTIONS.md` §2.2) |
| One-way cost `s` | 0 to 3¢ in seven steps | Same levels, defined as all-in cost against the fill bar's open |
| Stop slippage | Mixed into "stop fill" options | Own parameter `s_stop`, own levels |
| Entry latency | Next bar open; +1 s; +5 s; next-minute close | `E0` and `E1` only when bars are the only data. Second-level delays exist only with quote or trade data |
| Participation | Cap at 1% of "that minute's consolidated volume" | Realised participation reported after the fact; a prior-sessions median cap only in the account-size stress |
| Margin | "Reg-T-correct cap" for A2 | Named margin scenarios for every `-exec` spec, long and short separately |
| Commission | Paper value; 0.0035; 0.005 | Unchanged. Note the authors themselves now use 0.0035 (V§4.1) |
| Same-bar ambiguity | Adverse first; finer data where available | Unchanged |

Medium's sentence that a participation cap "must be in the baseline engine" is withdrawn. The compounding concern it addressed is handled by reporting realised participation and by showing the fixed-fraction, non-compounded view beside every compounded result.

**Data-cleaning policy.** Rules that change the data are fixed before any strategy run and come only from the exchange calendar and vendor documentation: session bounds, early closes, timestamp convention. No bar is deleted or "repaired" because of its effect on a result. The authors' cleaning tool is not adopted; its rules are not yet published in auditable form (V§5). Suspect prints are flagged and their effect is shown as a sensitivity.

## 2.6 Sample size and power

Medium's table (about 1,240 trades, 4.9 years) is relabelled, not deleted.

| Point | Position |
|---|---|
| Is the 1.84R figure derivable from the paper? | Yes, under the paper's own definition of R, and more directly from Table 2 volatility: about 1.83R (V§1.1). The ChatGPT audit's objection holds for stop-distance R, which Medium also used without distinguishing the two |
| What the table is | An illustration assuming independent, roughly normal daily results. The payoff is strongly skewed, so the normal formula is a rough guide only |
| What the effect size should be | Not the paper's gross in-sample 0.13R. The user's pre-declared minimum net effect (H-03) |
| "t ≈ Sharpe × √years" | Stands as a rule of thumb under the same assumptions |
| The 50–60 trade rule | Still rejected. Sixty trades at this dispersion detect only about 0.59R at 80% power |

Procedure:
1. Before any run, you fix the minimum economically meaningful net effect per candidate.
2. After W1 runs under `-exec` costs, take our own daily net returns. Use their dispersion, skew and serial dependence only; discard their mean.
3. Simulate with a stationary block bootstrap of the demeaned series shifted by the minimum effect, at horizons of 1, 2, 3 and 5 years, and report power at each.
4. Publish that power statement before W3 or W4 is run.
5. Verdicts remain supported, inconclusive, contradicted. "Inconclusive" remains the likely outcome for any window under about five years.

Until step 2 is possible, only the scenario range in V§1.1 may be quoted, with its assumptions.

## 2.7 Unchanged from Medium

Future-perturbation and truncation tests; bar-stamp convention test per vendor; adjusted-data leak test; vendor-by-vendor runs with trade-level differences; parameter neighbourhood with every cell reported and no optimisation; concentration and breakdown reports; daily returns as the primary unit; bootstrap and autocorrelation-adjusted Sharpe errors; deflated Sharpe as a diagnostic under several trial counts; PBO only if variants are selected; CPCV not used; every run counted as a trial; no spec reading chosen by performance; no LLM output in position size.

One wording change in the promotion gates: "re-opening the sealed window" becomes "a second run of W3 or an unscheduled look at W4".


---
---

<!-- ===== PART 5 OF 6: HIGH_OPEN_DECISIONS.md ===== -->

# HIGH_OPEN_DECISIONS.md

**High second pass — decisions that need you.** Prepared 26 December 2026.
Ten decisions, each with my recommended default and what follows from it. This replaces the 21-row table in `OPEN_DECISIONS.md` for planning purposes; Medium's file is unchanged. The mapping from Medium's IDs is in section 3.

Nothing here is approved until you say so. No purchase, account, download or vendor contact has been made.

---

## 1. Ten decisions

### H-01 — Data-rights route, before any download

| | |
|---|---|
| Question | How do we establish, in writing, what may be done with the data? |
| Why it is open | Alpaca has two possible governing agreements and I could not show which applies to a paper-only login. Its market-data agreement restricts AI tools; its own MCP server points the other way. Kibot and FirstRate licences are permissive but undated |
| Options | (a) Send written questions to Alpaca and to Kibot first, and wait. (b) Rely on my reading of the public terms. (c) Use only a source whose licence already permits AI-assisted processing and permanent retention |
| **Recommended** | **(a)**, with (c) as the fallback if Alpaca does not answer clearly. Draft questions are in `HIGH_DATA_AND_LICENCE_REVIEW.csv`, column `question_to_put_to_vendor_in_writing`. You send them; I do not contact vendors |
| If you choose (b) | Risk of breaching Alpaca's AI clause or its declared-use requirement. My reading is an inference, not legal advice |
| Blocks | Everything that touches real data |

### H-02 — Primary source for Strategy A (QQQ and TQQQ, January 2016 onward)

| | |
|---|---|
| Options | (a) Alpaca free plan, if H-01 comes back clean. (b) Kibot one-off purchase, about $145 before tax for SPY, QQQ and TQQQ on 26 Dec 2026. (c) Massive Advanced at $199 a month, deleted afterwards. Massive Developer is **no longer an option**: its ten-year window is rolling and already misses most of 2016 |
| **Recommended** | **(a) as primary if confirmed; otherwise (b).** Whichever is primary, a second source is needed for cross-checks (H-03) |
| Consequences | (a) costs nothing but carries the tightest AI terms and a deletion duty. (b) has the most suitable licence and no documented provenance, so it cannot be trusted alone. (c) is the only route to quotes but leaves nothing to keep |
| Note | Any purchase is yours to make. I will not buy anything |

### H-03 — Strategy B history and the second source

| | |
|---|---|
| Question | Replicate B on the full 2007–2024 sample, or only from 2016? And which second vendor provides the cross-check? |
| Options | (a) Partial replication from 2016, labelled partial; Massive Basic (free, latest two years) as the only overlap check. (b) Buy the Kibot set, which also covers 2007–2015 and acts as second source for A. (c) University WRDS access, if you have it |
| **Recommended** | **(b) if you are willing to spend about $145; otherwise (a).** With (b), one purchase gives both the long SPY history and a second vendor for A |
| Consequences | Under (a), three quarters of the B sample is untested, including 2008, and the published Table 3 cannot be reconciled. Under (b), the 2007–2015 result rests on a single vendor of unknown provenance and must be labelled so |

### H-04 — Quote or trade data for execution checks

| | |
|---|---|
| Why it changed | Medium proposed Databento's consolidated dataset. Its history starts 30 June 2025, so it cannot cover the sample |
| Options | (a) Bars only: entry tested at the 09:35 open and the 09:36 open; cost as a fixed-cents grid. (b) One month of Massive Advanced for historical quotes, deleted afterwards. (c) Ask Alpaca whether free-plan historical quotes exist for 2016 onward |
| **Recommended** | **(a) now; revisit only if A2 survives the grid.** Add (c) to the written questions in H-01 at no cost |
| Consequences | Under (a) the central question for TQQQ, what the 09:35 entry really costs, stays an assumption. The report must say so beside every A2 figure |

### H-05 — Broker and margin scenario

| | |
|---|---|
| Question | Which leverage caps do the executable specs use? |
| Why it is open | FINRA's day-trading rules changed on 4 June 2026 and firms may run either regime until October 2027. No broker has been named. I found no broker's published rate for TQQQ |
| Options | (a) Name a broker and obtain its written intraday margin schedule for QQQ, SPY and TQQQ, long and short. (b) Use the rule-minimum inference: QQQ and SPY 4.00× long, 3.33× short; TQQQ 1.33× long, 1.11× short. (c) Cash only, 1× |
| **Recommended** | **(b) as the headline, (c) as a sensitivity, and (a) before any result is described as achievable.** The 4× figures stay in the paper-replication specs only |
| Consequences | Under (b), TQQQ sizing is set by the cap on most days, so A2 stops being a test of the 1% risk rule. If your broker is stricter than (b), results overstate size; if it is still on the old regime, they may differ either way |

### H-06 — Which Strategy B signal the executable specs use

| | |
|---|---|
| Question | The paper text enters when price is beyond the band. All three public code versions also require price beyond VWAP. Which is evaluated? |
| Options | (a) Both, as two registered candidates, both reported. (b) Code version only. (c) Paper text only |
| **Recommended** | **(a).** Costs two entries in the trial count instead of one |
| Consequences | (b) or (c) saves a trial but requires choosing without evidence. Choosing after seeing which performs better is ruled out in every option |

### H-07 — Missing-minute rule for the Strategy B bands

| | |
|---|---|
| Question | When one of the previous 14 sessions lacks a minute (every afternoon minute after a half-day), is an older session substituted? |
| Why it needs you | The authors' code substitutes silently. The second-pass brief says this must not happen unless pre-registered |
| Options | (a) Substitute, flagged on every affected decision, with the strict rule run as a pre-registered sensitivity. (b) Strict: no position at that decision. (c) Average what exists, minimum 13 |
| **Recommended** | **(a).** It matches what the authors ran and keeps the strict result visible |
| Consequences | Roughly one session in six has afternoon bands affected. Under (b) those decisions do not trade, which moves the trade list away from the published one |

### H-08 — Minimum effect worth detecting, cost baseline and time horizon

| | |
|---|---|
| Question | What net result would make a candidate worth continuing, at what costs, judged over how long? |
| Options for the threshold | Net Sharpe of at least 0.5 at the central cost and above zero at the pessimistic cost (Medium's suggestion, which I keep); or a figure of your own |
| Options for costs | Central: 1¢ a share one way all-in, $0.0035 commission, 1¢ stop slippage, $25,000. Pessimistic: 2¢. The full grid is reported regardless |
| **Recommended** | **Threshold and costs as above. Prospective looks at 1, 2 and 3 years, fixed in advance, descriptive only.** |
| Consequences you should accept before starting | Under simple assumptions, 80% power needs about 6.2 ÷ Sharpe² years: roughly 25 years at a true Sharpe of 0.5, 6 at 1.0, 5 at the paper's 1.13. A three-year prospective window will most likely end "inconclusive" unless the true edge is at least as large as published. The simulation in the validation revisions replaces this rough rule once our own return series exists |

### H-09 — Threat model and where real-data runs happen

| | |
|---|---|
| Question | What must the separation withstand, and how is the run zone built? |
| Options | (a) Accident and your own second looks only: a second macOS user, with the conditions listed in the architecture revisions. (b) Also an assistant that works around a rule: a virtual machine or container holding the key, the data and the runner, with no route from the assistant's environment. (c) Convention only |
| **Recommended** | **(b).** Claude Code's documentation says its own file rules and Bash sandbox do not stop a script from reading a file, and names a VM as the strongest separation |
| Consequences | (b) means I never debug against real rows and every real-data run goes through you or a queue. (a) is lighter and adequate only if you are confident the second user's files, volumes and Keychain are unreachable. (c) gives no holdout and no licence protection |

### H-10 — What the assistant may read from real-data runs, and your plan settings

| | |
|---|---|
| Question | Which output tier crosses from the run zone to me? |
| Options | (a) Tier O1 only: summary metrics, daily returns, equity curve, flag counts. (b) Add O2: trade ledger without prices. (c) Add O3: trade ledger with prices |
| **Recommended** | **(a) until the vendor answers in writing. (c) is acceptable under the Kibot or FirstRate licences if one of those is the source** |
| Also needed from you | Which Claude plan you use, and whether the model-training setting is on. Under a consumer plan with training enabled, anything I read may be retained for years. That matters for Alpaca's and Massive's AI clauses |
| Consequences | Under (a), trade-level reconciliation is done by you and the read-only tooling in the run zone, and I see only counts and attributions |

---

## 2. Now settled as defaults (no decision needed unless you object)

| Topic | Default | Basis |
|---|---|---|
| ORB minimum stop distance | None. Trades are rejected only when the stop distance is zero or negative | Paper and both notebooks |
| ORB target on an exact touch | Both readings kept as separate replication specs; the executable spec requires a trade through the level | The authors' two notebooks disagree |
| Participation cap on the fill bar's own volume | Removed everywhere | Look-ahead |
| Order sizing in executable specs | From a price known at the decision, not the fill price | Look-ahead |
| Entry latency with bar data | Two levels: 09:35 open, 09:36 open | One-minute bars cannot resolve seconds |
| Spread | Charged once, through one of two exclusive cost models | Double counting |
| Replication verdict | Explained bridge, with exact agreement required only on fixtures and between the two implementations | Authors' own vendors disagree by large factors |
| "Sealed 2026 holdout" | Renamed a historical implementation check. Only data after a signed freeze counts as prospective | Results to 24 Nov 2026 are public |
| TQQQ spec | Standalone file; never inherits QQQ's | Brief; splits; cost scale |
| ATR stops, futures, overnight-gap trade, continuous stops | Outside the baselines; each needs its own registration | Different strategies |
| Strategy B paper and code versions | Separate files; three volatility-window definitions recorded | Paper, MATLAB and Python disagree |
| Session bounds and early closes | From an exchange calendar; vendor bars after the close are dropped | Authors' chart of one vendor's half-day bars |
| Data cleaning | Calendar and documented conventions only; no outcome-driven repairs | Authors' cleaning rules unpublished |
| Reddit and forums | Manual reading only; you paste link, short excerpt and date. No scraping, no API application | No policy page could be read by automation; user agreement bars collection without permission |
| The "133 / 68 / 11 / 0" claim and the "50–60 trades" attribution | Unverified; not used | Source refused automated access; nothing corroborates it |
| Alpaca's MCP server | Not connected | Exposes trading tools; licence position unclear |
| Engine, roles, model names | Small custom engine; main session, read-only auditor, separate independent implementer, non-assistant runner; no hard-coded model names | Medium, with the role conflict fixed |
| Code-size estimates | Withdrawn | No basis |

---

## 3. Mapping from Medium's decisions

| Medium ID | Status after the High pass |
|---|---|
| D-01 | → H-01, H-02. Option (b) Massive Developer withdrawn |
| D-02 | → H-03. Kibot price and licence now read |
| D-03 | → H-03 |
| D-04 | → H-08 |
| D-05 | → H-08. Participation-cap element removed |
| D-06 | → H-05. "≈1.33× if RN 09-53 applies" replaced by scenarios with separate long and short caps |
| D-07 | → H-10, H-01 |
| D-08 | → H-04, with corrected definitions |
| D-09 | **Withdrawn.** No minimum stop distance in any baseline |
| D-10 | → H-06. The condition "after re-reading the notebook" is met |
| D-11 | Settled: paper files raw, code files adjusted |
| D-12 | **Withdrawn.** Replaced by the reconciliation tree |
| D-13 | → H-04. Option (b) Databento withdrawn |
| D-14 | → H-09 |
| D-15 | **Withdrawn.** Replaced by the freeze-record rule |
| D-16 | Settled: all deferred |
| D-17 | Settled: manual only |
| D-18, D-19 | Settled, with the auditor role split in two |
| D-20 | Superseded by H-09: real data lives in the run zone, not under the research user |
| D-21 | Advisory; unchanged |

## 4. Still unverified after two passes

1. Any Reddit thread content and Reddit's live policy pages.
2. Which Alpaca agreement governs a paper-only login; the first date of Alpaca's free history; whether free historical quotes reach 2016.
3. Any broker's intraday margin rate for TQQQ; Regulation T text.
4. Kibot's data source and bar construction; IQFeed's storage terms.
5. The ORB paper's original code and the SPY paper's Table 1 code; neither is public.
6. Sharpe and trade-count conventions used in both papers.
7. What changed in the September 2025 revisions of both papers.
8. Upload dates of the two videos.
9. TQQQ split dates from ProShares directly (relayed only).
10. Your Claude plan and its training and retention settings.


---
---

<!-- ===== PART 6 OF 6: HIGH_CHANGELOG.md ===== -->

# HIGH_CHANGELOG.md

**High second pass — every substantive change from the Medium package.** Prepared 26 December 2026.

- Medium files are unchanged. Each row names the Medium location, what the High pass says instead, why, and the source.
- Labels: DIRECT (I read the primary text, code or rendered page this pass), AGENT (a research sub-agent read the primary document and returned pinpoints), RELAYED (search snippet or summary), INFERENCE (my reasoning from verified facts).
- V§n refers to `HIGH_SOURCE_AND_CODE_VERIFICATION.md`. Other references: SPEC = `HIGH_STRATEGY_SPEC_CORRECTIONS.md`; ARCH = `HIGH_ARCHITECTURE_AND_VALIDATION_REVISIONS.md`; DATA = `HIGH_DATA_AND_LICENCE_REVIEW.csv`; DEC = `HIGH_OPEN_DECISIONS.md`. Medium files are abbreviated: Report = `DECISION_REVIEW_REPORT.md`; SPEC_AUDIT = `STRATEGY_SPEC_AUDIT.md`; VALIDATION = `VALIDATION_PROTOCOL.md`; ARCH_PROPOSAL = `ARCHITECTURE_PROPOSAL.md`; matrix = `DATA_FEASIBILITY_MATRIX.csv`; D-nn = `OPEN_DECISIONS.md`.
- Type: **Error** (Medium was wrong), **Gap** (Medium missed it or left it unverified), **Refine** (Medium was right in substance; wording or scope tightened).

## A. Margin and TQQQ

| # | Medium location | Change | Type | Why | Source |
|---|---|---|---|---|---|
| A-1 | Report §1, §4; SPEC_AUDIT "A2-regT"; VALIDATION §4; D-06 | "TQQQ day-trade leverage ≈1.33× under FINRA RN 09-53" becomes: long TQQQ 1.33× is an inference from the 75% maintenance rate under the rule in force since 4 June 2026. The buying-power formula Medium cited is repealed | Error (mechanism), Refine (number) | FINRA replaced the day-trading provisions | RN 26-10, published 20 Apr 2026 — DIRECT. V§7 |
| A-2 | Same | Added short-side caps: TQQQ 1.11×, QQQ and SPY 3.33× | Gap | Short maintenance is 30% for ordinary stock and 90% for a 3× fund. Affects A1 and B2 shorts, which Medium left at 4× | RN 09-53 — DIRECT; FINRA interpretations — AGENT; arithmetic — INFERENCE |
| A-3 | Same | Old regime may still apply at some firms until 20 Oct 2027; broker left unresolved; no universal cap stated | Gap | Phase-in is by firm and account | SEC order via Federal Register copy — AGENT |
| A-4 | SPEC_AUDIT A2 | "A2-regT" renamed to margin scenarios; A2 gets a standalone spec | Refine | Regulation T was not the rule relied on and was not read | SPEC §2.4–2.5 |
| A-5 | — | Noted that with a 1.33× cap, the cap and not the 1% risk rule sets TQQQ size on most days | Gap | Changes what A2 tests | INFERENCE |

## B. Power calculation

| # | Medium location | Change | Type | Why | Source |
|---|---|---|---|---|---|
| B-1 | VALIDATION §8.3; Report §1, §7 | The 1.84R daily dispersion is kept but its basis is stated: R in the paper's results is the 1% risk budget, and the figure follows from Table 2 volatility (≈1.83R) | Refine | The ChatGPT audit said the mapping needs equal risk on every trade; under the paper's own unit it does not. Medium never said which unit it used | ORB paper p.5, p.8, p.13 rendered — DIRECT. V§1.1 |
| B-2 | Same | Table relabelled an illustration under independent, normal returns; rounding range of roughly 1,100–1,370 trades shown; simulation-based power on our own returns replaces it later | Refine | Skewed payoff; gross in-sample effect size | ARCH §2.6 |
| B-3 | SPEC_AUDIT | Two R units named separately (`R_budget`, `R_stop`) | Gap | Medium used R for both | SPEC §2.3 |

## C. ORB execution

| # | Medium location | Change | Type | Why | Source |
|---|---|---|---|---|---|
| C-1 | SPEC_AUDIT A1-exec; VALIDATION §4, §10; D-05 | Participation cap `N ≤ κ × V[09:35]` deleted. Realised participation reported after the fact; a prior-sessions median cap only in the account-size stress | Error | The fill bar's volume is unknown when the order is sized | ChatGPT audit 2.3, confirmed by reading Medium's spec |
| C-2 | SPEC_AUDIT A1-exec | Order size no longer computed from `O[09:35]`; uses the 09:34 close or a decision-time quote | Error | The fill price is also unknown at the decision. Not raised by the ChatGPT audit | Own review of Medium's spec |
| C-3 | VALIDATION §4 | "+1 s, +5 s" latency removed for bar data; two levels (09:35 open, 09:36 open) | Error | One-minute bars cannot resolve seconds | ChatGPT audit 2.3 |
| C-4 | VALIDATION §4; SPEC_AUDIT | Spread charged once: two exclusive cost models | Error | Medium could charge the spread in the fill and again as "extra" | ChatGPT audit 2.3 |
| C-5 | SPEC_AUDIT; D-09 | `R_min` removed from every baseline | Error | Not in the paper or either notebook | ORB paper p.5 — DIRECT; notebooks — DIRECT. V§4 |
| C-6 | — | Recorded that both author notebooks mirror the stop to the other side when the entry gaps through the range | Gap | Changes behaviour on gap days; not in the paper | Both notebooks — DIRECT. V§4 |
| C-7 | VALIDATION fixture 8; SPEC_AUDIT | Target-touch rule: the authors' 2025 notebook needs price through the target, the 2026 notebook fills on a touch. Two replication specs kept | Error | Medium cited "the authors' notebook" for touch and separately proposed "touch is not a fill" | Both notebooks — DIRECT. V§4 |
| C-8 | VALIDATION fixtures 3, 5, 8, 9 | One expected output per spec; four fixtures added | Error | Fixtures mixed paper and executable conventions | SPEC §4 |
| C-9 | — | Intended and realised risk recorded per trade | Gap | Fill differs from the sizing price | SPEC §2.2 |
| C-10 | Report §4 | Published dollar figure and Table 2 percentage for QQQ differ slightly ($192,806 is +671%; table says 676%) | Gap | Minor; affects what "match" means | ORB paper p.13 — DIRECT |

## D. Causality ledger

| # | Medium location | Change | Type | Why | Source |
|---|---|---|---|---|---|
| D-1 | VALIDATION §3; ARCH_PROPOSAL §7 | `last_input_ts < decision_ts ≤ fill_ts` replaced by an eight-field event ledger with five assertions | Error | The strict inequality fails a correct run: the 09:34 bar completes at 09:35:00 | ChatGPT audit 2.4; ARCH §2.2 |
| D-2 | SPEC_AUDIT B*-paper | Same-print fills labelled as a separate class and barred from evaluation results | Refine | Paper mode for B fills at the decision's own close | SPY notebook cell 9 — DIRECT |

## E. Time windows

| # | Medium location | Change | Type | Why | Source |
|---|---|---|---|---|---|
| E-1 | Report §7; VALIDATION §9; D-15 | "Sealed window from 2026-01-01" withdrawn. Four labels: published sample; public post-publication; historical implementation check; prospective from the first session after a signed freeze | Error | Medium itself said nothing before the review date is clean | Authors' update with data to 24 Nov 2026 — DIRECT. V§4.1 |
| E-2 | Same | Freeze defined as spec, code, protocol and data contract together; scheduled looks | Gap | Medium's sealed window ran to a "spec-freeze date" only | ARCH §2.4 |

## F. Replication

| # | Medium location | Change | Type | Why | Source |
|---|---|---|---|---|---|
| F-1 | VALIDATION G4; D-12 | Numeric tolerances withdrawn; seven-step reconciliation tree | Error | No basis for the numbers; authors' own vendor runs span about $130k–$620k on the same rules | Data-quality article charts — DIRECT. V§5 |
| F-2 | Report §4 | The article's text range "$226k to $726k" does not match its own chart (about $130k–$620k) | Gap | Medium quoted the text only | Chart images — DIRECT |
| F-3 | Same | Most of the high-low stop vendor spread comes from one vendor's re-download; under the ATR stop a different vendor is the outlier | Gap | Sharpens what "vendor risk" means | Charts — DIRECT |
| F-4 | SOURCE_REGISTER S06, S07 | Neither public ORB notebook is the paper's code; both are TQQQ only; they differ from each other (target default, target test, early closes) | Gap | Medium treated them as one reference | Both notebooks — DIRECT. V§4 |
| F-5 | — | Authors' own update: last year negative for the high-low stop; ten-year Sharpe about 0.7; commission now $0.0035; slippage still not modelled | Gap | Published after Medium's sources; shifts expectations | Substack, 29 Nov 2026 — DIRECT. V§4.1 |

## G. Data and licences

| # | Medium location | Change | Type | Why | Source |
|---|---|---|---|---|---|
| G-1 | D-01 option (b); matrix | Massive Developer removed as a primary source for A. Window is rolling; about 26 Dec 2016 on the review date | Error | Medium's matrix said "from about Dec 2016" yet D-01 offered it for 2016 onward | Massive knowledge-base article — AGENT, spot-checked |
| G-2 | D-13 option (b); matrix | Databento `EQUS.SIP` removed for historical quote checks. Catalogue start 30 June 2025; pre-June-2026 data has known gaps | Error | Medium left the start "not stated" and still proposed it | Databento docs and catalogue — AGENT, spot-checked |
| G-3 | Matrix; unresolved item 4 | Kibot licence read: AI-assisted processing permitted, delivered data kept permanently, aggregate results shareable. Prices updated ($145 for three tickers). Provenance still unknown | Gap | Changes the option set | Kibot licence and order pages — AGENT, spot-checked |
| G-4 | Matrix | FirstRate licence and price read | Gap | — | FirstRate pages — AGENT |
| G-5 | Report §5; ARCH_PROPOSAL §5; D-07 | "Scripts read data, the assistant reads reports" is not treated as compliant by itself. Output tiers O1–O3; trade lists with prices probably remain market data under Alpaca's agreement | Error | The agreement's definition of market data includes derived data | Alpaca Master Agreement, 19 Oct 2026, §1, §9(i), §20(d) — DIRECT. V§10.1 |
| G-6 | Unresolved item 2 | Governing-agreement fork shown from the text (§2(b)); the older Terms and Conditions read in full; paper-only status still open | Gap | — | Both documents — DIRECT |
| G-7 | — | Backtesting by script is "Non-Display Use" and must be within the declared use | Gap | — | Alpaca Master Agreement §1, §6(b) — DIRECT |
| G-8 | — | Alpaca publishes its own MCP server; recommended not to connect it | Gap | In tension with §9(i); also exposes trading | Alpaca docs — AGENT |
| G-9 | Report §5 | "No open 2007–2015 SPY one-minute dataset exists" reworded to "none found in the sources reviewed" | Refine | Cannot prove a negative | ChatGPT audit §4; searches — AGENT |
| G-10 | — | Written vendor clarification added as a gate before any download | Gap | — | ARCH §2.1 |
| G-11 | Report §4 | TQQQ splits listed (five in or after the sample) | Gap | Medium left them unverified | Search results — RELAYED |

## H. Architecture

| # | Medium location | Change | Type | Why | Source |
|---|---|---|---|---|---|
| H-1 | ARCH_PROPOSAL §2 | "Separate OS user … strongest option the docs describe" withdrawn. The docs name a VM; a second OS user is my proposal with conditions | Error | Misattributed | Claude Code docs — AGENT. V§8 |
| H-2 | ARCH_PROPOSAL §5, §6; D-20 | All licensed data, the vendor key and the runner move to a run zone the assistant cannot reach; runner deployed from a reviewed signed tag; allowed dates and candidates enforced there | Error | Same-user storage is a convention; the Bash sandbox does not cover the Keychain or environment by default | Claude Code docs — AGENT |
| H-3 | ARCH_PROPOSAL §6 | `chmod a-w` and JSONL no longer described as immutable; hash chain, signed tags and an external anchor | Error | The owner can undo both | ChatGPT audit §5; ARCH §1.4 |
| H-4 | ARCH_PROPOSAL §3, §4 | Auditor split into a read-only auditor and a separate independent implementer | Error | A role without Bash or write access cannot build or run a second implementation | ChatGPT audit §5 |
| H-5 | ARCH_PROPOSAL §4 | Line-count estimates withdrawn | Error | No basis | ChatGPT audit §5 |
| H-6 | ARCH_PROPOSAL §2 | Hook, subagent, sandbox and data-transmission rows corrected; rows added for managed settings and audit | Refine | Medium understated hooks and overstated subagent scoping | Claude Code docs — AGENT |
| H-7 | — | Threat model added before controls | Gap | Controls had no stated purpose | ARCH §1.1 |

## I. Reddit and the Google summary

| # | Medium location | Change | Type | Why | Source |
|---|---|---|---|---|---|
| I-1 | Report §6; D-17 | Manual-only kept as a temporary default, no longer worded as an established rule. Manual browsing distinguished from systematic collection | Refine | No live policy page could be read | Seven threads and all policy pages refused — AGENT |
| I-2 | Unresolved item 1 | Reddit User Agreement (effective 1 Jul 2026) read through a copy Reddit filed with a state regulator: personal licence; no collection by any means without permission; API needs developer terms. Developer terms not read | Gap | — | New York Attorney General filing — AGENT |
| I-3 | Report §3 | "133 / 68 / 11 / 0" and the "50–60 trades" attribution remain unverified after a second attempt; the LinkedIn and Facebook items are discarded as evidence | Refine | Only a URL slug corroborates the first | AGENT |

## J. Strategy B specifications

| # | Medium location | Change | Type | Why | Source |
|---|---|---|---|---|---|
| J-1 | SPEC_AUDIT B2 | Three volatility windows confirmed: paper 14 returns to t−1; MATLAB 15 to t−1; Python 14 to t−2. Each gets its own spec | Gap | Medium wrote "appears to" | Paper p.15 rendered; notebook cell 7; MATLAB page — DIRECT. V§3 |
| J-2 | SPEC_AUDIT B1; D-10 | VWAP gate confirmed in three public implementations; paper and code versions stay separate; executable specs evaluate both by default | Refine | Medium's condition (re-read the notebook) met | DIRECT |
| J-3 | SPEC_AUDIT shared definitions | Medium's missing-minute rule withdrawn as a silent default; three named options, substitution flagged, strict as registered sensitivity | Error | The brief forbids silent substitution; the code does it implicitly | Notebook cell 7 — DIRECT. SPEC §3.3 |
| J-4 | SPEC_AUDIT | Code behaviours recorded: 13-observation warm-up; 4× size when volatility is undefined; rounding not flooring; $0.35 minimum commission; no slippage; no early-close handling | Gap | Needed for trade-level reconciliation | DIRECT. V§3 |
| J-5 | SPEC_AUDIT B*-paper | Costs follow the paper (commission plus $0.001 slippage, no minimum), not the code | Error | Medium mixed sources | SPY paper p.10 — as cited by Medium; code — DIRECT |
| J-6 | SOURCE_REGISTER S12 | The authors' third SPY implementation adds an overnight-gap trade; outside B0–B2 | Gap | A different strategy | Article page text — DIRECT. V§3.3 |

## K. What did not change

Custom engine; paper and executable specs kept apart; videos are not replications; free is not open; every run is a trial; no universal 50–60 trade rule; CPCV not used; deflated Sharpe as a diagnostic; prompts and hooks are not a security boundary; no broker code; no scraping; no hard-coded model names; the ORB paper's internal inconsistency on TQQQ totals; the absolute-value form of the noise-band formula; Medium's transcript line references.
