# Required report outputs and their state

**Prototype, provisional configuration.** Specification version 0.6.3. This file answers section 3 of your review R10.1. Version 0.6.3 changed when each output is needed, and row 2.7.

**The reporting system is not complete.** Nine outputs were added in this pass. Thirty-four that the register, the protocol or the architecture asks for do not exist yet. Seven of those have no definition, so nobody could build them correctly today. No requirement was removed. The fresh reviewer found six of the thirty-four missing from an earlier state of this list, and one placed at a gate that was too late: 2.19, 2.23 to 2.27 and 3.7.

**None of the missing outputs is needed for S1 to S5.** S1 is your reading of the specification files. S2 to S5 compare trades, sessions, orders, decisions and ledger rows. A report table is not among their pass conditions (VAL §1). Each missing output has a deadline below.

**What a deadline means (VAL §1, `[AD3]`).** A figure is defined before the first run that reports it. A report is built, and passes its tests on synthetic data, before it is issued. F1 freezes the rules and waits for no report. Until version 0.6.3 this file said that neither step of F1 could close before the reports existed, and that R4 needed every run of section 4. The protocol asks for neither. I had written that block, and this version takes it away. What must exist before any strategy runs on real data still must: section 5 lists it.

How to read the tables:

- **Source** is the passage that asks for the output. SPEC, VAL and ARCH are the three files in `06_final_reconciliation/supporting/`.
- **Needed by** is the first gate whose runs report it. Section 5 says at which point of that gate it must be there. The baseline files are the paper, notebook and code files, frozen in step 1 of F1 and run at R3. The `-exec` files are frozen in step 2 of F1 and run at R4.
- **Test and acceptance** is what must pass on synthetic data first. "By hand" means that the expected figure is worked out from the text by someone who has not seen the program, as for the fixtures.
- An output that exists has passed only on synthetic data. That says nothing about a strategy.

## 1. Added in this pass

Items 1.1, 1.3, 1.4 and 1.5 were on the list of omissions in version 0.5. The others were found in this pass. Both programs write 1.1 to 1.6 and 1.9. Only the engine writes the ledger, 1.7 and 1.8.

| # | Output | Source | Field and calculation | Needed by | Test and acceptance |
|---|---|---|---|---|---|
| 1.1 | Annualised return | VAL §8.1 | `cell.*.ann_return` = (1 + total return)^(252/n) − 1, n the sessions in the series. `null` in a `fre` run, when 1 + total return is zero or less, and when the figure is too large for a double | R3 | Fixture S-17: exact, by hand. Planted fault: 365 in place of 252 |
| 1.2 | Mean daily return × 252, beside it | VAL §8.1 | `cell.*.mean_ret_252` | R3 | S-17: exact |
| 1.3 | Realised account risk at the stop | SPEC §2.3, "Risk fields on every trade" | `trades[].account_risk` = N·(R_real + s_in + s_stop + 2c)/A. The terms `I` and `f` are zero (SPEC §5.1) | R4 | S-16: exact, with four costs that differ. Planted fault: entry cost left out |
| 1.4 | Realised participation N/V | SPEC §2.3, "Participation"; VAL §7 | `trades[].entry_participation`, `exit_participation`: shares over the volume of the bar whose price is used | R4 | S-16: exact, with a carried and an extended price. Planted fault: the entry bar's volume at the exit |
| 1.5 | Decisions of `B1-paper` with price above the band and below VWAP | SPEC §4.2, F-B4 | `cell.band_vwap`, for each side | R3 | S-17: exact, with ties that do not count. Planted fault: a tie counted |
| 1.6 | Sessions under each flag. It covers the count of days without planned risk (F-A3, F-AX2) | SPEC §2.5, "Reporting"; SPEC §1.1; SPEC §2.3 | `cell.flag_sessions` | R3 | S-17: exact. Causality check 12 counts them again in every run. Planted fault: one count for each cell |
| 1.7 | `gap_class`, `gap_context` and the evidence on every ledger row about a missing bar | ARCH §6; SPEC §2.6, §2.7 | Ledger rows `input` and `gap` | S5 | Causality check 13: every such row, in every run of the assertion group. Planted fault: a row without its context |
| 1.8 | The bar behind each session's previous close: date, time, source, and the dividend | ARCH §6, `pc_status` | Ledger row `window`, `pc` | S5 | Causality check 15: the named bar exists and holds that price. Planted fault: another bar named |
| 1.9 | Test inputs shown beside the run | IC-89 | `test_inputs` | S3 | S-13: exact, with every refusal |

## 2. Required and defined, not built

All of these can wait safely. Each is formed from records that both programs already write, so leaving it out loses nothing that would have to be recovered later. "Reporting step" means a program that reads those records. It does not exist.

### 2.1 For the baseline files: built before the report of R3 is issued. 2.3, 2.5, 2.11, 2.12 and 2.25 earlier (section 5)

| # | Output | Source | Field or calculation | Test and acceptance | Now or later |
|---|---|---|---|---|---|
| 2.1 | Carried positions and carried prices, counted and listed | SPEC §2.6 | Count and dates of sessions and trades with `carried_through_halt`, `carried_through_notrade`, `decision_price_carried`, `scheduled_exit_carried`, `pc_carried`, `exit_after_halt`, `exit_ref_delayed` | One session for each flag, and one with two. The list equals the hand-made list | Later. The counts exist in 1.6. The lists do not |
| 2.2 | Verified no-trade days, apart from days with no trade by rule, with dates | SPEC §2.7; VAL §8.5 | Dates with `no_trade_opening_verified`; dates that are priced, have no trade and lack the flag | One day of each kind and one unpriced day. Each date is in one list only | Later |
| 2.3 | Unpriced sessions by flag, with dates; recovered sessions; the two kinds of unpriced session apart; the date equity became unknown | VAL §8.5 step 2 and "Account equity after an unpriced session" | `cell.unpriced_own`, `unpriced_equity_only`, `equity_unknown_from` and `recovered` exist. Missing: the split by flag | An unpriced session under each of the four flags. Exact lists | Later |
| 2.4 | Zeros recorded after equity became unknown, counted | VAL §8.5 | Priced sessions on or after `equity_unknown_from` | Two such zeros and one unpriced session after the date. Count is 2 | Later |
| 2.5 | The label "priced sessions only, n of N", in a table marked incomplete | VAL §8.5 step 5 | `cell.descriptive.n` and `of` exist. Missing: the table and its label | An incomplete cell prints no headline figure anywhere | Later |
| 2.6 | Sessions of a code file or a notebook that touched a missing opening bar, listed with the gap class | SPEC §2.7, "Code files" | Session date, missing minute, class | One gap of each class and one with no class. Exact list | Later |
| 2.7 | Round trips, and orders under both conventions for a reversal `[AD1]` | SPEC §4.7; §6 item 8 | Three counts. Round trips: the rows of `trades`. Orders, a reversal as two: in a paper file two for each row of `trades`, the final exit included; in a code file the sum of `sessions[].orders`, as the listing counts; in an `-exec` file it is also taken from the rows of `trades`: one for the entry, and one for the exit if the trade has one, whatever ended it. The rows of `orders` do not give it. A scheduled exit has no record there in either strategy, and in Strategy A a resting stop and a target have none either. Trades without an exit are reported as a count of their own beside the total: the entry is an order, and whether the unpriced exit is one is not yet defined (T-76). (Corrected twice on 1 January 2027. The first text left out the scheduled exits. The second was right for Strategy B only, and left out the trades without an exit.) Orders, a reversal as one: the same number less the reversals. A reversal is a decision with action `reverse_to_long` or `reverse_to_short` that opened a position. A code file records no action; there it is two trades of one day on opposite sides, the second entered at the bar at which the first ended. The paper's 5,494 and 7,668 are almost certainly orders, so they are compared with the orders and never with the rows of `trades` | A day with two reversals. All three counts exact | Later |
| 2.8 | The source's own figures beside ours | VAL §8.1; SPEC §1.3, §4.10 | Each listing's Sharpe ratio, volatility and order count, by its own formula | The formulas on a five-day hand table, for each listing | Later. The code-file part that rests on F-B12 stays withheld |
| 2.9 | Coverage; the opening range from one-minute bars against the vendor's five-minute bar; signals, entries, stops, targets and exits, each apart; the cause of every differing trade; the metric bridge | VAL §4 steps 3 to 8 | The reconciliation report | Two synthetic feeds with one planted difference for each cause. Every difference gets its cause, and the unexplained list is complete | Later. Steps 3 and 4 need vendor files |
| 2.10 | `PC` differences between two sources | SPEC §4.8 | Dates where both have the bar and the values differ, with both values | Two sources with one difference. One row | Later |
| 2.11 | The trial ledger and the run log | ARCH §7; VAL §8.4 | One row for each run, refused ones included | The runner's own tests at S6 | Later, at S6. It belongs to the run zone |
| 2.12 | Output tiers and screening | ARCH §5.4 | The fixed output schema of each tier | The same | Later, at S6 |
| 2.19 | The share of trades whose size the cap set | SPEC §1.4 (the paper's figures: about 60% of QQQ trades, about 10% of TQQQ days); SPEC §2.4; VAL §7 | `sessions[].size_rule` and the flag `cap_bound` exist. Missing: the share, of trades and of days | Three trades, one bound by the cap. Share is one third | Later. The paper files need it for the report of R3, because the two figures are replication targets. The `-exec` files need it for that of R4 |
| 2.23 | Exits that F-A5 or F-A7 prices away from the level, counted | SPEC §1.1, "Losses and gains beyond the level" | Trades of a Strategy A paper file with `stop_exit_ref = gap_open`, and trades with exit type `target` whose `exit_ref` is not `target` | One of each and two exits at the level. Both counts exact | Later |
| 2.24 | Mean `R_budget`, the unit of the paper's 0.13 and 0.18 | SPEC §1.4, §1.5 | Mean over sessions of (A after − A before)/(0.01·A). `trades[].R_budget` exists for each trade. Missing: the mean, with the days without a trade in it | A cell with a win, a loss and a day without a trade. Exact | Later |
| 2.25 | Minutes that the primary source has and the second lacks, and second-source bars inside a halt record, in the log | SPEC §4.8 | The engine's log has the second kind and the values that differ. Missing: the first kind | Two sources with one minute of each kind. Exact list | Later, **at R2**, which comes before R3. It tests data and not a strategy |

### 2.2 For the `-exec` files: built before the report of R4 is issued

| # | Output | Source | Field or calculation | Test and acceptance | Now or later |
|---|---|---|---|---|---|
| 2.13 | Gross, Paper cost, `S1` and `S2` side by side | SPEC §5.4; VAL §5 | Four runs of one cell in one table | A two-trade cell with the four results by hand | Later. Each run works today. The table does not exist |
| 2.14 | Trades filled at or beyond the stop: how many, and the net result under `SX-next` | SPEC §2.3 | Trades with `filled_through_stop`. Their net is in `trades[].net` and `adv_net` | Two such trades and one other. Exact count and sums | Later. For their share and the whole cell under `SX-adv`, see 3.5 and 3.6 |
| 2.15 | A note when `SX-next` and `SX-adv` differ in sign | SPEC §2.3 | Sign of the two net results | One cell where they differ and one where they do not | Later. Needs 3.5 |
| 2.16 | The result under each sensitivity, and a note if its sign changes or if it stops meeting the minimum effect | SPEC §2.5, "Reporting" | The same cell under each setting, beside the record | One cell whose sign changes under `SG-nextbar`. The note appears there only | Later. The second half needs your H-08 figure |
| 2.17 | Decisions closed or held under `W-strict` | SPEC §4.5 | Decisions with `closed_band_undefined`, and with `held_band_undefined` | One of each. Exact counts | Later. The flags exist, counted by session in 1.6. The rule asks for decisions |
| 2.18 | The sentence that every price is modelled from bars | VAL §5 | Fixed text on every table | The text is on every table | Later |
| 2.26 | The results at `E0` and at `E1` published together, with their limitation | SPEC §2.2; VAL §10 | Two runs of one cell in one table, `E2` beside them for Strategy A, with the text that `E0` is an idealised reference and `E1` a proxy | One cell. No table can show one level without the other | Later. Each run works today. The table does not exist |
| 2.27 | The results under `M-1x` and `M-maint-ref` side by side | SPEC §3 | Two runs of one cell in one table. No label says broker-feasible | One cell with a trade that the smaller cap binds. Both results by hand | Later. Each run works today. The table does not exist |

### 2.3 Needed at R6 and R7

| # | Output | Source | Field or calculation | Test and acceptance | Now or later |
|---|---|---|---|---|---|
| 2.20 | Breakdowns by year, side, weekday, volatility tercile and overnight-gap tercile; share of the best 1, 5, 10 and 20 days; longest time without a new high; worst 12 months; beta and correlation; participation, median and 5th percentile; compounded beside non-compounded | VAL §7 | A 40-session return table | Each figure by hand on that table | Later, before R6. Several need a definition: see 3.6 |
| 2.21 | Bootstrap intervals, standard errors, the placebo, the deflated Sharpe ratio, the power statement | VAL §8.1, §8.3 | As VAL states | A known series with published results, and a fixed random seed | Later, before R7. The power statement also needs your H-08 figure |
| 2.22 | The observed-range scenarios for every reported metric | VAL §8.5 | `cell.or_low` and `or_high` hold the seven figures of a series. Missing: the same for each figure of 2.20 and 2.21 | An incomplete cell. Each figure under both scenarios | Later, with 2.20 |

## 3. Required, with no definition

These cannot be built as they stand. Each needs a choice that is not a matter of form, so no program and no convention makes it. VAL §8.1 names 3.1 to 3.6 (`[AB3]`), and says that each is defined there before the first run that reports it. VAL §5 says the same of 3.7. **Specification work, not programming.**

| # | Output | Source | What is not defined | Needed by | Test and acceptance, once defined |
|---|---|---|---|---|---|
| 3.1 | Hit rate | VAL §8.5, "Scope" | Share of trades or of days. Whether a zero is a hit. Whether days without a trade count | R3. Defined before its first run | A cell with a win, a loss, a zero and a day without a trade. Exact |
| 3.2 | Opening-range size of an unpriced session | VAL §8.5 step 3 | For Strategy B, which has no opening range, what stands in its place. For Strategy A, in dollars or relative to price, and what to show when one of its bars is the missing one | R3. Defined before its first run | One unpriced session with and one without the range |
| 3.3 | Overnight gap of an unpriced session | VAL §8.5 step 3; VAL §7 | Which close, before or after the dividend step, and which open when bar 09:30 is missing | R3. Defined before its first run | One session with both prices, one with a dividend, one with neither |
| 3.4 | Break-even all-in cost per share | SPEC §5.4; VAL §5 | Which costs move together, how to read between two grid levels, and what to print when no level gives zero. The result is not linear in cost, because equity compounds | R4. Defined before its first run | A cell whose break-even cost is known by algebra, and one with none on the grid |
| 3.5 | Net result of a whole cell under `SX-adv` | SPEC §2.3 | Whether equity, and so every later size, follows the `SX-adv` figures or those of record | R4. Defined before its first run | Two such trades on two days. The second size shows which reading was built |
| 3.7 | Suspect prints, flagged and shown as a sensitivity | VAL §5, data-cleaning policy | What makes a print suspect. SPEC §4.8 sets no outlier test and no threshold. What the sensitivity does with such a print | R3. Built before its first run. Defined before the download, so that the rule is written without sight of a price (T-83) | A session with one print that the rule marks and one just inside it. Both results |
| 3.6 | Choices inside figures that are otherwise named: the share of the net result (SPEC §2.3), the terciles, the last 12 months, the percentile and the lag (VAL §7) | As named | What a share means when the total is near zero or negative. Which volatility and which sample fix the terciles. Calendar months or 252 sessions. The percentile rule. The lag | R4 for the share, R6 for the others. Defined before the first run there | One hand-made case for each choice |

## 4. Not a report, and not built

These are runs and not outputs. Section 5 of the validation protocol lists them. No setting for them exists, and the configuration register shows each as `NOT BUILT`: the short entry taken under a restriction, the scheduled exit at the last bar's open, account sizes above $25,000 with the cap from median volume, and `CM-quote` with the level `EQ`. None of them holds up R4 by itself `[AD3]`. Before R4 the cells to be run are written as a list (VAL §5). A run of this section that is on the list must be built and tested first. One that is not on it is not run, and the report of R4 says so. `CM-quote` and `EQ` can be on the list only if quotes are licensed. Account sizes above $25,000 are optional. The short entry under a restriction waits for your answer to `SSR` (DEC).

## 5. What this means for the gates

| Point | What must be there `[AD3]` |
|---|---|
| S1 | Nothing. Section 3 is worth reading at S1, because it is a gap in the specification text |
| S2 to S5 | Nothing |
| S6 | 2.11 and 2.12, built and tested. They belong to the run zone |
| F1, both steps | Nothing. The rules are frozen, and no report is a condition of the freeze (VAL §1) |
| R2 closes | 2.25, built and tested |
| The first run of R3, so any strategy on real data | Built and tested: 2.3, 2.5 and 3.7, with 2.11, 2.12 and 2.25 from before. Defined: 3.1 to 3.3 |
| The report of R3 is issued | Built and tested: 3.1 to 3.3, 2.1, 2.2, 2.4, 2.6 to 2.10, 2.19, 2.23 and 2.24. The comparisons with the source come first: 2.9, 2.7, 2.19, 2.24 and 2.23 |
| The first run of R4 | Defined: 3.4, 3.5 and the first item of 3.6. Built and tested: the runs of section 4 that the list of cells names |
| The report of R4 is issued | Built and tested: 2.13 to 2.18, 2.26, 2.27, 3.4, 3.5 and the first item of 3.6 |
| R6, R7 | 2.20 to 2.22 and the rest of 3.6: defined before the first run that reports them, built and tested before the report |

Why 2.3, 2.5 and 3.7 come before the first run: 2.3 and 2.5 keep a headline figure off an incomplete result, and 3.7 is a rule about the data that must not be chosen after a result is seen.
