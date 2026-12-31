# FINAL_CORRECTION_ADDENDUM_R3.md

**Revision 3 of the final reconciliation package.** Prepared 27 December 2026.

A final narrow correction pass on the four matters raised by the fourth independent review. The review accepted D2 and D4, and the arithmetic of D1. Nothing accepted was reopened. This was a document correction only: no code, no fixture files, no tests, no backtests, no data, no vendor contact, no purchase. The package is a research blueprint in draft. Nothing in it claims that either strategy works.

**Later revision.** `FINAL_CORRECTION_ADDENDUM_R4.md` (revision 4, the same day) changes three things recorded below. The class `conclusion_unaffected` and the "extreme-case imputations" of J3 are withdrawn: any unpriced session now makes an evaluation incomplete. `EQ` is described as a quote-based simulated estimate, not as modelling an actual fill (J1). The general disclaimer sentence is reworded. It also adds H-14. Where the two differ, revision 4 governs. The quoted blocks below are the text as it stood at revision 3, kept in `revision_3_2026-12-27/`.

How to read this file:
- Each correction has a tag, `J1` to `J4`. The same tag marks every changed passage inside the final files. The letters E to I were skipped because they already name entry levels, fill-ins, gap classes, decisions and the impact term.
- A quoted block is revised text, word for word as it now stands in the named file. The blocks were cut from the files by script.
- This file adds to the revision 1 and revision 2 addenda. Where they differ, this one governs.
- Revision 2 is kept in `revision_2_2026-12-27/`, revision 1 in `revision_1_2026-12-27/`, and the 26 December package in `as_issued_2026-12-26/`.
- File short names: SPEC, VAL, CHECK, DEC, ARCH, DATA, REPORT, as in `FINAL_CHANGELOG.md`.
- Evidence: every determination here is INFERENCE from timing logic and from the package's own text. No new external source was read.

---

## 1. Summary

| Tag | Matter raised | Was the review right? | Resolution | Files changed |
|---|---|---|---|---|
| J1 | `E1` and `E2` require the order to be live before the fill-reference bar, then price it at that bar's open. A market order live in the intervening minute would execute earlier | Yes | `E1` and `E2` (A) and `E1` (B) are defined as next-bar-open proxies: causally admissible reference prices, not estimates of a market order's fill. `EQ`, the quote-based level, is the only one that models an actual fill | SPEC, VAL, ARCH, DEC, DATA, CHECK, REPORT |
| J2 | F-AX3 expires opening orders at the end of the fill-reference minute, but `SG-reopen` and `SG-nextbar` fill later | Yes | Both sensitivities are defined as overriding F-AX3 with an extended order lifetime. The rule in force is recorded in the event ledger and the trial ledger. The result of record is unchanged | SPEC, VAL, ARCH |
| J3 | Leaving unpriced sessions out of the return series can bias the mean and Sharpe | Yes | The bias is stated. Handling is ordered: recover from a second licensed source, disclose, test under two extreme-case imputations, and class the evaluation `incomplete` when the unknown outcomes could change the conclusion. Never zero | VAL, SPEC, ARCH, DATA, CHECK |
| J4 | Three choices were listed for acceptance but could be read as approved | Yes | Each is now a numbered pending decision, H-11 to H-13, marked not approved | DEC, SPEC, VAL, CHECK, REPORT |

Four consequences go beyond the review's wording. Each follows from one of the four matters:
- `E0` is no longer called an "optimistic bound". Once `E1` is a proxy, a real fill need not lie between `E0` and `E1`, so neither is a bound (J1).
- The ledger value `causal_bar_approx` is renamed `next_bar_open_proxy`, so the label cannot be read as an approximation of a fill (J1).
- The rule for classing an evaluation `incomplete` is new text, VAL §8.5. It contains no numeric threshold and is itself pending under H-13 (J3).
- H-12 gains a third alternative, "no return recorded", because the zero it currently enters stands for an outcome that is in fact unknown (J4).

---

## 2. J1 — what `E1` and `E2` represent

**Finding.** The review is right. Revision 2 required `order_live_ts` to fall before the fill-reference bar and then treated that bar's open as the order's fill. Both cannot hold for a market order. An order live at 09:35:20 in a trading market executes at about 09:35:20, against the quote, at a price bars do not show. Being causally later than the decision makes the 09:36 open usable without look-ahead. It does not make it that order's fill.

Revision 1 had noted that the real fill falls inside bar 09:35, and then said the difference "is part of `s_in`". Nothing supports that, and it is withdrawn.

**Resolution.** Both of the review's options are used, each for what it can do.
1. *Bar levels are proxies.* `E1` and `E2` in Strategy A and `E1` in Strategy B are next-bar-open proxies. Each prices the order at the opening print of the fill-reference bar. None estimates the actual fill.
2. *What the timing condition still does.* It makes the proxy causally admissible. That is all it does. The condition, the timestamps and the manifest refusal from D1 are unchanged.
3. *What is not known.* The gap between proxy and real fill is the price move from `order_live_ts` to the next bar's open, plus the difference between a quote and a trade print. It is unmeasured, its sign is unknown, and no bound is claimed. `s_in` is a stress added to the proxy, not an estimate of that gap.
4. *The executable model already exists on paper.* `EQ` takes the first eligible quote stamped strictly later than `order_live_ts`. It is the only level that models an actual market-order fill. It needs licensed quote data (H-04) and is not built in the first pass.
5. *Labels.* Ledger rows carry `fill_class = next_bar_open_proxy`. Every bar-only result carries the sentence "entry and exit prices are bar-open proxies, not fills; no result is an executable estimate". Calling an `E1` or `E2` price a fill is added to the prohibited list.
6. *`E0`.* It stays idealised and is now called a reference, not a bound.
7. *Unchanged.* `E1` remains the bar-only result of record and the level the promotion test uses (D4). What changed is what that result may be called.

**Revised passages.**

*SPEC §2.1 — step 7 of the event table, the new definition, and admissibility point 2.*

> | Step | Time | What is known |
> |---|---|---|
> | 7 | `fill_ts` ≥ step 6 | The proxy price: the first eligible print at or after step 6. At `E1` and `E2` this is a reference price, not an execution `[J1]` |

> **What the bar levels are `[J1]`.** `E1` and `E2` in Strategy A, and `E1` in Strategy B, are **next-bar-open proxies**. Each prices the order at the opening print of the fill-reference bar. None is an estimate of the fill a market order would actually receive.
> - A market order that is live at `order_live_ts`, in a market that is trading, executes at about that moment, against the quote. Under the timing condition that moment falls inside the intervening minute, before the fill-reference bar begins. Bars neither time-stamp that execution nor show its price.
> - The timing condition makes the proxy *causally admissible*: its price prints after the decision and after the order could be live, so using it involves no look-ahead. It does not make the proxy a fill.
> - The proxy differs from the real fill by the price move between `order_live_ts` and the fill-reference open, and by the difference between a quote and a trade print. Neither has been measured. The sign is unknown and no bound is claimed.
> - `s_in` is a stress added to the proxy price. It is not an estimate of that difference (§5.1).
> - The only level that models an actual market-order fill is `EQ`: the first eligible quote stamped strictly later than `order_live_ts`. It needs licensed quote data (H-04) and is not built in the first pass.
> - In the ledger these rows carry `fill_class = next_bar_open_proxy`, and `fill_ts` is the time of the proxy price.
> - Wherever this register says "fill" at a bar level, it means the modelled entry or exit at the proxy price, not an observed execution.

> 2. *Fill reference.* The fill reference is the open of the bar that starts 60 seconds after the decision bar ends, at `fill_ref_bar_start_ts`. Under the timing condition the order is live strictly before that bar begins, so its open prints after the order is live `[D1]`. That makes the open admissible as a proxy price. It does not make it the order's fill `[J1]`.

*SPEC §2.2 — all four rows, the limits, and the naming note.*

> | Level | Decision bar | Fill reference | Valid when | Status and use |
> |---|---|---|---|---|
> | `E0` | 09:34 | `O[09:35]` | `Δ = 0`, which no system achieves | **Idealised.** Zero latency, next print. Not causally admissible from bar data. An idealised reference, not a bound: the real fill need not lie between `E0` and `E1`. Always reported; never the promotion result `[J1]` |
> | `E1` | 09:34 | `O[09:36]` | `0 < Δ < 60 s` | **Next-bar-open proxy, not a fill** `[J1]`. Causally admissible **because it reads nothing from bar 09:35**. Not a model of any real latency and not an estimate of a market order's fill. The bar-only result of record `[C1]` |
> | `E2` | 09:35 | `O[09:37]` | `0 < Δ < 60 s`, with `Δ` counted from 09:36:00, so the order is live strictly before 09:37:00 | Next-bar-open proxy, like `E1` `[J1]`. Causally admissible. Direction, stop and size are the same as `E1`; the only extra input is `C[09:35]`, used by the pre-submission check in §2.3. Class `sensitivity`: reported apart from the `E1` headline, never in place of it, and counted in the trial ledger. Accepted in review on 27 December `[C1]` `[D1]` |
> | `EQ` | 09:34, plus quotes delivered by `decision_ts` | First eligible quote stamped strictly later than `order_live_ts`, with the four delay parts declared in advance `[D1]` | Quote data is licensed | The only level that models an actual market-order fill `[J1]`. Replaces the bar levels when available |

> `E1` remains causally admissible `[C1]`. Its limits:
> - The 60-second bound belongs to the model; it is not a measurement. A feed that delivers the 09:34 bar more than 60 seconds late cannot run `E1`, and a 15-minute-delayed feed cannot run any of these levels live.
> - A market order that is live inside bar 09:35 executes inside bar 09:35, at a price bars cannot show. `E1` does not estimate that price. It substitutes the 09:36 open, a later reference price. The difference is not covered by `s_in` and is not bounded `[J1]`.
> - `E1` assumes the archived 09:34 bar is what could be known at 09:35:00. Late or corrected prints that a vendor later folds into its bars cannot be separated out from bar data (§6, item 7).
>
> With bar data only, no result is called "executable" and no entry price is called a fill. The evaluation result is the pair (`E0` idealised reference, `E1` next-bar-open proxy), and both are published with that limitation stated `[J1]`.
>
> The suffix `-exec` and the words "executable specification" name the rule sets written with causal timing and declared costs. They do not describe the bar-only entry prices, which are proxies `[J1]`.

*SPEC §0.1 — run class. SPEC §4.6 — Strategy B.*

> | Class | Purpose |
> |---|---|
> | `execution_evaluation` | The frozen rule under causally admissible timing and declared costs. With bars only its entry prices are proxies, not fills (§2.1) `[J1]` |

> As in §2.1, B's `E1` is a next-bar-open proxy. A market order that is live before `τ + 60 s` executes inside the bar that starts at `τ`, at a price bars do not show. The open of bar `τ + 1 min` is a later reference price, not that fill. This holds for every B position change: opening, closing and reversing `[J1]`.

> | Level | Decision bar | Fill reference | Valid when | Status |
> |---|---|---|---|---|
> | `E0` | Ends at `τ` | `O` of bar `τ` | `Δ = 0` | Idealised next print; a reference, not a bound `[J1]` |
> | `E1` | Ends at `τ` | `O` of bar `τ + 1 min` | `0 < Δ < 60 s` | Next-bar-open proxy, not a fill `[J1]`. Causally admissible; reads nothing from bar `τ` |
> | `EQ` | Ends at `τ`, plus quotes delivered by `decision_ts` | First eligible quote stamped strictly later than `order_live_ts` | Quote data is licensed | The only level that models an actual market-order fill `[J1]` |

*SPEC §5.1 and §5.2 — what `s_in` does not cover.*

> | Symbol | Unit | Covers | Does not cover |
> |---|---|---|---|
> | `s_in` | $/share | Entry: half-spread, drift between the reference print and the fill, impact at baseline size | Commission; the minute-scale delay (that is the entry level); the difference between a bar proxy price and a real market-order fill (§2.1) `[J1]` |

> Each order pays exactly one of `s_in`, `s_out`, `s_stop`, or nothing (a limit fill). Spread is inside those terms and is charged once per order. At `E1` and `E2`, `O_e` is a proxy price; adding `s_in` to it does not turn it into a fill `[J1]`.

*VAL §3 — assertions 4, 5 and new 11. VAL §5 — grid row and the sentence carried by every result.*

> 4. A fill with `fill_class = next_bar_open_proxy` takes its price from the open of a bar that starts at or after `fill_ref_bar_start_ts`, which is 60 seconds after the end of the latest bar its decision read `[D1]`. No field of that bar, or of any bar between it and the decision bar, is an input to the decision, the size, or whether the order was sent. A `quote_based` fill takes a quote stamped strictly later than `order_live_ts` `[C1]`.
> 5. `E0` fills and paper fills carry `fill_class = idealised` with a sub-label (`zero_latency_next_print` for A paper and all `E0`; `same_print_as_decision` for B paper). They are reported as idealised references or replications and never as executable results `[J1]`.
> 11. An `E1` or `E2` entry, in A or B, carries `fill_class = next_bar_open_proxy`. No output calls its price a fill, an executed price or an executable estimate. Only a `quote_based` row models an actual market-order fill `[J1]`.

> | Dimension | Levels |
> |---|---|
> | Entry level | `E0`, `E1`; for Strategy A also `E2`, class `sensitivity` `[C1]`; `EQ` with declared delays only if quote data is licensed. The bar levels are proxies, not fills (SPEC §2.1) `[J1]` |

> - With bars only, every result carries this sentence: entry and exit prices are bar-open proxies, not fills; no result is an executable estimate `[J1]`.

*VAL §10 — the promotion bullet and the prohibited line.*

> - on W1, at `E1`, under that cost scenario, the net result in that unit is at or above the minimum effect. This is the result of record: fills at or beyond the stop priced by `SX-next` (SPEC §2.3) and missing fill references handled as in SPEC §2.5. Its entry prices are next-bar-open proxies, not fills (SPEC §2.1) `[J1]`. A positive result below the minimum effect does not qualify;
> - Calling an `E0` or paper result executable, or calling an `E1` or `E2` price an actual fill or an executable estimate `[J1]`.

*ARCH §6 — ledger fields.*

> | Field | Meaning |
> |---|---|
> | `fill_ts` | When the modelled fill occurs. For a `next_bar_open_proxy` row it is the time of the proxy price, not of an execution `[J1]` |
> | `fill_class` | `idealised` (with sub-label); `next_bar_open_proxy` for the bar levels `E1` and `E2`, a reference price that is never reported as a fill (replaces `causal_bar_approx`) `[J1]`; `quote_based`, the only class that models an actual market-order fill; or `conditional_bar_scenario` for an exit priced by `SX-next` or `SX-adv`, or by a priced closing-order row of SPEC §2.5 `[D2]` `[D3]` |

*DEC — H-04 rows and settled items. DATA §2. CHECK 5.4.*

> | | |
> |---|---|
> | Research resolves | With bars only, the entry is represented by two reference prices: `E0` (idealised) and `E1` (a next-bar-open proxy). Neither is a fill, and the real fill need not lie between them. No bar-only result is an executable estimate `[J1]` |
> | Depends on / blocks | H-01. Without quotes, the cost model stays an assumption and every entry price stays a proxy `[J1]` |

> - `E0` is an idealised reference and never the promotion result; `E1` is the bar-only result of record. Both are reference prices, not fills `[J1]`.
> - `E1` reads nothing from bar 09:35 (A) or from the bar that starts at the decision time (B). It is causally admissible for a total delay under 60 seconds, counted from the end of the decision bar to the order being live `[C1]` `[D1]`. It is a next-bar-open proxy: a market order live in the intervening minute would execute earlier, at a price bars do not show `[J1]`.

> | Need | For | Minimum |
> |---|---|---|
> | Quotes or trades around decision times | Executable fills. This is the only way to model an actual market-order fill; every bar-based entry price is a proxy (SPEC §2.1) `[J1]` | Optional (H-04) |

> | # | Item | Gate | Blocked by |
> |---|---|---|---|
> | 5.4 | Cost and execution stress on W1. Bar-level entry prices are proxies, not fills `[J1]` | R4 | 5.3, 4.9 |

*REPORT §1 item 2 and issue 2.*

> 2. The 09:35 open is an idealised fill. With bars only, the causally admissible entry price is the 09:36 open, provided the order reads nothing from bar 09:35 `[C1]`. It is a next-bar-open proxy, not the fill a market order would receive `[J1]`. The same applies to Strategy B's half-hour fills, which the High package and the reconciliation review both missed.

> | | |
> |---|---|
> | Final determination | `E0` is idealised: the 09:35 open can print before an order based on the 09:34 close exists. It is reported as an idealised reference and never as the promotion result. `E1` is causally admissible and is a next-bar-open proxy: not a latency model and not an estimate of a market order's fill `[J1]`. With bars only, no result is called executable; the pair (`E0`, `E1`) is published with that limitation. Sub-minute modelling needs time-stamped quotes and trades with feed timestamps and a declared delay (`EQ`). Sizing uses the 09:34 close or a decision-time quote and nothing from the fill bar. Planned risk and realised risk are separate fields |

---

## 3. J2 — the order lifetime of `SG-reopen` and `SG-nextbar`

**Finding.** The review is right. F-AX3 ends an opening order at the end of the fill-reference minute. Both sensitivities fill later than that, and revision 2 did not say how.

**Resolution.**
1. Each sensitivity **overrides F-AX3** and uses an extended lifetime. It is a different order instruction, an order left working, not the order of record priced differently.
2. The extended expiry is defined for each: the end of the first bar after the recorded resumption (`SG-reopen`), or the end of the next bar that exists (`SG-nextbar`), in the same session only. If there is no such bar there is no fill.
3. The event ledger records `lifetime_rule` and the `entry_expiry_ts` that rule gives, on every opening order. The trial ledger records the same `lifetime_rule` for every run.
4. The result of record is unchanged. It always carries `lifetime_rule = F-AX3`.
5. F-AX3 itself is reworded as the lifetime of the *modelled* order, to agree with J1: a real market order live in a trading market would already have executed.
6. Direction, stop and size are not recomputed for the later price.

No contradiction was found that required changing any result of record.

**Revised passages.**

*SPEC §2.5 — new passage, the two table rows, and the reporting line.*

> **The two sensitivities override the expiry `[J2]`.** `SG-reopen` and `SG-nextbar` do not price the order of record differently. Each replaces F-AX3 with a longer lifetime, so each is a different order instruction: an order left working after the fill-reference minute.
>
> | Sensitivity | `lifetime_rule` | Extended `entry_expiry_ts` | Proxy price |
> |---|---|---|---|
> | `SG-reopen` | `SG-reopen` | End of the first bar after the recorded resumption, same session only. If trading does not resume in the session there is no fill | Open of that bar |
> | `SG-nextbar` | `SG-nextbar` | End of the next bar that exists, same session only. If no later bar exists there is no fill | Open of that bar |
>
> - The specification of record always carries `lifetime_rule = F-AX3`. A sensitivity never changes the result of record.
> - Every order row in the event ledger carries `lifetime_rule` and the `entry_expiry_ts` that rule gives (ARCH §6). Every trial-ledger row carries the same `lifetime_rule` (VAL §8.4).
> - Direction, stop and size are not recomputed for the later price. A sensitivity fill at or beyond the stop is treated as in §2.3.
> - Both prices are bar-open proxies, as in §2.1.
> - Closing orders never expire, so they need no override.

> | Case | Order | What the engine may infer | Result of record | Sensitivity |
> |---|---|---|---|---|
> | `G-halt`, not known at the decision: the halt begins later, or its notice arrives later | Sent | That an order was sent and no eligible print exists in its lifetime. Not whether it executed before the halt, was held, or was cancelled | No return recorded; `execution_unobservable`; reported separately | `SG-reopen`: extended lifetime; fill at the open of the first bar after the recorded resumption, same session only `[J2]` |
> | `G-notrade` | Sent; live through the fill-reference minute; cancelled at expiry | That no qualifying trade printed. Not that a real market order would have gone unfilled: it would execute against the quote, at a price bars do not show | No modelled fill; zero return; `entry_expired_no_print`; counted; reported separately. Pending your decision H-12 `[J4]` | `SG-nextbar`: extended lifetime; fill at the open of the next bar that exists `[J2]` |

> - `SG-reopen` and `SG-nextbar` are class `sensitivity`, are counted in the trial ledger, and are recorded there with their own `lifetime_rule` `[J2]`.

*VAL §2 — fixtures. VAL §3 — assertion 10 and a new test. VAL §5 — grid row.*

> | # | Situation | What differs by spec |
> |---|---|---|
> | A-30 | Fill-reference bar missing; `G-halt` not known at the decision: one case where it begins later, one where its notice arrives after `decision_ts` | Order sent; `execution_unobservable`; no return recorded. `SG-reopen` output: `lifetime_rule = SG-reopen`, the extended `entry_expiry_ts`, and a fill at the open of the first bar after the recorded resumption `[D3]` `[J2]` |
> | A-31 | Fill-reference bar missing; `G-notrade` | Order cancelled at `entry_expiry_ts`; `entry_expired_no_print`; zero return. `SG-nextbar` output: `lifetime_rule = SG-nextbar`, the extended `entry_expiry_ts`, and a fill at the open of the next bar that exists. Each other H-12 setting has its own expected output: next-bar fill of record, and no return recorded `[D3]` `[J2]` `[J4]` |
> | A-34 | `SG-reopen` where trading does not resume in the session; `SG-nextbar` where no later bar exists in the session | No fill under the sensitivity either. The output of record is unchanged and carries `lifetime_rule = F-AX3` `[J2]` |
> | B-21 | As A-34 to A-37, for Strategy B opening orders and cells | Same expected outputs `[J2]` `[J3]` |

> 10. Every missing fill-reference bar carries a `gap_class` with its evidence reference. Every opening order carries a `lifetime_rule`. Under `F-AX3`, the specification of record, no opening order has a fill at or after its `entry_expiry_ts`. Under `SG-reopen` or `SG-nextbar` the row carries that rule and its extended `entry_expiry_ts`, and the fill is before it. A `G-data` gap yields no fill price and no recorded return under any rule `[D3]` `[J2]`.
> - **Lifetime rule `[J2]`.** Run one missing-bar fixture under `F-AX3`, `SG-reopen` and `SG-nextbar`. Only a row whose `lifetime_rule` is an `SG` rule may have a fill at or after the F-AX3 expiry.

> | Dimension | Levels |
> |---|---|
> | Missing fill reference | Classes and results of record as SPEC §2.5; sensitivities `SG-reopen` and `SG-nextbar` reported beside them, each under its own extended order lifetime `[D3]` `[J2]` |

*VAL §8.4 — trial ledger.*

> - Each ledger row has: trial ID, run class, spec hash, data hash, code commit, window, who or what launched it, whether results were viewed, the order-lifetime rule (`lifetime_rule`), the count of unpriced sessions and the completeness class of §8.5 `[J2]` `[J3]`.
> - `E2`, `SG-reopen` and `SG-nextbar` runs are `sensitivity` cells: counted, flagged as non-selective, reported apart from the `E1` headline and never in place of it `[D1]` `[D3]`. An `SG` row differs from the row of record in its order lifetime as well as its price, and its `lifetime_rule` records that `[J2]`.

*ARCH §6 — event ledger.*

> | Field | Meaning |
> |---|---|
> | `lifetime_rule` | Opening orders only: `F-AX3` for the specification of record; `SG-reopen` or `SG-nextbar` for a sensitivity that overrides the expiry `[J2]` |
> | `entry_expiry_ts` | Opening orders only. Under `F-AX3`: `fill_ref_bar_start_ts` plus 60 s. Under an `SG` rule: the extended time SPEC §2.5 gives `[D3]` `[J2]` |

> The assertions on these fields are in VAL §3. The trial ledger (VAL §8.4) repeats `lifetime_rule` for each run and adds two cell-level fields: the count of unpriced sessions and the completeness class of VAL §8.5 `[J2]` `[J3]`.

---

## 4. J3 — sessions with no recorded return

**Finding.** The review is right. A session is unpriced because of what happened in it, so the missing outcomes are not a random sample. A mean or Sharpe ratio computed without them can be biased, and a count shown beside the result does not correct that.

**Resolution.** VAL gains §8.5.
1. *The problem is stated*, in SPEC §2.5 and VAL §8.5: non-random missingness, possible bias in either direction, size not estimable from the priced sessions.
2. *Recovery comes first.* Every `G-data` gap at a fill reference is looked up in a second licensed source, at R2, before any strategy run and without regard to results. A recovered session is priced by the ordinary rules and flagged.
3. *Never zero.* An unknown return is not replaced by zero anywhere.
4. *When an evaluation is incomplete.* Each metric is recomputed under two extreme-case imputations fixed in advance: every unpriced session given the lowest, then the highest, daily net return among the priced sessions of the same cell. If either changes the sign of the net result or whether it meets the H-08 minimum effect, the evaluation is classed `incomplete`.
5. *What incomplete means.* No headline metric is reported, the figures appear only in a table marked incomplete, and the cell cannot support a promotion proposal.
6. *No threshold.* No count or percentage of missing sessions is used. The test is whether the unknown outcomes could change the conclusion.

Limits, stated plainly:
- The two imputations are not bounds. A real outcome can lie outside the range of the priced sessions.
- Recovery works only on dates the second source covers. The data plan has a second source for an overlap period only, so older gaps go straight to the imputation test.
- A halt case cannot be recovered from any bar source.
- The choice of imputation is a choice. It is fixed in advance and has no free number, but a stricter and a weaker rule are both defensible. That is why the whole of §8.5 is pending under H-13.

**Revised passages.**

*VAL §8.5 — new, in full.*

> ### 8.5 Sessions with no recorded return `[J3]`
>
> Pending your decision H-13. Until you decide, this is the default the documents are drafted on. It is not approved.
>
> A session has no recorded return when its outcome exists in the market but cannot be priced from the data held: flags `execution_unobservable` and `data_quality_unresolved` (SPEC §2.5). These are called *unpriced sessions* here.
>
> **Why leaving them out is not neutral.**
> - A session is unpriced because of what happened in it: a halt, or a feed that failed. Both can be more common on disorderly days. The missing outcomes are therefore not a random sample of all outcomes (INFERENCE).
> - A mean daily return, a Sharpe ratio or a drawdown computed on the priced sessions alone can be biased, in either direction. The size of the bias cannot be estimated from the priced sessions.
> - Entering zero is not a remedy. It invents an outcome and understates dispersion. An unknown return is never replaced by zero.
>
> **Order of handling.**
> 1. *Recover.* For every `G-data` gap at a fill reference, look for the bar in a second licensed source. This is done for all such gaps at R2, before any strategy run, and never by reference to a result. The second source must have its own bar-convention proof. A recovered session is priced by the ordinary rules and carries `recovered_second_source`. A gap on a date the second source does not cover cannot be recovered. A halt case (`execution_unobservable`) is not a data fault and no bar source can resolve it; quote data could (H-04).
> 2. *Disclose.* Every cell shows the sessions in the window, the priced sessions, the unpriced sessions by flag with their dates, and the recovered sessions. Every metric computed without unpriced sessions is labelled "priced sessions only, n of N".
> 3. *Describe the missing sessions.* Their dates are listed with the opening-range size and the overnight gap, which exist even when the fill reference does not, beside the same figures for priced sessions. This is description, not a test.
> 4. *Test whether they could change the conclusion.* Each metric is recomputed twice with the unpriced sessions filled in: once giving every unpriced session the lowest daily net return among the priced sessions of the same cell, once the highest. These two extreme-case imputations are fixed here, in advance. They are not bounds, because a real outcome can lie outside the priced range, and neither is ever reported as a result.
> 5. *Classify.*
>
> | Class | When | What may be reported |
> |---|---|---|
> | `complete` | No unpriced session | Headline metrics |
> | `complete_recovered` | Every gap was recovered in step 1 | Headline metrics, with the recovered count |
> | `conclusion_unaffected` | Unpriced sessions remain, and under both imputations the sign of the net result and whether it meets the H-08 minimum effect are the same as on the priced sessions | Metrics labelled "priced sessions only", with both imputed figures beside them |
> | `incomplete` | Unpriced sessions remain, and either imputation changes the sign of the net result or whether it meets the H-08 minimum effect | No headline metric. The cell is shown as incomplete, with the priced-only and imputed figures in a table marked as such |
>
> - Where the H-08 minimum effect has not yet been declared, only the sign is tested, and the class is set again once it has been.
> - An `incomplete` cell cannot support a promotion proposal (§10). Any statistic derived from it (§8.1, §8.3) carries the same label.
> - No count or percentage of unpriced sessions is used as a threshold. The test is whether the unknown outcomes could change the conclusion.
> - Nothing in the classification is chosen after results are seen: the two imputation values and the two conclusions tested are fixed here.

*SPEC §2.5 — reporting line and data-quality paragraph.*

> - A session with no return recorded is never entered as zero. Leaving it out is not neutral either: the outcomes are not missing at random, and a mean or Sharpe ratio computed without them can be biased. The handling, and the rule for classing an evaluation as incomplete, are in VAL §8.5 `[J3]`. Pending your decision H-13 `[J4]`.
> **Data quality.** VAL gate R2 already requires that no gap in the sample is unexplained. A `G-data` gap whose cause is later confirmed as a vendor outage satisfies R2 but stays unpriced: the market traded and the prices are missing. Only bars from a second licensed source can price it. Recovery from that source is attempted for every such gap, before any strategy run and without regard to any result; a recovered session carries `recovered_second_source` (VAL §8.5) `[J3]`.

*VAL §8.1, gate R2, fixtures, assertion 12.*

> | Item | Use | Limit |
> |---|---|---|
> | Unit of observation | Daily net portfolio return, zero on no-trade days. A session with no recorded return is not a no-trade day and is never entered as zero (§8.5) `[J3]` | Trade-level statistics overstate evidence in B, where trades within a day are dependent |

> | # | Gate | Artefact | Pass condition |
> |---|---|---|---|
> | R2 | Data contract and quality audit | Manifest, audit report, bar-convention proof per vendor, halt records and the gap-class table of SPEC §2.5 `[D3]`, and a recovery attempt from a second licensed source for every `G-data` gap at a fill reference `[J3]` | No unexplained gaps in the sample; every gap at a fill reference has a class |

> | # | Situation | What differs by spec |
> |---|---|---|
> | A-35 | A `G-data` gap at a fill reference: one that a second licensed source covers, one that it does not | Covered: priced by the ordinary rules from the second source, `recovered_second_source`. Not covered: `data_quality_unresolved`, no return recorded, never zero `[J3]` |
> | A-36 | A result series with unpriced sessions where neither imputation of §8.5 changes the sign or the H-08 comparison | Cell classed `conclusion_unaffected`; metrics labelled "priced sessions only", both imputed figures beside them `[J3]` |
> | A-37 | The same series, altered so that one imputation changes the sign or the H-08 comparison | Cell classed `incomplete`; no headline metric; not eligible for a promotion proposal `[J3]` |

> 12. Every evaluation cell carries its count of unpriced sessions and a completeness class (§8.5). No unpriced session has a return of zero, and no headline metric is produced for a cell classed `incomplete` `[J3]`.

*VAL §10 — promotion bullets and the prohibited line.*

> - that W1 evaluation is not classed `incomplete` (§8.5) `[J3]`;
> - shown beside it: the same result under `SX-adv`, under `SG-reopen` and under `SG-nextbar`; the `E0` result and, for Strategy A, the `E2` result; the W3 result; the number of sessions with no return recorded; and both imputed figures of §8.5. If the result falls below the minimum effect under `SX-adv` or either `SG` sensitivity, the proposal says so;
> - Entering an unknown return as zero, or reporting a headline metric from a series that silently omits unpriced sessions `[J3]`.

*ARCH §6 flags. DATA §2. CHECK 5.2.*

> | Field | Meaning |
> |---|---|
> | `flags` | `ambiguous_bar`, `filled_through_stop`, `skipped_through_stop`, `no_order_zero_risk`, `no_order_halt`, `execution_unobservable`, `entry_expired_no_print`, `data_quality_unresolved`, `exit_after_halt`, `exit_ref_delayed`, `recovered_second_source`, `scheduled_exit_approx`, `short_restriction`, `cap_bound` `[C1]` `[C2]` `[C3]` `[D3]` `[J3]` |

> | Need | For | Minimum |
> |---|---|---|
> | A second, independently sourced vendor on an overlap | Reconciliation; and the only way to price a `G-data` gap at a fill reference (VAL §8.5) `[J3]` | At least the most recent two years. A gap on a date outside the overlap cannot be recovered |

> | # | Item | Gate | Blocked by |
> |---|---|---|---|
> | 5.2 | Ingest; data contract; bar-convention proof; halt records and gap classes (SPEC §2.5); quality audit; a recovery attempt from the second source for every `G-data` gap at a fill reference `[D3]` `[J3]` | R2 | 5.1, 2.8 |

---

## 5. J4 — the decision register

**Finding.** The review is right. The three choices were listed for acceptance in the revision 2 addendum only. In the decision file itself they sat under "settled unless you object", inside one sentence about missing bars.

**Resolution.**
1. Three decisions are added to DEC: H-11 (order lifetime, F-AX3), H-12 (result of record for a no-trade minute) and H-13 (sessions with no recorded return). Each is headed NOT APPROVED and has a recommended default, alternatives, a provisional assumption marked not approved, and a question.
2. The settled list now says these three are not on it.
3. SPEC §2.5 and VAL §8.5 mark each rule as pending at the place it is stated.
4. None is needed for Phase S. Each is a declared parameter and the fixtures state the expected output under every setting. They are needed before R4, the first `-exec` run on real data. The accepted Phase S prerequisites are untouched.
5. On H-12 the recommended default is unchanged, as the review asked. The text now says that the default enters a zero for an outcome that is in fact unknown, and offers "no return recorded" as the strictest alternative.

**Revised passages.**

*DEC — the three new decisions, in full.*

> ## H-11 — Order lifetime when a fill-reference bar is missing (F-AX3) · NOT APPROVED
>
> | | |
> |---|---|
> | Research resolves | With bars, an opening order can be priced only at a print. If the fill-reference minute has none, the model needs a rule for how long the order stays eligible. The papers and the public code are silent (FILL-IN F-AX3, `FINAL_STRATEGY_SPEC_REGISTER.md` §2.5) |
> | Needs you | Whether a modelled opening order lapses at the end of the fill-reference minute, and whether an opening order is withheld during a halt the strategy knows of |
> | Recommended default | F-AX3 as written: the modelled order lapses at the end of the fill-reference minute; no opening order during a known halt; closing orders never lapse. Longer lifetimes are run as the sensitivities `SG-reopen` and `SG-nextbar` |
> | Alternatives | An order left working to the end of the session: makes the `SG` fills the result of record, and prices orders long after the signal that produced them. An order left working for a stated number of minutes: needs a number nobody has a basis for |
> | Consequence of the default | On an affected session the result of record is "no fill" or "no return recorded", and the later-fill figures appear only as sensitivities |
> | PA-11 | F-AX3 as written. Not approved |
> | **Question** | **Should a modelled opening order lapse at the end of the fill-reference minute, with longer lifetimes shown only as sensitivities?** |
>
> ## H-12 — Result of record for a verified no-trade minute · NOT APPROVED
>
> | | |
> |---|---|
> | Research resolves | A real market order in an open market would execute against the quote even in a minute with no trade, and bars show no price for it. The true outcome of such a session is therefore unknown, and any result of record is a convention (`FINAL_STRATEGY_SPEC_REGISTER.md` §2.5). For SPY, QQQ and TQQQ near the open the case should be rare; that is expected, not verified |
> | Needs you | Which convention is the result of record |
> | Recommended default | No modelled fill and a zero return for the session, flagged `entry_expired_no_print`, listed, with the `SG-nextbar` figure beside it. This is the revision 2 rule, unchanged |
> | Alternatives | (a) The reverse: next-bar fill of record, no-fill as the sensitivity. (b) No return recorded: the session is treated as unpriced and handled under H-13. Option (b) is the strictest reading, because the default enters a zero for an outcome that is in fact unknown |
> | Consequence of the default | A zero is entered for a session whose real outcome is unknown. If the R2 audit finds this class is not close to empty, revisit this before R4 |
> | PA-12 | No fill, zero return, `SG-nextbar` shown. Not approved |
> | **Question** | **For a verified no-trade minute, should the result of record be "no fill, zero return", the next-bar fill, or "no return recorded"?** |
>
> ## H-13 — Sessions with no recorded return · NOT APPROVED
>
> | | |
> |---|---|
> | Research resolves | Such sessions are not missing at random, so leaving them out can bias the mean and the Sharpe ratio, and entering zero invents an outcome (`FINAL_VALIDATION_PROTOCOL.md` §8.5). Research cannot say how large the bias is |
> | Needs you | How strict the rule is for showing a headline result when some outcomes are unknown |
> | Recommended default | `FINAL_VALIDATION_PROTOCOL.md` §8.5: recover from a second licensed source where one covers the date; never enter zero; show the count and the dates; recompute under two extreme-case imputations; class the evaluation `incomplete`, with no headline metric and no promotion proposal, when either imputation changes the sign or the H-08 comparison |
> | Alternatives | Stricter: any unpriced session makes the evaluation incomplete. Simple, and can leave a long sample without a headline because of one fault. Weaker: leave them out and show the count only (the revision 2 text). That hides a possible bias behind a count |
> | Consequence of the default | Recovery depends on a second source, which the data plan has only for an overlap period (`FINAL_DATA_AND_LICENCE_DECISION.md` §2). Older gaps cannot be recovered and go to the imputation test |
> | PA-13 | `FINAL_VALIDATION_PROTOCOL.md` §8.5 as written. Not approved |
> | **Question** | **Do you accept the §8.5 rule, or do you want the stricter or the weaker alternative?** |

*DEC — title line, rank rows, when-needed row, settled item.*

> **Final reconciliation — the thirteen decisions that are yours.** Prepared 26 December 2026. Ten were issued then; H-11 to H-13 were added in revision 3 `[J4]`.

> | Rank | Decision | Why it ranks here |
> |---|---|---|
> | 11 | H-13 Sessions with no recorded return | Decides when a result may be shown as a headline at all `[J4]` |
> | 12 | H-11 Order lifetime | Changes results only on sessions with a missing fill-reference bar `[J4]` |
> | 13 | H-12 No-trade minute | Expected to affect very few sessions, possibly none `[J4]` |

> | Needed before | Decisions |
> |---|---|
> | The first `-exec` run on real data (gate R4) | H-11, H-12, H-13. In Phase S each is a declared parameter and the fixtures cover every setting `[J4]` |

> - A missing bar at a fill reference is classed as a verified halt, a verified no-trade minute, or a data gap. A data gap is never priced at the next observed bar `[D3]`. Three choices inside that rule are **not** settled and are not on this list: they are H-11, H-12 and H-13 `[J4]`.

*SPEC §2.5 — F-AX3 as reworded, and the note on the no-trade row. SPEC §6.*

> **Order lifetime (FILL-IN F-AX3). Pending your decision H-11 `[J4]`.**
> - An *opening* order is any Strategy A entry and any Strategy B order that opens a position. It is live from `order_live_ts`. In the bar model it can be priced only at an eligible print inside the fill-reference minute. If none exists by `entry_expiry_ts = fill_ref_bar_start_ts + 60 s`, the specification of record models no fill and treats the order as cancelled at that time. It fills no opening order after that.
> - This is the lifetime of the *modelled* order. A real market order that was live in a trading market would already have executed, at a price bars do not show (§2.1) `[J1]`.

> The zero in the `G-notrade` row is a convention of the modelled order, which found no proxy price inside its lifetime. It is not an observation that a real order went unfilled. It is the one place where this register enters a return for a session whose real outcome is unknown, which is why it is a pending decision (H-12) with "no return recorded" among the alternatives `[J4]`.

> Which gate each item blocks `[C4]`: items 2 and 3 block the spec drafts and fixtures (gate S0). Item 10 is closed. Items 9 and 11 are needed at gate R2 and do not block Phase S, because fixtures supply their own gap classes and halt records. Item 12 is needed before R4 and does not block Phase S, because each of its three choices is a declared parameter `[J4]`. The rest block a Phase R gate or the freeze, not Phase S `[D3]`.

> | # | Item | Needs |
> |---|---|---|
> | 12 | Order lifetime (F-AX3), the result of record for a no-trade minute, and the treatment of sessions with no recorded return `[J4]` | Your decisions H-11, H-12 and H-13. None is approved |

*VAL §1 — gate note. CHECK 4.9. REPORT.*

> - **H-11, H-12 and H-13 are not needed for any Phase S gate** `[J4]`. Each is a declared parameter, and the fixtures state the expected output under each setting. They are needed before R4, the first `-exec` run on real data. None is approved.

> | # | Item | Gate | Blocked by |
> |---|---|---|---|
> | 4.9 | Answer H-11, H-12 and H-13: order lifetime, the no-trade minute, sessions with no recorded return. Until then each is a declared parameter and none is approved `[J4]` | — | You |

> | File | Contents |
> |---|---|
> | `FINAL_USER_DECISIONS.md` | H-01 to H-13 with defaults and exact questions `[J4]` |

---

## 6. Cross-document consistency check

Run by script over the report and the seven supporting files after the last edit.

| # | Check | Result | Detail |
|---|---|---|---|
| 1 | `E1` and `E2` in Strategy A and `E1` in Strategy B are defined as next-bar-open proxies, not fills, in every place that describes them | Pass | 13 statements in 5 files agree |
| 2 | Wording that treated a bar entry price as a fill, a bound or a bracket is gone ("optimistic bound", "bracketed between", "part of `s_in`", "approximated from bar opens", `causal_bar_approx`, and others) | Pass | 0 live uses; the only mentions are the ARCH note recording the rename and the REPORT row quoting the earlier review's position |
| 3 | The quote-based level `EQ` is named as the only one that models an actual market-order fill, with the first eligible quote after `order_live_ts` | Pass | 5 statements agree |
| 4 | The accepted D1 arithmetic is intact: total delay by its end points, and the order live strictly before the fill-reference bar | Pass | 6 statements present |
| 5 | The accepted D2 passage (exit after a fill beyond the stop) is word for word as in revision 2; the D4 promotion bar is unchanged; VAL §8.5 and §10 add no numeric threshold | Pass | D2 identical; D4 sentences present; 0 numeric thresholds |
| 6 | `SG-reopen` and `SG-nextbar` are stated to override the F-AX3 expiry with an extended lifetime, and `lifetime_rule` is recorded in the event ledger (ARCH §6) and the trial ledger (VAL §8.4) | Pass | 12 statements in 3 files agree |
| 7 | Every result of record in SPEC §2.5 is unchanged from revision 2: the four opening-order outcomes, the three closing-order rows and the three gap classes | Pass | 4 outcomes, 3 closing rows and 3 class rows identical |
| 8 | Unpriced sessions: the non-random missing-data problem and its possible bias are stated; recovery from a second licensed source comes first; the `incomplete` class and its consequences are defined once (VAL §8.5) and cited consistently | Pass | 15 statements in 6 files agree |
| 9 | No unpriced session (`execution_unobservable`, `data_quality_unresolved`) is given a zero return anywhere. The one zero entered for an uncertain outcome is the `G-notrade` convention, which SPEC §2.5 and DEC H-12 both disclose as such | Pass | 0 exceptions; the `G-notrade` convention is disclosed in both files and pending |
| 10 | F-AX3, the no-trade result of record and the treatment of unpriced sessions are numbered pending decisions (H-11 to H-13), each marked not approved, with a provisional assumption and a question, and are cited the same way in SPEC, VAL, CHECK, REPORT and the README | Pass | 17 statements agree |
| 11 | No line that mentions H-11, H-12, H-13 or F-AX3 describes it as approved, accepted or settled | Pass | 0 such lines |
| 12 | The accepted Phase S prerequisites (S0: H-06, H-07, H-08 structure; H-09 before S6; H-05 not in Phase S) are word for word as in revision 2; H-11 to H-13 are needed only before R4 | Pass | identical in VAL, CHECK, DEC, REPORT |
| 13 | Fixture numbers are unique and every fixture cited anywhere exists | Pass | 59 fixtures; 0 duplicates; 0 dangling references |
| 14 | Every flag and ledger field used by SPEC or VAL exists in ARCH §6, including the new `lifetime_rule` and `recovered_second_source` | Pass | 10 flags and 9 fields present |
| 15 | Every section cited by number exists in the file it names, including the new VAL §8.5 | Pass | all section references resolve |
| 16 | Changes since revision 2 fall only in the sections the four corrections name; no line changed in SPEC §1, §2.3, §2.4, §3, §4.1 to §4.5, §5.3 or §5.4 | Pass | see the table of sections touched |
| 17 | Every table row has the same number of columns as its header | Pass | 9 files; 0 mismatches |
| 18 | The combined file contains each of the seven supporting files word for word | Pass | 7 of 7 |
| 19 | Folders 01 to 05 and the three earlier copies (26 December, revision 1, revision 2) were not modified; the revision 2 copy matches the published revision 2 byte for byte | Pass | 58 files, none modified; matches the published copy |

| File | Lines changed since revision 2 | Sections touched |
|---|---|---|
| REPORT | 6 | (header); 1. Verdict; Issue 2 — ORB execution timing (`E0`, `E1`) |
| SPEC | 56 | (header); 0.1 Run classes; 2.1 Event sequence; 2.2 Entry levels; 2.5 A missing bar at a fill reference `[D3]`; 4.6 Executable B specifications; 5.1 Parameters; 5.2 `CM-bar` (bars only); 6. Unresolved before any spec can be frozen |
| VAL | 58 | (header); 1. Gates; 2. Synthetic fixtures; 3. Causality tests and the event ledger; 5. Cost and execution stress; 8.1 Unit and estimators; 8.4 Trial accounting; 8.5 Sessions with no recorded return `[J3]`; 10. Promotion and prohibited shortcuts |
| ARCH | 8 | (header); 6. Event ledger |
| DEC | 48 | (header); Order of consequence; H-04 — Quote or trade data · USER DECISION; H-11 — Order lifetime when a fill-reference bar is missing (F-AX3) · NOT APPROVED; H-12 — Result of record for a verified no-trade minute · NOT APPROVED; H-13 — Sessions with no recorded return · NOT APPROVED; Not decisions — settled unless you object |
| CHECK | 5 | (header); Stage 4 — Blocked by written answers or by your decisions; Stage 5 — Real data, inside the run zone only (Phase R) |
| DATA | 4 | (header); 2. What the project needs from a source |

The addendum itself: 203 quoted lines, each found word for word in the file it is attributed to.

On check 9: the first version of that check was worded as "no passage enters zero for an unknown return". That would have been false, because the `G-notrade` convention does exactly that. The check was reworded to what is true, and the exception is disclosed in SPEC §2.5 and in H-12.

---

## 7. Unresolved user decisions

None of these is answered. A provisional planning assumption exists for each so that drafting can proceed; it is not an approval.

| # | Decision | Needed before | Status |
|---|---|---|---|
| H-01 | Data-rights route, before any download | Any real data (R0) | Open |
| H-02 | Primary source for Strategy A (QQQ, TQQQ; 2016 onward) | Any real data (R0) | Open |
| H-03 | Strategy B history | Any real data (R0) | Open |
| H-04 | Quote or trade data | Any real data (R0) | Open |
| H-05 | Broker and margin | The cost and margin grid (R4) | Open |
| H-06 | Which Strategy B signal is evaluated | Specifications and fixtures (S0) | Open |
| H-07 | Missing-minute rule for the Strategy B bands | Specifications and fixtures (S0) | Open |
| H-08 | Economic hurdle, cost range and horizon | Structure: S0. Numbers: statistics (R7) | Open |
| H-09 | Run zone | The run zone (S6, then R1) | Open |
| H-10 | Output tier, and your Claude plan | Any real data (R0) | Open |
| H-11 | Order lifetime when a fill-reference bar is missing (F-AX3) | The first `-exec` run on real data (R4) | Open. New in revision 3; not approved |
| H-12 | Result of record for a verified no-trade minute | The first `-exec` run on real data (R4) | Open. New in revision 3; not approved |
| H-13 | Sessions with no recorded return | The first `-exec` run on real data (R4) | Open. New in revision 3; not approved |

What Phase S needs from you is unchanged: H-06, H-07 and the structure of H-08.

Open items that are not your decisions:

| # | Item | What would close it |
|---|---|---|
| 1 | An official source of trading-halt records has not been identified or read | CHECK item 2.8, then R2 |
| 2 | Each vendor's convention for a minute with no trade, and evidence the feed was delivering | The vendor answer to DATA §6.2 questions 3 and 4 |
| 3 | The real fill price at entry, and the real exit price after a fill beyond the stop, cannot be seen in bars | Quote or trade data for the decision windows (H-04) |
| 4 | Every delay, including `λ_stop`, is declared and none is measured | A named feed and broker; measurement |
| 5 | Whether an archived bar equals what was knowable when the bar ended | The vendor answer on bar construction |
| 6 | Whether an ill-formed bar should be treated as missing | A rule at the R2 data audit |
| 7 | The H-08 minimum effect is declared after W1 is seen, so the promotion test on W1 is a consistency condition only | Nothing, unless you choose under H-08 to declare it earlier |

---

## 8. What was not changed

- Every paper and notebook specification.
- Direction, stop, target, sizing, the `R_plan` rule, and the pre-submission check.
- Every fill reference, every timestamp, the total-delay definition and the strict timing condition (D1).
- The exit after a fill beyond the stop (D2), word for word.
- The three gap classes and every result of record in SPEC §2.5 (D3).
- The promotion bar (D4). It gained one condition, that the evaluation is not incomplete, and no number.
- Cost parameters and scenarios, margin scenarios, windows, and the statistical methods of VAL §8.1 to §8.4.
- The gate order and the Phase S prerequisites.
- Every vendor and licence finding. DATA had two rows reworded.
- Decisions H-01 to H-10.
- The Medium and High packages, the 26 December package, revision 1 and revision 2.
