# Implementation conventions

**Prototype, provisional configuration.** Written 28 December 2026 while the specification files were being split out. Version 0.5. Sections 14 to 19 were added the same day, after the fixture authors, the blind implementer and the auditor had reported what the text left open.

The register (SPEC, revision 10) is silent on the points below. Two people building from it could reasonably do different things. Each point therefore gets one stated convention here, in the specification text, so that no fixture and no implementation settles it quietly.

- Each convention is **PROVISIONAL**. It is my reading, not a rule of either paper, and you have not approved it.
- None of them answers an H-numbered decision. Section 18 lists the conventions that work inside a rule still waiting for one.
- A convention was chosen for being the plainest reading of the neighbouring rule. Sections 1 to 13 were written before any program was run. Sections 14 to 19 were written after runs on synthetic bars, to settle a wording and never a figure.
- Lines marked **SOURCE FACT** are not conventions. They were read from the authors' own notebook or listing and were missing from the register.

---

## 1. Numbers

**IC-01. Arithmetic.** Paper files and `-exec` files are computed exactly, from the decimal prices as delivered: a level of 110.00 is 110, and a high of 110.00 touches it. Binary floating point is not used for any comparison or any rounding down. `σd` needs a square root; it is computed to at least 40 significant digits before the share count is rounded down. Notebook files and code files are the opposite: IEEE double precision, in the order the source writes the operations (SPEC §1.3, §4.10).

**IC-02. Reporting.** Outputs are reported as ordinary JSON numbers. Two outputs agree when they differ by no more than one part in 10⁹, or by 10⁻⁹ in absolute terms, whichever is larger. Integers, dates, times, labels and flags must be identical.

**IC-03. Library running sums.** The band average of a code file is the plain mean of the moves in the window, added in date order. The libraries use a running sum that can differ in the last binary digit. That difference is not reproduced. NOT VERIFIED against the authors' output; it can matter only at an exact tie.

## 2. Notebook files

**IC-04. SOURCE FACT, share count.** Both notebooks compute `shares = floor(min(A·0.01 / (entry·stop), 4·A / entry))`, where `stop` is the ratio of SPEC §1.3 and `A` is the equity in the previous row. The register gave the rounding and not the expression.

**IC-05. SOURCE FACT, short days.** Both notebooks take no trade on a day with five rows or fewer. The exit scan starts at the sixth row. The day's result is `shares·(price move) − shares·0.0005·2`.

**IC-06. The 2025 target.** `A-nb2025` has no target as coded. Its strict target test exists in the code and is reached only if a target multiple is set. The setting `target_R` is `inf` in the specification file. The value `10` may be given by a fixture so that the strict test can be checked (VAL A-8). It is not a variant of the strategy.

## 3. What an invalid price does inside the session being traded

**IC-07.** SPEC §4.8 defines an invalid price for the previous close and §4.5 uses it for the windows. Nothing says what an invalid price does elsewhere.
- *Any file except notebook and code files.* A bar in which any of the four prices is not a finite number above zero counts as a missing bar with class `G-data`.
- *Strategy A.* No other test is made. An open outside its own low–high range is used as delivered, because SPEC §2.3 and VAL A-24 depend on it.
- *Strategy B, session `t` itself.* A close outside its own bar's range makes that bar count as missing with `G-data` for every rule that reads it: the decision price, VWAP, a fill reference and the scheduled exit. An open outside its range does the same for bar 09:30 as an opening input. In any other bar such an open is used as delivered.
- A volume that is not a whole number above zero is refused by the loader. No rule covers a bar without volume.

**IC-08. Recovery of an invalid bar.** A bar that counts as missing under IC-07 can be recovered from the second source like any other `G-data` gap.

## 4. Recovered bars

**IC-09. Who reads them.** Recovery happens before any strategy run (VAL §8.5). Every file reads the table as it stands after recovery. That includes notebook and code files, which then see the recovered bar as a row.

**IC-10. When the flag is set.** A session carries `recovered_second_source` when a rule of that session read a recovered bar: an opening bar, a fill bar, a bar scanned while a position was open, a decision or VWAP bar, the last bar of the session when it priced an exit, the previous close, or an observation used in a window. A recovered bar that nothing read sets no flag.

**IC-11. A cell is `complete_recovered`** when it has no unpriced session and at least one of its sessions carries that flag.

## 5. Order of tests

**IC-12. Strategy A, before an order.** The tests are made in this order, and the first that applies fixes the outcome and its flag:
1. opening bars (SPEC §2.7);
2. `d = 0`: no trade, no flag;
3. planned risk zero or negative: `no_order_zero_risk`;
4. short-sale restriction (`-exec`): `short_restriction`;
5. the `E2` check on `C[09:35]`: `skipped_through_stop`;
6. a halt known at the decision (`-exec`): `no_order_halt`;
7. a share count of zero or less, when `A` is known: `no_order_zero_size`;
8. the fill reference (SPEC §2.5).

**IC-13. F-A3 in a paper file.** A paper file whose entry price is at or beyond the stop sends no order and carries the same flag, `no_order_zero_risk`. The register says "logged" and names no flag.

**IC-14. Strategy B, before the first decision.** The tests are made in this order:
1. *Warm-up.* If any window the file reads has `insufficient_history`, the session is a warm-up session, whatever else is true of it. It carries no flag.
2. *A verified fact that rules out trading:* `no_trade_vol_undefined` (`B2` only), `no_trade_pc_undefined`, `no_trade_opening_verified`. Any one makes the session a zero, priced. Every one that holds is flagged. An unknown input in the same session changes nothing, because a system with complete data would not have traded either. SPEC §4.9 says this for volatility; the other two follow the principle of §2.7.
3. *An unknown session input:* the previous close, or bar 09:30. The session is unpriced.
4. The decisions, in time order.

**IC-15. Strategy B, at one decision.** The decision bar and VWAP are tested before the band. If either is unknown the decision cannot be evaluated, also at a decision where `W-strict` has no band.

**IC-16. `opening_gap_record = unpriced_any`.** The session carries `data_quality_unresolved` whatever the class. The register names no flag for this setting.

## 6. Halts

**IC-17. Known and in force.** A halt stops an opening order when both hold at `decision_ts`: its notice has arrived (`start + δ_feed ≤ decision_ts`), and it is in force by the recorded times (`start ≤ decision_ts < resumption`). The recorded resumption time is used as it stands; no delay is added to it. VAL A-53 fixes this for the case it tests.

**IC-18. The first bar after a resumption** is the first existing bar that ends after the recorded resumption time. Nothing prints during a halt, so its open is a print made after trading resumed.

**IC-19. Class and record must agree.** A missing minute counts as `G-halt` only if a halt record covers all of it. Where the table says `G-halt` and no record covers the minute, it is `G-data`.

**IC-20. A paper file of Strategy B whose decision bar is missing in a halt.** The decision bar is also its fill reference, so the halt began before the decision and is known. The opening order is not sent: `no_order_halt`.

## 7. Orders that find no bar

**IC-21. Looking for a later bar.** Three rules use "the next bar that exists" or the first bar after a resumption: a closing order, `SG-nextbar` with `nextbar_fill`, and `SG-reopen`. The search moves forward one minute at a time. `G-halt` and `G-notrade` minutes are passed. A `G-data` minute met before a bar is found makes the case `G-data`: the market may have traded there first. When a bar is found, the flag follows the class of the fill-reference minute. When a `G-data` minute ends the search, the flag is `data_quality_unresolved`. After a halt with no recorded resumption no bar qualifies, and a `G-data` minute still ends the search.

**IC-22. A sensitivity applies to its own class only.** Under `SG-reopen` a `G-notrade` gap is handled as under `F-AX3`, and under `SG-nextbar` a `G-halt` gap is. When the fill-reference bar exists, `entry_expiry_ts` is the `F-AX3` time under every rule.

**IC-23. A sensitivity that finds no bar.** The session keeps the outcome of record for its class: `execution_unobservable` with no return under `SG-reopen`; `entry_expired_no_print` with a zero return under `SG-nextbar`. The extended `entry_expiry_ts` is then the session's close. Under `notrade_record = nextbar_fill` the same applies as under `SG-nextbar`.

**IC-24. `notrade_record = unpriced`.** The session has no recorded return and carries `entry_expired_no_print`. The register names no other flag for it. That holds as well when an extended lifetime (IC-23) finds no bar.

**IC-25. Strategy B after an opening order that found no bar.** With a known zero outcome (`no_order_halt`, or `entry_expired_no_print` under `zero_no_fill`) the file is flat and its later decisions are taken as usual. An order that an extended lifetime kept live to the close is still working instead (IC-54).

**IC-26. An order still working at a later decision.** A closing order, or an opening order under an `SG` lifetime, can still be working when the next decision comes. That decision is evaluated and recorded. It sends no order, and nothing is queued. An order is still working at `τ` when its fill bar starts at or after `τ`. SPEC §4.5 says this for one case only.

## 8. The scheduled exit

**IC-27. Last regular bar missing.** That minute is governed by the scheduled-exit table of SPEC §2.6 alone. The flags `carried_through_halt` and `carried_through_notrade` belong to earlier minutes.

**IC-28. The latest existing bar.** Its close stands in for the missing last close only if every minute after it is `G-halt` or `G-notrade`. One `G-data` minute among them makes the exit unknown. SPEC §4.8 case 2 and §2.6 say this for the previous close and the decision price.

**IC-29. `scheduled_exit_approx`** is carried by every `-exec` trade that exits at the close of the last regular bar. A carried exit carries `scheduled_exit_carried` instead.

## 9. Sizes and flags

**IC-30. Which rule set the size.** `size_rule` is `cap` when the cap term is strictly smaller than the risk term, before rounding, and `risk` otherwise, a tie included. `cap_bound` is carried by a Strategy A trade of a paper or `-exec` file when the cap term is strictly smaller than the risk term, before rounding.

**IC-31. `B1-exec` has no leverage cap.** Its count is `floor(A / Oday)`. SPEC §4.6 speaks of `cap_d` for `B2` only. Every cap in SPEC §3 is at least 1, so none would bind.

**IC-32. `cap_d` values** are the figures printed in SPEC §3: 4.00, 3.33, 1.33, 1.11. They are not recomputed from the margin rates.

**IC-33. `no_order_zero_size` in Strategy B** is set at a decision that would have sent an opening order whose share count is zero or less. The file stays flat. A session with no signal does not carry it.

**IC-34. Paper cost.** In an `-exec` run with the scenario `Paper cost`, `s_stop` is 0. The ORB paper has no slippage, and Strategy B has no stop orders.

**IC-35. Short-sale restriction in Strategy B.** SPEC §2.3 gives the rule for Strategy A. Strategy B has none. A restriction flag has no effect on a B file and is not reported by one.

## 10. Fill classes

**IC-36.**
- A paper or notebook file: every fill is `idealised:zero_latency_next_print` (A) or `idealised:same_print_as_decision` (B), except a price that SPEC §2.5 or §2.6 supplies for a missing bar.
- An `-exec` file at `E0`: the entry, and every B position change, is `idealised:zero_latency_next_print`. Exits have the classes below.
- `next_bar_open_proxy`: entries at `E1` and `E2`, B position changes at `E1`, and every fill at an extended price under an `SG` lifetime or `nextbar_fill` (IC-50), in any file and at any level.
- `resting_order_level`: a stop or target exit. `scheduled_close`: the exit at the last regular close. `conditional_bar_scenario`: the exit after a fill at or beyond the stop, a closing order delayed under SPEC §2.5, and a carried scheduled exit.

## 11. What is written for a session with no recorded return

**IC-37.** Modelling stops at the first thing that is unknown. A position open at that point is listed with its entry and with no exit. Trades completed before it stay listed with their result per share. No trade of an unpriced session has a dollar result.
- Two things do not stop the modelling: unknown equity, and an unresolved volatility window in `B2`. The share count is empty and everything per share is still formed.

**IC-38. Several flags.** Flags accumulate: a flag raised earlier in the session stays. A session read with unknown equity that has no recorded return always carries `equity_unknown`, beside any flag of its own.

## 12. Completeness figures

**IC-39.** For a cell that is `incomplete`:
- the descriptive figures cover the priced sessions before the first unpriced session. In a `fre` run they cover every priced session;
- the observed range is taken over those same sessions;
- in the two scenarios every session with a recorded return keeps it, and every unpriced session gets the lowest, or the highest, return of the range.

Maximum drawdown is measured on the product of (1 + daily net return), starting from 1. A hit rate is not produced: VAL §8.1 does not define one. The H-08 comparison is not produced: its threshold is a USER DECISION.

## 13. Code files of Strategy B

**IC-40. The file.** The listing's "file" is every row from `history_start` to the last date of the run, 09:30 to 15:59 on each day, whatever the calendar says.

**IC-41. What `literal_input_status` looks at.** For a processed or skipped day it covers:
- the band window at each decision row of the day that has a later row (a signal on the day's last row earns nothing): every calendar session from the oldest row in that window to the session before `t`, with the status of SPEC §4.5;
- bar 09:30 of the day; every regular minute of the day; the previous session's close (§4.8); the dividend amount on an ex-dividend date;
- in the `B2` files, once the listing's guard lets it read volatility, the close of every calendar session between the oldest and the newest close it reads (§4.8).

A price that IC-07 calls invalid makes the day `unresolved` wherever it stands in the day, used by the listing or not. The first day of the file has no status. An absent session is `resolved` only when every regular minute of it is verified `G-halt` or `G-notrade`.

**IC-42. Which part of rule 4 is written.** `literal_input_unresolved` rests on rule 4 of SPEC §4.10, which is F-BX3 and waits on H-07 part (a). It is written on a processed or skipped day. How an absent session, a skipped day or a later session counts rests on rule 7, which is F-B12. None of that is written; the output says `withheld: F-B12`. So a skipped day can carry the flag while the class stays `null` (IC-88).

---

## 14. Added in version 0.2: points raised by the fixture authors and the blind implementer

### Notebook files

**IC-43. SOURCE FACT, direction and entry.** Both notebooks take the direction as the sign of the close of the fifth row less the open of the first row, and the entry as the open of the sixth row.

**IC-44. SOURCE FACT, the short side.** For a short both notebooks compute `stop = abs(highest high of the five rows / entry − 1)`, `stop_price = entry * (1 + stop)` and `target_price = entry * (1 − target_R * stop)`. The stop test is `high ≥ stop_price`. The target test is `low ≤ target_price` in 2026 and `low < target_price` in 2025.

**IC-45. SOURCE FACT, no test on equity.** Both notebooks take no trade when the share count equals zero. They have no test for a negative count, which equity below zero would give. No fixture covers it, and the two implementations are not compared there.

**IC-46. Flags of a notebook session.** They include the flags of its trade, as in the other files. A tie carries `ambiguous_bar`.

### Classes, times and flags

**IC-47. Code-file fills.** Every entry and exit in a Strategy B code file has the class `idealised:same_print_as_decision`.

**IC-48. `fill_ts` in bars** is the start of the bar whose price is used. It is a label of that bar and not the time of a print. For the first bar after a resumption it can lie a few seconds before the recorded resumption.

**IC-49. Statements about a run are not session flags.** SPEC §5.1 calls the regulatory fee "flagged" as unset and SPEC §2.3 calls locate availability "flagged" as unverified. Both describe a report. No session or trade carries a flag for them.

**IC-50. A fill at an extended price carries no flag.** An opening order filled under `SG-reopen`, `SG-nextbar` or `nextbar_fill` is recognised by its `lifetime_rule`, its fill bar and the class `next_bar_open_proxy`. That class is given to a fill at an *extended* price. When the fill-reference bar exists, the class is the ordinary one, also under a sensitivity.

**IC-51. `pc_carried`** is raised whenever `pc_status = carried`, also in a session that a verified fact settles, and never in a warm-up session.

**IC-52. `carried_through_halt` and `carried_through_notrade`** belong to Strategy A. A Strategy B position held across a verified gap carries neither.

### Orders

**IC-53. What an opening-order row shows.** `lifetime_rule` is the run's setting; under `notrade_record = nextbar_fill` it is `SG-nextbar` on an order that setting extends. `entry_expiry_ts` is the `F-AX3` time, except where the setting applies to the gap's class: then it is the end of the bar that fills the order, or the session's close when no later bar exists. A search that ends at a `G-data` minute has no sensitivity: the row shows the run's own `lifetime_rule` and the `F-AX3` time.

**IC-54. An extended order that finds no bar in Strategy B** stays live to the session's close. It is therefore still working at every later decision (IC-26).

**IC-55. Both halves of a reversal are sent at the same moment.** Each is recorded, with its own outcome, also when the other finds no price. A closing half that finds a price later than the opening half fails still closes the trade (SPEC §2.5). Modelling stops after both.

**IC-56. A known halt is tested before the share count** in Strategy B as well (IC-12, tests 6 and 7).

### What a decision and a session show

**IC-57. A `G-data` decision bar** is listed as `decision_bar` alone. SPEC §2.6 gives `vwap_input` to "any other bar". It is added only when another bar is missing too.

**IC-58. A decision left `unresolved`** shows `band_window_status`, `window_dates`, `passed_over` and `position_before`. Its prices are `null` and its flags are empty, because it was not taken.

**IC-59. Unknown input while an order is working.** The decision is `unresolved` and modelling stops, as at any other decision.

**IC-60. A missing dividend amount in `.code`.** `pc_status` is `undefined` and `PC` is `null`. `PC_raw` keeps its value: `.text` and `.code` take the same `PC_raw` (SPEC §4.8).

**IC-61. `unpriced_context` for a verified gap.** Under `unpriced_any` and `notrade_record = unpriced` the minute is verified and the session still has no return. The context names where the missing bar was. No other flag stands beside the one IC-16 or IC-24 gives.

**IC-62. Which term sets the size** is decided without `A` (SPEC §0.3), so it is also stated when `A` is unknown, zero or negative.

### Second source

**IC-63. A source that cannot be used is not used at all.** An adjusted series, or one without a convention proof, neither recovers a bar nor contradicts a class.

**IC-64. A second-source bar inside a halt record** never recovers the minute, whatever class the table gives it. SPEC §4.8 says the halt record governs, and that is read as the outcome of the recovery attempt SPEC §2.5 and VAL §8.5 ask for. The class stays as listed, a `G-notrade` minute inside a halt record included.

**IC-65. A recovered minute that is not the last one** leaves `pc_status` as `carried` when the last bar is missing with a verified class. The session also carries `recovered_second_source` when the recovered bar was read (IC-10): here, when it is the bar carried.

**IC-66. `pc_rule = strict`** treats the previous close as undefined by a verified fact only if every minute after the latest bar is verified. One `G-data` minute among them makes it unknown.

### Figures of a cell

**IC-67.** Maximum drawdown is a positive fraction: the largest fall from a running peak, divided by that peak. With no session to describe, the figures are `null` and `n` is 0. With no observed range, `or_low` and `or_high` are `null`. A cell with no evaluated session has no class and no headline.

### Code files

**IC-68. Zero volatility.** `0.02 / 0` is infinite in IEEE arithmetic, so the listing's `min` gives the cap in both languages. INFERENCE; nothing was run.

**IC-69. A price that is not a number in a row a listing keeps** is NOT VERIFIED (SPEC §4.10). The day's `literal_input_status` is `unresolved`, except on the file's first day, which has no status. The arithmetic of SPEC §4.10 is built as written, and no other figure of a code file is asserted or compared from that day on. A notebook takes no trade when its share count is not a finite number; that is not compared either.

**IC-70. A day in the data that the calendar does not list** is a day of the file in notebook and code files. It has no session record and no input status. Its trades and decisions are listed.

## 15. Conflicts in the register, built one way and waiting for your decision

These are not silences. Two passages say different things, or a passage leads somewhere its own principle does not. The built reading is provisional. Each one is in the milestone report.

**IC-71. A price above the upper band and exactly on VWAP, no position held.** SPEC §4.1 and VAL B-7 say no entry in any file. The rules of SPEC §4.2 for `B0-paper` and `B1-paper` test the band only, so they enter. Built: §4.2. It affects `B0-paper`, `B1-paper`, `B2-paper` and both `.text` files. `.code` and the code files do not enter under either passage.

**IC-72. A flat first candle and bar 09:35 missing by a data gap** (paper files of Strategy A, and `E2`). The table of SPEC §2.7 leaves the session unpriced. The principle above that table says a day is a zero when a system with complete data would not have traded, and with `d = 0` it would not have. Built: the table.

**IC-73. The observed range.** VAL §8.5 takes the range from "the priced sessions of the same cell". Taken literally, that includes the zeros recorded after equity became unknown, which the same section keeps out of every descriptive figure. Built: IC-39, the sessions before the first unpriced one.

**IC-74. The upper limit of `λ_stop`.** SPEC §2.3 says only that it is above zero. With 60 seconds or more, the closing order is not live until after the open that `SX-next` prices it at. Built: accepted, as the text stands.

**IC-75. An extended order that never fills, and a later input that is unknown** (`SG-nextbar` and `nextbar_fill` only, Strategy B). The order works to the close, so nothing could have traded later and the result is a certain zero. That is the principle of SPEC §2.7. IC-59 leaves the session unpriced, as for any other unknown input. Built: IC-59.

**IC-83. An entry and a scheduled exit at the same print.** Bars from the entry onward are missing to the close with class `G-notrade`. SPEC §2.6 prices the scheduled exit at the close of the latest existing bar. VAL §3, assertion 7, says that an exit which is not at a resting level takes its price from a later bar, and that no print is both the entry and the exit. In a paper file of Strategy B the latest bar is the entry's own bar, so both are the same print. In Strategy A they are the open and the close of one bar. Built: SPEC §2.6, with the flag `scheduled_exit_carried`. The same conflict arises when an extended order (IC-21) fills at the open of the last regular bar and the scheduled exit takes that bar's close. The causality test lets through these two cases, counts them, and lets through nothing else.

## 16. Added in version 0.3: remaining points of the blind implementer

**IC-76. What counts as read** (IC-10).
- The bars a session needs for its first test are read together, whether or not that test ends the day. For a paper file of Strategy A, and `E2`, that is bars 09:30 to 09:35; for `E0` and `E1`, 09:30 to 09:34; for a notebook, the first six rows, or all rows of a shorter day.
- At a decision, the decision bar, the VWAP bars and the band window are read together, also when one of them leaves the decision `unresolved`.
- A window that was formed used its observations. A window that was not formed used none and raises no flag.

**IC-77. A closing order whose search fails** stops the modelling at the decision that sent it. Later decisions have no record.

**IC-78. An undefined band while an order is working** carries `band_undefined_market_fact`, and neither `closed_band_undefined` nor `held_band_undefined`. A carried price keeps its own flag.

**IC-79. A run that sets a field its file does not have.** An entry level, a margin scenario or a cost given to a file without one is refused with that field's reason. `delays` and `lambda_stop` are ignored there. `lambda_stop` is tested at every entry level of a Strategy A `-exec` file.

**IC-80. An invalid volume** stops the loader with an error. It is a fault of the input and has no refusal reason.

**IC-81. "Logged"** in SPEC and in this file means the program's own log. The interface has no field for it, and it is not compared between programs.

**IC-82. The band audit of a code file** (IC-41) starts at the oldest row the window holds, also when the window reached the start of the file.

## 17. Added in version 0.4: points of the read-only audit

**IC-84. Halt records are read one by one.** Two records that touch are not joined. A minute that no single record covers is not `G-halt` (IC-19). When two records cover the same minute, the one that ends later counts, and one with no resumption ends last: trading resumes only after both.

**IC-85. `equity_status` stands on every order row** (SPEC §0.3; VAL §3, assertion 19). It is the status of the session.

**IC-86. Cost values.** `Grid` takes the levels of VAL §5 and no others: `s_in = s_out` and `s_stop` each from 0, 0.0025, 0.005, 0.01, 0.015, 0.02 and 0.03 dollars; `c` from the file's own paper commission, 0.0035 and 0.005. The scenario `fixture` takes any four decimals of zero or more. It exists so that a test can tell the four costs apart. It is not a cost scenario of the register.

**IC-87. Values that no rule covers are errors of the input.** `history_start`, `first` and `last` are calendar sessions in that order; anything else stops the loader, as an invalid volume does (IC-80). Notebook and code files have no use for `first`, and it is not checked there. A run that is refused is refused before its data and dates are looked at. In a `fixture` margin both caps are decimals above zero; anything else is refused with `margin_not_defined`. An extra key inside `cost` or `margin` is refused with that field's reason.

**IC-88. Completeness of a code file.** Row B-41 of VAL §2 makes a cell `incomplete` when a session the listing *processed* has unresolved inputs. How a skipped day or an absent session counts is F-B12. The class is therefore `incomplete` when at least one processed day is `unresolved`, and `null`, not decided here, otherwise.

## 18. Conventions inside a rule that waits for your decision

A different answer to the decision can change or remove the convention. None of them answers it.

| Decision | Conventions |
|---|---|
| H-07 (a), (c) band window | IC-15, IC-41, IC-42, IC-58, IC-76, IC-78 |
| H-07 (b) volatility window | IC-14, IC-37 |
| H-08 costs | IC-34, IC-39, IC-86 |
| H-11 order lifetime | IC-21, IC-22, IC-23, IC-26, IC-50, IC-53, IC-54, IC-75 |
| H-12 no-trade minute | IC-23, IC-24, IC-25, IC-53, IC-61, IC-75 |
| H-13 completeness | IC-11, IC-39, IC-67, IC-73 |
| H-14, H-18 a bar missing in the session | IC-18, IC-20, IC-27, IC-28, IC-57, IC-77, IC-83 |
| H-15 missing opening bar | IC-14, IC-16, IC-61, IC-72 |
| H-16 previous close | IC-28, IC-51, IC-60, IC-65, IC-66 |
| H-17 equity | IC-37, IC-38, IC-59, IC-62, IC-85 |
| F-B12 | IC-42, IC-88 |

## 19. What the specification files leave out

**Sections of SPEC that are in no rule module.** §0.1 and §0.2, whose content is in each configuration block. §1.4 and §4.7, the authors' published figures: they are targets for a reconciliation with real data. The preamble of §4, on sources. §5.3, `CM-quote`, which is not built. §6, the list of open items.

**Figures the register asks for that no output holds yet.** None affects a trade. They belong to the reporting step and have no fixture.
- realised account risk at the stop, and participation `N/V` (SPEC §2.3);
- the count of `B1-paper` decisions above the band and below VWAP (SPEC §4.2);
- the annualised return, and a hit rate, which VAL §8.1 names and does not define;
- the opening-range size and the overnight gap of unpriced sessions (VAL §8.5, step 3);
- the break-even all-in cost per share (VAL §5).
