# FINAL_CORRECTION_ADDENDUM_R4.md

**Revision 4 of the final reconciliation package.** Prepared 27 December 2026.

A narrow correction pass on the three substantive points and one wording point raised by the fifth independent review. The review accepted J1, J2 and J4; they were not reopened. This was a document correction only: no code, no fixture files, no tests, no backtests, no data, no vendor contact, no purchase. The package is a research blueprint in draft. Nothing in it claims that either strategy is profitable or executable.

**Later revision.** `FINAL_CORRECTION_ADDENDUM_R5.md` (revision 5, the same day) closes the two gaps this file left open: the record for a day with a missing opening bar (now SPEC §2.7 and decision H-15, moved out of H-14) and Strategy B's previous-session close (now SPEC §4.8 and decision H-16). Where the two differ, revision 5 governs. The quoted blocks below are the text as it stood at revision 4, kept in `revision_4_2026-12-27/`.

How to read this file:
- Each correction has a tag, `K1` to `K4`. The same tag marks every changed passage inside the final files.
- A quoted block is revised text, word for word as it now stands in the named file. The blocks were cut from the files by script.
- This file adds to the three earlier addenda. Where they differ, this one governs.
- Revision 3 is kept in `revision_3_2026-12-27/`. Earlier copies are in `revision_2_2026-12-27/`, `revision_1_2026-12-27/` and `as_issued_2026-12-26/`.
- File short names: SPEC, VAL, CHECK, DEC, ARCH, DATA, REPORT, as in `FINAL_CHANGELOG.md`.
- Evidence: every determination here is INFERENCE from the package's own text and from how orders, quotes and bars work. No new external source was read.

---

## 1. Summary

| Tag | Matter raised | Was the review right? | Resolution | Files changed |
|---|---|---|---|---|
| K1 | The two imputations are not bounds, so they cannot show a conclusion is unaffected | Yes | Any session still unpriced after the recovery attempt makes the evaluation `incomplete`, for every metric. The two figures are renamed observed-range scenarios and shown as description only. The class `conclusion_unaffected` is withdrawn. No bound is proposed | VAL, DEC |
| K2 | `EQ` was called the only level that models an actual fill. It is a simulation | Yes | `EQ` and `CM-quote` are a quote-based fill model whose output is a simulated execution estimate. "Observed fill" and "actual execution" are reserved for broker execution records. The model's assumptions are listed | SPEC, VAL, ARCH, DATA, DEC, REPORT |
| K3 | A missing bar while a position is open was left to gate R2 | Yes. R2 does not keep such gaps out | New SPEC §2.6 defines the handling by gap class, for both strategies and for the scheduled exit. A data gap is never read as "no stop or target reached"; the session has no recorded return | SPEC, VAL, ARCH, DATA, DEC, CHECK, REPORT |
| K4 | "Entry and exit prices are bar-open proxies" is too broad | Yes | The general sentence now reads "bar-based modelled prices, not observed broker executions". `E1` and `E2` are still named as next-bar-open proxies | VAL, SPEC |

Three things go beyond the review's wording. Each follows from one of the four points:
- K3 is a new rule with real consequences, so it is a new pending decision, H-14. It is not approved.
- While writing K3, two neighbouring gaps were found and left unchanged: a no-trade day caused by a data gap in the opening bars is entered as zero, and Strategy B's previous-session close has no missing-bar rule. Both are stated in SPEC §2.6 and listed in section 7 below.
- K1 and K3 together have a practical effect that should be said plainly. One unrecovered data gap during an open position now makes the whole evaluation incomplete. On a long one-minute sample with one vendor, that may be the usual outcome. It is a statement about the data, not about either strategy, and it raises the value of a second licensed source.

---

## 2. K1 — unpriced sessions and the `incomplete` class

**Finding.** The review is right. Revision 3 said the two imputations were not bounds, and then used them to class an evaluation `conclusion_unaffected`. A test built on values that are not bounds cannot show that unknown outcomes leave a conclusion unchanged. It shows that the conclusion survives two scenarios.

**Resolution.** The review's preferred approach is adopted in full.
1. *Classification.* Any session still unpriced after the independent-source recovery attempt makes the evaluation `incomplete`. One is enough. There are three classes now: `complete`, `complete_recovered` and `incomplete`.
2. *Scenarios renamed.* The two figures are observed-range scenarios, `OR-low` and `OR-high`. They are shown as description and never change the class.
3. *What an incomplete evaluation still shows.* Priced-session metrics labelled "priced sessions only, n of N", the dates of the unpriced sessions, and the two scenarios. All labelled descriptive.
4. *Scope.* Completeness is assessed for the return series, so it applies to every reported metric: mean, Sharpe ratio, drawdown, hit rate, intervals, the H-08 comparison and the power statement. No metric of an incomplete cell is labelled unaffected.
5. *No bound.* An ex-ante bound would need a named broker's written margin and liquidation terms and the exchange price-limit rules. Neither is held, so none is proposed. The route is recorded as an alternative under H-13.
6. *H-13 stays pending.* Its recommended default is now the stricter rule. The revision 3 rule is listed as an alternative and marked withdrawn.

**Revised passages.**

*VAL §8.5 — in full.*

> ### 8.5 Sessions with no recorded return `[J3]` `[K1]`
>
> Pending your decision H-13. Until you decide, this is the default the documents are drafted on. It is not approved.
>
> A session has no recorded return when its outcome exists in the market but cannot be priced from the data held: flags `execution_unobservable` and `data_quality_unresolved` (SPEC §2.5, SPEC §2.6). These are called *unpriced sessions* here.
>
> **Why leaving them out is not neutral.**
> - A session is unpriced because of what happened in it: a halt, or a feed that failed. Both can be more common on disorderly days. The missing outcomes are therefore not a random sample of all outcomes (INFERENCE).
> - A mean daily return, a Sharpe ratio or a drawdown computed on the priced sessions alone can be biased, in either direction. The size of the bias cannot be estimated from the priced sessions.
> - Entering zero is not a remedy. It invents an outcome and understates dispersion. An unknown return is never replaced by zero.
>
> **Order of handling.**
> 1. *Recover.* For every `G-data` gap in a regular session of the sample, look for the bar in a second licensed source. This is done for all such gaps at R2, before any strategy run, and never by reference to a result. The second source must have its own bar-convention proof. A recovered session is priced by the ordinary rules and carries `recovered_second_source`. A gap on a date the second source does not cover cannot be recovered. A halt case (`execution_unobservable`) is not a data fault and no bar source can resolve it; quote or trade data might (H-04).
> 2. *Disclose.* Every cell shows the sessions in the window, the priced sessions, the unpriced sessions by flag with their dates, and the recovered sessions.
> 3. *Describe the missing sessions.* Their dates are listed with the opening-range size and the overnight gap, where those exist, beside the same figures for priced sessions. This is description, not a test.
> 4. *Classify.*
>
> | Class | When | What may be reported |
> |---|---|---|
> | `complete` | No unpriced session | Headline metrics |
> | `complete_recovered` | Every unpriced session was recovered in step 1 | Headline metrics, with the recovered count |
> | `incomplete` | Any session is still unpriced after step 1 | No headline metric of any kind and no headline conclusion. What is shown is listed below, in a table marked incomplete |
>
> 5. *Show, for an incomplete cell, as description only:* the metrics on priced sessions, each labelled "priced sessions only, n of N"; the dates of the unpriced sessions; and the two observed-range scenarios.
>
> **Observed-range scenarios `[K1]`.** `OR-low` gives every unpriced session the lowest daily net return among the priced sessions of the same cell. `OR-high` gives each the highest. Every reported metric is recomputed under each.
> - They are sensitivity scenarios drawn from the observed range. They are not bounds: a real missing outcome can lie outside that range.
> - They show how far the figures move under two stated assumptions, and nothing more. A conclusion that holds under both has survived two scenarios. It has not been shown to be safe from the unknown outcomes.
> - They never change the class. No cell, and no single metric, is labelled "unaffected" on their strength. The revision 3 class `conclusion_unaffected` is withdrawn.
>
> **Scope: every metric, not only the H-08 comparison `[K1]`.** Completeness is a property of the cell's return series, so it applies to everything computed from that series: mean return, Sharpe ratio, drawdown, hit rate, every interval, the H-08 comparison and the power statement. An incomplete cell has no headline value for any of them.
>
> **No bound is proposed `[K1]`.** A defensible bound on a missing session's return would need independent evidence: for example a named broker's written margin and liquidation terms (H-05) and the exchange price-limit rules, read from the source. Neither is held. None is invented here. If a bound is ever proposed, it is registered as a change to this section before any run that uses it, and approved by you.
>
> - One unpriced session is enough. No count or percentage is used as a threshold.
> - An `incomplete` cell cannot support a promotion proposal (§10). Any statistic derived from it (§8.1, §8.3) carries the same label.
> - Only pricing the missing outcome from an independent licensed source moves a cell out of `incomplete`. Shortening the window or dropping the day after results are seen does not.

*VAL §2 fixtures, §3 assertion 12, §10.*

> | # | Situation | What differs by spec |
> |---|---|---|
> | A-36 | A result series with unpriced sessions where both observed-range scenarios of §8.5 leave the sign and the H-08 comparison unchanged | Cell classed `incomplete` all the same. No headline metric of any kind; not eligible for a promotion proposal. Priced-session metrics, dates and both scenarios shown, labelled descriptive `[J3]` `[K1]` |
> | A-37 | The same series with every unpriced session recovered from the second source | Cell classed `complete_recovered`; headline metrics with the recovered count `[J3]` `[K1]` |

> 12. Every evaluation cell carries its count of unpriced sessions and a completeness class (§8.5). No unpriced session has a return of zero, and no headline metric is produced for a cell classed `incomplete` `[J3]`. A cell with any unpriced session is `incomplete`, and no metric of such a cell is labelled unaffected `[K1]`.

> - that W1 evaluation is not classed `incomplete` (§8.5) `[J3]`;
> - shown beside it: the same result under `SX-adv`, under `SG-reopen` and under `SG-nextbar`; the `E0` result and, for Strategy A, the `E2` result; the W3 result; and the number of sessions recovered from a second source (§8.5) `[K1]`. If the result falls below the minimum effect under `SX-adv` or either `SG` sensitivity, the proposal says so;
> - Treating a result that survives the observed-range scenarios as shown to be robust to the missing outcomes `[K1]`.

*DEC H-13 — in full.*

> ## H-13 — Sessions with no recorded return · NOT APPROVED
>
> | | |
> |---|---|
> | Research resolves | Such sessions are not missing at random, so leaving them out can bias the mean and the Sharpe ratio, and entering zero invents an outcome (`FINAL_VALIDATION_PROTOCOL.md` §8.5). No bound on a missing return can be justified from the evidence held, so no test can show that the missing outcomes could not change a conclusion `[K1]` |
> | Needs you | Whether any unpriced session makes an evaluation incomplete |
> | Recommended default | `FINAL_VALIDATION_PROTOCOL.md` §8.5: recover from an independent licensed source where one covers the date; never enter zero; if any session is still unpriced, class the evaluation `incomplete`, with no headline metric of any kind and no promotion proposal. Priced-session metrics, the dates and two observed-range scenarios are still shown, labelled descriptive `[K1]` |
> | Alternatives | (a) Let an evaluation keep a headline when it survives the two observed-range scenarios. This was the revision 3 text. It is withdrawn: the scenarios are not bounds, so surviving them proves nothing. (b) Leave unpriced sessions out and show the count only. That hides a possible bias behind a count. (c) An ex-ante bound on a missing return, built from a named broker's written margin terms and the exchange price-limit rules. Not available now: it needs H-05 and sources that have not been read |
> | Consequence of the default | One unrecovered session leaves the whole evaluation without a headline and unable to support promotion. Recovery depends on a second source, which the data plan has only for an overlap period (`FINAL_DATA_AND_LICENCE_DECISION.md` §2) |
> | PA-13 | `FINAL_VALIDATION_PROTOCOL.md` §8.5 as written. Not approved |
> | **Question** | **Do you accept that any unpriced session makes the evaluation incomplete, or do you want one of the alternatives?** |

---

## 3. K2 — `EQ` is a quote-based simulation

**Finding.** The review is right. `EQ` prices an order against a recorded quote. That is a much better estimate than a bar proxy. It is still a model: no order was sent and no broker reported a fill.

**Resolution.**
1. *Name.* `EQ` with `CM-quote` is a **quote-based fill model**. Its output is a **simulated execution estimate**.
2. *Reserved terms.* "Observed fill" and "actual execution" are used only for a broker's execution record. No broker is connected in this phase, so nothing in the package is one.
3. *Assumptions.* SPEC §5.3 now lists what the model assumes on quote freshness, displayed size, partial fills, market impact and order routing, and what can differ in a real execution.
4. *Limits.* The same section states what quote data can establish and what it cannot.
5. *Kept.* `EQ` stays in both strategies. The `CM-quote` rules are unchanged. The distinction between bar-based and quote-based modelling stays. H-04 is still pending.

**Revised passages.**

*SPEC §2.1, §2.2 and §4.6.*

> - `EQ` is a **quote-based simulated execution estimate**. It prices the order at the first eligible quote stamped strictly later than `order_live_ts`. That is a better estimate than a bar proxy, and it is still a simulation, not an observed fill (§5.3). It needs licensed quote data (H-04) and is not built in the first pass `[K2]`.
> - "Observed fill" and "actual execution" are reserved for a broker's execution record. No broker is connected in this phase, so nothing in this package is one `[K2]`.

> | Level | Decision bar | Fill reference | Valid when | Status and use |
> |---|---|---|---|---|
> | `EQ` | 09:34, plus quotes delivered by `decision_ts` | First eligible quote stamped strictly later than `order_live_ts`, with the four delay parts declared in advance `[D1]` | Quote data is licensed | Quote-based simulated execution estimate, not an observed fill `[K2]`. Replaces the bar levels when available |

> | Level | Decision bar | Fill reference | Valid when | Status |
> |---|---|---|---|---|
> | `EQ` | Ends at `τ`, plus quotes delivered by `decision_ts` | First eligible quote stamped strictly later than `order_live_ts` | Quote data is licensed | Quote-based simulated execution estimate, not an observed fill `[K2]` |

*SPEC §5.3 — new passage.*

> **What the quote-based model assumes `[K2]`.** `EQ` and `CM-quote` together are a **quote-based fill model**. Its output is a simulated execution estimate. It is a much better estimate than a bar proxy, because it uses the quote in force when the order could be live. It is not an observed fill. Each row below is an assumption of the model, not a finding.
>
> | Point | Assumption | What can differ in a real execution |
> |---|---|---|
> | Quote freshness | The order executes against the first national best bid or offer stamped strictly later than the stated time, by the timestamp the data contract names | The quote can change before the order arrives. A consolidated-feed timestamp is not the moment a venue or a broker saw the quote. No staleness limit is set here; one would be a declared parameter |
> | Displayed size | An order no larger than the displayed size at that quote fills in full at that price | Displayed size can be withdrawn, taken by other orders first, or understate hidden interest |
> | Partial fills | None are modelled. An order larger than the displayed size is flagged and its price is not adjusted | A real order can fill in parts, at several prices |
> | Market impact | `I`, zero at baseline size as a labelled assumption | The order's own effect on the quote |
> | Order routing | Execution at the national best quote, whatever the venue | A broker may route to a wholesaler or to one venue, with price improvement or a worse price, and with venue fees |
>
> - *What quote data can establish:* the best quoted prices and displayed sizes at a timestamp; the spread at the decision times; and a price at which a small marketable order could plausibly have executed.
> - *What it cannot establish:* that the order would have been filled at that price, how it would have been routed, any price improvement, any partial fill, or the fill a particular broker would have delivered.
> - "Observed fill" and "actual execution" are reserved for a broker's execution record. No broker is connected in this phase, so nothing in this package is one.

*VAL §3 assertion 11 and §10. ARCH §6.*

> 11. An `E1` or `E2` entry, in A or B, carries `fill_class = next_bar_open_proxy`. No output calls its price a fill, an executed price or an executable estimate. A `quote_based` row is a quote-based simulated execution estimate. No row is an observed fill: that term is reserved for a broker's execution record `[J1]` `[K2]`.
> - Calling an `EQ` or `CM-quote` result an observed fill or an actual execution. It is a quote-based simulated estimate `[K2]`.

> | Field | Meaning |
> |---|---|
> | `fill_class` | `idealised` (with sub-label); `next_bar_open_proxy` for the bar levels `E1` and `E2`, a reference price that is never reported as a fill (replaces `causal_bar_approx`) `[J1]`; `quote_based`, a quote-based simulated execution estimate (SPEC §5.3), not an observed fill `[K2]`; or `conditional_bar_scenario` for an exit priced by `SX-next` or `SX-adv`, or by a priced closing-order row of SPEC §2.5 `[D2]` `[D3]` |

> No value of `fill_class` denotes an observed fill. That term is reserved for a broker's execution record, and no broker is connected in this phase `[K2]`.

*DATA §2. DEC H-04 and rank row. REPORT issue 2.*

> | Need | For | Minimum |
> |---|---|---|
> | Quotes or trades around decision times | The quote-based fill model (`EQ`, `CM-quote`): a simulated execution estimate, better than a bar proxy and not an observed fill (SPEC §5.3). Every bar-based entry price is a proxy (SPEC §2.1) `[J1]` `[K2]` | Optional (H-04) |

> | | |
> |---|---|
> | Alternatives | Licensed historical quotes for the decision windows: allows the quote-based fill model (`EQ`, `CM-quote`), a simulated execution estimate that is better than a bar proxy and is still not an observed fill `[K2]`; costs money and usually carries a deletion duty |

> | Rank | Decision | Why it ranks here |
> |---|---|---|
> | 8 | H-04 Quote data | Decides whether any result can rest on a quote-based execution estimate instead of a bar proxy `[K2]` |

> | | |
> |---|---|
> | Final determination | `E0` is idealised: the 09:35 open can print before an order based on the 09:34 close exists. It is reported as an idealised reference and never as the promotion result. `E1` is causally admissible and is a next-bar-open proxy: not a latency model and not an estimate of a market order's fill `[J1]`. With bars only, no result is called executable; the pair (`E0`, `E1`) is published with that limitation. Sub-minute modelling needs time-stamped quotes and trades with feed timestamps and a declared delay (`EQ`). `EQ` is a quote-based simulated execution estimate, not an observed fill `[K2]`. Sizing uses the 09:34 close or a decision-time quote and nothing from the fill bar. Planned risk and realised risk are separate fields |

---

## 4. K3 — a missing bar while a position is open

**Finding.** The review is right, and the answer to its question is no. Gate R2 passes when no gap in the sample is unexplained. A gap with a known cause, such as a confirmed vendor outage, passes R2 and the minute is still missing. R2 guarantees a recorded cause, not a complete series. Revision 3 left these gaps to R2 and to the rule for a bar that opens beyond the stop, which would have carried a position silently across a data gap.

**Resolution.** New SPEC §2.6. It uses the three gap classes of §2.5.
1. *Principle.* The engine never infers that a stop or a target was not reached because a bar is missing.
2. *Strategy A.* Verified halt: nothing could execute, so the position is carried and the first bar after the resumption is tested by the ordinary rules. Verified no-trade minute: the bar model's tests read trade prints and had nothing to trigger on, so the position is carried, as a stated convention. Data gap: the position's state is unknown, no return is recorded, and later bars are not used to guess.
3. *Strategy B.* B has no resting stop, so a gap matters through what a decision reads. A decision price lost to a verified halt or no-trade minute is replaced by the close of the latest existing bar, which is the last traded price. Under a data gap at a decision bar, or in any earlier bar that feeds VWAP, the decision cannot be evaluated and no return is recorded. Reversals and closing orders still follow §2.5 at their fill reference.
4. *Scheduled exit, both strategies.* Halt at the close: no return recorded. No-trade minute: the last traded price, flagged. Data gap: no exit price is assumed and no return is recorded.
5. *Consequence.* A session left with no recorded return is unpriced, and under K1 the evaluation is incomplete. Recovery from a second licensed source is attempted first, now for every data gap in a regular session and not only those at a fill reference.
6. *Ledger.* A new field `gap_context` records where the missing bar fell. Four new flags mark carried positions and carried prices.
7. *Decision.* The rule is pending under a new decision, H-14. It is not needed for Phase S.

Limits, stated plainly:
- Carrying a position through a verified no-trade minute is a convention of the bar model. A real stop triggered by quotes, or by a trade the bar excludes, could have been triggered.
- The halt treatment depends on an official halt record that has not yet been identified or read (SPEC §6 item 9).
- For Strategy B, one data gap early in a session leaves VWAP unknown for the rest of that session. The rule is strict by construction.

**Revised passages.**

*SPEC §2.6 — new, in full.*

> ### 2.6 A missing bar while a position is open, or at a decision `[K3]`
>
> Pending your decision H-14. Not approved. FILL-IN F-AX4 for Strategy A and F-BX1 for Strategy B. It applies to every `-exec` file. Paper and notebook files are unchanged.
>
> **Does gate R2 keep such gaps out?** No. R2 passes when no gap in the sample is unexplained. An explained gap is still a gap: a confirmed vendor outage passes R2 and the minute is still missing. R2 guarantees a recorded cause, not a complete series. The handling is therefore defined here.
>
> **Principle.** A missing bar hides whatever happened in that minute. The engine never infers that a stop or a target was not reached because the bar is missing. What it may conclude depends on the gap class of §2.5, which comes from evidence outside the bars. A missing minute is `G-halt` only if the halt record covers the whole minute. A part the record does not cover needs `G-notrade` evidence, or the minute is `G-data`.
>
> **Strategy A: a missing bar between the fill bar and the exit.**
>
> | Class | What the engine may conclude | Treatment | Flag |
> |---|---|---|---|
> | `G-halt` | Nothing traded in the instrument during the halt, so neither the stop nor the target could execute | The position is carried. The first bar after the resumption is tested by the ordinary rules, including the rule for a bar that opens beyond the stop | `carried_through_halt` |
> | `G-notrade` | No qualifying trade printed, so the bar model's stop and target tests, which read trade prints (§2.3), had nothing to trigger on. A real stop triggered by quotes, or by a trade the bar excludes, could still have been triggered. That is not modelled | The position is carried. This is a convention of the bar model, not a finding about a real order | `carried_through_notrade` |
> | `G-data` | Nothing. The market traded and the prices are missing. The stop or the target may have been reached | From that minute the position's state is unknown. No return is recorded for the session. Later bars are not used to guess the outcome, even when they lie inside both levels | `data_quality_unresolved` |
>
> - A gap after the position has already been closed has no effect.
>
> **Strategy B: a missing bar inside a session.** B has no resting stop; stops are checked only at decisions (§4.1). A missing bar therefore matters through what a decision reads. Both `-exec` readings use VWAP: `.code` for entry, `.text` for the stop.
>
> | What is missing | `G-halt` or `G-notrade` | `G-data` |
> |---|---|---|
> | The decision bar, which ends at `τ` | No trade has printed since the latest existing bar, so its close is the last traded price at `τ`. It is used as `p[τ]`, flagged `decision_price_carried`, provided every missing minute between it and `τ` has one of these two classes. The decision is then taken by the ordinary rules, stop check included, and its orders follow §2.5 | `p[τ]` is unknown. The decision cannot be evaluated, so the position's state from `τ` is unknown. No return is recorded for the session; `data_quality_unresolved` |
> | Any other bar before the last decision, which is an input to VWAP | The minute had no volume. VWAP is exact without it | VWAP is unknown from that minute, so no later decision can be evaluated. No return is recorded for the session; `data_quality_unresolved` |
> | A bar after the last decision's fill, other than the last regular bar | No effect. Nothing is tested between decisions | No effect on the model, for the same reason. Recorded in the data-quality log |
>
> - A reversal at a decision is one closing order and one opening order. Both follow §2.5 at their fill reference. Nothing here changes that.
>
> **The scheduled exit, A and B.** The final exit is priced at the close of the last regular bar. If that bar is missing:
>
> | Class | Treatment | Flag |
> |---|---|---|
> | `G-halt` in force at the close | The position cannot be closed in the session, and these are intraday models with no overnight rule. No return is recorded | `execution_unobservable` |
> | `G-notrade` | The close of the latest existing bar, which is the last traded price. A bar-based scenario, not a fill (`fill_class = conditional_bar_scenario`) | `scheduled_exit_carried` |
> | `G-data` | No exit price is assumed. No return is recorded | `data_quality_unresolved` |
>
> **What happens to an affected session.**
> - Recovery from a second licensed source is attempted first, for every `G-data` gap in a regular session of the sample, before any strategy run (VAL §8.5).
> - A session left with no recorded return is unpriced, and the evaluation that contains it is `incomplete` (VAL §8.5).
> - Every ledger row affected carries `gap_class` and `gap_context` (ARCH §6).
> - Carried positions and carried prices are counted and listed in every result table.
>
> **Not changed, and noted.** F-A1 and F-B1 send no order when an opening-range bar or the 09:30 bar is missing, and the day counts as a no-trade day at zero. Where the cause is `G-data`, a system holding the real data would have traded, so that zero has the same weakness as the one in the `G-notrade` row of §2.5. It lies outside this correction and is raised for you under H-14. Strategy B's previous-session close `PC` has no missing-bar rule at all; it needs one before the B specifications are frozen (§6 item 14).

*SPEC §2.5 — scope, data quality, and the note on the zero convention. SPEC §6.*

> **Scope.** This subsection covers fill references. A missing bar while a position is open, at a decision or at the scheduled exit is handled by §2.6 `[K3]`.
> **Data quality.** VAL gate R2 already requires that no gap in the sample is unexplained. A `G-data` gap whose cause is later confirmed as a vendor outage satisfies R2 but stays unpriced: the market traded and the prices are missing. Only bars from a second licensed source can price it. Recovery from that source is attempted for every `G-data` gap in a regular session of the sample `[K3]`, before any strategy run and without regard to any result; a recovered session carries `recovered_second_source` (VAL §8.5) `[J3]`.
> The zero in the `G-notrade` row is a convention of the modelled order, which found no proxy price inside its lifetime. It is not an observation that a real order went unfilled. Here this register enters a return for a session whose real outcome is unknown, which is why it is a pending decision (H-12). A second such case is noted in §2.6 `[K3]`. The decision is recorded with "no return recorded" among the alternatives `[J4]`.

> Which gate each item blocks `[C4]`: items 2 and 3 block the spec drafts and fixtures (gate S0). Item 10 is closed. Items 9 and 11 are needed at gate R2 and do not block Phase S, because fixtures supply their own gap classes and halt records. Item 12 is needed before R4 and does not block Phase S, because each of its three choices is a declared parameter `[J4]`. Item 13 likewise `[K3]`. The rest block a Phase R gate or the freeze, not Phase S `[D3]`.

> | # | Item | Needs |
> |---|---|---|
> | 13 | A missing bar while a position is open, at a decision or at the scheduled exit (F-AX4, F-BX1) `[K3]` | Your decision H-14. Not approved |
> | 14 | A missing previous-session close `PC` in Strategy B has no rule `[K3]` | A fill-in drafted with the B specifications, before gate S0 closes. Noted in §2.6; not written in this pass |

*VAL §1 — gate note and gate R2. VAL §2 fixtures.*

> - **H-11, H-12, H-13 and H-14 are not needed for any Phase S gate** `[J4]` `[K3]`. Each is a declared parameter, and the fixtures state the expected output under each setting. They are needed before R4, the first `-exec` run on real data. None is approved.

> | # | Gate | Artefact | Pass condition |
> |---|---|---|---|
> | R2 | Data contract and quality audit | Manifest, audit report, bar-convention proof per vendor, halt records and the gap-class table of SPEC §2.5 `[D3]`, and a recovery attempt from a second licensed source for every `G-data` gap in a regular session `[J3]` `[K3]` | No unexplained gaps in the sample; every gap in a regular session has a class. Passing this gate does not mean the series is complete: an explained gap is still missing (SPEC §2.6) `[K3]` |

> | # | Situation | What differs by spec |
> |---|---|---|
> | A-38 | A position is open and a later bar is missing, by class | `G-halt`: carried, `carried_through_halt`; the first bar after the resumption is tested by the ordinary rules. `G-notrade`: carried, `carried_through_notrade`. `G-data`, or no class supplied: no return recorded, `data_quality_unresolved`, even where the bars on both sides lie inside the stop and the target `[K3]` |
> | A-39 | A `G-data` gap after the position has closed; and a `G-data` gap in an open position that the second source covers | First: no effect. Second: priced by the ordinary rules, `recovered_second_source` `[K3]` |
> | A-40 | The last regular bar is missing, by class | `G-halt` at the close: no return recorded, `execution_unobservable`. `G-notrade`: exit at the close of the latest existing bar, `scheduled_exit_carried`. `G-data`: no return recorded `[K3]` |
> | B-22 | The decision bar is missing, by class | `G-halt` or `G-notrade`: `p[τ]` is the close of the latest existing bar, `decision_price_carried`; the decision is taken, stop check included. `G-data`: no return recorded, `data_quality_unresolved` `[K3]` |
> | B-23 | A bar that is not a decision bar is missing before the last decision, by class | `G-halt` or `G-notrade`: VWAP computed without it; no other effect. `G-data`: no return recorded for the session `[K3]` |
> | B-24 | The last regular bar is missing; and a `G-data` gap after the last decision's fill that is not the last regular bar | First: as A-40. Second: no effect on the result; logged `[K3]` |

*VAL §3 — assertion 13 and a new test. VAL §5 grid.*

> 13. No stop, target or decision is evaluated across a `G-data` gap. A session with such a gap while a position is open (A), or at or before a decision that reads the affected input (B), has no recorded return unless the bar was recovered. Every affected row carries `gap_class` and `gap_context` `[K3]`.
> - **Gap in an open position `[K3]`.** Remove a bar while a position is open and supply each gap class in turn, then none. With `G-data` or no class, the session has no recorded return whatever the neighbouring bars show.

> | Dimension | Levels |
> |---|---|
> | Missing bar in an open position, at a decision or at the scheduled exit | Classes and treatment as SPEC §2.6 `[K3]` |

*ARCH §6. DATA §2. CHECK.*

> | Field | Meaning |
> |---|---|
> | `gap_class` | For a missing bar that a rule depends on: `G-halt`, `G-notrade` or `G-data`, with a reference to the evidence `[D3]` `[K3]` |
> | `gap_context` | Where the missing bar fell: `fill_reference`, `open_position`, `decision_bar`, `vwap_input` or `scheduled_exit` (SPEC §2.5, SPEC §2.6) `[K3]` |
> | `flags` | `ambiguous_bar`, `filled_through_stop`, `skipped_through_stop`, `no_order_zero_risk`, `no_order_halt`, `execution_unobservable`, `entry_expired_no_print`, `data_quality_unresolved`, `exit_after_halt`, `exit_ref_delayed`, `carried_through_halt`, `carried_through_notrade`, `decision_price_carried`, `scheduled_exit_carried`, `recovered_second_source`, `scheduled_exit_approx`, `short_restriction`, `cap_bound` `[C1]` `[C2]` `[C3]` `[D3]` `[J3]` `[K3]` |

> | Need | For | Minimum |
> |---|---|---|
> | Trading-halt records | Classing a missing bar at a fill reference or while a position is open (SPEC §2.5, SPEC §2.6) `[K3]` | An official source giving start and resumption times. Not yet identified or read `[D3]` |
> | A second, independently sourced vendor on an overlap | Reconciliation; and the only way to price a `G-data` gap, at a fill reference or while a position is open (VAL §8.5) `[J3]` `[K3]` | At least the most recent two years. A gap on a date outside the overlap cannot be recovered |

> | # | Item | Gate | Blocked by |
> |---|---|---|---|
> | 4.9 | Answer H-11, H-12, H-13 and H-14: order lifetime, the no-trade minute, sessions with no recorded return, a missing bar in an open position. Until then each is a declared parameter and none is approved `[J4]` `[K3]` | — | You |
> | 5.2 | Ingest; data contract; bar-convention proof; halt records and gap classes (SPEC §2.5); quality audit; a recovery attempt from the second source for every `G-data` gap in a regular session `[D3]` `[J3]` `[K3]` | R2 | 5.1, 2.8 |

*DEC H-14 — new, in full. DEC title line, rank row, when-needed row, settled item. REPORT.*

> ## H-14 — A missing bar while a position is open (F-AX4, F-BX1) · NOT APPROVED
>
> | | |
> |---|---|
> | Research resolves | Gate R2 requires gaps to be explained, not absent, so a missing minute can fall inside a holding period and can conceal a stop or a target (`FINAL_STRATEGY_SPEC_REGISTER.md` §2.6). Research cannot reconstruct what happened in a minute with no data `[K3]` |
> | Needs you | Whether the §2.6 treatment is the rule: carry the position through a verified halt or a verified no-trade minute, and record no return across a data gap |
> | Recommended default | §2.6 as written. For Strategy B, the close of the latest existing bar stands in for a decision price lost to a verified halt or no-trade minute |
> | Alternatives | Stricter: record no return for any session with a missing bar while a position is open, whatever the class. Simpler, and discards sessions where the evidence shows nothing traded. Looser: carry the position across a data gap and test the next bar. That infers no stop or target was reached, which is the inference this rule exists to prevent; not recommended |
> | Also for you | F-A1 and F-B1 record a no-trade day at zero when an opening-range bar or the 09:30 bar is missing. Where the cause is a data gap, that zero stands for an unknown outcome. Not changed in this pass. Say if those days should be unpriced instead |
> | Consequence of the default | Together with H-13, one unrecovered data gap during an open position makes the whole evaluation incomplete. On a long one-minute sample that may be the usual result until a second source is licensed. That is a statement about the data, not about the strategy |
> | PA-14 | §2.6 as written. Not approved |
> | **Question** | **Do you accept the §2.6 treatment of a missing bar while a position is open? And should F-A1 and F-B1 days caused by a data gap be unpriced rather than zero?** |

> **Final reconciliation — the fourteen decisions that are yours.** Prepared 26 December 2026. Ten were issued then; H-11 to H-13 were added in revision 3 `[J4]` and H-14 in revision 4 `[K3]`.

> | Rank | Decision | Why it ranks here |
> |---|---|---|
> | 14 | H-14 Missing bar in an open position | Ranks with H-13 in consequence: together they decide how often an evaluation is incomplete. Numbered last because it was added last `[K3]` |

> | Needed before | Decisions |
> |---|---|
> | The first `-exec` run on real data (gate R4) | H-11, H-12, H-13, H-14. In Phase S each is a declared parameter and the fixtures cover every setting `[J4]` `[K3]` |

> - A missing bar at a fill reference is classed as a verified halt, a verified no-trade minute, or a data gap. A data gap is never priced at the next observed bar `[D3]`. Three choices inside that rule are **not** settled and are not on this list: they are H-11, H-12 and H-13 `[J4]`. The handling of a missing bar while a position is open is H-14, also not settled `[K3]`.

> | File | Contents |
> |---|---|
> | `FINAL_USER_DECISIONS.md` | H-01 to H-14 with defaults and exact questions `[J4]` `[K3]` |
> | `FINAL_CORRECTION_ADDENDUM_R4.md` | Revision 4, 27 December 2026: four narrow corrections, a consistency check, and what still awaits your approval |

---

## 5. K4 — the general disclaimer

**Finding.** The review is right. The sentence called every entry and exit price a bar-open proxy. Stop exits are modelled at the stop level, target exits at the target level, and scheduled exits at a bar's close.

**Resolution.** The sentence attached to every bar-only result is reworded. SPEC §5.2 lists the four kinds of bar-based price. `E1` and `E2` are still named specifically as next-bar-open proxies, in the sentence itself and everywhere J1 placed that wording.

**Revised passages.**

*VAL §5. SPEC §5.2.*

> - With bars only, every result carries this sentence: prices are bar-based modelled prices, not observed broker executions; `E1` and `E2` entries are next-bar-open proxies; no result is an executable estimate `[J1]` `[K4]`.

> The prices `CM-bar` produces are bar-based modelled prices of four kinds: a proxy at a bar's open (`E1` and `E2` entries, the `SG` prices), an order's own level (`S` or `T`), a bar's close (the scheduled exit), and a conditional scenario (`SX-next`, `SX-adv`). None is an observed broker execution `[K4]`.

---

## 6. Cross-document consistency check

Run by script over the report and the seven supporting files after the last edit.

| # | Check | Result | Detail |
|---|---|---|---|
| 1 | Any session still unpriced after the recovery attempt makes the evaluation `incomplete`, for every reported metric. The two figures are observed-range scenarios, shown as description, and never change the class. No bound is proposed | Pass | 16 statements in 3 files agree |
| 2 | The class `conclusion_unaffected` and the words "imputation" and "extreme-case" are gone from the live documents. No cell or metric is described as unaffected by missing outcomes | Pass | 0 live uses; the one mention of the class is the sentence withdrawing it |
| 3 | `EQ` and `CM-quote` are described everywhere as a quote-based fill model giving a simulated execution estimate. No passage says they model or observe an actual fill | Pass | 11 statements in 6 files agree; 0 uses of the earlier wording |
| 4 | "Observed fill" and "actual execution" are used only to reserve them for broker execution records or to deny that a modelled price is one. The quote model's five assumptions and what quote data can and cannot establish are stated. `EQ` is kept, the `CM-quote` rules are unchanged, and H-04 is still pending | Pass | 7 statements agree; 0 other uses of the reserved terms |
| 5 | SPEC §2.6 defines a missing bar while a position is open, at a decision and at the scheduled exit, for Strategy A and Strategy B, by gap class. It states that gate R2 does not keep such gaps out. Under a data gap no stop, target or decision is inferred and no return is recorded | Pass | 12 statements agree |
| 6 | The §2.6 rule is carried consistently into the fixtures, assertions and grid (VAL), the ledger fields and flags (ARCH), the data needs (DATA), the checklist and the list of unresolved items | Pass | 12 statements in 5 files agree |
| 7 | The general disclaimer reads "bar-based modelled prices, not observed broker executions". `E1` and `E2` are still named specifically as next-bar-open proxies wherever they are described | Pass | 10 statements in 3 files agree |
| 8 | Accepted text is word for word as in revision 3: the D1 timing condition, the D2 exit passage, the D3 results of record, the D4 promotion bar, the J1 proxy definition, the J2 lifetimes, decisions H-01 to H-03 and H-05 to H-12, and VAL §8.1 to §8.4 | Pass | 10 passages identical or present |
| 9 | No unpriced session is given a zero return anywhere, and VAL §8.5 and §10 contain no numeric threshold. The two zeros entered for an uncertain outcome are disclosed conventions: the `G-notrade` expiry (pending under H-12) and a no-trade day caused by a data gap in the opening bars (raised under H-14) | Pass | 0 exceptions; both conventions disclosed in SPEC and DEC; 0 numeric thresholds |
| 10 | H-13 is still pending, and the new §2.6 rule is a numbered pending decision (H-14). H-11 to H-14 are each marked not approved, with a provisional assumption and a question, and are cited the same way in SPEC, VAL, CHECK, REPORT and the README. No line describes any of them as approved, accepted or settled | Pass | 15 statements agree; 0 lines call them approved |
| 11 | The accepted Phase S prerequisites (S0: H-06, H-07, H-08 structure; H-09 before S6; H-05 not in Phase S) are as in revision 3. H-11 to H-14 are needed only before R4 | Pass | identical in VAL, CHECK, DEC, REPORT; the SPEC §6 sentence gained only its note on items 13 and 14 |
| 12 | Fixture numbers are unique and every fixture cited anywhere exists | Pass | 65 fixtures; 0 duplicates; 0 dangling references |
| 13 | Every flag and ledger field used by SPEC or VAL exists in ARCH §6, including the new `gap_context` and the four new flags | Pass | 14 flags and 10 fields present; 0 undeclared |
| 14 | Every section cited by number exists in the file it names, including the new SPEC §2.6 | Pass | all section references resolve |
| 15 | Changes since revision 3 fall only in the sections the four corrections name. No line changed in SPEC §1, §2.3, §2.4, §3, §4.1 to §4.5, §4.7, §5.1 or §5.4, or in VAL §4, §6, §7, §8.1 to §8.4 or §9 | Pass | see the table of sections touched |
| 16 | Every table row has the same number of columns as its header | Pass | 9 files; 0 mismatches |
| 17 | The combined file contains each of the seven supporting files word for word | Pass | 7 of 7 |
| 18 | Folders 01 to 05 and the four earlier copies (26 December, revisions 1, 2 and 3) were not modified. The revision 3 copy matches the published revision 3 byte for byte | Pass | 70 files, none modified; matches the published copy |

| File | Lines changed since revision 3 | Sections touched |
|---|---|---|
| REPORT | 5 | (header); 1. Verdict; Issue 2 — ORB execution timing (`E0`, `E1`) |
| SPEC | 72 | (header); 2.1 Event sequence; 2.2 Entry levels; 2.5 A missing bar at a fill reference `[D3]`; 2.6 A missing bar while a position is open, or at a decision `[K3]`; 4.6 Executable B specifications; 5.2 `CM-bar` (bars only); 5.3 `CM-quote` (needs licensed quote data); 6. Unresolved before any spec can be frozen |
| VAL | 45 | (header); 1. Gates; 2. Synthetic fixtures; 3. Causality tests and the event ledger; 5. Cost and execution stress; 8.5 Sessions with no recorded return `[J3]` `[K1]`; 10. Promotion and prohibited shortcuts |
| ARCH | 8 | (header); 6. Event ledger |
| DEC | 27 | (header); Order of consequence; H-04 — Quote or trade data · USER DECISION; H-13 — Sessions with no recorded return · NOT APPROVED; H-14 — A missing bar while a position is open (F-AX4, F-BX1) · NOT APPROVED; Not decisions — settled unless you object |
| CHECK | 4 | (header); Stage 4 — Blocked by written answers or by your decisions; Stage 5 — Real data, inside the run zone only (Phase R) |
| DATA | 5 | (header); 2. What the project needs from a source |

The addendum itself: 175 quoted lines, each found word for word in the file it is attributed to.

One slip was found by the first run of this check and corrected before the run shown here: a reference to SPEC §2.6 that did not name its file, in VAL, DATA and ARCH.

---

## 7. Awaiting your approval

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
| H-11 | Order lifetime when a fill-reference bar is missing (F-AX3) | The first `-exec` run on real data (R4) | Open. Not approved |
| H-12 | Result of record for a verified no-trade minute | The first `-exec` run on real data (R4) | Open. Not approved |
| H-13 | Sessions with no recorded return | The first `-exec` run on real data (R4) | Open. Not approved; default made stricter in revision 4 |
| H-14 | A missing bar while a position is open (F-AX4, F-BX1) | The first `-exec` run on real data (R4) | Open. New in revision 4; not approved |

What Phase S needs from you is unchanged: H-06, H-07 and the structure of H-08.

Changed or added in this revision:
- **H-13.** The recommended default is now stricter: any unpriced session makes the evaluation incomplete.
- **H-14.** New. Whether SPEC §2.6 is the rule for a missing bar while a position is open.
- **Inside H-14.** Whether a no-trade day caused by a data gap in the opening bars (F-A1, F-B1) should be unpriced instead of zero. Not changed in this pass.

Open items that are not your decisions:

| # | Item | What would close it |
|---|---|---|
| 1 | An official source of trading-halt records has not been identified or read | CHECK item 2.8, then R2 |
| 2 | Each vendor's convention for a minute with no trade, and evidence the feed was delivering | The vendor answer to DATA §6.2 questions 3 and 4 |
| 3 | No execution has been observed. Bar prices are modelled; a quote-based estimate would also be a simulation | Quote data improves the estimate (H-04). Only broker execution records are observed fills, and no broker is connected |
| 4 | Every delay, including `λ_stop`, is declared and none is measured | A named feed and broker; measurement |
| 5 | Whether an archived bar equals what was knowable when the bar ended | The vendor answer on bar construction |
| 6 | Whether an ill-formed bar should be treated as missing | A rule at the R2 data audit |
| 7 | The H-08 minimum effect is declared after W1 is seen, so the promotion test on W1 is a consistency condition only | Nothing, unless you choose under H-08 to declare it earlier |
| 8 | Strategy B's previous-session close has no missing-bar rule (SPEC §6 item 14) | A fill-in drafted with the B specifications, before gate S0 closes |
| 9 | The data plan has a second source for an overlap period only, so most data gaps cannot be recovered | Your data decisions H-02 and H-03 |
| 10 | No defensible bound on a missing session's return exists | A named broker's written margin terms (H-05) and the exchange price-limit rules, read from source |

---

## 8. What was not changed

- Every paper and notebook specification.
- Direction, stop, target, sizing, the `R_plan` rule and the pre-submission check.
- Every fill reference, every timestamp, the total-delay definition and the strict timing condition (D1).
- The exit after a fill beyond the stop (D2), word for word.
- The gap classes and every result of record in SPEC §2.5 (D3).
- The promotion bar (D4). No number was added.
- The definition of `E1` and `E2` as next-bar-open proxies (J1), word for word. Only the sentences about `EQ` changed.
- The order-lifetime rule and the two sensitivity lifetimes (J2), word for word.
- Decisions H-01 to H-03 and H-05 to H-12, word for word. H-04 had one row reworded and is still pending.
- The `CM-quote` pricing rules, the cost parameters and scenarios, the margin scenarios, the windows, and the statistical methods of VAL §8.1 to §8.4.
- The gate order and the Phase S prerequisites.
- Every vendor and licence finding. DATA had three rows reworded.
- The Medium and High packages, the 26 December package, and revisions 1, 2 and 3.
