# FINAL_CORRECTION_ADDENDUM.md

**Revision 1 of the final reconciliation package.** Prepared 27 December 2026.

A narrow correction pass on five issues raised by a second independent review of the 26 December package. No broad research was repeated and no settled finding was reopened. This was a document correction only: no code, no fixture files, no tests or backtests, no data, no vendor contact, no purchase, no account. **The package remains a draft pending your approval.**

**Later revision.** `FINAL_CORRECTION_ADDENDUM_R2.md` (revision 2, the same day) changes four things recorded below: the delay definition in C1, the exit figures in C2, the missing-bar rule (U1), and the promotion bar. Where the two differ, revision 2 governs. The quoted blocks below are the text as it stood at revision 1, kept in `revision_1_2026-12-27/`.

How to read this file:
- Each correction has a tag, `C1` to `C5`. The same tag marks every changed passage inside the final files.
- A quoted block is revised text, word for word as it now stands in the named file. The blocks were cut from the files by script, so they cannot differ from them.
- The package exactly as issued on 26 December is kept in `as_issued_2026-12-26/`. The Medium and High files are untouched.
- File short names: SPEC, VAL, CHECK, DEC, ARCH, REPORT, as in `FINAL_CHANGELOG.md`.
- Evidence: every determination here is INFERENCE from timing logic and from the package's own text. No new external source was read.

---

## 1. Summary

| Tag | Issue raised | Was the review right? | Resolution | Files changed |
|---|---|---|---|---|
| C1 | `E1` fills at the 09:36 open but checks the 09:35 close | Yes | `E1` keeps the 09:36 open and reads nothing from bar 09:35. It is valid for a total delay under 60 seconds. The check on the 09:35 close moves to a new sensitivity level, `E2`, filled at the 09:37 open. Strategy B was audited and needs no change | SPEC, VAL, ARCH |
| C2 | A fill beyond the stop used one print as entry and exit | Yes | The trade stands and is closed at a later price. Quotes: first eligible quote after a declared delay. Bars: the next bar's open, with an adverse bound shown beside it | SPEC, VAL, ARCH |
| C3 | `R_plan > 0 by construction` is not always true | Partly | `R_plan ≤ 0` sends no order, logged. With well-formed bars the 09:34 close can equal the range extreme only on the side away from the stop, so the equality fixtures need an ill-formed bar | SPEC, VAL, ARCH |
| C4 | Three documents listed different prerequisites | Yes | One list. Specifications and fixtures: H-06, H-07, H-08 structure. Run zone: H-09. H-05 is not needed in Phase S | VAL, CHECK, DEC, REPORT, SPEC, ARCH |
| C5 | Promotion needs a "pre-declared number of days" that nothing defines | Yes | Removed. Nothing numeric replaces it | VAL |

Two changes go further than the review asked. Both follow from C1 and both are marked for your acceptance in §8:
- `E2`, the new entry level.
- A provisional rule for a missing fill-reference bar.

Nothing else was changed. §9 lists what was deliberately left alone.

---

## 2. C1 — `E1` timing and causality

**Issue.** Strategy A filled `E1` at the 09:36 open and also used the completed 09:35 bar for a pre-submission stop check.

**Finding.** The review is right. Bar 09:35 covers 09:35:00.000 to 09:35:59.999 and is complete at 09:36:00. The 09:36 open is the first print at or after 09:36:00.000. An order cannot wait for the first and take part in the second. This is the defect the package had already found in `E0`, repeated one minute later.

The causality assertions did not catch it. Assertions 1 and 4 in VAL §3 both accepted equal timestamps, so "bar available at 09:36:00, order at 09:36:00, fill from the bar starting at 09:36:00" passed.

**Resolution.**

1. *One admissibility rule for every bar-based fill.* A decision reads bars up to a decision bar. Its fill reference is the open of the bar that starts 60 seconds after the decision bar ends. Nothing from the bars in between, or from the fill-reference bar, may influence the order.

2. *What `E1` knows.* When the order is decided and when it is submitted, the strategy holds bars 09:30 to 09:34 and nothing later:

   | Moment | Time | Information held |
   |---|---|---|
   | Decision bar ends | 09:35:00.000 | — |
   | Bar delivered | 09:35:00 + `δ_feed` | Bars 09:30 to 09:34 |
   | Decision | then | Direction, stop, size; all from those five bars |
   | Order submitted | + `δ_proc` | The same. Nothing from bar 09:35 |
   | Order live | + `δ_tx` | The same |
   | Fill reference | First print at or after 09:36:00.000 | — |

3. *Maximum delay.* The total of feed, processing and transmission delay, `Δ`, must be more than zero and less than 60 seconds, counted from 09:35:00.000 to the order being live. Outside that band `E1` does not describe the system. None of the three parts has been measured.

4. *`E1` remains valid*, on those terms. It does not move.

5. *The check on the 09:35 close moves.* The 09:35 close is not needed by the strategy's rules; only by a check this package added (F-AX1). A level that uses it must take bar 09:35 as its decision bar and fill at the 09:37 open. That level is `E2`: a sensitivity, never the headline.

6. *Strategy B.* Audited with the same rule. Every input to a decision at `τ` is complete by `τ`, no rule reads the bar that starts at `τ`, and B has no pre-submission check. `E1` for B stands as issued. The audit table is in the revised §4.6 below.

**Rationale.** The alternative was to keep the check and move the headline fill to 09:37 for every trade. That adds a minute of delay to all trades in order to protect a check the paper never had. Moving the check instead keeps `E1` as the shortest delay bars can support.

What this costs: `E1` now sends an order on sessions where the price went through the stop during the 09:35 minute. More trades will land in the fill-beyond-the-stop class (C2) than under the 26 December text. A bar-only model that cannot see inside the 09:35 minute has to accept that.

**Affected sections.** SPEC §2.1, §2.2, §2.3, §4.6, §6. VAL §2 (A-11, A-15, A-28, B-15, B-17), §3 (assertions 1, 2, 4; one new test), §5. ARCH §6.

**Revised passages.**

*SPEC §2.1 — replaces the event table and the sentence after it; adds the delay definition and the rule.*

> | Step | Time | What is known |
> |---|---|---|
> | 1 | 09:35:00.000 | Bar 09:34 completes. `C[09:34]`, `H1`, `L1`, direction and stop are fixed |
> | 2 | `data_available_ts` = 09:35:00 + `δ_feed` | The completed bar reaches the strategy |
> | 3 | `decision_ts` ≥ step 2 | Direction, stop and size are computed, from bars 09:30 to 09:34 only |
> | 4 | `order_submit_ts` = `decision_ts` + `δ_proc` | Order leaves |
> | 5 | `order_live_ts` = `order_submit_ts` + `δ_tx` | Order can take part in trading at the venue |
> | 6 | `fill_ts` > step 5 | Fill |
>
> The open of bar 09:35 is the first eligible trade at or after 09:35:00.000. That print can occur before step 5. **An order that depends on the 09:34 close cannot be assumed to take part in it.**
>
> **Total delay `[C1]`.** `Δ = δ_feed + δ_proc + δ_tx`, measured from the end of the decision bar to `order_live_ts`. It is strictly positive for any real system. None of the three parts has been measured, and no feed or broker is named.
>
> **Admissibility rule for bar-based fills `[C1]`.** Used by every `-exec` file, A and B.
> 1. *Decision bar.* The decision bar is the last bar a decision may read. A bar is readable only once it has ended and been delivered: `bar end + δ_feed ≤ decision_ts`.
> 2. *Fill reference.* The fill reference is the open of the bar that starts 60 seconds after the decision bar ends. For any delay with `0 < Δ < 60 s` the order is live before that bar begins, so its open is certain to print after the order is live.
> 3. *Nothing in between.* No field of the bar between the decision bar and the fill-reference bar, and no field of the fill-reference bar itself, is an input to the direction, the stop, the size, or whether the order is sent.
> 4. *If more is needed.* A rule that needs a later bar takes that bar as its decision bar, and its fill reference moves later by the same amount.
>
> The 26 December text broke rule 3: it filled `E1` at the 09:36 open while checking the 09:35 close, which is complete only at 09:36:00.

*SPEC §2.2 — replaces the entry-level table.*

> | Level | Decision bar | Fill reference | Valid when | Status and use |
> |---|---|---|---|---|
> | `E0` | 09:34 | `O[09:35]` | `Δ = 0`, which no system achieves | **Idealised.** Zero latency, next print. Not causally admissible from bar data. Optimistic bound; always reported; never the promotion result |
> | `E1` | 09:34 | `O[09:36]` | `0 < Δ < 60 s` | Causally admissible **because it reads nothing from bar 09:35**. A coarse one-minute delay, not a model of any real latency. The result that must hold when only bars exist `[C1]` |
> | `E2` | 09:35 | `O[09:37]` | `0 < Δ < 60 s`, counted from 09:36:00 | Causally admissible. Direction, stop and size are the same as `E1`; the only extra input is `C[09:35]`, used by the pre-submission check in §2.3. Class `sensitivity`; never the headline. New in revision 1 `[C1]` |
> | `EQ` | 09:34, plus quotes delivered by `decision_ts` | First eligible quote after `order_live_ts`, with `δ_feed`, `δ_proc` and `δ_tx` declared in advance | Quote data is licensed | Executable. Replaces the bar levels when available |
>
> `E1` remains valid `[C1]`. Its limits:
> - The 60-second bound belongs to the model; it is not a measurement. A feed that delivers the 09:34 bar more than 60 seconds late cannot run `E1`, and a 15-minute-delayed feed cannot run any of these levels live.
> - When the true delay is a few seconds, the real fill falls inside bar 09:35 at a price bars cannot show. `E1` prices that order at the end of the delay band instead. The difference is part of `s_in` (§5.1).
> - `E1` assumes the archived 09:34 bar is what could be known at 09:35:00. Late or corrected prints that a vendor later folds into its bars cannot be separated out from bar data (§6, item 7).

*SPEC §2.3 — replaces the bullet on what the size may use.*

> - Size uses nothing from the fill-reference bar or from any bar after 09:34: not its open, high, low, close or volume. This holds at `E2` as well `[C1]`.

*SPEC §2.3 — replaces the pre-submission check. The sentence "For `E0` that bar is 09:34 and the check always passes" is gone.*

> **Pre-submission check (FILL-IN F-AX1) `[C1]`.** No order is sent if the decision bar's close is at or beyond the stop: `d · (C[decision bar] − S) ≤ 0`.
> - `E0` and `E1`: the decision bar is 09:34, so the check is the no-order rule above and nothing more. It reads nothing from bar 09:35.
> - `E2`: the decision bar is 09:35. If `C[09:35]` is at or beyond the stop, no order is sent; logged `skipped_through_stop`. If bar 09:35 is missing the check cannot be made and no order is sent, logged.
> - `EQ`: the check uses the last eligible trade or quote midpoint delivered by `decision_ts`.

*SPEC §2.3 — new paragraph.*

> **Bars that must exist `[C1]`.** Bars 09:30 to 09:34 must all exist or no order is sent (F-A1). If the fill-reference bar is missing, the order has already been sent under rules 1 to 3 of §2.1 and cannot be withdrawn for that reason. Provisionally it fills at the open of the next bar that exists, flagged `fill_ref_delayed`. This replaces "no trade" for that one case in the `-exec` files only, and is listed in §6 for your acceptance. Paper files are unchanged.

*SPEC §4.6 — inserted after the first sentence; replaces the three-row level table.*

> Timing follows the admissibility rule in §2.1 `[C1]`. The decision bar is the bar that ends at `τ` (named `τ − 1 min`). Everything a decision reads is complete by then:
>
> | Input | Complete at |
> |---|---|
> | `p[τ]`, and the VWAP terms up to the bar ending at `τ` | `τ` |
> | `σ[t, m]`: the same minute on the 14 window sessions | The previous session's close, or earlier |
> | `Oday`, `PC`, the share count | 09:31 at the latest |
> | Current position | The previous decision's fill |
>
> No B rule reads the bar that starts at `τ`, and B has no pre-submission check. Nothing needs to move, and `E1` stands for B as issued.
>
> | Level | Decision bar | Fill reference | Valid when | Status |
> |---|---|---|---|---|
> | `E0` | Ends at `τ` | `O` of bar `τ` | `Δ = 0` | Idealised next print; optimistic bound |
> | `E1` | Ends at `τ` | `O` of bar `τ + 1 min` | `0 < Δ < 60 s` | Causally admissible; coarse delay. Reads nothing from bar `τ` |
> | `EQ` | Ends at `τ`, plus quotes delivered by `decision_ts` | First eligible quote after `order_live_ts` | Quote data is licensed | Executable |
>
> - `E2` is not defined for B. A further one-minute delay would be a new `sensitivity` and is not registered here.
> - A position opened at one decision is filled at `τ + 1 min` and can first be closed at the next decision's fill, 30 minutes later. No B trade enters and exits on one print. A reversal is two orders on the same side at the same reference; neither is the exit of the other's entry.
> - If the fill-reference bar is missing, the provisional rule of §2.3 applies: the open of the next bar that exists, flagged `fill_ref_delayed`.

*VAL §3 — the full assertion list as it now stands. Assertions 1, 2 and 4 are revised for C1; 7 is new for C2; 8 is new for C3.*

> 1. For every input, `data_available_ts ≤ decision_ts`, where `data_available_ts` is the bar's end plus `δ_feed`. Equality is allowed: the 09:34 bar is available at 09:35:00. Equality does not make the next bar's open reachable; assertion 4 governs that `[C1]`.
> 2. `decision_ts ≤ order_submit_ts ≤ order_live_ts < fill_ts`. The total delay from the end of the decision bar to `order_live_ts` is strictly positive `[C1]`.
> 3. Events sharing a timestamp are ordered by `event_seq`. Equal timestamps alone never establish that an order took part in a print.
> 4. A fill with `fill_class = causal_bar_approx` takes its price from the open of a bar that starts at least 60 seconds after the end of the latest bar its decision read. No field of that bar, or of any bar between it and the decision bar, is an input to the decision, the size, or whether the order was sent. A `quote_based` fill takes a quote stamped strictly later than `order_live_ts` `[C1]`.
> 5. `E0` fills and paper fills carry `fill_class = idealised` with a sub-label (`zero_latency_next_print` for A paper and all `E0`; `same_print_as_decision` for B paper). They are reported as bounds or replications and never as executable results.
> 6. Order size depends on nothing with `data_available_ts > decision_ts`.
> 7. No price observation is both the entry fill and an exit fill of the same trade. Every exit has a `fill_ts` strictly later than its entry's. In bars, an exit that is not at a resting order's level (`S` or `T`) takes its price from a bar that starts after the entry's fill bar starts `[C2]`.
> 8. No order exists for a session where `R_plan ≤ 0`; the session carries `no_order_zero_risk` `[C3]`.

*VAL §3 — new test.*

> - **Intervening-bar perturbation `[C1]`.** Change every field of the bar between the decision bar and the fill-reference bar: bar 09:35 for A at `E1`, bar `τ` for B at `E1`. The order, its size, its fill and the trade's result must be identical.

*VAL §2 — fixture rows revised (A-11, A-15, B-15) and added (A-28, B-17).*

> | # | Situation | What differs by spec |
> |---|---|---|
> | A-11 | A one-minute bar missing among 09:30–09:35 | Missing among 09:30–09:34: paper and `-exec` no trade; notebooks use the next rows. Bar 09:35 missing: paper files no trade; `E1` unaffected; `E0` fills at the open of the next bar that exists, `fill_ref_delayed`; `E2` sends no order. A missing 09:36 at `E1` is treated the same way as `E0` `[C1]` |
> | A-15 | Bar 09:35 closes beyond the stop | `E1`: bar 09:35 is not an input, so the order is sent and fills at `O[09:36]`. Two cases: `O[09:36]` inside the stop gives an ordinary trade; beyond it gives A-16. `E2`: no order; `skipped_through_stop` `[C1]` |
> | A-28 | Change every field of bar 09:35 | `E1`: order, size, fill and result identical. `E2`: only the pre-submission check can change. `E0`: the fill follows `O[09:35]`; the size is unchanged `[C1]` |
> | B-15 | `E0` against `E1` | Fill from bar `τ` or bar `τ + 1 min`; never the decision bar's close in `-exec`. The decision reads only bars that end at or before `τ` `[C1]` |
> | B-17 | Change every field of bar `τ`, the bar that starts at the decision time | `E1`: decision, size, order and fill identical. `E0`: the fill follows `O` of bar `τ` `[C1]` |

*VAL §5 — cost-grid row.*

> | Dimension | Levels |
> |---|---|
> | Entry level | `E0`, `E1`; for Strategy A also `E2`, class `sensitivity` `[C1]`; `EQ` with declared delays only if quote data is licensed |

*ARCH §6 — event-ledger fields added or revised.*

> | Field | Meaning |
> |---|---|
> | `order_live_ts` | When the order can take part in trading at the venue: `order_submit_ts` plus the declared transmission delay `[C1]` |
> | `delay_band` | For bar-based fills, the range of total delay the entry level stands for: `0` for `E0`; `(0, 60 s)` for `E1` and `E2` `[C1]` |
> | `entry_level` | `E0`, `E1`, `E2`, `EQ` `[C1]` |

---

## 3. C2 — a fill at or beyond the stop

**Issue.** Such a fill must stay in the ledger and count, but the same opening print must not serve as both entry and immediate exit.

**Finding.** The review is right. The 26 December text closed the trade "in the fill bar" at `worse(S, O_b)`. When the fill is beyond the stop, `O_b` is the entry print itself. The trade became a round trip on one print: a loss of exactly `s_in + s_stop` plus commissions, with no price movement. That is not an execution that could happen, because the exit order does not exist until the entry fill is known. It also understates the loss whenever the price keeps moving.

**Resolution.**
- The trade stands, stays in the ledger and counts in results. That part is unchanged.
- The exit is a separate, later event. No price observation may be both the entry and the exit of one trade (new assertion 7).
- *Quote or trade data:* the first eligible bid (long) or ask (short) stamped later than the entry fill plus a declared delay `λ_stop > 0`.
- *Bars only:* the true exit price cannot be observed. The result of record uses the next bar's open. An adverse bound is computed for every such trade and shown beside every result. The case is always priced; it is never dropped as unpriceable.

**Rationale.**
- *Why the next bar's open.* It is the first bar price certain to be a later print than the entry. The fill bar's close is not: in a one-print bar it is the same print. It is also the same one-bar convention as `E1`.
- *Why an adverse bound and not only a central figure.* The real exit happens seconds after the entry, somewhere inside the fill bar's range. The bound takes the worst of that range and the next open.
- *Why not "unpriceable".* You required the trade to count. Leaving its exit unpriced would remove the worst trades from the results, which is the fault the package objected to when it declined to reject them.

**Affected sections.** SPEC §2.3, §5.2, §5.3. VAL §2 (A-3, A-16, A-20 to A-23, A-Q1), §3 (assertion 7, quoted in §2 above), §5, §10. ARCH §6.

**Revised passages.**

*SPEC §2.3 — replaces "Fill already through the stop".*

> **Fill at or beyond the stop `[C2]`.** A market order cannot be un-filled, so rejecting a trade because of its own fill price would be a look-ahead. The causal treatment:
> - The trade stands and is kept in the trade ledger. `R_real = d · (P_fill − S)` is recorded and is zero or negative.
> - The protective stop is submitted after the fill. The market is already at or through `S`, so the stop triggers on arrival and executes as a market order. That execution is a later event than the entry. **The entry print is never used as the exit price.**
> - Exit price under `CM-quote`: the first eligible bid (long) or ask (short) stamped strictly later than `fill_ts + λ_stop`, with `λ_stop > 0` declared in advance.
> - Exit price under `CM-bar`: bars time-stamp nothing inside the fill bar after its open, so the true exit price cannot be observed. Three figures are computed, all fixed before the run, with `b` the fill bar:
>
> | Figure | Long | Short | Use |
> |---|---|---|---|
> | Central | `O[b+1]` | `O[b+1]` | The result of record. It is the first bar price certain to print after the entry, and it follows the same one-bar convention as `E1`. Labelled `stop_exit_ref = next_bar_open_approx` |
> | Adverse bound | `min( L[b], O[b+1] )` | `max( H[b], O[b+1] )` | Shown beside every result |
> | Favourable bound | `max( H[b], O[b+1] )` | `min( L[b], O[b+1] )` | Shown only to state the bracket; never a result |
>
> - The bracket assumes the exit is complete by the first print of bar `b+1`.
> - `s_stop` and commission are charged on each figure as for any stop exit (§5.2). If bar `b+1` does not exist, the open of the next bar that does exist is used and the trade is flagged `stop_exit_delayed`.
> - The exit stands even if the market is back inside the stop at `O[b+1]`. The position is not re-opened.
> - The trade is flagged `filled_through_stop`, counted in P&L and `R_budget`, and excluded from `R_stop` statistics. Every result table reports the number of such trades, their share of the net result, and the net result under the central figure and under the adverse bound. If the two differ in sign, the summary says so.
> - The reconciliation review of 26 December asked for these trades to be rejected. That version is recorded as a non-causal alternative and is not used.

*SPEC §2.3 — stop rule, one sentence added.*

> **Stop.** Stop-market order at `S`, resting from the fill. Scan starts at the fill bar. When the fill itself is at or beyond `S`, the paragraph above applies instead `[C2]`.

*SPEC §5.2 — `CM-bar` formulas, one exit row added, and the note after them.*

> ```
> Entry, market             P_in  = O_e + d · (s_in + I)            O_e = open of the entry-level bar
> Exit, stop-market         P_out = worse(S, O_b) − d · s_stop      worse = min for a long, max for a short
>                                                                   O_b = open of the bar in which the stop triggers
> Exit, entry fill at or    P_out = O_{b+1} − d · s_stop            b = fill bar ; central figure
>   beyond the stop         bound = worse(L_b or H_b, O_{b+1}) − d · s_stop      adverse bound (L_b long, H_b short)
> Exit, limit at target     P_out = T                               needs a trade through T by one tick
> Exit, scheduled or signal P_out = X − d · (s_out + I)             X = last regular close, or the exit-level open (B)
> Net result                d · N · (P_out − P_in) − commission_in − commission_out − f · (shares sold)
> ```
>
> Each order pays exactly one of `s_in`, `s_out`, `s_stop`, or nothing (a limit fill). Spread is inside those terms and is charged once per order.
>
> The second stop row applies when `R_real ≤ 0` (§2.3). In the first stop row, a stop that triggers in the fill bar belongs to an entry that was inside the stop, so `worse(S, O_b)` is `S`. No row uses the entry print as an exit price `[C2]`.

*SPEC §5.3 — `CM-quote` formulas: one exit row added, and the entry row now names `order_live_ts` to match §2.1.*

> ```
> Entry, market             buy at the ask, sell at the bid, at order_live_ts (= order_submit_ts + δ_tx) ;  plus d · I
> Exit, stop-market         trigger: first trade at or through S ;  fill at the bid (long) or ask (short) after it
> Exit, entry fill at or    bid (long) or ask (short) of the first eligible quote stamped later than fill_ts + λ_stop ,
>   beyond the stop         with λ_stop > 0 declared in advance
> Exit, limit at target     T, when a trade prints through T by one tick or the opposite quote reaches T
> Exit, scheduled or signal bid or ask at the scheduled time
> ```

*VAL §2 — fixture rows revised (A-3, A-16) and added (A-20 to A-23, A-Q1).*

> | # | Situation | What differs by spec |
> |---|---|---|
> | A-3 | 09:35 open at or beyond the stop | Paper files: no trade, logged. Notebook files: mirrored stop, trade taken. `-exec` at `E0`: fill stands; flag `filled_through_stop`; exit priced at `O[09:36]` less `s_stop`, never at `O[09:35]` `[C2]` |
> | A-16 | `E1` fill at `O[09:36]` beyond the stop | Fill stands; `filled_through_stop`. Central exit at `O[09:37]` less `s_stop`; adverse bound from `min(L[09:36], O[09:37])` for a long and `max(H[09:36], O[09:37])` for a short. The entry and exit reference prints differ `[C2]` |
> | A-20 | Fill exactly at the stop (`R_real = 0`), long and short | Same treatment as A-16 `[C2]` |
> | A-21 | Fill beyond the stop in a fill bar that has one print (`O = H = L = C`) | Exit at the next bar's open. The result is not a zero-move round trip `[C2]` |
> | A-22 | Fill beyond the stop; the next bar opens back inside the stop | Exit still at the next bar's open; the position is not re-opened; the result may be a gain; flag kept `[C2]` |
> | A-23 | Fill beyond the stop; the next bar is missing | Exit at the open of the next bar that exists; `stop_exit_delayed` `[C2]` |
> | A-Q1 | Only if `CM-quote` is ever built: synthetic quote stream with an entry fill beyond the stop | Exit at the first eligible quote stamped later than `fill_ts + λ_stop`; never the quote that filled the entry `[C2]` |

*VAL §5 — new cost-grid row.*

> | Dimension | Levels |
> |---|---|
> | Fill at or beyond the stop | Central figure and adverse bound (SPEC §2.3), both reported in every cell `[C2]` |

*ARCH §6 — event-ledger fields.*

> | Field | Meaning |
> |---|---|
> | `stop_exit_ref` | For stop exits: `resting_level`, `gap_open`, `next_bar_open_approx` (entry fill at or beyond the stop, bars), `quote` `[C2]` |
> | `flags` | `ambiguous_bar`, `filled_through_stop`, `skipped_through_stop`, `no_order_zero_risk`, `fill_ref_delayed`, `stop_exit_delayed`, `scheduled_exit_approx`, `short_restriction`, `cap_bound` `[C1]` `[C2]` `[C3]` |

---

## 4. C3 — zero or negative planned risk

**Issue.** `R_plan > 0 by construction` is not always true; the 09:34 close can equal the opening-range extreme. The statement that the `E0` check always passes needs correcting.

**Finding.** Partly right, and the difference matters for the fixtures.

- A long needs `C[09:34] > O[09:30]`. The stop is `L1`, the lowest low of the five bars, so `L1 ≤ L[09:30] ≤ O[09:30]`. Together: `C[09:34] > O[09:30] ≥ L1`, so `R_plan = C[09:34] − L1 > 0`. A short is the mirror image.
- So with well-formed bars the 09:34 close can equal the range extreme only on the side away from the stop: a long that closes at the high of the range. That is an ordinary trade with positive planned risk.
- The proof needs every bar to satisfy low ≤ open and close ≤ high. The 26 December text did not state that condition, and vendor bars can break it. With a quote midpoint as the reference price, the proof does not apply at all.

The claim was therefore too strong as written, and the spec should not depend on it.

**Resolution.**
- `R_plan ≤ 0` sends no order, for either reference price and either side. The session is logged `no_order_zero_risk`, counted, and carries a zero return. This is FILL-IN F-AX2.
- The words "by construction" are removed.
- "The `E0` check always passes" is removed. For `E0` and `E1` the pre-submission check is the same condition as `R_plan ≤ 0`, and is now stated that way (C1, above).
- Four fixtures are added: long equality, short equality, negative on both sides, and the profit-side equality that must still trade.

**Rationale.** The guard costs nothing when bars are well formed and prevents a division by zero or a negative share count when they are not. The equality fixtures can only be built from an opening bar whose open lies outside its own low–high range, and the fixture rows say so, so that nobody tries to build them from valid bars.

**Affected sections.** SPEC §2.3. VAL §2 (A-24 to A-27), §3 (assertion 8, quoted in §2 above). ARCH §6 (flag `no_order_zero_risk`, quoted in §3 above).

**Revised passages.**

*SPEC §2.3 — replaces the sizing block.*

> ```
> Reference price   P_ref  = C[09:34]            (bars)   or quote midpoint at decision_ts
> Planned risk      R_plan = d · (P_ref − S)
> No-order rule     R_plan ≤ 0  →  no order is sent ; logged no_order_zero_risk
> Size              N = floor( min( 0.01·A / R_plan , cap_d · A / P_ref ) )     computed only when R_plan > 0
> ```

*SPEC §2.3 — new paragraph; replaces the bullet "With a quote midpoint, if `R_plan ≤ 0` no order is sent".*

> **Zero or negative planned risk (FILL-IN F-AX2) `[C3]`.** If `R_plan ≤ 0` no order is sent, for either reference price and either side. The session is logged `no_order_zero_risk` with `P_ref`, `S` and `d`, is counted, and carries a zero return.
> - With bars this should not occur, and the 26 December text put that too strongly ("by construction"). If every bar satisfies low ≤ open and close ≤ high, a long needs `C[09:34] > O[09:30] ≥ L1` and a short needs `C[09:34] < O[09:30] ≤ H1`, so `R_plan > 0`. The 09:34 close can equal the opening-range extreme only on the side away from the stop, and that is an ordinary trade.
> - The rule does not rely on that. `R_plan ≤ 0` is reachable when a delivered bar breaks the ordering (an open outside its own low–high range) and when `P_ref` is a quote midpoint. In both cases no order is sent.

*VAL §2 — fixture rows added.*

> | # | Situation | What differs by spec |
> |---|---|---|
> | A-24 | Long with `R_plan = 0`: `C[09:34] = L1` while `C[09:34] > O[09:30]`. Needs an opening bar whose open lies below its own low | `-exec`: no order; `no_order_zero_risk`. Paper files: F-A3 applied to their own entry price. Notebooks: as coded `[C3]` |
> | A-25 | Short with `R_plan = 0`: `C[09:34] = H1` while `C[09:34] < O[09:30]` | Mirror of A-24 `[C3]` |
> | A-26 | `R_plan < 0`, long and short, by the same construction | `-exec`: no order; `no_order_zero_risk` `[C3]` |
> | A-27 | 09:34 close equal to the range extreme on the side away from the stop (long: `C[09:34] = H1`; short: `C[09:34] = L1`), well-formed bars | Ordinary trade; `R_plan > 0` `[C3]` |

---

## 5. C4 — gate inconsistencies

**Issue.** VAL gate S0, CHECK Stage 1 and DEC gave three different lists of what is needed before synthetic work.

**Finding.** The review is right. As issued:

| Document | Listed as needed before synthetic work |
|---|---|
| VAL §1, gate S0 | H-05, H-06, H-07, H-08 structure |
| CHECK Stage 1 | H-06, H-07, H-08 structure, H-09 |
| DEC, and REPORT §1 | DEC: H-06, H-07, H-08 structure. REPORT: those plus H-09 |

**Resolution.** Each decision is placed at the first gate that cannot be passed without it.

| Decision | What it changes | First gate that needs it |
|---|---|---|
| H-06 | Which Strategy B executable spec files exist | S0 |
| H-07 | Which missing-minute rule is the default in the spec text | S0 |
| H-08 structure | How cost scenarios are labelled in every `-exec` file. It changes no fixture | S0 |
| H-09 | Where the run zone is built | S6, then R1. Not S0 to S5 |
| H-05 | Which margin scenario a result is reported under, and whether it may be called achievable | R4. No Phase S gate |
| H-01 to H-04, H-10 | Data source, history, quotes, output tier | R0 onward |
| H-08 numbers | Hurdle, cost range, horizon | R7 |

- *H-05 can stay as two parallel scenarios with no broker decision.* The leverage cap is a parameter, `cap_d`. Fixtures set it directly (A-19, B-16). `M-1x` and `M-maint-ref` are both run. A broker is needed only to call a result achievable, and the scenario must be fixed before the R4 grid is run.
- *H-09 is not needed for fixture work.* No market data, key or licence exists in gates S0 to S5, so there is nothing for a run zone to protect. H-09 is needed before the zone is created, which is gate S6.
- CHECK item 0.2 said corrections would be recorded "not by editing these files". Your instruction to make every document agree needs the passages changed in place. Item 0.2 now says so, and the as-issued copies are kept.

**Rationale.** A decision placed too early delays work it does not affect. A decision placed too late lets work proceed on an assumption. H-05 at S0 was the first kind; H-09 missing from VAL was the second.

**Affected sections.** VAL §1. CHECK Stages 0, 1, 3, 4. DEC (order of consequence, H-05, H-09). REPORT §1. SPEC §6. ARCH §9.

**Revised passages.**

*VAL §1 — gate rows S0 and S6.*

> | # | Gate | Artefact | Pass condition |
> |---|---|---|---|
> | S0 | Specification decisions recorded `[C4]` | Your answers to H-06, H-07 and the H-08 structure, written down | Exists |
> | S6 | Run-zone prototype `[C4]` | Your answer to H-09, written down. A runner with no vendor connection that refuses out-of-range manifests | H-09 is on record before the zone is created; refusals demonstrated |

*VAL §1 — new note between the Phase S and Phase R tables.*

> Which decisions each gate needs `[C4]`:
> - **S0 to S5 (specifications, fixtures, engines, causality tests)** need H-06, H-07 and the H-08 structure, and nothing else. The H-08 structure changes no fixture; it is taken here because the cost-scenario labels in every `-exec` file are reviewed at S1.
> - **S6 and R1 (the run zone)** need H-09. H-09 is not needed for S0 to S5.
> - **H-05 is not needed for any Phase S gate.** `cap_d` is a parameter that the fixtures set directly, and `M-1x` and `M-maint-ref` run side by side with no broker named. H-05 is needed when the margin dimension of the grid is fixed, before R4, and before any result is called achievable.
> - H-01 to H-04 and H-10 belong to Phase R.

*CHECK Stage 0 — item 0.2.*

> | # | Item | Who | Blocked by |
> |---|---|---|---|
> | 0.2 | Record corrections from that review in a dated addendum that gives every revised passage. Then update the affected passages in place, each tagged, and keep the as-issued copies `[C4]` | Assistant | 0.1 |

*CHECK Stage 1 — replaces the single table. Item numbers 1.1 to 1.5 keep their meaning; 1.6 is new.*

> **1A. Needed to finalise the specifications and write fixtures (gate S0).**
>
> | # | Item | Who | Blocked by |
> |---|---|---|---|
> | 1.1 | Answer H-06 (both B signals?) | You | — |
> | 1.2 | Answer H-07 (missing-minute default) | You | — |
> | 1.3 | Agree the structure of H-08 (numbers come later) | You | — |
> | 1.5 | Record the answers to 1.1–1.3 in a dated decisions file (gate S0) | Assistant | 1.1–1.3 |
>
> **1B. Needed only before the run zone is built (gate S6, then R1). Does not hold up 1A or items 3.1–3.6.**
>
> | # | Item | Who | Blocked by |
> |---|---|---|---|
> | 1.4 | Answer H-09 (second account or separate machine) | You | — |
> | 1.6 | Record the H-09 answer in the same decisions file | Assistant | 1.4 |
>
> H-05 is not in Stage 1. The two reference margin scenarios run in parallel with no broker named; H-05 is item 4.6.

*CHECK Stage 3 — item 3.7 now waits on 1.6.*

> | # | Item | Gate | Who | Blocked by |
> |---|---|---|---|---|
> | 3.7 | Create the run zone and pass the eight reachability checks | part of R1 | You, with instructions from me | 1.6 `[C4]` |

*CHECK Stage 4 — item 4.6.*

> | # | Item | Gate | Blocked by |
> |---|---|---|---|
> | 4.6 | Fix the margin scenario before the R4 grid is fixed; obtain `M-broker-written` if any result is to be called achievable (H-05). Until then `M-1x` and `M-maint-ref` run side by side `[C4]` | — | You; Broker (2.6) |

*DEC — replaces the sentence under the order-of-consequence table.*

> When each decision is needed `[C4]`:
>
> | Needed before | Decisions |
> |---|---|
> | Specifications are finalised and fixtures written (gate S0) | H-06, H-07, the structure of H-08 |
> | The run zone is built (gate S6, then R1) | H-09 |
> | The cost and margin grid is fixed (gate R4), and before any result is called achievable | H-05. Until then the two reference scenarios run side by side with no broker named |
> | Any real data (gates R0 onward) | H-01, H-02, H-03, H-04, H-10 |
> | Statistics and any confirmatory run (gate R7) | The H-08 numbers |

*DEC — order-of-consequence row for H-09.*

> | Rank | Decision | Why it ranks here |
> |---|---|---|
> | 2 | H-09 Run zone | Blocks the run-zone prototype (S6) and every real-data step; cheap to settle now `[C4]` |

*DEC — H-05, "Depends on / blocks" row.*

> | Depends on / blocks | Blocks any statement that a result is achievable. Needed before the grid is fixed at R4. Does not block replication, and is not needed for any Phase S gate `[C4]` |

*DEC — H-09, "Depends on / blocks" row.*

> | Depends on / blocks | Blocks S6 and R1. Does not block specifications, fixtures or the engines (S0 to S5). Once answered, the zone can be built and tested with synthetic data `[C4]` |

*REPORT §1 — the verdict sentence.*

> **The design is not ready for specification freeze. It is ready for synthetic-specification and fixture work only, once you have answered H-06, H-07 and the structure of H-08. H-09 is needed before the run zone is built, not before specifications or fixtures. Everything that touches real market data remains blocked** by written vendor answers and by your decisions. `[C4]`

*SPEC §6 — new sentence above the table.*

> Which gate each item blocks `[C4]`: items 2 and 3 block the spec drafts and fixtures (gate S0). Items 9 and 10 are settled at the S1 review. The rest block a Phase R gate or the freeze, not Phase S.

*SPEC §6 — rows revised (1, 7) and added (9, 10).*

> | # | Item | Needs |
> |---|---|---|
> | 1 | Margin scenario for the executable files | Your decision H-05; a broker's written schedule for anything called feasible. Not needed in Phase S: `cap_d` is a parameter and the two reference scenarios run in parallel |
> | 7 | Vendor bar convention (start or end stamp, session filter, trade conditions, and whether late or corrected prints are folded into archived bars) | Proven per vendor before use |
> | 9 | A missing fill-reference bar in the `-exec` files (a halt, or a minute with no trades) `[C1]` | Your acceptance of the provisional rule in §2.3, or a different one |
> | 10 | Whether `E2` is carried `[C1]` | Your acceptance. Deleting it changes nothing else |

*ARCH §9 — one bullet.*

> - The second account and the §3.2 checks. Creating the zone needs your answer to H-09 first, and so does anything installed in it (the runner's refusal demonstration, release signing, the run log). Writing those pieces does not `[C4]`.

---

## 6. C5 — the undefined minimum-days condition

**Issue.** VAL §10 required that a result "does not rest on fewer than a pre-declared number of days". No document defines that number.

**Finding.** The review is right. The phrase was also at odds with the package's own position that there is no fixed sample-size or trade-count threshold.

**Resolution.** The condition is removed. No number replaces it.
- Sample length is already handled by the power statement (VAL §8.3).
- Concentration is already handled by VAL §7, which reports the result without the best 1, 5, 10 and 20 days.
- Both must be disclosed beside the result, and your written approval is where they are weighed.
- If you ever want a numeric condition, the passage says how: you set it under H-08, in the same dated record as the minimum effect, before gate R7, and it is not revised afterwards.

**Rationale.** Any number written here would be arbitrary. The existing protocol already says that about 1,225 sessions is an illustration and not a threshold.

**Affected sections.** VAL §10.

**Revised passage.**

*VAL §10 — replaces the first paragraph. The list of prohibited shortcuts is unchanged.*

> A candidate may be proposed for prospective tracking only if all of the following hold `[C5]`:
> - gates through R9 exist;
> - the net result is positive at `E1` under the cost range you declared, with fills at or beyond the stop priced at the central figure (SPEC §2.3);
> - the same result under the adverse bound is shown beside it;
> - the power statement, the trial counts, the number of sessions in the evaluated window and the concentration figures of §7 are disclosed beside the result;
> - the limitation sentence in §5 is attached;
> - you approve in writing.
>
> No minimum number of days, sessions or trades is a promotion condition. The 26 December text named a "pre-declared number of days" that no document defined; it is removed. Sample length is addressed by the power statement (§8.3) and concentration by §7. Both are disclosed, and your written approval is where they are weighed.
>
> If you ever want a numeric condition on either, you set it as part of H-08. It is written into the same dated record as the minimum effect (§8.2), before R7, and is not revised afterwards. None is proposed here.

---

## 7. Other passages brought into line

These restate the corrections above. They change no rule.

*DEC — "Not decisions — settled unless you object": bullet 2 revised, bullets 3 to 6 added.*

> - `E0` is an idealised bound and never the promotion result; `E1` is the bar-only headline.
> - `E1` reads nothing from bar 09:35 (A) or from the bar that starts at the decision time (B). It is valid for a total delay under 60 seconds `[C1]`.
> - `E2` (Strategy A only: check on the 09:35 close, fill at the 09:37 open) is a sensitivity, new in revision 1. Say so if you would rather not carry it `[C1]`.
> - A fill at or beyond the stop stands and is not rejected after the fact. It is closed at a later price, never at the entry print: with bars, the next bar's open, shown beside an adverse bound `[C2]`.
> - Planned risk of zero or less sends no order, logged `[C3]`.
> - No minimum number of days, sessions or trades is a promotion condition `[C5]`.

*REPORT §1 — items 2 and 3 of "What this pass settled".*

> 2. The 09:35 open is an idealised fill. With bars only, the causally admissible fill is the 09:36 open, provided the order reads nothing from bar 09:35 `[C1]`. The same applies to Strategy B's half-hour fills, which the High package and the reconciliation review both missed.
> 3. A fill that lands beyond the stop cannot be "rejected": that would use the fill price to decide whether to trade. It stands, and is closed at a later price, never at the entry print `[C2]`. This departs from both the High package and the review.

*REPORT §5 — the departures table, first row.*

> | Point | Review | This report | Why |
> |---|---|---|---|
> | Fill through the stop | Reject the trade | Trade stands and is closed at a later price, never at the entry print `[C2]` | Rejection uses information from the fill |

Also updated, not quoted here:
- REPORT issue 2, the "Fill through the stop" row, reworded to match C1 to C3.
- `FINAL_CHANGELOG.md`, new section L with rows L1 to L6. Sections A to K are as issued.
- A one-line revision note under the title of each changed file.
- `FINAL_SUPPORTING_FILES_COMBINED.md`, rebuilt from the corrected files.
- The folder `README.md`.

`FINAL_DATA_AND_LICENCE_DECISION.md` was not changed.

---

## 8. Still unresolved

Only items that this pass raised or could not close. The existing lists in SPEC §6 and CHANGELOG section K stand as they were.

| # | Item | Why it is open | What would close it |
|---|---|---|---|
| U1 | A missing fill-reference bar in the `-exec` files | Under C1 the order is already sent when the gap becomes known, so "no trade" is not causal. A provisional rule is written in (fill at the next bar that exists, flagged). It replaces an earlier rule, so it needs your acceptance | Your yes, or a different rule |
| U2 | Whether to carry `E2` | It is new and adds one entry level to the Strategy A grid. Nothing else depends on it | Your yes or no |
| U3 | The true exit price after a fill beyond the stop, with bars only | Bars cannot show it. It is bracketed, not known | Quote or trade data for the minutes after entry (decision H-04) |
| U4 | The size of each delay component | Feed, processing and transmission delay are unmeasured, and no feed or broker is named. Sixty seconds is a bound of the model | A named feed and broker; measurement |
| U5 | Whether an archived bar equals what was knowable when the bar ended | Vendors may fold late or corrected prints into bars afterwards. `E1` assumes they do not change the 09:34 bar | The vendor answer to the bar-construction question already drafted in DATA §6 |
| U6 | Ill-formed bars | C3 stops an order when planned risk is zero or less. Whether the data layer should also treat such a bar as missing is not decided | A rule at the R2 data audit |

On U1: market-wide trading halts in the first minutes of the session did occur inside Strategy A's sample, in March 2020. That is recalled, not verified in this pass.

---

## 9. What was not changed

- Every rule in the paper and notebook specifications, for both strategies.
- Direction, stop, target and sizing formulas in the executable specifications, apart from the no-order rule for `R_plan ≤ 0`.
- `E0` and `E1` fill references. `E1` is still the 09:36 open for A and the open of bar `τ + 1 min` for B.
- Cost parameters, scenario values `S1` and `S2`, and the cost grid levels.
- Margin scenarios and the finding that the four leverage figures are reference ratios only.
- Data, licence and vendor findings.
- Statistical methods, the power illustration, windows W1 to W4, and the absence of any numeric threshold.
- All ten user decisions, their defaults, their questions and their provisional planning assumptions. Only the statements of *when* H-05 and H-09 are needed were corrected.

---

## 10. Checks made on this revision

| Check | Result |
|---|---|
| Every quoted passage is identical to the text in its file | Yes: cut from the files by script |
| Superseded wording ("by construction", "always passes", "pre-declared number of days", "immediate stop-out", "last completed bar") | Gone from the final files, except where the changelog or a revised passage describes the 26 December text |
| S0 prerequisites agree across VAL §1, CHECK Stage 1, DEC and REPORT §1 | Yes: H-06, H-07, H-08 structure in all four |
| H-09 placed at S6 and R1 in VAL, CHECK, DEC, REPORT and ARCH | Yes |
| H-05 absent from every Phase S prerequisite list | Yes |
| Every table has a consistent column count | Yes, in all eight final files and this one |
| As-issued copies match the 26 December files | Yes: copied before any edit, timestamps preserved |
| Medium and High files, and the two input files | Not touched |
| Combined supporting file equals the seven corrected files | Yes: rebuilt and compared |

Not done, by instruction: no fixture file was created, nothing was run against data, and no rule was tested. The fixture rows above are specifications of fixtures to be written later.
