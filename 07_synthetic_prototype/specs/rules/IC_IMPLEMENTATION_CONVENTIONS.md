# Implementation conventions

**Prototype, provisional configuration.** Written 28 December 2026 while the specification files were being split out. Version 0.6.3. Sections 14 to 20 were added that day and the next, after the fixture authors, the blind implementer and the auditor had reported what the text left open, after your review R10.1, and after the fresh review that it asked for. Version 0.6.1, of 30 December 2026, answers your review of the published version 0.6. It changed IC-63, IC-80, IC-83, IC-87 and IC-94, and nothing else in this file. Version 0.6.2, of the same day, answers your review of the published version 0.6.1. It changed IC-94 and nothing else in this file. Version 0.6.3, of 31 December 2026, makes the corrections of the audit of version 0.6.2. In this file it changed IC-35, which now says whose choice the rule is, one bullet of IC-94, and section 20.

The register (SPEC, revision 10.1.3) is silent on the points below. Two people building from it could reasonably do different things. Each point therefore gets one stated convention here, in the specification text, so that no fixture and no implementation settles it quietly.

- Each convention is **PROVISIONAL**. It is my reading, not a rule of either paper, and you have not approved it.
- None of them answers an H-numbered decision. Section 19 lists the conventions that work inside a rule still waiting for one.
- A convention was chosen for being the plainest reading of the neighbouring rule. Sections 1 to 13 were written before any program was run. Sections 14 to 20 were written after runs on synthetic bars, to settle a wording and never a figure.
- Lines marked **SOURCE FACT** are not conventions. They were read from the authors' own notebook or listing and were missing from the register.

---

## 1. Numbers

**IC-01. Arithmetic.** Paper files and `-exec` files are computed exactly, from the decimal prices as delivered: a level of 110.00 is 110, and a high of 110.00 touches it. Binary floating point is not used for any comparison or any rounding down. `σd` needs a square root; it is computed to at least 40 significant digits before the share count is rounded down. Notebook files and code files are the opposite: IEEE double precision, in the order the source writes the operations (SPEC §1.3, §4.10).

**IC-02. Reporting.** Outputs are reported as ordinary JSON numbers. Two outputs agree when they differ by no more than one part in 10⁹, or by 10⁻⁹ in absolute terms, whichever is larger. Integers, dates, times, labels and flags must be identical.

**IC-03. Library running sums.** The band average of a code file is the plain mean of the moves in the window, added in date order. The libraries use a running sum that can differ in the last binary digit. That difference is not reproduced. NOT VERIFIED against the authors' output; it can matter only at an exact tie.

## 2. Notebook files

**IC-04. SOURCE FACT, share count.** Both notebooks compute `shares = floor(min(A·0.01 / (entry·stop), 4·A / entry))`, where `stop` is the ratio of SPEC §1.3 and `A` is the equity in the previous row. The register gave the rounding and not the expression.

**IC-05. SOURCE FACT, short days.** Both notebooks take no trade on a day with five rows or fewer. The exit scan starts at the sixth row. The day's result is `shares·(price move) − shares·0.0005·2`.

**IC-06. The 2025 target.** `A-nb2025` has no target as coded: `target_R` is `inf`. That is a source fact. It is SETTLED and has no alternative. The strict target test stands in the notebook's code and is reached only when a target multiple is set. A test may set one as a test input (IC-89), for example 10, so that the coded calculation can be checked (VAL A-8). A target multiple is not a setting, not an alternative and not a variant of the strategy, and an ordinary run that asks for one is refused.

## 3. What an invalid price does inside the session being traded

**IC-07.** SPEC §4.8 defines an invalid price for the previous close and §4.5 uses it for the windows. Nothing says what an invalid price does elsewhere.
- *Any file except notebook and code files.* A bar in which any of the four prices is not a finite number above zero counts as a missing bar with class `G-data`.
- *Strategy A.* No other test is made. An open outside its own low–high range is used as delivered, because SPEC §2.3 and VAL A-24 depend on it.
- *Strategy B, session `t` itself.* A close outside its own bar's range makes that bar count as missing with `G-data` for every rule that reads it: the decision price, VWAP, a fill reference and the scheduled exit. An open outside its range does the same for bar 09:30 as an opening input. In any other bar such an open is used as delivered.
- A volume that is not a whole number above zero is refused by the loader. No rule covers a bar without volume.

**IC-08. Recovery of an invalid bar.** A bar that counts as missing under IC-07 can be recovered from the second source like any other `G-data` gap. What the second source's own bar must pass is IC-92.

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

**IC-17. Known and in force.** A halt stops an opening order when both hold at `decision_ts`: its notice has arrived (`start + δ_feed ≤ decision_ts`), and it is in force by the recorded times (`start ≤ decision_ts < resumption`). The recorded resumption time is used as it stands; no delay is added to it. VAL A-53 tests one such case. Assertion 6 of VAL §3 can be read the other way, and DEC lists the point for your answer: see section 15.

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

**IC-28. The latest existing bar.** Its close stands in for the missing last close only if every minute after it is `G-halt` or `G-notrade`. One `G-data` minute among them makes the exit unknown. SPEC §4.8 case 2 and §2.6 say this for the previous close and the decision price. The table of SPEC §2.6 for Strategy B says that a `G-data` minute after the last decision has no effect on the model. That row holds while the last regular bar exists. When it is missing, a `G-data` minute after the latest existing bar leaves nothing to show that this bar holds the last traded price. A `G-data` minute before the latest existing bar changes nothing: Strategy B tests nothing there, and later trades are known.

**IC-29. `scheduled_exit_approx`** is carried by every `-exec` trade that exits at the close of the last regular bar. A carried exit carries `scheduled_exit_carried` instead.

## 9. Sizes and flags

**IC-30. Which rule set the size.** `size_rule` is `cap` when the cap term is strictly smaller than the risk term, before rounding, and `risk` otherwise, a tie included. `cap_bound` is carried by a Strategy A trade of a paper or `-exec` file when the cap term is strictly smaller than the risk term, before rounding.

**IC-31. `B1-exec` has no leverage cap.** Its count is `floor(A / Oday)`. SPEC §4.6 speaks of `cap_d` for `B2` only. Every cap in SPEC §3 is at least 1, so none would bind.

**IC-32. `cap_d` values** are the figures printed in SPEC §3: 4.00, 3.33, 1.33, 1.11. They are not recomputed from the margin rates.

**IC-33. `no_order_zero_size` in Strategy B** is set at a decision that would have sent an opening order whose share count is zero or less. The file stays flat. A session with no signal does not carry it.

**IC-34. Paper cost.** In an `-exec` run with the scenario `Paper cost`, `s_stop` is 0. The ORB paper has no slippage, and Strategy B has no stop orders.

**IC-35. Short-sale restriction in Strategy B.** A restriction flag has no effect on a B file and is not reported by one: a short order is sent all the same. No source asks for this. It is a choice of this project, and since revision 10.1.3 SPEC §4.6 says so (F-BX5). Strategy A has the opposite rule in its `-exec` files, no short entry (SPEC §2.3, F-AX7), which is a choice of this project as well. Which rule you want is question `SSR` in DEC. It is open.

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

**IC-63. A source that cannot be used is not used at all.** An adjusted series, or one without a convention proof, is not read. It neither recovers a bar nor contradicts a class, and none of its rows is looked at: no price, no volume and no form of a row is tested. The two fields `adjusted` and `convention_proof` are read first, and they decide. A run with such a source gives the output of the same run with `second` set to `null`, whatever the rows hold.
- *A usable source with an invalid bar is another case.* It is read. A bar with an invalid price recovers nothing and still contradicts `G-notrade` (IC-92). An invalid volume in any of its rows stops the loader (IC-80).
- *Why this way.* Before version 0.6.1, IC-80 stopped the loader at an invalid volume without saying in which rows, and the two programs read the two conventions differently. An error in rows that no rule reads could then stop a run whose result they cannot change. SPEC §4.8 and VAL §8.5 use a second source only when it is unadjusted and has its own convention proof.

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

**IC-83. An exit in the entry's own bar.** Not approved, and not settled. SPEC §2.6 and the extended order lifetimes of SPEC §2.5 lead to exits that VAL §3, assertion 7, otherwise forbids. From revision 10.1 both texts name the conflict, and DEC lists it for your answer. Built, provisionally: the prices as SPEC gives them, in three cases and no others. This convention is about paper and `-exec` files. A notebook on a day of exactly six rows also enters and leaves in one row, because its code does (SPEC §1.3).
- **7a, carried scheduled exit.** The last regular bar is missing with class `G-notrade`, and every regular minute after the entry's fill bar is missing with class `G-notrade` or `G-halt`. The latest existing bar is then the fill bar, and SPEC §2.6 takes the exit from its close. In Strategy A this is so only when the entry is inside the stop and the fill bar reached neither the stop nor the target. "Reached" means by the file's own test: a price at the target is enough in a `.touch` file and not in a `.through` or `-exec` file (SPEC §1.1, §2.3). Flag `scheduled_exit_carried`, class `conditional_bar_scenario`. In a paper file of Strategy B whose entry is the close of its decision bar, the exit is that same close: one print is both, and the trade loses its costs. In every other case the two prices are the open and the close of one bar.
- **7b, ordinary scheduled exit.** An extended opening order (IC-21) fills at the open of the last regular bar. The scheduled exit takes that bar's close. In Strategy A this is so only when the entry is inside the stop and that bar reached neither the stop nor the target, by the file's own test, as in 7a.
- **7c, signal exit.** A paper file of Strategy B. An extended opening order fills at the open of bar `τ − 1`. The decision at `τ` closes the position at `p[τ]`, the close of that bar. An `-exec` file cannot do this: its orders are priced after the decision.
- **A level that a bar reached comes first.** In Strategy A a stop or a target that a bar reached takes the trade out in that bar, by the file's own test, from the entry's bar on. It is never passed over for a later scheduled exit, ordinary or carried, also when no bar follows.
- **What a bar cannot show.** A one-minute bar does not say how many trades the minute held. Its open and its close can be one print or two, and `fill_ts` is the start of the bar for both. So 7b, 7c, and 7a after an entry at an open, are no evidence of two different prints, or of an exit that came after the entry. No program, fixture or test claims that. An entry's bar with four equal prices is treated like any other: the two prices are then equal, and the trade loses its costs.
- **Outside the three cases** the only exit in the entry's bar is a stop or a target at its own level. One later bar, whatever its minute, takes the carried exit away from the entry's bar. When no bar exists after the entry, one `G-data` minute, or one without a class, leaves the session unpriced (IC-28). So does a last regular minute of class `G-halt` (SPEC §2.6). The class of that minute decides, and not the halt record: see IC-91. An exit after a fill at or beyond the stop is never priced in the fill bar (SPEC §2.3). With no later bar in the session it has no price, and the session is unpriced (SPEC §2.5).

**IC-91. A halt that begins inside the last minute.** SPEC §2.6 records no return when the last bar is missing and a halt is in force at the close, because the position cannot be closed in the session. Its table goes by the class of the last minute. A minute that a halt covers only in part, with no trade in the rest, is `G-notrade` (SPEC §2.6, "Principle"). The table then prices the exit, although the halt is in force at the close. Built: the class as listed (IC-64), so the exit is priced, flagged `scheduled_exit_carried`. The other reading looks at the halt record and records no return. The point was found by the independent implementer.
- *The same halt, with a bar for the last minute.* Something printed in that minute before the halt began, so the bar exists and no row of the table is reached. The exit is the ordinary scheduled exit at that bar's close, flagged `scheduled_exit_approx` only, and the halt is in force at the close here too. Built: that ordinary exit. The two halves are one question, and one answer should cover both.

**IC-17, the resumption time.** Not approved. The notice that a halt has begun counts from its arrival (`start + δ_feed`). The end of the halt counts from the recorded time, with no delay. VAL §3, assertion 6, says a halt notice is read only from its `data_available_ts` on, and it does not say whether the resumption is such a notice. If it is, an order sent between the resumption and its arrival is sent on something the strategy could not know. Built: the recorded time (section 6). The other reading adds `δ_feed` to the resumption as well: no order is sent until the strategy has heard that trading resumed. It changes whether an order is sent, never the price of one.

**IC-93. The adverse scenario can be the entry's own print.** Not approved. SPEC §2.3 prices `SX-adv` for a long at `min(L[b], O[b+1])`, with `b` the fill bar, and says in the same section that the entry print is never used as the exit price. VAL A-16 says the entry and exit reference prints differ. When the fill bar opens at its own low (its high, for a short) and the next bar does not open beyond it, the minimum is the open of the fill bar, which is the entry's price. Built: the formula as it stands. The figures concerned are `adv_exit_ref`, `adv_exit_price` and `adv_net`. `SX-next`, the result of record, is not touched. The other reading leaves out the entry print; bars do not show the low of the prints after it, so that reading needs a definition of its own.

## 16. Added in version 0.3: remaining points of the blind implementer

**IC-76. What counts as read** (IC-10).
- The bars a session needs for its first test are read together, whether or not that test ends the day. For a paper file of Strategy A, and `E2`, that is bars 09:30 to 09:35; for `E0` and `E1`, 09:30 to 09:34; for a notebook, the first six rows, or all rows of a shorter day.
- At a decision, the decision bar, the VWAP bars and the band window are read together, also when one of them leaves the decision `unresolved`.
- A window that was formed used its observations. A window that was not formed used none and raises no flag.
- A warm-up session carries no flag, whatever it read (IC-14).

**IC-77. A closing order whose search fails** stops the modelling at the decision that sent it. Later decisions have no record.

**IC-78. An undefined band while an order is working** carries `band_undefined_market_fact`, and neither `closed_band_undefined` nor `held_band_undefined`. A carried price keeps its own flag.

**IC-79. A run that sets a field its file does not have.** An entry level, a margin scenario or a cost given to a file without one is refused with that field's reason. `delays` and `lambda_stop` are ignored there. `lambda_stop` is tested at every entry level of a Strategy A `-exec` file.

**IC-80. An invalid volume** stops the loader with an error. It is a fault of the input and has no refusal reason. A volume is a JSON integer above zero. Zero, a negative number, a number with a fraction or a decimal point, `true`, a string and `null` are invalid. The test covers every row of the primary source and every row of a second source that can be used, whatever its date and minute. A second source that cannot be used is not read, so nothing in it stops the loader (IC-63).

**IC-81. "Logged"** in SPEC and in this file means the program's own log. The interface has no field for it, and it is not compared between programs.

**IC-82. The band audit of a code file** (IC-41) starts at the oldest row the window holds, also when the window reached the start of the file.

## 17. Added in version 0.4: points of the read-only audit

**IC-84. Halt records are read one by one.** Two records that touch are not joined. A minute that no single record covers is not `G-halt` (IC-19). When two records cover the same minute, the one that ends later counts, and one with no resumption ends last: trading resumes only after both.

**IC-85. `equity_status` stands on every order row** (SPEC §0.3; VAL §3, assertion 19). It is the status of the session.

**IC-86. Cost values.** `Grid` takes the levels of VAL §5 and no others: `s_in = s_out` and `s_stop` each from 0, 0.0025, 0.005, 0.01, 0.015, 0.02 and 0.03 dollars; `c` from the file's own paper commission, 0.0035 and 0.005. No other cost can be set in a run. Until version 0.5 a run could carry a scenario called `fixture`; it is now a test input (IC-89).

**IC-87. Values that no rule covers are errors of the input.** `history_start`, `first` and `last` are calendar sessions in that order; anything else stops the loader, as an invalid volume does (IC-80). Notebook and code files have no use for `first`, and it is not checked there. A run that is refused is refused before its data and dates are looked at. An extra key inside `cost` or `margin` is refused with that field's reason. A run has the form of `schemas/run.schema.json` and INTERFACE §2, in which every number is a decimal string. A JSON number there breaks the form, and what a program does with it is not defined.
- *A decimal string* is an optional minus sign, one or more digits, and an optional point followed by one or more digits. `1/3`, `1e3`, `.5`, `+1` and a string with a space are not decimal strings. As a price such a string is not a number; in a run or a test input it is refused with the reason of its field.
- *The form of the data* is that of INTERFACE §1 and `schemas/input.schema.json`: one calendar entry for a date, one row for a minute in `primary`, in `second` and in `gaps`, and prices and dividend amounts as strings. Data in another form are a fault of the input, and what a program does with them is not defined here. The rows of a second source that cannot be used are not looked at (IC-63), so their form does not matter. Two rows for one minute are for the data audit at R2 to find (VAL §1).
- *Two dividend records for one ex-dividend date* are an error of the input and stop the loader. The register does not say whether they add up or one replaces the other, and a guess would change the previous close.
- *A field of a run that should hold an object* (`overrides`, `delays`, `margin`, `cost`) and holds something else that is not `null` is refused with that field's reason. A `test_inputs` that is neither an object nor `null` is refused with `test_input_not_defined`.
- *A field that a run does not use is not looked at*, whatever it holds: `delays` at `E0`, where all four count as zero (INTERFACE §2), and `delays` and `lambda_stop` in a file that has neither (IC-79).

**IC-88. Completeness of a code file.** Row B-41 of VAL §2 makes a cell `incomplete` when a session the listing *processed* has unresolved inputs. How a skipped day or an absent session counts is F-B12. The class is therefore `incomplete` when at least one processed day is `unresolved`, and `null`, not decided here, otherwise.

## 18. Added in version 0.6: your review R10.1

**IC-89. Test inputs.** Some tests need a number that no specification file has: a target multiple in `A-nb2025`, another starting capital, another `cap_d`, or four costs that differ from each other. These are **test inputs**. A test input is not a setting. It has none of the four states of the register, it is in no configuration block, and it is no strategy, scenario, alternative or sensitivity. It is handed to a program beside the run, never inside it, so an ordinary run cannot carry one. Every number is a decimal string, as in a run; a JSON number is refused. An empty object is the same as none.
- `target_R`: `A-nb2025` only. A decimal above zero, the multiple in the notebook's strict target test. `inf` is not a decimal: it is the file's own value and is not handed over.
- `A_0`: any file. A decimal of zero or more, the starting capital.
- `cap`: `-exec` files only. `{"long", "short"}`, two decimals above zero, used as `cap_d`. The run's `margin` is then `null`.
- `cost`: `-exec` files only. `{"s_in", "s_out", "s_stop", "c"}`, four decimals of zero or more. The run's `cost` is then `null`.
- Anything else is refused with `test_input_not_defined`: another key, a value outside these bounds, a key the file does not take, or a run that also sets the field a test input replaces. For `cost` and `cap` that field is `cost` and `margin`, set to anything but `null`. For `target_R` and `A_0` it is the key of the same name inside `overrides`, at any value.
- The output shows the test inputs in a field of its own. The `settings` it lists are those of the run.
- An ordinary run follows INTERFACE §2 without an exception. `A_0` is in no file's settings, so any `A_0` inside `overrides` is refused with `setting_not_defined`. So is `target_R`, unless the file has that setting and the value is the file's own, which changes nothing: `inf` in `A-nb2025`, 10 in `A-nb2026`. A cost or margin scenario called `fixture` is refused with that field's reason. `M-paper` is refused in every `-exec` run: it is a fixed figure of the paper files (SPEC §3).

**IC-90. Reported figures added in version 0.6.** Each has its rule in SPEC or VAL. None changes a price, a size or an order.
- `account_risk`, on a Strategy A `-exec` trade (SPEC §2.3): `N·(R_real + s_in + s_stop + 2c) / A`. `I` and `f` are zero (SPEC §5.1). `null` when `N` or `A` is unknown. It is formed at the entry, so a position that is never priced out has it. After a fill at or beyond the stop it is the same expression, and it does not describe the exit that is modelled.
- `entry_participation` and `exit_participation`, on every trade of an `-exec` file (SPEC §2.3; VAL §7): the shares over the volume of the bar whose price is used. `null` when the shares are unknown; the second also when there is no exit. Nothing reads them.
- `band_vwap`, in the cell of a file with the position rule `B1-paper` (SPEC §4.2, F-B4): the number of recorded decisions with `p > UB` and `p < vwap`, and the number with `p < LB` and `p > vwap`. Every recorded decision that has the figures counts, whatever the position and whether or not the session is priced.
- `flag_sessions`, in the cell (SPEC §2.5): for each flag that occurs, the number of sessions that carry it. Warm-up sessions are left out. The count of days without planned risk (F-A3) is its entry `no_order_zero_risk`.
- `ann_return` and `mean_ret_252`, beside the other figures of a series (VAL §8.1): (1 + total return) to the power 252/n, less one, with n the number of sessions in the series; and the mean daily return times 252. `ann_return` is `null` in a `fre` run, whose equity does not compound, when 1 + total return is zero or less, and when the figure is too large for a double.

**IC-92. What a bar of the second source must pass.** A bar of the second source is used only if all four prices are finite numbers above zero and both its open and its close lie in its own low–high range. The test is the same for every file and every minute. A bar that fails recovers nothing. It is still a bar of the second source for that minute, so it contradicts the class `G-notrade` as SPEC §4.8 says: the minute is `G-data`, and it stays so, because there is nothing to recover it with. SPEC §4.8 calls a price outside its own bar's range invalid, and it would make no sense to repair a gap with an invalid price. The test is stricter than IC-07 is for a delivered bar, because nothing requires this bar to be used. A bar that passes contradicts the class too, and the minute is recovered. Both hold in any minute of a regular session and for every file. The sentence that says so stands in SPEC §4.8, on the previous close, and is worded for "a minute" without limit. A halt record still governs (IC-64), and a second source that cannot be used contradicts nothing (IC-63).

**IC-94. The frozen values.** The `fixed` block of a specification file is what a program trades. A program takes each value from the file. Where it does not, it holds the value it was written for, compares, and stops with an error when the file says something else. It never runs with a value of its own under the hash of a file that holds another one. The 1% in `R_budget` (SPEC §1.5) is `risk_fraction`, the same figure in the sizing rule.
- *Entry levels.* `entry_levels` is a list, and it counts as one value. A program runs only when the list is the one it implements: `E0`, `E1`, `E2` in the Strategy A `-exec` files and `E0`, `E1` in those of Strategy B, in that order. A list with another level stops the program. So does a list that lacks one of these, repeats one or has them in another order. Otherwise a run could ask for a level that nobody built, such as `EQ`, and get the prices of another one under its name.
- *Settings and manifest fields.* The same holds for the `settings` block, for the margin scenarios with their cap table, and for the cost model. A program runs only under a `value` that it implements, and only with `defined_alternatives` and scenarios that it implements. A label listed under `not_built` is implemented by nobody. A file that gives one as its value, as an alternative or as a scenario stops the program, and an ordinary run that asks for one is refused with the reason of its field, so no output carries the name of a rule that was not built.
- *One label, one state.* Inside one setting or one manifest field, a label stands in one place only: in use (`value`, `values`, `scenarios`), under `defined_alternatives`, or under `not_built`. A file that lists a label in two of these places contradicts itself and stops the program, also when the label names a rule that the program implements. A program reads the `not_built` lists for this test and for nothing else. Two labels are the same when their names are. The name of a label is the text before its first comma, without the white space around that text, and names are compared without regard to case. So `"Grid, at the levels of VAL §5"`, `" grid "` and `"GRID , at other levels"` have one name. White space and case are those of Unicode, as Python's `str.strip` and `str.casefold` apply them: a no-break space is white space. White space inside a name counts, and so does every other character: `"f re"` is not `"fre"`. The file lists `Grid, at the levels of VAL §5`, and its name is `Grid`, which is also what a run asks for. Names serve this test only. Everywhere else a label counts as it is written, so neither `"FRE"` nor `" fre"` asks for `fre`. A label that stands twice in the same list is no contradiction.
- *A scenario in the other list.* As with a setting, whose value and alternatives can change places, an implemented scenario may stand in use or as a defined alternative. A run can ask for it in both. The cap table names the margin scenarios of both lists and no other.
- *A setting that `fixed` follows.* `signal_reading` stands for a `position_rule` and a `previous_close` (SPEC §4.6), and `vol_window_rule` for `vol_returns` and `vol_divisor` (SPEC §4.9). The key `fixed_follows_setting` names these pairs. A file whose `fixed` block does not hold what the setting stands for stops the program: the output would carry the name of another rule.
- *Keys.* A key that is missing from one of these blocks, or one that the program does not know, stops it too. This goes down to the keys inside each setting and each manifest field; only `note` may be left out there. What the state labels, `decision`, `defined_in` and a note say is for people, and no program compares it. `tools/check_states.py` tests the state labels.
- *The block `manifest_fields`.* In an `-exec` file it is an object with its two fields. In every other file it is `null`. The ID under which a run names the file decides whether it is an `-exec` file. A program does not read the key `spec_id` inside the file for this. Anything else stops the program, and an empty object, an empty list and an empty text are not `null`. So does a file in which one of the three blocks is missing. The schema and `tools/check_states.py` refuse the same files. They go by the key `spec_id`, and `tools/build_specs.py --check` makes sure that it is the name of the file.
- *Outside the three blocks.* A program does not compare the other keys of the file, such as `instrument`, `run_class`, `register` and `fixed_follows_setting`, with anything. `schemas/spec_config.schema.json` and `tools/check_states.py` test their form, and `tools/build_specs.py --check` compares every file with the text it is built from.
- *Order.* A file that fails one of these tests stops every run that names it, a run that would be refused included. The one exception is `unknown_spec`, because there is no file then.

## 19. Conventions inside a rule that waits for your decision

A different answer to the decision can change or remove the convention. None of them answers it.

| Decision | Conventions |
|---|---|
| H-07 (a), (c) band window | IC-15, IC-41, IC-42, IC-58, IC-76, IC-78 |
| H-07 (b) volatility window | IC-14, IC-37 |
| H-05 margin | IC-31, IC-32 |
| H-08 costs | IC-34, IC-39, IC-86 |
| H-11 order lifetime | IC-21, IC-22, IC-23, IC-26, IC-50, IC-53, IC-54, IC-75, IC-83 (7b, 7c), IC-17 |
| H-12 no-trade minute | IC-23, IC-24, IC-25, IC-53, IC-61, IC-75, IC-83 (7b, 7c) |
| H-13 completeness | IC-11, IC-39, IC-67, IC-73 |
| H-14, H-18 a bar missing in the session | IC-18, IC-20, IC-27, IC-28, IC-57, IC-77, IC-83 (7a), IC-91 |
| H-15 missing opening bar | IC-14, IC-16, IC-61, IC-72 |
| H-16 previous close | IC-28, IC-51, IC-60, IC-65, IC-66, IC-92 |
| H-17 equity | IC-37, IC-38, IC-59, IC-62, IC-85 |
| F-B12 | IC-42, IC-88 |
| Question `SSR`, short sales under a restriction | IC-35 |

## 20. What the specification files leave out

**Sections of SPEC that are in no rule module.** §0.1 and §0.2, whose content is in each configuration block. §1.4 and §4.7, the authors' published figures: they are targets for a reconciliation with real data. The preamble of §4, on sources. §5.3, `CM-quote`, which is not built. §6, the list of open items.

**Outputs the register asks for that no program writes yet.** The reporting system is **not complete**. `reports/REPORTING_REQUIREMENTS.md` lists every required output with its source, its field or calculation, the gate that needs it, its test and its state. Version 0.6 added the figures of IC-90. What is left falls in two groups:
- *Defined, and formed from records the programs already write.* The tables and counts of SPEC §2.3 to §2.7 and VAL §4, §5, §7, §8 and §8.5. They belong to a reporting step that is not written. Each is built, and passes its tests, before the report that shows it is issued, and a few before any run on real data. F1 waits for none of them (VAL §1; `reports/REPORTING_REQUIREMENTS.md` section 5).
- *Required, with no definition.* The hit rate, the opening-range size and the overnight gap of an unpriced session, the break-even all-in cost per share, the net result of a whole cell under `SX-adv` (VAL §8.1, `[AB3]`), and what makes a print suspect (VAL §5, `[AB3]`). No convention is given here, because each needs a choice that is not a matter of form.
