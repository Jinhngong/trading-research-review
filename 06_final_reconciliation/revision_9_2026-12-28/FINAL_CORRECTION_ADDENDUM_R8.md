# FINAL_CORRECTION_ADDENDUM_R8.md

**Revision 8 of the final reconciliation package.** Prepared 27 December 2026.

This pass is a targeted audit of two points in revision 7 and nothing else. The first is how the Strategy B code files treat account equity when a session is processed, skipped or absent from the data file. The second is the precision of one statistical statement about a return that spans two sessions. It was documentation and specification work only: no engine code, no fixture files, no fixture runs, no tests, no backtests, no market data, no vendor contact, no purchase. Nothing in the package claims that a fixture, a test or an engine exists or has been run, or that either strategy is profitable.

How to read this file:
- The two corrections have tags `Y1` and `Y2`. The same tag marks every changed passage inside the final files. The letters V, W and X were passed over because they already name settings (`V-consecutive`, `W-substitute`) and a fill-in (F-X1).
- A quoted block is revised text, word for word as it now stands in the named file. The blocks were cut from the files by script.
- This file adds to the seven earlier addenda. Where they differ, this one governs.
- Revision 7 is kept in `revision_7_2026-12-27/`. Earlier copies are in `revision_6_2026-12-27/` back to `revision_1_2026-12-27/`, and `as_issued_2026-12-26/`.
- File short names: SPEC, VAL, CHECK, DEC, ARCH, DATA, REPORT, as in `FINAL_CHANGELOG.md`.

---

## 1. Verdict on revision 7

Both findings of the review are confirmed. Revision 7's direction stands, and no rule for a paper or `-exec` file changes.

| Point | Revision 7 | Verdict | Now |
|---|---|---|---|
| Code-file equity after a skipped day | Said a skipped day "is never written", and that with finite prices only the days before the first trade are skipped | Incomplete, and the second half was wrong. Both listings give every row the starting capital before the loop. A day skipped in the middle of a file leaves that figure in its row, and the next day is sized from it, whatever equity had been reached. Finite prices do not rule a later skip out | Stated in full (Y1) |
| The two skip tests | One table row named both; the equity row said "The same" | The tests are different. Python skips when every `sigma_open` of the day is missing. MATLAB skips when the first row's is. MATLAB can skip a day that Python processes; with finite prices the reverse cannot happen | Set apart, with the cases (Y1) |
| A session processed with unresolved inputs | Covered: the literal figure is kept, labelled, and the session is unpriced elsewhere | Correct, but it did not say that the literal result is written into the equity row and read by the next day | Stated (Y1) |
| A calendar session absent from the file | Covered for the windows and the daily return (rule 2 and B-41 c). Nothing on its equity | Incomplete. An absent session has no row; the next day reads the previous present row. Nothing restarts | Stated (Y1) |
| Variance of a two-session return | "Its variance is `k` times as large"; expected sample variance "15/14"; `σd` "about 3.5% too high on average"; leverage "about 3.4% too low" | Imprecise. The daily return is a simple return, so twice the variance is a first-order value, not an identity. 15/14 is the first-order ratio of expected sample variances. The two percentages were the square root of that ratio and its reciprocal, which are not expected changes in `σd` or in leverage | Derived exactly where that is possible; the two percentages withdrawn (Y2) |
| `V-consecutive` as the recommended setting | Recommended, pending H-07 part (b) | Unaffected. The reason for it is that a two-session return is a different object from a one-session return, and that holds at any size of the effect | Unchanged |

What revision 7 got right and this pass leaves alone: the rule of SPEC §0.3 for paper and `-exec` files, the three parts of H-07, H-17, the index table of the first 17 days, the language-behaviour table, rules 1 to 6 of SPEC §4.10, and the gates.

**The design is still not ready for specification freeze.** Seventeen decisions are open and none is approved. Gate S0 is not passed.

---

## 2. Evidence

### 2.1 What was read in this pass

| # | Source | Type | Document date | Read | Status |
|---|---|---|---|---|---|
| 1 | Python listing printed in the authors' article, <https://concretumgroup.com/python-backtesting-beat-the-market-an-effective-intraday-momentum-strategy-for-the-sp500-etf-spy/> | Public code | Published 23 May 2024, modified 29 October 2024, as recorded in the High pass | 27 December 2026, by me in a browser, from the page's code blocks: the creation of the strategy table, the skip test, the equity lookup, the equity and return assignments, the band-average lines and the reporting lines | AGENT. Static reading; nothing was run |
| 2 | MATLAB listing printed in the authors' article, <https://concretumgroup.com/backtesting-riding-intraday-trends-in-us-markets-using-matlab/> | Public code | Published 13 May 2024, modified 1 June 2024, as recorded in the High pass | 27 December 2026, the same way, for the same lines and the two helper functions (`Rolling_Mean`, `lag_TS`) | AGENT. Static reading; nothing was run |
| 3 | The package at revision 7: the addendum, SPEC, VAL, DEC, ARCH, REPORT, the changelog and the combined file | Project documents | 27 December 2026 | 27 December 2026 | DIRECT |

No paper page, vendor page or documentation page was read again. The language behaviour that the skip tests rest on (a missing value in a comparison, `movmean` with `'omitnan'`, `rolling` with `min_periods`) is as recorded in revision 7 from the vendors' documentation, and carries the same limits.

### 2.2 Evidence table

| Statement | Label | Basis |
|---|---|---|
| Both listings give every row of the strategy table a missing return and the starting capital before the loop | AGENT | Sources 1 and 2; the lines are quoted in §3.1 |
| The Python test skips a day when every `sigma_open` of it is missing; the MATLAB test when the first row's is | AGENT | The two test lines, quoted in §3.1 |
| In both listings the `continue` comes before the sizing, the result and both assignments | AGENT | Order of the lines on each page |
| A processed day writes equity as the previous row's equity plus its net result | AGENT | The assignment lines, quoted in §3.1 |
| A day after a skipped day is sized from the starting capital | INFERENCE | From the three statements above. Nothing was run |
| A session absent from the file has no row, and the next day reads the previous present row | INFERENCE | The table is indexed by `all_days`, which holds only the days present. Nothing was run |
| MATLAB can skip a day that Python processes. With finite prices Python never skips a day that MATLAB processes | INFERENCE | The two tests and the two ways the column is formed. Recomputed on presence and absence alone by the check script |
| In a complete file only days 2 to 14 are skipped | INFERENCE | The index table of revision 7. A complete file is now defined: a bar at every regular minute of every day present, and finite prices |
| A skip after the first processed day is possible with finite prices | INFERENCE | A day whose first bar (MATLAB) or every bar (both) is at a minute of day with fewer than 14 earlier rows. The files of B-58 and B-59 are built that way |
| Whether either loader drops a row whose value is not a finite number; what either loop does with such a value; what MATLAB does with a minute that has fewer than 13 rows in the whole file | NOT VERIFIED | The first as in revision 7. The other two were raised by the independent reader and are inference about run-time behaviour. The fixtures avoid all three |
| The mean and variance of a two-session simple return, and the expected sample variance of a mixed window | INFERENCE | Algebra under the assumptions stated in §4.1. Verified in exact fractions by the check script on an invented distribution. No market data was used |
| The size of the effect on the expected `σd` or the expected leverage | Not stated | It depends on the shape of the return distribution, which the register does not assume |

---

## 3. Y1 — equity in the code files: processed, skipped and absent sessions

### 3.1 What the two listings do

The block below is new in SPEC §4.10. It quotes the lines, sets the two skip tests against each other and describes the three cases.

> **Processed, skipped and absent sessions `[Y1]`.** Both pages were read again on 27 December 2026 for revision 8, for these lines only (AGENT; static reading, nothing was run). Whitespace inside a quoted line is normalised. What follows from the lines is INFERENCE.
>
> Each page prints its code twice: once whole, and once in fragments inside the explanation. The two printings differ in places. The MATLAB fragment of the loop has no skip line, and the Python fragment of the annualised return drops missing values where the whole listing does not. The lines here are from the whole listing, which is the printing this register reads as the code.
>
> | Step | Python | MATLAB |
> |---|---|---|
> | Rows of the strategy table | `strat = pd.DataFrame(index=all_days)`: one row for each day present in the file | `strat.caldt = all_days;` The same |
> | Before the loop | `strat['ret'] = np.nan` and `strat['AUM'] = AUM_0` | `strat.ret = NaN(length(all_days),1);` and `strat.AUM = AUM_0*ones(length(all_days),1);` |
> | Skip test | `if 'sigma_open' in current_day_data.columns and current_day_data['sigma_open'].isna().all():` then `continue` | `if isnan(spy_intra_data.sigma_open(idx(1))); continue; end;` |
> | Equity read | `previous_aum = strat.loc[prev_day, 'AUM']`, where `prev_day = all_days[d-1]` | `strat.AUM(d-1)` |
> | Row written, after the day's result | `strat.loc[current_day, 'AUM'] = previous_aum + net_pnl` and `strat.loc[current_day, 'ret'] = net_pnl / previous_aum` | `strat.ret(d) = net_pnl/strat.AUM(d-1);` and `strat.AUM(d) = strat.AUM(d-1)+net_pnl;` |
>
> - The two skip tests are different. Python skips a day only when every row of it has a missing `sigma_open`. MATLAB skips a day when its first row has a missing `sigma_open`, whatever its other rows hold. The MATLAB line carries the authors' own comment that it is there for the first 14 days.
> - The first half of the Python test is true in the listing as printed: the day groups are formed again after the column is added (`daily_groups = df.groupby('day')` at the head of the backtest block). The loop body also sits inside `if prev_day in daily_groups.groups and current_day in daily_groups.groups:`, which holds for every day taken from the same table.
> - The two `sigma_open` columns are also formed differently (the band-average lines above). In Python a row has a value when at least 13 of the up to 14 earlier rows at the same minute of day hold a move. In MATLAB a row has a value when at least 14 earlier rows exist at that minute and at least one of the last 14 holds a move.
> - A day can therefore be skipped by one listing and processed by the other:
>
> | `sigma_open` on the day, as that listing formed it | Python | MATLAB |
> |---|---|---|
> | Missing on every row | Skipped | Skipped |
> | Missing on the first row, present on some later row | Processed. The signal is zero at the rows where it is missing | Skipped |
> | Present on the first row, missing on some later rows | Processed, the same way | Processed. The signal is zero at the rows where it is missing |
>
> - With finite prices the difference runs one way. Whenever Python skips a day, MATLAB skips it too: a Python row is then missing only where fewer than 14 earlier rows exist at its minute, and the MATLAB row is missing there as well. The reverse does not hold. Example: bar 09:30 is absent on one of the first 14 days. On day 15 the first row is then the 14th row at its minute. MATLAB has no value there and skips day 15. Python has values at the other minutes and processes it.
> - A day that Python skips and MATLAB processes needs moves that are not finite numbers: two of the last 14 at every minute of the day. That case is in the last bullet of this block.
>
> The three cases:
> 1. *Processed.* The row is written after the day's result, whatever the status of the day's inputs: equity as the previous row's equity plus the day's net result, return as that result over the previous row's equity. The next day present reads it.
> 2. *Skipped.* The `continue` comes before the sizing, the result and both assignments. The row keeps what it was given before the loop: a missing return and the starting capital. The next day present reads that row, so it is sized from the starting capital, whatever equity the last processed day had reached. From there the column compounds again.
> 3. *Absent.* A calendar session with no row in the data has no entry in `all_days` and no row in the strategy table. For the next day present, the previous day is the previous entry of the list. Its previous close is that day's last close. Its daily return runs from that close and covers the absent session as well. Both windows count rows and reach one day further back. Its size is read from that day's row as it stands. The absence writes nothing and restarts nothing.
>
> - A complete file has a bar at every regular minute of every day present and finite prices in every kept row. In a complete file the skipped rows are days 2 to 14, and day 15 reads the starting capital from row 14, which is the right figure. Day 1 is not in the loop at all; its row also keeps the starting capital.
> - A skip after the first processed day needs a missing `sigma_open` in the form the listing tests. With finite prices it happens where a minute of day has fewer than 14 earlier rows: MATLAB skips a day whose first bar is at such a minute, and both listings skip a day that has bars only at such minutes (fixtures B-58 and B-59). Revision 7 said that with finite prices the listing skips only the days before its first trade. Finite prices alone do not ensure that.
> - A skipped row is left out of the listings' return statistics wherever those drop missing values (`dropna()`; `'omitmissing'`), and is not counted as a zero there. The annualised return of both whole listings is different: its exponent counts every row (`252 / len(strat['ret'])`; `252/length(all_days)`), so a skipped row, and day 1, count as days in it. The equity column, which both listings plot and take the maximum drawdown from, holds the starting capital in a skipped row.
> - After a skip in the middle of a file the listing's own two measures stop agreeing. The product of the recorded returns goes on compounding across the skipped row. The equity column starts again from the starting capital. The reporting lines were read for these points only.
> - NOT VERIFIED, and outside the three cases. First, a value that is not a finite number in a row the loop reads: in MATLAB a missing first open would give a missing share count, and so a missing result and a missing equity that every later row inherits; in Python the rounding step may fail instead. Second, a minute of day with fewer than 13 rows in the whole file: MATLAB's blanking line `y(1:window-1) = NaN;` would lengthen the result, and the assignment after it may stop with an error. No fixture is specified for either, and the fixtures of VAL §2 avoid both.

The two rows of the code table above it now read:

> | Point | Python | MATLAB |
> |---|---|---|
> | A day is skipped `[Y1]` | Only if every row of the day has a missing `sigma_open`. The `continue` comes before the sizing, the result and the equity update | If the first row of the day has a missing `sigma_open`, whatever the other rows hold. The `continue` likewise comes before the sizing, the result and the equity update. The two tests are different |
> | Equity `[U3]` `[Y1]` | Every row is given `AUM_0` and a missing return before the loop. A processed day is sized from the previous row and writes its own row at the end. A skipped day writes nothing, so its row keeps `AUM_0` | The same, with `strat.AUM(d-1)`. The lines are in the table of processed, skipped and absent sessions below |

### 3.2 The exact difference between the Python and MATLAB skip tests

| | Python | MATLAB |
|---|---|---|
| The test | Every `sigma_open` of the day is missing | The `sigma_open` of the day's first row is missing |
| What the rest of the day's rows hold | Decides it: one value on any row means the day is processed | Irrelevant |
| How a row of `sigma_open` gets a value | At least 13 of the up to 14 earlier rows at that minute of day hold a move | At least 14 earlier rows exist at that minute, and at least one of the last 14 holds a move |
| What is bypassed when the test is true | The sizing, the result, the equity and return assignments, and the benchmark return for the day | The same |
| What the row keeps | A missing return and the starting capital | The same |

- A day whose first row has no `sigma_open` and whose later rows have one is skipped by MATLAB and processed by Python. With finite prices that happens when the day's first bar is at a minute of day with fewer than 14 earlier rows. The plainest case: bar 09:30 absent on one of the first 14 days makes MATLAB skip day 15 and first trade on day 16, while Python trades on day 15.
- With finite prices the reverse cannot happen: where every Python row is missing, the MATLAB first row is missing too. It would take moves that are not finite numbers, and what the listings do with those is not verified.
- On a complete file (a bar at every regular minute of every day present, finite prices) the two agree: days 2 to 14 are skipped and day 15 is the first processed day in both.
- The register does not make the two agree. Each code file keeps its own test.

### 3.3 The corrected treatment

SPEC §0.3, the paragraph on code files:

> **Code files `[Y1]`.** The rule above is not applied to a code file's own arithmetic. It decides only how a code file's sessions count outside the reconciliation table. The Strategy B code files reproduce the listings' equity arithmetic for that table. Both listings were read again for revision 8; the lines are in §4.10.
> - Before the loop both listings give every row a missing return and the starting capital. A processed day is sized from the equity in the previous row and writes its own row after its result.
> - Three situations are kept apart. A processed day writes its row, whatever the status of its inputs, and the next day reads it. A day the listing skips keeps the starting capital in its row, so the day after it is sized from the starting capital, even when the last processed day had reached a different equity. A calendar session absent from the file has no row, and the day after it reads the row of the previous day present.
> - The two listings skip on different tests: Python when every `sigma_open` of the day is missing, MATLAB when the first one is.
> - In a complete file (§4.10) the skipped rows are days 2 to 14, before the first processed day, where the starting capital is the right figure. Revision 7 said that with finite prices no other day is skipped. That was too strong (§4.10).
> - Outside the reconciliation table the cases are handled by rule 7 of §4.10. A session with `literal_input_status = unresolved`, a day skipped after the first processed day, and a session absent other than by a verified market fact are unpriced. Rules 3 and 4 above then decide how the later sessions of the run count. No literal figure is changed, and none is replaced by the rule of this section.

SPEC §4.10, rule 7:

> 7. Equity `[U3]` `[Y1]`. FILL-IN F-B12 for everything outside the reconciliation table. Pending your decision H-17. Not approved. A code file keeps the listing's equity arithmetic as it is, in all three cases above, and the rule of §0.3 is never put in its place. For each calendar session the engine records `literal_row`: `processed`, `skipped`, `absent`, or `not_in_loop` for the first day of the file, which neither loop visits. For a processed day it records `literal_aum_source`: `written` when the row its size was read from had been written by a processed day, `unwritten` when that row still held the starting capital.
>
> | Case | In the reconciliation table: the literal output, unchanged | For every other purpose |
> |---|---|---|
> | A. Processed, with `literal_input_status = unresolved` | The literal result and the equity it wrote, labelled "literal, inputs unresolved" (rule 3). Later days are sized from that equity, directly or through the rows written after it. They keep their literal figures, labelled "literal, equity from an unresolved session" | The session is unpriced (rule 4). Rules 3 and 4 of §0.3 apply to every later session of the run |
> | B. Skipped | The row with a missing return and the starting capital. The next day present is sized from the starting capital. When a processed day lies before the skipped one, that next day and the days after it are labelled "literal, equity restarted after a skipped row" | Before the first processed day: a warm-up day, outside the sample; nothing follows from it. After the first processed day: the listing gives the session no return and records no zero, so the register records none either. Flag `literal_skipped_row`; the session is unpriced, whether its inputs are `resolved` or `unresolved`, and with `unresolved` it carries `literal_input_unresolved` as well. Rules 3 and 4 of §0.3 apply to every later session of the run, because after the restart the listing holds no compounded equity |
> | C. Absent from the file | No row. The days after it keep their literal figures, which pass over it as described above | Absent other than by a verified market fact: the absent session has `literal_input_status = unresolved`. After the first processed day it is unpriced, `literal_input_unresolved`; before it, it is a warm-up day. Either way every processed session whose literal calculation used or passed over it is `unresolved` and unpriced (rule 2), and rules 3 and 4 of §0.3 apply to the rest of the run. Absent because no trade printed in the whole session, with the evidence §4.8 case 5 asks for: `resolved`, and a zero by a verified fact (§2.7). The sessions that pass over it are `resolved`, and their literal figures stand as code behaviour (rule 6) |
>
> - The right-hand column never changes a literal figure and never supplies one. It decides only whether a session counts as priced.
> - No figure from the reconciliation table is used as a share count, a result or a return in any other output for a session that the right-hand column leaves unpriced.
> - Rules 3 and 4 of §0.3 reach a later session only if its own `literal_input_status` is `resolved`. With `unresolved` it is unpriced under rule 4 of this section, whatever else applies.
> - "No verified cause" in rule 2 means no verified market fact. An absence whose cause is known but is not a market fact, such as a confirmed vendor outage, is class `G-data` (§2.5) and stays `unresolved`.
> - The labels follow the literal equity. A restart ends the label "equity from an unresolved session", because the equity read after it no longer contains that result. The right-hand column does not follow it: under §0.3 the status stays `unknown` to the end of the run.

SPEC §4.4, the fill-in table:

> | # | Point | Rule used |
> |---|---|---|
> | F-B12 | Code files only. How a session counts outside the reconciliation table: a processed day with unresolved inputs, a day the listing skips, a session absent from the file | Literal figures unchanged. A day skipped after the first processed day has no recorded return; rules 3 and 4 of §0.3 decide the later sessions, §4.10 rule 7 `[Y1]` |

In short:

| Case | Row in the listing's table | Equity in that row | What the next day present reads | Outside the reconciliation table |
|---|---|---|---|---|
| A. Processed, inputs unresolved | Yes, written | The previous row's equity plus the literal net result | That written equity | The session is unpriced. Later sessions are zeros only if no position would be opened at any equity; otherwise `equity_unknown` |
| B. Skipped | Yes, never written | The starting capital, as given before the loop; the return is missing | The starting capital | Before the first processed day: warm-up. After it: no recorded return, `literal_skipped_row`; later sessions as in A |
| C. Absent from the file | No row | — | The row of the previous day present, as it stands | Absent other than by a verified market fact: unpriced (a warm-up day if before the first processed day), with the processed sessions that pass over it; later sessions as in A. Verified no-trade session: a zero by a verified fact, and the literal figures stand |

Two things are kept apart throughout. The reconciliation table holds exactly what the listing would print, including the restart after a skipped row. Every other output asks only whether a session counts as priced, and never borrows a figure from that table for a session that does not.

### 3.4 What is new as a rule, and whose decision it is

- The description of the three cases is a reading of the code. It is not a choice.
- The right-hand column of rule 7 is a fill-in, F-B12. For cases A and C it applies rules that revision 6 and revision 7 already wrote (rules 2 to 4 of §4.10 and §0.3). For case B after the first processed day it is new: the listing gives such a day no return, so the register records none, and it does not enter a zero that the listing itself does not record.
- It waits on H-17, like the rest of the equity rule, and it is not approved. It is not part of H-17's question (a): a yes to (a) does not approve it. The row added to H-17 asks for your own confirmation of it.

---

## 4. Y2 — the variance of a return that spans two sessions

### 4.1 The derivation

The daily return is a simple return, `ret[s] = DC[s] / DC[s − 1] − 1`. That definition is unchanged. A return that spans two sessions is therefore `R = (1 + r1)(1 + r2) − 1 = r1 + r2 + r1·r2`.

Assume `r1` and `r2` are independent, each with mean `m` and variance `v`. Write `X = 1 + r`, so `E[X] = 1 + m` and `E[X²] = (1 + m)² + v`.

- Mean: `E[R] = E[X1]·E[X2] − 1 = (1 + m)² − 1 = 2m + m²`.
- Variance: `Var[R] = E[X1²]·E[X2²] − (E[X1]·E[X2])² = ((1 + m)² + v)² − (1 + m)⁴ = 2v(1 + m)² + v²`.
- Over `k` sessions: `((1 + m)² + v)^k − (1 + m)^(2k)`.

What that needs:

| Assumption | Needed? |
|---|---|
| Independence of the two one-session returns | Yes. More exactly, the levels and the squares must both multiply in expectation. Returns that are merely uncorrelated give the mean and not the variance |
| The same mean and variance in both sessions | Yes, as written. With different moments the same steps give a longer expression |
| A particular distribution (normal, symmetric) | No |
| Zero mean | No. It is needed only to reduce `2v(1 + m)² + v²` to `2v + v²` |
| Small returns | No for the formula. Yes to drop `v²` and reach `2v` |

So "twice the variance" is exact for the sum `r1 + r2`, which is what a log return would add up to. For the simple return the strategy uses it is a first-order statement.

Now the window. Take 14 independent observations: 13 one-session returns and one two-session return. For independent observations with means `μi` and variances `σi²`, the expected sample variance with divisor `n − 1` is the average of the `σi²` plus the sum of squared deviations of the `μi` from their own average, over `n − 1`. Here the second part is `(m + m²)² / 14`. So:

- `E[S²] = [13v + 2v(1 + m)² + v² + (m + m²)²] / 14`.
- At zero mean: `v(15 + v) / 14`.
- As a ratio to `v`: `15/14 + [4m + 2m² + v + (m + m²)² / v] / 14`.

15/14 is the first-order term. The bracket is small when the daily mean and variance are small beside 1 and the mean is small beside the standard deviation. I put no number on it, because that would take data.

Last, the step revision 7 took and should not have. `σd` is the square root of the sample variance. The expected value of a square root is below the square root of the expected value, by an amount that depends on the shape of the distribution of returns. `√(15/14) − 1` is 3.5%, and `1 − √(14/15)` is 3.4%. Those are the figures revision 7 printed. They are the change in the root of the expected variance and its reciprocal. They are not the expected change in `σd`, and not the expected change in the leverage `0.02 / σd`, which is a different function again and is cut off by the cap. The exact expected changes cannot be stated without assuming a distribution, so the register no longer states any.

The independence assumption itself is not supported by anything in the package. The second session in question is one in which nothing printed. Whether its unseen return behaves like any other session's is not known.

### 4.2 The text as it now reads

SPEC §4.9, under "Why `V-consecutive`":

> - A return over `k` sessions is not a draw from the same distribution as a one-session return. The returns here are simple returns, so a two-session return is `(1 + r1)(1 + r2) − 1`. That is `r1 + r2 + r1·r2`, and not the sum `[Y2]`.
> - Assume, as revision 7 did, that `r1` and `r2` are independent with the same variance `v`, and give them the same mean `m`. That is an assumption about a session in which nothing printed, and nothing here supports it. Revision 7 did not say that it also treated the two-session return as a sum and the mean as zero. Under the assumption the two-session return has mean `2m + m²` and variance exactly `2v(1 + m)² + v²`. For `k` sessions the variance is `((1 + m)² + v)^k − (1 + m)^(2k)`. Independence and equal first two moments are enough. Uncorrelated returns are not: the variance needs the expectation of `(1 + r1)²(1 + r2)²` to factor. No particular distribution is needed, and no zero mean. The variance equals `2v`, or `k·v`, only to first order: at zero mean and with every term in `v²` and above dropped `[Y2]`.
> - A sample standard deviation over a mixture of the two horizons estimates neither. Take one such two-session return among the 14, the other 13 being one-session returns, all independent. The expected sample variance, with divisor 13, is exactly `[13v + 2v(1 + m)² + v² + (m + m²)²] / 14`. At zero mean that is `v(15 + v) / 14`. Its ratio to `v` is 15/14 to first order. The terms left out, each over 14, are `4m + 2m²`, `v`, and `(m + m²)² / v`. They are small when the daily mean and variance are small beside 1 and the mean is small beside the standard deviation. This register puts no figure on them: that would take data `[Y2]`.
> - That is a statement about the expected sample variance. It is not the expected `σd`. The expected value of a square root lies below the square root of the expected value, and by how much depends on the shape of the return distribution, which this register does not assume. The expected leverage `0.02 / σd` is a different quantity again, and the cap makes it depend on the level of volatility. Revision 7 said `σd` would be "about 3.5% too high on average" and the leverage "about 3.4% too low". Those figures were `√(15/14)` and its reciprocal. They indicate the scale of the effect. They are not expected changes, and they are withdrawn as stated `[Y2]`.
> - In any one window the error can be far larger and of either sign, because one observation carries two sessions' movement. No data was used for any of this (INFERENCE; algebra under the stated assumptions).

One sentence was added to the bullet on `V-scaled`:

> - `V-scaled` would need the assumption that variance grows in proportion to the number of sessions, across a session in which nothing printed. The paper does not make it. For simple returns it holds only to first order, even when returns are independent `[Y2]`. The figure would also no longer be the paper's: the mean `μ` in the formula grows with `k` and not with its square root. It would be a `new_hypothesis` (§0.1).

### 4.3 What changes and what does not

- Withdrawn: "its variance is `k` times as large" as an identity; "15/14" as an exact ratio; "`σd` is about 3.5% too high on average"; "the leverage about 3.4% too low".
- Kept: the simple-return definition; the rule `V-consecutive` and its status as the one registered setting; `V-span` and `V-scaled` listed and not registered; every status, reach and fixture of the volatility window; H-07 part (b), pending.
- The recommendation does not rest on the size of the effect. It rests on the paper's own indexing of 14 one-day returns and on the fact that a return over two sessions is a different quantity. No performance figure was consulted, and none exists.

---

## 5. Fixture specifications

These are specifications. No fixture file exists and none has been executed. All six are new rows of VAL §2; B-55 was amended in one clause.

The input files of B-58 and B-59 stay inside what the listings' own loaders keep: regular minutes only, finite prices throughout, and a gap class for every absent bar. A skip after the first processed day is produced by a day whose bars sit at a minute with fewer than 14 earlier rows. The first draft of these rows used a minute seen on no earlier day; the independent reader showed that such a file may not run in MATLAB at all, and the rows were rebuilt.

| Asked for | Row |
|---|---|
| 1. Python: equity different from `AUM_0`, then a day skipped because every `sigma_open` is missing, then a day sized from `AUM_0` | B-58 |
| 2. MATLAB: the same, skipped because the first `sigma_open` is missing | B-59, which also gives two files on which the two listings differ |
| 3. Python: a session processed despite unresolved inputs; its literal result updates equity; the next session uses the updated value | B-60 |
| 4. MATLAB: the same | B-61 |
| 5. A calendar session absent from `all_days`: the previous-day lookup, the daily return, the input status and the equity of the next present session | B-62 |
| 6. The literal output beside the research-quality output, for each case | B-63 |

> | # | Situation | What differs by spec |
> |---|---|---|
> | B-58 | Python code files. A synthetic file of 20 days with finite prices throughout. Bar 12:49 is absent on days 3 to 6. Day 18 holds one bar only, at 12:49. Every other day has every regular minute. In the fixture's gap-class table every absent bar is a verified market fact: `G-notrade` on days 3 to 6, and a halt record on each side of the one bar of day 18. The prices are set so that days 15 to 17 trade and leave an equity `E17`, different from `AUM_0`, in row 17 | On day 18 minute 12:49 has 13 earlier rows, of which 12 hold a move. The only `sigma_open` of day 18 is therefore missing, and the day is skipped. On days 15 to 17 `sigma_open` is missing at 12:49 only, which is not a decision minute. The strategy table has rows for days 1 to 20. Rows 1 to 14 and row 18 are never written: each holds a missing return and `AUM_0`. Day 15 is sized from `AUM_0` (row 14), and days 16 and 17 from rows 15 and 16. Day 19 is sized from `AUM_0` (row 18), not from `E17`. Its return is its net result over `AUM_0`, and row 19 holds `AUM_0` plus that result. Day 20 is sized from row 19. `literal_row`: `not_in_loop` for day 1; `skipped` for days 2 to 14 and 18; `processed` for 15 to 17, 19 and 20. `literal_aum_source`: `unwritten` for 15 and 19; `written` for 16, 17 and 20. Days 19 and 20 carry "literal, equity restarted after a skipped row". `literal_input_status` is `resolved` on every day, because every absence is a verified market fact. No literal figure depends on it `[Y1]` |
> | B-59 | MATLAB code files. (i) The file of B-58. (ii) The same file, except that day 18 has every regular bar from 12:49 to 15:59 and none before 12:49, under a halt record. (iii) A complete file, except that bar 09:30 is absent on day 7 by a verified market fact | (i) The first row of day 18 is the 14th row at its minute, so its `sigma_open` is missing and day 18 is skipped. `strat.AUM(18)` stays at `AUM_0` and `strat.ret(18)` stays missing. Day 19 is sized from `strat.AUM(18)`, which is `AUM_0`, not from `strat.AUM(17)`. Fields and labels as B-58. (ii) MATLAB skips day 18 again, with the same outputs: only the first row is tested. The Python code file, given file (ii), processes day 18, because the rows after 12:49 have a `sigma_open`. Its signal is zero at 12:49, row 18 is written as row 17's equity plus the day's net result, and day 19 is sized from row 18. (iii) On day 15 the 09:30 row is the 14th at its minute. MATLAB skips day 15 and first processes day 16, sized from `AUM_0`; `literal_row` is `skipped` for days 2 to 15. Python processes day 15, with a zero signal at 09:30. The two code files differ on files (ii) and (iii), and the fixture is to state both results `[Y1]` |
> | B-60 | Python code files. Days 15 to 17 are processed, with equity `E17` in row 17. Day 18 has `literal_input_status = unresolved` and a `sigma_open` on at least one row. Day 19 has `resolved` (the arrangement of B-55) | Day 18 is processed. Its literal net result is computed. Row 18 holds `E17` plus that result, and its return is that result over `E17`. Day 19 is sized from row 18. `literal_row = processed` and `literal_aum_source = written` for days 18 and 19. Reconciliation table: day 18 "literal, inputs unresolved"; day 19 "literal, equity from an unresolved session" `[Y1]` |
> | B-61 | MATLAB code files. As B-60, with the `sigma_open` of the first row of day 18 present | As B-60: `strat.AUM(18) = strat.AUM(17) +` the literal net result, `strat.ret(18)` is that result over `strat.AUM(17)`, and day 19 is sized from `strat.AUM(18)` `[Y1]` |
> | B-62 | Code files, both languages. Day `s − 1` is processed and leaves equity `E`. Calendar session `s` has no row in the file: (a) with class `G-data` or no class; (b) because no trade printed in the whole session, with evidence for every regular minute (B-42). The next day present is `s + 1` | `all_days` has no entry for `s`, and the strategy table has no row for it: `literal_row = absent`. For `s + 1`: the previous day is `s − 1`; the previous close is the last close of `s − 1`; the daily return is the close of `s + 1` over the close of `s − 1`, less one, and covers two sessions; the band and volatility windows count rows and reach one day further back; the size is read from row `s − 1`, equity `E`, with `literal_aum_source = written`. Nothing restarts. (a) `literal_input_status = unresolved` for `s`, for `s + 1` to `s + 14`, and to `s + 16` in the `B2` code files (B-41 c). (b) `resolved` `[Y1]` |
> | B-63 | B-58 to B-62 again, each with two expected outputs side by side: the reconciliation table, and every other output of the code file. The second depends on H-17 and F-B12. The first does not | B-58, and files (i) and (ii) of B-59 under MATLAB. Reconciliation: row 18 with a missing return and `AUM_0`; day 19 with its literal figures, sized from `AUM_0`; day 20 sized from row 19. Elsewhere: day 18 has no recorded return, flag `literal_skipped_row`; days 19 and 20, whose own inputs are `resolved`, are zeros if no position would be opened at any equity and otherwise carry `equity_unknown`; the cell is `incomplete`. File (ii) of B-59 under Python, and file (iii) under both: no session is unpriced, and the two outputs agree. B-60 and B-61. Reconciliation: every literal figure, labelled. Elsewhere: day 18 unpriced, `literal_input_unresolved`; days 19 and 20 fall under rules 3 and 4 of SPEC §0.3, a zero only if no position would be opened at any equity. B-62 (a). Reconciliation: no row for `s`; literal figures for the later days. Elsewhere: `s` and the sessions that pass over it are unpriced, and the sessions after those fall under rules 3 and 4 of SPEC §0.3. B-62 (b): the two outputs agree, with `s` a zero by a verified fact. In every case a later session whose own `literal_input_status` is `unresolved` is unpriced, whatever else applies. In no case does a literal figure change. In no case does another output hold a share count, a result or a return taken from the reconciliation table for an unpriced session `[Y1]` |

The amended row:

> | # | Situation | What differs by spec |
> |---|---|---|
> | B-55 | Code files. Session 2 has `literal_input_status = unresolved`; session 3 has `resolved`. Separately, a complete file of 17 days | First: both are sessions of the run that the listing processes. Session 3 keeps its literal figure, sized from the equity that session 2's literal result wrote (B-60, B-61) `[Y1]`, in the reconciliation table only, labelled "literal, equity from an unresolved session"; for every other purpose rules 3 and 4 of SPEC §0.3 apply to it. Second: days 2 to 14 are skipped and never written; day 15 is sized from the starting capital, as in both listings; in the two `B2` code files days 15 and 16 size at 4× and day 17 from `σd` (SPEC §4.10) `[U3]` `[U4]` |

The assertion that goes with them, VAL §3:

> 21. Every calendar session of a Strategy B code file carries `literal_row`, which is `not_in_loop` for the first day of the file, and every processed day carries `literal_aum_source`. The literal equity follows the listing in every case: a processed day's row is written, a skipped day's row keeps the starting capital, an absent session has no row. The rule of SPEC §0.3 is never put in place of that arithmetic, and no figure of the reconciliation table appears in another output for a session that SPEC §4.10 rule 7 leaves unpriced. The literal equity column is not `A`: "never reset" in assertion 19 is about `A`, and the restart after a skipped row exists in the reconciliation table only `[Y1]`.

---

## 6. Other revised passages

VAL §8.5, two sentences:

> A session has no recorded return when its outcome exists in the market but cannot be priced from the data held: flags `execution_unobservable` and `data_quality_unresolved` (SPEC §2.5, SPEC §2.6, SPEC §2.7, SPEC §4.5, SPEC §4.8, SPEC §4.9) and, for a code file, `literal_input_unresolved` (SPEC §4.10) `[Q3]`. A code-file day that the listing skips after its first processed day has no return in the listing either. It is counted the same way, flagged `literal_skipped_row` (SPEC §4.10 rule 7) `[Y1]`. A session that would open a position and cannot be sized, because an earlier session is unpriced, carries `equity_unknown` (SPEC §0.3) `[U3]`. These are called *unpriced sessions* here.
> - A number is not completeness. A code file passes over a gap without knowing its cause and still produces a return (SPEC §4.10). That session is unpriced here, flagged `literal_input_unresolved`. Its literal figure appears only in the source-reconciliation table, labelled. A day that a listing skips after its first processed day has no return at all in the listing. It is unpriced here as well, flagged `literal_skipped_row`, and the listing's restart of its equity column at the starting capital is reproduced in the reconciliation table only (SPEC §4.10 rule 7) `[Y1]`.

ARCH §6:

> | Field | Meaning |
> |---|---|
> | `literal_input_status` | Strategy B code files, once per session: `resolved` or `unresolved`, with the observation that decided it (SPEC §4.10) `[Q3]` |
> | `literal_row`, `literal_aum_source` | Strategy B code files. `literal_row`, once per calendar session: `processed`, `skipped`, `absent`, or `not_in_loop` for the first day of the file, as the listing treated it. `literal_aum_source`, for each processed day: `written` if the row its size was read from had been written by a processed day, `unwritten` if that row still held the starting capital (SPEC §4.10 rule 7) `[Y1]` |
> | `flags` | `ambiguous_bar`, `filled_through_stop`, `skipped_through_stop`, `no_order_zero_risk`, `no_order_halt`, `execution_unobservable`, `entry_expired_no_print`, `data_quality_unresolved`, `exit_after_halt`, `exit_ref_delayed`, `carried_through_halt`, `carried_through_notrade`, `decision_price_carried`, `scheduled_exit_carried`, `no_trade_opening_verified`, `pc_carried`, `no_trade_pc_undefined`, `band_undefined_market_fact`, `closed_band_undefined`, `held_band_undefined`, `no_trade_vol_undefined`, `literal_input_unresolved`, `literal_skipped_row`, `equity_unknown`, `recovered_second_source`, `scheduled_exit_approx`, `short_restriction`, `cap_bound` `[C1]` `[C2]` `[C3]` `[D3]` `[J3]` `[K3]` `[P1]` `[P2]` `[Q1]` `[Q2]` `[Q3]` `[U2]` `[U3]` `[Y1]` |

DEC, H-17:

> | | |
> |---|---|
> | Research resolves | Every share count is computed from the equity at the previous session's close, in both papers and in every file (`FINAL_STRATEGY_SPEC_REGISTER.md` §2.3, §4.3). After a session with no recorded return that equity is unknown, and no paper gives a rule. Both public Strategy B listings give every row the starting capital before their loop, and a day the loop skips keeps it. The day after a skipped day is therefore sized from the starting capital, whatever the equity before it. In a complete file that happens only before the first trade; a later skip would restart the equity column (read 27 December 2026; sentence corrected in revision 8 `[Y1]`). The result per share, the `B2` leverage term and the term that sets the Strategy A size do not depend on equity. The share count, the dollar result and the return do `[U3]` |
> | Added in revision 8 | Code files keep the listings' equity arithmetic in the reconciliation table in every case: a processed day writes its row, a skipped day leaves the starting capital in its row, and a session absent from the file has no row (`FINAL_STRATEGY_SPEC_REGISTER.md` §4.10, rule 7). That is a reading of the code and needs no decision. How those sessions count outside that table is a fill-in, F-B12: a session with unresolved inputs, a day the listing skips after its first processed day, and a session absent other than by a verified market fact have no recorded return, and every later session of that code file is a zero under rule 3 of §0.3 or unpriced under rule 4. F-B12 is not part of question (a), and a yes to (a) does not approve it. It needs your own confirmation: **do the code files count this way outside the reconciliation table?** Not approved `[Y1]` |

SPEC §4.10, the sentence above the index table, and SPEC §6, item 18:

> **The first 17 days of a complete file `[U4]`.** Day `k` is the `k`-th day present in the file. A complete file, here and in §0.3, has a bar at every regular minute of every day present and finite prices in every kept row `[Y1]`. For the last two columns `history_start` is day 1. Python counts `d` from 0 and its slices leave out the end; MATLAB counts `d` from 1 and its ranges include both ends.
>
> | # | Item | Needs |
> |---|---|---|
> | 18 | Account equity `A` after a session with no recorded return, in A and B. Found in revision 6; the rule is now written in §0.3 (F-X1) `[U3]`. For code files, how skipped and absent sessions count outside the reconciliation table is F-B12, §4.10 rule 7 `[Y1]` | Your decision H-17. Not approved. It blocks gate S0: `A` is part of every spec file, and no engine is complete without the rule |

REPORT, the file table:

> | File | Contents |
> |---|---|
> | `FINAL_CORRECTION_ADDENDUM_R8.md` | Revision 8, 27 December 2026: equity in the code files for processed, skipped and absent sessions, with the Python and MATLAB skip tests set apart; and the variance statement for simple returns, with fixtures, a consistency check, and the remaining decisions |

---

## 7. Files changed

| File | What changed and why |
|---|---|
| `FINAL_STRATEGY_SPEC_REGISTER.md` | §0.3: the paragraph on code files rewritten (Y1). §4.4: fill-in F-B12 added (Y1). §4.9: the variance bullets under "Why `V-consecutive`" rewritten, one sentence added on `V-scaled` (Y2). §4.10: two rows of the code table, the definition of a complete file above the index table, the new block on processed, skipped and absent sessions, rule 7 (Y1). §6: one clause in item 18 naming F-B12. Header note |
| `FINAL_VALIDATION_PROTOCOL.md` | §2: six new fixture specifications (B-58 to B-63) and one clause of B-55. §3: assertion 21. §8.5: two sentences. Header note |
| `FINAL_ARCHITECTURE_AND_THREAT_MODEL.md` | §6 only: fields `literal_row` and `literal_aum_source`, flag `literal_skipped_row`. Header note |
| `FINAL_USER_DECISIONS.md` | H-17: one sentence of "Research resolves" corrected, and one row added, which asks you to confirm F-B12 separately. One sentence in the opening paragraph. Header note. No decision's status, default or existing question changed |
| `FINAL_RECONCILIATION_REPORT.md` | Header note and one row of the file table. The verdict is unchanged: not ready for freeze |
| `FINAL_CHANGELOG.md` | Section Y, rows Y1 and Y2, and one line in the list of revisions |
| `FINAL_SUPPORTING_FILES_COMBINED.md` | Rebuilt from the seven supporting files |
| `FINAL_CORRECTION_ADDENDUM_R7.md` | One paragraph at the top pointing to this file. Its text is otherwise unchanged; the untouched copy is in `revision_7_2026-12-27/` |
| `README.md` (top folder) | Tree, reading order and the files-to-send row |
| `revision_7_2026-12-27/` | New folder: the package as it stood at revision 7 |

Not changed: `FINAL_PREIMPLEMENTATION_CHECKLIST.md`, `FINAL_DATA_AND_LICENCE_DECISION.md`, folders 01 to 05, the eight earlier copies, and addenda 1 to 6.

---

## 8. Cross-document consistency check

A script read the eight live files, the revision 7 copy and the published revision 7, and compared text, counts and identities. It was run after the last edit. It shows that the documents say the same thing in every place. It does not show that what they say is right: that rests on the reading of the two listings in §3 and on the algebra in §4, both of which a reviewer can check directly.

| # | Check | Result | Detail |
|---|---|---|---|
| 1 | Y1. SPEC §0.3, SPEC §4.10 (code table, the three cases, rule 7), VAL §3 and §8.5 and DEC H-17 describe the same three cases: a processed day writes its row and the next day reads it; a skipped day keeps the starting capital and the next day is sized from it; an absent session has no row and the next day reads the previous present row. The listing's arithmetic is kept in each, unresolved inputs stay unpriced outside the reconciliation table, rules 1 to 6 are unchanged, and the sentence that only pre-trade days are skipped is withdrawn | Pass | 15 statements agree |
| 2 | Y1. Every code line quoted for the equity arithmetic matches the lines captured from the two pages on 27 December 2026, alignment spaces apart. The Python and MATLAB skip tests are stated as different, the three-row table follows from the two tests, and the counts behind the examples follow from the quoted band-average lines, recomputed here on presence and absence alone: both listings first process day 15 of a complete file; with finite prices a day Python skips is skipped by MATLAB too, and not the reverse; and the three files of B-58 and B-59 give the missing values the fixtures state | Pass | 5 table rows of quoted code match; 20 statements agree |
| 3 | Y1. The two new ledger fields (`literal_row`, `literal_aum_source`), the new flag (`literal_skipped_row`) and the three labels of the reconciliation table are declared in ARCH §6 or SPEC §4.10 and used with the same values in SPEC, VAL and the fixtures | Pass | 5 statements agree; 5 `literal_` names, 0 undeclared |
| 4 | Fixture numbers are unique, every fixture cited anywhere exists, and the six specifications the review asked for are present: a Python skip, a MATLAB skip, a processed session with unresolved inputs in each language, a session absent from the file, and the literal output set beside the other outputs for each. Only B-55 among the earlier rows changed, in one clause. No row says a fixture file exists or was run | Pass | 114 fixtures, 6 new (B-58 to B-63); 0 duplicates; 0 dangling references; 9 required statements present |
| 5 | Y2. The statement on a return that spans two sessions is now exact where it can be and qualified where it cannot. Recomputed here in exact fractions on a small skewed distribution: the two-session simple return has mean 2m + m² and variance 2v(1 + m)² + v²; the expected sample variance with one such return among n is as SPEC §4.9 writes it (enumerated for n = 3 and 4); 15/14 is its first-order ratio at n = 14. The text names its assumptions, separates expected variance from expected standard deviation, withdraws 3.5% and 3.4% as expected changes, keeps simple returns and keeps `V-consecutive` | Pass | 9 identities hold; 13 statements agree |
| 6 | There are seventeen decisions and none is approved. H-01 to H-16 are word for word as revision 7, so H-07 keeps its three pending parts. H-17 differs by one corrected sentence and one added row, which says it is not approved; its questions, default, alternatives and PA-17 are unchanged. No line calls a pending rule approved | Pass | 7 statements agree; 0 lines call them approved |
| 7 | The gates are as in revision 7. VAL §1, the checklist and the data file are word for word unchanged, and SPEC §6 but for one clause in item 18; the report changed only by its revision note and one row of its file table. S0 still needs H-06, H-07 (three parts), H-17 and the H-08 structure and is not passed. No line declares S0 passed, Phase S ready or the design ready for freeze | Pass | 8 statements agree; 0 lines declare readiness |
| 8 | Changes since revision 7 fall only where the two findings reach: SPEC §0.3 (the code-file paragraph), §4.4 (one fill-in row), §4.9 (the variance bullets and one sentence), §4.10 and one clause of item 18 in §6; VAL §2, §3 and §8.5; ARCH §6; DEC H-17; and the revision notes. The rest of SPEC §0.3, the rule and statuses of §4.9 and the rows of the index and language tables of §4.10 are word for word as revision 7 | Pass | see the table of sections touched |
| 9 | Every section cited by number exists in the file it names, and every table row has as many columns as its header, in the eight live files and the new addendum | Pass | all section references resolve; 9 files, 0 column mismatches |
| 10 | The combined file contains each of the seven supporting files word for word and names revision 8 | Pass | 7 of 7 |
| 11 | Folders 01 to 05 and the seven earlier copies (26 December, revisions 1 to 6) were not modified. The revision 7 copy matches the published revision 7 byte for byte. Addenda 1 to 6 are untouched, and the revision 7 addendum gained one pointer paragraph and nothing else | Pass | 112 files, none modified; 16 files of the revision 7 copy match the published commit |
| 12 | Six files changed (SPEC, VAL, ARCH, DEC, REPORT, the changelog) and each carries the revision 8 note; the checklist and the data file did not change. The changelog gained section Y and nothing else; the report and the folder index name the new addendum; the revision 7 copy exists; only tags Y1 and Y2 are new | Pass | 9 statements agree |
| 13 | No line added in revision 8 says that an engine, a fixture file, a test or a backtest exists or was run, or that either strategy is profitable. The new sections say that nothing was run and that no data was used | Pass | 82 added lines scanned; 0 such claims |
| 14 | The corrections made after the independent read are present in every file they touch: the definition of a complete file, the printing that is read, the fixture files rebuilt inside the listing's own minutes with finite prices and stated gap classes, day 1 and the fields for every day of B-58, the warm-up branch and the status of an absent session, a verified market fact in place of a verified cause, the unresolved later session, the two cases marked NOT VERIFIED, the separate confirmation for F-B12, and the wording of the variance assumptions | Pass | 24 statements agree |

| File | Lines changed since revision 7 | Sections touched |
|---|---|---|
| REPORT | 3 | (header); 1. Verdict |
| SPEC | 69 | (header); 0.3 Account equity after a session with no recorded return `[U3]`; 4.4 Paper against code, point by point; 4.9 The daily-volatility window of `B2` `[Q2]`; 4.10 Code files: the literal result and the status of its inputs `[Q3]`; 6. Unresolved before any spec can be frozen |
| VAL | 12 | (header); 2. Synthetic fixtures; 3. Causality tests and the event ledger; 8.5 Sessions with no recorded return `[J3]` `[K1]` |
| ARCH | 4 | (header); 6. Event ledger |
| DEC | 5 | (header); H-17 — Account equity after a session with no recorded return (F-X1) · NOT APPROVED |
| CHECK | 0 | none |
| DATA | 0 | none |

The quoted blocks in this file were cut from the corrected files by script, and each quoted line was compared with its source: 89 lines.

### 8.1 Independent read

Before issue, a second reader with no part in the drafting was given the revised files, the revision 7 copy and the two public pages. It fetched both pages, compared every quoted line, reasoned out the three cases for itself, derived the variance results again, and compared the files with revision 7. It ran no listing. Its report is evidence of type AGENT.

What it confirmed:
- Every quoted token is as printed; the differences are spacing only.
- The initialisation, the two skip tests, the place of `continue`, the equity lookup and the update lines are as described. `daily_groups` is formed again before the Python loop.
- The two descriptions of how `sigma_open` gets a value are correct.
- The three cases follow from the lines, and after a skip in the middle of a file the return product and the equity column diverge.
- The mean and variance of the two-session return, the `k`-session variance, the expected sample variance and the three terms left out are correct, checked in exact fractions on its own distributions. No distribution and no zero mean are needed.
- No decision is approved, no gate text changed, and no line claims that anything was run.

What it found, and what was done:

| # | Finding | Action |
|---|---|---|
| 1 | The fixture files of B-58 and B-59 used a minute "that appears on no earlier day". Both loaders keep 09:30 to 15:59 only, MATLAB assigns `sigma_open` for minutes 1 to 390 only, and a minute series shorter than 13 rows may stop the MATLAB listing with an error | The files were rebuilt: bar 12:49 absent on days 3 to 6 and day 18 reduced to that one bar (or to the bars from 12:49 on). Every minute series has at least 13 rows, prices are finite, and each absent bar has a class. The counts were recomputed by the check script. The MATLAB error is recorded as NOT VERIFIED |
| 2 | "Complete file" was used as the safe case but meant only finite prices. With bar 09:30 absent on one early day, MATLAB skips day 15 and Python does not | A complete file is now defined as a bar at every regular minute of every day present, with finite prices. The 09:30 case is the stated example of the two tests differing, and is file (iii) of B-59 |
| 3 | "In either direction" was too broad | With finite prices the difference runs one way: MATLAB can skip where Python processes. The reverse needs moves that are not finite numbers. Stated, and recomputed by the check script |
| 4 | B-63 said days 19 and 20 are both sized from `AUM_0`; B-58 rightly sizes day 20 from row 19 | B-63 corrected |
| 5 | B-63 could let a later session with unresolved inputs count as a zero | A later session counts under rules 3 and 4 of §0.3 only if its own inputs are `resolved`. Stated in rule 7 and in B-63 |
| 6 | `literal_row` had no value for day 1, and an absent session had no stated `literal_input_status`. B-58 gave the fields for three days only | `not_in_loop` added for the first day of a file. An absent session's status is stated. B-58 gives both fields for all 20 days |
| 7 | Case C had no warm-up branch, so an absence among the first 14 days read as making the whole run unknown by itself | The absent session is a warm-up day before the first processed day. The processed sessions that pass over it are still unresolved under rule 2 |
| 8 | "Absent with no verified cause" is the wrong test: a confirmed vendor outage is a verified cause and is still unpriced | The new text says "other than by a verified market fact". Rule 2's own wording is revision 6 text and was left; rule 7 says how to read it |
| 9 | The row added to H-17 said no later figure counts as priced, and said an answer to question (a) governs F-B12 although the question does not mention it | The row now says later sessions are zeros under rule 3 or unpriced under rule 4, and that F-B12 needs its own confirmation. SPEC §6 item 18 names F-B12 |
| 10 | Three wordings read as contradictions: the opening of the §0.3 paragraph; "never reset" in assertion 19 beside the restart in assertion 21; "session 2 is processed" in B-55 beside "days 2 to 14 are skipped" | All three reworded. Assertion 19 is unchanged; assertion 21 says the literal column is not `A` |
| 11 | The statistics sentence was incomplete: the annualised return of both whole listings counts every row. Each page also prints its code twice, and the two printings differ | Both added. The register reads the whole listing |
| 12 | "Whatever the inputs were" is too broad: a non-finite open gives a missing share count in MATLAB and may fail in Python | Reworded to the status of the inputs. The non-finite case is marked NOT VERIFIED and kept out of the fixtures |
| 13 | The variance text misdescribed revision 7, which did state independence and equal variance. "With the `v²` term dropped" is too narrow for `k` above 2. Uncorrelated returns are not enough | All three corrected |
| 14 | A sentence on the MATLAB volatility column had been changed, which is outside the two findings | Restored to the revision 7 wording |
| 15 | The pointer added to the revision 7 addendum left out its §10 | Added |

Left as they are, and known:
- The first code table of SPEC §4.10 prints `min(target_vol/spx_vol, max_leverage)` with a space the listing does not have. Revision 7 text, outside this pass.
- VAL §1 names the fixtures that wait on H-17 as A-44 to A-50 and B-52 to B-56. The second output of B-63 waits on H-17 as well. VAL §1 was kept word for word, and B-63 says so itself.
- F-B12 sits in the table of SPEC §4.4 beside F-BX3, under a heading that names paper and executable files. Its row says "Code files only".
- I read the line that creates the MATLAB volatility column as missing in this pass. SPEC still credits it to revision 7's reader, because the sentence is outside the two findings.
- Three run-time behaviours are NOT VERIFIED and no fixture covers them: a loader's treatment of a non-finite value, a loop's treatment of one, and MATLAB's treatment of a minute with fewer than 13 rows in the file.

The corrected text was not read cold a second time. The script checks that it is consistent; it does not show that no further gap of this kind remains.

---

## 9. Remaining user decisions

None of these is answered. A provisional planning assumption exists for each so that drafting can proceed. It is not an approval. Revision 8 changed no decision's status, default or existing question. It added one confirmation under H-17.

| # | Decision | Needed before | Status |
|---|---|---|---|
| H-01 | Data-rights route, before any download | Any real data (R0) | Open |
| H-02 | Primary source for Strategy A (QQQ, TQQQ; 2016 onward) | Any real data (R0) | Open |
| H-03 | Strategy B history | Any real data (R0) | Open |
| H-04 | Quote or trade data | Any real data (R0) | Open |
| H-05 | Broker and margin | The cost and margin grid (R4) | Open |
| H-06 | Which Strategy B signal is evaluated | Specifications and fixtures (S0) | Open |
| H-07 | The window rule for Strategy B when a value is missing | Specifications and fixtures (S0) | Open. Not approved. Three parts, each pending |
| H-08 | Economic hurdle, cost range and horizon | Structure: S0. Numbers: statistics (R7) | Open |
| H-09 | Run zone | The run zone (S6, then R1) | Open |
| H-10 | Output tier, and your Claude plan | Any real data (R0) | Open |
| H-11 | Order lifetime when a fill-reference bar is missing (F-AX3) | The first `-exec` run on real data (R4) | Open. Not approved |
| H-12 | Result of record for a verified no-trade minute | The first `-exec` run on real data (R4) | Open. Not approved |
| H-13 | Sessions with no recorded return | The first `-exec` run on real data (R4) | Open. Not approved |
| H-14 | A missing bar while a position is open (F-AX4, F-BX1) | The first `-exec` run on real data (R4) | Open. Not approved |
| H-15 | How a day with a missing opening bar is recorded (F-AX5, F-BX2) | The first run of any file on real data (R3) | Open. Not approved |
| H-16 | Strategy B's previous-session close when the bar is missing (F-B9) | The first run of any file on real data (R3) | Open. Not approved |
| H-17 | Account equity after a session with no recorded return (F-X1) | Specifications and fixtures (S0) | Open. Not approved. Two questions, each pending. One row added in revision 8 (the code files, F-B12) |

- H-07 keeps its three parts, each pending: (a) the band window, (b) the `B2` volatility window (`V-consecutive` recommended), (c) an open position under the `W-strict` sensitivity (`exit` recommended).
- H-17 keeps its two questions, each pending: (a) whether equity is unknown from the first unpriced session to the end of the run; (b) whether a fixed-reference-equity companion is registered. The row added in this revision carries one more thing to confirm: whether the code files count skipped and absent sessions outside the reconciliation table as F-B12 says. A yes to (a) does not cover it.

Open items that are not decisions of yours but are still open: SPEC §6 items 5 to 9, 11, 17 and 21; the vendor and broker questions in the checklist.

---

## 10. Gates still blocked

Unchanged from revision 7.

| Gate | Blocked by | Why |
|---|---|---|
| S0, specification decisions recorded | H-06, H-07 (three parts), H-17, the H-08 structure | None is answered |
| S1, spec drafts reviewed | S0 | A spec file cannot be hashed while its window rules, its equity rule and its signal reading are provisional |
| S2, fixtures written | S0 | Fixtures are written from frozen spec text. The rows of VAL §2, the six new ones included, are specifications, not fixture files |
| S3, S4, S5 | S2, and so H-17 | No engine exists, and none is complete without the equity rule |
| S6, run-zone prototype | H-09 | Unanswered |
| R0 onward, anything with real data | H-01 to H-04, H-10; vendor answers in writing; the run zone | No source is cleared for use |
| R2, data audit | An official exchange calendar with early closes; an official source of halt records; each vendor's convention for a minute with no trade | None has been identified or read |
| R3, first run of any file | H-15, H-16 | Not approved |
| R4, first `-exec` run | H-05, H-11 to H-14 | Not approved |

Phase S is not declared ready and S0 is not passed.

---

## 11. What is documentation only

Everything.

| | Status |
|---|---|
| The rules of SPEC §0.3, §4.9 and §4.10 | Written text. Not implemented |
| The fixtures of VAL §2, all 114 rows | Specifications. No fixture file exists. None has been executed |
| The assertions and tests of VAL §3 | Specifications. No test exists |
| The engine, the second implementation, the run zone | Do not exist |
| Market data | None obtained. No vendor contacted |
| The reading of the two listings in §3 | A static reading of printed code. The listings were not run |
| The algebra in §4 | Identities checked in exact fractions on invented numbers. Not a backtest and not evidence about SPY |
| The consistency check of §8 | A script that reads the documents and compares text, counts and identities. With the scripts that applied the edits and built this file, it is the only thing that was executed in this pass |
| Decisions H-01 to H-17 | None approved |

---

## 12. What was not changed

Every Strategy A rule. Every rule for a paper or `-exec` file of Strategy B, including the equity rule of SPEC §0.3, the window rules of §4.5 and §4.9 and the previous-close rule of §4.8. The simple-return definition. The recommendation `V-consecutive`. Rules 1 to 6 of SPEC §4.10, every row of the index table of the first 17 days, and the language-behaviour table. Every fixture before B-58 except one clause of B-55. The completeness classes of VAL §8.5. The cost model and the margin scenarios. Every vendor and licence finding and the warm-up dates. The checklist. Every gate. Every decision's status. Folders 01 to 05, the earlier copies and addenda 1 to 6.
