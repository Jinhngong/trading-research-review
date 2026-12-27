# FINAL_STRATEGY_SPEC_REGISTER.md

**Final reconciliation — complete register of strategy specifications.** Prepared 26 December 2026.
Specification text only. No code was written and nothing was run. No reading was chosen because of how it performs.

This file supersedes `STRATEGY_SPEC_AUDIT.md` (Medium) and `HIGH_STRATEGY_SPEC_CORRECTIONS.md` (High) as the working draft. Those files are unchanged. These are drafts for review, not frozen specifications: each becomes its own versioned, hashed file only after the user decisions in `FINAL_USER_DECISIONS.md` are answered.

**Revision 1, 27 December 2026.** Corrected by `FINAL_CORRECTION_ADDENDUM.md`. Changed passages carry a tag from `[C1]` to `[C5]`. The text as issued on 26 December is kept in `as_issued_2026-12-26/`.

**Revision 2, 27 December 2026.** Corrected by `FINAL_CORRECTION_ADDENDUM_R2.md`; tags `[D1]` to `[D4]`. Revision 1 is kept in `revision_1_2026-12-27/`.

**Revision 3, 27 December 2026.** Corrected by `FINAL_CORRECTION_ADDENDUM_R3.md`; tags `[J1]` to `[J4]`. Revision 2 is kept in `revision_2_2026-12-27/`.

**Revision 4, 27 December 2026.** Corrected by `FINAL_CORRECTION_ADDENDUM_R4.md`; tags `[K1]` to `[K4]`. Revision 3 is kept in `revision_3_2026-12-27/`.

**Revision 5, 27 December 2026.** Corrected by `FINAL_CORRECTION_ADDENDUM_R5.md`; tags `[P1]` and `[P2]`. Revision 4 is kept in `revision_4_2026-12-27/`.

**Revision 6, 27 December 2026.** Corrected by `FINAL_CORRECTION_ADDENDUM_R6.md`; tags `[Q1]` to `[Q5]`. Revision 5 is kept in `revision_5_2026-12-27/`.

Evidence labels: **DIRECT** (I read the page, code or rule myself), **AGENT** (a research helper read it and returned pinpoints), **AUTHOR** (authors' claim), **INFERENCE** (my reasoning), **FILL-IN** (a rule the source does not state, which the spec must state anyway).

---

## 0. Conventions

| Term | Meaning |
|---|---|
| Time | US Eastern. A one-minute bar is named by its start: bar `09:30` covers 09:30:00.000 to 09:30:59.999 and is complete at 09:31:00 |
| `O, H, L, C, V` | That bar's open, high, low, close and volume. Prices are as-traded (unadjusted) |
| Session | A regular NYSE trading day from an exchange calendar. `T_close` is 16:00 or the early-close time. The last regular bar starts at `T_close − 1 min`. Bars a vendor reports outside the calendar session are excluded before anything is computed |
| `A` | Account equity at the previous session's close |
| `d` | Trade side: `+1` long, `−1` short |
| tick | $0.01 |
| Opening range | Always built from the five one-minute bars 09:30 to 09:34 by clock time. Both author notebooks build it from one-minute bars (DIRECT); the paper's own bar source is not stated |

### 0.1 Run classes

Every run carries exactly one class. All classes count in the trial ledger; only `execution_evaluation` can support a promotion decision.

| Class | Purpose |
|---|---|
| `source_reconciliation` | Reproduce what a source actually coded, including its quirks |
| `baseline_replication` | Reproduce a paper's stated rules on its stated sample |
| `execution_evaluation` | The frozen rule under causally admissible timing and declared costs. With bars only its entry prices are proxies, not fills (§2.1) `[J1]` |
| `sensitivity` | A pre-declared, non-selective variation of one of the above |
| `new_hypothesis` | A different rule set; needs its own registration |

No spec is preferred because it gives a higher Sharpe or a closer match.

### 0.2 Register

| Spec ID | Class | Instrument | Rules from | Fill class |
|---|---|---|---|---|
| `A1-paper.touch` | baseline_replication | QQQ | ORB paper; target filled on a touch | idealised |
| `A1-paper.through` | baseline_replication | QQQ | ORB paper; target filled only if traded through | idealised |
| `A2-paper.touch`, `A2-paper.through` | baseline_replication | TQQQ | Same, on TQQQ's own bars, 4× cap as published | idealised |
| `A-nb2025` | source_reconciliation | TQQQ | Authors' March 2025 notebook, as coded | idealised |
| `A-nb2026` | source_reconciliation | TQQQ | Authors' April 2026 notebook, as coded | idealised |
| `A1-exec` | execution_evaluation | QQQ | §2 | see §2.2 |
| `A2-exec` | execution_evaluation | TQQQ | §2, written out separately | see §2.2 |
| `B0-paper` | baseline_replication | SPY | SPY paper Table 1 rules | idealised |
| `B1-paper` | baseline_replication | SPY | SPY paper text: band-only entry | idealised |
| `B1-code` | source_reconciliation | SPY | Public code: band-and-VWAP entry | idealised |
| `B2-paper` | baseline_replication | SPY | `B1-paper` signal plus the p.15 sizing formula | idealised |
| `B2-code-py` | source_reconciliation | SPY | Python notebook exactly | idealised |
| `B2-code-matlab` | source_reconciliation | SPY | MATLAB code exactly | idealised |
| `B1-exec.text`, `B1-exec.code` | execution_evaluation | SPY | §4.6 | see §4.6 |
| `B2-exec.text`, `B2-exec.code` | execution_evaluation | SPY | §4.6 | see §4.6 |

Scope defaults that you may overrule:
- `B0` is replication-only. It exists to reconcile the paper's Table 1; the paper itself replaces it with B1.
- Outside every baseline, each needing registration as `new_hypothesis`: ATR stops, any futures version, the overnight-gap trade in the authors' third SPY implementation, continuous (unsampled) stops, any minimum-stop-distance filter, limit-protected entries, and the "slightly modified version" the SPY authors say they trade.

---

## 1. Strategy A — paper specifications

**Source.** ORB paper, version dated 22 September 2025, 18 PDF pages (the High file said 23; that was an error). Sample 1 January 2016 to 17 February 2023. Rules on p.5; results pp.6–13. DIRECT.

### 1.1 `A1-paper` (both target variants)

```
Opening range   O1 = O[09:30]    C1 = C[09:34]
                H1 = max H[09:30..09:34]    L1 = min L[09:30..09:34]
Direction       d = sign(C1 − O1)            d = 0 → no trade            (p.5)
Entry           P = O[09:35]                                             (p.5)
Stop            S = L1 if d = +1 ;  S = H1 if d = −1                     (p.5)
Risk            $R = d · (P − S)
Target          T = P + 10 · d · $R                                      (p.5)
Size            N = floor( min( 0.01·A / $R , 4·A / P ) )                (p.5)
Commission      $0.0005 per share, each side                             (p.5)
Slippage        none
Equity          A_today = A + d·N·(P_exit − P) − 2·N·0.0005
Start           A = $25,000 ; the first session is traded
```

Exit, scanning bars from 09:35 (the entry bar included) to the last regular bar; first event wins:

| Event | Test | Exit price |
|---|---|---|
| Stop | long `L[b] ≤ S`; short `H[b] ≥ S` | `S`, or `O[b]` if the bar opens beyond `S` |
| Target, `.touch` | long `H[b] ≥ T`; short `L[b] ≤ T` | `T`, or `O[b]` if the bar opens beyond `T` |
| Target, `.through` | long `H[b] > T`; short `L[b] < T` | same |
| Both in one bar | — | Stop; flag `ambiguous_bar` |
| Neither | — | `C` of the last regular bar |

Fill-ins. The paper states none of these.

| # | Point | Rule used | Basis |
|---|---|---|---|
| F-A1 | Opening-range bars | Five one-minute bars by clock; if any is missing, or bar 09:35 is missing, no trade, logged. How the session is then recorded depends on why the bar is missing (§2.7) `[P2]` | Both notebooks use one-minute bars but count rows, not clock time |
| F-A2 | Short-side risk | `$R` is the absolute distance; the paper's `P − StopPrice` is negative for shorts | Evident intent |
| F-A3 | Entry at or beyond the stop (`$R ≤ 0`) | No trade, logged, counted | The paper's size formula is undefined there. The notebooks instead mirror the stop (§1.3) |
| F-A4 | Stop test | Touch | Both notebooks |
| F-A5 | Gap through the stop | Bar open | Both notebooks |
| F-A6 | Target test | **Two files, touch and through** | The notebooks disagree; not chosen by result |
| F-A7 | Gap through the target | Bar open | Both notebooks |
| F-A8 | Same bar | Stop first | Both notebooks |
| F-A9 | End-of-day price | Last regular one-minute close | Both notebooks |
| F-A10 | Early closes | Calendar close | Paper silent; it traded all 1,795 sessions |
| F-A11 | Minimum stop distance | **None** | Not in the paper or either notebook |

### 1.2 `A2-paper` (both target variants)

Identical rules, written out in full in its own file, with every price from TQQQ's own one-minute bars, including the direction. The 4× cap is kept because the paper used it. As-traded prices; splits handled through a corporate-action table (five forward splits fall in or after the sample; dates are relayed and must be confirmed from ProShares before freezing).

### 1.3 `A-nb2025` and `A-nb2026` — as coded (DIRECT)

Both are TQQQ only and neither is the paper's code.

| Point | 2025 notebook (cell 4) | 2026 notebook (cell 12) |
|---|---|---|
| Opening range | First five **rows** of the day, one-minute bars (L242, L258–262) | Same (L19, L40–41) |
| Stop distance | `abs(min low / entry − 1)` (L266–268). When the entry is beyond the range, the stop lands on the **other side of the entry** | Same (L49–51) |
| Zero distance | Shares 0 (L277) | Same (L60) |
| Target | None by default (`target_R = inf`, cell 6 L5) | 10 × stop distance for this stop type (cell 2 L28) |
| Target test | Strictly through (L294, L315) | Touch (L77, L99) |
| Early closes | Not handled; keeps 09:30–15:59 every day (L101) | Post-close bars removed with an exchange calendar (cell 9) |
| First day | Skipped (L245) | Skipped (L26) |
| Other | Stop on touch; tie to stop; gap fills at bar open; last bar's close; commission 0.0005; floor | Same |

### 1.4 Replication targets (AUTHOR)

| | QQQ | TQQQ |
|---|---|---|
| End value from $25,000 | $192,806 (p.6) | — |
| Table 2 total return | 676% (the dollar figure implies 671%) | 1,484% |
| Volatility, Sharpe, max drawdown | 29%, 1.13, 22% | 39%, 1.19, 28% |
| Trades, win rate | 1,795, 24% | — |
| Mean result | 0.13 `R_budget` | 0.18 `R_budget` |

An exact match is not expected: the original Interactive Brokers data is unavailable and the authors' own vendor runs differ widely.

### 1.5 Two R units

| Name | Definition | Use |
|---|---|---|
| `R_budget` | `(A_today − A) / (0.01 · A)` | The paper's unit (p.8). Used for comparison with 0.13 and 0.18 and for power calculations |
| `R_stop` | `( d·(P_exit − P_fill) − costs per share ) / R_real` | Per-trade diagnostic. Undefined when `R_real ≤ 0` |

They coincide only when the leverage cap does not bind. No document in this package uses a bare "R".

---

## 2. Strategy A — executable specifications

### 2.1 Event sequence

| Step | Time | What is known |
|---|---|---|
| 1 | `decision_bar_end_ts` = 09:35:00.000 | Bar 09:34 completes. `C[09:34]`, `H1`, `L1`, direction and stop are fixed |
| 2 | `data_available_ts` = step 1 + `δ_feed` | The completed bar reaches the strategy |
| 3 | `decision_ts` = step 2 + `δ_wait` | Direction, stop and size are computed, from bars 09:30 to 09:34 only. `δ_wait ≥ 0` is any time between the bar arriving and the rule being evaluated |
| 4 | `order_submit_ts` = step 3 + `δ_proc` | Order leaves |
| 5 | `order_live_ts` = step 4 + `δ_tx` | Order can take part in trading at the venue |
| 6 | `fill_ref_bar_start_ts` = step 1 + 60 s | The fill-reference bar begins. Step 5 must come strictly before this |
| 7 | `fill_ts` ≥ step 6 | The proxy price: the first eligible print at or after step 6. At `E1` and `E2` this is a reference price, not an execution `[J1]` |

The open of bar 09:35 is the first eligible trade at or after 09:35:00.000. That print can occur before step 5. **An order that depends on the 09:34 close cannot be assumed to take part in it.**

**Total delay `[C1]` `[D1]`.** `Δ = order_live_ts − decision_bar_end_ts`. That is the definition: everything between the end of the decision bar and the order being live, whatever causes it. The four parts in the table are a breakdown of it, `Δ = δ_feed + δ_wait + δ_proc + δ_tx`, each zero or more. Revision 1 left out `δ_wait`. `Δ` is strictly positive for any real system. No part has been measured, and no feed or broker is named.

**Timing condition `[D1]`.** `order_live_ts < fill_ref_bar_start_ts`, strictly. With the definition above this is the same as `0 < Δ < 60 s`. It applies to `E1` and `E2` in Strategy A and to `E1` in Strategy B, each counted from its own decision bar.
- A manifest whose declared delays do not satisfy the condition is refused for that entry level.
- In a bar-only run the four parts are declared in the manifest, not measured. Any declaration that satisfies the condition gives the same proxy prices.
- `E0` is exempt because it is idealised: it sets `Δ = 0`, so its order is not live before its fill reference.

**What the bar levels are `[J1]`.** `E1` and `E2` in Strategy A, and `E1` in Strategy B, are **next-bar-open proxies**. Each prices the order at the opening print of the fill-reference bar. None is an estimate of the fill a market order would actually receive.
- A market order that is live at `order_live_ts`, in a market that is trading, executes at about that moment, against the quote. Under the timing condition that moment falls inside the intervening minute, before the fill-reference bar begins. Bars neither time-stamp that execution nor show its price.
- The timing condition makes the proxy *causally admissible*: its price prints after the decision and after the order could be live, so using it involves no look-ahead. It does not make the proxy a fill.
- The proxy differs from the real fill by the price move between `order_live_ts` and the fill-reference open, and by the difference between a quote and a trade print. Neither has been measured. The sign is unknown and no bound is claimed.
- `s_in` is a stress added to the proxy price. It is not an estimate of that difference (§5.1).
- `EQ` is a **quote-based simulated execution estimate**. It prices the order at the first eligible quote stamped strictly later than `order_live_ts`. That is a better estimate than a bar proxy, and it is still a simulation, not an observed fill (§5.3). It needs licensed quote data (H-04) and is not built in the first pass `[K2]`.
- "Observed fill" and "actual execution" are reserved for a broker's execution record. No broker is connected in this phase, so nothing in this package is one `[K2]`.
- In the ledger these rows carry `fill_class = next_bar_open_proxy`, and `fill_ts` is the time of the proxy price.
- Wherever this register says "fill" at a bar level, it means the modelled entry or exit at the proxy price, not an observed execution.

**Admissibility rule for bar-based fills `[C1]`.** Used by every `-exec` file, A and B.
1. *Decision bar.* The decision bar is the last bar a decision may read. A bar is readable only once it has ended and been delivered: `bar end + δ_feed ≤ decision_ts`.
2. *Fill reference.* The fill reference is the open of the bar that starts 60 seconds after the decision bar ends, at `fill_ref_bar_start_ts`. Under the timing condition the order is live strictly before that bar begins, so its open prints after the order is live `[D1]`. That makes the open admissible as a proxy price. It does not make it the order's fill `[J1]`.
3. *Nothing in between.* No field of the bar between the decision bar and the fill-reference bar, and no field of the fill-reference bar itself, is an input to the direction, the stop, the size, or whether the order is sent.
4. *If more is needed.* A rule that needs a later bar takes that bar as its decision bar, and its fill reference moves later by the same amount.

The 26 December text broke rule 3: it filled `E1` at the 09:36 open while checking the 09:35 close, which is complete only at 09:36:00.

### 2.2 Entry levels

| Level | Decision bar | Fill reference | Valid when | Status and use |
|---|---|---|---|---|
| `E0` | 09:34 | `O[09:35]` | `Δ = 0`, which no system achieves | **Idealised.** Zero latency, next print. Not causally admissible from bar data. An idealised reference, not a bound: the real fill need not lie between `E0` and `E1`. Always reported; never the promotion result `[J1]` |
| `E1` | 09:34 | `O[09:36]` | `0 < Δ < 60 s` | **Next-bar-open proxy, not a fill** `[J1]`. Causally admissible **because it reads nothing from bar 09:35**. Not a model of any real latency and not an estimate of a market order's fill. The bar-only result of record `[C1]` |
| `E2` | 09:35 | `O[09:37]` | `0 < Δ < 60 s`, with `Δ` counted from 09:36:00, so the order is live strictly before 09:37:00 | Next-bar-open proxy, like `E1` `[J1]`. Causally admissible. Direction, stop and size are the same as `E1`; the only extra input is `C[09:35]`, used by the pre-submission check in §2.3. Class `sensitivity`: reported apart from the `E1` headline, never in place of it, and counted in the trial ledger. Accepted in review on 27 December `[C1]` `[D1]` |
| `EQ` | 09:34, plus quotes delivered by `decision_ts` | First eligible quote stamped strictly later than `order_live_ts`, with the four delay parts declared in advance `[D1]` | Quote data is licensed | Quote-based simulated execution estimate, not an observed fill `[K2]`. Replaces the bar levels when available |

`E1` remains causally admissible `[C1]`. Its limits:
- The 60-second bound belongs to the model; it is not a measurement. A feed that delivers the 09:34 bar more than 60 seconds late cannot run `E1`, and a 15-minute-delayed feed cannot run any of these levels live.
- A market order that is live inside bar 09:35 executes inside bar 09:35, at a price bars cannot show. `E1` does not estimate that price. It substitutes the 09:36 open, a later reference price. The difference is not covered by `s_in` and is not bounded `[J1]`.
- `E1` assumes the archived 09:34 bar is what could be known at 09:35:00. Late or corrected prints that a vendor later folds into its bars cannot be separated out from bar data (§6, item 7).

With bar data only, no result is called "executable" and no entry price is called a fill. The evaluation result is the pair (`E0` idealised reference, `E1` next-bar-open proxy), and both are published with that limitation stated `[J1]`.

The suffix `-exec` and the words "executable specification" name the rule sets written with causal timing and declared costs. They do not describe the bar-only entry prices, which are proxies `[J1]`.

To model sub-minute execution one needs: time-stamped trades and national best bid and offer quotes for the first minutes after 09:35, with exchange and consolidated-feed timestamps; the feed's delay; and a declared processing and transmission delay.

### 2.3 Sizing and order rules (`A1-exec`; `A2-exec` repeats them on TQQQ)

```
Reference price   P_ref  = C[09:34]            (bars)   or quote midpoint at decision_ts
Planned risk      R_plan = d · (P_ref − S)
No-order rule     R_plan ≤ 0  →  no order is sent ; logged no_order_zero_risk
Size              N = floor( min( 0.01·A / R_plan , cap_d · A / P_ref ) )     computed only when R_plan > 0
```

- `cap_d` comes from the margin scenario (§3) and differs for long and short.
- Size uses nothing from the fill-reference bar or from any bar after 09:34: not its open, high, low, close or volume. This holds at `E2` as well `[C1]`.

**Zero or negative planned risk (FILL-IN F-AX2) `[C3]`.** If `R_plan ≤ 0` no order is sent, for either reference price and either side. The session is logged `no_order_zero_risk` with `P_ref`, `S` and `d`, is counted, and carries a zero return.
- With bars this should not occur, and the 26 December text put that too strongly ("by construction"). If every bar satisfies low ≤ open and close ≤ high, a long needs `C[09:34] > O[09:30] ≥ L1` and a short needs `C[09:34] < O[09:30] ≤ H1`, so `R_plan > 0`. The 09:34 close can equal the opening-range extreme only on the side away from the stop, and that is an ordinary trade.
- The rule does not rely on that. `R_plan ≤ 0` is reachable when a delivered bar breaks the ordering (an open outside its own low–high range) and when `P_ref` is a quote midpoint. In both cases no order is sent.

**Pre-submission check (FILL-IN F-AX1) `[C1]`.** No order is sent if the decision bar's close is at or beyond the stop: `d · (C[decision bar] − S) ≤ 0`.
- `E0` and `E1`: the decision bar is 09:34, so the check is the no-order rule above and nothing more. It reads nothing from bar 09:35.
- `E2`: the decision bar is 09:35. If `C[09:35]` is at or beyond the stop, no order is sent; logged `skipped_through_stop`. If bar 09:35 is missing the check cannot be made and no order is sent, logged.
- `EQ`: the check uses the last eligible trade or quote midpoint delivered by `decision_ts`.

**Bars that must exist `[C1]` `[D3]`.** Bars 09:30 to 09:34 must all exist or no order is sent (F-A1). A missing fill-reference bar is handled by §2.5, which replaces the provisional rule of revision 1. Paper files are unchanged.

**Fill at or beyond the stop `[C2]`.** A market order cannot be un-filled, so rejecting a trade because of its own fill price would be a look-ahead. The causal treatment:
- The trade stands and is kept in the trade ledger. `R_real = d · (P_fill − S)` is recorded and is zero or negative.
- On learning of the fill, the strategy closes the position with a market order. That order is a later event than the entry. **The entry print is never used as the exit price.** How a broker handles a stop order whose trigger is already through the market differs from broker to broker and is not assumed here `[D2]`.
- **Exit delay `[D2]`.** `λ_stop = exit_live_ts − fill_ts`: the whole time from the entry fill to the closing order being live at the venue. It covers the fill report reaching the strategy, recognising that the fill is at or beyond `S`, processing, submission and transmission. It is strictly positive and has not been measured.
- Exit price under `CM-quote`: the first eligible bid (long) or ask (short) stamped strictly later than `fill_ts + λ_stop`, with `λ_stop` declared in advance.
- Exit price under `CM-bar`: bars show neither where in the fill bar the entry printed nor any price after the bar's open, so the exit price cannot be observed. Two **conditional bar-based scenarios** are computed, both fixed before the run, with `b` the fill bar. Neither is a fill and neither is an unconditional bound `[D2]`.

| Scenario | Long | Short | What it stands for | Use |
|---|---|---|---|---|
| `SX-next` | `O[b+1]` | `O[b+1]` | The exit priced at the first eligible print of the bar after the fill bar: the same one-bar convention as `E1`. If condition 1 holds the real exit happens earlier, inside bar `b`, so this is a stand-in whose error has no known sign | The result of record. Labelled `stop_exit_ref = next_bar_open_scenario` |
| `SX-adv` | `min( L[b], O[b+1] )` | `max( H[b], O[b+1] )` | The worst price bar `b` and the next open record. No better than the real exit only if conditions 1 and 2 both hold | Shown beside every result |

- **Condition 1, timing.** `fill_ts + λ_stop` is strictly earlier than the first eligible print of bar `b+1`, and a market order that is live in a trading market executes on arrival. Then the exit is complete by that print. Bars cannot confirm this, because the entry print can fall anywhere in bar `b`. It is certain only when the entry print falls within the first `60 s − λ_stop` of the bar.
- **Condition 2, price.** The exit executes at a price no worse than those recorded by bar `b` and the open of bar `b+1`. This is not certain either: a market order executes against the quote, which can lie outside the bar's traded range, and a vendor's bar may leave out some kinds of execution.
- Neither condition can be guaranteed from bar data. Every table therefore labels both figures as conditional scenarios. Revision 1 called them a "central figure" and an "adverse bound" inside a "bracket"; those words and the third, favourable, figure are withdrawn.
- `s_stop` and commission are charged on each scenario as for any stop exit (§5.2). If bar `b+1` is missing, the closing-order rows of §2.5 apply `[D3]`.
- The exit stands even if the market is back inside the stop at `O[b+1]`. The position is not re-opened.
- The trade is flagged `filled_through_stop`, counted in P&L and `R_budget`, and excluded from `R_stop` statistics. Every result table reports the number of such trades, their share of the net result, and the net result under `SX-next` and under `SX-adv`. If the two differ in sign, the summary says so.
- The reconciliation review of 26 December asked for these trades to be rejected. That version is recorded as a non-causal alternative and is not used.

**Risk fields on every trade.** `P_ref`, `R_plan`, `N`, entry level, `P_fill`, `R_real`, realised account risk at the stop `N · (R_real + s_stop) / A`, which rule set the size (risk or cap), exit type, `stop_exit_ref`, `R_budget`, `R_stop`.

**Target.** Resting limit at `T = P_fill + 10 · d · R_real` when `R_real > 0`. Filled at `T` only if a bar trades through `T` by at least one tick. A bar opening beyond `T` still fills at `T`.

**Stop.** Stop-market order at `S`, resting from the fill. Scan starts at the fill bar. When the fill itself is at or beyond `S`, the paragraph above applies instead `[C2]`.

**Same bar reaches both.** Stop first; flag `ambiguous_bar`.

**End of day.** Scheduled market exit. Reference `C` of the last regular bar, labelled `scheduled_exit_approx`. Pre-declared sensitivity: `O` of the last regular bar.

**Participation.** No volume-based sizing. Realised participation `N / V[fill bar]` is reported afterwards and never feeds back. In the account-size stress only, a cap may use the median volume of the same minute over the previous 20 sessions.

**Short side.** Sessions under a short-sale price restriction are flagged from a rule fixed before the run (default: no short entry that session; sensitivity: entry taken). Locate availability is assumed and flagged as unverified.

### 2.4 `A2-exec` differences that matter

- Cost in cents is a larger fraction of the stop distance than on QQQ; the cost grid is the primary outcome.
- The authors report a direction flip from a two-cent difference in the first bar's open between vendors (AUTHOR).
- Under any cap near 1.33×, the cap rather than the 1% rule sets the size on most days (INFERENCE), so the file reports which rule set each size.

### 2.5 A missing bar at a fill reference `[D3]`

This replaces the provisional rule of revision 1. It applies to every `-exec` file, A and B, wherever a rule prices an order at a bar's open: the entry levels, Strategy B's position changes, and the exit after a fill at or beyond the stop. Paper and notebook files are unchanged.

**What a missing bar shows.** Only that the vendor delivered no bar for that minute. It does not show why. The engine may not infer a halt, an empty minute or a fault from the gap itself. The reason has to come from evidence outside the bars, recorded in the data contract before any strategy run.

| Class | What it is | Evidence required |
|---|---|---|
| `G-halt` | A verified trading halt or pause, in the instrument or market-wide | A dated halt record from an official source, with start and resumption times |
| `G-notrade` | A verified minute with no qualifying trade while the market was open | No halt record for the minute; the vendor's written convention that such minutes are omitted; and evidence that the feed was delivering in that minute |
| `G-data` | A vendor outage, or any gap not shown to be one of the above | None. Every gap starts in this class |

**Order lifetime (FILL-IN F-AX3). Pending your decision H-11 `[J4]`.**
- An *opening* order is any Strategy A entry and any Strategy B order that opens a position. It is live from `order_live_ts`. In the bar model it can be priced only at an eligible print inside the fill-reference minute. If none exists by `entry_expiry_ts = fill_ref_bar_start_ts + 60 s`, the specification of record models no fill and treats the order as cancelled at that time. It fills no opening order after that.
- This is the lifetime of the *modelled* order. A real market order that was live in a trading market would already have executed, at a price bars do not show (§2.1) `[J1]`.
- A *closing* order is the exit after a fill at or beyond the stop and any Strategy B order that closes a position. It does not expire: the model never abandons a position.
- A Strategy B reversal is one closing order and one opening order. Each follows its own table.
- No opening order is sent while a halt the strategy knows of is in force. Closing orders are always sent.

**The two sensitivities override the expiry `[J2]`.** `SG-reopen` and `SG-nextbar` do not price the order of record differently. Each replaces F-AX3 with a longer lifetime, so each is a different order instruction: an order left working after the fill-reference minute.

| Sensitivity | `lifetime_rule` | Extended `entry_expiry_ts` | Proxy price |
|---|---|---|---|
| `SG-reopen` | `SG-reopen` | End of the first bar after the recorded resumption, same session only. If trading does not resume in the session there is no fill | Open of that bar |
| `SG-nextbar` | `SG-nextbar` | End of the next bar that exists, same session only. If no later bar exists there is no fill | Open of that bar |

- The specification of record always carries `lifetime_rule = F-AX3`. A sensitivity never changes the result of record.
- Every order row in the event ledger carries `lifetime_rule` and the `entry_expiry_ts` that rule gives (ARCH §6). Every trial-ledger row carries the same `lifetime_rule` (VAL §8.4).
- Direction, stop and size are not recomputed for the later price. A sensitivity fill at or beyond the stop is treated as in §2.3.
- Both prices are bar-open proxies, as in §2.1.
- Closing orders never expire, so they need no override.

**Opening orders.**

| Case | Order | What the engine may infer | Result of record | Sensitivity |
|---|---|---|---|---|
| `G-halt`, known at the decision | Not sent (F-AX3). The halt notice is an input like any other, with its own `data_available_ts` (recorded halt start plus the declared `δ_feed`), and counts as known only if that is at or before `decision_ts` | That trading was halted and that the strategy could have known | No trade; zero return; `no_order_halt`; counted | None |
| `G-halt`, not known at the decision: the halt begins later, or its notice arrives later | Sent | That an order was sent and no eligible print exists in its lifetime. Not whether it executed before the halt, was held, or was cancelled | No return recorded; `execution_unobservable`; reported separately | `SG-reopen`: extended lifetime; fill at the open of the first bar after the recorded resumption, same session only `[J2]` |
| `G-notrade` | Sent; live through the fill-reference minute; cancelled at expiry | That no qualifying trade printed. Not that a real market order would have gone unfilled: it would execute against the quote, at a price bars do not show | No modelled fill; zero return; `entry_expired_no_print`; counted; reported separately. Pending your decision H-12 `[J4]` | `SG-nextbar`: extended lifetime; fill at the open of the next bar that exists `[J2]` |
| `G-data` | Sent | Nothing about the market | No return recorded; `data_quality_unresolved`; reported separately. The next observed bar's open is not treated as the first executable price | None |

The zero in the `G-notrade` row is a convention of the modelled order, which found no proxy price inside its lifetime. It is not an observation that a real order went unfilled. Here this register enters a return for a session whose real outcome is unknown, which is why it is a pending decision (H-12). A second such case, found in revision 4, was a no-trade day caused by a data gap in an opening bar. §2.7 removes it `[P2]`. The decision is recorded with "no return recorded" among the alternatives `[J4]`.

**Closing orders.** The position exists, so it must be closed in the model.

| Case | Result of record | Flag |
|---|---|---|
| `G-halt` | The open of the first bar after the recorded resumption. If the halt was in force before the closing order was live, no earlier execution was possible. Otherwise the order may have executed before the halt, at a price bars do not show | `exit_after_halt` |
| `G-notrade` | The open of the next bar that exists. No qualifying trade printed earlier | `exit_ref_delayed` |
| `G-data` | No exit price is assumed. No return is recorded for the session; it is reported separately with the entry details | `data_quality_unresolved` |

- The two priced rows are bar-based scenarios, not fills, and carry `fill_class = conditional_bar_scenario`. For the exit after a fill at or beyond the stop, that bar's open takes the place of `O[b+1]` in `SX-next` and `SX-adv` (§2.3).
- If no later bar exists in the session, the case is treated as `G-data`.

**Reporting.**
- Every result table shows the number of sessions under each flag, the result under each sensitivity, and a note if the sign of the net result, or whether it meets the H-08 minimum effect, changes under a sensitivity.
- A session with no return recorded is never entered as zero. Leaving it out is not neutral either: the outcomes are not missing at random, and a mean or Sharpe ratio computed without them can be biased. The handling, and the rule for classing an evaluation as incomplete, are in VAL §8.5 `[J3]`. Pending your decision H-13 `[J4]`.
- `SG-reopen` and `SG-nextbar` are class `sensitivity`, are counted in the trial ledger, and are recorded there with their own `lifetime_rule` `[J2]`.

**Data quality.** VAL gate R2 already requires that no gap in the sample is unexplained. A `G-data` gap whose cause is later confirmed as a vendor outage satisfies R2 but stays unpriced: the market traded and the prices are missing. Only bars from a second licensed source can price it. Recovery from that source is attempted for every `G-data` gap in a regular session of the sample `[K3]`, before any strategy run and without regard to any result; a recovered session carries `recovered_second_source` (VAL §8.5) `[J3]`.

**Scope.** This subsection covers fill references. A missing bar while a position is open, at a decision or at the scheduled exit is handled by §2.6 `[K3]`.

### 2.6 A missing bar while a position is open, or at a decision `[K3]`

Pending your decision H-14. Not approved. FILL-IN F-AX4 for Strategy A and F-BX1 for Strategy B. It applies to every `-exec` file. Paper and notebook files are unchanged.

**Does gate R2 keep such gaps out?** No. R2 passes when no gap in the sample is unexplained. An explained gap is still a gap: a confirmed vendor outage passes R2 and the minute is still missing. R2 guarantees a recorded cause, not a complete series. The handling is therefore defined here.

**Principle.** A missing bar hides whatever happened in that minute. The engine never infers that a stop or a target was not reached because the bar is missing. What it may conclude depends on the gap class of §2.5, which comes from evidence outside the bars. A missing minute is `G-halt` only if the halt record covers the whole minute. A part the record does not cover needs `G-notrade` evidence, or the minute is `G-data`.

**Strategy A: a missing bar between the fill bar and the exit.**

| Class | What the engine may conclude | Treatment | Flag |
|---|---|---|---|
| `G-halt` | Nothing traded in the instrument during the halt, so neither the stop nor the target could execute | The position is carried. The first bar after the resumption is tested by the ordinary rules, including the rule for a bar that opens beyond the stop | `carried_through_halt` |
| `G-notrade` | No qualifying trade printed, so the bar model's stop and target tests, which read trade prints (§2.3), had nothing to trigger on. A real stop triggered by quotes, or by a trade the bar excludes, could still have been triggered. That is not modelled | The position is carried. This is a convention of the bar model, not a finding about a real order | `carried_through_notrade` |
| `G-data` | Nothing. The market traded and the prices are missing. The stop or the target may have been reached | From that minute the position's state is unknown. No return is recorded for the session. Later bars are not used to guess the outcome, even when they lie inside both levels | `data_quality_unresolved` |

- A gap after the position has already been closed has no effect.

**Strategy B: a missing bar inside a session.** B has no resting stop; stops are checked only at decisions (§4.1). A missing bar therefore matters through what a decision reads. Both `-exec` readings use VWAP: `.code` for entry, `.text` for the stop.

| What is missing | `G-halt` or `G-notrade` | `G-data` |
|---|---|---|
| The decision bar, which ends at `τ` | No trade has printed since the latest existing bar, so its close is the last traded price at `τ`. It is used as `p[τ]`, flagged `decision_price_carried`, provided every missing minute between it and `τ` has one of these two classes. The decision is then taken by the ordinary rules, stop check included, and its orders follow §2.5 | `p[τ]` is unknown. The decision cannot be evaluated, so the position's state from `τ` is unknown. No return is recorded for the session; `data_quality_unresolved` |
| Any other bar before the last decision, which is an input to VWAP | The minute had no volume. VWAP is exact without it | VWAP is unknown from that minute, so no later decision can be evaluated. No return is recorded for the session; `data_quality_unresolved` |
| A bar after the last decision's fill, other than the last regular bar | No effect. Nothing is tested between decisions | No effect on the model, for the same reason. Recorded in the data-quality log |

- A reversal at a decision is one closing order and one opening order. Both follow §2.5 at their fill reference. Nothing here changes that.

**The scheduled exit, A and B.** The final exit is priced at the close of the last regular bar. If that bar is missing:

| Class | Treatment | Flag |
|---|---|---|
| `G-halt` in force at the close | The position cannot be closed in the session, and these are intraday models with no overnight rule. No return is recorded | `execution_unobservable` |
| `G-notrade` | The close of the latest existing bar, which is the last traded price. A bar-based scenario, not a fill (`fill_class = conditional_bar_scenario`) | `scheduled_exit_carried` |
| `G-data` | No exit price is assumed. No return is recorded | `data_quality_unresolved` |

**What happens to an affected session.**
- Recovery from a second licensed source is attempted first, for every `G-data` gap in a regular session of the sample, before any strategy run (VAL §8.5).
- A session left with no recorded return is unpriced, and the evaluation that contains it is `incomplete` (VAL §8.5).
- Every ledger row affected carries `gap_class` and `gap_context` (ARCH §6).
- Carried positions and carried prices are counted and listed in every result table.

**Opening bars and the previous close.** A missing opening-range bar and a missing 09:30 bar are handled by §2.7. Strategy B's previous-session close is handled by §4.8 `[P1]` `[P2]`.

### 2.7 A missing opening bar `[P2]`

Pending your decision H-15. Not approved. FILL-IN F-AX5 for Strategy A and F-BX2 for Strategy B. It applies to every paper and `-exec` file of both strategies.

The trading rule does not change. F-A1 and F-B1 still send no order when an opening bar is missing. What changes is how that session is recorded.

**Principle.** A day with no trade is recorded as a zero return only when a system holding complete data would also not have traded. That is true of a rule outcome, such as `d = 0`, and of a verified market fact. It is not true of a hole in the data file: the market may have traded, and a system with the missing bar would have formed its signal and may have placed an order. That outcome is unknown, and an unknown outcome is not entered as zero.

**Which bars are opening inputs.**

| Strategy and file | Bars |
|---|---|
| A, paper files | 09:30 to 09:34 (the opening range) and 09:35 (the entry bar) |
| A, `-exec` files | 09:30 to 09:34 (the opening range; 09:34 is also the decision bar). For `E2`, also 09:35, its decision bar. A missing fill-reference bar follows §2.5 |
| B, paper and `-exec` files | 09:30, which gives `Oday` |

Strategy B's previous-session close is the subject of §4.8.

**How the session is recorded.** Parameter `opening_gap_record`, default `by_cause`.

| Class of the missing bar (§2.5) | What is known | Record | Flag |
|---|---|---|---|
| `G-halt` | No trade printed in that minute. A system with complete data would have had no bar either, and F-A1 or F-B1 would have sent no order | No trade; zero return; counted and listed | `no_trade_opening_verified` |
| `G-notrade` | The same | The same | `no_trade_opening_verified` |
| `G-data`, or no class supplied | Nothing. The market may have traded | No order is modelled. No return is recorded. The session is unpriced | `data_quality_unresolved` |

- If several opening bars are missing, each needs its own class. One `G-data` bar makes the session `G-data`.
- Recovery from a second licensed source is attempted first, before any strategy run (VAL §8.5). A recovered bar is used only from an unadjusted series with its own bar-convention proof. The session is then priced by the ordinary rules and carries `recovered_second_source`, also when the other range bars come from the primary source.
- Every affected row carries `gap_class` and `gap_context = opening_input` (ARCH §6).
- Every result table lists the verified no-trade days separately from days with no trade by rule, with their dates.
- Under the alternative setting `unpriced_any`, every row of the table records no return.
- The setting is written in the specification file, so the spec hash in the trial ledger covers it.
- The revision 4 behaviour, zero whatever the cause, is withdrawn. It is not a setting.

**Code files.** They exist to reproduce the notebooks, which use the next rows (A) or the first available bar's open (B) when an opening bar is absent (§1.3, §4.4). That behaviour is kept. A code-file session that touched a missing opening bar is listed with its gap class beside the replication result. For the Strategy B code files, §4.10 says how such a session counts `[Q3]`.

**Effect on completeness.** A session left unpriced here counts like any other unpriced session. One of them, unrecovered, makes the evaluation `incomplete` (VAL §8.5).

**Windows built from earlier sessions `[Q1]` `[Q2]`.** Two Strategy B inputs are built from several earlier sessions: the 14-session window, now §4.5, and the daily-volatility window of `B2`, now §4.9. Both apply the principle above. A verified market fact in a window is handled by rule. A data gap in a window leaves the session unpriced, with the one exception of §4.9: a `B2` session in which no position is opened. Revision 5 left this open as item 16 of §6.

---

## 3. Margin scenarios

A named parameter of every `-exec` file. None of these is a statement of what any broker will allow.

| Scenario | Long cap | Short cap | What it is |
|---|---|---|---|
| `M-paper` | 4.00 | 4.00 | The papers' assumption. Paper files only |
| `M-1x` | 1.00 | 1.00 | No leverage. Shorting still needs a margin account |
| `M-maint-ref` QQQ, SPY | 4.00 | 3.33 | **Maintenance-only reference ratio**: equity ÷ FINRA minimum maintenance rate (25% long, 30% short) |
| `M-maint-ref` TQQQ | 1.33 | 1.11 | Same, with 75% long and 90% short for a 3× fund |
| `M-broker-written` | from the broker | from the broker | Unset until a broker, legal entity and account type are named and its schedule is in writing |

What `M-maint-ref` is (rule text DIRECT; arithmetic INFERENCE): the largest single position that creates no intraday margin deficit under FINRA Rule 4210(d)(2) at the minimum maintenance rates, in an all-cash account with no other positions and no house add-on. Above it, the member firm must determine a deficit and require it to be met; closing the position the same day does not cancel it. It is **not** buying power, **not** a guaranteed limit, and a firm may set a lower one, block earlier, or still be on the pre-June-2026 regime.

Further limits on these ratios:
- The short figures assume the 30% rate exceeds the $5-per-share floor, which holds above about $16.67 a share. Whether that floor is scaled for leveraged funds was not found in any text read.
- The 75% and 90% rates for a 3× fund come from a FINRA interpretation, not the rule text.
- A position still open at the close is separately subject to initial margin (Regulation T: 50% long, 150% short). These strategies close every position the same day.

Detail and sources are in `FINAL_RECONCILIATION_REPORT.md`, issue 1.

Provisional planning assumption, not an approval: executable results are shown under `M-1x` and `M-maint-ref` side by side. Nothing is labelled broker-feasible without `M-broker-written`.

---

## 4. Strategy B — specifications

**Source.** SPY paper, version dated 22 September 2025, 43 PDF pages. Sample May 2007 to April 2024, IQFeed data (p.6). Formulas on pp.6, 7, 10, 13, 15 (rendered pages viewed, DIRECT). Public code: Python notebook (read cell by cell), MATLAB (page text), a third Python version (page text). The Python and MATLAB listings printed on the authors' pages were read again on 27 December 2026 for §4.9 and §4.10 (AGENT) `[Q3]`.

### 4.1 Shared definitions

```
Day open        Oday[t] = O[t, 09:30]
Move            move[t, m] = | C[t, m] / Oday[t] − 1 |                          (p.6)
Average move    σ[t, m] = (1/14) · Σ_{i=1..14} move[t−i, m]                     (p.6)
Bands           UB[t, m] = max( Oday[t], PC[t] ) · (1 + σ[t, m])                (p.7)
                LB[t, m] = min( Oday[t], PC[t] ) · (1 − σ[t, m])
VWAP            VWAP[t, m] = Σ_{j≤m} TP[j]·V[j] / Σ_{j≤m} V[j] ,  TP = (H+L+C)/3
Decisions       τ ∈ {10:00, 10:30, … , 15:30}
Decision price  p[τ] = C of the bar that ends at τ  (the bar named τ − 1 min)
Final exit      C of the last regular bar
```

- `PC[t]` is the previous session's last regular one-minute close. Paper: raw. Code: less the cash dividend on the ex-dividend date. Which bar that is, and what happens when it is missing or invalid, is in §4.8 `[P1]`.
- Which 14 sessions enter `σ[t, m]`, and what happens when one of them lacks a value, is in §4.5 `[Q1]`.
- VWAP uses regular-hours bars only (p.13 footnote 2); the typical-price form is from the code (FILL-IN F-B8 for paper files).
- Comparisons are strict: a close exactly on a band or on VWAP gives no signal (FILL-IN F-B3; the code uses strict comparisons).
- Twelve decisions a day. The paper says trading happens at HH:00 and HH:30 and that the first position is at 10:00 (pp.9, 21).
- Stops are checked only at decisions (p.9; all code). The p.13 wording "as soon as" is not implemented anywhere.

### 4.2 Position rules

**`B0-paper`** — state `pos`, starts flat each day (p.9):
```
p[τ] > UB → pos = +1 ;  p[τ] < LB → pos = −1 ;  otherwise unchanged
```
A long reverses directly to short when price is below the lower band. No return to flat before the close.

**`B1-code`** — no state (Python cell 9 L55–57, L73–87; MATLAB the same):
```
p[τ] > UB and p[τ] > VWAP → +1 ;  p[τ] < LB and p[τ] < VWAP → −1 ;  otherwise 0
```

**`B1-paper`** — band-only entry with the p.13 trailing stop:
```
Long stop  = max( UB, VWAP )      Short stop = min( LB, VWAP )
At each decision, in this order:
  1. If long and p[τ] < long stop → close.   If short and p[τ] > short stop → close.
  2. If flat and no position was closed at this decision in that direction:
       p[τ] > UB → open long ;  p[τ] < LB → open short.
```
The order of steps and the no-same-decision re-entry are FILL-IN F-B4. The paper does not say what happens when price is above the band but below VWAP; under this fill-in the position alternates between long and flat every half hour while that persists. The count of such decisions is reported. `B1-code` never enters in that state.

### 4.3 Sizing

| Spec | Shares | Source |
|---|---|---|
| `B0-paper`, `B1-paper` | `floor( A / Oday )` | p.10, floor brackets visible on the rendered page |
| `B1-code` | `round( A / Oday )` | Python cell 9 L70 |
| `B2-paper` | `floor( A · min(4, 0.02 / σd) / Oday )`, `σd` = sample standard deviation (divisor 13) of the 14 daily returns ending at `t−1` | p.15 |
| `B2-code-matlab` | `round(…)`, 15 returns ending at `t−1`, divisor 14 | MATLAB |
| `B2-code-py` | `round(…)`, 14 returns ending at `t−2`, divisor 13 | Python cell 7 L48–49 |

Daily return, paper and `-exec` files: the daily close over the previous daily close, unadjusted. Code files: the close of the last bar present that day over the same on the previous day present in the file. Each window, the closes it needs and what happens when one is missing are in §4.9 and §4.10 `[Q2]` `[Q3]`.

### 4.4 Paper against code, point by point

| Point | Paper files | Code files |
|---|---|---|
| Window length | Strict 14 | 14, but 13 on the first tradable day (Python cell 7 L59–60) |
| Missing minute in the window | By cause, §4.5 (FILL-IN F-B2) `[Q1]` | The next older row for that minute is used, whatever the cause, with no record (same lines; MATLAB the same). The session's inputs are audited under §4.10 `[Q3]` |
| Undefined daily volatility | Undefined by rule: no trade (FILL-IN F-B5). Unknown because of a data gap: no recorded return if a position would be opened, §4.9 `[Q2]` | 4× (Python cell 9 L64–65; MATLAB through `min`). With finite prices in every kept row, this branch is reached only on the 15th and 16th days of a file. An absent bar or day never triggers it; a value that is not finite in a kept row can (§4.10) `[Q3]` |
| Missing 09:30 bar | No trading that session (FILL-IN F-B1). Recorded by cause, §2.7 `[P2]` | First available bar's open is used (cell 7 L41) |
| Previous close missing or invalid | §4.8 (FILL-IN F-B9) `[P1]` | The close of the last bar present on the previous day present in the file. There is no calendar and no test for 15:59, so an earlier bar or an earlier day is used with no record. Kept as coded; the session's inputs are audited under §4.10 `[Q3]` |
| Commission | $0.0035 a share, per order (p.10) | Same, with a $0.35 minimum per order |
| Slippage | $0.001 a share, per order (p.10) | None |
| A reversal | Two orders (FILL-IN F-B6) | Two |
| Fill | `p[τ]`, the decision bar's own close | Same |
| Early closes | Calendar close; last decision is the last half-hour at least one bar before it (FILL-IN F-B7) | None; any bars a vendor reports after the close are used |

Fill-ins used by the Strategy B paper and executable files, in one place:

| # | Point | Rule used |
|---|---|---|
| F-B1 | 09:30 bar missing | No trading that session. Recorded by cause, §2.7 `[P2]` |
| F-B2 | Value missing from the 14-session window | By cause; declared parameter `window_rule`, §4.5 `[Q1]` |
| F-B3 | Price exactly on a band or on VWAP | No signal |
| F-B4 | Order of operations in `B1-paper` | Exit check first; no same-direction re-entry at that decision |
| F-B5 | Daily volatility undefined by rule | No trade. Volatility that is unknown because of a data gap is a different case, §4.9 `[Q2]` |
| F-B6 | Reversal | Two orders, two commissions |
| F-B7 | Early close | Calendar close; last decision at least one bar before it |
| F-B8 | VWAP price | Typical price (high + low + close) ÷ 3, as in the code |
| F-B9 | Previous-session close missing, invalid, or after an early close | §4.8 `[P1]` |
| F-B10 | A close missing from the daily-volatility window of `B2` | By cause; the same `window_rule`, §4.9 `[Q2]` |
| F-BX3 | A code file's literal result when one of its inputs is unknown | Kept as coded; the session counts as unpriced, §4.10 `[Q3]` |

### 4.5 The 14-session window when a value is missing `[Q1]`

Pending your decision H-07. Not approved. FILL-IN F-B2. With §4.9 and §4.10 it closes item 16 of §6. It applies to every paper and `-exec` B file. Code files follow §4.10.

The paper says "previous 14 days" and nothing more (p.6). Revision 5 defined `W-substitute` as the 14 most recent sessions that contain the minute. A session with a data gap at that minute does not contain it either, so that wording passed over the gap and took an older session with no record. This section replaces it.

**What the window reads.** `σ[t, m]` averages 14 observations `move[s, m] = | C[s, m] / Oday[s] − 1 |` (§4.1). Each needs two bars of session `s`: bar 09:30, which gives `Oday[s]`, and bar `m`. Paper and `-exec` files read `σ` only at the twelve decision bars, 09:59 to 15:29. Only those bars and bar 09:30 matter here.

**Status of one observation.** Each pair `(s, m)` gets one status. It comes from the exchange calendar, the bars held after recovery, and the gap classes of §2.5. The rows are tested in this order and the first that applies decides.

| # | Test | Status | Kind |
|---|---|---|---|
| 1 | Minute `m` is at or after `T_close` of session `s` | `absent_calendar` | Market fact |
| 2 | Bar 09:30 of `s` is missing with class `G-halt` or `G-notrade` | `absent_halt` or `absent_notrade` | Market fact |
| 3 | Bar `m` of `s` is missing with class `G-halt` or `G-notrade` | `absent_halt` or `absent_notrade` | Market fact |
| 4 | Bar 09:30 of `s` is missing with class `G-data` or no class, or its open is invalid | `unknown` | Unknown |
| 5 | Bar `m` of `s` is missing with class `G-data` or no class, or its close is invalid | `unknown` | Unknown |
| 6 | Both bars exist with valid prices | `valid`, or `recovered` if either bar came from the second source | Value |

- A verified absence in either bar is tested first. No system could then form the observation, whatever the other bar holds.
- *Invalid* has the meaning of §4.8. No outlier test is applied.
- A day that the exchange calendar does not list as a session takes no slot and has no status. That covers weekends, holidays and any closure the exchange announced, scheduled or not.
- A missing minute is never given a carried price in the window. §2.6 and §4.8 carry the last traded price inside one session, where a decision or a close has to be formed. Here the public code, given complete data, has no row for a missing minute `m` and takes an older session (§4.10). For bar `m` the default follows the code. For bar 09:30 it does not: the code takes the first bar that exists as the day's open and keeps the session (§4.4). A carried-price window is not registered.

**The start of the history.** Every run declares `history_start`, the first calendar session of the data it is given. It is written in the run manifest before the R2 audit and is not moved afterwards.
- Sessions before `history_start` are outside the history. They have no status and are not `unknown`.
- From `history_start` on, every calendar session is in the history and the table above applies to it. A session missing from the data on or after `history_start` is a gap like any other.
- A window that cannot be filled from the history, even if every gap in it were recovered, has status `insufficient_history`. The tables below say exactly when.

**The two settings.** Parameter `window_rule`. The default is `W-substitute`. `W-strict` is the pre-declared `sensitivity` for every paper and `-exec` B file, as before.

| Setting | Rule | Window status |
|---|---|---|
| `W-substitute` | Scan the calendar sessions backward from `t − 1`. A value takes the next slot. A market-fact absence is passed over and recorded. An `unknown` observation stops the scan. The scan ends when 14 slots are filled | Tested in this order. `insufficient_history` if fewer than 14 observations between `history_start` and `t − 1` are values or `unknown`. `unresolved` if the scan stopped at an `unknown` observation. `substituted` if a session was passed over. `complete` otherwise |
| `W-strict` | The 14 calendar sessions immediately before `t`, and no others. The band is defined only if all 14 are values | Tested in this order. `insufficient_history` if fewer than 14 calendar sessions lie between `history_start` and `t − 1`. `undefined_market_fact` if any of the 14 is a market-fact absence. `unresolved` if any is `unknown`. `complete` otherwise |
| `W-partial` | Average what exists, minimum 13 | Not used; listed so it cannot appear later unregistered |

- Under `W-substitute` an `unknown` observation is never passed over, and no older session is taken in its place. One that is older than the fourteenth slot is never reached and has no effect.
- Under `W-strict` a verified market-fact absence decides the outcome even when another of the 14 is `unknown`. The band would be undefined with complete data too.
- `undefined_market_fact` is a known outcome. At that decision the file is flat: an open position is closed by the ordinary closing order and no position is opened. Flag `band_undefined_market_fact`. The session is priced.
- `insufficient_history` marks warm-up. A session in which any decision has that status is a warm-up session of that file. The file sends no order in it. The session is outside the file's evaluated sample: it enters no metric and is counted neither as priced nor as unpriced. A longer history would have formed the band, so a zero there would not be a fact about the market. The count that defines the status never falls as `t` advances, so a file that has left warm-up does not return to it. §4.9 gives the history each file needs.

**An unresolved window.** `σ[t, m]` is unknown. A system holding the missing bar would have formed the band and may have traded on it. The decision that reads `σ[t, m]` cannot be evaluated, so the position's state from that decision is unknown, as in the `G-data` column of §2.6. Session `t` has no recorded return: `data_quality_unresolved`, `gap_context = band_window`. This holds whichever decision is affected, the last one included. It applies only where a decision of session `t` reads `σ[t, m]`. A session with no trading by a verified rule (§2.7, §4.8 case 5, F-B5 in §4.9), a warm-up session, and a decision bar at or after the session's own early close read no band and are not affected.

**Recovery comes first.** Recovery from the second licensed source is done at R2 for every `G-data` gap in a regular session, before any strategy run and never by reference to a result (VAL §8.5). It covers the warm-up sessions before the sample as well as the sample. The window is formed on the table as it stands after recovery. A recovered bar is used only from an unadjusted series with its own bar-convention proof. A gap that cannot be recovered leaves the observation `unknown`.

**How far one gap reaches.** One unrecovered `unknown` observation at decision bar `m` of session `s` leaves `σ[·, m]` unresolved for the 14 sessions after `s` under `W-substitute`, and for more than 14 if a market-fact absence falls among them. Under `W-strict` it is at most 14: a verified absence in the same window decides first. A data gap in bar 09:30 of `s` does this for all twelve decision bars. Each of those sessions that takes the decision is unpriced, and one of them makes the evaluation `incomplete` (VAL §8.5).

**What is recorded.** At every decision: `window_rule`, `band_window_status`, the 14 source dates with the status and source of each, and every session passed over with its status (ARCH §6). The canonical data layer stores bars as delivered plus a table of missing bars; nothing is forward-filled there.

### 4.6 Executable B specifications

Signal reading:
- `.text` takes the `B1-paper` position rule and raw previous close.
- `.code` takes the `B1-code` position rule and the dividend-adjusted previous close.
- Everything else is common to both: strict 14-session window, the missing-minute parameter, `floor`, the paper's daily-volatility window for B2, no trade when volatility is undefined by rule (§4.9) `[Q2]`, calendar session bounds.

Timing has the same problem as Strategy A. The decision uses the close of the bar ending at `τ`; the open of bar `τ` can print before an order exists.

Timing follows the admissibility rule in §2.1 `[C1]`. The decision bar is the bar that ends at `τ` (named `τ − 1 min`). Everything a decision reads is complete by then:

| Input | Complete at |
|---|---|
| `p[τ]`, and the VWAP terms up to the bar ending at `τ` | `τ` |
| `σ[t, m]`: the same minute on the 14 window sessions | The previous session's close, or earlier |
| `Oday`, `PC`, the share count | 09:31 at the latest |
| Current position | The previous decision's fill |

No B rule reads the bar that starts at `τ`, and B has no pre-submission check. Nothing needs to move, and `E1` stands for B as issued.

For B the decision bar ends at `τ`, so `decision_bar_end_ts = τ`, `fill_ref_bar_start_ts = τ + 60 s` and `Δ = order_live_ts − τ`. The timing condition of §2.1 applies unchanged: `order_live_ts` is strictly earlier than `τ + 60 s` `[D1]`.

As in §2.1, B's `E1` is a next-bar-open proxy. A market order that is live before `τ + 60 s` executes inside the bar that starts at `τ`, at a price bars do not show. The open of bar `τ + 1 min` is a later reference price, not that fill. This holds for every B position change: opening, closing and reversing `[J1]`.

| Level | Decision bar | Fill reference | Valid when | Status |
|---|---|---|---|---|
| `E0` | Ends at `τ` | `O` of bar `τ` | `Δ = 0` | Idealised next print; a reference, not a bound `[J1]` |
| `E1` | Ends at `τ` | `O` of bar `τ + 1 min` | `0 < Δ < 60 s` | Next-bar-open proxy, not a fill `[J1]`. Causally admissible; reads nothing from bar `τ` |
| `EQ` | Ends at `τ`, plus quotes delivered by `decision_ts` | First eligible quote stamped strictly later than `order_live_ts` | Quote data is licensed | Quote-based simulated execution estimate, not an observed fill `[K2]` |

- `E2` is not defined for B. A further one-minute delay would be a new `sensitivity` and is not registered here.
- A position opened at one decision is filled at `τ + 1 min` and can first be closed at the next decision's fill, 30 minutes later. No B trade enters and exits on one print. A reversal is two orders on the same side at the same reference; neither is the exit of the other's entry.
- If the fill-reference bar is missing, §2.5 applies. An order that opens a position follows the opening-order table; an order that closes one follows the closing-order table; a reversal is one of each `[D3]`.

The paper's own slippage figure was measured against the open of the minute in which scheduled test orders were sent (p.25, AUTHOR: about 1,000 orders, April 2024). That is evidence about SPY fills at the top of a minute at the authors' size; it is not independent and says nothing about QQQ or TQQQ at 09:35.

Other rules: every position change is a market order; a reversal is two orders; there are no resting stop orders; the final exit is a scheduled market exit as in §2.3; share count is fixed for the day from `A` and `Oday`, both known before the first decision; the leverage cap in B2 is `cap_d` from §3, so long and short share counts can differ.

### 4.7 Replication targets (AUTHOR; Tables 1–4)

| | B0 | B1 | B2 |
|---|---|---|---|
| Total return | 178% | 380% | 1,985% |
| Sharpe | 0.61 | 1.24 | 1.33 |
| Max drawdown | 21% | 12% | 25% |
| Trades | 5,494 | 7,668 | 7,668 |

How the paper counted a reversal is unknown; both conventions are reported. Which of `B1-paper` and `B1-code` lands nearer 7,668 trades identifies what the authors ran. It does not select the evaluation candidate.

### 4.8 The previous-session close `PC` `[P1]`

Pending your decision H-16. Not approved. FILL-IN F-B9. It closes item 14 of §6.

**Definition.** `PC_raw[t]` is the close of the last regular one-minute bar of session `t − 1`.
- Session `t − 1` is the previous session on the exchange calendar, not the previous session present in the data.
- The last regular bar starts at `T_close − 1 min` of that session (§0): bar 15:59 on a full day, bar 12:59 when the calendar close is 13:00.
- The price is as traded, from the unadjusted series.
- Paper files and `.text`: `PC = PC_raw`. Code files and `.code`: `PC = PC_raw` less the cash dividend whose ex-dividend date is `t`.
- Evidence: the paper's formula writes the close at 16:00 (p.7). The public code takes the close of the last bar kept on the previous day present in the file, which is the bar stamped 15:59 on a complete full day, and subtracts the dividend (§4.10) `[Q3]`. The official closing-auction price is a third value and is not used.

**Cases.** Parameter `pc_rule`, default `carry_verified`. The cases are tested in the order stated under the table `[Q5]`.

| # | Case | Rule | Recorded as |
|---|---|---|---|
| 1 | The last regular bar of `t − 1` exists and its close is valid | `PC_raw` is that close | `pc_status = last_bar` |
| 2 | That bar is missing. Every minute from the latest existing regular bar of `t − 1` to `T_close` has class `G-halt` or `G-notrade` | No trade printed after that bar, so its close is the last regular traded price of `t − 1`. `PC_raw` is that close | `pc_status = carried`, with the bar's time; flag `pc_carried` |
| 3 | That bar is missing, and any of those minutes has class `G-data` or no class | `PC_raw` is unknown. Nothing is put in its place. The bands of session `t` cannot be formed, and a system with the missing bar would have formed them. Session `t` has no recorded return | `pc_status = undefined`; `data_quality_unresolved`; `gap_context = previous_close` |
| 4 | The bar exists and its close is invalid | As case 3. The value is not repaired and not replaced by the bar's open, high or low | As case 3 |
| 5 | Session `t − 1` has no regular bar at all | Every regular minute of the session, from 09:30 to `T_close`, has class `G-halt` or `G-notrade`, in any mixture: no trade printed in the session, so `PC_raw` is undefined for any system. There is no trading in session `t`; zero return. Any minute with class `G-data` or no class: as case 3 `[Q5]` | `pc_status = undefined`; `no_trade_pc_undefined`, or as case 3 |
| 6 | Session `t − 1` closed early | The calendar close decides which bar is the last regular bar. A bar stamped at or after `T_close` is not a regular bar and is never used, whatever the vendor supplies. Cases 1 to 5 then apply | As the case that applies |
| 7 | A recovered bar is available from the second source (see below) | Tested before cases 3 and 4. `PC_raw` is the recovered close | `pc_status = recovered`; `recovered_second_source` |

- *Invalid* means: not a finite number greater than zero; or outside the bar's own low-to-high range; or marked invalid by the vendor's own flag. A close is not rejected for being far from its neighbours. No outlier test and no threshold is set.
- Case 5 does not ask which of the two verified classes applies. A full session of `G-halt`, a full session of `G-notrade` and any mixture of the two have the same outcome, because in each no trade printed. The evidence has to cover every regular minute: a halt record for the minutes it spans and, for every other minute, the vendor's written convention and proof that the feed was delivering (§2.5). One minute without it makes the session a data gap, and case 3 applies. The close of session `t − 2` is used in none of these cases `[Q5]`.
- Order of testing `[Q5]`. Case 6 comes first: the calendar fixes `T_close`. Recovery (case 7) is applied next, to a last bar that is missing with class `G-data` or no class, or whose close is invalid; an invalid bar counts as missing for this purpose. Then case 1. Then case 5, if the session has no regular bar. Then cases 2, 3 and 4, which need at least one regular bar.
- Evidence from the second source can contradict a class `[Q5]`. A bar in the second source for a minute that the primary source classes `G-notrade` contradicts that class: the minute is then `G-data`, and recovery applies. A second-source bar inside a minute covered by a halt record does not change the class; the halt record governs and the difference is logged at R2.
- Under the alternative setting `strict`, case 2 is not used. A missing last bar with verified evidence gives `PC_raw` undefined, no trading in session `t` and a zero return, flagged `no_trade_pc_undefined`.
- The setting is written in the specification file, so the spec hash in the trial ledger covers it.

**Never used for `PC`.**
- A close from session `t − 2` or earlier.
- A forward-filled value. The canonical data layer stores none (§4.5).
- A bar after the calendar close, a pre-market price or an after-hours price.
- The official daily close or closing-auction price as a stand-in. It is a different definition. Using it would be a separate registered reading with its own daily source, not a fallback.
- An adjusted series. `PC_raw` always comes from the unadjusted series. The dividend step is applied once, to the raw value, from the corporate-action record. If an ex-dividend date has no dividend amount in that record, `PC` is undefined for code files and `.code` only, as case 3.

**One source has the close and the other does not.**

| Situation | Rule |
|---|---|
| The primary source has the bar; the second source lacks it | The primary value is used. The difference is logged at R2 and has no effect |
| The primary source lacks the bar; the second source has it | Recovery under VAL §8.5: done for every such gap before any strategy run, never by reference to a result. The second-source bar is used only if that source is licensed, unadjusted, and has its own bar-convention proof. Otherwise case 3 |
| Both have the bar and the values differ | The primary value is used. The difference goes in the reconciliation report (R3). Values are not averaged and not chosen by result. No tolerance is set here |
| The second source supplies only an adjusted series | Not used |

**Paper and executable files use the same missing-data rule. Code files stay literal `[Q3]`.**
- Paper files, `.text` and `.code` use cases 1 to 7 as written. `.text` and `.code` take the same `PC_raw` and differ only in the dividend step.
- Code files reproduce the code: the close of the last bar kept on the previous day present in the file, with no calendar (§4.4, §4.10). Revision 5 marked the code's behaviour for an absent 15:59 bar as not verified. It is now read from the code: an earlier bar of that day is used, and if the whole day is absent the day before it is used. That is the substitution cases 3 to 5 forbid. A code file keeps it, because it exists to reproduce the code, and §4.10 decides how the session counts: when the close the code used stands in for an unknown one, the session is unpriced for every purpose except the comparison with the code's own output.

**What this means for data.**
- The exchange calendar, with early closes, decides which bar is the previous close.
- Halt records decide whether case 2 or case 5 may be used.
- Only an unadjusted second source can recover a previous close, and only on dates it covers.
- The dividend record is needed for code files and `.code`.

**Effect on completeness.** One data gap in the last regular minute of a session leaves the next session unpriced. Unrecovered, it makes the evaluation `incomplete` (VAL §8.5).

### 4.9 The daily-volatility window of `B2` `[Q2]`

Pending your decision H-07. Not approved. FILL-IN F-B10. F-B5 is kept for volatility that is undefined by rule. It applies to `B2-paper` and both `B2-exec` files. Code files follow §4.10.

**Three calculations, kept apart.**

| File | Daily returns used for session `t` | Closes needed | Divisor | Evidence |
|---|---|---|---|---|
| `B2-paper`, `B2-exec.text`, `B2-exec.code` | 14: `ret[t−1]` to `ret[t−14]` | 15: sessions `t−1` to `t−15` | 13 | p.15, DIRECT |
| `B2-code-matlab` | 15: the 15 days before `t` in the file | 16: the 16 days before `t` in the file | 14 | `std(spy_return(d-15:d-1))` under `d > 15`, 1-based, both ends included. AGENT, read again 27 December 2026 |
| `B2-code-py` | 14: days 2 to 15 before `t` in the file. The day before `t` is left out | 15: days 2 to 16 before `t` in the file | 13 | `spy_ret.iloc[d - 15:d - 1].std(skipna=False)` under `d > 14`, 0-based, end excluded. AGENT, read again 27 December 2026; DIRECT in the High pass |

The two code rows count days present in the data file, not calendar sessions (§4.10).

**The daily close, paper and `-exec` files.**
- `DC[s]`, the daily close of session `s`, is `PC_raw[s + 1]` of §4.8: the same bar, the same seven cases, the same `pc_status`. One definition of a session's close serves the bands and the volatility.
- `ret[s] = DC[s] / DC[s′] − 1`, where `s′` is the session before `s` in the window. The paper writes `ret` and does not define it (p.15), so close over previous close is part of the fill-in.
- An early close is not a missing value. The session has a last regular bar, one minute before its calendar close, and that bar gives `DC`.
- A day that is not a session on the exchange calendar is not in the window.

**Status of one close.**

| `pc_status` of the close (§4.8) | Status here | Kind |
|---|---|---|
| `last_bar`, `carried` or `recovered` | `valid` or `recovered` | Value |
| `undefined` on verified evidence: no trade printed in the session (§4.8 case 5), or the last bar is missing with a verified cause under `pc_rule = strict` | `absent_verified` | Market fact |
| `undefined` by §4.8 case 3 or case 4: a data gap, an unclassified gap or an invalid close | `unknown` | Unknown |

- The status is that of the raw close. The dividend step of §4.8 is not part of `DC`, so a missing dividend amount does not make a close `unknown` here.
- The two kinds of `undefined` are told apart by the flag recorded with them: `no_trade_pc_undefined` for the verified kind, `data_quality_unresolved` for the unknown kind.

**The two settings.** The parameter is `window_rule` of §4.5. One setting governs both windows.

| Setting | Rule | Window status |
|---|---|---|
| `W-substitute` | Scan the calendar sessions backward from `t − 1`. A value takes the next slot. A market-fact absence is passed over and recorded. An `unknown` close stops the scan. The scan ends when 15 closes are held. The 14 returns are taken between neighbouring closes in that list, so a return can span a session that has no close | Tested in this order, as in §4.5. `insufficient_history` if fewer than 15 closes between `history_start` and `t − 1` are values or `unknown`. `unresolved` if the scan stopped at an `unknown` close. `substituted` if a session was passed over. `complete` otherwise |
| `W-strict` | The 15 calendar sessions immediately before `t`, and no others. `σd` is defined only if all 15 closes are values | Tested in this order. `insufficient_history` if fewer than 15 calendar sessions lie between `history_start` and `t − 1`. `undefined_market_fact` if any of the 15 is a market-fact absence. `unresolved` if any is `unknown`. `complete` otherwise |

- `undefined_market_fact`: `σd` is undefined by rule. F-B5 applies: no trade in session `t`, zero return, flag `no_trade_vol_undefined`. No system could have computed the figure from those 15 sessions.
- `insufficient_history`: session `t` is a warm-up session of the `B2` file, as in §4.5. The file sends no order, and the session is outside its evaluated sample. A longer history would have given a figure, so no zero is recorded as a result.
- Passing over a session gives the window a return between two older closes. It does not give session `t` a previous close: `PC` is governed by §4.8, which never uses the close of `t − 2`.
- If the 14 returns are all equal, `σd` is zero and the leverage term takes its cap. This is stated so that the case has one outcome.

**An unresolved volatility window.** `σd` is unknown, so the share count is unknown.
- F-B5 is not applied. It is for volatility that no system could compute. Here a system holding the missing close would have computed it and may have traded.
- The 4× branch of the public code is not applied. It belongs to the code files and, there, to the first days of a data file (§4.10).
- If no position is opened in session `t`, the return is zero whatever the share count. That is the case when no signal fires, or when every opening order ends without a fill by a known result of §2.5. The session is priced, and `vol_window_status = unresolved` stays on its row.
- Otherwise session `t` has no recorded return: `data_quality_unresolved`, `gap_context = vol_window`.
- Recovery comes first, as in §4.5, under the two-source table of §4.8.

**How far one gap reaches.** One unrecovered `unknown` close at session `s` makes `ret[s]` and the return after it unknown. At least one of them sits in the paper window of each of the 15 sessions after `s`. Session `s + 1` is already unpriced for every B file by §4.8.

**History needed before the first session `[Q4]`.** `t0` is the first session to be evaluated with every input formed. Sessions are counted on the exchange calendar.

| Input | Returns | What must be held | Earliest session |
|---|---|---|---|
| Band window, paper and `-exec` files | — | Bars 09:30 and the decision bars of 14 sessions | `t0 − 14` |
| Band window, code files, 14 observations | — | 15 earlier days in the file. The code never computes the move of a file's first day (§4.10) | `t0 − 15` |
| Previous close | — | The last regular bar of one session | `t0 − 1` |
| `σd`, `B2-paper` and `B2-exec` | 14 | 15 closes | `t0 − 15` |
| `σd`, `B2-code-matlab` | 15 | 16 closes | `t0 − 16` |
| `σd`, `B2-code-py` | 14, ending at `t0 − 2` | 15 closes, `t0 − 2` to `t0 − 16` | `t0 − 16` |

- Every registered B file is fully formed at `t0` only if the history starts at `t0 − 16`. Fourteen sessions form the band of the paper and `-exec` files, which is all that `B0` and `B1` need. They form no `B2` volatility.
- With less history the files do not fail. A paper or `-exec` file is in warm-up until its windows can be formed, and those sessions are outside its evaluated sample. The code files trade from the 15th day of the file: they size at 4× on the 15th and 16th days and form the band from 13 observations on the 15th.
- A market-fact absence inside the warm-up moves the `W-substitute` scan one session further back for each one. An unrecovered data gap inside the warm-up leaves the sessions whose windows reach it unpriced (§4.5).
- The dates for the published sample are worked out in DATA §2.

### 4.10 Code files: the literal result and the status of its inputs `[Q3]`

Pending your decision H-07. Not approved. FILL-IN F-BX3. It applies to `B1-code`, `B2-code-py` and `B2-code-matlab`.

**What the public code does.** Both listings were read again on 27 December 2026, as printed on the authors' pages (AGENT; static reading, nothing was run). The Python points agree with the notebook read in the High pass. The two were not compared line by line in this pass.

| Point | Python | MATLAB |
|---|---|---|
| Which days exist | `all_days = df['day'].unique()`: the dates with at least one kept bar. No calendar | `all_days = unique(spy_intra_data.day);` The same |
| A day's close, and the previous close | The close of the last bar kept that day (`['close'].iloc[-1]`). The previous day is the previous entry in that list | The same (`ohlc(idx(end), 4)` and `ohlc(idx_y(end), 4)`) |
| Band window | Rows grouped by minute of day, over rows that exist: `rolling(window=14, min_periods=13).mean()`, then a lag of one row | Rows found by minute of day: `movmean` over 14 rows with `'omitnan'`, the first 13 results blanked, then a lag of one row |
| Volatility window | §4.9 | §4.9 |
| Undefined volatility | `if math.isnan(spx_vol):` sizes at the leverage cap, 4× | `min(target_vol/spx_vol, max_leverage)`. MATLAB's `min` ignores a missing value, so 4× |
| A day is skipped | Only if every `sigma_open` of the day is missing | If `sigma_open` of the day's first bar is missing |

What follows from those lines (INFERENCE; nothing was run):
- The code holds no information about why a bar or a day is absent. It does not distinguish `G-halt`, `G-notrade` and `G-data`, and this register does not claim that it does.
- An absent row for a minute is replaced by the next older row for that minute. An absent last bar is replaced by the last bar that exists that day. An absent day is replaced by the day before it: the daily return then spans two sessions, and both windows reach one day further back. The code records none of this.
- The first return of a file is never set, and the move of a file's first day is never computed. Volatility is therefore undefined on the first 16 days of a file. The Python column starts as missing (`df['spy_dvol'] = np.nan`); in MATLAB `min` returns the cap whether the array starts as missing or as zero. The High pass recorded the same two days from the notebook (its code table, rows 7 and 15, counting days from zero). The code does not trade on the first 14, so with finite prices in every kept row the 4× branch is reached on the 15th and 16th days and nowhere else. An absent bar or day never leads to it. It produces a different number.
- A value that is not a finite number, in a row the code keeps, is a different case. A missing close in a day's last bar gives a missing daily return. The standard deviation over a window that holds it is then missing in both languages, and the 4× branch is taken on every day whose window holds it. In the band, the average is formed from the 13 values that remain. Whether either loader drops such a row first is NOT VERIFIED.
- In the Python code, a day on which `sigma_open` is missing at some decision rows only is not skipped. The signal is zero at those rows and the position is flat until the next signal.

**Rule.**
1. A code file computes what the code computes, quirks included. Its class stays `source_reconciliation` (§0.1).
2. Beside each session's literal result the engine records `literal_input_status`. It applies the statuses of §4.5, §4.8 and §4.9 to every observation the literal calculation used or passed over in that session: the band window, the day open, the previous close, the volatility window, and every bar of session `t` itself that the calculation read or passed over. Days before the first day of the file are outside the history, as in §4.5: reaching the start of the file does not make a session `unresolved`.

| `literal_input_status` | When |
|---|---|
| `resolved` | Every such observation is a value or a verified market-fact absence |
| `unresolved` | At least one is `unknown`: a bar missing with class `G-data` or no class, an invalid price, or a calendar session that is absent from the file with no verified cause |

3. A session with `unresolved` keeps its literal figure in the source-reconciliation table, labelled "literal, inputs unresolved". That table compares the engine with the code's own output and needs every figure the code would print.
4. For every other purpose that session is unpriced: flag `literal_input_unresolved`. After a recovery attempt it makes the cell `incomplete`, with no headline metric and no headline conclusion (VAL §8.5). A number produced by passing over a gap does not make an evaluation complete.
5. The 4× branch stays in the code files, on the days where the code applies it. No paper or `-exec` file applies it. Where a code file reaches it because of an invalid value in a kept row, the literal figure is kept and the session is `unresolved` under rule 4.
6. `resolved` does not mean that the code and the calendar rule agree. After an early close the code may keep bars that the calendar excludes (§4.4). Those differences are code behaviour and are reported in the reconciliation, as before.

---

## 5. Cost model — one definition, used by every `-exec` file

Each run declares exactly one cost model. They are never combined.

### 5.1 Parameters

| Symbol | Unit | Covers | Does not cover |
|---|---|---|---|
| `s_in` | $/share | Entry: half-spread, drift between the reference print and the fill, impact at baseline size | Commission; the minute-scale delay (that is the entry level); the difference between a bar proxy price and a real market-order fill (§2.1) `[J1]` |
| `s_out` | $/share | Scheduled and signal exits: same items | Stop exits |
| `s_stop` | $/share | Stop exits: half-spread plus slippage beyond the trigger | Never added to `s_out` |
| `c` | $/share per side | Commission. A per-order minimum is applied only if the named broker's schedule has one | — |
| `I` | $/share | Market impact. Zero at baseline size as a labelled assumption; any non-zero model is registered | — |
| `f` | $/share sold | Regulatory fees on sales. Zero and flagged until a broker schedule is given | — |

### 5.2 `CM-bar` (bars only)

```
Entry, market             P_in  = O_e + d · (s_in + I)            O_e = open of the entry-level bar
Exit, stop-market         P_out = worse(S, O_b) − d · s_stop      worse = min for a long, max for a short
                                                                  O_b = open of the bar in which the stop triggers
Exit, entry fill at or    P_out = O_{b+1} − d · s_stop            b = fill bar ; scenario SX-next, the result of record
  beyond the stop         P_adv = worse(L_b or H_b, O_{b+1}) − d · s_stop      scenario SX-adv (L_b long, H_b short)
Exit, limit at target     P_out = T                               needs a trade through T by one tick
Exit, scheduled or signal P_out = X − d · (s_out + I)             X = last regular close, or the exit-level open (B)
Net result                d · N · (P_out − P_in) − commission_in − commission_out − f · (shares sold)
```

Each order pays exactly one of `s_in`, `s_out`, `s_stop`, or nothing (a limit fill). Spread is inside those terms and is charged once per order. At `E1` and `E2`, `O_e` is a proxy price; adding `s_in` to it does not turn it into a fill `[J1]`.

The prices `CM-bar` produces are bar-based modelled prices of four kinds: a proxy at a bar's open (`E1` and `E2` entries, the `SG` prices), an order's own level (`S` or `T`), a bar's close (the scheduled exit), and a conditional scenario (`SX-next`, `SX-adv`). None is an observed broker execution `[K4]`.

The second stop row applies when `R_real ≤ 0` (§2.3). In the first stop row, a stop that triggers in the fill bar belongs to an entry that was inside the stop, so `worse(S, O_b)` is `S`. No row uses the entry print as an exit price `[C2]`. Both figures in the second stop row are conditional scenarios, not fills (§2.3) `[D2]`.

### 5.3 `CM-quote` (needs licensed quote data)

```
Entry, market             buy at the ask, sell at the bid, at order_live_ts (= order_submit_ts + δ_tx) ;  plus d · I
Exit, stop-market         trigger: first trade at or through S ;  fill at the bid (long) or ask (short) after it
Exit, entry fill at or    bid (long) or ask (short) of the first eligible quote stamped later than fill_ts + λ_stop ,
  beyond the stop         with λ_stop > 0 declared in advance
Exit, limit at target     T, when a trade prints through T by one tick or the opposite quote reaches T
Exit, scheduled or signal bid or ask at the scheduled time
```

No `s_in`, `s_out` or `s_stop` is added: the spread is already in the bid and ask. An extra stop term may be registered, default zero. Orders larger than the displayed size are flagged; no impact is invented.

**What the quote-based model assumes `[K2]`.** `EQ` and `CM-quote` together are a **quote-based fill model**. Its output is a simulated execution estimate. It is a much better estimate than a bar proxy, because it uses the quote in force when the order could be live. It is not an observed fill. Each row below is an assumption of the model, not a finding.

| Point | Assumption | What can differ in a real execution |
|---|---|---|
| Quote freshness | The order executes against the first national best bid or offer stamped strictly later than the stated time, by the timestamp the data contract names | The quote can change before the order arrives. A consolidated-feed timestamp is not the moment a venue or a broker saw the quote. No staleness limit is set here; one would be a declared parameter |
| Displayed size | An order no larger than the displayed size at that quote fills in full at that price | Displayed size can be withdrawn, taken by other orders first, or understate hidden interest |
| Partial fills | None are modelled. An order larger than the displayed size is flagged and its price is not adjusted | A real order can fill in parts, at several prices |
| Market impact | `I`, zero at baseline size as a labelled assumption | The order's own effect on the quote |
| Order routing | Execution at the national best quote, whatever the venue | A broker may route to a wholesaler or to one venue, with price improvement or a worse price, and with venue fees |

- *What quote data can establish:* the best quoted prices and displayed sizes at a timestamp; the spread at the decision times; and a price at which a small marketable order could plausibly have executed.
- *What it cannot establish:* that the order would have been filled at that price, how it would have been routed, any price improvement, any partial fill, or the fill a particular broker would have delivered.
- "Observed fill" and "actual execution" are reserved for a broker's execution record. No broker is connected in this phase, so nothing in this package is one.

### 5.4 Scenario values

All values are provisional stress points. None is a measured or expected live cost.

| Label | `s_in = s_out` | `s_stop` | `c` |
|---|---|---|---|
| Gross | 0 | 0 | 0 |
| Paper cost | As the paper states (A: 0 and $0.0005; B: $0.001 and $0.0035) | — | — |
| `S1` | 1¢ | 1¢ | $0.0035 |
| `S2` | 2¢ | 2¢ | $0.0035 |
| Grid | 0, 0.25, 0.5, 1, 1.5, 2, 3¢ | same levels | paper value, $0.0035, $0.005 |

Every result table shows Gross, Paper cost, `S1` and `S2` side by side, plus the **break-even all-in cost per share** read off the grid. Conclusions are limited to the range shown unless quote data or a broker's fill records anchor them.

---

## 6. Unresolved before any spec can be frozen

Which gate each item blocks `[C4]`: items 2 and 3 block the spec drafts and fixtures (gate S0). Item 10 is closed. Items 9 and 11 are needed at gate R2 and do not block Phase S, because fixtures supply their own gap classes and halt records. Item 12 is needed before R4 and does not block Phase S, because each of its three choices is a declared parameter `[J4]`. Item 13 likewise `[K3]`. Items 14 and 15 are needed before R3 and do not block Phase S, for the same reason `[P1]` `[P2]`. Item 16 is written in §4.5, §4.9 and §4.10 and waits on item 3 `[Q1]`. Item 17 is needed at gate R2 and does not block Phase S `[Q4]`. Item 18 does not block S0; it must be settled before any fixture is written in which a priced session follows an unpriced one (gate S2) `[Q1]`. The rest block a Phase R gate or the freeze, not Phase S `[D3]`.

| # | Item | Needs |
|---|---|---|
| 1 | Margin scenario for the executable files | Your decision H-05; a broker's written schedule for anything called feasible. Not needed in Phase S: `cap_d` is a parameter and the two reference scenarios run in parallel |
| 2 | Whether both B signal readings are evaluated | Your decision H-06 |
| 3 | The window rule for Strategy B: the default setting, and what a data gap in either window does (§4.5, §4.9, §4.10) `[Q1]` | Your decision H-07. Not approved |
| 4 | Cost scenario range and the economic hurdle | Your decision H-08, after the cost feasibility review |
| 5 | Short-sale restriction rule and locate assumption | Rule text confirmation; broker |
| 6 | TQQQ split dates | ProShares page, read directly |
| 7 | Vendor bar convention (start or end stamp, session filter, trade conditions, and whether late or corrected prints are folded into archived bars) | Proven per vendor before use |
| 8 | Sharpe and trade-count conventions in both papers | Unknown; both conventions reported |
| 9 | An official source of trading-halt records, and its terms `[D3]` | Not yet identified or read. Needed to place any gap in class `G-halt` (§2.5) |
| 10 | Whether `E2` is carried `[C1]` | Closed: accepted in review on 27 December as a Strategy A sensitivity |
| 11 | Each vendor's written convention for a minute with no qualifying trade, and evidence of feed coverage `[D3]` | Vendor answer; already among the drafted questions. Needed to place any gap in class `G-notrade` |
| 12 | Order lifetime (F-AX3), the result of record for a no-trade minute, and the treatment of sessions with no recorded return `[J4]` | Your decisions H-11, H-12 and H-13. None is approved |
| 13 | A missing bar while a position is open, at a decision or at the scheduled exit (F-AX4, F-BX1) `[K3]` | Your decision H-14. Not approved |
| 14 | The previous-session close `PC` in Strategy B. Rule written in §4.8 (F-B9) `[P1]` | Your decision H-16. Not approved |
| 15 | How a session with a missing opening bar is recorded (F-AX5, F-BX2), §2.7 `[P2]` | Your decision H-15. Not approved |
| 16 | The 14-session window and the daily-volatility window when a value is missing. Rule written in §4.5 (F-B2), §4.9 (F-B10) and §4.10 (F-BX3) `[Q1]` `[Q2]` `[Q3]` | Your decision H-07. Not approved. It blocks gate S0 together with item 3 |
| 17 | The first session the SPY paper trades, and the exchange's own record of early closes for each year of the sample `[Q4]` | Not established from the paper; no calendar source has been read. The warm-up dates in DATA §2 take the stricter reading |
| 18 | Account equity `A` on the session after an unpriced session, in A and B. Share counts are computed from `A` (§0). No rule says what `A` is when the previous session has no recorded return. Found in revision 6 while writing the window fixtures; not written in this pass `[Q1]` | A rule, to be drafted with your decision H-13. Until then the expected share counts of a priced session that follows an unpriced one cannot be written |
