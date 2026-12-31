# Interface: inputs and outputs

**Prototype, provisional configuration.** Version 0.6.3, 31 December 2026, which changed nothing in this file.

This file says what goes into an implementation and what comes out. It holds no trading rule. The rules are in `specs/`. Both implementations and every fixture use this one format, so that their outputs can be compared field by field.

All data is synthetic. Every date is in the year 2099, so no synthetic row can be mistaken for a market record.

---

## 1. The input data set

One JSON object. Prices are **strings** holding a decimal number, exactly as delivered. A price that is not a number is written `"NaN"`. IC-87 says what a decimal string is.

| Key | Content |
|---|---|
| `calendar` | List of `[date, close]`, one for each exchange session, in order. `close` is `"16:00"` or the early close. A weekday that is not in the list is not a session |
| `primary` | List of rows `[date, time, open, high, low, close, volume]`, sorted, one for a minute (IC-87). `time` is the bar's start, `"HH:MM"`. `volume` is an integer above zero (IC-80). Rows can lie outside the session: the vendor may deliver them |
| `second` | `null`, or `{"adjusted": bool, "convention_proof": bool, "rows": [...]}` with rows in the same form. Usable only when `adjusted` is false and `convention_proof` is true. Otherwise its rows are not read at all, whatever they hold (IC-63) |
| `gaps` | List of `[date, time, class]`: the class of one missing minute, `G-halt`, `G-notrade` or `G-data`. A missing minute that is not listed has no class |
| `halts` | List of `{"date", "start", "end"}`. Times are `"HH:MM:SS"`. `end` is the recorded resumption, or `null` when trading did not resume that day |
| `dividends` | List of `{"ex_date", "amount"}`. `amount` is a decimal string, or `null` when the record has the date and no amount. One record for a date; two are an error of the input (IC-87) |
| `ssr` | Short-sale restrictions: `{"date", "carried": true}`, or `{"date", "time": "HH:MM:SS"}` when triggered in that session |

A compact form of the same data is used in fixture files. `tools/fixture_format.py` expands it. An implementation reads the expanded form only.

## 2. The run

| Key | Content |
|---|---|
| `spec_id` | One of the nineteen |
| `overrides` | Settings of the specification file changed for this run, for example `{"window_rule": "W-strict"}`. A value that the file does not list as its default or as a defined alternative is refused |
| `history_start` | First calendar session of the data |
| `first`, `last` | The date range of the run. Notebook and code files start at `history_start` and ignore `first` |
| `entry_level` | `-exec` files: `E0`, `E1`, or for Strategy A also `E2`. Other files: `null` |
| `delays` | `-exec` files: `{"feed", "wait", "proc", "tx"}`, decimal strings in seconds. At `E0` all four count as zero, whatever is declared. Other files: `null` |
| `lambda_stop` | Strategy A `-exec` files: decimal string, seconds, above zero. Other files: `null` |
| `cost` | `-exec` files: `{"scenario": "Gross"}`, `"Paper cost"`, `"S1"`, `"S2"`, or `{"scenario": "Grid", "s_in", "s_out", "s_stop", "c"}`. All four are decimal strings, each a level of VAL §5 (IC-86). Other files: `null` |
| `margin` | `-exec` files: `{"scenario": "M-1x"}` or `"M-maint-ref"`. The caps are in the configuration block, under `manifest_fields.margin_scenarios.cap_table`, `[long, short]`. Other files: `null`. The cap of a paper file is `fixed.cap` |

**Test inputs.** A second object, handed over beside the run and never inside it: `run(data, run, test_inputs=...)`. IC-89 says what it can hold. An ordinary run has none. It is not part of a run manifest, and no specification file lists one

**Refusals.** The output is `{"status": "refused", "refusal": <reason>}` and nothing else, apart from the label and the settings. Those are the file's own values, before any override, and `null` for an unknown spec ID. The test inputs are shown there too. Reasons, tested in this order:

| Reason | When |
|---|---|
| `unknown_spec` | The spec ID is not one of the nineteen |
| `unknown_field` | The run has a key that is not in the table above |
| `test_input_not_defined` | A test input that IC-89 does not allow, or a run that also sets the field it replaces: `cost`, `margin`, or the same key inside `overrides` |
| `setting_not_defined` | An override names a setting the file does not have, or a value that is neither its default nor a defined alternative |
| `entry_level_not_defined` | The entry level is not defined for the file |
| `delay_condition` | At `E1` or `E2`, the four delays do not give `0 < Δ < 60 s`, or one of them is negative; or `lambda_stop` is not above zero |
| `margin_not_defined` | The margin scenario is not one of those above, or the object has another key. Not tested when a test input sets `cap` |
| `cost_not_defined` | The cost scenario is not one of those above, a `Grid` value is not a level of VAL §5 (IC-86), or the object has another key. Not tested when a test input sets `cost` |

## 3. The output

```
{ "label": "prototype, provisional configuration",
  "status": "completed",
  "spec_id": ..., "settings": { every setting and its value }, "run": { the run as given },
  "test_inputs": { as given } or null (also for an empty object),
  "sessions": [...], "trades": [...], "decisions": [...], "orders": [...], "cell": {...} }
```

A field that does not apply, or has no value, is `null`. Lists of flags are sorted and hold no duplicate. Times are `"HH:MM"` for a bar and `"HH:MM:SS"` for a timestamp, with a decimal part only when it is not zero.

### 3.1 `sessions`

One record for each calendar session from `first` to `last`; for notebook and code files, from `history_start` to `last`.

**Paper and `-exec` files**

| Field | Content |
|---|---|
| `date` | |
| `status` | `priced`, `unpriced` or `warmup` |
| `equity_status` | `known` or `unknown` |
| `A` | Equity the session reads; `null` when unknown. In a `fre` run, `A_ref` |
| `net`, `ret` | Dollar result, and that over `A`. Both `null` unless the status is `priced`. Both 0 on a day without a trade |
| `flags` | Every flag raised in the session, those of its trades and decisions included |
| `unpriced_context` | Sorted list of the `gap_context` values of the unknown inputs that left the session without a return; empty otherwise. At the point where modelling stops, every unknown input tested at that point is listed: the session inputs together (`opening_input`, `previous_close`), or those of one decision together (`decision_bar`, `vwap_input`, `band_window`), or `fill_reference`, `open_position`, `scheduled_exit`. `vol_window` is added when a position was opened with an unresolved volatility. Unknown equity adds nothing here. `execution_unobservable` cases list the context too |

Strategy A adds:

| Field | Content |
|---|---|
| `direction` | 1, −1 or 0; `null` when an opening bar is missing |
| `stop`, `P_ref`, `R_plan` | The stop, the price the size is computed from (`O[09:35]` in a paper file, `C[09:34]` in an `-exec` file) and the planned risk. `null` when there is no direction |
| `size_rule` | `risk` or `cap`, when the session reached test 7 of IC-12, also when `A` is unknown. `null` otherwise |

Strategy B adds:

| Field | Content |
|---|---|
| `Oday` | Open of bar 09:30, `null` when missing or invalid |
| `pc_status`, `PC_raw`, `PC` | SPEC §4.8. `PC` is after the dividend step where the file has one. `null` prices when undefined, except for `PC_raw` in the case of IC-60. In a warm-up session all three are still given when they can be formed; when the previous session lies before `history_start` they are `null` |
| `vol_window_status`, `sigma_d` | `B2` files; `null` in the others |
| `vol_dates` | `B2` files, when the status is `complete`: the 15 session dates, newest first. `null` otherwise |

**Notebook files.** `date`, `A` (equity read), `net`, `ret`, `aum` (equity written), `flags`, `direction`, `stop_ratio`, and `row`: `first` (the first day of the file, not traded), `processed`, or `absent` (a calendar session with no row). All figures are the notebook's own. An absent session has `null` figures. On the first day `aum` is the starting capital and every other figure is `null`. On a processed day without a trade `net` and `ret` are 0. `direction` is `null` on a day of five rows or fewer, and `stop_ratio` is `null` when no ratio is formed. `flags` include those of the trade (IC-46)

**Code files.** The reconciliation table, and nothing else:

| Field | Content |
|---|---|
| `date` | |
| `literal_row` | `not_in_loop`, `skipped`, `processed` or `absent` |
| `literal_input_status` | `resolved`, `unresolved`, or `null` for the first day of the file |
| `literal_aum_source` | `written` or `unwritten` on a processed day; `null` otherwise |
| `aum_read`, `shares`, `orders`, `gross`, `commission`, `net` | Processed days; `null` otherwise |
| `ret`, `aum` | What the listing's table holds in that row: on a skipped day and on the first day, `ret` is `null` and `aum` is the starting capital. `null` on an absent session |
| `spy_dvol` | The volatility the listing holds for the day, `null` when it has none. `B2` files; `null` in `B1` |
| `prev_close_adjusted`, `Oday` | As the listing forms them, on a processed day |
| `labels` | Sorted list of the labels of SPEC §4.10: `literal, inputs unresolved`; `literal, equity from an unresolved session`; `literal, equity restarted after a skipped row`. On processed days; an empty list otherwise |
| `flags` | `literal_input_unresolved`, where IC-42 says so |

### 3.2 `trades`

One record for each position, in order of entry.

| Field | Content |
|---|---|
| `date`, `side` | Side is 1 or −1 |
| `shares` | Integer, or `null` when the size is unknown |
| `entry_bar`, `entry_ref`, `entry_price`, `entry_class` | The bar whose price is used; the reference price; the price after slippage or spread; the fill class. For a B paper or code file the entry bar is the decision bar |
| `stop`, `target` | Strategy A. `target` is `null` where the file has none, and after a fill at or beyond the stop |
| `exit_bar`, `exit_ref`, `exit_price`, `exit_class` | The same for the exit. `exit_ref` is the stop or target level, the bar's open or a close, as the rule gives it |
| `exit_type` | `stop`, `target`, `through_stop` (exit after a fill at or beyond the stop), `signal` (a B decision) or `scheduled` |
| `stop_exit_ref` | Strategy A stop exits: `resting_level`, `gap_open`, `next_bar_open_scenario`, `after_halt`, `delayed`; `null` otherwise. Paper and notebook files use the first two and `null` |
| `result_per_share` | Net of every cost: `d·(exit_price − entry_price)` less the commissions per share. In a code file it is before commission, because the listing has a minimum per order |
| `net` | `shares × result_per_share`; for a code file, less the commission of its two orders. `null` in an unpriced session |
| `R_real`, `R_budget`, `R_stop` | Strategy A, paper and `-exec`. `R_real = d·(entry_ref − stop)`. `R_budget = net / (0.01·A)`, `null` when `net` is. `R_stop = result_per_share / R_real`, `null` when `R_real ≤ 0` |
| `adv_exit_ref`, `adv_exit_price`, `adv_net` | The `SX-adv` scenario, for `through_stop` exits; `null` otherwise. `adv_net` is `null` when `net` is |
| `account_risk` | Strategy A `-exec` files: the realised account risk at the stop (IC-90). `null` in every other file |
| `entry_participation`, `exit_participation` | `-exec` files: shares over the volume of `entry_bar`, and of `exit_bar` (IC-90). `null` in every other file |
| `flags` | The flags that belong to this trade |

Flags that belong to a trade: `ambiguous_bar`, `filled_through_stop`, `cap_bound`, `exit_after_halt`, `exit_ref_delayed`, `carried_through_halt`, `carried_through_notrade`, `scheduled_exit_carried`, `scheduled_exit_approx`, `closed_band_undefined`. A position still open when modelling stops has `null` in every exit field and in `result_per_share`.

### 3.3 `decisions`

Strategy B, paper and `-exec` files. One record for each decision taken, in order. No record in a warm-up session, in a session settled before its first decision (IC-14), or after modelling has stopped. The decision at which modelling stops is recorded with `action = "unresolved"` when an input of the decision itself is unknown, and with `null` in `p`, `sigma`, `UB`, `LB` and `vwap`.

| Field | Content |
|---|---|
| `date`, `tau` | `"HH:MM"` |
| `p`, `sigma`, `UB`, `LB`, `vwap` | `vwap` is `null` in `B0-paper`. `sigma` and the bands are `null` when the band is undefined |
| `band_window_status` | SPEC §4.5 |
| `window_dates` | When the status is `complete` or `substituted`: the 14 dates used, newest first. `null` otherwise |
| `passed_over` | The dates passed over between those, newest first, each with its status: `[[date, status], ...]`. Empty list when none; `null` when `window_dates` is |
| `position_before` | 1, 0 or −1: the position held at `τ`. An order still working has not changed it yet |
| `action` | `none`, `open_long`, `open_short`, `close`, `reverse_to_long`, `reverse_to_short`, `working` (an earlier order is still working, IC-26) or `unresolved`. It is what the rule decides; an opening order that is not sent, or finds no bar, still shows here |
| `flags` | `decision_price_carried`, `band_undefined_market_fact`, `closed_band_undefined`, `held_band_undefined`, `no_order_halt`, `entry_expired_no_print`, `execution_unobservable`, `no_order_zero_size` |

**Code files.** One record for each decision row of a processed day that has a later row: `date`, `tau` (the end of the row's minute), `p`, `sigma`, `UB`, `LB`, `vwap`, `signal`. The other fields are absent.

### 3.4 `orders`

`-exec` files. One record for each market order that was sent: every entry, every B position change, and the closing order after a Strategy A fill at or beyond the stop. Resting stops and targets, and the scheduled exit, have none. A reversal is two records, the closing order first.

| Field | Content |
|---|---|
| `date`, `kind` | `open` or `close` |
| `side` | Side of the position opened or closed |
| `shares` | As in the trade |
| `equity_status` | `known` or `unknown` (IC-85) |
| `decision_bar_end_ts`, `data_available_ts`, `decision_ts`, `order_submit_ts`, `order_live_ts`, `fill_ref_bar_start_ts` | SPEC §2.1, §4.6. For the closing order after a fill at or beyond the stop, only `order_live_ts` (the fill time plus `lambda_stop`) and `fill_ref_bar_start_ts` (the start of bar `b+1`) are given |
| `lifetime_rule`, `entry_expiry_ts` | Opening orders; `null` for closing orders |
| `outcome` | `filled`, `expired`, `unobservable` or `data_quality_unresolved` |
| `gap_class` | Class of the fill-reference minute when it is missing; `none` when it is missing without a class, and when the minute lies at or after the close; `null` when the bar exists |
| `fill_ts`, `ref_price`, `fill_class` | `null` when not filled |

A closing order that finds no price has the outcome `data_quality_unresolved`.

### 3.5 `cell`

| Field | Content |
|---|---|
| `class` | `complete`, `complete_recovered` or `incomplete`; `null` when no session was evaluated |
| `n_sessions`, `n_priced`, `n_unpriced`, `n_warmup` | `n_sessions` leaves out warm-up sessions |
| `unpriced_own` | Dates unpriced for a reason of their own |
| `unpriced_equity_only` | Dates unpriced only because equity is unknown |
| `equity_unknown_from` | First date read with unknown equity, or `null` |
| `recovered` | Dates that carry `recovered_second_source` |
| `headline` | `null` when the class is `incomplete`. Otherwise `total_return`, `ann_return`, `mean_ret`, `mean_ret_252`, `ann_vol`, `sharpe`, `max_drawdown` |
| `descriptive`, `or_low`, `or_high` | `null` unless the class is `incomplete`. The same seven figures. `descriptive` also has `n` and `of`. IC-67 says what they hold when there is nothing to describe |
| `band_vwap` | Files with the position rule `B1-paper`: `{"above_band_below_vwap": n, "below_band_above_vwap": n}` (IC-90). `null` in every other file |
| `flag_sessions` | `{flag: number of sessions}` for every flag that occurs, warm-up sessions left out (IC-90). An empty object when there is none |

`total_return` is the product of (1 + ret), less one; in a `fre` run it is the sum of the returns. `ann_return`, `mean_ret_252`, `ann_vol` and `sharpe` follow VAL §8.1 and IC-90. `ann_vol` and `sharpe` are `null` with fewer than two sessions or a zero deviation. In a `fre` run, `max_drawdown` is measured on one plus the running sum.

**Notebook files:** `cell` is `null`. **Code files:** `cell` is `{"withheld": "F-B12", "class": "incomplete" or null}`. The class is `incomplete` when at least one processed day has the status `unresolved`; otherwise it is `null`, not decided here (IC-88).

## 4. How two outputs are compared

- A fixture states some fields. Every stated field must agree. A stated list of trades must have the same length and order as the output's list.
- The two implementations are compared on every field of `sessions`, `trades`, `decisions`, `orders` and `cell`.
- Tolerance: IC-02.
- The event ledger of ARCH §6 is written by the engine only, on request. It holds the fields that this interface does not: `total_delay`, `gap_class`, `gap_context` and the evidence for the class on every missing bar a decision read, `fill_price_source`, the source bar of the previous close with the dividend taken off it, and the status of every window observation.
