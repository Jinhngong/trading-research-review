# FINAL_CORRECTION_ADDENDUM_R2.md

**Revision 2 of the final reconciliation package.** Prepared 27 December 2026.

A second narrow correction pass, on the four matters raised by the third independent review. The review accepted C3, C4 and C5 as resolved, and accepted `E2` as a Strategy A sensitivity. Nothing accepted was reopened. This was a document correction only: no code, no fixture files, no tests, no backtests, no data, no vendor contact, no purchase. The package remains a draft pending your approval.

**Later revision.** `FINAL_CORRECTION_ADDENDUM_R3.md` (revision 3, the same day) qualifies three things recorded below: what `E1` and `E2` represent (D1), the order lifetime of the two gap sensitivities and the handling of unpriced sessions (D3). It also moves V3, V4 and V5 of §7 into the decision register as H-11 to H-13. Where the two differ, revision 3 governs. The quoted blocks below are the text as it stood at revision 2, kept in `revision_2_2026-12-27/`.

How to read this file:
- Each correction has a tag, `D1` to `D4`. The same tag marks every changed passage inside the final files.
- A quoted block is revised text, word for word as it now stands in the named file. The blocks were cut from the files by script.
- This file adds to `FINAL_CORRECTION_ADDENDUM.md` (revision 1). Where the two differ, this one governs.
- Revision 1 is kept in `revision_1_2026-12-27/`, and the 26 December package in `as_issued_2026-12-26/`.
- File short names: SPEC, VAL, CHECK, DEC, ARCH, DATA, REPORT, as in `FINAL_CHANGELOG.md`.
- Evidence: every determination here is INFERENCE from timing logic and from the package's own text. No new external source was read.

---

## 1. Summary

| Tag | Matter raised | Was the review right? | Resolution | Files changed |
|---|---|---|---|---|
| D1 | The delay sum left out the time between a bar arriving and the rule being evaluated | Yes | Total delay is defined directly as `order_live_ts − decision_bar_end_ts`. The order must be live strictly before the fill-reference bar starts. Applied to A `E1`, A `E2` and B `E1` | SPEC, VAL, ARCH |
| D2 | `λ_stop` was undefined, and the exit figures were presented as a central value and a bound | Yes | `λ_stop` is the whole time from the entry fill to the closing order being live. The two assumptions the figures need are stated. Neither can be guaranteed from bars, so both figures are labelled conditional bar-based scenarios | SPEC, VAL, ARCH, DEC, REPORT |
| D3 | A missing fill-reference bar was always priced at the next bar that exists | Yes | Three classes, set by evidence outside the bars: verified halt, verified no-trade minute, data gap. Order lifetime is defined. A data gap is never priced. Next-bar and reopening fills are labelled sensitivities | SPEC, VAL, ARCH, DATA, CHECK, DEC |
| D4 | VAL §8.2 required a minimum effect; VAL §10 required only a positive result | Yes | The minimum effect is the promotion bar. No other threshold is added | VAL, DEC, CHECK, REPORT |

`E2` is now recorded as accepted: reported apart from the `E1` headline, never in place of it, and counted in the trial ledger (SPEC §2.2 and §6 item 10, VAL §8.4, DEC).

Four points go further than the review's wording. Each follows from a question the review asked, and each is listed for your acceptance in §7:
- A new fill-in, F-AX3, for order lifetime.
- The choice of "no fill" as the result of record for a verified no-trade minute.
- Leaving unpriced sessions out of the return series, with their count shown.
- Withdrawing the "favourable" exit figure of revision 1.

---

## 2. D1 — the end-to-end delay

**Finding.** The review is right. Revision 1 wrote `Δ = δ_feed + δ_proc + δ_tx` and also allowed `decision_ts` to be later than `data_available_ts`. A system that waited 50 seconds before evaluating the rule would have passed the stated band and still missed the fill-reference bar.

**Resolution.**
1. Total delay is defined by its end points: `Δ = order_live_ts − decision_bar_end_ts`. Nothing between the two can be left out.
2. The parts are kept as a breakdown only, now four: feed, wait, processing, transmission.
3. The condition is stated on timestamps: `order_live_ts < fill_ref_bar_start_ts`, strictly, where the fill-reference bar starts 60 seconds after the decision bar ends.
4. It applies from each level's own decision bar:

   | Level | Decision bar ends | Order must be live strictly before |
   |---|---|---|
   | A `E1` | 09:35:00 | 09:36:00 |
   | A `E2` | 09:36:00 | 09:37:00 |
   | B `E1` | `τ` | `τ + 60 s` |

5. In a bar-only run the delays are declared, not measured. A manifest whose declared delays break the condition is refused for that level. `E0` is exempt because it is idealised.
6. The event ledger gains the two end points and the total. The validation chain now runs from the end of the decision bar to the fill, with one strict step.

**Revised passages.**

*SPEC §2.1 — event table, total delay, timing condition.*

> | Step | Time | What is known |
> |---|---|---|
> | 1 | `decision_bar_end_ts` = 09:35:00.000 | Bar 09:34 completes. `C[09:34]`, `H1`, `L1`, direction and stop are fixed |
> | 2 | `data_available_ts` = step 1 + `δ_feed` | The completed bar reaches the strategy |
> | 3 | `decision_ts` = step 2 + `δ_wait` | Direction, stop and size are computed, from bars 09:30 to 09:34 only. `δ_wait ≥ 0` is any time between the bar arriving and the rule being evaluated |
> | 4 | `order_submit_ts` = step 3 + `δ_proc` | Order leaves |
> | 5 | `order_live_ts` = step 4 + `δ_tx` | Order can take part in trading at the venue |
> | 6 | `fill_ref_bar_start_ts` = step 1 + 60 s | The fill-reference bar begins. Step 5 must come strictly before this |
> | 7 | `fill_ts` ≥ step 6 | Fill: the first eligible print at or after step 6 |
>
> The open of bar 09:35 is the first eligible trade at or after 09:35:00.000. That print can occur before step 5. **An order that depends on the 09:34 close cannot be assumed to take part in it.**
>
> **Total delay `[C1]` `[D1]`.** `Δ = order_live_ts − decision_bar_end_ts`. That is the definition: everything between the end of the decision bar and the order being live, whatever causes it. The four parts in the table are a breakdown of it, `Δ = δ_feed + δ_wait + δ_proc + δ_tx`, each zero or more. Revision 1 left out `δ_wait`. `Δ` is strictly positive for any real system. No part has been measured, and no feed or broker is named.
>
> **Timing condition `[D1]`.** `order_live_ts < fill_ref_bar_start_ts`, strictly. With the definition above this is the same as `0 < Δ < 60 s`. It applies to `E1` and `E2` in Strategy A and to `E1` in Strategy B, each counted from its own decision bar.
> - A manifest whose declared delays do not satisfy the condition is refused for that entry level.
> - In a bar-only run the four parts are declared in the manifest, not measured. Any declaration that satisfies the condition gives the same fills.
> - `E0` is exempt because it is idealised: it sets `Δ = 0`, so its order is not live before its fill reference.

*SPEC §2.1 — admissibility rule, point 2.*

> 2. *Fill reference.* The fill reference is the open of the bar that starts 60 seconds after the decision bar ends, at `fill_ref_bar_start_ts`. Under the timing condition the order is live strictly before that bar begins, so its open prints after the order is live `[D1]`.

*SPEC §2.2 — the two rows that changed.*

> | Level | Decision bar | Fill reference | Valid when | Status and use |
> |---|---|---|---|---|
> | `E2` | 09:35 | `O[09:37]` | `0 < Δ < 60 s`, with `Δ` counted from 09:36:00, so the order is live strictly before 09:37:00 | Causally admissible. Direction, stop and size are the same as `E1`; the only extra input is `C[09:35]`, used by the pre-submission check in §2.3. Class `sensitivity`: reported apart from the `E1` headline, never in place of it, and counted in the trial ledger. Accepted in review on 27 December `[C1]` `[D1]` |
> | `EQ` | 09:34, plus quotes delivered by `decision_ts` | First eligible quote stamped strictly later than `order_live_ts`, with the four delay parts declared in advance `[D1]` | Quote data is licensed | Executable. Replaces the bar levels when available |

*SPEC §4.6 — Strategy B.*

> For B the decision bar ends at `τ`, so `decision_bar_end_ts = τ`, `fill_ref_bar_start_ts = τ + 60 s` and `Δ = order_live_ts − τ`. The timing condition of §2.1 applies unchanged: `order_live_ts` is strictly earlier than `τ + 60 s` `[D1]`.

*VAL §3 — assertions 2 and 4, and the new negative test.*

> 2. For every order that is not idealised: `decision_bar_end_ts ≤ data_available_ts ≤ decision_ts ≤ order_submit_ts ≤ order_live_ts`, and `total_delay = order_live_ts − decision_bar_end_ts > 0`. For a bar-based fill, `order_live_ts < fill_ref_bar_start_ts ≤ fill_ts`, the first inequality strict. This holds for `E1` and `E2` in A and `E1` in B, each from its own decision bar `[C1]` `[D1]`.
> 4. A fill with `fill_class = causal_bar_approx` takes its price from the open of a bar that starts at or after `fill_ref_bar_start_ts`, which is 60 seconds after the end of the latest bar its decision read `[D1]`. No field of that bar, or of any bar between it and the decision bar, is an input to the decision, the size, or whether the order was sent. A `quote_based` fill takes a quote stamped strictly later than `order_live_ts` `[C1]`.

> - **Delay boundary `[D1]`.** A manifest whose declared delays give `order_live_ts ≥ fill_ref_bar_start_ts`, or a total delay of zero, is refused for `E1` and `E2`.

*VAL §2 — new fixtures.*

> | # | Situation | What differs by spec |
> |---|---|---|
> | A-33 | Declared delays at `E1` and `E2`: a total of exactly 60 s; a total of zero; a `δ_wait` that alone takes the total past 60 s; and a valid set with `δ_wait > 0` | The first three manifests are refused. The fourth runs, with `order_live_ts` strictly earlier than `fill_ref_bar_start_ts` `[D1]` |
> | B-20 | Declared delays at `E1`, as A-33, with `Δ` counted from `τ` | Same refusals; the valid set has `order_live_ts` strictly earlier than `τ + 60 s` `[D1]` |

*ARCH §6 — ledger fields.*

> | Field | Meaning |
> |---|---|
> | `decision_bar_end_ts` | End of the last bar the decision read `[D1]` |
> | `decision_ts` | When the rule was evaluated: `data_available_ts` plus the declared wait, which may be zero `[D1]` |
> | `total_delay` | `order_live_ts − decision_bar_end_ts`. Zero for `E0`; strictly between 0 and 60 s for `E1` and `E2`. In a bar-only run it is the sum of the declared parts, not a measurement. Replaces `delay_band` `[D1]` |
> | `fill_ref_bar_start_ts` | `decision_bar_end_ts` plus 60 s. `order_live_ts` must be strictly earlier `[D1]` |

*`E2` status — VAL §8.4 and DEC.*

> - `E2`, `SG-reopen` and `SG-nextbar` runs are `sensitivity` cells: counted, flagged as non-selective, reported apart from the `E1` headline and never in place of it `[D1]` `[D3]`.

> - `E2` (Strategy A only: check on the 09:35 close, fill at the 09:37 open) is a sensitivity, accepted in review on 27 December. It is reported apart from the `E1` headline and counted in the trial ledger `[C1]` `[D1]`.

---

## 3. D2 — the exit after a fill at or beyond the stop

**Finding.** The review is right on both points. `λ_stop` was used without a definition. And "central figure", "adverse bound" and "bracket" claimed more than bars can support.

**Resolution.**
1. `λ_stop = exit_live_ts − fill_ts`. It runs from the entry fill to the closing order being live, and covers the fill report, recognising the fill is at or beyond the stop, processing, submission and transmission.
2. The assumption needed for the exit to be complete by the next bar's first eligible print is condition 1: `fill_ts + λ_stop` is strictly earlier than that print, and a live market order in a trading market executes on arrival.
3. A second assumption is needed before the adverse figure says anything about the real exit, condition 2: the exit executes no worse than the prices bar `b` and the next open record.
4. Neither can be guaranteed from bars. So both figures are labelled **conditional bar-based scenarios**, `SX-next` and `SX-adv`. Neither is a fill and neither is an unconditional bound. The values are the ones revision 1 used; only their status changed.
5. `SX-next` stays the result of record because it follows the same one-bar convention as `E1`. The text says its error has no known sign.
6. The revision 1 sentence that a stop "triggers on arrival and executes as a market order" described broker behaviour. It is removed. The strategy closes with a market order on learning of the fill; how a broker treats a stop already through the market is not assumed.
7. The "favourable" figure existed only to state a bracket. With no bracket claimed, it is withdrawn.

**Revised passages.**

*SPEC §2.3 — the whole passage.*

> **Fill at or beyond the stop `[C2]`.** A market order cannot be un-filled, so rejecting a trade because of its own fill price would be a look-ahead. The causal treatment:
> - The trade stands and is kept in the trade ledger. `R_real = d · (P_fill − S)` is recorded and is zero or negative.
> - On learning of the fill, the strategy closes the position with a market order. That order is a later event than the entry. **The entry print is never used as the exit price.** How a broker handles a stop order whose trigger is already through the market differs from broker to broker and is not assumed here `[D2]`.
> - **Exit delay `[D2]`.** `λ_stop = exit_live_ts − fill_ts`: the whole time from the entry fill to the closing order being live at the venue. It covers the fill report reaching the strategy, recognising that the fill is at or beyond `S`, processing, submission and transmission. It is strictly positive and has not been measured.
> - Exit price under `CM-quote`: the first eligible bid (long) or ask (short) stamped strictly later than `fill_ts + λ_stop`, with `λ_stop` declared in advance.
> - Exit price under `CM-bar`: bars show neither where in the fill bar the entry printed nor any price after the bar's open, so the exit price cannot be observed. Two **conditional bar-based scenarios** are computed, both fixed before the run, with `b` the fill bar. Neither is a fill and neither is an unconditional bound `[D2]`.
>
> | Scenario | Long | Short | What it stands for | Use |
> |---|---|---|---|---|
> | `SX-next` | `O[b+1]` | `O[b+1]` | The exit priced at the first eligible print of the bar after the fill bar: the same one-bar convention as `E1`. If condition 1 holds the real exit happens earlier, inside bar `b`, so this is a stand-in whose error has no known sign | The result of record. Labelled `stop_exit_ref = next_bar_open_scenario` |
> | `SX-adv` | `min( L[b], O[b+1] )` | `max( H[b], O[b+1] )` | The worst price bar `b` and the next open record. No better than the real exit only if conditions 1 and 2 both hold | Shown beside every result |
>
> - **Condition 1, timing.** `fill_ts + λ_stop` is strictly earlier than the first eligible print of bar `b+1`, and a market order that is live in a trading market executes on arrival. Then the exit is complete by that print. Bars cannot confirm this, because the entry print can fall anywhere in bar `b`. It is certain only when the entry print falls within the first `60 s − λ_stop` of the bar.
> - **Condition 2, price.** The exit executes at a price no worse than those recorded by bar `b` and the open of bar `b+1`. This is not certain either: a market order executes against the quote, which can lie outside the bar's traded range, and a vendor's bar may leave out some kinds of execution.
> - Neither condition can be guaranteed from bar data. Every table therefore labels both figures as conditional scenarios. Revision 1 called them a "central figure" and an "adverse bound" inside a "bracket"; those words and the third, favourable, figure are withdrawn.
> - `s_stop` and commission are charged on each scenario as for any stop exit (§5.2). If bar `b+1` is missing, the closing-order rows of §2.5 apply `[D3]`.
> - The exit stands even if the market is back inside the stop at `O[b+1]`. The position is not re-opened.
> - The trade is flagged `filled_through_stop`, counted in P&L and `R_budget`, and excluded from `R_stop` statistics. Every result table reports the number of such trades, their share of the net result, and the net result under `SX-next` and under `SX-adv`. If the two differ in sign, the summary says so.

*SPEC §5.2 — the two stop-through rows of `CM-bar`, and the sentence under the block.*

> ```
> Exit, entry fill at or    P_out = O_{b+1} − d · s_stop            b = fill bar ; scenario SX-next, the result of record
>   beyond the stop         P_adv = worse(L_b or H_b, O_{b+1}) − d · s_stop      scenario SX-adv (L_b long, H_b short)
> ```

> The second stop row applies when `R_real ≤ 0` (§2.3). In the first stop row, a stop that triggers in the fill bar belongs to an entry that was inside the stop, so `worse(S, O_b)` is `S`. No row uses the entry print as an exit price `[C2]`. Both figures in the second stop row are conditional scenarios, not fills (§2.3) `[D2]`.

*VAL §2 — fixtures.*

> | # | Situation | What differs by spec |
> |---|---|---|
> | A-16 | `E1` fill at `O[09:36]` beyond the stop | Fill stands; `filled_through_stop`. `SX-next` at `O[09:37]` less `s_stop`; `SX-adv` from `min(L[09:36], O[09:37])` for a long and `max(H[09:36], O[09:37])` for a short. Both carry `fill_class = conditional_bar_scenario`. The entry and exit reference prints differ `[C2]` `[D2]` |
> | A-21 | Fill beyond the stop in a fill bar that has one print (`O = H = L = C`) | `SX-next` at the next bar's open. The result is not a zero-move round trip `[C2]` |
> | A-22 | Fill beyond the stop; the next bar opens back inside the stop | `SX-next` still at the next bar's open; the position is not re-opened; the result may be a gain; flag kept `[C2]` |
> | A-Q1 | Only if `CM-quote` is ever built: synthetic quote stream with an entry fill beyond the stop | Exit at the first eligible quote stamped later than `fill_ts + λ_stop`; never the quote that filled the entry. `λ_stop` is the declared time from the entry fill to the closing order being live `[C2]` `[D2]` |

*VAL §3 — new assertion 9. VAL §5 — cost grid row.*

> 9. A closing order after a fill at or beyond the stop has `exit_live_ts − fill_ts = λ_stop > 0`. With bars, its price carries `fill_class = conditional_bar_scenario` and is never reported as a fill or as a bound `[D2]`.

> | Dimension | Levels |
> |---|---|
> | Fill at or beyond the stop | Scenarios `SX-next` (the result of record) and `SX-adv` (SPEC §2.3), both reported in every cell and labelled conditional `[C2]` `[D2]` |

*ARCH §6 — ledger fields.*

> | Field | Meaning |
> |---|---|
> | `exit_live_ts`, `stop_exit_delay` | Closing order after a fill at or beyond the stop: when it is live, and `λ_stop = exit_live_ts − fill_ts` `[D2]` |
> | `stop_exit_ref` | For stop exits: `resting_level`, `gap_open`, `next_bar_open_scenario` (entry fill at or beyond the stop, bars), `quote` `[C2]` `[D2]` |
> | `fill_class` | `idealised` (with sub-label), `causal_bar_approx`, `quote_based`, or `conditional_bar_scenario` for an exit priced by `SX-next` or `SX-adv`, or by a priced closing-order row of SPEC §2.5 `[D2]` `[D3]` |

*DEC — settled item. REPORT — issue 2.*

> - A fill at or beyond the stop stands and is not rejected after the fact. It is closed at a later price, never at the entry print. With bars the exit is priced by two conditional scenarios, the next bar's open (the result of record) and an adverse one; neither is called a fill or a bound `[C2]` `[D2]`.

> | | |
> |---|---|
> | Fill through the stop | **I do not adopt rejection**, which both the High package and the review proposed. Whether a fill is beyond the stop is known only after the fill; cancelling the trade on that basis removes exactly the worst fills. Instead, as corrected in revision 1 `[C1]` `[C2]` `[C3]`: no order when planned risk is zero or less; no check on the 09:35 close at `E1`, because that close is not available in time (a checked level, `E2`, fills at the 09:37 open); and if a fill lands at or beyond the stop the trade stands and is closed at a later price, never at the entry print. With bars the exit is priced by two conditional scenarios, the next bar's open and an adverse one; neither is called a fill or a bound `[D2]`. The trade is flagged and counted |

---

## 4. D3 — a missing bar at a fill reference

**Finding.** The review is right. Revision 1 priced every gap at the next bar that exists. For a halt that can be a fair approximation of a reopening. For a feed fault it is not: the market traded, and the next delivered bar is not the first executable price.

**Resolution.** SPEC gains §2.5, which replaces the provisional rule for every `-exec` file, A and B.
1. *A gap shows only that no bar was delivered.* The engine may not infer the cause. The cause comes from evidence recorded in the data contract.
2. *Three classes.* `G-halt` needs a dated halt record. `G-notrade` needs the vendor's written convention and evidence the feed was delivering. Everything else is `G-data`, and every gap starts there.
3. *Order lifetime (F-AX3).* An opening order is live from `order_live_ts` and is cancelled at the end of the fill-reference minute if no fill has been modelled. A closing order never expires. No opening order is sent during a halt the strategy knows of.
4. *What the engine may infer* is written per class, in the opening-order table.
5. *A data gap is never priced.* The session is flagged `data_quality_unresolved`, no return is recorded, and it is reported separately.
6. *Next-bar fills survive only as sensitivities:* `SG-reopen` after a halt and `SG-nextbar` after a no-trade minute. Both are counted in the trial ledger.
7. *Closing orders* must be closed in the model, so a halt or a no-trade minute is priced at the first later bar, as a scenario. A data gap is still not priced.

Why the result of record for a no-trade minute is "no fill": the engine fills only at an eligible print, and none exists in the order's lifetime. The text says plainly that a real market order would probably have executed against the quote. For SPY, QQQ and TQQQ in the first minutes of the session this case should be close to empty, which is one more reason it needs evidence before a gap is placed in it.

**Revised passages.**

*SPEC §2.5 — new, in full.*

> ### 2.5 A missing bar at a fill reference `[D3]`
>
> This replaces the provisional rule of revision 1. It applies to every `-exec` file, A and B, wherever a rule prices an order at a bar's open: the entry levels, Strategy B's position changes, and the exit after a fill at or beyond the stop. Paper and notebook files are unchanged.
>
> **What a missing bar shows.** Only that the vendor delivered no bar for that minute. It does not show why. The engine may not infer a halt, an empty minute or a fault from the gap itself. The reason has to come from evidence outside the bars, recorded in the data contract before any strategy run.
>
> | Class | What it is | Evidence required |
> |---|---|---|
> | `G-halt` | A verified trading halt or pause, in the instrument or market-wide | A dated halt record from an official source, with start and resumption times |
> | `G-notrade` | A verified minute with no qualifying trade while the market was open | No halt record for the minute; the vendor's written convention that such minutes are omitted; and evidence that the feed was delivering in that minute |
> | `G-data` | A vendor outage, or any gap not shown to be one of the above | None. Every gap starts in this class |
>
> **Order lifetime (FILL-IN F-AX3).**
> - An *opening* order is any Strategy A entry and any Strategy B order that opens a position. It is live from `order_live_ts`. If no fill has been modelled by the end of the fill-reference minute, at `entry_expiry_ts = fill_ref_bar_start_ts + 60 s`, the strategy cancels it. The specification of record fills no opening order after that.
> - A *closing* order is the exit after a fill at or beyond the stop and any Strategy B order that closes a position. It does not expire: the model never abandons a position.
> - A Strategy B reversal is one closing order and one opening order. Each follows its own table.
> - No opening order is sent while a halt the strategy knows of is in force. Closing orders are always sent.
>
> **Opening orders.**
>
> | Case | Order | What the engine may infer | Result of record | Sensitivity |
> |---|---|---|---|---|
> | `G-halt`, known at the decision | Not sent (F-AX3). The halt notice is an input like any other, with its own `data_available_ts` (recorded halt start plus the declared `δ_feed`), and counts as known only if that is at or before `decision_ts` | That trading was halted and that the strategy could have known | No trade; zero return; `no_order_halt`; counted | None |
> | `G-halt`, not known at the decision: the halt begins later, or its notice arrives later | Sent | That an order was sent and no eligible print exists in its lifetime. Not whether it executed before the halt, was held, or was cancelled | No return recorded; `execution_unobservable`; reported separately | `SG-reopen`: fill at the open of the first bar after the recorded resumption, same session only |
> | `G-notrade` | Sent; live through the fill-reference minute; cancelled at expiry | That no qualifying trade printed. Not that a real market order would have gone unfilled: it would execute against the quote, at a price bars do not show | No modelled fill; zero return; `entry_expired_no_print`; counted; reported separately | `SG-nextbar`: fill at the open of the next bar that exists |
> | `G-data` | Sent | Nothing about the market | No return recorded; `data_quality_unresolved`; reported separately. The next observed bar's open is not treated as the first executable price | None |
>
> **Closing orders.** The position exists, so it must be closed in the model.
>
> | Case | Result of record | Flag |
> |---|---|---|
> | `G-halt` | The open of the first bar after the recorded resumption. If the halt was in force before the closing order was live, no earlier execution was possible. Otherwise the order may have executed before the halt, at a price bars do not show | `exit_after_halt` |
> | `G-notrade` | The open of the next bar that exists. No qualifying trade printed earlier | `exit_ref_delayed` |
> | `G-data` | No exit price is assumed. No return is recorded for the session; it is reported separately with the entry details | `data_quality_unresolved` |
>
> - The two priced rows are bar-based scenarios, not fills, and carry `fill_class = conditional_bar_scenario`. For the exit after a fill at or beyond the stop, that bar's open takes the place of `O[b+1]` in `SX-next` and `SX-adv` (§2.3).
> - If no later bar exists in the session, the case is treated as `G-data`.
>
> **Reporting.**
> - Every result table shows the number of sessions under each flag, the result under each sensitivity, and a note if the sign of the net result, or whether it meets the H-08 minimum effect, changes under a sensitivity.
> - A session with no return recorded is left out of the return series rather than entered as zero, and the count of such sessions is shown beside the result.
> - `SG-reopen` and `SG-nextbar` are class `sensitivity` and are counted in the trial ledger.
>
> **Data quality.** VAL gate R2 already requires that no gap in the sample is unexplained. A `G-data` gap whose cause is later confirmed as a vendor outage satisfies R2 but stays unpriced: the market traded and the prices are missing. Only bars from a second licensed source can price it, recorded as such.
>
> **Scope.** This subsection covers fill references. Gaps inside a holding period, away from a fill reference, stay with the R2 audit and the existing rule that a bar opening beyond the stop exits at that open.

*SPEC §2.3 and §4.6 — the two sentences that carried the provisional rule.*

> **Bars that must exist `[C1]` `[D3]`.** Bars 09:30 to 09:34 must all exist or no order is sent (F-A1). A missing fill-reference bar is handled by §2.5, which replaces the provisional rule of revision 1. Paper files are unchanged.

> - If the fill-reference bar is missing, §2.5 applies. An order that opens a position follows the opening-order table; an order that closes one follows the closing-order table; a reversal is one of each `[D3]`.

*SPEC §6 — gate sentence and items 9 to 11.*

> Which gate each item blocks `[C4]`: items 2 and 3 block the spec drafts and fixtures (gate S0). Item 10 is closed. Items 9 and 11 are needed at gate R2 and do not block Phase S, because fixtures supply their own gap classes and halt records. The rest block a Phase R gate or the freeze, not Phase S `[D3]`.

> | # | Item | Needs |
> |---|---|---|
> | 9 | An official source of trading-halt records, and its terms `[D3]` | Not yet identified or read. Needed to place any gap in class `G-halt` (§2.5) |
> | 10 | Whether `E2` is carried `[C1]` | Closed: accepted in review on 27 December as a Strategy A sensitivity |
> | 11 | Each vendor's written convention for a minute with no qualifying trade, and evidence of feed coverage `[D3]` | Vendor answer; already among the drafted questions. Needed to place any gap in class `G-notrade` |

*VAL §1 — gate R2.*

> | # | Gate | Artefact | Pass condition |
> |---|---|---|---|
> | R2 | Data contract and quality audit | Manifest, audit report, bar-convention proof per vendor, halt records and the gap-class table of SPEC §2.5 `[D3]` | No unexplained gaps in the sample; every gap at a fill reference has a class |

*VAL §2 — fixtures.*

> | # | Situation | What differs by spec |
> |---|---|---|
> | A-11 | A one-minute bar missing among 09:30–09:35 | Missing among 09:30–09:34: paper and `-exec` no trade; notebooks use the next rows. Bar 09:35 missing: paper files no trade; `E1` unaffected, because it does not read that bar; `E2` sends no order; at `E0` it is the fill reference and follows SPEC §2.5. A missing 09:36 at `E1` also follows SPEC §2.5 (A-29 to A-32) `[C1]` `[D3]` |
> | A-23 | Fill beyond the stop; the next bar is missing | One expected output per gap class, from the closing-order table of SPEC §2.5. `G-halt`: exit at the open of the first bar after the recorded resumption, `exit_after_halt`. `G-notrade`: the next bar that exists, `exit_ref_delayed`. `G-data`: no exit price, no return recorded, `data_quality_unresolved` `[C2]` `[D3]` |
> | A-29 | Fill-reference bar missing; `G-halt` known at the decision (notice available by `decision_ts`) | No order; `no_order_halt`; zero return `[D3]` |
> | A-30 | Fill-reference bar missing; `G-halt` not known at the decision: one case where it begins later, one where its notice arrives after `decision_ts` | Order sent; `execution_unobservable`; no return recorded. `SG-reopen` output: fill at the open of the first bar after the recorded resumption `[D3]` |
> | A-31 | Fill-reference bar missing; `G-notrade` | Order cancelled at `entry_expiry_ts`; `entry_expired_no_print`; zero return. `SG-nextbar` output: fill at the open of the next bar that exists `[D3]` |
> | A-32 | Fill-reference bar missing; `G-data`, and the same gap with no class supplied | `data_quality_unresolved`; no return recorded; no output fills at the next observed bar `[D3]` |
> | B-18 | Bar `τ + 1 min` missing when the order opens a position | Four expected outputs, as A-29 to A-32 `[D3]` |
> | B-19 | Bar `τ + 1 min` missing when the order closes a position, and on a reversal | Closing order: three expected outputs, as A-23. Reversal: the closing leg follows the closing-order table and the opening leg the opening-order table `[D3]` |

> Fixtures that involve a missing bar carry their own gap-class table and halt records. The engine is given the class; it never infers one from the gap `[D3]`.

*VAL §3 — new assertion 10 and negative test. VAL §5 — cost grid row.*

> 10. Every missing fill-reference bar carries a `gap_class` with its evidence reference. In the specification of record no opening order has a fill at or after its `entry_expiry_ts`, and a `G-data` gap yields no fill price and no recorded return `[D3]`.

> - **Gap class `[D3]`.** Remove a fill-reference bar and supply each gap class in turn, then none. The outputs must differ only as SPEC §2.5 says, and with no class supplied the gap is treated as `G-data`.

> | Dimension | Levels |
> |---|---|
> | Missing fill reference | Classes and results of record as SPEC §2.5; sensitivities `SG-reopen` and `SG-nextbar` reported beside them `[D3]` |

*ARCH §6 — ledger fields.*

> | Field | Meaning |
> |---|---|
> | `entry_expiry_ts` | Opening orders only: `fill_ref_bar_start_ts` plus 60 s `[D3]` |
> | `gap_class` | For a missing fill-reference bar: `G-halt`, `G-notrade` or `G-data`, with a reference to the evidence `[D3]` |
> | `flags` | `ambiguous_bar`, `filled_through_stop`, `skipped_through_stop`, `no_order_zero_risk`, `no_order_halt`, `execution_unobservable`, `entry_expired_no_print`, `data_quality_unresolved`, `exit_after_halt`, `exit_ref_delayed`, `scheduled_exit_approx`, `short_restriction`, `cap_bound` `[C1]` `[C2]` `[C3]` `[D3]` |

*DATA §2 and §6.2 — the one new row and the one extended question.*

> | Need | For | Minimum |
> |---|---|---|
> | Trading-halt records | Classing a missing bar at a fill reference (SPEC §2.5) | An official source giving start and resumption times. Not yet identified or read `[D3]` |

> 4. How are early-close days and exchange halts represented? How can a minute with no trades be told apart from a gap in your own data?

*CHECK — items 2.8 and 5.2. DEC — settled item.*

> | # | Item | Who | Blocked by |
> |---|---|---|---|
> | 2.8 | Identify an official source of trading-halt records and read its terms (SPEC §2.5) `[D3]` | Assistant, reading public pages | — |

> | # | Item | Gate | Blocked by |
> |---|---|---|---|
> | 5.2 | Ingest; data contract; bar-convention proof; halt records and gap classes (SPEC §2.5); quality audit `[D3]` | R2 | 5.1, 2.8 |

> - A missing bar at a fill reference is classed as a verified halt, a verified no-trade minute, or a data gap. A data gap is never priced at the next observed bar `[D3]`.

---

## 5. D4 — promotion and the H-08 minimum effect

**Finding.** The review is right. VAL §8.2 made you declare a minimum effect, and VAL §10 then ignored it.

**Resolution.**
1. A candidate must meet the pre-declared minimum effect before it can be proposed for prospective tracking. A positive result below it does not qualify.
2. The test is the result of record: W1, `E1`, the cost scenario named in your H-08 record, in the unit you chose.
3. No other threshold is added: no significance level, no condition on an interval, no pass mark on W3.
4. The proposal must say so if the result falls below the minimum effect under `SX-adv` or either gap sensitivity.
5. If the minimum effect has not been declared, no candidate can be proposed.

One limit is stated in the text rather than hidden. Under VAL §8.2 you declare the minimum effect after seeing the cost review on W1, and promotion is then tested on W1. Meeting it there is a consistency condition, not evidence. The evidential use of the minimum effect is in W4, through the power statement. Changing that order would mean declaring the number before the cost review, which is your decision under H-08 and is not changed here.

**Revised passages.**

*VAL §10 — the criterion and the two paragraphs after it.*

> A candidate may be proposed for prospective tracking only if all of the following hold `[C5]` `[D4]`:
> - gates through R9 exist;
> - your H-08 record exists: the minimum effect, its unit, and the cost scenario it applies to (§8.2);
> - on W1, at `E1`, under that cost scenario, the net result in that unit is at or above the minimum effect. This is the result of record: fills at or beyond the stop priced by `SX-next` (SPEC §2.3) and missing fill references handled as in SPEC §2.5. A positive result below the minimum effect does not qualify;
> - shown beside it: the same result under `SX-adv`, under `SG-reopen` and under `SG-nextbar`; the `E0` result and, for Strategy A, the `E2` result; the W3 result; and the number of sessions with no return recorded. If the result falls below the minimum effect under `SX-adv` or either `SG` sensitivity, the proposal says so;
> - the power statement, the trial counts, the number of sessions in the evaluated window and the concentration figures of §7 are disclosed beside the result;
> - the limitation sentence in §5 is attached;
> - you approve in writing.
>
> The minimum effect is the only numeric bar, and it is yours (H-08). Nothing else is added: no significance level, no condition on an interval, and no pass mark on W3, which is run once and is not independent evidence.
>
> What meeting it does and does not show: you declare the minimum effect after seeing the R4 results on W1 (§8.2), so meeting it on W1 shows only that the proposal is consistent with what you said was worth continuing. It is not evidence that the effect is real. That is left to W4, whose power statement (§8.3) is built on the same minimum effect.

*VAL §8.2 — new step 5.*

> 5. The minimum effect is also the bar a candidate must meet to be proposed for prospective tracking (§10). Because you declare it after seeing the R4 results on W1, meeting it on W1 is a consistency condition and not evidence `[D4]`.

*DEC — H-08 recommended default, and settled item.*

> | | |
> |---|---|
> | Recommended default | Decide the **structure** now: one hurdle per candidate, stated in one unit, recorded before any confirmatory run, and used as the bar a candidate must meet to be proposed for prospective tracking (`FINAL_VALIDATION_PROTOCOL.md` §10) `[D4]`. Decide the **numbers** after the cost feasibility review, not before. Provisional prospective looks at 1, 2 and 3 years, descriptive only |

> - To be proposed for prospective tracking a candidate must meet your H-08 minimum effect on the published sample. A merely positive result is not enough `[D4]`.

*CHECK — item 5.5. REPORT §1 — item 6.*

> | # | Item | Gate | Blocked by |
> |---|---|---|---|
> | 5.5 | **Set the H-08 numbers** (hurdle, cost range, horizon). The hurdle is also the promotion bar in VAL §10 `[D4]` | — | 5.4, You |

> 6. No sample-size threshold, no economic hurdle and no cost figure is fixed. Those are yours to set, after a cost feasibility review. Once set, the hurdle is the bar a candidate must meet to be proposed for prospective tracking `[D4]`.

---

## 6. Cross-document consistency check

Run by script over the report and the seven supporting files after the last edit. The first run found one slip, a fixture row that cited "§2.5" without naming SPEC; it was fixed and the check re-run.

| # | Check | Result | Detail |
|---|---|---|---|
| 1 | Total delay is defined as `order_live_ts − decision_bar_end_ts` wherever it is defined (SPEC §2.1, SPEC §4.6 with `τ`, VAL §3, ARCH §6); the three-part sum is gone | Pass | 3 files agree; 0 uses of the old sum |
| 2 | The order is live strictly before the fill-reference bar starts, stated for A `E1`, A `E2` and B `E1` | Pass | 7 statements, all strict |
| 3 | Withdrawn revision 1 names (`fill_ref_delayed`, `stop_exit_delayed`, `next_bar_open_approx`, `delay_band`, "central figure", "adverse bound", "favourable bound", "provisional rule") appear only where a passage says they are withdrawn | Pass | 0 live uses; 5 mentions, each stating the withdrawal |
| 4 | Each of the six new flags is defined in SPEC §2.5, expected by a VAL fixture and listed in the ARCH ledger | Pass | 6 flags × 3 files |
| 5 | The four scenario names (`SX-next`, `SX-adv`, `SG-reopen`, `SG-nextbar`) are defined in SPEC and used in the VAL cost grid, trial ledger and promotion rule | Pass | 4 names; defined once, used consistently |
| 6 | The three gap classes carry the same names in SPEC §2.5, the VAL fixtures and the ARCH ledger | Pass | 3 classes × 3 files |
| 7 | Every timestamp or field that the revised SPEC and VAL passages rely on exists in the ARCH §6 event ledger | Pass | 6 fields present |
| 8 | Promotion requires the H-08 minimum effect in every place that states it, no passage still accepts a merely positive result, and no new numeric threshold appears in VAL §10 | Pass | 6 statements agree; 0 numeric thresholds |
| 9 | `E2` is recorded as an accepted Strategy A sensitivity, apart from the `E1` headline and counted in the trial ledger (SPEC §2.2 and §6, VAL §8.4, DEC) | Pass | 4 statements agree; no passage still awaits acceptance |
| 10 | Fixture numbers are unique and every fixture cited anywhere exists | Pass | 54 fixtures; 0 duplicates; 0 dangling references |
| 11 | Every section cited by number exists in the file it names (including the new SPEC §2.5) | Pass | all section references resolve |
| 12 | The accepted C4 gate prerequisites (S0: H-06, H-07, H-08 structure; H-09 before S6; H-05 not in Phase S) are word for word as in revision 1 | Pass | identical in VAL, CHECK, DEC, REPORT |
| 13 | Changes since revision 1 fall only in the sections each correction names (table below) | Pass | see the table of sections touched |
| 14 | Every table row has the same number of columns as its header | Pass | 9 files; 0 mismatches |
| 15 | The combined file contains each of the seven supporting files word for word | Pass | 7 of 7 |
| 16 | Folders 01 to 05, the 26 December copy and the revision 1 copy were not modified; the revision 1 copy matches the published revision 1 byte for byte | Pass | 47 files, none modified; matches the published copy |

| File | Lines changed since revision 1 | Sections touched |
|---|---|---|
| REPORT | 5 | (header); 1. Verdict; Issue 2 — ORB execution timing (`E0`, `E1`) |
| SPEC | 91 | (header); 2.1 Event sequence; 2.2 Entry levels; 2.3 Sizing and order rules (`A1-exec`; `A2-exec` repeats them on TQQQ); 2.5 A missing bar at a fill reference `[D3]`; 4.6 Executable B specifications; 5.2 `CM-bar` (bars only); 6. Unresolved before any spec can be frozen |
| VAL | 37 | (header); 1. Gates; 2. Synthetic fixtures; 3. Causality tests and the event ledger; 5. Cost and execution stress; 8.2 Minimum effect, chosen before confirmatory evaluation; 8.4 Trial accounting; 10. Promotion and prohibited shortcuts |
| ARCH | 12 | (header); 6. Event ledger |
| DEC | 8 | (header); H-08 — Economic hurdle, cost range and horizon · USER DECISION; Not decisions — settled unless you object |
| CHECK | 5 | (header); Stage 2 — Letters you may send in parallel (no data, no purchase); Stage 5 — Real data, inside the run zone only (Phase R) |
| DATA | 4 | (header); 2. What the project needs from a source; 6.2 Kibot and FirstRate Data (send to either or both) |

The addendum itself: 172 quoted lines, each found word for word in the file it is attributed to.

What the table shows about scope: no line changed in SPEC §1 (paper and notebook rules), §3 (margin scenarios), §4.1 to §4.5 (Strategy B rules), §5.1, §5.3 or §5.4 (cost parameters and scenarios), or in VAL §4, §6, §7, §8.1, §8.3 and §9 (reconciliation, parameter neighbourhood, breakdowns, estimators, power, time windows). Inside SPEC §2.3 a line-by-line comparison shows only two passages changed: "Bars that must exist" and "Fill at or beyond the stop". The sizing block, the stop and target lines, F-AX1 and F-AX2 are as they were.

---

## 7. Still unresolved

Only items this pass raised or could not close. SPEC §6 and CHANGELOG section K stand otherwise.

| # | Item | Why it is open | What would close it |
|---|---|---|---|
| V1 | An official source of trading-halt records | None has been identified or read, and its terms are unknown. Without it no gap can be classed `G-halt` | CHECK item 2.8, then R2 |
| V2 | Each vendor's convention for a minute with no trade, and evidence the feed was delivering | Without it no gap can be classed `G-notrade` | The vendor answer to DATA §6.2 questions 3 and 4 |
| V3 | F-AX3, order lifetime | It is a fill-in. Opening orders are cancelled at the end of the fill-reference minute, and none is sent during a known halt. A longer lifetime is possible | Your yes, or a different rule |
| V4 | The result of record for a no-trade minute | "No fill, zero return" is a modelling choice; the reverse (next-bar fill of record, no-fill as the sensitivity) is also defensible | Your yes, or the reverse |
| V5 | Unpriced sessions left out of the return series | Entering them as zero would understate variance; leaving them out can bias the mean if gaps cluster on volatile days. The count is always shown | Your yes; the R2 audit will show how many there are |
| V6 | The true exit price after a fill beyond the stop | Bars cannot show it. `SX-next` and `SX-adv` are conditional scenarios | Quote or trade data for the minutes after entry (H-04) |
| V7 | The size of the delays, including `λ_stop` | All are declared, none measured, and no feed or broker is named | A named feed and broker; measurement |
| V8 | The minimum effect is declared after W1 is seen | So the promotion test on W1 is a consistency condition only. Stated in VAL §8.2 and §10 | Nothing, unless you choose under H-08 to declare it earlier |

Carried from revision 1 unchanged: U5 (whether an archived bar equals what was knowable when the bar ended) and U6 (ill-formed bars). Closed: U1, replaced by SPEC §2.5, and U2, `E2` accepted. U3 and U4 are restated as V6 and V7.

Market-wide halts shortly after the open did occur inside Strategy A's sample, in March 2020. That is recalled, not verified in this pass.

---

## 8. What was not changed

- Every paper and notebook specification.
- Direction, stop, target, sizing and the `R_plan` rule (C3).
- The fill references of `E0`, `E1` and `E2`, and the admissibility rule.
- The values of the two exit figures after a fill beyond the stop. Only their names and status changed.
- The gate order and the prerequisites of each gate (C4), and the removal of the minimum-days condition (C5).
- Cost parameters, cost scenarios, margin scenarios, windows, statistical methods.
- Every vendor and licence finding. DATA gained one row and one sentence in a drafted question.
- All ten user decisions. H-08 gained one use of its hurdle, not a number.
- The Medium and High packages, the 26 December package and revision 1.
