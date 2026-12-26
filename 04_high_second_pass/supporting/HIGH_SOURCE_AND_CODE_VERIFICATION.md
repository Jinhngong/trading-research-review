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
