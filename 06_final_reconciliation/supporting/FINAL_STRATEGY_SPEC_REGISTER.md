# FINAL_STRATEGY_SPEC_REGISTER.md

**Final reconciliation — complete register of strategy specifications.** Prepared 26 December 2026.
Specification text only. No code was written and nothing was run. No reading was chosen because of how it performs.

This file supersedes `STRATEGY_SPEC_AUDIT.md` (Medium) and `HIGH_STRATEGY_SPEC_CORRECTIONS.md` (High) as the working draft. Those files are unchanged. These are drafts for review, not frozen specifications: each becomes its own versioned, hashed file only after the user decisions in `FINAL_USER_DECISIONS.md` are answered.

**Revision 1, 27 December 2026.** Corrected by `FINAL_CORRECTION_ADDENDUM.md`. Changed passages carry a tag from `[C1]` to `[C5]`. The text as issued on 26 December is kept in `as_issued_2026-12-26/`.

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
| `execution_evaluation` | The frozen rule under executable timing and costs |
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
| F-A1 | Opening-range bars | Five one-minute bars by clock; if any is missing, or bar 09:35 is missing, no trade, logged | Both notebooks use one-minute bars but count rows, not clock time |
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
| 1 | 09:35:00.000 | Bar 09:34 completes. `C[09:34]`, `H1`, `L1`, direction and stop are fixed |
| 2 | `data_available_ts` = 09:35:00 + `δ_feed` | The completed bar reaches the strategy |
| 3 | `decision_ts` ≥ step 2 | Direction, stop and size are computed, from bars 09:30 to 09:34 only |
| 4 | `order_submit_ts` = `decision_ts` + `δ_proc` | Order leaves |
| 5 | `order_live_ts` = `order_submit_ts` + `δ_tx` | Order can take part in trading at the venue |
| 6 | `fill_ts` > step 5 | Fill |

The open of bar 09:35 is the first eligible trade at or after 09:35:00.000. That print can occur before step 5. **An order that depends on the 09:34 close cannot be assumed to take part in it.**

**Total delay `[C1]`.** `Δ = δ_feed + δ_proc + δ_tx`, measured from the end of the decision bar to `order_live_ts`. It is strictly positive for any real system. None of the three parts has been measured, and no feed or broker is named.

**Admissibility rule for bar-based fills `[C1]`.** Used by every `-exec` file, A and B.
1. *Decision bar.* The decision bar is the last bar a decision may read. A bar is readable only once it has ended and been delivered: `bar end + δ_feed ≤ decision_ts`.
2. *Fill reference.* The fill reference is the open of the bar that starts 60 seconds after the decision bar ends. For any delay with `0 < Δ < 60 s` the order is live before that bar begins, so its open is certain to print after the order is live.
3. *Nothing in between.* No field of the bar between the decision bar and the fill-reference bar, and no field of the fill-reference bar itself, is an input to the direction, the stop, the size, or whether the order is sent.
4. *If more is needed.* A rule that needs a later bar takes that bar as its decision bar, and its fill reference moves later by the same amount.

The 26 December text broke rule 3: it filled `E1` at the 09:36 open while checking the 09:35 close, which is complete only at 09:36:00.

### 2.2 Entry levels

| Level | Decision bar | Fill reference | Valid when | Status and use |
|---|---|---|---|---|
| `E0` | 09:34 | `O[09:35]` | `Δ = 0`, which no system achieves | **Idealised.** Zero latency, next print. Not causally admissible from bar data. Optimistic bound; always reported; never the promotion result |
| `E1` | 09:34 | `O[09:36]` | `0 < Δ < 60 s` | Causally admissible **because it reads nothing from bar 09:35**. A coarse one-minute delay, not a model of any real latency. The result that must hold when only bars exist `[C1]` |
| `E2` | 09:35 | `O[09:37]` | `0 < Δ < 60 s`, counted from 09:36:00 | Causally admissible. Direction, stop and size are the same as `E1`; the only extra input is `C[09:35]`, used by the pre-submission check in §2.3. Class `sensitivity`; never the headline. New in revision 1 `[C1]` |
| `EQ` | 09:34, plus quotes delivered by `decision_ts` | First eligible quote after `order_live_ts`, with `δ_feed`, `δ_proc` and `δ_tx` declared in advance | Quote data is licensed | Executable. Replaces the bar levels when available |

`E1` remains valid `[C1]`. Its limits:
- The 60-second bound belongs to the model; it is not a measurement. A feed that delivers the 09:34 bar more than 60 seconds late cannot run `E1`, and a 15-minute-delayed feed cannot run any of these levels live.
- When the true delay is a few seconds, the real fill falls inside bar 09:35 at a price bars cannot show. `E1` prices that order at the end of the delay band instead. The difference is part of `s_in` (§5.1).
- `E1` assumes the archived 09:34 bar is what could be known at 09:35:00. Late or corrected prints that a vendor later folds into its bars cannot be separated out from bar data (§6, item 7).

With bar data only, no result is called "executable". The evaluation result is the pair (`E0` bound, `E1` delayed), and both are published with that limitation stated.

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

**Bars that must exist `[C1]`.** Bars 09:30 to 09:34 must all exist or no order is sent (F-A1). If the fill-reference bar is missing, the order has already been sent under rules 1 to 3 of §2.1 and cannot be withdrawn for that reason. Provisionally it fills at the open of the next bar that exists, flagged `fill_ref_delayed`. This replaces "no trade" for that one case in the `-exec` files only, and is listed in §6 for your acceptance. Paper files are unchanged.

**Fill at or beyond the stop `[C2]`.** A market order cannot be un-filled, so rejecting a trade because of its own fill price would be a look-ahead. The causal treatment:
- The trade stands and is kept in the trade ledger. `R_real = d · (P_fill − S)` is recorded and is zero or negative.
- The protective stop is submitted after the fill. The market is already at or through `S`, so the stop triggers on arrival and executes as a market order. That execution is a later event than the entry. **The entry print is never used as the exit price.**
- Exit price under `CM-quote`: the first eligible bid (long) or ask (short) stamped strictly later than `fill_ts + λ_stop`, with `λ_stop > 0` declared in advance.
- Exit price under `CM-bar`: bars time-stamp nothing inside the fill bar after its open, so the true exit price cannot be observed. Three figures are computed, all fixed before the run, with `b` the fill bar:

| Figure | Long | Short | Use |
|---|---|---|---|
| Central | `O[b+1]` | `O[b+1]` | The result of record. It is the first bar price certain to print after the entry, and it follows the same one-bar convention as `E1`. Labelled `stop_exit_ref = next_bar_open_approx` |
| Adverse bound | `min( L[b], O[b+1] )` | `max( H[b], O[b+1] )` | Shown beside every result |
| Favourable bound | `max( H[b], O[b+1] )` | `min( L[b], O[b+1] )` | Shown only to state the bracket; never a result |

- The bracket assumes the exit is complete by the first print of bar `b+1`.
- `s_stop` and commission are charged on each figure as for any stop exit (§5.2). If bar `b+1` does not exist, the open of the next bar that does exist is used and the trade is flagged `stop_exit_delayed`.
- The exit stands even if the market is back inside the stop at `O[b+1]`. The position is not re-opened.
- The trade is flagged `filled_through_stop`, counted in P&L and `R_budget`, and excluded from `R_stop` statistics. Every result table reports the number of such trades, their share of the net result, and the net result under the central figure and under the adverse bound. If the two differ in sign, the summary says so.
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

**Source.** SPY paper, version dated 22 September 2025, 43 PDF pages. Sample May 2007 to April 2024, IQFeed data (p.6). Formulas on pp.6, 7, 10, 13, 15 (rendered pages viewed, DIRECT). Public code: Python notebook (read cell by cell), MATLAB (page text), a third Python version (page text).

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

- `PC[t]` is the previous session's last regular one-minute close. Paper: raw. Code: less the cash dividend on the ex-dividend date.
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

Daily return is last regular close over the previous last regular close, unadjusted.

### 4.4 Paper against code, point by point

| Point | Paper files | Code files |
|---|---|---|
| Window length | Strict 14 | 14, but 13 on the first tradable day (Python cell 7 L59–60) |
| Missing minute in the window | FILL-IN, §4.5 | An older session is used with no record (same lines) |
| Undefined daily volatility | No trade (FILL-IN F-B5) | 4× (Python cell 9 L64–65) |
| Missing 09:30 bar | No trading that session (FILL-IN F-B1) | First available bar's open is used (cell 7 L41) |
| Commission | $0.0035 a share, per order (p.10) | Same, with a $0.35 minimum per order |
| Slippage | $0.001 a share, per order (p.10) | None |
| A reversal | Two orders (FILL-IN F-B6) | Two |
| Fill | `p[τ]`, the decision bar's own close | Same |
| Early closes | Calendar close; last decision is the last half-hour at least one bar before it (FILL-IN F-B7) | None; any bars a vendor reports after the close are used |

Fill-ins used by the Strategy B paper and executable files, in one place:

| # | Point | Rule used |
|---|---|---|
| F-B1 | 09:30 bar missing | No trading that session |
| F-B2 | Minute missing from the 14-session window | Declared parameter, §4.5 |
| F-B3 | Price exactly on a band or on VWAP | No signal |
| F-B4 | Order of operations in `B1-paper` | Exit check first; no same-direction re-entry at that decision |
| F-B5 | Daily volatility undefined | No trade |
| F-B6 | Reversal | Two orders, two commissions |
| F-B7 | Early close | Calendar close; last decision at least one bar before it |
| F-B8 | VWAP price | Typical price (high + low + close) ÷ 3, as in the code |

### 4.5 Missing-minute rule — a declared parameter

The paper says "previous 14 days" and nothing more. After a half-day, afternoon minutes are missing from the window for the next 14 sessions.

| Value | Rule | Where used |
|---|---|---|
| `W-substitute` | The 14 most recent sessions that contain the minute | **Public-code behaviour.** Used in the code files because that is what the code does. In paper and executable files it is an implementation assumption (FILL-IN F-B2), not a published rule |
| `W-strict` | The 14 immediately preceding sessions; if any lacks the minute the band is undefined and no position is held at that decision | Pre-declared `sensitivity` for every paper and executable B file |
| `W-partial` | Average what exists, minimum 13 | Not used; listed so it cannot appear later unregistered |

In every case the 14 source dates used at each decision are recorded, and any substitution is flagged. The canonical data layer stores bars as delivered plus a table of missing bars; nothing is forward-filled there.

### 4.6 Executable B specifications

Signal reading:
- `.text` takes the `B1-paper` position rule and raw previous close.
- `.code` takes the `B1-code` position rule and the dividend-adjusted previous close.
- Everything else is common to both: strict 14-session window, the missing-minute parameter, `floor`, the paper's daily-volatility window for B2, no trade when volatility is undefined, calendar session bounds.

Timing has the same problem as Strategy A. The decision uses the close of the bar ending at `τ`; the open of bar `τ` can print before an order exists.

Timing follows the admissibility rule in §2.1 `[C1]`. The decision bar is the bar that ends at `τ` (named `τ − 1 min`). Everything a decision reads is complete by then:

| Input | Complete at |
|---|---|
| `p[τ]`, and the VWAP terms up to the bar ending at `τ` | `τ` |
| `σ[t, m]`: the same minute on the 14 window sessions | The previous session's close, or earlier |
| `Oday`, `PC`, the share count | 09:31 at the latest |
| Current position | The previous decision's fill |

No B rule reads the bar that starts at `τ`, and B has no pre-submission check. Nothing needs to move, and `E1` stands for B as issued.

| Level | Decision bar | Fill reference | Valid when | Status |
|---|---|---|---|---|
| `E0` | Ends at `τ` | `O` of bar `τ` | `Δ = 0` | Idealised next print; optimistic bound |
| `E1` | Ends at `τ` | `O` of bar `τ + 1 min` | `0 < Δ < 60 s` | Causally admissible; coarse delay. Reads nothing from bar `τ` |
| `EQ` | Ends at `τ`, plus quotes delivered by `decision_ts` | First eligible quote after `order_live_ts` | Quote data is licensed | Executable |

- `E2` is not defined for B. A further one-minute delay would be a new `sensitivity` and is not registered here.
- A position opened at one decision is filled at `τ + 1 min` and can first be closed at the next decision's fill, 30 minutes later. No B trade enters and exits on one print. A reversal is two orders on the same side at the same reference; neither is the exit of the other's entry.
- If the fill-reference bar is missing, the provisional rule of §2.3 applies: the open of the next bar that exists, flagged `fill_ref_delayed`.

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

---

## 5. Cost model — one definition, used by every `-exec` file

Each run declares exactly one cost model. They are never combined.

### 5.1 Parameters

| Symbol | Unit | Covers | Does not cover |
|---|---|---|---|
| `s_in` | $/share | Entry: half-spread, drift between the reference print and the fill, impact at baseline size | Commission; the minute-scale delay (that is the entry level) |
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
Exit, entry fill at or    P_out = O_{b+1} − d · s_stop            b = fill bar ; central figure
  beyond the stop         bound = worse(L_b or H_b, O_{b+1}) − d · s_stop      adverse bound (L_b long, H_b short)
Exit, limit at target     P_out = T                               needs a trade through T by one tick
Exit, scheduled or signal P_out = X − d · (s_out + I)             X = last regular close, or the exit-level open (B)
Net result                d · N · (P_out − P_in) − commission_in − commission_out − f · (shares sold)
```

Each order pays exactly one of `s_in`, `s_out`, `s_stop`, or nothing (a limit fill). Spread is inside those terms and is charged once per order.

The second stop row applies when `R_real ≤ 0` (§2.3). In the first stop row, a stop that triggers in the fill bar belongs to an entry that was inside the stop, so `worse(S, O_b)` is `S`. No row uses the entry print as an exit price `[C2]`.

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

Which gate each item blocks `[C4]`: items 2 and 3 block the spec drafts and fixtures (gate S0). Items 9 and 10 are settled at the S1 review. The rest block a Phase R gate or the freeze, not Phase S.

| # | Item | Needs |
|---|---|---|
| 1 | Margin scenario for the executable files | Your decision H-05; a broker's written schedule for anything called feasible. Not needed in Phase S: `cap_d` is a parameter and the two reference scenarios run in parallel |
| 2 | Whether both B signal readings are evaluated | Your decision H-06 |
| 3 | Missing-minute default | Your decision H-07 |
| 4 | Cost scenario range and the economic hurdle | Your decision H-08, after the cost feasibility review |
| 5 | Short-sale restriction rule and locate assumption | Rule text confirmation; broker |
| 6 | TQQQ split dates | ProShares page, read directly |
| 7 | Vendor bar convention (start or end stamp, session filter, trade conditions, and whether late or corrected prints are folded into archived bars) | Proven per vendor before use |
| 8 | Sharpe and trade-count conventions in both papers | Unknown; both conventions reported |
| 9 | A missing fill-reference bar in the `-exec` files (a halt, or a minute with no trades) `[C1]` | Your acceptance of the provisional rule in §2.3, or a different one |
| 10 | Whether `E2` is carried `[C1]` | Your acceptance. Deleting it changes nothing else |
