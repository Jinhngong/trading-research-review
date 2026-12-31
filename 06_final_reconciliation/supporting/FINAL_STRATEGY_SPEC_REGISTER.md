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

**Revision 7, 27 December 2026.** Corrected by `FINAL_CORRECTION_ADDENDUM_R7.md`; tags `[U1]` to `[U4]`. Revision 6 is kept in `revision_6_2026-12-27/`.

**Revision 8, 27 December 2026.** Corrected by `FINAL_CORRECTION_ADDENDUM_R8.md`; tags `[Y1]` and `[Y2]`. Revision 7 is kept in `revision_7_2026-12-27/`.

**Revision 9, 28 December 2026.** Corrected by `FINAL_CORRECTION_ADDENDUM_R9.md` after an audit of the whole package; tags `[Z1]` to `[Z7]`. Revision 8 is kept in `revision_8_2026-12-27/`.

**Revision 10, 28 December 2026.** Changed by `FINAL_CORRECTION_ADDENDUM_R10.md`, which records your approvals G-1 and G-2 and puts into force the gate structure they accept; tags `[AA2]`. No trading rule, fixture output or decision status changed. Revision 9 is kept in `revision_9_2026-12-28/`.

**Revision 10.1, 29 December 2026.** Changed by `FINAL_CORRECTION_ADDENDUM_R10_1.md`, after a review of what the synthetic prototype showed; tags `[AB1]` and `[AB2]`. No trading rule and no decision status changed, and nothing is approved. Revision 10 is kept in `revision_10_2026-12-28/`.

**Revision 10.1.1, 30 December 2026.** Changed by `FINAL_CORRECTION_ADDENDUM_R10_1_1.md`, after your review of the published revision 10.1; tag `[AC1]`. No trading rule and no decision status changed, and nothing is approved. Revision 10.1 is kept in `revision_10_1_2026-12-29/`.

**Revision 10.1.3, 31 December 2026.** Changed by `FINAL_CORRECTION_ADDENDUM_R10_1_3.md`, after the audit of specification version 0.6.2 (`08_independent_audit_v0.6.2/`) and your words "Make the corrections"; tags `[AD1]` to `[AD3]`. No trading rule and no decision status changed, and nothing is approved. Revision 10.1.1 is kept in `revision_10_1_1_2026-12-30/`. Revision 10.1.2 changed the prototype folder only.

Evidence labels: **DIRECT** (I read the page, code or rule myself), **AGENT** (a research helper read it and returned pinpoints), **AUTHOR** (authors' claim), **INFERENCE** (my reasoning), **FILL-IN** (a rule the source does not state, which the spec must state anyway).

---

## 0. Conventions

| Term | Meaning |
|---|---|
| Time | US Eastern. A one-minute bar is named by its start: bar `09:30` covers 09:30:00.000 to 09:30:59.999 and is complete at 09:31:00 |
| `O, H, L, C, V` | That bar's open, high, low, close and volume. Prices are as-traded (unadjusted). For the paper files that is a fill-in, because neither paper says whether its prices were adjusted: F-A12 (§1.1) and F-B14 (§4.4) `[AD2]` |
| Session | A regular NYSE trading day from an exchange calendar. `T_close` is 16:00 or the early-close time. The last regular bar starts at `T_close − 1 min`. Bars a vendor reports outside the calendar session are excluded before anything is computed |
| `A` | Account equity at the previous session's close, in the file's own simulation. It has a value only while `equity_status = known`; §0.3 says what happens when it has none `[U3]` |
| `d` | Trade side: `+1` long, `−1` short |
| tick | $0.01 |
| Opening range | Always built from the five one-minute bars 09:30 to 09:34 by clock time. Both author notebooks build it from one-minute bars (DIRECT). The paper names its data source, "aggregated data" from Interactive Brokers (p.6, DIRECT), and does not state the bar size `[Z7]` |

**Which rule wins in a notebook or code file `[AD2]`.** These files follow their source. Where the source handles rows in another way than the rows *Session* and *Opening range* of this table say, the source wins (§1.3, §4.4, §4.10). In the two notebook files the opening range is the first five rows of the day, whatever their clock time, and only `A-nb2026` removes the rows after an early close. In the code files the rows that a vendor reports after an early close are used.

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
| `B1-code-py`, `B1-code-matlab` (together `B1-code`) | source_reconciliation | SPY | Public code, one file for each listing, with the listing's switch `sizing_type` set to `full_notional`: band-and-VWAP entry (§4.2) `[Z3]` | idealised |
| `B2-paper` | baseline_replication | SPY | `B1-paper` signal plus the p.15 sizing formula | idealised |
| `B2-code-py` | source_reconciliation | SPY | Python notebook exactly | idealised |
| `B2-code-matlab` | source_reconciliation | SPY | MATLAB code exactly | idealised |
| `B1-exec.text`, `B1-exec.code` | execution_evaluation | SPY | §4.6 | see §4.6 |
| `B2-exec.text`, `B2-exec.code` | execution_evaluation | SPY | §4.6 | see §4.6 |

Scope defaults that you may overrule:
- `B0` is replication-only. It exists to reconcile the paper's Table 1; the paper itself replaces it with B1.
- Outside every baseline, each needing registration as `new_hypothesis`: ATR stops, any futures version, the overnight-gap trade in the authors' third SPY implementation, continuous (unsampled) stops, any minimum-stop-distance filter, limit-protected entries, and the "slightly modified version" the SPY authors say they trade.

### 0.3 Account equity after a session with no recorded return `[U3]`

Pending your decision H-17. Not approved. FILL-IN F-X1. It applies to every paper and `-exec` file of both strategies; the last part says what code files do. It closes item 18 of §6.

**Why a rule is needed.** Every share count is computed from `A` (§1.1, §2.3, §4.3). Both papers size from the equity at the end of the previous day. The ORB paper compounds from $25,000 (§1.1). The SPY paper writes `AUM` at the end of day `t − 1` in both sizing formulas and starts from $100,000 (pp.10, 15). A session with no recorded return (VAL §8.5) has an unknown profit or loss, so the equity at its close is unknown. Neither paper gives a rule for that, because neither expects a session without a result.

**The state.** Every run of every file carries `equity_status`. It has one value per session: the status of `A` as that session reads it. `A_0` is the starting capital written in the specification file.
- The table and the four rules below are for `equity_rule = compound`, the value of record. Under the companion `fre`, described at the end of this section, the sizing figure is the constant `A_ref`: `equity_status` is `known` in every session and no session carries `equity_unknown`.
- The first session of a run is the first session of the date range written in its manifest (ARCH §5.2). Sessions between `history_start` and that session feed the windows only. The file sends no order in them, and they change neither `A` nor `equity_status`.

| Session `t` is read with | What happens in session `t` | Session `t + 1` reads |
|---|---|---|
| `known`. The first session of a run reads `A = A_0` | A return is recorded, zero included | `A` plus the net profit or loss of `t`; `known` |
| `known` | A warm-up session (§4.5): no order is sent | `A` unchanged; `known` |
| `known` | No return is recorded, under any flag of VAL §8.5 | No value; `unknown` |
| `unknown` | Anything | No value; `unknown` |

Once the status is `unknown` it stays `unknown` to the end of the run. Nothing inside a run restores it.

**A share count of zero or less `[Z2]`.** While `A` is known, a share count that comes out as zero or less sends no order. The session is a zero-return day, recorded, with flag `no_order_zero_size`, and `equity_status` stays `known`. That covers a size too small for one share, and an equity of zero or less, for which neither paper gives a rule. No margin call, liquidation or added capital is modelled. The notebooks give a zero share count the same result (§1.3). It is listed with the points that are settled unless you object (DEC). When `A` is unknown the case is rule 4 below, not this one.

**What is never done.**
- The last known equity is not carried forward. That would size the later sessions as if the unpriced session had returned zero, and an unknown outcome is never entered as zero (VAL §8.5).
- Equity is not reset to `A_0`, or to any other figure, inside the file. A path that restarts is a different simulation with an arbitrary restart date.
- Equity is not estimated from the observed-range scenarios of VAL §8.5. They are not bounds.

**A session read with `unknown`.**
1. Everything that does not depend on `A` is formed and recorded as usual: the opening range, the bands, VWAP, the window statuses, the direction, every decision, every reference price, the stop and target levels, and the result per share.
2. No share count is formed. `N` is empty in every order row of the session. No dollar result and no equity figure is written.
3. The session's return is zero, and is recorded, when no position is opened whatever `A` is. That covers no trade by rule or by a verified market fact (`d = 0` in §1.1, and the zero-return cases of §2.3, §2.5, §2.7, §4.8 and §4.9), a Strategy B session with no signal at any decision, and an opening order that ends without a fill by a known result of §2.5. The profit or loss is then zero at any share count, so it does not depend on the missing figure. The row keeps `equity_status = unknown`.
4. In every other case the session has no recorded return: flag `equity_unknown`. It is an unpriced session and counts as one in VAL §8.5. A session that is also unpriced for a reason of its own carries that flag as well. A share count that might round to zero is not a case of rule 3: whether it does depends on `A`.

What is and is not known in such a session (INFERENCE from the sizing formulas; nothing was run):

| | Does not depend on `A` | Depends on `A` |
|---|---|---|
| Strategy A | Direction, `P_ref`, `R_plan`, stop, target, the fill reference, the exit, the result per share. Which term sets the size: `min(0.01·A / R_plan, cap_d·A / P_ref)` is `A` times a factor without `A` in it, so the smaller term is the same at any equity | `N`, the dollar result, `R_budget`, the return |
| `B0`, `B1` | Bands, VWAP, every signal and decision price, the result per share | The share count `A / Oday`, rounded down or to nearest; the dollar result; the return |
| `B2` | The same, and the leverage term `min(4, 0.02 / σd)` when `σd` exists; in an `-exec` file `cap_d` takes the place of 4 | The share count; the dollar result; the return |

- The return of such a session would differ from the true one only through the rounding of the share count, and in the code files through the minimum commission. The register still records none. The share count is part of the result, and how far rounding moves it depends on the equity that is missing.

**How far it reaches.** One session with no recorded return leaves every later session of that file, in that run, either a zero under rule 3 or unpriced under rule 4. The counts in §4.5 and §4.9 (14 and 15 sessions) are the sessions a gap touches through a window. Through equity the effect runs to the end of the run. The cell is `incomplete` in either case (VAL §8.5).

**Recovery.** Recovery from the second licensed source is done at R2, before any strategy run (VAL §8.5). A recovered session is priced and never changes the status. A return recovered later, from a source licensed later, is not patched into a run that exists: the data snapshot hash changes, and a new run is registered (VAL §8.4).

**Code files `[Y1]`.** The rule above is not applied to a code file's own arithmetic. It decides only how a code file's sessions count outside the reconciliation table. The Strategy B code files reproduce the listings' equity arithmetic for that table. Both listings were read again for revision 8; the lines are in §4.10.
- Before the loop both listings give every row a missing return and the starting capital. A processed day is sized from the equity in the previous row and writes its own row after its result.
- Three situations are kept apart. A processed day writes its row, whatever the status of its inputs, and the next day reads it. A day the listing skips keeps the starting capital in its row, so the day after it is sized from the starting capital, even when the last processed day had reached a different equity. A calendar session absent from the file has no row, and the day after it reads the row of the previous day present.
- The two listings skip on different tests: Python when every `sigma_open` of the day is missing, MATLAB when the first one is.
- In a complete file (§4.10) the skipped rows are days 2 to 14, before the first processed day, where the starting capital is the right figure. Revision 7 said that with finite prices no other day is skipped. That was too strong (§4.10).
- Outside the reconciliation table the cases are handled by rule 7 of §4.10. That part is F-B12. It waits on its own confirmation under H-17, which an answer to question (a) or (b) does not give `[Z1]`. A session with `literal_input_status = unresolved`, a day skipped after the first processed day, and a session absent other than by a verified market fact are unpriced. Rules 3 and 4 above then decide how the later sessions of the run count. No literal figure is changed, and none is replaced by the rule of this section.
- The Strategy A notebook files reproduce the notebooks, equity arithmetic included. They have no unpriced sessions of their own (§2.7), so this section changes nothing in them. How each notebook carries equity was read for revision 9 (DIRECT; static reading, nothing was run) `[Z2]`. Each sets the first row's equity to the starting capital and loops from the second day of the file. A day with a trade writes the previous row's equity plus the day's net result. Every no-trade branch copies the previous row's equity forward. Neither notebook restarts from the starting capital. A calendar session absent from the file has no row, so the next day reads the last row present.

**Companion analysis: fixed reference equity.** Listed here so that it cannot appear later unregistered. It is not registered unless your answer to H-17 registers it.
- Parameter `equity_rule`. The value of record is `compound`, the rule above. The companion is `fre`.
- Under `fre` every session is sized from the constant `A_ref = A_0`. Equity is not compounded. A session's return is its net profit or loss over `A_ref`.
- One session's result then never enters another session's size, so an unpriced session leaves the later sessions priced.
- By the table above, a session's return under `fre` differs from its return in the compounding file only through the rounding of the share count, and in a code file through the minimum commission (INFERENCE; nothing was run). The dollar path and the equity curve are different, because nothing is compounded.
- It is a different simulation from the papers'. Its share counts differ from the compounding file's as soon as equity has moved away from `A_0`. No output of it is reported as the result of the original strategy, and none fills a cell of the compounding file.
- If registered: class `sensitivity` (§0.1), one trial-ledger row for each file it is run on, and its own completeness class under VAL §8.5. An unpriced session still makes its cell `incomplete`.

**What is recorded.** `equity_status` once per session and on every order row, with `A` when it is known; the flag `equity_unknown`; and `equity_rule` (ARCH §6). `equity_rule` and `A_0` are written in the specification file, so the spec hash in the trial ledger covers them.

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
| F-A10 | Early closes | Calendar close | Paper silent. That it traded on every session is an inference from its count of 1,795, below `[AD2]` |
| F-A11 | Minimum stop distance | **None** | Not in the paper or either notebook |
| F-A12 | Price adjustment `[AD2]` | As-traded (unadjusted) one-minute bars | Paper silent: its Table 1 (p.6) and the text beside it name the data source and say nothing about splits. Both notebooks ask for unadjusted one-minute bars. Figure 6 (p.12) suggests split-adjusted TQQQ prices (§1.2) |

Points the table left unstated, added in revision 9 `[Z2]`:
- *Losses and gains beyond the level.* The paper says of its daily results that the largest loss was capped at −1R, a little more with commissions, and that gains were capped at 10R (p.8, DIRECT). Read literally, that is an exit at the stop or the target level. F-A5 and F-A7 price a bar that opens beyond the level at that bar's open, so a loss can exceed 1R and a gain can exceed 10R. Their basis is the two notebooks, and neither is the paper's code (§1.3). How the paper's own backtest priced such a bar is not stated: SOURCE LIMITATION. Two of its figures bear on the point and do not settle it `[AD1]`. In Figure 3 (QQQ, p.8) 673 days end in a full stop-out, and one day goes to −2R or beyond. By its place on the axis it is about the 1,057th; if the axis counts sessions, that is 16 March 2020. In Figure 6 (TQQQ, p.12) one day is at about −1.5R, about 24 December 2019. No gain in either figure is above 10R. One such day in each figure rules out an exit exactly at the level on every trade. An overshoot of a cent or two is smaller than one pixel, so the figures do not confirm F-A5 either. (Measured on the rendered pages: INFERENCE.) F-A5 and F-A7 are kept. A fill at the level is the alternative. It is not registered. The R3 reconciliation counts the exits that F-A5 and F-A7 price away from the level, so the size of the difference is known.
- *Three readings in the block above are fill-ins.* The share count is rounded down: the paper's formula takes the integer part (`int`, p.5), which is the same thing for a positive number. The first session of the sample is traded; both notebooks skip theirs. The exit scan reads one-minute bars and includes the entry bar. None of the three is stated on p.5.
- *1,795.* The paper gives 1,795 as its number of trades (p.8). A calendar count of the sample's sessions gives the same number (INFERENCE). That is why F-A10 reads it as a trade on every session. A run of the stated rules should show fewer trades. A first candle that closes where it opened opens no position (p.5), and halts covered opening minutes on 9 and 16 March 2020 (§6 item 25). A small shortfall is expected and is not an error `[AD2]`.
- *A bar missing after the entry.* §2.6 was written for the `-exec` files. Until revision 9 no rule said what a paper file does when a bar is missing during the exit scan or at the last regular bar. The provisional rule is in §2.6 (FILL-IN F-AX6), pending your decision H-18.

### 1.2 `A2-paper` (both target variants)

Identical rules, written out in full in its own file, with every price from TQQQ's own one-minute bars, including the direction. The 4× cap is kept because the paper used it. As-traded prices (FILL-IN F-A12 `[AD2]`); splits handled through a corporate-action table (five forward splits fall in or after the sample; dates are relayed and must be confirmed from ProShares before freezing).

**A possible cause of a difference `[AD2]`.** The paper does not say which TQQQ prices it used. In its Figure 6 (p.12) the full stop-outs run past −1R by more in 2016 than in later years. A commission fixed in dollars a share has that effect when the share price is low, which is what split-adjusted TQQQ prices of 2016 are. That is an INFERENCE from a figure, and nothing was run to test it. If it is right, a run on as-traded prices pays less commission in the early years and could end up to about a fifth higher than the paper's result (rough estimate). VAL §4 lists it among the causes. F-A12 is kept.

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

Read again for revision 9 `[Z2]` (DIRECT; static reading, nothing was run):
- *Levels are rebuilt from a ratio.* Both notebooks compute `stop = abs(low / entry − 1)` for a long and then `stop_price = entry * (1 − stop)` and `target_price = entry * (1 + target_R * stop)`, in double-precision arithmetic. The rebuilt level can differ from the decimal level in the last binary digit: with an entry of 100 and a low of 99 the coded target is 110.00000000000001 (arithmetic checked for this revision; no strategy code was run). A notebook file reproduces these expressions in doubles, in the coded order. A high exactly at the decimal target can therefore fail the 2026 notebook's touch test. Fixtures for notebook files state each level as the coded expression gives it (VAL A-8).
- *Text against code in the 2026 notebook.* Its description says there is no profit target. Its code sets `target_R_HL = 10`. The code governs for `A-nb2026`.
- *What the 2025 notebook says of itself.* It says it was written to replicate the original MATLAB code (AUTHOR). This package has not verified that.
- *Their Sharpe ratio.* Both compute the mean daily return over the population standard deviation (`ddof=0`), times √252. The 2025 notebook subtracts a risk-free term first and sets that rate to 0, so its figure is what it would be without the term `[AD1]`. The 2026 notebook has no such term. VAL §8.1 says how this package reports beside it `[Z4]`.
- *Samples, vendors and a second mode `[AD2]`.* The 2025 notebook runs from 1 January 2016 to 21 February 2025 on Polygon bars, the 2026 notebook from 1 January 2016 to 20 April 2026 on Alpaca bars. The 2026 notebook also runs a second mode: a stop of 5% of the 14-day average true range, and no target (cell 16). `A-nb2026` covers the first mode only, with the stop at the end of the opening range and the target at ten times its distance. A curve or a table of the second mode is not a target for it.

### 1.4 Replication targets (AUTHOR)

| | QQQ | TQQQ |
|---|---|---|
| End value from $25,000 | $192,806 (p.6) | — |
| Table 2 total return | 676% (the dollar figure implies 671%) | 1,484% |
| Volatility, Sharpe, max drawdown | 29%, 1.13, 22% | 39%, 1.19, 28% |
| Trades, win rate | 1,795, 24% | — |
| Mean result | 0.13 `R_budget` | 0.18 `R_budget` |

An exact match is not expected: the original Interactive Brokers data is unavailable and the authors' own vendor runs differ widely.

Further points read from the paper for revision 9 `[Z7]` (DIRECT):
- The text and Table 2 do not agree everywhere. The text gives a total return of 675% (pp.6, 14), a Sharpe ratio of 1.12 and a yearly return of 31% for QQQ (p.8) and 46% for TQQQ (p.11). Table 2 (p.13) gives 676%, 1.13, and a yearly return of 33% and 48%, which are the figures the text gives for the annualised alpha. The table figures stay the targets. The text figures are recorded so that a match to either is recognised.
- Secondary targets: 51% of the 1,795 trades were long (p.8); the leverage cap held the exposure below the 1% size on about 60% of QQQ trades (p.10) and on about 10% of TQQQ days (p.11).
- 0.13 and 0.18 are net of the paper's commission, which is its only cost.

**The 2025 notebook's own published results `[AD2]`** (AUTHOR; read from the saved copy of its article page). They are the only published figures for `A-nb2025`: 1 January 2016 to 21 February 2025, Polygon bars, no target.

| Final equity from $25,000 | Total return | Return a year | Volatility | Sharpe ratio | Maximum drawdown |
|---|---|---|---|---|---|
| $606,941.49 | 2,327.77% | 41.90% | 39.90% | 1.067 | −37.09% |

| Year | 2016 | 2017 | 2018 | 2019 | 2020 | 2021 | 2022 | 2023 | 2024 | 2025, to 21 February |
|---|---|---|---|---|---|---|---|---|---|---|
| Return, % | 92.20 | 11.55 | 89.84 | 50.16 | 12.85 | 44.14 | 32.63 | 13.12 | 33.16 | 22.23 |

Only the returns of 2016 to 2022 lie wholly inside window W1, which ends on 17 February 2023. The totals do not. Those seven years compound to about 1,219% (my multiplication of rounded figures).

### 1.5 Two R units

| Name | Definition | Use |
|---|---|---|
| `R_budget` | `(A_today − A) / (0.01 · A)` | The paper's unit (p.8, where daily results are normalised by `$R`; that this is 1% of the equity at the previous close follows from the sizing rule and is INFERENCE `[Z7]`). Used for comparison with 0.13 and 0.18 and for power calculations |
| `R_stop` | `( d·(P_exit − P_fill) − costs per share ) / R_real` | Per-trade diagnostic. Undefined when `R_real ≤ 0` |

They coincide, up to the rounding of the share count, only when the leverage cap does not bind `[Z7]`. The cap changes `R_budget`: where it binds, the position is smaller than 1% of equity at risk, and so are the gain and the loss in this unit. A mean in `R_budget` from an `-exec` file, whose cap differs from the paper's 4, is therefore not comparable with the paper's 0.13 and 0.18 `[AD2]`. No document in this package uses a bare "R".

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
- The 60-second bound belongs to the model; it is not a measurement. A feed that delivers the 09:34 bar 60 seconds late or more cannot run `E1` `[Z7]`, and a 15-minute-delayed feed cannot run any of these levels live.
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
- `A` has a value only while `equity_status = known`. When it has none, no `N` is formed and §0.3 applies `[U3]`.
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
- The trade stands and is kept in the trade ledger. `R_real = d · (P_fill − S)` is recorded and is zero or negative. `P_fill` is the fill reference price of the entry level, `O_e` of §5.2, before `s_in` and `I` are added. It is the same in every use below `[Z2]`.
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
- **`SX-adv` can be the entry's own print `[AB1]`.** When bar `b` opens at its own low (its high, for a short) and `O[b+1]` is not worse, the formula returns `O[b]`, which is the entry's price. That conflicts with "The entry print is never used as the exit price" above and with VAL A-16. It is not resolved and waits for your answer (DEC, point IC-93). Until then the formula stands, provisionally. `SX-next`, the result of record, is not touched.
- The trade is flagged `filled_through_stop`, counted in P&L and `R_budget`, and excluded from `R_stop` statistics. Every result table reports the number of such trades, their share of the net result, and the net result under `SX-next` and under `SX-adv`. If the two differ in sign, the summary says so.
- The reconciliation review of 26 December asked for these trades to be rejected. That version is recorded as a non-causal alternative and is not used.

**Risk fields on every trade.** `P_ref`, `R_plan`, `N`, entry level, `P_fill`, `R_real`, realised account risk at the stop `N · (R_real + s_in + I + s_stop + 2c + f) / A`, which is the modelled net loss of a stop exit at `S` over `A` under §5.2, with `f` charged once, on the sale `[Z2]`, which rule set the size (risk or cap), exit type, `stop_exit_ref`, `R_budget`, `R_stop`.

**Target.** Resting limit at `T = P_fill + 10 · d · R_real` when `R_real > 0`. Filled at `T` only if a bar trades through `T` by at least one tick. A bar opening beyond `T` still fills at `T`. The scan starts at the fill bar, as for the stop `[Z2]`.

**Stop.** Stop-market order at `S`, resting from the fill. Scan starts at the fill bar. It triggers in the first bar that trades at or through `S`: long `L[b] ≤ S`, short `H[b] ≥ S`. That is the test of §1.1 and of the order type; §2.3 had left it unwritten. The price is in §5.2 `[Z2]`. When the fill itself is at or beyond `S`, the paragraph above applies instead `[C2]`.

**Same bar reaches both.** Stop first; flag `ambiguous_bar`.

**End of day.** Scheduled market exit. Reference `C` of the last regular bar, labelled `scheduled_exit_approx`. Pre-declared sensitivity: `O` of the last regular bar.

**Participation.** No volume-based sizing. Realised participation `N / V[fill bar]` is reported afterwards and never feeds back. In the account-size stress only, a cap may use the median volume of the same minute over the previous 20 sessions.

**Short side.** This rule is a choice of this project (FILL-IN F-AX7 `[AD2]`): the paper trades both sides (pp.4, 8) and says nothing about restrictions. Strategy B has the opposite default (F-BX5, §4.6). Neither choice has been put to you before; the question is `SSR` in DEC. Sessions under a short-sale price restriction are flagged from a rule fixed before the run (default: no short entry that session; sensitivity: entry taken). The flag counts for a session only if it could be known at the decision: the restriction was carried over from the previous session, or it was triggered in the current session at a time that, with `δ_feed` added, is not later than `decision_ts`. A restriction triggered after the decision does not remove an entry already decided. A session in which the default sends no short order is a zero-return day with flag `short_restriction` `[Z2]`. Locate availability is assumed and flagged as unverified.

### 2.4 `A2-exec` differences that matter

- Cost in cents is a larger fraction of the stop distance than on QQQ; the cost grid is the primary outcome.
- The authors report a direction flip from a two-cent difference in the first bar's open between vendors (AUTHOR, relayed from an earlier pass; the page was not read again for revision 9, so NOT VERIFIED here `[Z7]`).
- Under any cap near 1.33×, the cap rather than the 1% rule sets the size on most days (INFERENCE), so the file reports which rule set each size.

### 2.5 A missing bar at a fill reference `[D3]`

This replaces the provisional rule of revision 1. It applies to every `-exec` file, A and B, wherever a rule prices an order at a bar's open: the entry levels, Strategy B's position changes, and the exit after a fill at or beyond the stop. Paper and notebook files are unchanged. The one exception is a paper file under `paper_gap_rule` (§2.6): where §2.6 sends a decision or an exit of a paper file to this section, it is handled as this section says `[Z2]`.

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
- That holds whether or not the fill-reference bar exists. A halt known at the decision that ends before the fill-reference minute still sends no opening order, with the result of the first row of the opening-order table below (VAL A-53) `[Z2]`. "Known at the decision" is tested at `decision_ts`, which depends on the declared `δ_feed` and `δ_wait`. A declaration can therefore change whether an order is sent. It never changes a proxy price (§2.1) `[Z2]`.
- `lifetime_rule` is written in the specification file, so the spec hash in the trial ledger covers it `[Z6]`.

**The two sensitivities override the expiry `[J2]`.** `SG-reopen` and `SG-nextbar` do not price the order of record differently. Each replaces F-AX3 with a longer lifetime, so each is a different order instruction: an order left working after the fill-reference minute.

| Sensitivity | `lifetime_rule` | Extended `entry_expiry_ts` | Proxy price |
|---|---|---|---|
| `SG-reopen` | `SG-reopen` | End of the first bar after the recorded resumption, same session only. If trading does not resume in the session there is no fill | Open of that bar |
| `SG-nextbar` | `SG-nextbar` | End of the next bar that exists, same session only. If no later bar exists there is no fill | Open of that bar |

- The specification of record always carries `lifetime_rule = F-AX3`. A sensitivity never changes the result of record.
- Every order row in the event ledger carries `lifetime_rule` and the `entry_expiry_ts` that rule gives (ARCH §6). Every trial-ledger row carries the same `lifetime_rule` (VAL §8.4).
- Direction, stop and size are not recomputed for the later price. A sensitivity fill at or beyond the stop is treated as in §2.3.
- Both prices are bar-open proxies, as in §2.1.
- **A fill that leaves no later bar for the exit `[AB1]`.** The bar that an extended order fills in can be the last one of the session, or, in a Strategy B paper file, the one whose close is the next decision price. The exit is then priced at the close of the entry's own bar, which VAL §3, assertion 7, forbids. The conflict is not resolved (DEC, point IC-83, cases 7b and 7c). Assertion 7 lets these two cases through under exact conditions, provisionally. Under `F-AX3` neither can occur. In Strategy A this is about the scheduled exit only. A stop or a target that the bar reached, and a fill at or beyond the stop, come first (§1.1, §2.3). A one-minute bar does not say how many trades it held. Its open and its close can be one print or two, so neither case shows that the exit was a different print from the entry `[AC1]`.
- Closing orders never expire, so they need no override.

**Opening orders.**

| Case | Order | What the engine may infer | Result of record | Sensitivity |
|---|---|---|---|---|
| `G-halt`, known at the decision | Not sent (F-AX3). The halt notice is an input like any other, with its own `data_available_ts` (recorded halt start plus the declared `δ_feed`), and counts as known only if that is at or before `decision_ts` | That trading was halted and that the strategy could have known | No trade; zero return; `no_order_halt`; counted | None |
| `G-halt`, not known at the decision: the halt begins later, or its notice arrives later | Sent | That an order was sent and no eligible print exists in its lifetime. Not whether it executed before the halt, was held, or was cancelled | No return recorded; `execution_unobservable`; reported separately | `SG-reopen`: extended lifetime; fill at the open of the first bar after the recorded resumption, same session only `[J2]` |
| `G-notrade` | Sent; live through the fill-reference minute; cancelled at expiry | That no qualifying trade printed. Not that a real market order would have gone unfilled: it would execute against the quote, at a price bars do not show | No modelled fill; zero return; `entry_expired_no_print`; counted; reported separately. Pending your decision H-12 `[J4]` | `SG-nextbar`: extended lifetime; fill at the open of the next bar that exists `[J2]` |
| `G-data` | Sent | Nothing about the market | No return recorded; `data_quality_unresolved`; reported separately. The next observed bar's open is not treated as the first executable price | None |

**When a halt ends `[AB1]`.** The first row gives the notice that a halt has begun its own `data_available_ts`. It says nothing about the notice that trading has resumed. The prototype takes the recorded resumption time with no delay, provisionally, so an order can be sent before the strategy could have heard that trading resumed. VAL §3, assertion 6, can be read as forbidding that. The point waits for your answer (DEC, point IC-17).

The zero in the `G-notrade` row is a convention of the modelled order, which found no proxy price inside its lifetime. It is not an observation that a real order went unfilled. Here this register enters a return for a session whose real outcome is unknown, which is why it is a pending decision (H-12). A second such case, found in revision 4, was a no-trade day caused by a data gap in an opening bar. §2.7 removes it `[P2]`. The decision is recorded with "no return recorded" among the alternatives `[J4]`.

Parameter `notrade_record` `[Z5]`. The three results of record that H-12 chooses between now have names: `zero_no_fill`, the default in the table above; `nextbar_fill`, the `SG-nextbar` fill as the result of record; and `unpriced`, no return recorded. Under `nextbar_fill` the order of record for that session carries `lifetime_rule = SG-nextbar` and its extended `entry_expiry_ts`. The statement above, that the specification of record always carries `F-AX3`, describes the other two settings. Fixture A-31 already states the expected output of each. The setting is written in the specification file.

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

**Data quality.** VAL gate R2 already requires that no gap in the sample is unexplained. A `G-data` gap whose cause is later confirmed as a vendor outage satisfies R2 but stays unpriced: the market traded and the prices are missing. Only bars from a second licensed source can price it. Recovery from that source is attempted for every `G-data` gap in a regular session of the sample `[K3]`, before any strategy run and without regard to any result; a recovered session carries `recovered_second_source` (VAL §8.5) `[J3]`. What gate R2 does with a gap whose cause is never found is not settled here: question `R2-GAP` in DEC `[AD3]`.

**Scope.** This subsection covers fill references. A missing bar while a position is open, at a decision or at the scheduled exit is handled by §2.6 `[K3]`.

### 2.6 A missing bar while a position is open, or at a decision `[K3]`

Pending your decision H-14. Not approved. FILL-IN F-AX4 for Strategy A and F-BX1 for Strategy B. It applies to every `-exec` file. Notebook and code files are unchanged: they read the rows present.

**Paper files `[Z2]` `[Z3]`.** Pending your decision H-18. Not approved. FILL-IN F-AX6 for Strategy A and F-BX4 for Strategy B. Until revision 9 no rule said what a paper file does when a bar is missing after its entry: during the exit scan of Strategy A, at a decision or inside the VWAP sum of Strategy B, or at the last regular bar. §2.7 covers a paper file's opening bars only. The papers are silent. The notebooks and the listings read the rows that exist, which treats a missing bar as a minute in which nothing was reached. Provisional rule: the tables of this section apply to a paper file as they do to an `-exec` file. A price taken from a bar that exists is the paper file's own (the stop, target and last close of §1.1; `p[τ]` of §4.1) and stays `idealised`. A price or an order outcome that this section or §2.5 supplies in place of a missing bar is used as those sections give it, with their flag and fill class, and is not `idealised`. A row applies to a file only if the file reads what is missing: `B0-paper` reads no VWAP, so a bar that is only a VWAP input does not affect it and is logged. The rule is the text of these tables as they stand in revision 9. It does not wait for H-14, which is needed later, and a later answer to H-14 changes the paper files only if you say so. Parameter `paper_gap_rule`, with one defined setting, `as_exec`, written in the specification file. The alternatives are in DEC H-18. None is registered and none has a fixture output.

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

**When no bar exists after the entry's own `[AB1]`.** The latest existing bar is then the bar the entry was priced in, and the `G-notrade` row above takes the exit from it. VAL §3, assertion 7, forbids that. The two texts conflict. The conflict is not resolved and waits for your answer (DEC, "Points found while the prototype was built"). Until then the prototype follows the row above, provisionally, and assertion 7 lets the case through under the exact conditions of its case 7a. No approval is implied. In Strategy A the row is reached only while the position is still open: the entry was inside the stop, and the bar reached neither the stop nor the target (§1.1, §2.3). When the entry was at the bar's open, the bar does not show whether its open and its close are one print or two `[AC1]`.

**When a halt begins inside the last minute `[AB1]`.** The minute is covered only in part, so by the Principle above it is `G-notrade` if nothing printed in the rest of it. The halt is still in force at the close. The first two rows of the table then disagree. That is point IC-91 in the same section of DEC. It is not resolved either. The prototype goes by the class, provisionally. When something did print in that minute before the halt, its bar exists and the exit is the ordinary scheduled exit at its close, with the halt in force at the close here too. The question covers both halves.

**What happens to an affected session.**
- Recovery from a second licensed source is attempted first, for every `G-data` gap in a regular session of the sample, before any strategy run (VAL §8.5).
- A session left with no recorded return is unpriced, and the evaluation that contains it is `incomplete` (VAL §8.5).
- Every ledger row affected carries `gap_class` and `gap_context` (ARCH §6).
- Carried positions and carried prices are counted and listed in every result table.
- The sessions that follow an unpriced session in the same run are governed by §0.3 `[U3]`.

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
| `M-paper` | 4.00 | 4.00 | The papers' assumption. Paper files only. A fixed source figure, not a scenario that an `-exec` run can select `[AB2]` |
| `M-1x` | 1.00 | 1.00 | No leverage. Shorting still needs a margin account |
| `M-maint-ref` QQQ, SPY | 4.00 | 3.33 | **Maintenance-only reference ratio**: equity ÷ FINRA minimum maintenance rate (25% long, 30% short) |
| `M-maint-ref` TQQQ | 1.33 | 1.11 | Same, with 75% long and 90% short for a 3× fund |
| `M-broker-written` | from the broker | from the broker | Unset until a broker, legal entity and account type are named and its schedule is in writing |

What `M-maint-ref` is (rule text DIRECT; arithmetic INFERENCE): the largest single position that creates no intraday margin deficit under FINRA Rule 4210(d)(2) at the minimum maintenance rates, in an all-cash account with no other positions and no house add-on. Above it, the member firm must determine a deficit and require it to be met; closing the position the same day does not cancel it. It is **not** buying power, **not** a guaranteed limit, and a firm may set a lower one, block earlier, or still be on the pre-June-2026 regime.

Further limits on these ratios:
- The short figures assume the 30% rate exceeds the $5-per-share floor, which holds above about $16.67 a share at the 30% rate, and above about $5.56 at the 90% rate used for a 3× fund `[Z7]`. Whether that floor is scaled for leveraged funds was not found in any text read.
- The 75% and 90% rates for a 3× fund come from a FINRA interpretation, not the rule text.
- A position still open at the close is separately subject to initial margin (Regulation T: 50% long, 150% short). These strategies close every position the same day.
- `cap_d` limits the planned notional at the sizing price: `P_ref` in §2.3, `Oday` in §4.3. The notional at the fill reference can be higher, so the realised leverage can exceed `cap_d` by the move between the two prices. Every entry records its notional at the fill reference over `A` (ARCH §6, `notional_at_fill`). No buffer is applied. A buffer would be a new parameter and is not registered `[Z4]`.

Detail and sources are in `FINAL_RECONCILIATION_REPORT.md`, issue 1.

Provisional planning assumption, not an approval: executable results are shown under `M-1x` and `M-maint-ref` side by side. Nothing is labelled broker-feasible without `M-broker-written`.

**What `M-paper` is `[AB2]`.** It is listed in the table above for comparison. It is a figure the papers state, and it is written as a fixed cap of 4 in the files that reproduce a leveraged paper rule: the four Strategy A paper files and `B2-paper`. `B0-paper` and `B1-paper` trade the full notional and have no cap. It is not an answer to H-05, not an alternative within H-05, and not a level of the margin dimension in VAL §5. Until revision 10.1 the configuration register listed it as a defined alternative.

---

## 4. Strategy B — specifications

**Source.** SPY paper, version dated 22 September 2025, 43 PDF pages. Sample May 2007 to April 2024, IQFeed data (p.6). Formulas on pp.6, 7, 10, 13, 15 (rendered pages viewed, DIRECT). Public code: Python notebook (read cell by cell), MATLAB (page text), a third Python version (page text). The Python and MATLAB listings printed on the authors' pages were read again on 27 December 2026 for §4.9 and §4.10 (AGENT) `[Q3]`.

**What the public listings are `[Z3]`.** The paper says the authors shared the MATLAB and Python code used to backtest the strategy, and that users can change, among other things, its slippage assumption (p.30, AUTHOR). Neither listing read for this register has a slippage term, the two listings differ from each other (§4.10), and each differs from the paper's text (§4.4). The paper also says that on about 20% of days its backtest paid a lower commission because of a volume tier (p.24, AUTHOR); neither listing has a tier. So neither listing is shown to be the code behind the paper's tables: SOURCE LIMITATION. Matching a listing reconciles this package with that listing, not with the paper.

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
- Comparisons are strict: a close exactly on a band or on VWAP gives no signal (FILL-IN F-B3; the code uses strict comparisons). For a position already held, that has a different effect in each file `[Z3]`. In the code files and in `.code` the signal at that decision is 0, so the position is closed. In `B0-paper` the position is unchanged. In `B1-paper` and `.text` the stop test `p[τ] < long stop` is not met at equality, so the position is held.
- Twelve decisions a day. The paper says trading happens at HH:00 and HH:30 and that the first position is at 10:00 (pp.9, 21).
- Stops are checked only at decisions. This is the best-supported reading of the paper and not a settled fact `[AD2]`. For it: p.9 says that stop losses too can be triggered only at the half hours, though it says so of the base version; the worked examples exit at 14:00 and at 13:00 (pp.12, 13); in Figure 5(b) the price crosses VWAP some minutes before 13:00 and the sale is at 13:00; both listings do the same. Against it: the words "as soon as" on p.13. No file implements those words. A continuous stop would be a new hypothesis (§0.2).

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

`B1-code` is two files, `B1-code-py` and `B1-code-matlab` `[Z3]`. Both listings are printed with `sizing_type = "vol_target"`. Each `B1-code` file is its listing with that switch set to `full_notional`, the branch the MATLAB comment calls the initial version in the paper (AGENT; lines checked against the saved page copies). The position rule above is the same in both. The two files differ where the listings differ (§4.10): the test that skips a day, how `sigma_open` is formed, and how a share count exactly halfway between two integers is rounded. Until revision 9 the register held one `B1-code` ID and did not say which listing it reproduced. Each file now reproduces its own listing, as the two `B2-code` files already do. Nothing is chosen between them. Elsewhere in this package `B1-code` means both files.

**`B1-paper`** — band-only entry with the p.13 trailing stop:
```
Long stop  = max( UB, VWAP )      Short stop = min( LB, VWAP )
At each decision, in this order:
  1. If long and p[τ] < long stop → close.   If short and p[τ] > short stop → close.
  2. If flat and no position was closed at this decision in that direction:
       p[τ] > UB → open long ;  p[τ] < LB → open short.
```
The order of steps and the no-same-decision re-entry are FILL-IN F-B4.

**Price beyond the band and on the wrong side of VWAP `[AD1]`.** Until revision 10.1.3 this register said that the paper does not cover the case. It does, and its words and one of its figures point to different rules. The words describe entry on the band alone (p.9, and again p.36). Figure 5(b) (p.13; SPY, 20 January 2022) shows the case itself. At 13:30 the price, about 455.6, is above the upper band, about 455.2, and below VWAP, about 456.6. The figure shows no new order, and the text calls the day a break-even trade. The levels are read off the rendered figure. The paper does not explain why no order follows. For a flat position in that state there are three readings:

| Reading | At 13:30 | The words, pp.9 and 36 | Figure 5(b) | Public listings | State |
|---|---|---|---|---|---|
| Entry on the band alone, with F-B4: `B1-paper`, `B2-paper`, `.text` | Buys, and sells at the next decision | Fits | Does not fit | Neither | Built. H-06 is open |
| Entry beyond the band and beyond VWAP: `B1-code`, `B2-code`, `.code` | No order | Does not fit | Fits | Both | Built. H-06 is open |
| No new entry on a side after a stop-out there until the price has been back inside the Noise Area | No order | Fits | Fits | Neither | Unregistered, not built, no fixture |

`B1-paper` stays the first reading. Under it the position alternates between long and flat every half hour while the state persists. The count of such decisions is reported. `B1-code` never enters in that state. No reading is chosen here. The question is H-06.

### 4.3 Sizing

| Spec | Shares | Source |
|---|---|---|
| `B0-paper`, `B1-paper` | `floor( A / Oday )` | p.10, floor brackets visible on the rendered page |
| `B1-code-py`, `B1-code-matlab` | `round( A / Oday )` | The `full_notional` branch of each listing: `shares = round(previous_aum / open_price)`; `shares = round(strat.AUM(d-1)/open,0);` `[Z3]` |
| `B2-paper` | `floor( A · min(4, 0.02 / σd) / Oday )`, `σd` = sample standard deviation (divisor 13) of the 14 daily returns ending at `t−1` | p.15 |
| `B2-code-matlab` | `round(…)`, 15 returns ending at `t−1`, divisor 14 | MATLAB |
| `B2-code-py` | `round(…)`, 14 returns ending at `t−2`, divisor 13 | Python cell 7 L48–49 |

Daily return, paper and `-exec` files: the daily close over the daily close of the previous calendar session, unadjusted `[U1]`. Every row of the table needs `A`; when `equity_status = unknown` no share count is formed (§0.3) `[U3]`. Code files: the close of the last bar present that day over the same on the previous day present in the file. Each window, the closes it needs and what happens when one is missing are in §4.9 and §4.10 `[Q2]` `[Q3]`.

### 4.4 Paper against code, point by point

| Point | Paper files | Code files |
|---|---|---|
| Window length | Exactly 14 observations; which sessions supply them is `window_rule`, §4.5 `[Z7]` | 14, but 13 on the first tradable day (Python cell 7 L59–60) |
| Missing minute in the window | By cause, §4.5 (FILL-IN F-B2) `[Q1]` | The next older row for that minute is used, whatever the cause, with no record (same lines; MATLAB the same). The session's inputs are audited under §4.10 `[Q3]` |
| Undefined daily volatility | Undefined by rule: no trade (FILL-IN F-B5). Unknown because of a data gap: no recorded return if a position would be opened, §4.9 `[Q2]` | 4× (Python cell 9 L64–65; MATLAB through `min`). With finite prices in every kept row, this branch is reached only on the 15th and 16th days of a file. An absent bar or day never triggers it; a value that is not finite in a kept row can (§4.10) `[Q3]` |
| Missing 09:30 bar | No trading that session (FILL-IN F-B1). Recorded by cause, §2.7 `[P2]` | First available bar's open is used (cell 7 L41) |
| Previous close missing or invalid | §4.8 (FILL-IN F-B9) `[P1]` | The close of the last bar present on the previous day present in the file. There is no calendar and no test for 15:59, so an earlier bar or an earlier day is used with no record. Kept as coded; the session's inputs are audited under §4.10 `[Q3]` |
| Commission | $0.0035 a share, per order (p.10) | Same, with a $0.35 minimum per order |
| Slippage | $0.001 a share, per order (p.10) | None |
| A reversal | Two orders (FILL-IN F-B6) | Two |
| Fill | `p[τ]`, the decision bar's own close (FILL-IN F-B13, from the listings). The paper states no fill price for its backtest, and measures its own test orders against the open of minute HH:MM (p.25) `[AD2]` | Same |
| Early closes | Calendar close; last decision is the last half-hour at least one bar before it (FILL-IN F-B7) | None; any bars a vendor reports after the close are used |
| Price exactly on a band or on VWAP, with a position held `[Z3]` | `B0-paper`: unchanged. `B1-paper`: held, because its stop test is strict | The signal is 0, so the position is closed |
| A bar missing inside session `t`, after the 09:30 bar `[Z3]` | No rule before revision 9. Provisional: by cause, as §2.6 (FILL-IN F-BX4, pending H-18) | The row does not exist. At a decision minute no decision is taken and the position stands. Elsewhere the one-row lag and the price difference run across the gap. The session's inputs are audited under §4.10 |

Strategy B fill-ins, in one place `[Z7]`. F-BX1 and F-BX2 are written in §2.6 and §2.7 and are listed here by reference:

| # | Point | Rule used |
|---|---|---|
| F-B1 | 09:30 bar missing | No trading that session. Recorded by cause, §2.7 `[P2]` |
| F-B2 | Value missing from the 14-session window | By cause; declared parameter `window_rule`, §4.5 `[Q1]` |
| F-B3 | Price exactly on a band or on VWAP | No signal |
| F-B4 | Order of operations in `B1-paper` | Exit check first; no same-direction re-entry at that decision. What the paper shows for a price beyond the band and on the wrong side of VWAP is in §4.2 `[AD1]` |
| F-B5 | Daily volatility undefined by rule | No trade. Volatility that is unknown because of a data gap is a different case, §4.9 `[Q2]` |
| F-B6 | Reversal | Two orders, two commissions |
| F-B7 | Early close | Calendar close; last decision at least one bar before it |
| F-B8 | VWAP price | Typical price (high + low + close) ÷ 3, as in the code |
| F-B9 | Previous-session close missing, invalid, or after an early close | §4.8 `[P1]` |
| F-B10 | A close missing from the daily-volatility window of `B2` | By cause; its own parameter `vol_window_rule`, with one registered setting, `V-consecutive`: 14 returns, each between two consecutive calendar sessions, §4.9 `[Q2]` `[U1]` |
| F-B11 | An open position at a decision whose band is undefined by a market fact. `W-strict` only | Parameter `strict_undefined_action`; stated treatment `exit`, §4.5 `[U2]` |
| F-B12 | Code files only. How a session counts outside the reconciliation table: a processed day with unresolved inputs, a day the listing skips, a session absent from the file | Literal figures unchanged. A day skipped after the first processed day has no recorded return; rules 3 and 4 of §0.3 decide the later sessions, §4.10 rule 7 `[Y1]`. Pending the separate F-B12 confirmation under H-17 `[Z1]` |
| F-B13 | Paper files: the fill price `[AD2]` | The decision bar's own close, as in both listings. The paper states none. The difference from the open of the next bar has no known sign |
| F-B14 | Paper files: price adjustment `[AD2]` | As-traded (unadjusted) bars. The paper does not say whether its prices were adjusted. Both listings ask for unadjusted bars |
| F-BX3 | A code file's literal result when one of its inputs is unknown | Kept as coded; the session counts as unpriced, §4.10 `[Q3]` |
| F-BX1 | `-exec` files: a bar missing at a decision, in the VWAP sum or at the scheduled exit | By cause, §2.6. Pending H-14 `[K3]` |
| F-BX2 | Paper and `-exec` files: how a session with a missing 09:30 bar is recorded | By cause, §2.7. Pending H-15 `[P2]` |
| F-BX4 | Paper files: a bar missing inside the session, after the 09:30 bar | By cause, as §2.6. Pending H-18 `[Z3]` |
| F-BX5 | `-exec` files: a known short-sale restriction `[AD2]` | Short orders are sent, and the restriction flag has no effect (IC-35 in folder 07). Strategy A has the opposite default, F-AX7 (§2.3). Question `SSR` in DEC |

### 4.5 The 14-session window when a value is missing `[Q1]`

Pending your decision H-07, part (a). Not approved. FILL-IN F-B2. With §4.9 and §4.10 it closes item 16 of §6. It applies to every paper and `-exec` B file. Code files follow §4.10.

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

**The two settings.** Parameter `window_rule`, written in the specification file `[Z6]`. The default is `W-substitute`. `W-strict` is the pre-declared `sensitivity` for every paper and `-exec` B file, as before. The parameter governs the band window only. The daily-volatility window of `B2` has its own rule (§4.9) `[U1]`.

| Setting | Rule | Window status |
|---|---|---|
| `W-substitute` | Scan the calendar sessions backward from `t − 1`. A value takes the next slot. A market-fact absence is passed over and recorded. An `unknown` observation stops the scan. The scan ends when 14 slots are filled | Tested in this order. `insufficient_history` if fewer than 14 observations between `history_start` and `t − 1` are values or `unknown`. `unresolved` if the scan stopped at an `unknown` observation. `substituted` if a session was passed over. `complete` otherwise |
| `W-strict` | The 14 calendar sessions immediately before `t`, and no others. The band is defined only if all 14 are values | Tested in this order. `insufficient_history` if fewer than 14 calendar sessions lie between `history_start` and `t − 1`. `undefined_market_fact` if any of the 14 is a market-fact absence. `unresolved` if any is `unknown`. `complete` otherwise |
| `W-partial` | Average what exists, minimum 13 | Not used; listed so it cannot appear later unregistered |

- Under `W-substitute` an `unknown` observation is never passed over, and no older session is taken in its place. One that is older than the fourteenth slot is never reached and has no effect.
- Under `W-strict` a verified market-fact absence decides the outcome even when another of the 14 is `unknown`. The band would be undefined with complete data too.
- `undefined_market_fact` is a known outcome, and the session is priced. No position is opened at that decision. What the file does with a position that is already open is a rule of its own, stated below under *A decision with no band* `[U2]`.
- `insufficient_history` marks warm-up. A session in which any decision has that status is a warm-up session of that file. The file sends no order in it. The session is outside the file's evaluated sample: it enters no metric and is counted neither as priced nor as unpriced. A longer history would have formed the band, so a zero there would not be a fact about the market. For each minute, the count that defines the status never falls as `t` advances. A file that has left warm-up could return to it only at a minute that the earlier sessions did not decide at, after early closes that no real calendar has within one window; a fixture can construct it (INFERENCE) `[U4]`. §4.9 gives the history each file needs.

**A decision with no band (`W-strict` only) `[U2]`.** FILL-IN F-B11. Pending your decision H-07, part (c). Not approved.

Under `W-strict` the band at a decision can be undefined by a market fact while the file holds a position that it opened at an earlier decision of the same session. This is not a rare case. After an early close it happens at the five decisions from 13:30 on, in each of the next 14 sessions. Revision 6 said only that the file is "flat" at such a decision. That word carried a rule of its own: a forced exit that no source states.

*What the sources give.* The paper has no rule for a decision without a band. The three position rules of §4.2, read with an undefined band, do not agree with one another. `B0-paper` says "otherwise unchanged", which reads as holding. The stateless rule of `B1-code` gives zero, which is flat. The stop of `B1-paper`, `max(UB, VWAP)`, has no value. In the public code a comparison with a missing band is false, so the signal at that row is zero and the position is closed (§4.10; INFERENCE from the lines, nothing was run). That is what the code does with a band it could not form. It is not a rule the authors state. Any treatment here is therefore an assumption.

*What can still be evaluated.* In `B0`, nothing. In `B1-paper`, half of the stop: a long with `p[τ] < VWAP` is below `max(UB, VWAP)` whatever `UB` is, so that exit is certain. With `p[τ] ≥ VWAP` the stop depends on the band and cannot be evaluated. No entry can be evaluated in any file, because every entry needs a band.

Parameter `strict_undefined_action`. It is read only at a decision with `band_window_status = undefined_market_fact`. It is written in the specification file, so the spec hash in the trial ledger covers it.

| Setting | Flat at the decision | Long or short at the decision | Later decisions of the session |
|---|---|---|---|
| `exit`. The stated treatment of the `W-strict` sensitivity | No order. Flag `band_undefined_market_fact` | One closing order, sent and priced like any other closing order of that file (§4.2, §4.6, §2.5). No reversal. Flags `band_undefined_market_fact` and `closed_band_undefined` | A decision with a defined band is taken by the ordinary rules, starting from flat, and may open a position. A decision with an undefined band sends no order and carries `band_undefined_market_fact` |
| `hold`. The alternative. Not registered: the engine implements it so that fixtures B-49 and B-50 can state its output, and no run on market data uses it unless H-07 part (c) registers it `[Z5]` | No order. Flag `band_undefined_market_fact` | No order. No stop check and no entry check is made. The position is unchanged. Flags `band_undefined_market_fact` and `held_band_undefined` | The next decision with a defined band applies the ordinary rules to the position held. If none follows, the scheduled final exit closes it |

- Both settings are assumptions. `exit` removes exposure that the paper's rule might have kept. `hold` keeps exposure through decisions at which the paper's stop would have been checked. They are materially different. After an early close, `exit` ends the positions of each of the next 14 sessions at 13:30. `hold` leaves a position that is open at 13:00 without a stop check until the close.
- `exit` is the stated treatment for two reasons. It is what a stateless position rule gives, and what the public code does, when a band is missing. And it never carries a position past a decision at which the file cannot check its own stop.
- Evaluating the VWAP half of the stop alone was considered: close when price is beyond VWAP, otherwise hold. It is a third rule, defined for `B1-paper` only. It is not registered.
- The result of record is not affected. The default `W-substitute` never gives `undefined_market_fact`, because it draws on an older session. This parameter changes the `W-strict` sensitivity only. A complete window gives the same `σ` under both settings of `window_rule`. A `W-strict` run therefore differs from the default at these decisions, and at any decision where the older session that `W-substitute` draws on is itself `unknown` or lies before `history_start`.
- Under `exit`, if a closing order from an earlier decision is still working (§2.5), no second order is sent.
- The report of a `W-strict` run states how many decisions were closed or held under this rule.
- The session is priced under either setting. In `B1-paper` the no-re-entry rule of F-B4 concerns the same decision only. It does not prevent an entry at a later decision.

**An unresolved window.** `σ[t, m]` is unknown. A system holding the missing bar would have formed the band and may have traded on it. The decision that reads `σ[t, m]` cannot be evaluated, so the position's state from that decision is unknown, as in the `G-data` column of §2.6. Session `t` has no recorded return: `data_quality_unresolved`, `gap_context = band_window`. This holds whichever decision is affected, the last one included. It applies only where a decision of session `t` reads `σ[t, m]`. A session with no trading by a verified rule (§2.7, §4.8 case 5, F-B5 in §4.9), a warm-up session, and a decision bar at or after the session's own early close read no band and are not affected.

**Recovery comes first.** Recovery from the second licensed source is done at R2 for every `G-data` gap in a regular session, before any strategy run and never by reference to a result (VAL §8.5). It covers the warm-up sessions before the sample as well as the sample. The window is formed on the table as it stands after recovery. A recovered bar is used only from an unadjusted series with its own bar-convention proof. A gap that cannot be recovered leaves the observation `unknown`.

**How far one gap reaches.** One unrecovered `unknown` observation at decision bar `m` of session `s` leaves `σ[·, m]` unresolved for the 14 sessions after `s` under `W-substitute`, and for more than 14 if a market-fact absence falls among them. Under `W-strict` it is at most 14: a verified absence in the same window decides first. A data gap in bar 09:30 of `s` does this for all twelve decision bars. Each of those sessions that takes the decision is unpriced, and one of them makes the evaluation `incomplete` (VAL §8.5). These counts are the sessions a gap touches through the window. Through account equity it reaches every later session of the run (§0.3) `[U3]`.

**What is recorded.** At every decision: `window_rule`, `band_window_status`, the 14 source dates with the status and source of each, and every session passed over with its status; under `W-strict`, also `strict_undefined_action` `[U2]` (ARCH §6). The canonical data layer stores bars as delivered plus a table of missing bars; nothing is forward-filled there.

### 4.6 Executable B specifications

Signal reading:
- `.text` takes the `B1-paper` position rule and raw previous close.
- `.code` takes the `B1-code` position rule and the dividend-adjusted previous close.
- Everything else is common to both: a band window of 14 observations and never 13, with `window_rule` (§4.5) deciding which sessions supply them `[Z7]`, `floor`, the paper's daily-volatility window for B2, no trade when volatility is undefined by rule (§4.9) `[Q2]`, calendar session bounds.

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
- A position opened at one decision is filled at `τ + 1 min` and can first be closed at the next decision's fill, 30 minutes later. Under an extended order lifetime the opening order can fill later than that, and the next decision then follows sooner. No signal exit is priced in the bar of its own entry. A scheduled exit can be: the close of the entry's bar, in cases 7a and 7b of VAL §3, assertion 7. The two prices are then the open and the close of one bar, which can be one print or two (§2.5, §2.6) `[AC1]`. A reversal is two orders on the same side at the same reference; neither is the exit of the other's entry.
- If the fill-reference bar is missing, §2.5 applies. An order that opens a position follows the opening-order table; an order that closes one follows the closing-order table; a reversal is one of each `[D3]`.

The paper's own slippage figure compares the executed price with the open of minute HH:MM, for test orders sent a few milliseconds before that minute began (p.25, AUTHOR: about 1,000 orders, April 2024) `[Z7]`. That is evidence about SPY fills at the top of a minute at the authors' size; it is not independent and says nothing about QQQ or TQQQ at 09:35.

Other rules: every position change is a market order; a reversal is two orders; there are no resting stop orders; the final exit is a scheduled market exit as in §2.3; share count is fixed for the day from `A` and `Oday`, both known before the first decision; the leverage cap in B2 is `cap_d` from §3, so long and short share counts can differ. `cap_d` is applied at `Oday`; the notional at each fill reference over `A` is recorded (§3) `[Z4]`. A short order is sent also while a short-sale restriction is in force. That is a choice of this project (FILL-IN F-BX5) and the opposite of Strategy A's default (F-AX7, §2.3). The question is `SSR` in DEC `[AD2]`.

### 4.7 Replication targets (AUTHOR; Tables 1–4)

| | B0 | B1 | B2 |
|---|---|---|---|
| Total return | 178% | 380% | 1,985% |
| Sharpe | 0.61 | 1.24 | 1.33 |
| Max drawdown | 21% | 12% | 25% |
| Trades | 5,494 | 7,668 | 7,668 |

**What the paper's "trades" count `[AD1]`.** Almost certainly orders, and not round trips (INFERENCE; the paper does not say it). The paper traded on 2,620 days (Tables 5 and 6, pp.19–21), so 5,494 is 2.1 a day. `B0` can leave a position only by a reversal or at the close, so 2.1 a day fits one order in, one order out and now and then a reversal. As round trips it would need more than one full crossing of the Noise Area on an average day. Both listings count orders: every change of the position, the final exit included. A row of `trades` in this package is a round trip and stands for two orders. Beside 5,494 or 7,668 a correct run would show about half in round trips. Orders are therefore reported beside round trips, and the paper's figures are compared with the orders.

How the paper counted a reversal is unknown; both conventions are reported. Which of `B1-paper` and `B1-code` lands nearer 7,668 trades is evidence about what the authors ran, and no more than that `[Z7]`. Figure 5(b) is further evidence of the same kind, for one day (§4.2) `[AD1]`. It does not select the evaluation candidate.

**What the Python page prints `[Z3]`.** The Python page prints results for its own run: 9 May 2022 to 22 April 2024, unadjusted Polygon bars, `vol_target` sizing. Total return 79.0%, annualised return 35.8%, annualised volatility 13.0%, Sharpe ratio 2.42, hit rate 50.0%, maximum drawdown 6.0%, alpha 30.66%, beta 0.07 (AUTHOR; read from the saved copy of the page for revision 9). They are a reference for `B2-code-py` on that sample and vendor. They are not a pass mark: the data behind them cannot be assumed identical to any data held later. Figures the paper gives in its answers to readers' questions are for other samples and are not targets, with one exception `[AD1]`.

**The monthly table on p.31 `[AD1]`.** It gives the monthly returns of the strategy for May 2007 to April 2024, which is the paper's own sample. It is a comparison for `B2-paper`, and the only published one for a run that starts in 2016: the 100 months from January 2016 to April 2024 compound to about 359% (my calculation from rounded figures). It has a limit. All 204 months compound to about 2,010%, against the 1,985% of Table 3, which is more than rounding would normally explain. On the same page the paper's own 14-day setting has a total return of 2,108% and a Sharpe ratio of 1.35, where Table 3 gives 1,985% and 1.33. The answers may therefore rest on a slightly different run. `B0` and `B1` have no such table.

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
- An adjusted series. `PC_raw` always comes from the unadjusted series. The dividend step is applied once, to the raw value, from the corporate-action record. If an ex-dividend date has no dividend amount in that record, `PC` is undefined for `.code` only, as case 3. A code file does what the listings do: both treat a missing amount as zero and trade (`df['dividend'].fillna(0)`; a vector of zeros filled from the record). Its literal figure is kept, and the session has `literal_input_status = unresolved` under rule 2 of §4.10. Revision 8 said `PC` was undefined for code files as well, which contradicted rule 1 of §4.10 `[Z3]`.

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

Pending your decision H-07, part (b). Not approved. FILL-IN F-B10. F-B5 is kept for volatility that is undefined by rule. It applies to `B2-paper` and both `B2-exec` files. Code files follow §4.10.

**Three calculations, kept apart.**

| File | Daily returns used for session `t` | Closes needed | Divisor | Evidence |
|---|---|---|---|---|
| `B2-paper`, `B2-exec.text`, `B2-exec.code` | 14: `ret[t−1]` to `ret[t−14]` | 15: sessions `t−1` to `t−15` | 13 | p.15, DIRECT |
| `B2-code-matlab` | 15: the 15 days before `t` in the file | 16: the 16 days before `t` in the file | 14 | `std(spy_return(d-15:d-1))` under `d > 15`, 1-based, both ends included. AGENT, read again 27 December 2026 |
| `B2-code-py` | 14: days 2 to 15 before `t` in the file. The day before `t` is left out | 15: days 2 to 16 before `t` in the file | 13 | `spy_ret.iloc[d - 15:d - 1].std(skipna=False)` under `d > 14`, 0-based, end excluded. AGENT, read again 27 December 2026; DIRECT in the High pass |

The two code rows count days present in the data file, not calendar sessions (§4.10).

**The daily close, paper and `-exec` files.**
- `DC[s]`, the daily close of session `s`, is `PC_raw[s + 1]` of §4.8: the same bar, the same seven cases, the same `pc_status`. One definition of a session's close serves the bands and the volatility.
- `ret[s] = DC[s] / DC[s − 1] − 1`, where `s − 1` is the calendar session before `s`. Every return in the window covers exactly one session `[U1]`. The paper writes `ret` and does not define it (p.15), so close over previous close is part of the fill-in.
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

**The rule `[U1]`.** Parameter `vol_window_rule`. It is separate from `window_rule`, and one setting is registered: `V-consecutive`. It is written in the specification file, so the spec hash in the trial ledger covers it.

Revision 6 let `window_rule` govern this window as well. Under `W-substitute` it passed over a session with no close and took a return between the closes on either side of it. That return covers two sessions or more. It was then entered, unadjusted, among one-session returns in a figure the paper calls daily volatility. That treatment is withdrawn.

| Setting | Rule | Window status |
|---|---|---|
| `V-consecutive` | The 15 calendar sessions immediately before `t`, and no others. `σd` is defined only if all 15 closes are values. The 14 returns are then `ret[t − 1]` to `ret[t − 14]`, each between the closes of two consecutive calendar sessions | Tested in this order. `insufficient_history` if fewer than 15 calendar sessions lie between `history_start` and `t − 1`. `undefined_market_fact` if any of the 15 closes is a market-fact absence. `unresolved` if any is `unknown`. `complete` otherwise |
| `V-span` | The revision 6 default: pass over a session with no close and take the return between the neighbouring closes that are held, unadjusted | Not registered. Listed so it cannot appear later unregistered |
| `V-scaled` | As `V-span`, with each return divided by the square root of the number of sessions it covers | Not registered. Listed for the same reason |

Why `V-consecutive`:
- The paper indexes the returns by day, `ret[t − i]` for `i` from 1 to 14, and calls the result the daily volatility of SPY (p.15). Fourteen one-session returns is the only reading in which every term is what the formula names. The paper gives no rule for a session without a close.
- A return over `k` sessions is not a draw from the same distribution as a one-session return. The returns here are simple returns, so a two-session return is `(1 + r1)(1 + r2) − 1`. That is `r1 + r2 + r1·r2`, and not the sum `[Y2]`.
- Assume, as revision 7 did, that `r1` and `r2` are independent with the same variance `v`, and give them the same mean `m`. That is an assumption about a session in which nothing printed, and nothing here supports it. Revision 7 did not say that it also treated the two-session return as a sum and the mean as zero. Under the assumption the two-session return has mean `2m + m²` and variance exactly `2v(1 + m)² + v²`. For `k` sessions the variance is `((1 + m)² + v)^k − (1 + m)^(2k)`. Independence and equal first two moments are enough. Uncorrelated returns are not: the variance needs the expectation of `(1 + r1)²(1 + r2)²` to factor. No particular distribution is needed, and no zero mean. The variance equals `2v`, or `k·v`, only to first order: at zero mean and with every term in `v²` and above dropped `[Y2]`.
- A sample standard deviation over a mixture of the two horizons estimates neither. Take one such two-session return among the 14, the other 13 being one-session returns, all independent. The expected sample variance, with divisor 13, is exactly `[13v + 2v(1 + m)² + v² + (m + m²)²] / 14`. At zero mean that is `v(15 + v) / 14`. Its ratio to `v` is 15/14 to first order. The terms left out, each over 14, are `4m + 2m²`, `v`, and `(m + m²)² / v`. They are small when the daily mean and variance are small beside 1 and the mean is small beside the standard deviation. This register puts no figure on them: that would take data `[Y2]`.
- That is a statement about the expected sample variance. It is not the expected `σd`. The expected value of a square root lies below the square root of the expected value, and by how much depends on the shape of the return distribution, which this register does not assume. The expected leverage `0.02 / σd` is a different quantity again, and the cap makes it depend on the level of volatility. Revision 7 said `σd` would be "about 3.5% too high on average" and the leverage "about 3.4% too low". Those figures were `√(15/14)` and its reciprocal. They indicate the scale of the effect. They are not expected changes, and they are withdrawn as stated `[Y2]`.
- In any one window the error can be far larger and of either sign, because one observation carries two sessions' movement. No data was used for any of this (INFERENCE; algebra under the stated assumptions).
- The public code does form such a return when a whole day is absent from its file. A day's return is its last close over the last close of the previous day present, and the window counts rows (§4.10; INFERENCE from the lines, nothing was run). It does so because it keeps no calendar. The authors state no treatment. Code files keep that behaviour literally, with `literal_input_status`. It is not carried into a paper or `-exec` file.
- `V-scaled` would need the assumption that variance grows in proportion to the number of sessions, across a session in which nothing printed. The paper does not make it. For simple returns it holds only to first order, even when returns are independent `[Y2]`. The figure would also no longer be the paper's: the mean `μ` in the formula grows with `k` and not with its square root. It would be a `new_hypothesis` (§0.1).
- The band window is a different object. Each of its 14 observations is a move inside one session, from that session's open to minute `m`. Taking an older session in place of one that has no value at `m` changes which sessions are averaged. It leaves every observation the same kind of quantity. That is why `W-substitute` stays the default there and is not used here.

What follows from the rule:
- A weekend, a holiday or an announced closure is not a missing session. A return between two consecutive calendar sessions spans those days, as every daily return does. The session calendar decides which days are sessions: the exchange's own record of the days on which it opened for regular trading (DATA §2), and not the bars. A day on which the exchange did not open, whenever that was announced, is not a session. A day on which it opened and SPY did not print is a session with no close.
- `undefined_market_fact`: `σd` is undefined by rule. F-B5 applies: no trade in session `t`, zero return, flag `no_trade_vol_undefined`. No older close is drawn on.
- That outcome decides session `t` whatever else the session is missing. The file sends no order in it, so an unknown previous close (§4.8), a `G-data` opening bar (§2.7) or an unresolved band (§4.5) cannot change its result. This is the principle of §2.7: a system holding complete data would not have traded either. The session is a zero and is priced. A `B0` or `B1` file, which does not read `σd`, is not covered by this and follows its own rule.
- A close is absent on verified evidence in two cases only: no trade printed in the whole session (§4.8 case 5), or, under `pc_rule = strict`, the last bar is missing with a verified cause. Neither is expected to be common for SPY. That is an expectation and has not been checked against data (NOT VERIFIED).
- `insufficient_history`: session `t` is a warm-up session of the `B2` file, as in §4.5. The file sends no order, and the session is outside its evaluated sample. A longer history would have given a figure, so no zero is recorded as a result.
- If the 14 returns are all equal, `σd` is zero and the leverage term takes its cap. This is stated so that the case has one outcome.
- The `W-strict` sensitivity of §4.5 changes the band window only. A `B2` file run under it uses the same `σd`.

**An unresolved volatility window.** `σd` is unknown, so the share count is unknown.
- F-B5 is not applied. It is for volatility that no system could compute. Here a system holding the missing close would have computed it and may have traded.
- The 4× branch of the public code is not applied. It belongs to the code files and, there, to the first days of a data file (§4.10).
- If no position is opened in session `t`, the return is zero whatever the share count. That is the case when no signal fires, or when every opening order ends without a fill by a known result of §2.5. The session is priced, and `vol_window_status = unresolved` stays on its row.
- Otherwise session `t` has no recorded return: `data_quality_unresolved`, `gap_context = vol_window`.
- Recovery comes first, as in §4.5, under the two-source table of §4.8.

**How far one gap reaches.** One unrecovered `unknown` close at session `s` leaves `σd` unresolved for the 15 sessions after `s`: the windows of `s + 1` to `s + 15` hold that close. A close absent on verified evidence at `s` leaves `σd` undefined by rule for the same 15 sessions `[U1]`. A `B2` file does not trade in them, and each is a zero-return day, priced and listed. Session `s + 1` is already without a previous close for every B file by §4.8. Through account equity an unpriced session reaches every later session of the run (§0.3) `[U3]`.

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
- A market-fact absence inside the warm-up moves the `W-substitute` scan of the band window one session further back for each one. It does not extend the volatility window: a close absent on verified evidence among the 15 sessions before `t0` leaves `σd` undefined by rule at `t0` `[U1]`. An unrecovered data gap inside the warm-up leaves the sessions whose windows reach it unpriced (§4.5).
- The dates for the published sample are worked out in DATA §2.

### 4.10 Code files: the literal result and the status of its inputs `[Q3]`

Pending your decision H-07, part (a). Not approved. FILL-IN F-BX3. It applies to the four code files: `B1-code-py`, `B1-code-matlab`, `B2-code-py` and `B2-code-matlab` `[Z3]`.

**What the public code does.** Both listings were read again on 27 December 2026, as printed on the authors' pages (AGENT; static reading, nothing was run). The Python points agree with the notebook read in the High pass. The two were not compared line by line in this pass. For revision 7 both listings were read a third time, for the loop bounds, the array indices and the equity arithmetic set out below `[U4]`.

| Point | Python | MATLAB |
|---|---|---|
| Which days exist | `all_days = df['day'].unique()`: the dates with at least one kept bar. No calendar | `all_days = unique(spy_intra_data.day);` The same |
| A day's close, and the previous close | The close of the last bar kept that day (`['close'].iloc[-1]`). The previous day is the previous entry in that list | The same (`ohlc(idx(end), 4)` and `ohlc(idx_y(end), 4)`) |
| Band window | Rows grouped by minute of day, over rows that exist: `rolling(window=14, min_periods=13).mean()`, then a lag of one row | Rows found by minute of day: `movmean` over 14 rows with `'omitnan'`, the first 13 results blanked, then a lag of one row |
| Volatility window | §4.9 | §4.9 |
| Undefined volatility | `if math.isnan(spx_vol):` sizes at the leverage cap, 4× | `min(target_vol/spx_vol, max_leverage)`. MATLAB's `min` ignores a missing value, so 4× |
| A day is skipped `[Y1]` | Only if every row of the day has a missing `sigma_open`. The `continue` comes before the sizing, the result and the equity update | If the first row of the day has a missing `sigma_open`, whatever the other rows hold. The `continue` likewise comes before the sizing, the result and the equity update. The two tests are different |
| Equity `[U3]` `[Y1]` | Every row is given `AUM_0` and a missing return before the loop. A processed day is sized from the previous row and writes its own row at the end. A skipped day writes nothing, so its row keeps `AUM_0` | The same, with `strat.AUM(d-1)`. The lines are in the table of processed, skipped and absent sessions below |

What follows from those lines (INFERENCE; nothing was run):
- The code holds no information about why a bar or a day is absent. It does not distinguish `G-halt`, `G-notrade` and `G-data`, and this register does not claim that it does.
- An absent row for a minute is replaced by the next older row for that minute. An absent last bar is replaced by the last bar that exists that day. An absent day is replaced by the day before it: the daily return then spans two sessions, and both windows reach one day further back. That return enters the standard deviation unadjusted `[U1]`. The code records none of this.
- The first return of a file is never set, and the move of a file's first day is never computed. Volatility is therefore undefined on the first 16 days of a file. The Python column starts as missing (`df['spy_dvol'] = np.nan`). The independent reader of revision 7 reports that the MATLAB column is also created as missing (AGENT); `min` would return the cap either way. The High pass recorded the same two days from the notebook (its code table, rows 7 and 15, counting days from zero). The code does not trade on the first 14, so with finite prices in every kept row the 4× branch is reached on the 15th and 16th days and nowhere else. An absent bar or day never leads to it. It produces a different number.
- A value that is not a finite number, in a row the code keeps, is a different case. A missing close in a day's last bar gives a missing daily return. The standard deviation over a window that holds it is then missing in both languages, and the 4× branch is taken on every day whose window holds it. In the band, the average is formed from the 13 values that remain. Whether either loader drops such a row first is NOT VERIFIED.
- In the Python code, a day on which `sigma_open` is missing at some decision rows only is not skipped. The signal is zero at those rows and the position is flat until the next signal.

**The first 17 days of a complete file `[U4]`.** Day `k` is the `k`-th day present in the file. A complete file, here and in §0.3, has a bar at every regular minute of every day present and finite prices in every kept row `[Y1]`. For the last two columns `history_start` is day 1. Python counts `d` from 0 and its slices leave out the end; MATLAB counts `d` from 1 and its ranges include both ends.

| Day `k` | Python `d` | MATLAB `d` | Return of day `k` | Code `sigma_open` | Code trades | Python `spy_dvol` | MATLAB `spy_dvol` | Code size | Paper band, 14 sessions | `B2-paper` `σd` |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 0 | 1 | Never set | Missing | Not in the loop | Missing | Missing | — | Warm-up | Warm-up |
| 2 to 14 | 1 to 13 | 2 to 14 | Set | Missing | Skipped | Missing: guard false | Missing: guard false | — | Warm-up | Warm-up |
| 15 | 14 | 15 | Set | 13 observations: days 2 to 14 | Yes | Missing: `d > 14` is false | Missing: `d > 15` is false | 4× | Days 1 to 14 | Warm-up: 14 closes held |
| 16 | 15 | 16 | Set | 14: days 2 to 15 | Yes | Missing: `iloc[0:14]` holds day 1's unset return | Missing: `(1:15)` holds day 1's unset return | 4× | Days 2 to 15 | Closes of days 1 to 15; returns of days 2 to 15 |
| 17 | 16 | 17 | Set | 14: days 3 to 16 | Yes | `iloc[1:15]`: returns of days 2 to 15; closes of days 1 to 15 | `(2:16)`: returns of days 2 to 16; closes of days 1 to 16 | From `σd` | Days 3 to 16 | Closes of days 2 to 16; returns of days 3 to 16 |

The lines the table rests on (AGENT, read 27 December 2026 from the authors' pages; nothing was run):

| Step | Python | MATLAB |
|---|---|---|
| Day loop, both passes | `for d in range(1, len(all_days)):` | `for d = 2:length(all_days)` |
| Return array | `spy_ret = pd.Series(index=all_days, dtype=float)`: every entry starts missing | `spy_return = NaN(length(all_days), 1);` |
| Volatility | `if d > 14:` then `spy_ret.iloc[d - 15:d - 1].std(skipna=False)` | `if d > 15` then `std(spy_return(d-15:d-1))` |
| Band average | `rolling(window=14, min_periods=13).mean()` by minute of day, then `x.shift(1)` | `movmean(price, [window-1 0], 1, nanflag)` with `window = 14` and `'omitnan'`, then `y(1:window-1) = NaN;`, then a lag of one row |
| Day skipped | `current_day_data['sigma_open'].isna().all()` | `isnan(spy_intra_data.sigma_open(idx(1)))` |
| Size with no volatility | `if math.isnan(spx_vol):` then the cap | `min(target_vol/spx_vol,max_leverage)` |

- For any day `k` from 17 on: Python uses the returns of days `k − 15` to `k − 2`, MATLAB those of days `k − 15` to `k − 1`, and the paper those of days `k − 14` to `k − 1`.
- The code's band on day 15 has 13 observations because the move of day 1 is never computed. The paper band on day 15 has 14, because a paper file does compute it.
- The two listings are not made to agree. The Python window leaves out the day before `t`; the MATLAB window has 15 returns. Each code file keeps its own.

**From signal to position and result `[Z3]`.** Read from the saved copies of both pages for revision 9 (AGENT; static reading, nothing was run). Whitespace inside a quoted line is normalised.

| Step | Python | MATLAB |
|---|---|---|
| Decision rows | `trade_indices = np.where(current_day_data["min_from_open"] % trade_freq == 0)[0]` | `idx_trade = find(mod(min_from_open,trade_freq)==0);` |
| Position between decisions | A loop carries the last decision's value forward and stops carrying at a zero | `exposure = fillmissing(exposure, 'previous');` |
| Lag | `.shift(1).fillna(0)` | `exposure = lag_TS(exposure,1);` then `exposure(isnan(exposure)) = 0;` |
| Result | `gross_pnl = np.sum(exposure * change_1m) * shares`, with `change_1m = current_close_prices.diff()` | `gross_pnl = sum(exposure.*change_1m,'omitmissing')*shares;`, with `change_1m = [NaN; diff(ohlc(:,4))];` |
| Orders counted | `trades_count = np.sum(np.abs(np.diff(np.append(exposure, 0))))` | `trades_count = sum(abs(diff([exposure; 0])),'omitmissing');` |
| Commission | `commission_paid = trades_count * max(min_comm_per_order, commission * shares)` | `commission_paid = trades_count*max(min_comm_per_order,commission*shares);` |

What follows from those lines (INFERENCE; nothing was run):
- A signal read on a row whose minute count is a multiple of 30 takes effect one row later and earns the close-to-close change from there. That is a fill at the decision row's own close, the entry in the table of §4.4.
- The rows are the rows present. Where a decision row is absent no decision is taken and the position stands. Where another row is absent, the lag and the price difference run across it.
- The last row of a full day, bar 15:59, is a decision row. A signal read there has no later row and earns nothing.
- The appended zero in the order count closes whatever position the last row holds. A reversal changes the position by two and counts as two orders. The minimum commission applies to each order.
- A share count exactly halfway between two integers is rounded to the even integer by Python's `round` and away from zero by MATLAB's `round(x, 0)`. That is language behaviour and was not read from the documentation for this revision: NOT VERIFIED here, and confirmed with item 21 of §6. Fixtures avoid an exact half (VAL B-10).
- Each page prints its code twice (below). In the MATLAB fragment the result line multiplies by the unlagged signal (`gross_pnl = sum(signal .* change_1m, 'omitmissing') * shares;`), where the whole listing uses the lagged `exposure`. The whole listing is the printing this register reads as the code.
- Other differences between the two listings were noticed and not traced: how the minute count is rounded, the benchmark and regression lines, and what each loader drops. As far as was read they do not enter a share count, a position or a daily result. NOT VERIFIED; listed so that the reconciliation at R3 looks for them.

**Processed, skipped and absent sessions `[Y1]`.** Both pages were read again on 27 December 2026 for revision 8, for these lines only (AGENT; static reading, nothing was run). Whitespace inside a quoted line is normalised. What follows from the lines is INFERENCE.

Each page prints its code twice: once whole, and once in fragments inside the explanation. The two printings differ in places. The MATLAB fragment of the loop has no skip line, and the Python fragment of the annualised return drops missing values where the whole listing does not. The lines here are from the whole listing, which is the printing this register reads as the code.

| Step | Python | MATLAB |
|---|---|---|
| Rows of the strategy table | `strat = pd.DataFrame(index=all_days)`: one row for each day present in the file | `strat.caldt = all_days;` The same |
| Before the loop | `strat['ret'] = np.nan` and `strat['AUM'] = AUM_0` | `strat.ret = NaN(length(all_days),1);` and `strat.AUM = AUM_0*ones(length(all_days),1);` |
| Skip test | `if 'sigma_open' in current_day_data.columns and current_day_data['sigma_open'].isna().all():` then `continue` | `if isnan(spy_intra_data.sigma_open(idx(1))); continue; end;` |
| Equity read | `previous_aum = strat.loc[prev_day, 'AUM']`, where `prev_day = all_days[d-1]` | `strat.AUM(d-1)` |
| Row written, after the day's result | `strat.loc[current_day, 'AUM'] = previous_aum + net_pnl` and `strat.loc[current_day, 'ret'] = net_pnl / previous_aum` | `strat.ret(d) = net_pnl/strat.AUM(d-1);` and `strat.AUM(d) = strat.AUM(d-1)+net_pnl;` |

- The two skip tests are different. Python skips a day only when every row of it has a missing `sigma_open`. MATLAB skips a day when its first row has a missing `sigma_open`, whatever its other rows hold. The MATLAB line carries the authors' own comment that it is there for the first 14 days.
- The first half of the Python test is true in the listing as printed: the day groups are formed again after the column is added (`daily_groups = df.groupby('day')` at the head of the backtest block). The loop body also sits inside `if prev_day in daily_groups.groups and current_day in daily_groups.groups:`, which holds for every day taken from the same table.
- The two `sigma_open` columns are also formed differently (the band-average lines above). In Python a row has a value when at least 13 of the up to 14 earlier rows at the same minute of day hold a move. In MATLAB a row has a value when at least 14 earlier rows exist at that minute and at least one of the last 14 holds a move.
- A day can therefore be skipped by one listing and processed by the other:

| `sigma_open` on the day, as that listing formed it | Python | MATLAB |
|---|---|---|
| Missing on every row | Skipped | Skipped |
| Missing on the first row, present on some later row | Processed. The signal is zero at the rows where it is missing | Skipped |
| Present on the first row, missing on some later rows | Processed, the same way | Processed. The signal is zero at the rows where it is missing |

- With finite prices the difference runs one way. Whenever Python skips a day, MATLAB skips it too: a Python row is then missing only where fewer than 14 earlier rows exist at its minute, and the MATLAB row is missing there as well. The reverse does not hold. Example: bar 09:30 is absent on one of the first 14 days. On day 15 the first row is then the 14th row at its minute. MATLAB has no value there and skips day 15. Python has values at the other minutes and processes it.
- A day that Python skips and MATLAB processes needs moves that are not finite numbers: two of the last 14 at every minute of the day. That case is in the last bullet of this block.

The three cases:
1. *Processed.* The row is written after the day's result, whatever the status of the day's inputs: equity as the previous row's equity plus the day's net result, return as that result over the previous row's equity. The next day present reads it.
2. *Skipped.* The `continue` comes before the sizing, the result and both assignments. The row keeps what it was given before the loop: a missing return and the starting capital. The next day present reads that row, so it is sized from the starting capital, whatever equity the last processed day had reached. From there the column compounds again.
3. *Absent.* A calendar session with no row in the data has no entry in `all_days` and no row in the strategy table. For the next day present, the previous day is the previous entry of the list. Its previous close is that day's last close. Its daily return runs from that close and covers the absent session as well. Both windows count rows and reach one day further back. Its size is read from that day's row as it stands. The absence writes nothing and restarts nothing.

- A complete file has a bar at every regular minute of every day present and finite prices in every kept row. In a complete file the skipped rows are days 2 to 14, and day 15 reads the starting capital from row 14, which is the right figure. Day 1 is not in the loop at all; its row also keeps the starting capital.
- A skip after the first processed day needs a missing `sigma_open` in the form the listing tests. With finite prices it happens where a minute of day has fewer than 14 earlier rows: MATLAB skips a day whose first bar is at such a minute, and both listings skip a day that has bars only at such minutes (fixtures B-58 and B-59). Revision 7 said that with finite prices the listing skips only the days before its first trade. Finite prices alone do not ensure that.
- A skipped row is left out of the listings' return statistics wherever those drop missing values (`dropna()`; `'omitmissing'`), and is not counted as a zero there. The annualised return of both whole listings is different: its exponent counts every row (`252 / len(strat['ret'])`; `252/length(all_days)`), so a skipped row, and day 1, count as days in it. The equity column, which both listings plot and take the maximum drawdown from, holds the starting capital in a skipped row.
- After a skip in the middle of a file the listing's own two measures stop agreeing. The product of the recorded returns goes on compounding across the skipped row. The equity column starts again from the starting capital. The reporting lines were read for these points only.
- NOT VERIFIED, and outside the three cases. First, a value that is not a finite number in a row the loop reads: in MATLAB a missing first open would give a missing share count, and so a missing result and a missing equity that every later row inherits; in Python the rounding step may fail instead. Second, a minute of day with fewer than 13 rows in the whole file: MATLAB's blanking line `y(1:window-1) = NaN;` would lengthen the result, and the assignment after it may stop with an error. No fixture is specified for either, and the fixtures of VAL §2 avoid both.

**The language behaviour this relies on `[U4]`.** Read from the vendors' documentation on 27 December 2026 (AGENT). The statements are paraphrased.

| Behaviour | Documentation | What it says | Release of the page |
|---|---|---|---|
| MATLAB `std` over a range that holds a missing value | `std` reference page | Missing values are included by default, and the result is then missing. The default divisor is `N − 1` | R2023a and R2024a archive pages. The current-release page returned an error when fetched |
| MATLAB `min` of a missing value and 4 | `min` reference page | Missing values are omitted by default. The page gives no worked two-argument example; that the result is 4 follows from the stated default (INFERENCE) | R2023a archive page and the current page (R2026b) |
| MATLAB `movmean(A, [kb kf])` with `'omitnan'` | `movmean` reference page | The window is the current element, `kb` before it and `kf` after it. `'omitnan'` averages the values that remain; a window with none gives a missing result | R2023a archive page and the current page (R2026b) |
| pandas `std(skipna=False)` | `Series.std` reference page; user guide, calculations with missing data | The default `ddof` is 1. Reductions skip missing values unless `skipna=False` is passed. The guide's own example of `std(skipna=False)` on a series holding a missing value returns a missing value. The reference page does not state that result in words | pandas 3.1.2 |
| pandas `rolling(window=14, min_periods=13)` | `Series.rolling` reference page; user guide, windowing | `min_periods` is the smallest number of non-missing values a window must hold to give a result. The window ends at the current row | pandas 3.1.2 |
| pandas `.iloc[a:b]` | `Series.iloc` reference page; user guide, indexing | Positions count from 0, the start is included and the end is left out | pandas 3.1.2 |

- Which release the authors ran is known only in part. The paper says its backtests were run in MATLAB R2023a (p.6). The public MATLAB page names no release, and the public Python page names no pandas or Python version (AGENT). The MATLAB behaviour above was therefore read on the R2023a pages as well as later ones. No pandas page older than 3.1.2 was read, so for the authors' pandas version the two pandas rows are NOT VERIFIED.

**Rule.**
1. A code file computes what the code computes, quirks included. Its class stays `source_reconciliation` (§0.1).
2. Beside each session's literal result the engine records `literal_input_status`. It applies the statuses of §4.5, §4.8 and §4.9 to every observation the literal calculation used or passed over in that session: the band window, the day open, the previous close, the dividend amount when `t` is an ex-dividend date `[Z3]`, the volatility window, and every bar of session `t` itself that the calculation read or passed over. Days before the first day of the file are outside the history, as in §4.5: reaching the start of the file does not make a session `unresolved`.

| `literal_input_status` | When |
|---|---|
| `resolved` | Every such observation is a value or a verified market-fact absence |
| `unresolved` | At least one is `unknown`: a bar missing with class `G-data` or no class, an invalid price, a calendar session that is absent from the file with no verified cause, or a dividend amount missing from the record for an ex-dividend date `[Z3]` |

3. A session with `unresolved` keeps its literal figure in the source-reconciliation table, labelled "literal, inputs unresolved". That table compares the engine with the code's own output and needs every figure the code would print.
4. For every other purpose that session is unpriced: flag `literal_input_unresolved`. After a recovery attempt it makes the cell `incomplete`, with no headline metric and no headline conclusion (VAL §8.5). A number produced by passing over a gap does not make an evaluation complete.
5. The 4× branch stays in the code files, on the days where the code applies it. No paper or `-exec` file applies it. Where a code file reaches it because of an invalid value in a kept row, the literal figure is kept and the session is `unresolved` under rule 4.
6. `resolved` does not mean that the code and the calendar rule agree. After an early close the code may keep bars that the calendar excludes (§4.4). Those differences are code behaviour and are reported in the reconciliation, as before.
7. Equity `[U3]` `[Y1]`. FILL-IN F-B12 for everything outside the reconciliation table. Pending your separate confirmation of F-B12 under H-17. An answer to question (a) or (b) of H-17 does not give it `[Z1]`. Not approved. A code file keeps the listing's equity arithmetic as it is, in all three cases above, and the rule of §0.3 is never put in its place. For each calendar session the engine records `literal_row`: `processed`, `skipped`, `absent`, or `not_in_loop` for the first day of the file, which neither loop visits. For a processed day it records `literal_aum_source`: `written` when the row its size was read from had been written by a processed day, `unwritten` when that row still held the starting capital.

| Case | In the reconciliation table: the literal output, unchanged | For every other purpose |
|---|---|---|
| A. Processed, with `literal_input_status = unresolved` | The literal result and the equity it wrote, labelled "literal, inputs unresolved" (rule 3). Later days are sized from that equity, directly or through the rows written after it. They keep their literal figures, labelled "literal, equity from an unresolved session" | The session is unpriced (rule 4). Rules 3 and 4 of §0.3 apply to every later session of the run |
| B. Skipped | The row with a missing return and the starting capital. The next day present is sized from the starting capital. When a processed day lies before the skipped one, that next day and the days after it are labelled "literal, equity restarted after a skipped row" | Before the first processed day: a warm-up day, outside the sample; nothing follows from it. After the first processed day: the listing gives the session no return and records no zero, so the register records none either. Flag `literal_skipped_row`; the session is unpriced, whether its inputs are `resolved` or `unresolved`, and with `unresolved` it carries `literal_input_unresolved` as well. Rules 3 and 4 of §0.3 apply to every later session of the run, because after the restart the listing holds no compounded equity |
| C. Absent from the file | No row. The days after it keep their literal figures, which pass over it as described above | Absent other than by a verified market fact: the absent session has `literal_input_status = unresolved`. After the first processed day it is unpriced, `literal_input_unresolved`; before it, it is a warm-up day. Either way every processed session whose literal calculation used or passed over it is `unresolved` and unpriced (rule 2), and rules 3 and 4 of §0.3 apply to the rest of the run. Absent because no trade printed in the whole session, with the evidence §4.8 case 5 asks for: `resolved`, and a zero by a verified fact (§2.7). The sessions that pass over it are `resolved`, and their literal figures stand as code behaviour (rule 6) |

- The right-hand column never changes a literal figure and never supplies one. It decides only whether a session counts as priced.
- No figure from the reconciliation table is used as a share count, a result or a return in any other output for a session that the right-hand column leaves unpriced.
- Rules 3 and 4 of §0.3 reach a later session only if its own `literal_input_status` is `resolved`. With `unresolved` it is unpriced under rule 4 of this section, whatever else applies.
- "No verified cause" in rule 2 means no verified market fact. An absence whose cause is known but is not a market fact, such as a confirmed vendor outage, is class `G-data` (§2.5) and stays `unresolved`.
- The labels follow the literal equity. A restart ends the label "equity from an unresolved session", because the equity read after it no longer contains that result. The right-hand column does not follow it: under §0.3 the status stays `unknown` to the end of the run.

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

The second stop row applies when `R_real ≤ 0` (§2.3). In the first stop row, a stop that triggers in the fill bar belongs to an entry that was inside the stop, so `worse(S, O_b)` is `S`. No row uses the entry print as an exit price `[C2]`. One case is open: the formula of `SX-adv` can return a price equal to the entry print (§2.3; DEC, point IC-93) `[AB1]`. Both figures in the second stop row are conditional scenarios, not fills (§2.3) `[D2]`.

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

Which gate each item blocks `[C4]`: items 2 and 3, and the structure of item 4, are needed at gate F0, before the research specification is frozen. Until revision 9 they blocked the spec drafts and fixtures at gate S0; from revision 10 Phase S proceeds on the provisional configuration (VAL §1) `[AA2]`. Item 10 is closed. Items 9 and 11 are needed at gate R2 and do not block Phase S, because fixtures supply their own gap classes and halt records. Item 12 is needed before R4, and its third choice (H-13) before R3, because a paper file can hold an unpriced session since revision 5 `[Z5]`. It does not block Phase S: H-11 and H-12 are declared parameters with a fixture output under each setting, and H-13 is specified at its default `[J4]` `[Z5]`. Item 13 (H-14) is needed before R4 and does not block Phase S; it is specified at its default `[K3]` `[Z5]`. Items 14 and 15 are needed before R3 and do not block Phase S, for the same reason `[P1]` `[P2]`. Item 16 is written in §4.5, §4.9 and §4.10 and waits on item 3 `[Q1]`. Item 17 is needed at gate R2 and does not block Phase S `[Q4]`. Item 18 is written in §0.3 and waits on H-17. It is needed at F0; until revision 9 it blocked gate S0, and through it S1 to S5 `[AA2]`. Revision 6 said it blocked only some fixtures at S2, which understated it `[U3]`. Items 19 and 20 wait on H-07 and are needed at F0 with item 3 `[U1]` `[U2]` `[AA2]`. Item 21 blocks no gate `[U4]`. The rest block a Phase R gate or the freeze, not Phase S `[D3]`. Item 22 is needed before R3 and is a declared parameter in Phase S. Items 23 to 25 do not block Phase S `[Z2]` `[Z4]`. For the three Strategy B paper files the first two choices of item 12 are needed at F0 as well (VAL §1) `[AD3]`. Items 26 and 27 do not block Phase S; item 26 is a replication finding at R3, and item 27 is needed before gate R2 is judged `[AD2]` `[AD3]`.

| # | Item | Needs |
|---|---|---|
| 1 | Margin scenario for the executable files | Your decision H-05; a broker's written schedule for anything called feasible. Not needed in Phase S: `cap_d` is a parameter and the two reference scenarios run in parallel |
| 2 | Whether both B signal readings are evaluated | Your decision H-06 |
| 3 | The window rule for Strategy B: the default setting, and what a data gap in either window does (§4.5, §4.9, §4.10) `[Q1]` | Your decision H-07, part (a). Not approved |
| 4 | Cost scenario range and the economic hurdle | Your decision H-08, after the cost feasibility review |
| 5 | Short-sale restriction rule and locate assumption | Rule text confirmation; broker; and your answer to question `SSR` in DEC. Both default rules are choices of this project, F-AX7 and F-BX5 `[AD2]` |
| 6 | TQQQ split dates | ProShares page, read directly |
| 7 | Vendor bar convention (start or end stamp, session filter, trade conditions, and whether late or corrected prints are folded into archived bars) | Proven per vendor before use |
| 8 | Sharpe and trade-count conventions in both papers | Unknown; both conventions reported. The SPY paper's trade counts are almost certainly counts of orders (§4.7) `[AD1]`. What the ORB notebooks compute is in §1.3. The estimator this package reports is defined in VAL §8.1 `[Z4]` |
| 9 | An official source of trading-halt records, and its terms `[D3]` | Not yet identified or read. Needed to place any gap in class `G-halt` (§2.5) |
| 10 | Whether `E2` is carried `[C1]` | Closed: accepted in review on 27 December as a Strategy A sensitivity |
| 11 | Each vendor's written convention for a minute with no qualifying trade, and evidence of feed coverage `[D3]` | Vendor answer; already among the drafted questions. Needed to place any gap in class `G-notrade` |
| 12 | Order lifetime (F-AX3), the result of record for a no-trade minute, and the treatment of sessions with no recorded return `[J4]` | Your decisions H-11, H-12 and H-13. None is approved. H-11 and H-12 are asked at F0 for `B0-paper`, `B1-paper` and `B2-paper` (VAL §1) `[AD3]` |
| 13 | A missing bar while a position is open, at a decision or at the scheduled exit (F-AX4, F-BX1) `[K3]` | Your decision H-14. Not approved |
| 14 | The previous-session close `PC` in Strategy B. Rule written in §4.8 (F-B9) `[P1]` | Your decision H-16. Not approved |
| 15 | How a session with a missing opening bar is recorded (F-AX5, F-BX2), §2.7 `[P2]` | Your decision H-15. Not approved |
| 16 | The 14-session window and the daily-volatility window when a value is missing. Rule written in §4.5 (F-B2), §4.9 (F-B10) and §4.10 (F-BX3) `[Q1]` `[Q2]` `[Q3]` | Your decision H-07. Not approved. It is needed at gate F0 together with item 3 `[AA2]` |
| 17 | The first session the SPY paper trades, and the exchange's own record of early closes for each year of the sample `[Q4]` | Not established from the paper; no calendar source has been read. The warm-up dates in DATA §2 take the stricter reading |
| 18 | Account equity `A` after a session with no recorded return, in A and B. Found in revision 6; the rule is now written in §0.3 (F-X1) `[U3]`. For code files, how skipped and absent sessions count outside the reconciliation table is F-B12, §4.10 rule 7 `[Y1]` | Your decision H-17, questions (a) and (b); and, for F-B12, your separate confirmation under H-17, which a yes to (a) or (b) does not give `[Z1]`. Not approved. Questions (a) and (b) are needed at gate F0 `[AA2]`: `A` is part of every spec file, and no engine is complete without the rule. In Phase S the rule of §0.3 is built as the provisional default. The F-B12 confirmation holds up only what VAL §1 lists: the second output of fixture B-63, one clause of B-55, the other-output clause of assertion 21 and two sentences of VAL §8.5 |
| 19 | The rule for the daily-volatility window of `B2`: `V-consecutive`, §4.9 `[U1]` | Your decision H-07, part (b). Not approved |
| 20 | What a `W-strict` file does with an open position at a decision with no band (F-B11), §4.5 `[U2]` | Your decision H-07, part (c). Not approved |
| 21 | The software releases the public listings were run on `[U4]` | Not stated on either page. The missing-value behaviour in §4.10 was read on MATLAB R2023a pages, the release the paper names for its own tests, and on current pandas pages. Confirmed against the code when the code files are first reconciled (R3) |
| 22 | A bar missing after the entry in a paper file (F-AX6, F-BX4), §2.6 `[Z2]` `[Z3]` | Your decision H-18. Not approved. Needed before R3 |
| 23 | How the papers' own backtests priced a bar that opens beyond the stop or the target (§1.1); whether the public SPY listings are the code behind the paper's tables, and the commission tier the SPY paper mentions (§4) `[Z2]` `[Z3]` | SOURCE LIMITATION. Not resolvable from the documents held. Figures 3 and 6 of the ORB paper each show one loss well beyond −1R; what they can and cannot show is in §1.1 `[AD1]`. Reported as replication findings at R3 |
| 24 | The test for the prospective window, the family of comparisons it belongs to, and what the cell of record still leaves open: the margin scenario, the `window_rule` setting and the account size. The window (W1) and the entry level (`E1`) are fixed in VAL §10, and the cost scenario comes with the hurdle `[Z4]` | Part of the H-08 numbers. Needed before R7 (VAL §8.2) |
| 25 | Whether a market-wide halt in the sample, such as those of March 2020, leaves a Strategy A session without a print in the `E1` fill-reference minute `[Z4]` | **One does, unless that day's first candle was flat `[AD1]`.** Four market-wide halts of 15 minutes, from an official record (SEC release 34-92428, the exchange's filing SR-NYSE-2021-40 of 16 July 2021, <https://sec.gov/files/rules/sro/nyse/2021/34-92428.pdf>, pp.6–8; DIRECT): 9 March 2020 from 09:34:13, 12 March from 09:35:44, 16 March from 09:30:01, 18 March from 12:56:17. The built rules were tried on synthetic bars with halts at those times. Both programs gave equal results. **12 March:** the `E1` order of `A1-exec` is live and no bar prints in its minute, so the session is `execution_unobservable`, and through H-17 every later session that would trade is unpriced: up to 740 of the 1,795 sessions, about 41%. The `E1` cell of W1 is then `incomplete` under the default of H-13, whatever the data quality (VAL §8.5). `E0` and `A1-paper` are priced, with the position carried through the halt. `E2` sends no order and is a zero. **9 and 16 March:** the halt covers an opening bar or the decision, and `A1-paper` and `A1-exec` at all three levels record a zero. The notebook files read the rows present. The six Strategy B files that were tried keep a result on all four days. The times are checked again at R2 against the halt source of item 9 |
| 26 | Whether the ORB paper used split-adjusted TQQQ prices (F-A12), §1.2 `[AD2]` | SOURCE LIMITATION. The paper is silent. A possible cause of a difference, reported as a replication finding at R3 |
| 27 | What gate R2 does with a gap in a regular session whose cause is never found: stop, or pass with that session unpriced `[AD3]` | Your answer to question `R2-GAP` in DEC. Needed before gate R2 is judged |
