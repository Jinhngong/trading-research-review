# Reviewer B — Strategy B (Noise Area, SPY): source to specification

Read-only audit of specification version 0.6.2, commit `8c2f53c`. 30 December 2026.

**Paths.** Sources are in `<audit scratch folder>/sources` (`paper_B/ssrn-4824172.pdf`, `code_B/`). Specification files are in `<audit scratch folder>/agent_B/repo`.
"p." is the PDF page of the SPY paper. "R-x l.n" is line n of the module in `07_synthetic_prototype/specs/rules/`. SPEC, VAL and DEC are `FINAL_STRATEGY_SPEC_REGISTER.md`, `FINAL_VALIDATION_PROTOCOL.md` and `FINAL_USER_DECISIONS.md` in `06_final_reconciliation/supporting/`.

---

## 1. Verdict

1. The Strategy B files are faithful to the paper and to both public listings on the formulas, the decision times, sizing, costs, window lengths and the Python/MATLAB differences.
2. One statement about the source is wrong and matters: the files say the paper is silent when price is above the band but below VWAP, while the paper's own worked example (Figure 5(b), p.13) shows that state at 13:30 and no new position, so `B1-paper` as written cannot reproduce the paper's example day.
3. That sentence, and the same premise in the text of your decision H-06, should be corrected before S1; which rule is evaluated stays your decision at F0.
4. A second point belongs before R3: the paper's "Trades" are almost certainly orders, not round trips, so the planned comparison with 7,668 would be off by a factor of two.
5. The other findings are labels or small omissions; none changes a formula.

---

## 2. Source-to-specification evidence table

"Label" is what the specification calls the rule. Agreement is between specification and source.

### 2.1 Paper files (`B0-paper`, `B1-paper`, `B2-paper`) and shared definitions

| # | Rule | Source | Specification | Label there | My class | Agrees |
|---|---|---|---|---|---|---|
| 1 | Move = absolute value of close at HH:MM over the 09:30 open, less 1 | p.6 step 1 | R-4.1 l.9 | Source | SOURCE-CORRECT | Yes |
| 2 | Average move = mean over days t−1 to t−14, same minute | p.6 step 2 (sum from i=1, factor 1/14) | R-4.1 l.10; `window: 14` | Source | SOURCE-CORRECT | Yes. Today is excluded |
| 3 | Upper band = max(open, previous close) × (1 + σ); lower = min(...) × (1 − σ) | p.7 steps 3–4 and gap text | R-4.1 l.11–12 | Source | SOURCE-CORRECT | Yes |
| 4 | Band multiplier VM = 1 | pp.21–22, 36 | Not named; the formula has no multiplier | — | SOURCE-CORRECT | Yes, same formula |
| 5 | Close "at HH:MM" = close of the bar that ends at HH:MM | p.7 writes the last close as 16:00, so the paper's stamps mark the end of a bar (INFERENCE) | R-4.1 l.15 | Source | SOURCE-CORRECT | Yes |
| 6 | VWAP from market hours only | p.13 footnote 2 | R-4.1 l.21 | Source | SOURCE-CORRECT | Yes |
| 7 | VWAP on typical price (H+L+C)/3 | Not in the paper (it points to its ref. [5]); both listings | R-4.1 l.13, 21; F-B8 | Fill-in | PROVISIONAL FILL-IN | Yes, honestly labelled |
| 8 | Twelve decisions, 10:00 to 15:30 | p.9 (HH:00 and HH:30), p.21 (first at 10:00) | R-4.1 l.14, 23 | Source | SOURCE-CORRECT | Yes |
| 9 | `B0` entry: long above, short below | p.9 | R-4.2 l.7–11 | Source | SOURCE-CORRECT | Yes |
| 10 | `B0` leaves only by crossing the opposite band, then reverses; else to the close | p.9 | R-4.2 l.9–11 | Source | SOURCE-CORRECT | Yes |
| 11 | `B1`/`B2` stop = max(UB, VWAP) for a long, min(LB, VWAP) for a short | p.13 formulas | R-4.2 l.22 | Source | SOURCE-CORRECT | Yes |
| 12 | Stops tested only at half hours | p.9 last sentence of the exit paragraph; pp.12–13 exits at 14:00 and 13:00 | R-4.1 l.24 | Source, with the p.13 wording named | SOURCE-CORRECT | Yes. See B-06 |
| 13 | `B1`/`B2` entry on the band alone, also when price is below VWAP | Text pp.9 and 36: band only. **Figure 5(b), p.13: no entry in that state at 13:30** | R-4.2 l.20–28; `position_rule` SETTLED | Source; "the paper does not say" | SPECIFICATION DEFECT, USER DECISION REQUIRED (H-06) | **No.** B-01 |
| 14 | Exit first; no same-direction re-entry at that decision | Not in the text. Figure 5(b) at 13:00 agrees | R-4.2 l.24–28; F-B4 | Fill-in | PROVISIONAL FILL-IN | Yes, supported by the figure |
| 15 | Equality gives no signal; an open position is kept in the paper files | Text: "above", "below", "crosses". Listings: strict | R-4.1 l.22; F-B3 | Fill-in | PROVISIONAL FILL-IN | Yes |
| 16 | A reversal is two orders | p.9 says one closes and one opens; order count from the listings | R-4.4 F-B6 | Fill-in | SOURCE-CORRECT | Yes |
| 17 | Fill at the close of the decision bar | Not stated in the paper. Both listings do it. p.25 measures against the open of minute HH:MM | `fixed.fill` SETTLED (B0/B1/B2-paper l.28); R-4.4 l.17 | Settled | CODE-CORRECT, wrong label | **Label no.** B-03 |
| 18 | Final exit at the close | p.9, Figure 2 caption | R-4.1 l.16 | Source | SOURCE-CORRECT | Yes |
| 19 | Shares `floor(A / open)`, 100% of equity | p.10, floor brackets seen on the page image | R-4.3 l.9 | Source | SOURCE-CORRECT | Yes |
| 20 | `B2` shares with min(4, 2%/σd) | p.15 | R-4.3 l.11 | Source | SOURCE-CORRECT | Yes |
| 21 | σd: 14 returns t−1 to t−14, divisor 13 | p.15 | R-4.3 l.11; R-4.9 l.13 | Source | SOURCE-CORRECT | Yes |
| 22 | Daily return = close over previous close | `ret` is not defined on p.15 | R-4.9 l.21 | Disclosed as undefined | PROVISIONAL FILL-IN | Yes |
| 23 | Starting capital $100,000; commission $0.0035; slippage $0.001 a share | p.10 | `fixed`, l.25–27 | Source | SOURCE-CORRECT | Yes |
| 24 | Lower commission tier on about 20% of days | p.24 | SPEC l.579 and §6 item 23 only; not in any B file or module | Missing from the files | SPECIFICATION DEFECT (Low) | **Omitted.** B-05 |
| 25 | Previous close without a dividend step | The paper never mentions dividends | R-4.1 l.19, R-4.8 l.13; `previous_close: raw` SETTLED | "Paper: raw" | PROVISIONAL FILL-IN | **Label no.** B-04 |
| 26 | Which bar is the previous close, and gaps in it | p.7 writes 16:00 | R-4.8; F-B9 | Fill-in, H-16 | PROVISIONAL FILL-IN | Yes |
| 27 | Missing value in the 14-day window | Paper silent | R-4.5; F-B2, F-B11 | Fill-in, H-07 | USER DECISION REQUIRED | Yes, honest |
| 28 | Missing close in the volatility window | Paper silent | R-4.9; F-B10, F-B5 | Fill-in, H-07(b) | USER DECISION REQUIRED | Yes, honest |
| 29 | Missing 09:30 bar; bar missing later in the day | Paper silent | F-B1, F-BX2, F-BX4 | Fill-in, H-15, H-18 | USER DECISION REQUIRED | Yes, honest |
| 30 | Early close: exchange calendar | Paper silent | R-4.4 l.18; F-B7 | Fill-in | PROVISIONAL FILL-IN | Yes, honest |
| 31 | Equity after an unpriced session | Paper silent | R-0.3; F-X1 | Fill-in, H-17 | USER DECISION REQUIRED | Yes, honest |
| 32 | Sample May 2007 to April 2024, IQFeed | p.6 | SPEC l.577 | Source | SOURCE-CORRECT | Yes |

### 2.2 Code files

| # | Rule | Source | Specification | Label there | My class | Agrees |
|---|---|---|---|---|---|---|
| 33 | Signal: beyond band **and** VWAP, else flat, strict | Both listings | R-4.2 l.13–16 | Code | CODE-CORRECT | Yes |
| 34 | Decision rows: minute count divisible by 30 (bars 09:59 to 15:59); 15:59 has no effect | Both | R-4.10 l.57, 67 | Code | CODE-CORRECT | Yes |
| 35 | One-row lag, so the fill is the decision bar's own close | Both | R-4.10 l.59–65 | Code | CODE-CORRECT | Yes |
| 36 | Orders = sum of absolute position changes; a reversal is 2 | Both | R-4.10 l.61, 68 | Code | CODE-CORRECT | Yes |
| 37 | Commission max($0.35, $0.0035 × shares) an order; no slippage; no tier | Both | R-4.4 l.14–15; SPEC l.579 | Code | CODE-CORRECT | Yes |
| 38 | Previous close less the dividend on the ex-date | Both | R-4.8 l.13 | Code | CODE-CORRECT | Yes |
| 39 | 14 rows, 13 accepted on the first tradable day | Python `min_periods=13`; MATLAB `movmean`, first 13 blanked | R-4.4 l.9; R-4.10 l.15, 34 | Code | CODE-CORRECT | Yes |
| 40 | Python volatility: 14 returns t−2 to t−15, divisor 13 | Python | R-4.3 l.13; R-4.9 l.15 | Code | CODE-CORRECT | Yes |
| 41 | MATLAB volatility: 15 returns t−1 to t−15, divisor 14 | MATLAB | R-4.3 l.12; R-4.9 l.14 | Code | CODE-CORRECT | Yes |
| 42 | Undefined volatility gives 4×; on a complete file only on days 15 and 16 | Both | R-4.10 l.17, 32–36 | Code | CODE-CORRECT | Yes. I recomputed the 17-day table |
| 43 | Shares by `round`, not `floor` | Both | R-4.3 l.10, 12, 13 | Code | CODE-CORRECT | Yes |
| 44 | Day skipped: Python if all rows lack σ, MATLAB if the first row does | Both | R-4.10 l.18, 81–94 | Code | CODE-CORRECT | Yes |
| 45 | Bars after 13:00 on a half day are kept | Both filter by clock only | R-4.4 l.18; R-4.10 l.135 | Code | CODE-CORRECT | Yes |
| 46 | `B1-code` = the listing with `full_notional` | Both listings hold the branch; MATLAB comment calls it the paper's initial version | R-4.2 l.18 | Code | CODE-CORRECT | Yes |

### 2.3 Executable files

| # | Rule | Source | Specification | Label there | My class | Agrees |
|---|---|---|---|---|---|---|
| 47 | `.text` = `B1-paper` entry and raw close; `.code` = band-and-VWAP entry and dividend step | As rows 13, 25, 33, 38 | R-4.6 l.8–9; both follow `signal_reading` | Open, H-06 | USER DECISION REQUIRED | Yes, but the premise needs B-01 |
| 48 | Fill at the open one minute after the decision | Not from the paper | R-4.6 l.29–32 | "proxy, not a fill" | PROVISIONAL FILL-IN | Yes, honest |
| 49 | Cost grid, broker margin cap | Not from the paper | SPEC §3, §5 | H-05, H-08 | USER DECISION REQUIRED | Yes, honest |

---

## 3. Findings, most severe first

### B-01 — The paper does show what happens above the band and below VWAP, and it is not what `B1-paper` does

| Field | |
|---|---|
| Files | `B1-paper`, `B2-paper`, `B1-exec.text`, `B2-exec.text` |
| Source | Figure 5(b), p.13, 20 January 2022, with the p.13 text on that example (exit at 13:00, break-even) |
| Specification | R-4.2 l.28 (= SPEC l.625): "The paper does not say what happens". R-4.4 F-B4 row (= SPEC l.663). DEC H-06, l.165 and l.168. `schemas/EVIDENCE_REGISTER.md` l.40 |
| Severity | **High** for what the file claims to be. The effect on results is probably small |
| Class | SPECIFICATION DEFECT (the statement about the source). USER DECISION REQUIRED (which rule, H-06) |
| When | Correct the statement **before S1**. The choice of rule may stay provisional until F0 |

**What the figure shows.** My readings, from the figure enlarged six times (error about $0.05 to $0.10):

| Time | SPY | Upper band | VWAP | State | Chart |
|---|---|---|---|---|---|
| 13:00 | 456.6 | 455.35 | 456.74 | Above band, below VWAP | Long closed |
| 13:30 | 455.55 | 455.23 | 456.65 | **Above band, below VWAP** | **No order** |
| 14:00 | 455.3 | 455.3 | 456.57 | On the band, below VWAP | No order |

The chart has one buy marker (10:00), one sell marker (13:00) and a day return of 0%.

**What `B1-paper` would do.** Flat at 13:30 and above the band: it buys at about 455.55. At 14:00 the stop test fails and it sells at about 455.3. The day would show four orders and about −0.06%, not two orders and 0%. The project's own fixture B-5 confirms this behaviour: six trades on such a day, against none under the code rule. I ran it: 141 expected outputs in five B fixtures, 0 differ.

**What it proves, and what it does not.**
- DIRECT SOURCE FACT: at 13:30 on that day the paper's chart has no entry in this state.
- It supports the half of F-B4 that forbids re-entry at the same decision (13:00).
- It contradicts the consequence that the file states next, that the position "alternates between long and flat every half hour".
- It does not prove the code's rule. Two rules fit the chart: entry only beyond band **and** VWAP, as in both listings, or no new entry until price has been back inside the area. One day cannot separate them.
- Against it: the text describes entry by the band alone (p.9 for the base version, p.36 in general terms). So text and figure do not agree, and that is what the file should say.

**Why it matters for H-06.** DEC tells you that choosing one reading "requires choosing without evidence". There is evidence, and you should have it when you answer. I do not say which answer to give.

**Effect.** More orders than the paper made, so more cost; the sign of the gross result is unknown. In my own random-walk test (no market data, 5,900 days) the state occurred at about one decision in 90, and the band-only rule made 2% to 3% more orders than the code rule. Real markets can differ.

**Correction needed.** Replace "the paper does not say" in the places above with the evidence from p.9, p.36 and Figure 5(b), and say in H-06 that the figure is evidence against the band-only reading. No rule, fixture or program has to change for S1.

### B-02 — The replication target "7,668 trades" is probably a count of orders, not of round trips

| Field | |
|---|---|
| Files | All B paper and code files, through SPEC §4.7 |
| Source | Table 4, p.16 (5,494 and 7,668 trades; 1.3 and 1.8 a day). Tables 5 and 6, pp.19–21: 2,620 "traded days" (p.20). Both listings: `trades_count` adds position changes |
| Specification | SPEC l.788–797 (§4.7); `reports/REPORTING_REQUIREMENTS.md` row 2.7 |
| Severity | Medium |
| Class | SPECIFICATION DEFECT in a replication target; LATER-GATE ITEM |
| When | May wait. Needed before R3 (at F1 step 1, with the report outputs) |
| Evidence | INFERENCE, strong |

The register names one uncertainty: how a reversal was counted. The larger one is missing: whether a "trade" is an order or a round trip.
- `B0` can leave a position only by reversing or at the close. 5,494 over 2,620 traded days is 2.10 a day. As orders, that is one entry and one exit, with a reversal on about 1 day in 20. As round trips, it would need more than one full crossing of the whole area on an average day.
- My random-walk test gives 2.10 to 2.14 orders a traded day for `B0`, and trading on 62% to 70% of days (paper: about 61%).
- The average profit per share in Table 4 ($0.10 and $0.09) fits the paper's total returns if there were about half as many round trips as "trades". This is a rough check.

**Effect.** The rows of the program's `trades` output are round trips. Beside 7,668 a correct replication would show about half and look wrong. Also, the two entry rules differ by only 2% to 3% in orders in my test, less than a change of data vendor may cause. So the count is a weak test of "what the authors ran". Figure 5(b) is a stronger one.

**Correction needed.** Name both units in §4.7 and in row 2.7, and report orders beside round trips.

### B-03 — The fill price in the paper files is labelled as settled, and the paper does not state it

| Field | |
|---|---|
| Files | `B0-paper`, `B1-paper`, `B2-paper` |
| Source | The paper gives no fill price for the backtest. p.25 measures real orders, sent just before minute HH:MM, against the **open** of that minute. Both listings fill at the decision bar's own close |
| Specification | `fixed.fill`, l.28 of each file, `fixed_state: SETTLED`. R-4.4 l.17. Not among the F-B fill-ins and not in the evidence register |
| Severity | Low |
| Class | SPECIFICATION DEFECT (label) |
| When | Before S1, together with B-01: one row in the fill-in list |
| Evidence | CODE FACT, presented as a paper rule |

Effect: usually a cent or less an order, in no fixed direction. It is a fair choice; it needs the label "from the code".

### B-04 — "SETTLED" is defined as a source fact or an accepted rule, and three entries are neither

| Field | |
|---|---|
| Files | `B0-paper`, `B1-paper`, `B2-paper` |
| Specification | Definition: `CONFIGURATION_REGISTER.md` §2, and the closing sentence of "Open settings" in each file. Entries: `fill` (B-03), `position_rule` in `B1-paper` and `B2-paper`, `previous_close: raw` |
| Source | p.7 uses the 16:00 close and the paper never mentions dividends. Both listings subtract them. For `position_rule` see B-01 |
| Severity | Low |
| Class | SPECIFICATION DEFECT (label) |
| When | Before S1, in the same batch |

- DEC, "Not decisions", is the list the definition points to. It holds none of the three.
- In the `-exec.text` files the same `position_rule` and `previous_close` are marked as following the open setting `signal_reading` (H-06). In the paper files they are marked as closed. One rule should not have two labels.
- Effect of the raw close: bands on about four ex-dividend days a year. Small.

### B-05 — The paper's lower commission tier is missing from the file that it affects

| Field | |
|---|---|
| Files | `B2-paper` |
| Source | p.24: on about 20% of days the backtest paid less, because the trailing month passed 300,000 shares ($0.0020 is the example given) |
| Specification | `commission_per_share: 0.0035`, SETTLED; R-4.4 l.14. The tier is named only in SPEC l.579 and §6 item 23, which no rule module carries |
| Severity | Low |
| Class | SPECIFICATION DEFECT (omission in the file). The rule itself cannot be rebuilt from the paper |
| When | One sentence before S1, or at R3 as a replication note |

INFERENCE: the tier can matter only for `B2`. A `B1` account below $0.5 million does not reach 300,000 shares a month. With a flat rate, `B2-paper` pays slightly too much. My estimate is about 1% to 2% of final equity: some 20 to 40 points on a total return of 1,985%.

### B-06 — The half-hour stop is stated as fact; the evidence for it is not listed

Low. SOURCE-CORRECT. May stay as it is at S1. R-4.1 l.24 is right and names the contrary wording. It would be stronger with Figure 5(b): price falls through VWAP about four minutes before 13:00 and the sale is at 13:00. See question 12.

### Not findings

- MATLAB's explanatory fragment uses the unlagged signal: disclosed (R-4.10 l.70).
- Ties exactly on VWAP (IC-71): disclosed as a conflict for you.
- The multiplier VM: equal to 1 in the paper, so nothing is lost.
- The Python notebook and the printed Python listing have the same trading cells. They differ in comments and in the statistics cell, where the notebook's exponent leaves out days without a return. R-4.10 l.75 already names that difference for the printed fragment. It touches no trade.

---

## 4. The twelve questions

**1. Noise Area and the previous 14 sessions.** Right. R-4.1 l.9–10 is p.6, steps 1 and 2. The sum runs from yesterday back to 14 days ago; today is not in it. "Sessions" for the paper's "days" is the natural reading. What to do when one of the 14 lacks a value is not in the paper and is labelled as a fill-in (F-B2, H-07).

**2. Bands, gap adjustment, VWAP.** Right. R-4.1 l.11–12 is p.7, steps 3 and 4. After a gap down the upper band starts from yesterday's close; after a gap up the lower one does. VWAP is not defined in the paper beyond "market hours only" (p.13, footnote 2). The typical price comes from the code and is labelled so (F-B8). The raw previous close is a reading of silence (B-04).

**3. Schedule.** Right. p.9 limits trading to HH:00 and HH:30; p.21 gives 10:00 as the first position. The last useful decision is 15:30, because all positions close at 16:00. The code also reads a signal at 15:59, with no effect; R-4.10 l.67 says so.

**4. `B0`, `B1`, `B2`.**

| | Stop | Size | Paper |
|---|---|---|---|
| `B0` | Opposite band, then reverse | 100% | pp.9–11, Table 1 |
| `B1` | Current band or VWAP, whichever is tighter | 100% | pp.12–14, Table 2 |
| `B2` | As `B1` | 2% target, at most 4× | pp.14–15, Table 3 |

All three are separated correctly. Neither public listing contains `B0`; the files do not claim one.

**5. Paper rules against code.** R-4.4 is right row by row: entry condition, 13 observations on the first day, rounding, commission minimum, no slippage, dividend step, volatility window, handling of undefined volatility. The one weak row is the entry condition: "paper: band only" rests on the text and leaves out Figure 5(b) (B-01).

**6. Equality.** The paper says "above", "below" and "crosses" and does not discuss ties. Strict tests are a fill-in (F-B3) that follows the code. The different effects on an open position are stated correctly (R-4.1 l.22; R-4.4 l.19): code closes, `B0-paper` and `B1-paper` hold. The remaining conflict, IC-71, is disclosed. Exact ties with VWAP should be very rare.

**7. Reversals, exits, re-entry.**

| Point | Origin |
|---|---|
| `B0` reverses at the opposite band | Paper, p.9 |
| `B1` closes at max(UB, VWAP) or min(LB, VWAP) | Paper, p.13 |
| Stop test before entry test | Fill-in F-B4 |
| No same-direction re-entry at the same decision | Fill-in F-B4; Figure 5(b) at 13:00 agrees |
| Re-entry at the **next** decision while still beyond VWAP | Fill-in F-B4; **Figure 5(b) at 13:30 disagrees** |
| `B1` can close a long and open a short at one decision | Follows from the two rules; the code does the same |
| Strict tests, typical price, reversal as two commissions | Fill-ins F-B3, F-B8, F-B6 |
| Fill at the decision bar's close | From the code; **not labelled** (B-03) |

The no-re-entry clause can matter only in the state "beyond the band, not beyond VWAP". In every other case a closed long is already below the band. So the whole of F-B4 comes down to the question that Figure 5(b) shows.

**8. Volatility sizing.** Right. 2% target, cap 4, 14 returns t−1 to t−14, their mean, divisor 13, `floor` (p.15). The paper does not define the daily return; R-4.9 l.21 says so.

**9. Python against MATLAB.** I compared the listings line by line with R-4.10.

| Point | Python | MATLAB | In the specification |
|---|---|---|---|
| Volatility returns | 14, t−2 to t−15 | 15, t−1 to t−15 | Yes |
| Divisor | 13 | 14 | Yes |
| First volatility | Day 17 | Day 17 | Yes |
| Undefined volatility | Explicit test, 4× | `min` ignores it, 4× | Yes |
| Day skipped | All rows lack σ | First row lacks σ | Yes |
| Band window | At least 13 values | First 13 blanked, gaps ignored | Yes |
| Rounding at an exact half | To even | Away from zero | Yes, marked not verified |
| Two dividends on one date | Duplicates the bars | The last one wins | No; needs a data error |
| Missing benchmark day | Would stop with an error | Guarded | Named as untraced (l.71); no effect on trades |

Signal, lag, fills, order count and commission are the same in both.

**10. Dividends, gaps, early closes, warm-up.** Represented correctly.
- Dividends: code files subtract them, paper files do not; label issue in B-04.
- Missing bars and closes: the paper is silent, the code takes the next older row without a record; both are stated.
- Early closes: calendar rule in paper files; code files keep the bars after 13:00.
- Warm-up: 14 sessions for the band, 15 closes for `B2-paper`, 16 sessions for the code. My count agrees with the 17-day table. The paper does not say whether its first trade came in May 2007 or after a warm-up; SPEC §6 item 17 says so.
- One consequence to know: under the provisional settings one unrecovered gap can leave many later sessions without a return. It is disclosed (H-07, H-13, H-17) and is your decision.

**11. Performance figures.** All figures in SPEC §4.7 are attributed to the right version (Tables 1 to 4, pp.11–16). The figures for longer samples in the question section (p.31: 1.35; p.40: 7,964 trades) are correctly kept out. The Python page's figures (79.0%, 2.42) are correctly tied to `B2-code-py` and its short sample. The open point is the unit of "Trades" (B-02).

**12. The half-hour stop.**

| Page | Passage (paraphrase) | Points to |
|---|---|---|
| 2 | Dynamic trailing stops | Neutral |
| 9 | Trading only at HH:00 and HH:30 | Half hour |
| 9 | Stops, too, can be triggered only at half hours | **Half hour, explicit** |
| 9, Fig. 2 | Entry at 10:30 although price had left the area minutes before | Half hour |
| 12 | Upper-band stop closes at 14:00 | Half hour |
| 13 | Closed "as soon as" price crosses the band or VWAP | Continuous |
| 13 | Stop formulas indexed by HH:MM | Neutral |
| 13, Fig. 5(b) | VWAP is crossed about four minutes before 13:00; sale at 13:00 | **Half hour** |
| 34 | The authors' live, modified version updates at high frequency | Another strategy |
| Code | Position changes only on 30-minute rows, in both listings | Half hour |

*Conclusion.* The half-hour reading is well supported. The explicit sentence stands in the section on the base version (p.9), so its use for `B1` rests on that sentence, the example and the code together. The specification states it plainly and names the "as soon as" wording. That is honest, and I would not call it a mere assumption. Continuous stops are listed as a different strategy that needs its own registration (SPEC l.84), which is right.

*The other reading.* More and earlier exits, more orders and cost, a lower share of winning days, smaller worst losses, and more false exits. The direction of the net result cannot be told without data.

---

## 5. Not verified, and limits

- **Nothing was run on market data.** Whether the paper's tables can be reproduced under any reading is unknown.
- **Figure 5(b) was read by measuring pixels** of the embedded image. The 13:30 state is clear: about $0.30 above the band and $1.10 below VWAP. The 14:00 position against the band is too close to call. It is one day.
- **B-02 is an inference.** The random-walk test (`<audit scratch folder>/agent_B/work/sim.py`) has simple assumptions: no drift, five volatility levels, invented volume. Its counts are not estimates for SPY. The number of sessions in the sample, about 4,280, is my approximation.
- The effect sizes in B-03 to B-05 are estimates by hand.
- The authors' code was read, not run. The behaviour of MATLAB and pandas on missing values is from the text of the listings and general knowledge.
- I read the printed listings as saved in the source folder and did not check them against the live pages. The authors' third Python version and their earlier paper on VWAP (ref. [5]) were not in the folder.
- Pages 17–23, 26, 31–41 and 43 were viewed as small images and read in the text layer; the formula and example pages 6–16 were viewed at full size.
- Of the synthetic tests I ran five B fixtures in my own copy. I did not repeat the full test programme.
- One command of mine wrote an empty scratch file to `/tmp`, outside my folder. I deleted it at once. Nothing in the repository copy's specification files, the sources or `<home folder>` was changed.
