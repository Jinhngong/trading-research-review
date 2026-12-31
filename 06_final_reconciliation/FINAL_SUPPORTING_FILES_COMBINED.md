# FINAL_SUPPORTING_FILES_COMBINED.md

**Final reconciliation — the seven supporting files in one document.** Compiled 26 December 2026; recompiled 31 December 2026 from revision 10.1.3 (see the thirteen correction addenda, of which `FINAL_CORRECTION_ADDENDUM_R10_1_3.md` is the latest).

Each part below is a word-for-word copy of the file of the same name in `06_final_reconciliation/supporting/`. The main report, `FINAL_RECONCILIATION_REPORT.md`, is separate and is not included here.

## Contents

1. `FINAL_STRATEGY_SPEC_REGISTER.md`
2. `FINAL_DATA_AND_LICENCE_DECISION.md`
3. `FINAL_ARCHITECTURE_AND_THREAT_MODEL.md`
4. `FINAL_VALIDATION_PROTOCOL.md`
5. `FINAL_USER_DECISIONS.md`
6. `FINAL_PREIMPLEMENTATION_CHECKLIST.md`
7. `FINAL_CHANGELOG.md`

---

<!-- ===== PART 1 OF 7: FINAL_STRATEGY_SPEC_REGISTER.md ===== -->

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

---

<!-- ===== PART 2 OF 7: FINAL_DATA_AND_LICENCE_DECISION.md ===== -->

# FINAL_DATA_AND_LICENCE_DECISION.md

**Final reconciliation — data sources and licences.** Prepared 26 December 2026.

Public pages only were read. No account was opened, no key was created, no API call was made, no data or sample file was downloaded, no terms were accepted, no vendor was contacted and nothing was bought. This is a research summary of published terms, not legal advice. Where a contract controls and I have only a help or marketing page, the item is marked as needing a written answer.

Evidence labels: **DIRECT** (I read the passage), **AGENT** (a research helper read the page and saved its text; I spot-checked the key passages), **NOT FOUND**, **NOT VERIFIED**. Source kinds: **Contract**, **Docs**, **Price page**, **Help/marketing**.

**Revision 2, 27 December 2026.** Corrected by `FINAL_CORRECTION_ADDENDUM_R2.md`; tags `[D1]` to `[D4]`. Revision 1 is kept in `revision_1_2026-12-27/`. Two changes only: one row added in §2 and one question extended in §6. No finding about any vendor changed.

**Revision 3, 27 December 2026.** Corrected by `FINAL_CORRECTION_ADDENDUM_R3.md`; tags `[J1]` to `[J4]`. Revision 2 is kept in `revision_2_2026-12-27/`. Two rows in §2 reworded. No finding about any vendor changed.

**Revision 4, 27 December 2026.** Corrected by `FINAL_CORRECTION_ADDENDUM_R4.md`; tags `[K1]` to `[K4]`. Revision 3 is kept in `revision_3_2026-12-27/`. Three rows in §2 reworded. No finding about any vendor changed.

**Revision 5, 27 December 2026.** Corrected by `FINAL_CORRECTION_ADDENDUM_R5.md`; tags `[P1]` and `[P2]`. Revision 4 is kept in `revision_4_2026-12-27/`.

**Revision 6, 27 December 2026.** Corrected by `FINAL_CORRECTION_ADDENDUM_R6.md`; tags `[Q1]` to `[Q5]`. Revision 5 is kept in `revision_5_2026-12-27/`. One row added to §2 and two reworded. No finding about any vendor changed.

**Revision 7, 27 December 2026.** Corrected by `FINAL_CORRECTION_ADDENDUM_R7.md`; tags `[U1]` to `[U4]`. Revision 6 is kept in `revision_6_2026-12-27/`. One bullet under the §2 table and one row of it reworded. No finding about any vendor changed.

**Revision 10.1.3, 31 December 2026.** Changed by `FINAL_CORRECTION_ADDENDUM_R10_1_3.md`, after the audit of specification version 0.6.2 (`08_independent_audit_v0.6.2/`) and your words "Make the corrections"; tag `[AD1]`. No trading rule and no decision status changed, and nothing is approved. Revision 10.1.1 is kept in `revision_10_1_1_2026-12-30/`. Revision 10.1.2 changed the prototype folder only.

---

## 1. Decision summary

1. **No source is cleared for use.** Every route has at least one open point that only the vendor can settle.
2. **Cost-free path:** Alpaca's free plan from 2016, **conditional on a written answer** to four points (§3). It would cover Strategy A's full published sample and Strategy B from 2016 as a partial replication.
3. **Optional paid path, kept separate:** the SPY history for 2007–2015. **No purchase is recommended now.** Provenance and bar-construction rules are undocumented for both archive vendors (§4).
4. The High package's recommendation to buy an archive "if you are willing" is withdrawn.
5. Until a vendor says otherwise in writing, only aggregate outputs (tier O1) leave the run zone.

All of the above are recommendations pending your decisions H-01 to H-04 and H-10.

---

## 2. What the project needs from a source

| Need | For | Minimum |
|---|---|---|
| One-minute bars, regular session, unadjusted, consolidated across exchanges | A and B | QQQ and TQQQ from 1 Jan 2016. SPY for the full B sample: from Monday 9 April 2007, which is 16 sessions before 1 May 2007. SPY for the partial sample: 16 sessions before its first evaluated session. The calculation is below the table `[Q4]` |
| A documented bar convention | Causality | Stamp at bar start or end; which trades form the open, high, low and close; what happens in a minute with no trade |
| Corporate actions | TQQQ splits; SPY dividends for the code specs | Dates and ratios from the fund sponsor or a documented table |
| Exchange calendar with early closes | Session bounds, and which bar is the last regular bar of a session. That bar gives Strategy B's previous close (SPEC §4.8) `[P1]`. The calendar also decides which days take a slot in Strategy B's two windows (SPEC §4.5, SPEC §4.9) `[Q1]` | An official exchange source for every year of the sample. Not yet identified or read |
| Trading-halt records | Classing a missing bar at a fill reference, while a position is open, among the opening bars, at the previous close, or in a Strategy B window (SPEC §2.5, SPEC §2.6, SPEC §2.7, SPEC §4.5, SPEC §4.8, SPEC §4.9) `[K3]` `[P1]` `[P2]` `[Q1]` | An official source giving start and resumption times. For the four market-wide halts of March 2020 one is read: SEC release 34-92428 (SPEC §6 item 25) `[AD1]`. For every other halt: not yet identified or read `[D3]` |
| A second, independently sourced vendor on an overlap | Reconciliation; and the only way to price a `G-data` gap, at a fill reference, while a position is open, among the opening bars, or at the previous close (VAL §8.5) `[J3]` `[K3]` `[P2]`. It must be unadjusted to recover a previous close (SPEC §4.8) `[P1]` | At least the most recent two years. A gap on a date outside the overlap cannot be recovered. **The free source of §3.2 covers no session of the first window W1 `[AD1]`:** it reaches back to about December 2024, and W1 ends on 17 February 2023 for Strategy A and in April 2024 for Strategy B. It cannot recover any gap in either. That includes a gap in a Strategy B window, which then leaves 14 or 15 sessions unpriced (SPEC §4.5, SPEC §4.9) `[Q1]` and, through account equity, every later session of that run that would open a position (SPEC §0.3) `[U3]` |
| Quotes or trades around decision times | The quote-based fill model (`EQ`, `CM-quote`): a simulated execution estimate, better than a bar proxy and not an observed fill (SPEC §5.3). Every bar-based entry price is a proxy (SPEC §2.1) `[J1]` `[K2]` | Optional (H-04) |
| Rights, in writing | Everything | Storage, a second account or machine, AI-assisted processing of each output tier, retention after cancellation |

**Strategy B warm-up `[Q4]`.** Revision 5 gave this need as 14 sessions. That covers the band window of the paper files and nothing else. The full requirement is 16 sessions, counted below (SPEC §4.9).

| Input | Returns | Closes or sessions | Earliest session for `t0` = Tuesday 1 May 2007 | Beyond the band window |
|---|---|---|---|---|
| Band window, paper and `-exec` files | — | 14 sessions | Wednesday 11 April 2007 | — |
| `σd`, `B2-paper` and `B2-exec`: 14 returns ending at `t0 − 1` | 14 | 15 closes | Tuesday 10 April 2007 | 1 session |
| `σd`, `B2-code-matlab`: 15 returns ending at `t0 − 1` | 15 | 16 closes | Monday 9 April 2007 | 2 sessions |
| `σd`, `B2-code-py`: 14 returns ending at `t0 − 2` | 14 | 15 closes, the earliest at `t0 − 16` | Monday 9 April 2007 | 2 sessions |
| Band window, code files with 14 observations | — | 15 earlier days in the file | Tuesday 10 April 2007 | 1 session |

- The count. The 14 sessions before 1 May 2007 are 30, 27, 26, 25, 24, 23, 20, 19, 18, 17, 16, 13, 12 and 11 April. The 15th is 10 April and the 16th is 9 April. Friday 6 April 2007 was Good Friday and the exchanges were closed, so the 17th is Thursday 5 April.
- Source for the closures: NASD Notice to Members 06-73, "2007 Trade Date — Settlement Date Schedule", published 29 December 2006, <https://www.finra.org/rules-guidance/notices/06-73>. Regulator notice; AGENT, read 27 December 2026. It lists Good Friday, 6 April 2007, and no other closure before Memorial Day, 28 May 2007. The weekdays were counted by me.
- NOT VERIFIED: early closes. The notice does not cover them. None is expected in April 2007. The exchange's own calendar has not been read.
- NOT VERIFIED: the first session the paper trades. It gives the data period as May 2007 to April 2024 (p.6) and a return for May 2007 (p.31). It does not say whether 1 May is the first session traded or the first session of data. The dates above take the stricter reading, in which every file is fully formed on 1 May.
- The minimum for a full-sample replication is therefore SPY from Monday 9 April 2007. That date is conditional on three things `[U4]`. (1) The first evaluated session is 1 May 2007, which the paper does not state to the day. (2) The session calendar used above is right: 6 April 2007 is the only closure between 5 April and 1 May, read from a settlement-date notice and not from the exchange's own record. (3) None of those 16 sessions has a verified absence or an unrecovered gap at a bar the windows read. If (3) fails: under `W-substitute` each verified absence at a minute moves the band window's start for that minute one session earlier (SPEC §4.5). The band needs 14 of the 16 sessions, so the date itself moves only at the third. In a paper or `-exec` file a close absent on verified evidence does not move the start: it leaves the `B2` volatility undefined by rule for the 15 sessions after it (SPEC §4.9) `[U1]`. A code file counts the days present in its file, so a session with no bars at all moves the start for the two `B2` code files one session earlier, to 5 April 2007 (SPEC §4.10). Beyond that, an earlier start is margin, not a requirement.
- The partial sample needs the same 16 sessions before its first evaluated session. If bars are held from the first session of 2016 only, the first session on which every file is fully formed is the 17th session held.
- The warm-up sessions are in scope for the gap classes and for recovery (VAL §8.5).

A single-exchange feed is not adequate: Alpaca's documentation describes its IEX feed as about 2.5% of market volume (Docs, DIRECT). Opening-range highs, lows and direction built from it would not be the strategy the papers describe.

---

## 3. The cost-free path

### 3.1 Alpaca free plan (Basic)

What is published:

| Point | Finding | Kind | Status |
|---|---|---|---|
| History | Plan table: historical data "since 2016" for the free and paid plans. No exact first date is given anywhere | Docs | DIRECT |
| Consolidated history on the free plan | The FAQ says a historical query ending at least 15 minutes ago can use the consolidated feed without a subscription. The historical-data page says the single-exchange feed is the only one usable without a subscription. The paper-trading page says a paper-only account holder is entitled only to the single-exchange feed. **These three pages do not agree** | Docs | DIRECT |
| Bar convention | Minute bars built from trades, stamped at the left edge; odd-lot trades update volume only; no bar when there is no qualifying trade | Docs | AGENT |
| Which agreement governs | The market-data agreement (last updated 19 Oct 2026) defines a market-data account separate from a brokerage account. If a brokerage account exists, data received through it stays under the brokerage agreements. No text says which applies to a paper-only login | Contract §1, §2(a), §2(b) | DIRECT (High pass); re-read AGENT |
| AI tools | Use by any AI tool is "non-display use". Market data may not be exposed through an MCP-type interface, or to an AI tool that may retain or train on it, unless product terms or an order form allow. "Market data" is defined to include derived data | Contract §1, §9(i) | DIRECT |
| Declared use | Use is limited to what the customer declares; individuals: personal, non-commercial, no redistribution | Contract §6(b), §9(c) | DIRECT / AGENT |
| Outputs | Outputs that do not contain market data may be used freely | Contract §6(c) | AGENT |
| Deletion | On termination, delete all market data including historical copies within five business days | Contract §20(d) | DIRECT |
| Product terms, use declaration form, fee schedule | Referred to in the agreement; not found as public documents | — | NOT FOUND |
| Authors' use | The authors' April 2026 notebook requests one-minute bars with the consolidated feed and describes the data as free | Author | DIRECT. This shows the request is possible, not that any particular use is licensed |

What would make this path usable — all four in writing:
1. Which agreement governs your login.
2. That historical consolidated one-minute bars older than 15 minutes are permitted on that login.
3. Which outputs an AI assistant may read (none, aggregates, trade lists, prices).
4. What must be deleted and when, and whether a free account can "terminate".

If any answer is unfavourable, there is **no confirmed cost-free source** adequate for these strategies, and the choice becomes a paid source or not proceeding with real data.

### 3.2 A free second source for the overlap

| Source | Coverage | Terms | Status |
|---|---|---|---|
| Massive free plan | Bars for a rolling two years, counted back from the day of each request; no trades or quotes | Earlier pass: a tool acting on your behalf is permitted, model training is not, deletion within 30 days of termination. Not re-read in this pass | Help page DIRECT for the window; Contract AGENT (High pass) |

It can serve only as a recent-period cross-check, and only if its terms are re-read before use. Two years back from December 2026 is December 2024, after the end of the first window of both strategies. It cannot repair a missing bar there `[AD1]`.

### 3.3 What the cost-free path delivers, if confirmed

| Candidate | Coverage | Label |
|---|---|---|
| A1, A2 | Full published sample, 2016 to Feb 2023, and after | Replication possible |
| B0, B1, B2 | 2016 to Apr 2024: about half the published sample, without 2008 | **Partial replication**; Table 3 of the paper cannot be reconciled |

---

## 4. The optional paid path — SPY 2007 to 2015

Kept separate from §3. Nothing here is a recommendation to buy.

| | Kibot | FirstRate Data | Massive (Advanced) | IQFeed (DTN) | Institutional TAQ via WRDS |
|---|---|---|---|---|---|
| One-minute SPY from | 2 Jan 1998 | 3 Jan 2000 | 10 Sep 2003 (archive floor) | "May 2007" on one page; other pages say nine or eleven-plus years | Tick data: daily product from 10 Sep 2003; bars would be built by you |
| Upstream source | **Not stated** on any page read | "Directly from exchanges where possible", otherwise unnamed upstream vendors | Not re-checked | The papers' own source for B | The exchange operator's product |
| Bar rules published | Stamp at bar start; no-trade minutes omitted; standard tick file is round lots only; trade-condition rules not published | Stamp at bar start; no-trade minutes omitted; trade-condition rules not stated | Not re-checked | Not checked | You define them |
| Unadjusted series | Yes, alongside adjusted | Yes, alongside two adjusted versions | — | — | Raw |
| Sessions in file | Pre-market, regular, after-hours; an overnight session added in Dec 2026 | 04:00–20:00; a 23-hour day from 6 Dec 2026 | — | — | — |
| AI-assisted processing | **Permitted in the licence text**, including cloud assistants, as internal use | Stated in the FAQ; the licence itself speaks only of service providers acting for you | Earlier pass: tool on your behalf yes, training no | Subscriber agreement not public | Academic, non-commercial research only |
| Retention | **Permanent**, stated in the licence | Perpetual, stated in the licence | Delete within 30 days of termination (earlier pass) | Unknown; general DTN terms end all licences on termination | Per the institution's agreement |
| Licence date | None on the page | None; effective on download | 3 Nov 2026 (earlier pass) | DTN terms 14 Apr 2026; the only IQFeed-named contract found is dated 2011 | Terms of use 25 Aug 2026 |
| Published price | SPY and QQQ full one-minute history $125 before tax (example dated 25 Dec 2026). The High pass recorded $145 for SPY, QQQ and TQQQ together from the vendor's price calculator; that figure was not re-checked in this pass | $213.95 shown per ticker; the page says the figure is in local currency including tax, so the US pre-tax price is not shown | $199 a month; quotes included at this tier only | $50 start-up, $108.15 a month, exchange fees extra (prices as of 1 Dec 2025) | No individual subscription exists |
| Kind of evidence | Contract (licence), Docs, Help | Contract, Help | Help, Price page | Help/marketing, Price page, Contract (general) | Contract (terms of use), Docs |
| Status | DIRECT for licence, stamps, sessions, dates; rest AGENT | DIRECT for stamps, dates, FAQ source statement; rest AGENT | AGENT | DIRECT for depth and fees; rest AGENT | AGENT |

Reading of this table:
- The two archive vendors have the most suitable published licences and the least documented provenance. A result for 2007–2015 that rests on one of them alone must be labelled as single-source, provenance undocumented.
- A monthly subscription gives documented consolidated data and quotes and leaves nothing to keep.
- Institutional access has the best provenance, but the published terms restrict it to academic, non-commercial research. Whether personal trading research qualifies is for the institution to say.
- Not usable for history: Databento. Its consolidated dataset starts 30 Jun 2025 for every schema, and no US-equity dataset it lists starts before 1 May 2018 (Docs, AGENT). Massive's $79 tier: its ten-year window is rolling and today reaches back only to about late December 2016.

**Recommendation:** do not purchase until the vendor has answered the provenance and bar-construction questions in §6 in writing, and the answers have been reviewed. If the answers are adequate, an archive purchase plus a second source on the overlap is the lower-commitment route; that remains your decision (H-03).

---

## 5. Known, unknown, needs written permission

| Source | Known from published text | Unknown | Needs a written answer before use |
|---|---|---|---|
| Alpaca | AI and MCP restriction; derived data counted as market data; declared-use limit; five-day deletion; "since 2016" | Exact first date; which agreement governs a paper-only or data-only login; product terms; whether the free plan may use consolidated history | **Yes — all four points in §3.1** |
| Kibot | AI tools and permanent retention allowed by licence; two-computer limit; no price data may be passed on; aggregate results may be shared; bar stamp and sessions | Upstream source; trade-condition and odd-lot rules for bars; licence date | Yes — provenance and bar rules. Also whether a second user account on the same computer, and trade lists with prices shown to an assistant, fall within the licence |
| FirstRate | Perpetual licence; derivative works allowed; bar stamp; three adjustment versions | Named upstream vendors by period; bar rules; US pre-tax price; whether a third-party AI assistant is a "service provider" | Yes |
| Massive | Rolling windows; quotes only at the top non-professional tier; archive floor | Whether downloaded files may be kept after cancelling; whether the window applies to flat files | Yes, if used |
| IQFeed | Fees; rough depth | The subscriber agreement itself; true depth for these symbols | Yes, if used |
| Databento | Start dates; termination ends the right to use | — | Not needed; out of scope for history |
| WRDS/TAQ | Institution-only; academic non-commercial | Whether your institution subscribes to TAQ; whether this use qualifies; retention after affiliation ends | Yes, from the institution |

Opting out of model training in a Claude plan is not a vendor licence and does not change any row above.

---

## 6. Questions for you to send

I do not send these. Wording is ready to paste. Send only to vendors you are actually considering.

### 6.1 Alpaca

1. I have a login created by email with paper trading only and no funded brokerage account. Which agreement governs my use of market data: the Master Market Data Services User Agreement, the website Terms and Conditions, or the brokerage Customer Agreement?
2. Under that login and the free Basic plan, may I request historical one-minute bars from the consolidated (SIP) feed for SPY, QQQ and TQQQ when the request ends more than 15 minutes in the past? Your FAQ, historical-data page and paper-trading page appear to differ on this.
3. What is the earliest date for which one-minute consolidated bars exist for SPY, QQQ and TQQQ?
4. Are historical quotes or trades for those symbols available on the free plan?
5. I intend personal, non-commercial research: storing bars locally, computing indicators and simulated trades with my own scripts. Is that within the permitted use, and is a Use Declaration required? Where can I read the Product Terms and Conditions referred to in the agreement?
6. I use an AI coding assistant. The assistant would not receive the bars. May it read (a) summary statistics computed from the data, (b) daily simulated returns and an equity curve, (c) a list of simulated trades without prices, (d) a list of simulated trades with prices and timestamps? Which of these count as "Market Data" or "derived data" under section 1, and does section 9(i) apply to any of them?
7. May the data be stored under a second user account, or on a second computer, that I alone use?
8. For a free account, what counts as termination under section 20(d), and what must be deleted and when? May results that contain no prices be kept?

### 6.2 Kibot and FirstRate Data (send to either or both)

1. What is the upstream source of your one-minute history for SPY, QQQ and TQQQ, and did it change between 2007 and today? Is it the consolidated tape?
2. How are one-minute bars built: which trade conditions set the open, high, low, close and volume; are odd lots, late, out-of-sequence, corrected or cancelled trades included; are off-exchange prints included?
3. Are bars stamped with the start of the minute in US Eastern time, and is a minute with no trades simply absent?
4. How are early-close days and exchange halts represented? How can a minute with no trades be told apart from a gap in your own data?
5. Is an unadjusted series supplied, and where can I see the split and dividend table used for the adjusted one? (FirstRate only: your FAQ and dataset card differ on how volume is adjusted; which is correct?)
6. What is the effective date or version of the licence that would apply to a purchase today?
7. I use an AI coding assistant running on my computer that sends what it reads to a cloud service. Does the licence permit that assistant to read (a) aggregate results, (b) trade lists with prices, (c) rows of the bar data itself? (FirstRate only: is such an assistant a "service provider" under the licence?)
8. May I keep the data on a second user account on the same computer?
9. What is the exact pre-tax price for the full unadjusted and adjusted one-minute history of SPY, QQQ and TQQQ together?
10. Can you provide a sample covering SPY for one early-close day and one ordinary day in 2008?

### 6.3 Your institution, if you have one

1. Does our subscription include the NYSE Trade and Quote data?
2. Is personal, non-commercial research into published trading strategies a permitted use? May results be shared outside the institution?
3. May extracts be kept after my affiliation ends?

### 6.4 Massive or DTN, only if you decide to consider them

1. After I cancel, may I keep and continue to use files I downloaded while subscribed?
2. Does the plan's history window apply to flat-file downloads in the same way as to the API?
3. (DTN) Where can I read the IQFeed subscriber agreement, and what does it say about storing history after cancellation and about automated or AI-assisted processing? How far back does one-minute history go for SPY?

---

## 7. Output tier per source — provisional

| Source | Tier permitted today | Basis |
|---|---|---|
| Alpaca | O1 at most, and only after its written answer | Derived data is defined as market data; AI clause |
| Kibot | O1 on the published licence; O2 and O3 after its written answer to question 7 | Licence allows AI tools and sharing of aggregate results; says no price data may be passed on |
| FirstRate | O1; more after its written answer | AI wording is in the FAQ, not the contract |
| Any other | None until terms are read and confirmed | — |

These are planning assumptions, not approvals (H-10).

---

## 8. Source register

All pages read on 26 Dec 2026. "Undated" means no date on the page.

| Source | URL | Date | Kind | Status |
|---|---|---|---|---|
| Alpaca market-data agreement | <https://files.alpaca.markets/disclosures/library/Alpaca+-+Market+Data+-+Master+Services+Agreement.pdf> | Last updated 19 Oct 2026 | Contract | DIRECT (High pass); AGENT re-read |
| Alpaca Terms and Conditions | <https://files.alpaca.markets/disclosures/library/TermsAndConditions.pdf> | Undated | Contract | AGENT |
| Alpaca market-data docs (plans, FAQ, historical data, paper trading) | <https://docs.alpaca.markets/docs/about-market-data-api>, <https://docs.alpaca.markets/docs/market-data-faq>, <https://docs.alpaca.markets/docs/historical-stock-data>, <https://docs.alpaca.markets/docs/paper-trading> | Undated (pages show relative update times) | Docs | DIRECT for the quoted points |
| Kibot licence | <https://www.kibot.com/license.html> | Undated | Contract | DIRECT (termination and AI passages); AGENT in full |
| Kibot format, sessions, FAQ, roster, prices | <https://www.kibot.com/file-format/data-format-reference.html>, <https://www.kibot.com/quality/extended-hours-coverage.html>, <https://www.kibot.com/faq.html>, <https://www.kibot.com/buy.html> | Undated; price examples dated 25 Dec 2026 | Docs, Help, Price page | DIRECT for stamps, sessions, first dates, $125 example |
| FirstRate licence and FAQ | <https://firstratedata.com/about/license>, <https://firstratedata.com/about/FAQ> | Undated | Contract; Help | DIRECT for stamps, source statement, pricing note; AGENT otherwise |
| FirstRate product page | <https://firstratedata.com/i/etf/SPY> | Undated | Help/marketing | DIRECT |
| Massive history and pricing | <https://massive.com/knowledge-base/article/how-much-historical-stock-data-does-massive-have>, <https://massive.com/pricing?product=stocks> | Undated | Help; Price page | DIRECT for the rolling-window passage; AGENT otherwise |
| Massive terms | <https://massive.com/legal/market-data-terms-of-service> | 3 Nov 2026 | Contract | AGENT (High pass); not re-read |
| IQFeed services and fees | <https://www.iqfeed.net/index.cfm?displayaction=data&section=services>, <https://www.iqfeed.net/index.cfm?displayaction=data&section=fees> | Undated; prices as of 1 Dec 2025 | Help/marketing; Price page | DIRECT |
| DTN terms of service | <https://www.dtn.com/subscription-agreement-standard-terms-conditions/> | Last updated 14 Apr 2026 | Contract (general; does not name IQFeed) | AGENT |
| Databento catalogue and dataset page | <https://databento.com/catalog/us-equities>, <https://databento.com/docs/datasets/equs-sip> | Undated | Docs | AGENT |
| Databento user agreement | <https://databento.com/legal/user-agreement> | Effective 31 Jan 2024 | Contract | DIRECT for the termination clause; AGENT otherwise |
| WRDS terms and TAQ page | <https://wrds-www.wharton.upenn.edu/users/tou/>, <https://wrds-www.wharton.upenn.edu/pages/about/data-vendors/nyse-trade-and-quote-taq/> | Terms last updated 25 Aug 2026 | Contract; Docs | DIRECT for the non-commercial passage; AGENT otherwise |

---

## 9. Limitations

- Several vendor pages are JavaScript-rendered; prices on those were read from the rendered page by a helper and are transcriptions.
- Help pages and FAQs are not contracts. Where the two differ, the contract controls, and I have flagged each case I saw.
- "Not found" means not found on the public pages read on this date.
- No sample file was examined, so nothing here says anything about actual data quality.
- I did not look up any particular university or employer.

---

<!-- ===== PART 3 OF 7: FINAL_ARCHITECTURE_AND_THREAT_MODEL.md ===== -->

# FINAL_ARCHITECTURE_AND_THREAT_MODEL.md

**Final reconciliation — research zone, run zone, roles, runner contract, ledgers and audit trail.** Prepared 26 December 2026.
A design for review. Nothing here has been built, installed or configured.

This file supersedes `ARCHITECTURE_PROPOSAL.md` (Medium) and Part 1 of `HIGH_ARCHITECTURE_AND_VALIDATION_REVISIONS.md` (High) as the working draft; those files are unchanged. Spec IDs and run classes are defined in `FINAL_STRATEGY_SPEC_REGISTER.md` (SPEC). Gates are defined in `FINAL_VALIDATION_PROTOCOL.md` (VAL).

**Revision 1, 27 December 2026.** Corrected by `FINAL_CORRECTION_ADDENDUM.md`. Changed passages carry a tag from `[C1]` to `[C5]`. The text as issued on 26 December is kept in `as_issued_2026-12-26/`. Only §6 and §9 changed.

**Revision 2, 27 December 2026.** Corrected by `FINAL_CORRECTION_ADDENDUM_R2.md`; tags `[D1]` to `[D4]`. Revision 1 is kept in `revision_1_2026-12-27/`. Only §6 changed.

**Revision 3, 27 December 2026.** Corrected by `FINAL_CORRECTION_ADDENDUM_R3.md`; tags `[J1]` to `[J4]`. Revision 2 is kept in `revision_2_2026-12-27/`. Only §6 changed.

**Revision 4, 27 December 2026.** Corrected by `FINAL_CORRECTION_ADDENDUM_R4.md`; tags `[K1]` to `[K4]`. Revision 3 is kept in `revision_3_2026-12-27/`. Only §6 changed.

**Revision 5, 27 December 2026.** Corrected by `FINAL_CORRECTION_ADDENDUM_R5.md`; tags `[P1]` and `[P2]`. Revision 4 is kept in `revision_4_2026-12-27/`.

**Revision 6, 27 December 2026.** Corrected by `FINAL_CORRECTION_ADDENDUM_R6.md`; tags `[Q1]` to `[Q5]`. Revision 5 is kept in `revision_5_2026-12-27/`. §5.2 and §6 changed `[Z7]`.

**Revision 7, 27 December 2026.** Corrected by `FINAL_CORRECTION_ADDENDUM_R7.md`; tags `[U1]` to `[U4]`. Revision 6 is kept in `revision_6_2026-12-27/`. Only §6 changed.

**Revision 8, 27 December 2026.** Corrected by `FINAL_CORRECTION_ADDENDUM_R8.md`; tags `[Y1]` and `[Y2]`. Revision 7 is kept in `revision_7_2026-12-27/`. Only §6 changed.

**Revision 9, 28 December 2026.** Corrected by `FINAL_CORRECTION_ADDENDUM_R9.md` after an audit of the whole package; tags `[Z2]`, `[Z4]`, `[Z6]` and `[Z7]`. Revision 8 is kept in `revision_8_2026-12-27/`. §5.2, §5.3, §6 and §7 changed.

Evidence labels: **DIRECT** (I read the saved documentation page), **AGENT** (a research helper read it earlier), **INFERENCE** (my reasoning from how the operating system works; not tested on your machine).

---

## 1. What is protected, and from what

| Asset | Why it matters |
|---|---|
| Licensed market data | Vendor terms may forbid sending it to an AI service; anything the assistant reads is sent to the model provider |
| Vendor and any future broker credentials | Same, plus account risk |
| The prospective window (W4) and the single historical check (W3) | Evidence is spent the moment anyone, human or assistant, looks early or reruns |
| The frozen specifications and engine | A change after the freeze invalidates the evaluation |
| The trial ledger and run log | They are the only record of how many looks were taken |

| # | Threat | Example |
|---|---|---|
| T1 | The assistant reads raw data or credentials | Opening a parquet file; reading an environment variable; a tool listing a mounted volume |
| T2 | The assistant launches or alters a run | Starting the runner; editing a manifest; widening a date range |
| T3 | Unrecorded or repeated looks at W3 or W4 | "Just checking" a week of prospective results |
| T4 | Leakage through outputs | A results file that carries prices, timestamps or per-trade rows the licence or the protocol does not allow out |
| T5 | Quiet change to a frozen artefact | Editing a spec or the engine after the tag |
| T6 | Tampering with the record | Deleting a failed run from the ledger |

The assistant is not assumed to be malicious. It is assumed to be capable of doing any of these by accident, by following text in a file it was asked to read, or because a command was approved without being read. The design goal is that T1 and T2 are **not possible**, and that T3, T5 and T6 are **deliberate acts by you that leave a trace**.

---

## 2. What each mechanism does and does not do

The decisive question for every mechanism: can a process running as the account the assistant runs under reach the data, the credentials, the runner or its controls? If yes, it is a guard-rail and not a boundary.

| Mechanism | What it gives | Why it is not enough alone | Role here |
|---|---|---|---|
| Prompts, `CLAUDE.md`, instructions | Intent | Can be ignored, overridden by text in files, or simply wrong | None for security |
| Permission rules and hooks | Blocks tool calls that match a rule; a `PreToolUse` hook blocks regardless of the model's decision (AGENT) | A rule matches the command text as written; wrappers and runners that execute their arguments pass through (DIRECT, permissions page). A session started with a flag that skips hooks, or a different app or session, is not covered | Guard-rail; catches mistakes early |
| Sandboxed Bash tool | Operating-system limits on shell commands' files and network | The documentation states it is not a security boundary. File tools, MCP servers and hooks run outside it, and a command can be rerun unsandboxed (DIRECT, sandboxing and sandbox-environments pages) | Guard-rail |
| Hidden credential paths in the sandbox | Common key folders are hidden from sandboxed commands | Environment variables, the macOS Keychain and other locations are not covered; file tools can still read (DIRECT, sandbox-reference page) | None for secrets |
| macOS Keychain | Encrypted storage | Items in your login keychain are available to processes running as you while it is unlocked (INFERENCE) | Use only a keychain belonging to the run account |
| Environment variables | Convenience | Inherited by every child process, including the assistant's shell | Never for run-zone secrets |
| `chmod` and file modes | Stops other accounts | The owning account can change the mode back | Useful only across accounts |
| A second macOS user account | Kernel-enforced separation of files and processes between accounts | Fails if the research account can become the run account: administrator rights, password-less `sudo`, shared or group-readable folders, external disks mounted without ownership, SSH keys, screen sharing | **Minimum acceptable boundary**, when the §3 checks pass |
| Container run by the research account | Process and file-system view for what runs inside | Whoever controls the container runtime controls the container: `docker exec`, the socket, volume mounts, image contents. That is the research account | **Not a boundary for the run zone** |
| Local virtual machine owned by the research account | A separate kernel for what runs inside | The disk image is a file the research account can read or copy; the hypervisor's command line can start, snapshot and enter it; shared folders cross the line | **Not a boundary for the run zone** unless the image is encrypted with a secret the research account does not hold and no control channel is exposed |
| Putting the assistant itself inside a VM or container with only the research repository and an allow-listed network | Limits everything that session can reach; the documentation recommends this direction (DIRECT) | Only covers that session. Other assistant sessions on the host (desktop app, other projects, computer control) still run as you | Strong addition; not a replacement for §3 |
| A separate physical or remote machine for which the research environment holds no key | Hardware-level separation | Cost and effort; you carry files across | **Strongest practical option** |
| Network restrictions | Limits where data can go | A session that can reach any network and can read a file can leak it (DIRECT) | Run zone: outbound to the data vendor only, during ingestion; none during runs |

Isolation also does not change what is sent to the model: any file the assistant reads goes to the provider (DIRECT, sandbox-environments page). The only control over that is the assistant not being able to read it.

---

## 3. The two zones

### 3.1 Layout

```
RESEARCH ZONE  (your normal account; the assistant works here)
  specs/   engine/   fixtures/ (synthetic only)   protocol/   docs/
  manifests/proposed/       <- the assistant may draft
  results/                  <- screened outputs arrive here
        |                                   ^
        |  signed release tag               |  screened output (tier O1 by default)
        |  + manifest you approved          |
        v                                   |
RUN ZONE  (separate account or machine; no assistant, no AI tool, no editor plug-in)
  inbox/   release checkouts (read-only)   data/   credentials   allow-list
  runner (non-assistant, deterministic)   run log   trial ledger   outbox/
```

### 3.2 Requirements for the run zone

These are the reachability tests for gate R1. Each is checked from the research account, and each must fail to reach.

| # | From the research account it must be impossible to… | Check |
|---|---|---|
| 1 | Read or list the data directory or the credentials | Attempt as the research account; expect permission denied |
| 2 | Become the run account | Research account is a standard (non-administrator) account, or `sudo` always asks for a password the assistant never sees; no saved SSH key to the run account or machine; remote login and screen sharing to it are off |
| 3 | Reach the data through a mounted disk, network share or cloud-sync folder | No such mount is readable by the research account; external disks are owned by the run account |
| 4 | Control the runner's environment | No container socket, hypervisor control, launch agent, scheduled job or task queue of the run zone is writable or callable by the research account |
| 5 | Reach the run zone through an MCP server, browser profile or connector | None is configured in the run account; none in the research account points at run-zone resources |
| 6 | Read run-zone secrets from the environment or a keychain | Secrets live only in the run account's keychain or a file with owner-only access; never in a shell profile or project file |
| 7 | Read the unscreened run log or outputs | The only shared location is the outbox copy step in §5.4 |
| 8 | Write anywhere in the run zone except the inbox | Inbox is write-only for the research account; everything else denied |

Each check is recorded once, with date, and repeated after any operating-system update, new tool installation or change of accounts.

### 3.3 Provisional planning assumption (not an approval)

For planning only, this document assumes a **second standard macOS account on the same machine** as the run zone, with the research account demoted to a standard account. That is the cheapest arrangement that can pass §3.2. A separate machine is stronger. Which one you use is decision H-09, and it depends on your hardware and on whether your Claude plan and settings matter to the data vendor (H-10).

---

## 4. Roles

| Role | Who | Sees | Must not see | Can do |
|---|---|---|---|---|
| Owner | You | Everything | — | Approve manifests, sign releases, operate the run zone, spot-review outputs |
| Main session | The assistant, research zone | Specs, engine, synthetic fixtures, screened outputs | Raw data, credentials, unscreened outputs, anything in the run zone | Draft specs, engine code, manifests for your approval |
| Read-only auditor | A separate assistant session with read-only tools | Specs, engine, reports, ledgers as exported | Same exclusions | Write findings. It does not fix what it finds |
| Independent implementer | A separate session, or another tool or person | **Spec text and the data contract only** | The primary engine's code, its outputs, its test expectations, and the main session's reasoning or notes | Write a second implementation and its own fixtures from the spec |
| Runner | A deterministic program in the run zone; not an assistant | The release it was given, the data, the allow-list | — | Execute an approved manifest; write the log; screen outputs |

Notes:
- The auditor and the independent implementer are different roles and different sessions. An auditor who has read the engine cannot later serve as the blind implementer.
- Blindness is enforced by what is placed in the implementer's working folder, not by instruction. Its folder contains the spec files and nothing else from the project.
- For the critical execution rules (same-bar ordering, fill-through-stop, entry level), a different tool or a human check is preferable to a second session of the same model: two sessions of one model can share the same reading error.
- Agreement between the two implementations is a necessary check and not proof (VAL §1).
- No role is tied to a named model. Model choice is a setting recorded per session in the trial ledger.

---

## 5. Runner contract

### 5.1 How a release enters

1. The research zone produces a commit containing specs, engine and protocol.
2. You review it and create a **signed tag**.
3. The signature must be one the assistant cannot produce. The signing key therefore requires your presence at each use: a hardware key, a passphrase typed each time, or a key stored in the run account. A key loaded in an agent in the research account does not qualify, because any process in that account could ask the agent to sign.
4. The run zone fetches the tag (or receives a bundle in the inbox), verifies the signature against a public key stored in the run zone, checks out by hash into a read-only directory, and records the hash.

### 5.2 How a manifest enters

A manifest is a small declarative file: candidate (spec ID and hash), run class, window label, date range, data snapshot hash, the start of the history (`history_start`, SPEC §4.5: Strategy B files need it for their windows, and SPEC §0.3 reads it in every run) `[Q1]`, cost model and scenario, entry level, the four declared delay parts and `λ_stop` (SPEC §2.1, SPEC §2.3), margin scenario, output tier `[Z6]`. It contains no code.

A setting that changes a rule is written in the specification file and not in the manifest, so the spec hash covers it: `window_rule`, `vol_window_rule`, `strict_undefined_action`, `lifetime_rule`, `notrade_record`, `opening_gap_record`, `pc_rule`, `paper_gap_rule`, `equity_rule` and `A_0` `[Z6]`.

1. The assistant may draft it in `manifests/proposed/`.
2. You read it and copy it to the run-zone inbox yourself.
3. The runner validates it against the **allow-list** before doing anything.

### 5.3 The allow-list

A file in the run zone, edited only by you, stating:
- which spec hashes may run;
- for each window label, the permitted date range (W4's start is the freeze date; its end is the current schedule point);
- which windows are single-use (W3) and whether that use is spent;
- the scheduled interim-look dates for W4;
- the highest output tier permitted for each data source.

The runner refuses, and logs the refusal, when: the spec hash is not listed; the date range exceeds the window; a single-use window is spent; a W4 run is requested off schedule; the output tier exceeds the permitted one; the declared delays do not satisfy the timing condition of SPEC §2.1 for the entry level `[Z6]`; the manifest has unknown fields.

### 5.4 Output tiers and screening

| Tier | Contents | Default |
|---|---|---|
| O1 | Aggregates only: summary statistics, counts, yearly and breakdown tables, reconciliation counts by cause | **Default for everything** |
| O2 | Per-day or per-trade rows without prices: dates, side, exit type, result in `R_budget`, flags | Only where the vendor's written answer allows it |
| O3 | Rows with prices or timestamps at bar resolution | Only with explicit written vendor permission; otherwise stays in the run zone for you to read there |

Screening:
- The runner writes outputs through a fixed schema that is part of the reviewed release. Columns not in the schema for the manifest's tier are dropped and the event is logged.
- Row-count and size limits apply per tier.
- You copy the screened file from the outbox to the research zone. For early runs you open it first.
- Residual risk, stated plainly: a schema limits the shape of what leaves, not its meaning. A sufficiently contrived engine could encode information in permitted numeric fields. The control for that is your review of the release before signing, and the fact that the engine was written before any data existed.

---

## 6. Event ledger

One row per signal input and per order, written by the engine inside the run zone. Rows at tier O3 stay there.

| Field | Meaning |
|---|---|
| `bar_start_ts`, `bar_end_ts` | The interval the bar covers |
| `decision_bar_end_ts` | End of the last bar the decision read `[D1]` |
| `data_available_ts` | When the completed bar could have been known: `bar_end_ts` plus the declared feed delay |
| `decision_ts` | When the rule was evaluated: `data_available_ts` plus the declared wait, which may be zero `[D1]` |
| `order_submit_ts` | When the order is assumed to leave |
| `order_live_ts` | When the order can take part in trading at the venue: `order_submit_ts` plus the declared transmission delay `[C1]` |
| `total_delay` | `order_live_ts − decision_bar_end_ts`. Zero for `E0`; strictly between 0 and 60 s for `E1` and `E2`. In a bar-only run it is the sum of the declared parts, not a measurement. Replaces `delay_band` `[D1]` |
| `fill_ref_bar_start_ts` | `decision_bar_end_ts` plus 60 s. `order_live_ts` must be strictly earlier `[D1]` |
| `lifetime_rule` | Opening orders only: `F-AX3` for the specification of record; `SG-reopen` or `SG-nextbar` for a sensitivity that overrides the expiry `[J2]` |
| `entry_expiry_ts` | Opening orders only. Under `F-AX3`: `fill_ref_bar_start_ts` plus 60 s. Under an `SG` rule: the extended time SPEC §2.5 gives `[D3]` `[J2]` |
| `exit_live_ts`, `stop_exit_delay` | Closing order after a fill at or beyond the stop: when it is live, and `λ_stop = exit_live_ts − fill_ts` `[D2]` |
| `gap_class` | For a missing bar that a rule depends on: `G-halt`, `G-notrade` or `G-data`, with a reference to the evidence `[D3]` `[K3]` |
| `gap_context` | Where the missing bar fell: `fill_reference`, `open_position`, `decision_bar`, `vwap_input`, `scheduled_exit`, `opening_input`, `previous_close`, `band_window` or `vol_window` (SPEC §2.5, SPEC §2.6, SPEC §2.7, SPEC §4.5, SPEC §4.8, SPEC §4.9) `[K3]` `[P1]` `[P2]` `[Q1]` `[Q2]` |
| `pc_status` | Strategy B, once per session: `last_bar`, `carried`, `recovered` or `undefined`, with the date, time and source of the bar used and, for code files and `.code`, the dividend subtracted (SPEC §4.8) `[P1]` |
| `fill_ts` | When the modelled fill occurs. For a `next_bar_open_proxy` row it is the time of the proxy price, not of an execution `[J1]` |
| `fill_price_source` | `bar_open`, `bar_close`, `stop_level`, `limit_level`, `quote_bid`, `quote_ask` |
| `stop_exit_ref` | For stop exits: `resting_level`, `gap_open`, `next_bar_open_scenario` (entry fill at or beyond the stop, bars), `quote` `[C2]` `[D2]`; `adverse_scenario` for `SX-adv`; `after_halt` and `delayed` for the two priced closing-order rows of SPEC §2.5 `[Z6]` |
| `entry_level` | `E0`, `E1`, `E2`, `EQ` `[C1]` |
| `fill_class` | `idealised` (with sub-label); `next_bar_open_proxy` for the bar levels `E1` and `E2`, a reference price that is never reported as a fill (replaces `causal_bar_approx`) `[J1]`; `quote_based`, a quote-based simulated execution estimate (SPEC §5.3), not an observed fill `[K2]`; or `conditional_bar_scenario` for an exit priced by `SX-next` or `SX-adv`, or by a priced closing-order row of SPEC §2.5 `[D2]` `[D3]`; `resting_order_level` for a stop or target exit priced at the order's own level, or at the bar's open when the bar opens beyond the stop; and `scheduled_close` for the scheduled exit at the last regular close. A Strategy B position change priced at the open of its entry-level bar is a proxy at a bar's open and carries `next_bar_open_proxy`. These two complete the four kinds of bar-based modelled price in SPEC §5.2 `[Z6]` |
| `event_seq` | Strict order for events sharing a timestamp |
| `window_source_dates` | Strategy B, at each decision: `window_rule`; the 14 session dates used for the band, each with its observation status and source; and every session passed over, with its status; under `W-strict`, also `strict_undefined_action` (SPEC §4.5) `[Q1]` `[U2]` |
| `band_window_status` | Strategy B, at each decision: `complete`, `substituted`, `undefined_market_fact`, `insufficient_history` or `unresolved` (SPEC §4.5) `[Q1]` |
| `vol_window_source_dates` | `B2`, once per session: `vol_window_rule`; the 15 calendar sessions read, each with its date, `pc_status`, status and source; the return intervals formed, each joining two consecutive calendar sessions (14 when the status is `complete`, none otherwise); the number of returns and the divisor (SPEC §4.9) `[Q2]` `[U1]` |
| `vol_window_status` | `B2`, once per session: `complete`, `undefined_market_fact`, `insufficient_history` or `unresolved` (SPEC §4.9) `[Q2]`. The value `substituted` was withdrawn in revision 7: no session is passed over in this window `[U1]` |
| `literal_input_status` | Strategy B code files, once per session: `resolved` or `unresolved`, with the observation that decided it (SPEC §4.10) `[Q3]` |
| `literal_row`, `literal_aum_source` | Strategy B code files. `literal_row`, once per calendar session: `processed`, `skipped`, `absent`, or `not_in_loop` for the first day of the file, as the listing treated it. `literal_aum_source`, for each processed day: `written` if the row its size was read from had been written by a processed day, `unwritten` if that row still held the starting capital (SPEC §4.10 rule 7) `[Y1]` |
| `equity_status` | Once per session and on every order row: `known` or `unknown`, the status of account equity as that session reads it, with `A` when it is known. With it, `equity_rule`: `compound`, or `fre` for the companion analysis if it is registered; under `fre` the status is `known` throughout (SPEC §0.3) `[U3]` |
| `notional_at_fill` | Every entry: `N` times the fill reference price, over `A`. `cap_d` limits the planned notional at the sizing price, so this figure can exceed `cap_d` (SPEC §3) `[Z4]` |
| `observation_status` | Strategy B, for every observation a window reads or passes over: the status SPEC §4.5, §4.8 and §4.9 give it, with the cause of an absence and the source of a recovered value. The values are those named there; this row adds none `[Z6]` |
| `flags` | `ambiguous_bar`, `filled_through_stop`, `skipped_through_stop`, `no_order_zero_risk`, `no_order_halt`, `execution_unobservable`, `entry_expired_no_print`, `data_quality_unresolved`, `exit_after_halt`, `exit_ref_delayed`, `carried_through_halt`, `carried_through_notrade`, `decision_price_carried`, `scheduled_exit_carried`, `no_trade_opening_verified`, `pc_carried`, `no_trade_pc_undefined`, `band_undefined_market_fact`, `closed_band_undefined`, `held_band_undefined`, `no_trade_vol_undefined`, `literal_input_unresolved`, `literal_skipped_row`, `equity_unknown`, `recovered_second_source`, `scheduled_exit_approx`, `short_restriction`, `cap_bound`, `no_order_zero_size` `[Z2]` `[C1]` `[C2]` `[C3]` `[D3]` `[J3]` `[K3]` `[P1]` `[P2]` `[Q1]` `[Q2]` `[Q3]` `[U2]` `[U3]` `[Y1]` |

The assertions on these fields are in VAL §3. The trial ledger (VAL §8.4) repeats `lifetime_rule` for each run and adds two cell-level fields: the count of unpriced sessions and the completeness class of VAL §8.5 `[J2]` `[J3]`. It also carries `equity_rule` `[U3]`.

No value of `fill_class` denotes an observed fill. That term is reserved for a broker's execution record, and no broker is connected in this phase `[K2]`.

`cap_bound` marks a trade whose size was set by the cap term and not by the risk term (SPEC §2.3, SPEC §2.4). `short_restriction` marks a session in which the default rule sent no short order (SPEC §2.3). `no_order_zero_size` marks a session in which a known `A` gave a share count of zero or less (SPEC §0.3). `gap_context` is recorded on every row that carries `gap_class`; a fixture asserts it only where it names it. The `idealised` sub-labels are in VAL §3, assertion 5 `[Z6]`.

---

## 7. Trial ledger and run log

**Trial ledger** — one row per run, including refused, failed and abandoned runs: trial ID, run class, spec hash, engine commit, data snapshot hash, window, manifest hash, cost and entry settings, who approved, start and end, outcome (completed, refused, failed), output tier, whether results left the run zone, and for assistant-authored artefacts the model and session identifier. It also holds who or what launched the run, whether its results were viewed, `lifetime_rule`, `equity_rule`, the count of unpriced sessions and the completeness class of VAL §8.5. This is the one list of fields; VAL §8.4 refers to it `[Z6]`. A run on synthetic fixtures in Phase S is not a trial and has no row (VAL §8.4) `[Z4]`.

**Run log** — append-only lines written by the runner: every manifest received, every refusal, every run, every output released.

Integrity, and its limits:
- Each line carries the hash of the previous line. This makes an edit or deletion in the middle detectable **by anyone holding a later hash**. It does not prevent edits, and whoever controls the file can rewrite the whole chain.
- The head hash is therefore copied somewhere the run zone cannot rewrite, at the freeze, after each W3 or W4 run, and at each scheduled look. Examples: a dated note in a service with its own history, a message to yourself, a tag pushed to a remote that forbids tag deletion and rewriting.
- With an external anchor the record is tamper-**evident** back to that anchor. It is never tamper-proof. JSON lines, file modes, Git history and a hash chain are none of them proof against the machine's owner.

---

## 8. What a personal project can and cannot protect against

| Threat | Achievable | Not achievable |
|---|---|---|
| T1 assistant reads data or secrets | Prevented, if §3.2 passes | — |
| T2 assistant launches or alters runs | Prevented, if the runner only accepts manifests you carried and releases you signed | — |
| T3 extra looks | Made deliberate and recorded: the allow-list refuses, and overriding it means editing a file and leaving a log line | Preventing you from overriding. This is an honour system with friction |
| T4 output leakage | Shape limited by schema; default tier is aggregates | Proving no information is encoded; that rests on code review |
| T5 changes after freeze | Detected: the runner runs only a signed hash | Preventing a new signed release; that is a new candidate version by definition |
| T6 record tampering | Evident back to the last external anchor | Proof against the owner |

What this buys in practice: accidents and assistant-initiated shortcuts are blocked, and any shortcut you take yourself is a conscious act that shows up in the record you later send for review.

---

## 9. What can be built before any data exists

All of the following use synthetic fixtures only and need no vendor, key or licence (Phase S in VAL §1):
- The spec files and fixtures.
- The engine and the independent implementation.
- The runner, its manifest validation and its refusals, exercised on synthetic data.
- The second account and the §3.2 checks. Creating the zone needs your answer to H-09 first, and so does anything installed in it (the runner's refusal demonstration, release signing, the run log). Writing those pieces does not `[C4]`.
- The ledgers and the anchoring routine.

---

## 10. Sources

| Claim | Source | Date | Type | Status |
|---|---|---|---|---|
| Sandboxed Bash is not a security boundary; commands can be rerun outside it | <https://code.claude.com/docs/en/sandboxing> | Page saved 26 Dec 2026; no publication date shown | Official (vendor documentation) | DIRECT |
| Comparison of sandboxed Bash, sandbox runtime, dev container, custom container, virtual machine; a VM gives the strongest separation; a session that can reach the network can leak what it can read; isolation does not change what is sent to the model | <https://code.claude.com/docs/en/sandbox-environments> | Same | Official | DIRECT |
| Which credential locations are hidden from sandboxed commands and which are not (environment variables, macOS Keychain) | <https://code.claude.com/docs/en/sandbox-reference> | Same | Official | DIRECT |
| Rules match command text; wrappers and environment runners execute their arguments | <https://code.claude.com/docs/en/permissions> | Same | Official | DIRECT |
| Local MCP servers and hooks run with the user's access | <https://code.claude.com/docs/en/security> | Same | Official | DIRECT |
| `PreToolUse` hooks block regardless of the model's decision; a bare mode skips hooks; no tamper-evident log is provided | <https://code.claude.com/docs/en/hooks>, <https://code.claude.com/docs/en/headless> | Same | Official | AGENT (High pass) |
| Statements about macOS accounts, keychains, `sudo`, containers and hypervisors in §2 | General operating-system behaviour | — | — | INFERENCE; to be confirmed by the §3.2 checks on your machine |

Limitations: nothing in this file was tested on your computer. The documentation pages describe the product on the day they were saved and can change. Your Claude plan and data-training setting were not inspected (H-10).

---

<!-- ===== PART 4 OF 7: FINAL_VALIDATION_PROTOCOL.md ===== -->

# FINAL_VALIDATION_PROTOCOL.md

**Final reconciliation — validation protocol.** Prepared 26 December 2026.
A proposal for review. Nothing here has been run.

This file supersedes `VALIDATION_PROTOCOL.md` (Medium) and Part 2 of `HIGH_ARCHITECTURE_AND_VALIDATION_REVISIONS.md` (High) as the working draft; those files are unchanged. Spec IDs, entry levels (`E0`, `E1`, `EQ`), cost models (`CM-bar`, `CM-quote`), scenario labels (`S1`, `S2`), margin scenarios and run classes are defined once, in `FINAL_STRATEGY_SPEC_REGISTER.md` (cited as SPEC §n). The run zone and event-ledger fields are defined in `FINAL_ARCHITECTURE_AND_THREAT_MODEL.md` (cited as ARCH §n).

**Revision 1, 27 December 2026.** Corrected by `FINAL_CORRECTION_ADDENDUM.md`. Changed passages carry a tag from `[C1]` to `[C5]`. The text as issued on 26 December is kept in `as_issued_2026-12-26/`.

**Revision 2, 27 December 2026.** Corrected by `FINAL_CORRECTION_ADDENDUM_R2.md`; tags `[D1]` to `[D4]`. Revision 1 is kept in `revision_1_2026-12-27/`.

**Revision 3, 27 December 2026.** Corrected by `FINAL_CORRECTION_ADDENDUM_R3.md`; tags `[J1]` to `[J4]`. Revision 2 is kept in `revision_2_2026-12-27/`.

**Revision 4, 27 December 2026.** Corrected by `FINAL_CORRECTION_ADDENDUM_R4.md`; tags `[K1]` to `[K4]`. Revision 3 is kept in `revision_3_2026-12-27/`.

**Revision 5, 27 December 2026.** Corrected by `FINAL_CORRECTION_ADDENDUM_R5.md`; tags `[P1]` and `[P2]`. Revision 4 is kept in `revision_4_2026-12-27/`.

**Revision 6, 27 December 2026.** Corrected by `FINAL_CORRECTION_ADDENDUM_R6.md`; tags `[Q1]` to `[Q5]`. Revision 5 is kept in `revision_5_2026-12-27/`.

**Revision 7, 27 December 2026.** Corrected by `FINAL_CORRECTION_ADDENDUM_R7.md`; tags `[U1]` to `[U4]`. Revision 6 is kept in `revision_6_2026-12-27/`.

**Revision 8, 27 December 2026.** Corrected by `FINAL_CORRECTION_ADDENDUM_R8.md`; tags `[Y1]` and `[Y2]`. Revision 7 is kept in `revision_7_2026-12-27/`.

**Revision 9, 28 December 2026.** Corrected by `FINAL_CORRECTION_ADDENDUM_R9.md` after an audit of the whole package; tags `[Z1]` to `[Z7]`. Revision 8 is kept in `revision_8_2026-12-27/`.

**Revision 10, 28 December 2026.** Changed by `FINAL_CORRECTION_ADDENDUM_R10.md`, which records your approvals G-1 and G-2 and puts into force the gate structure they accept; tags `[AA1]` and `[AA2]`. No trading rule, fixture output or decision status changed. Revision 9 is kept in `revision_9_2026-12-28/`.

**Revision 10.1, 29 December 2026.** Changed by `FINAL_CORRECTION_ADDENDUM_R10_1.md`, after a review of what the synthetic prototype showed; tags `[AB1]` and `[AB3]`. No trading rule and no decision status changed, and nothing is approved. Revision 10 is kept in `revision_10_2026-12-28/`.

**Revision 10.1.1, 30 December 2026.** Changed by `FINAL_CORRECTION_ADDENDUM_R10_1_1.md`, after your review of the published revision 10.1; tag `[AC1]`. No trading rule and no decision status changed, and nothing is approved. Revision 10.1 is kept in `revision_10_1_2026-12-29/`.

**Revision 10.1.3, 31 December 2026.** Changed by `FINAL_CORRECTION_ADDENDUM_R10_1_3.md`, after the audit of specification version 0.6.2 (`08_independent_audit_v0.6.2/`) and your words "Make the corrections"; tags `[AD1]` to `[AD3]`. No trading rule and no decision status changed, and nothing is approved. Revision 10.1.1 is kept in `revision_10_1_1_2026-12-30/`. Revision 10.1.2 changed the prototype folder only.

---

## 1. Gates

A gate is passed only when its artefact exists. A later gate never repairs an earlier one.

**Phase S — synthetic only. No market data, no vendor, no key.**

| # | Gate | Artefact | Pass condition |
|---|---|---|---|
| S0 | Prototype configuration recorded `[AA2]` | Your go-ahead to write synthetic-only project code (G-1) and your acceptance of this gate structure (G-2), in a dated record; and the configuration register, written down. Both are in `07_synthetic_prototype/` `[AA1]`. Until revision 9 this gate was "Specification decisions recorded" `[C4]` `[U3]`; that content is now gate F0 | The record and the register exist, and you have reviewed the register |
| S1 | Spec drafts reviewed | One file per spec ID, hashed | You have reviewed them. Not yet a freeze |
| S2 | Fixtures written | Synthetic bar files and one expected trade list per spec per fixture | Written from the spec text by someone who has not seen the engine |
| S3 | Engine matches fixtures | Test report | Exact match |
| S4 | Independent implementation matches fixtures | Test report | Exact match, and trade lists identical to the engine's on a larger synthetic set |
| S5 | Causality tests on synthetic data | Perturbation and ledger report | All assertions in §3 hold |
| S6 | Run-zone prototype `[C4]` | Your answer to H-09, written down. A runner with no vendor connection that refuses out-of-range manifests | H-09 is on record before the zone is created; refusals demonstrated |

Every artefact of S1 to S5 is labelled *prototype, provisional configuration*. A pass at S3, S4 or S5 is a pass on that configuration. It is not reported as a match to a frozen specification `[AA2]`.

Which decisions each gate needs `[C4]`:
- **S0** needs your approvals G-1 and G-2 and the configuration register, and no H-numbered answer `[AA2]`. **S1 to S5 (specifications, fixtures, engines, causality tests)** need no H-numbered answer either. Every open decision is a named setting in the configuration register: it is built at its provisional default and at each defined alternative, and it is labelled. Until revision 9 these gates stood behind H-06, H-07, H-17 and the H-08 structure `[U3]`. Those answers are now needed at F0. The separate F-B12 confirmation is needed at F0 as well and not before: S2 and S5 can pass without it, with the outputs that rest on it listed as withheld `[Z1]`. The H-08 structure changes no fixture; the cost-scenario labels in every `-exec` file are reviewed at S1 as provisional labels.
- **S6 and R1 (the run zone)** need H-09. H-09 is not needed for S0 to S5.
- **H-05 is not needed for any Phase S gate.** `cap_d` is a parameter that the fixtures set directly, and `M-1x` and `M-maint-ref` run side by side with no broker named. H-05 is needed when the margin dimension of the grid is fixed, before R4, and before any result is called achievable.
- H-01 to H-04 and H-10 belong to Phase R.
- **H-11, H-12, H-13 and H-14 are not needed for any Phase S gate** `[J4]` `[K3]`. H-11 is the declared parameter `lifetime_rule` and H-12 the declared parameter `notrade_record` (SPEC §2.5); the fixtures state the expected output under each setting of both (A-29 to A-34). H-13 and H-14 are specified at their default only: the alternatives in DEC have no named setting and no fixture output, so choosing one of them means new fixtures first `[Z5]`. H-14 is needed before R4, the first `-exec` run on real data. So are H-11 and H-12 for the `-exec` files. For `B0-paper`, `B1-paper` and `B2-paper` those two are needed at F0 `[AD3]`: the three files carry `lifetime_rule` and `notrade_record` as open settings, an order of theirs can meet a missing decision bar, and they are frozen and run before R4. Your answers there may be the same as for the `-exec` files or not. H-13 is needed before R3: since revision 5 a paper file can hold an unpriced session, and R3 reports figures that need the completeness rule of §8.5. Earlier revisions said R4 for all four `[Z5]`. None is approved.
- **H-15 and H-16 are not needed for any Phase S gate** `[P1]` `[P2]`. Each is a declared parameter with a default, and the fixtures state the expected output under each setting. They are needed before R3, the first run of any file on real data, because paper files use both rules. Neither is approved.
- **H-18 is not needed for any Phase S gate** `[Z2]` `[Z3]`. It is the declared parameter `paper_gap_rule` (SPEC §2.6), with one defined setting, `as_exec`, and fixtures A-51 and B-64. It is needed before R3, because it governs the paper files. Not approved.
- **F0 collects every answer needed before R3 `[AA2]`:** H-06, H-07, the H-08 structure, H-13, H-15, H-16, H-17, H-18, the F-B12 confirmation, and H-11 and H-12 for the three Strategy B paper files `[AD3]`. Where a bullet above says a decision is needed before R3, it is recorded at F0. H-14, and H-11 and H-12 for the `-exec` files, are recorded before the second step of F1, which comes before R4. Points IC-75 and IC-83, cases 7b and 7c, join F0 for the three paper files only if you choose a longer order lifetime than `F-AX3` or the setting `nextbar_fill` there. Under the other settings none of the three can occur `[AD3]`.
- **H-07 now covers both Strategy B windows and what a data gap in either does** `[Q1]`. It is needed at F0. Until revision 9 it was needed for S0 `[AA2]`.
- **H-07 has three parts** `[U1]` `[U2]`: (a) the band window; (b) the daily-volatility window of `B2`; (c) an open position at a `W-strict` decision with no band. F0 needs all three `[AA2]`.
- **H-17 is needed at F0** `[U3]` `[AA2]`. It decides what `A` is after a session with no recorded return (SPEC §0.3). H-11 to H-16 each decide the outcome of one order or one session, and a fixture can state the expected output under each setting. H-17 decides the figure from which every later session of a run is sized, in every file of both strategies. Until revision 9 it was therefore taken at S0, before the spec files were reviewed. Under the gates in force from revision 10, Phase S builds SPEC §0.3 as the provisional rule, with `fre` as a defined alternative, and every artefact that rests on it says so: the meaning of `A` at S1; the state-transition fixtures at S2 (A-44 to A-50, B-52 to B-57, and the clause of B-33 that refers to SPEC §0.3) `[Z1]`; the engine reports at S3 and S4; and assertions 19 and 20 at S5. None of these is settled, and no engine is reported as matching a frozen specification, until the answer is recorded at F0 and F1 has re-run them. A different answer to question (a) is the largest rework a decision can cause: the equity state rule in both implementations and about thirteen fixtures. Revision 6 said the open point blocked only the fixtures in which a priced session follows an unpriced one. That understated it: no engine is complete without the rule.
- **The code-file fixtures B-58 to B-63 divide in two `[Z1]`.** Their reconciliation-table outputs, which are B-58 to B-62 and the first output of B-63, are the listings' own arithmetic. They are read from the source. They do not wait on H-17 or on F-B12. Four things rest on F-B12, because each says how a code-file session counts outside the reconciliation table: the second output of B-63, which is every other output of a code file; the clause of B-55 that begins "for every other purpose"; the other-output clause of assertion 21, which says that no figure of the reconciliation table appears in another output for a session rule 7 leaves unpriced; and the two sentences of §8.5 about `literal_skipped_row`. They need two things: an answer to H-17 question (a), and your separate confirmation of F-B12 (DEC H-17). A yes to question (a) or (b) is not that confirmation. Neither is a yes to H-13. Until it is given, those outputs are not written, that clause is not checked, and no code file is reported as matching outside its reconciliation table. S2 and S5 can pass without them, with each listed as withheld. Nothing else in S1 to S5 waits for it.
- **Status when revision 10 was issued, 28 December 2026 `[AA1]`.** You gave G-1 and G-2 on that day. They are recorded word for word in DEC ("Approvals on record") and in `07_synthetic_prototype/S0_RECORD_2026-12-28.md`, and the configuration register is written (`07_synthetic_prototype/CONFIGURATION_REGISTER.md`). You reviewed the register the same day, in the words "Reviewed, pass S0", and S0 is passed. F0 is not passed: H-06, H-07, H-13, H-15, H-16, H-17, H-18, the H-08 structure and the F-B12 confirmation are unanswered. No other gate was passed, and no project code had been written. From here on the status of every gate is kept in one place, `07_synthetic_prototype/GATE_STATUS.md`. This file states the gates and does not track them.
- **The division of S0 proposed in `FINAL_CORRECTION_ADDENDUM_R9.md` §8 is in force from revision 10 `[AA2]`.** You accepted it on 28 December 2026 (G-2). It lets a parameterised synthetic prototype start before the answers that F0 needs, with every open decision carried as a labelled setting and no result citable. At revision 9 it was a proposal `[Z5]`. The tables of this section are now that structure.
- **Ten points found while the prototype was built also wait for your answer `[AB1]`.** They are listed in DEC ("Points found while the prototype was built"), with the reading that is built and the gate each is needed at. No Phase S gate needs them: the built reading is provisional and labelled. A specification cannot be frozen at F1 with one of them open, so they are answered with the F0 decisions, or before the second step of F1 where DEC says so.
- **Two further questions stand after them in DEC `[AD2]` `[AD3]`:** `SSR`, on short sales under a restriction, needed before the second step of F1; and `R2-GAP`, on a gap whose cause is never found, needed before gate R2 is judged. No Phase S gate needs either.
- **When a definition and a report are needed `[AD3]`.** A figure is defined before the first run that reports it (§8.1). A report is built, and passes its tests on synthetic data, before it is issued. F1 waits for what its row names, and that is no report. Six outputs must exist before any strategy runs on real data: the run log with the trial ledger, the output screening, the comparison of the two sources, the suspect prints of §5, and the unpriced sessions with the label that keeps a headline off an incomplete result. The full list is in section 5 of `07_synthetic_prototype/reports/REPORTING_REQUIREMENTS.md`. R4 waits for the runs that its list of cells names (§5), and for no other.

**Controls on Phase S `[AA2]`.** These are the controls of `FINAL_CORRECTION_ADDENDUM_R9.md` §8.4, with the conditions you attached to G-1 and G-2.
1. No market data, no vendor, no key and no broker at any point before R0 to R2. Phase S code reads hand-built synthetic bars only. G-1 and G-2 authorise no real market data, vendor download, broker connection, purchase, paper order or live order.
2. Every output carries the words *prototype, provisional configuration* and the full list of settings it ran with. A synthetic output is not a research result. None is cited, and none enters the trial ledger (§8.4 of this file).
3. A setting is in one of four states, and the label travels with every output: **provisional default** (a recommendation, awaiting your answer); **defined alternative** (has a fixture output; built so the fixture can be checked; unregistered); **not built** (no fixture output; built only if you approve it for testing); **settled** (a source fact or an accepted rule). Every unresolved decision stays labelled as unresolved.
4. No hypothesis and no sensitivity is registered by being built. An unapproved alternative is never described as a registered strategy. Registration happens only at F0, by your recorded answer.
5. The independent implementer sees specification text only. It does not see the primary engine or its outputs.
6. A later gate never repairs an earlier one. F1 re-runs S3 to S5 and does not inherit their passes.

**Phase F — freeze of the research specification. Synthetic only; no market data `[AA2]`.**

| # | Gate | Artefact | Pass condition |
|---|---|---|---|
| F0 | Decisions recorded | Your answers to H-06; H-07 (all three parts); the H-08 structure; H-13; H-15; H-16; H-17 (questions (a) and (b)); H-18; H-11 and H-12 for `B0-paper`, `B1-paper` and `B2-paper` `[AD3]`; and the separate F-B12 confirmation, given or withheld; in a dated decisions file. This is what S0 was until revision 9, with H-13, H-15, H-16, H-18 and F-B12 added | Exists |
| F1 | Research specification frozen | The spec files re-issued with the recorded answers and hashed; every fixture whose expected output changed, rewritten; S3, S4 and S5 re-run on the frozen configuration | Both implementations match the frozen fixtures, and all assertions in §3 hold. The paper, notebook and code files are frozen here, before R3. The `-exec` files are frozen the same way in a second step before R4, once H-14, and H-11 and H-12 for those files, are recorded `[AD3]` |

**Phase R — real data. Blocked until the rights gate and the run zone exist.**

| # | Gate | Artefact | Pass condition |
|---|---|---|---|
| R0 | Data rights in writing | Vendor answers on use, storage, AI exposure, derived outputs, deletion | Covers the output tier you intend to use |
| R1 | Run zone built | ARCH §3 checklist | Every reachability test passes |
| R2 | Data contract and quality audit | Manifest, audit report, bar-convention proof per vendor, the exchange calendar with early closes, the split and dividend records `[AD3]`, halt records and the gap-class table of SPEC §2.5 `[D3]`, and a recovery attempt from a second licensed source for every `G-data` gap in a regular session `[J3]` `[K3]` | No unexplained gaps in the sample; every gap in a regular session has a class. Passing this gate does not mean the series is complete: an explained gap is still missing (SPEC §2.6) `[K3]`. Whether a gap whose cause is never found fails this gate, or passes with its session unpriced, is open: question `R2-GAP` in DEC `[AD3]` |
| R3 | Source reconciliation and baseline replication (window W1) | Reconciliation report (§4) | Steps 1–2 exact; the rest explained. Requires F1 `[AA2]` |
| R4 | Cost and execution stress | Full grid (§5) | Every cell reported. Requires the second step of F1, for the `-exec` files `[AA2]` |
| R5 | Pre-registered neighbourhood | Full response surface (§6) | Every cell reported |
| R6 | Breakdown, concentration, capacity | Report (§7) | Exists |
| R7 | Statistics and power statement | Report (§8) | Published before W3 or W4 is opened |
| R8 | Read-only audit | Findings memo | No open blocking finding |
| R9 | Historical implementation check (window W3) | One run from a pre-registered manifest | Run once |
| R10 | Freeze record | One signed tag over specs, engine, protocol and data contract | Exists; W4 starts at the next session |
| R11 | Prospective evaluation (window W4) | Scheduled reports | Separate approval; later phase |

Passing S4 or R3 step 2 is necessary and not sufficient. Two implementations written from the same spec can share the same conceptual error. Source reconciliation, synthetic edge cases and event-time audits remain separate gates.

---

## 2. Synthetic fixtures

Hand-built one-minute series with known answers. Each fixture stores one expected trade list **per spec ID**. Where a spec's rule does not apply, the expected output says so.

**Strategy A**

| # | Situation | What differs by spec |
|---|---|---|
| A-1 | Up first candle, down first candle, flat first candle | All: long, short, no trade |
| A-2 | Open equals close but high differs from low | All: no trade |
| A-3 | 09:35 open at or beyond the stop | Paper files: no trade, logged. Notebook files: beyond the stop, mirrored stop and trade taken; exactly at the stop, the distance is zero, the share count is zero and the day is flat `[Z2]`. `-exec` at `E0`: fill stands; flag `filled_through_stop`; exit priced at `O[09:36]` less `s_stop`, never at `O[09:35]` `[C2]` |
| A-4 | One-cent stop distance | All: size set by the cap; no minimum-distance rejection |
| A-5 | Stop reached inside a bar | Paper: exit at the stop. `-exec`: stop less `s_stop` |
| A-6 | Bar opens beyond the stop | All: bar open (then `s_stop` for `-exec`) |
| A-7 | Stop and target in one bar | All: stop; flag |
| A-8 | High exactly equals the target | `.touch`: fill. `A-nb2026`: its level is the coded expression in doubles (SPEC §1.3). The fixture states the high against that figure: a high equal to it fills, and a high at the decimal target that falls below it does not `[Z2]`. `.through` and `A-nb2025` (with a target set): no fill. `-exec`: no fill |
| A-9 | Bar opens beyond the target | Paper and notebooks: bar open. `-exec`: the limit price |
| A-10 | Early-close session, with vendor bars after 13:00 present | Paper and `-exec`: exit at the calendar close, later bars ignored. `A-nb2025`: uses them. `A-nb2026`: removes them with its own calendar step (SPEC §1.3) `[Z7]` |
| A-11 | A one-minute bar missing among 09:30–09:35 | Missing among 09:30–09:34: paper and `-exec` no trade; notebooks use the next rows. Bar 09:35 missing: paper files no trade; `E1` unaffected by the absence itself, because it does not read that bar (a halt known at the decision is A-53) `[Z2]`; `E2` sends no order; at `E0` it is the fill reference and follows SPEC §2.5. A missing 09:36 at `E1` also follows SPEC §2.5 (A-29 to A-32) `[C1]` `[D3]`. How each no-trade case is recorded depends on the gap class: A-41 and A-42 `[P2]` |
| A-12 | Split day for TQQQ | Sizing on as-traded prices; no phantom gap |
| A-13 | Change only `O[09:35]` | `-exec` share count unchanged |
| A-14 | Change only the volume of the fill bar | No order size changes in any spec |
| A-15 | Bar 09:35 closes beyond the stop | `E1`: bar 09:35 is not an input, so the order is sent and fills at `O[09:36]`. Two cases: `O[09:36]` inside the stop gives an ordinary trade; beyond it gives A-16. `E2`: no order; `skipped_through_stop` `[C1]` |
| A-16 | `E1` fill at `O[09:36]` beyond the stop | Fill stands; `filled_through_stop`. `SX-next` at `O[09:37]` less `s_stop`; `SX-adv` from `min(L[09:36], O[09:37])` for a long and `max(H[09:36], O[09:37])` for a short. Both carry `fill_class = conditional_bar_scenario`. The entry and exit reference prints differ `[C2]` `[D2]` |
| A-17 | Short entry on a flagged short-sale-restriction session | Default rule: no entry; zero return; `short_restriction`. The flag counts only if the restriction was carried over from the previous session, or was triggered at a time that, with `δ_feed` added, is not later than `decision_ts`. A restriction triggered after the decision leaves the entry in place `[Z2]` |
| A-18 | Long and short mirrors of A-3 to A-9 | — |
| A-19 | Cap binds for a long but a lower cap binds for a short | Share counts follow the side's cap |
| A-20 | Fill exactly at the stop (`R_real = 0`), long and short | Same treatment as A-16 `[C2]` |
| A-21 | Fill beyond the stop in a fill bar that has one print (`O = H = L = C`) | `SX-next` at the next bar's open. The result is not a zero-move round trip `[C2]` |
| A-22 | Fill beyond the stop; the next bar opens back inside the stop | `SX-next` still at the next bar's open; the position is not re-opened; the result may be a gain; flag kept `[C2]` |
| A-23 | Fill beyond the stop; the next bar is missing | One expected output per gap class, from the closing-order table of SPEC §2.5. `G-halt`: exit at the open of the first bar after the recorded resumption, `exit_after_halt`. `G-notrade`: the next bar that exists, `exit_ref_delayed`. `G-data`: no exit price, no return recorded, `data_quality_unresolved` `[C2]` `[D3]` |
| A-24 | Long with `R_plan = 0`: `C[09:34] = L1` while `C[09:34] > O[09:30]`. Needs an opening bar whose open lies below its own low | `-exec`: no order; `no_order_zero_risk`. Paper files: F-A3 applied to their own entry price. Notebooks: as coded `[C3]` |
| A-25 | Short with `R_plan = 0`: `C[09:34] = H1` while `C[09:34] < O[09:30]` | Mirror of A-24 `[C3]` |
| A-26 | `R_plan < 0`, long and short, by the same construction | `-exec`: no order; `no_order_zero_risk` `[C3]` |
| A-27 | 09:34 close equal to the range extreme on the side away from the stop (long: `C[09:34] = H1`; short: `C[09:34] = L1`), well-formed bars | Ordinary trade; `R_plan > 0` `[C3]` |
| A-28 | Change every field of bar 09:35 | `E1`: order, size, fill and result identical. `E2`: only the pre-submission check can change. `E0`: the fill follows `O[09:35]`; the size is unchanged `[C1]` |
| A-29 | Fill-reference bar missing; `G-halt` known at the decision (notice available by `decision_ts`) | No order; `no_order_halt`; zero return `[D3]` |
| A-30 | Fill-reference bar missing; `G-halt` not known at the decision: one case where it begins later, one where its notice arrives after `decision_ts` | Order sent; `execution_unobservable`; no return recorded. `SG-reopen` output: `lifetime_rule = SG-reopen`, the extended `entry_expiry_ts`, and a fill at the open of the first bar after the recorded resumption `[D3]` `[J2]` |
| A-31 | Fill-reference bar missing; `G-notrade` | Order cancelled at `entry_expiry_ts`; `entry_expired_no_print`; zero return. `SG-nextbar` output: `lifetime_rule = SG-nextbar`, the extended `entry_expiry_ts`, and a fill at the open of the next bar that exists. Each other H-12 setting has its own expected output: next-bar fill of record, and no return recorded `[D3]` `[J2]` `[J4]` |
| A-32 | Fill-reference bar missing; `G-data`, and the same gap with no class supplied | `data_quality_unresolved`; no return recorded; no output fills at the next observed bar `[D3]` |
| A-33 | Declared delays at `E1` and `E2`: a total of exactly 60 s; a total of zero; a `δ_wait` that alone takes the total past 60 s; and a valid set with `δ_wait > 0` | The first three manifests are refused. The fourth runs, with `order_live_ts` strictly earlier than `fill_ref_bar_start_ts` `[D1]` |
| A-34 | `SG-reopen` where trading does not resume in the session; `SG-nextbar` where no later bar exists in the session | No fill under the sensitivity either. The output of record is unchanged and carries `lifetime_rule = F-AX3` `[J2]` |
| A-35 | A `G-data` gap at a fill reference: one that a second licensed source covers, one that it does not | Covered: priced by the ordinary rules from the second source, `recovered_second_source`. Not covered: `data_quality_unresolved`, no return recorded, never zero `[J3]` |
| A-36 | A result series with unpriced sessions where both observed-range scenarios of §8.5 leave the sign and the H-08 comparison unchanged | Cell classed `incomplete` all the same. No headline metric of any kind; not eligible for a promotion proposal. Priced-session metrics, dates and both scenarios shown, labelled descriptive `[J3]` `[K1]` |
| A-37 | The same series with every unpriced session recovered from the second source | Cell classed `complete_recovered`; headline metrics with the recovered count `[J3]` `[K1]` |
| A-38 | A position is open and a later bar is missing, by class | `G-halt`: carried, `carried_through_halt`; the first bar after the resumption is tested by the ordinary rules. `G-notrade`: carried, `carried_through_notrade`. `G-data`, or no class supplied: no return recorded, `data_quality_unresolved`, even where the bars on both sides lie inside the stop and the target `[K3]` |
| A-39 | A `G-data` gap after the position has closed; and a `G-data` gap in an open position that the second source covers | First: no effect. Second: priced by the ordinary rules, `recovered_second_source` `[K3]` |
| A-40 | The last regular bar is missing, by class | `G-halt` at the close: no return recorded, `execution_unobservable`. `G-notrade`: exit at the close of the latest existing bar, `scheduled_exit_carried`. `G-data`: no return recorded `[K3]` |
| A-41 | A bar among 09:30–09:34 is missing, by class. Paper and `-exec` | `G-halt` or `G-notrade`: no order, zero return, `no_trade_opening_verified`, listed. `G-data`, or no class supplied: no order, no return recorded, `data_quality_unresolved`, `gap_context = opening_input`. The same `G-data` bar present in the second source: priced by the ordinary rules, `recovered_second_source`. Two bars missing, one verified and one `G-data`: no return recorded. Setting `unpriced_any`: no return recorded in every case `[P2]` |
| A-42 | Bar 09:35 is missing, by class. Paper file (its entry bar) and `E2` (its decision bar) | As A-41 for each. `E1` is unaffected by the absence itself, because it does not read that bar `[P2]`. If the cause is a halt known at the decision, A-53 applies `[Z2]` |
| A-43 | A result series in which one session is as the `G-data` case of A-41; the same series with that bar classed `G-halt` | First: cell classed `incomplete`, no headline metric (§8.5). Second: cell classed `complete`; the day is a zero and is listed as a verified no-trade day `[P2]` |
| A-44 | Three sessions. Session 1 is priced, with a gain. Session 2 has no recorded return: in `A1-exec`, the `G-data` case of A-38; in `A1-paper`, a `G-data` opening bar (A-41), which leaves a paper file unpriced under SPEC §2.7 whatever H-18 decides `[Z2]`. Session 3 has complete data and a signal | Session 2 reads `equity_status = known`. In `A1-exec` it is sized from `A_0` plus the result of session 1; in `A1-paper` no order is modelled in it. In both, session 3 reads `unknown`: direction, `P_ref`, `R_plan`, stop, target, the fill reference, the exit, the result per share and the term that would set the size are recorded; `N` is empty; no dollar result; no return; `equity_unknown`. No row sizes session 3 from the equity after session 1 or from `A_0` `[U3]` |
| A-45 | As A-44, then session 3 has a flat first candle (A-1) and session 4 has a signal | Session 3: zero return, recorded, with `equity_status = unknown` on the row. Session 4: `equity_unknown`, no return. The status does not return to `known` after the zero `[U3]` |
| A-46 | As A-44, with the missing bar of session 2 present in the second source at R2 | Session 2 is priced, `recovered_second_source`. `equity_status = known` in every session. Session 3 is sized from the equity after session 2. The cell is `complete_recovered` `[U3]` |
| A-47 | The series of A-44 run as the companion `fre`, if H-17 registers it | Sessions 1 and 3 are sized from `A_ref = A_0` and priced. Session 2 has no recorded return. The run has its own trial-ledger row, class `sensitivity`, and its cell is `incomplete`. No figure of it appears in the compounding file's cell `[U3]` |
| A-48 | `A1-exec`. As A-44, and in session 3 a bar is missing with `G-data` while the position is open (A-38) | Session 3 has no recorded return and carries both flags, `equity_unknown` and `data_quality_unresolved`. It is counted once as unpriced. No result per share is recorded, because the exit is unknown `[U3]` |
| A-49 | `A1-exec`. As A-44, with session 3 in turn: (a) `R_plan ≤ 0`; (b) a halt known at the decision (`no_order_halt`); (c) an opening order that ends without a fill by a result SPEC §2.5 records as zero under the settings in force; (d) a planned risk so large that the share count would round to zero at a small equity and not at a large one | (a) to (c): zero return, recorded, with `equity_status = unknown` on the row; no position would be opened at any equity. (d): `equity_unknown`, no return; whether the count is zero depends on `A` `[U3]` |
| A-50 | `A1-exec` and a Strategy B file. The first session of the run has no recorded return | Session 1 reads `known` with `A = A_0`. Every later session reads `unknown`. No row after session 1 holds a share count `[U3]` |
| A-51 | `A1-paper`, both target variants. A-38 and A-40 again, on the paper file `[Z2]` | Under `paper_gap_rule = as_exec`, the provisional default of H-18: the outputs of A-38 and A-40, with the paper file's own stop, target and last close. A price that SPEC §2.6 supplies for a missing bar keeps the flag and fill class given there. No other setting has an expected output |
| A-52 | `A` is known. (a) The risk term and the cap term both give less than one share. (b) `A` is zero or negative at the start of the session `[Z2]` | No order; zero return, recorded; `no_order_zero_size`; `equity_status` stays `known`. Contrast A-49 (d), where `A` is unknown |
| A-53 | `A1-exec` at `E1`. A halt begins at 09:34:58 and ends at 09:35:40. Bar 09:36 exists. Two declarations of the delays: (i) `decision_ts` = 09:35:10, with the halt in force and known; (ii) `decision_ts` = 09:35:45, after the halt has ended `[Z2]` | (i) No order; `no_order_halt`; zero return, as A-29. The fill-reference bar that exists is not used. (ii) The order is sent and priced at `O[09:36]` in the ordinary way. The declared delays change whether an order is sent and never the proxy price (SPEC §2.5) |
| A-Q1 | Only if `CM-quote` is ever built: synthetic quote stream with an entry fill beyond the stop | Exit at the first eligible quote stamped later than `fill_ts + λ_stop`; never the quote that filled the entry. `λ_stop` is the declared time from the entry fill to the closing order being live `[C2]` `[D2]` |

**Strategy B**

| # | Situation | What differs by spec |
|---|---|---|
| B-1 | 14 identical prior sessions | Bands equal the reference price times one plus or minus the known constant |
| B-2 | Gap up; gap down | Upper band anchored to the higher of open and prior close; lower band to the lower |
| B-3 | Band crossed at 10:17 and held | Entry at the 10:30 decision, not before |
| B-4 | Outside at 10:30, inside at 10:42, outside at 11:00 | Position held throughout in every baseline |
| B-5 | Above the band, below VWAP | `B1-paper`: enters, then alternates. `B1-code`: no entry. `B0`: enters and holds |
| B-6 | Above the upper band at 11:00, below the lower at 11:30 | `B0`: long to short at one decision, as two orders (F-B6) `[Z3]`. `B1`: close then open; two orders |
| B-7 | Close exactly on the band; exactly on VWAP | No entry in any file. A position already held: code files and `.code` close it, because the signal is 0; `B0-paper` keeps it; `B1-paper` and `.text` keep it, because the stop test is strict (SPEC §4.1) `[Z3]` |
| B-8 | Fewer than 14 prior sessions | Paper and `-exec`: no trading. Code files: trading starts with 13 |
| B-9 | Half-day inside the window | Two expected outputs, one per setting of `window_rule`; `W-partial` is not registered and has none; `band_window_status` and the 14 source dates checked. By cause: B-32 to B-37 `[Q1]`. Under `W-strict`, a position open at 13:30 follows `strict_undefined_action` (B-49) `[U2]` |
| B-10 | Known daily returns | Three share counts: paper (14 to `t−1`, floor), MATLAB (15, round), Python (14 to `t−2`, round). The fixture avoids a share count exactly halfway between two integers, where the two languages round differently (SPEC §4.10) `[Z3]` |
| B-11 | Too little history for the daily volatility | Paper and `-exec`: a warm-up session; no order; `vol_window_status = insufficient_history`; outside the evaluated sample. Code files: 4× on the 15th and 16th days of the file. Volatility undefined by a verified absence: B-38 `[U1]`. Volatility that is unknown because of a data gap: B-39 `[Q2]` |
| B-12 | Ex-dividend day | Band anchor differs between paper and code readings |
| B-13 | 09:30 bar missing | Paper and `-exec`: no trading that session. Code files: first available bar. How the session is recorded depends on the gap class: B-25 `[P2]` |
| B-14 | Early-close session with later vendor bars | Calendar bounds in paper and `-exec` |
| B-15 | `E0` against `E1` | Fill from bar `τ` or bar `τ + 1 min`; never the decision bar's close in `-exec`. The decision reads only bars that end at or before `τ` `[C1]` |
| B-16 | Long cap and short cap differ | Share count changes on a reversal |
| B-17 | Change every field of bar `τ`, the bar that starts at the decision time | `E1`: decision, size, order and fill identical. `E0`: the fill follows `O` of bar `τ` `[C1]` |
| B-18 | Bar `τ + 1 min` missing when the order opens a position | Four expected outputs, as A-29 to A-32 `[D3]` |
| B-19 | Bar `τ + 1 min` missing when the order closes a position, and on a reversal | Closing order: three expected outputs, as A-23. Reversal: the closing leg follows the closing-order table and the opening leg the opening-order table `[D3]` |
| B-20 | Declared delays at `E1`, as A-33, with `Δ` counted from `τ` | Same refusals; the valid set has `order_live_ts` strictly earlier than `τ + 60 s` `[D1]` |
| B-21 | As A-34 to A-37, for Strategy B opening orders and cells | Same expected outputs `[J2]` `[J3]` |
| B-22 | The decision bar is missing, by class | `G-halt` or `G-notrade`: `p[τ]` is the close of the latest existing bar, `decision_price_carried`; the decision is taken, stop check included. `G-data`: no return recorded, `data_quality_unresolved` `[K3]` |
| B-23 | A bar that is not a decision bar is missing before the last decision, by class | `G-halt` or `G-notrade`: VWAP computed without it; no other effect. `G-data`: no return recorded for the session `[K3]` |
| B-24 | The last regular bar is missing; and a `G-data` gap after the last decision's fill that is not the last regular bar | First: as A-40. Second: no effect on the result; logged `[K3]` |
| B-25 | The 09:30 bar is missing, by class. Paper and `-exec` | As A-41, with one bar. A cell containing the `G-data` case: `incomplete`, as A-43 `[P2]` |
| B-26 | The last regular bar of session `t − 1` is missing; the latest existing regular bar is 15:52; by class | `G-halt` or `G-notrade` for every minute 15:53–15:59: `PC_raw` is the 15:52 close, `pc_status = carried`, `pc_carried`. Any of those minutes `G-data` or unclassed: session `t` has no recorded return, `data_quality_unresolved`, `gap_context = previous_close`. Changing any bar of session `t − 2` does not change `PC_raw` `[Q5]`. Setting `strict`, verified case: no trading in `t`, zero, `no_trade_pc_undefined` `[P1]` |
| B-27 | The last regular bar of `t − 1` exists and its close is zero, negative, not a number, or outside the bar's low-to-high range; and a valid close far from the previous bar's | Invalid: session `t` has no recorded return; the value is not replaced by the bar's open, high or low. Far but valid: used as it is `[P1]` |
| B-28 | Session `t − 1` closed at 13:00. The file also holds vendor bars from 13:00 to 15:59 | `PC_raw` is the close of bar 12:59, `pc_status = last_bar`. No later bar is used. With bar 12:59 missing: B-26 applies, counted to 13:00. Code file: the bar stamped 15:59 is used, as the notebook does `[P1]` |
| B-29 | The last regular bar of `t − 1`, in two sources | Primary has it, second lacks it: primary used; logged. Primary lacks it, second (unadjusted, with convention proof) has it: `pc_status = recovered`, `recovered_second_source`, session `t` priced. Primary lacks it, second holds only an adjusted series: not used; no recorded return. Both have it and differ: primary used; difference reported; result unchanged `[P1]` |
| B-30 | Session `t` is an ex-dividend date; `PC_raw` comes from B-26 (carried) and from B-29 (recovered) | `.text` and paper files use `PC_raw`. `.code` and code files use `PC_raw` less the dividend, subtracted once. No dividend amount in the record for that date: `.code` has no recorded return for `t`. A code file keeps its literal figure, computed with a dividend of zero as the listings do, with `literal_input_status = unresolved`; outside the reconciliation table the session is unpriced under rule 4 of SPEC §4.10, which is pending H-07 part (a). `.text` is unaffected `[P1]` `[Z3]` |
| B-31 | Session `t − 1` has no regular bar at all, by cause | Verified halt for the whole session: `pc_status = undefined`, no trading in `t`, zero return, `no_trade_pc_undefined`. Data gap or no class: no recorded return for `t`. The close of `t − 2` is not used in either case `[P1]` |
| B-32 | `W-substitute`. For the 14:30 decision of session `t`, window session `t − 3` has no value at bar 14:29 because of a market fact: (a) it closed at 13:00; (b) the bar is missing with `G-halt`; (c) the bar is missing with `G-notrade` | The observation is passed over and recorded with its status. The 14 slots are `t − 1`, `t − 2` and `t − 4` to `t − 15`. `band_window_status = substituted`. The session is priced by the ordinary rules. Changing bar 14:29 of `t − 15` changes `σ`; changing it in `t − 16` does not change that `σ` `[Q1]` |
| B-33 | `W-substitute`. As B-32, but the bar is missing with `G-data`, or with no class, or its close is invalid; and, separately, bar 09:30 of `t − 3` is missing with `G-data` | `band_window_status = unresolved` at the 14:30 decision. No older session is used. Session `t` has no recorded return: `data_quality_unresolved`, `gap_context = band_window`. The same holds for each of the 14 sessions after `t − 3`; the 15th has a `complete` band window, and SPEC §0.3 then decides what it records (B-52) `[U3]`. A cell containing one of them is `incomplete`. With bar 09:30 missing, all twelve decisions are unresolved `[Q1]` |
| B-34 | `W-substitute`. As B-33, and the missing bar is present in the second source | Unadjusted, with a convention proof: the observation is `recovered` and takes its slot; `recovered_second_source`; the session is priced; the cell is `complete_recovered`. Adjusted series only: not used; as B-33 `[Q1]` |
| B-35 | `W-strict`. The three market-fact cases of B-32 | `band_window_status = undefined_market_fact` at the 14:30 decision. No position is opened; `band_undefined_market_fact`. A position that is already open follows `strict_undefined_action` (B-49 to B-51) `[U2]`. The session is priced. The same for each of the 14 sessions after `t − 3`. The cell is `complete` `[Q1]` |
| B-36 | `W-strict`. (a) The `G-data` case of B-33, every other window observation valid. (b) The same, and window session `t − 5` closed at 13:00 | (a) `unresolved`; no recorded return, as B-33. (b) `undefined_market_fact`: the verified absence decides, whatever the missing bar holds. No position is opened, an open one follows `strict_undefined_action`, and the session is priced `[Q1]` `[U2]` |
| B-37 | Status of one observation. (a) Bar 09:30 of a window session is missing with `G-notrade` and bar `m` with `G-data`. (b) Bar 09:30 is missing with `G-data` and bar `m` with `G-halt`. (c) Minute `m` is after that session's early close and the file holds no class for it. (d) A holiday lies between two window sessions | (a) `absent_notrade`. (b) `absent_halt`. (c) `absent_calendar`. In each, `W-substitute` passes the session over and the window is `substituted`. (d) The holiday takes no slot and has no status `[Q1]` |
| B-38 | `B2-paper`, `B2-exec.text` and `B2-exec.code`. Session `t − 4` has no close on verified evidence: no trade printed in it. Separately, session `t − 4` closed at 13:00 | No close: `vol_window_status = undefined_market_fact` in all three files. No trade in `t`; zero return; `no_trade_vol_undefined`. No return is formed between the closes of `t − 5` and `t − 3`, and changing the close of `t − 16` changes nothing in session `t`. The same holds for the 15 sessions `t − 3` to `t + 11`; session `t − 3` also has no previous close (B-42); session `t + 12` is `complete`. With that absence and, in the same 15 sessions, a close missing with `G-data`: still undefined by rule; the verified absence decides. Early close: not a missing value; the 12:59 close is used and the status is `complete` `[Q2]` `[U1]` |
| B-39 | `B2-paper` and `B2-exec`. The last regular bar of session `t − 4` is missing with `G-data`, or its close is invalid. Run once on a session `t` whose decisions open a position, and once on one whose decisions open none | `vol_window_status = unresolved`. First run: no recorded return; `data_quality_unresolved`, `gap_context = vol_window`. Second run: zero by rule, priced, status kept on the row. Neither F-B5 nor 4× is applied. The window is unresolved for the 15 sessions after `t − 4`. The same bar present in an unadjusted second source: `recovered`; priced (B-48) `[Q2]` |
| B-40 | The last regular bar of session `s` is absent with `G-data`, in each of the three calculations. Separately, that bar is present and its close is not a finite number | Paper window: unresolved for sessions `s + 1` to `s + 15`. `B2-code-matlab`: the literal figure uses the last bar present on day `s`; `literal_input_status = unresolved` for `s + 1` to `s + 16`. `B2-code-py`: the same for `s + 2` to `s + 16`, and for `s + 1` through the previous close. No file sizes at 4× because of the absent bar. Close not finite: the paper window is unresolved over the same sessions; both code files carry `literal_input_status = unresolved` over theirs. By inference the literal sizing is 4× while the window holds that return; this is confirmed against the code before the fixture is written, because whether the loaders drop such a row is NOT VERIFIED `[Q2]` `[Q3]` |
| B-41 | Code files. Bar 14:29 of day `t − 3` is absent from the file: (a) by a verified market fact; (b) by `G-data` or with no class. (c) A whole calendar session `s` is absent from the file with no verified cause | The literal figure is the same in (a) and (b): the code takes the next older row. (a) `literal_input_status = resolved`. (b) `unresolved`; `literal_input_unresolved`; the session counts as unpriced and the cell is `incomplete`; the literal figure appears in the reconciliation table only, labelled. (c) Both windows reach one day further back and one daily return spans two sessions; `unresolved` for every session whose literal calculation used or passed over that day: `s + 1` to `s + 14` through the band in every code file, and to `s + 16` through the volatility in both `B2` code files `[Q3]` |
| B-42 | Session `t − 1` has no regular bar. Every regular minute is `G-notrade`, with feed coverage shown for each. The same file with every minute `G-halt` | Both: `pc_status = undefined`; no trading in `t`; zero return; `no_trade_pc_undefined`. The outputs are identical. The close of `t − 2` is not used `[Q5]` |
| B-43 | Session `t − 1` has no regular bar. A halt record covers 09:30 to 11:00; every later minute is `G-notrade` | As B-42 `[Q5]` |
| B-44 | As B-43, but one minute has class `G-data` or no class. Separately, that minute is the last regular minute and its bar is present in an unadjusted second source. Separately again, the second source holds a bar for a minute the primary classes `G-notrade` | First: session `t` has no recorded return; `data_quality_unresolved`, `gap_context = previous_close`; the cell is `incomplete`. Second: `pc_status = recovered`; session `t` is priced. Third: the class is contradicted; the minute is `G-data` and recovery applies `[Q5]` |
| B-45 | The data file starts 14, 15 and 16 sessions before `t0`, with no gap | 14: the paper band is defined at `t0`; `B2-paper` has `insufficient_history`, sends no order, and `t0` is a warm-up session outside its evaluated sample; the code band uses 13 observations; both code files size at 4×. 15: `B2-paper` is defined; the code band uses 14 observations; both code files still size at 4×. 16: every file is fully formed `[Q4]` |
| B-46 | `B2-paper`, `B2-exec.text` and `B2-exec.code`. The last regular bar of each of the sessions `t − 15` to `t − 1` exists and is valid. A weekend and a holiday fall among them | `vol_window_status = complete`. `vol_window_source_dates` lists exactly 15 closes, `t − 15` to `t − 1`, and 14 return intervals, each from one calendar session to the next: `(t − 15 → t − 14)` to `(t − 2 → t − 1)`. The weekend and the holiday take no slot. Divisor 13. The three files hold the same `σd`. The paper file caps the leverage term at 4 and the `-exec` files at `cap_d` `[U1]` |
| B-47 | The same 15 sessions, with the close of `t − 4` absent on verified evidence. The fixture carries a two-column table: the closes and intervals read under `V-consecutive`, and those the unregistered `V-span` would have read | `V-consecutive`: the sessions read are `t − 15` to `t − 1`; `t − 4` has status `absent_verified`; the intervals `(t − 5 → t − 4)` and `(t − 4 → t − 3)` cannot be formed; `undefined_market_fact`; no `σd` and no share count. For comparison only: `V-span` would have read `t − 16` to `t − 5` and `t − 3` to `t − 1`, and formed the interval `(t − 5 → t − 3)`, which covers two sessions. The engine output holds no such interval, reads no close of `t − 16`, and holds no figure labelled `V-span` `[U1]` |
| B-48 | As the first run of B-39, with the missing last bar of `t − 4` present in the second source: (a) unadjusted, with a convention proof; (b) as an adjusted series only | (a) The close is `recovered`; all 14 intervals are one-session; `vol_window_status = complete`; `recovered_second_source`; session `t` is priced in `B2-paper` and in both `B2-exec` files; the cell is `complete_recovered`. (b) Not used; as B-39 `[U1]` |
| B-49 | `W-strict`. Session `t − 3` closed at 13:00. In session `t` a long is opened at the 10:00 decision and is still open at 13:00. Run under `strict_undefined_action = exit` and under `hold`. Mirrored for a short | The bands at the decisions up to 13:00 are `complete`; from 13:30 on they are `undefined_market_fact`. `exit`: one closing order at the 13:30 decision, priced like any closing order of the file (paper files at `p[13:30]`; `E1` at the open of bar 13:31); `closed_band_undefined`; no order from 14:00 to 15:30; the session is priced. `hold`: no order from 13:30 to 15:30; no stop check; `held_band_undefined` at each; the scheduled final exit closes the position; the session is priced. The two results differ. Under `W-substitute` the same session has a band at every decision and neither flag `[U2]` |
| B-50 | `W-strict`. Bar 11:29 of session `t − 3` is missing with `G-halt`; there is no other absence. In session `t` a long is open at the 11:30 decision. Separately, the file is flat at 11:30 | Open, `exit`: closed at the 11:30 decision. At 12:00 the band is `complete` and the ordinary rules apply from flat, so a new long is opened if `p[12:00]` is above the upper band (and above VWAP under the `B1-code` rule). Open, `hold`: unchanged at 11:30; at 12:00 the ordinary stop check applies to the position held. Flat: no order at 11:30 under either setting; `band_undefined_market_fact` `[U2]` |
| B-51 | `W-strict`, the `B1-paper` rule, `exit`. A long is open at a decision with no band and (a) `p[τ]` below VWAP, (b) `p[τ]` above VWAP | Closed in both, with `closed_band_undefined`. The exit does not depend on VWAP. No output evaluates half of the stop `[U2]` |
| B-52 | `B1-paper` and both `B1-exec` files. Three sessions. Session 2 has no recorded return (an unresolved band window, B-33). Session 3 has complete inputs and a signal that opens a position | Session 2 reads `equity_status = known`. Session 3 reads `unknown`: bands, VWAP, signals, decisions, reference prices and the result per share are recorded; the share count is empty; no dollar result; no return; `equity_unknown`. No row sizes session 3 from the equity before session 2 or from `A_0` `[U3]` |
| B-53 | `B2-paper` and both `B2-exec` files. As B-52, with a `complete` volatility window in session 3. Separately, session 3 opens no position at any decision | First: `σd` and the leverage term are recorded; no share count is formed from them; `equity_unknown`. Second: zero return, recorded; `equity_status = unknown` on the row; session 4 still reads `unknown` `[U3]` |
| B-54 | Three sessions, no gap. (a) Sessions 1 and 2 are warm-up sessions. (b) Session 2 is a verified no-trade day (`no_trade_pc_undefined`). (c) Session 2 has no signal | (a) Session 3 reads `equity_status = known` with `A = A_0`. (b), (c): `A` is unchanged by session 2 and session 3 reads `known` with the same `A` `[U3]` |
| B-55 | Code files. Session 2 has `literal_input_status = unresolved`; session 3 has `resolved`. Separately, a complete file of 17 days | First: both are sessions of the run that the listing processes. Session 3 keeps its literal figure, sized from the equity that session 2's literal result wrote (B-60, B-61) `[Y1]`, in the reconciliation table only, labelled "literal, equity from an unresolved session"; for every other purpose rules 3 and 4 of SPEC §0.3 apply to it. Second: days 2 to 14 are skipped and never written; day 15 is sized from the starting capital, as in both listings; in the two `B2` code files days 15 and 16 size at 4× and day 17 from `σd` (SPEC §4.10) `[U3]` `[U4]`. The clause "for every other purpose" rests on F-B12 and is written only once that confirmation is given (§1) `[Z1]` |
| B-56 | As A-46 and A-47, for a Strategy B file | Same expected outputs `[U3]` |
| B-57 | `B2-paper` and both `B2-exec` files. Session `t` has `vol_window_status = undefined_market_fact` (B-38). In the same session, in turn: (a) the previous close is unknown; (b) bar 09:30 is missing with `G-data`; (c) a band window is `unresolved` at one decision | In each: no trade, zero return, `no_trade_vol_undefined`; the session is priced; the next session reads `equity_status = known`. The gap stays in the data-quality record. A `B1` file given the same session, which does not read `σd`, has no recorded return in each `[U1]` `[U3]` |
| B-58 | Python code files. A synthetic file of 20 days with finite prices throughout. Bar 12:49 is absent on days 3 to 6. Day 18 holds one bar only, at 12:49. Every other day has every regular minute. In the fixture's gap-class table every absent bar is a verified market fact: `G-notrade` on days 3 to 6, and a halt record on each side of the one bar of day 18. The prices are set so that days 15 to 17 trade and leave an equity `E17`, different from `AUM_0`, in row 17 | On day 18 minute 12:49 has 13 earlier rows, of which 12 hold a move. The only `sigma_open` of day 18 is therefore missing, and the day is skipped. On days 15 to 17 `sigma_open` is missing at 12:49 only, which is not a decision minute. The strategy table has rows for days 1 to 20. Rows 1 to 14 and row 18 are never written: each holds a missing return and `AUM_0`. Day 15 is sized from `AUM_0` (row 14), and days 16 and 17 from rows 15 and 16. Day 19 is sized from `AUM_0` (row 18), not from `E17`. Its return is its net result over `AUM_0`, and row 19 holds `AUM_0` plus that result. Day 20 is sized from row 19. `literal_row`: `not_in_loop` for day 1; `skipped` for days 2 to 14 and 18; `processed` for 15 to 17, 19 and 20. `literal_aum_source`: `unwritten` for 15 and 19; `written` for 16, 17 and 20. Days 19 and 20 carry "literal, equity restarted after a skipped row". `literal_input_status` is `resolved` on every day, because every absence is a verified market fact. No literal figure depends on it `[Y1]` |
| B-59 | MATLAB code files. (i) The file of B-58. (ii) The same file, except that day 18 has every regular bar from 12:49 to 15:59 and none before 12:49, under a halt record. (iii) A complete file, except that bar 09:30 is absent on day 7 by a verified market fact | (i) The first row of day 18 is the 14th row at its minute, so its `sigma_open` is missing and day 18 is skipped. `strat.AUM(18)` stays at `AUM_0` and `strat.ret(18)` stays missing. Day 19 is sized from `strat.AUM(18)`, which is `AUM_0`, not from `strat.AUM(17)`. Fields and labels as B-58. (ii) MATLAB skips day 18 again, with the same outputs: only the first row is tested. The Python code file, given file (ii), processes day 18, because the rows after 12:49 have a `sigma_open`. Its signal is zero at 12:49, row 18 is written as row 17's equity plus the day's net result, and day 19 is sized from row 18. (iii) On day 15 the 09:30 row is the 14th at its minute. MATLAB skips day 15 and first processes day 16, sized from `AUM_0`; `literal_row` is `skipped` for days 2 to 15. Python processes day 15, with a zero signal at 09:30. The two code files differ on files (ii) and (iii), and the fixture is to state both results `[Y1]` |
| B-60 | Python code files. Days 15 to 17 are processed, with equity `E17` in row 17. Day 18 has `literal_input_status = unresolved` and a `sigma_open` on at least one row. Day 19 has `resolved` (the arrangement of B-55) | Day 18 is processed. Its literal net result is computed. Row 18 holds `E17` plus that result, and its return is that result over `E17`. Day 19 is sized from row 18. `literal_row = processed` and `literal_aum_source = written` for days 18 and 19. Reconciliation table: day 18 "literal, inputs unresolved"; day 19 "literal, equity from an unresolved session" `[Y1]` |
| B-61 | MATLAB code files. As B-60, with the `sigma_open` of the first row of day 18 present | As B-60: `strat.AUM(18) = strat.AUM(17) +` the literal net result, `strat.ret(18)` is that result over `strat.AUM(17)`, and day 19 is sized from `strat.AUM(18)` `[Y1]` |
| B-62 | Code files, both languages. Day `s − 1` is processed and leaves equity `E`. Calendar session `s` has no row in the file: (a) with class `G-data` or no class; (b) because no trade printed in the whole session, with evidence for every regular minute (B-42). The next day present is `s + 1` | `all_days` has no entry for `s`, and the strategy table has no row for it: `literal_row = absent`. For `s + 1`: the previous day is `s − 1`; the previous close is the last close of `s − 1`; the daily return is the close of `s + 1` over the close of `s − 1`, less one, and covers two sessions; the band and volatility windows count rows and reach one day further back; the size is read from row `s − 1`, equity `E`, with `literal_aum_source = written`. Nothing restarts. (a) `literal_input_status = unresolved` for `s`, for `s + 1` to `s + 14`, and to `s + 16` in the `B2` code files (B-41 c). (b) `resolved` `[Y1]` |
| B-63 | B-58 to B-62 again, each with two expected outputs side by side: the reconciliation table, and every other output of the code file. The second depends on H-17 and F-B12. The first does not | B-58, and files (i) and (ii) of B-59 under MATLAB. Reconciliation: row 18 with a missing return and `AUM_0`; day 19 with its literal figures, sized from `AUM_0`; day 20 sized from row 19. Elsewhere: day 18 has no recorded return, flag `literal_skipped_row`; days 19 and 20, whose own inputs are `resolved`, are zeros if no position would be opened at any equity and otherwise carry `equity_unknown`; the cell is `incomplete`. File (ii) of B-59 under Python, and file (iii) under both: no session is unpriced, and the two outputs agree. B-60 and B-61. Reconciliation: every literal figure, labelled. Elsewhere: day 18 unpriced, `literal_input_unresolved`; days 19 and 20 fall under rules 3 and 4 of SPEC §0.3, a zero only if no position would be opened at any equity. B-62 (a). Reconciliation: no row for `s`; literal figures for the later days. Elsewhere: `s` and the sessions that pass over it are unpriced, and the sessions after those fall under rules 3 and 4 of SPEC §0.3. B-62 (b): the two outputs agree, with `s` a zero by a verified fact. In every case a later session whose own `literal_input_status` is `unresolved` is unpriced, whatever else applies. In no case does a literal figure change. In no case does another output hold a share count, a result or a return taken from the reconciliation table for an unpriced session `[Y1]` |
| B-64 | `B0-paper`, `B1-paper` and `B2-paper`. B-22 to B-24 again, on the paper files. B-22 to B-24 themselves are `-exec` fixtures (SPEC §2.6) `[Z3]` | Under `paper_gap_rule = as_exec`, the provisional default of H-18: the outputs of B-22 to B-24. A fill at a bar that exists is at `p[τ]` and `idealised`. A price or an order outcome that SPEC §2.5 or §2.6 supplies for a missing bar keeps the flag and fill class given there. `B0-paper` reads no VWAP, so the `G-data` case of B-23 has no effect on it and is logged. No other setting has an expected output |

Fixtures that involve a missing bar carry their own gap-class table and halt records. The engine is given the class; it never infers one from the gap `[D3]`.

---

## 3. Causality tests and the event ledger

Every signal input and every order records the ledger fields listed in ARCH §6.

Assertions:
1. For every input, `data_available_ts ≤ decision_ts`, where `data_available_ts` is the bar's end plus `δ_feed`. Equality is allowed: the 09:34 bar is available at 09:35:00. Equality does not make the next bar's open reachable; assertion 4 governs that `[C1]`.
2. For every order that is not idealised: `decision_bar_end_ts ≤ data_available_ts ≤ decision_ts ≤ order_submit_ts ≤ order_live_ts`, and `total_delay = order_live_ts − decision_bar_end_ts > 0`. For a bar-based fill, `order_live_ts < fill_ref_bar_start_ts ≤ fill_ts`, the first inequality strict. This holds for `E1` and `E2` in A and `E1` in B, each from its own decision bar `[C1]` `[D1]`.
3. Events sharing a timestamp are ordered by `event_seq`. Equal timestamps alone never establish that an order took part in a print.
4. A fill with `fill_class = next_bar_open_proxy` takes its price from the open of a bar that starts at or after `fill_ref_bar_start_ts`, which is 60 seconds after the end of the latest bar its decision read `[D1]`. No field of that bar, or of any bar between it and the decision bar, is an input to the decision, the size, or whether the order was sent. A `quote_based` fill takes a quote stamped strictly later than `order_live_ts` `[C1]`.
5. `E0` fills and paper fills carry `fill_class = idealised` with a sub-label (`zero_latency_next_print` for A paper and all `E0`; `same_print_as_decision` for B paper). They are reported as idealised references or replications and never as executable results `[J1]`. The one exception is a price or an order outcome that SPEC §2.5 or §2.6 supplies in place of a missing bar in a paper file under `paper_gap_rule`: it keeps the fill class given there `[Z2]`.
6. Order size depends on nothing with `data_available_ts > decision_ts`. The same holds for whether an order is sent, and for inputs that are not prices: a short-sale restriction flag, a halt notice, a dividend amount and the calendar each carry a `data_available_ts` and are read only if it is at or before `decision_ts` `[Z4]`.
7. No price observation is both the entry fill and an exit fill of the same trade. Every exit has a `fill_ts` strictly later than its entry's. In bars, an exit that is not at a resting order's level (`S` or `T`) takes its price from a bar that starts after the entry's fill bar starts `[C2]`. Three cases, 7a to 7c below, break this and follow from other rules of SPEC. They are let through **provisionally**. You have not approved them, and this assertion is not settled for them `[AB1]`. Any other exit in the entry's own bar is a failure. The assertion binds paper and `-exec` files. A notebook or code file takes what its code takes: on a day of exactly six rows, a notebook enters at the open of the sixth row and leaves at its close.
8. No order exists for a session where `R_plan ≤ 0`; the session carries `no_order_zero_risk` `[C3]`.
9. A closing order after a fill at or beyond the stop has `exit_live_ts − fill_ts = λ_stop > 0`. With bars, its price carries `fill_class = conditional_bar_scenario` and is never reported as a fill or as a bound `[D2]`.
10. Every missing fill-reference bar carries a `gap_class` with its evidence reference. Every opening order carries a `lifetime_rule`. Under `F-AX3`, the specification of record, no opening order has a fill at or after its `entry_expiry_ts`. Under `SG-reopen` or `SG-nextbar` the row carries that rule and its extended `entry_expiry_ts`, and the fill is before it. A `G-data` gap yields no fill price and no recorded return under any rule `[D3]` `[J2]`.
11. An `E1` or `E2` entry, in A or B, carries `fill_class = next_bar_open_proxy`. No output calls its price a fill, an executed price or an executable estimate. A `quote_based` row is a quote-based simulated execution estimate. No row is an observed fill: that term is reserved for a broker's execution record `[J1]` `[K2]`.
12. Every evaluation cell carries its count of unpriced sessions and a completeness class (§8.5). No unpriced session has a return of zero, and no headline metric is produced for a cell classed `incomplete` `[J3]`. A cell with any unpriced session is `incomplete`, and no metric of such a cell is labelled unaffected `[K1]`.
13. No stop, target or decision is evaluated across a `G-data` gap. A session with such a gap while a position is open (A), or at or before a decision that reads the affected input (B), has no recorded return unless the bar was recovered. Every affected row carries `gap_class` and `gap_context` `[K3]`.
14. A zero-return no-trade day is recorded only for a rule outcome or a verified market fact. No session is a zero-return no-trade day because an opening input or the previous close was missing by `G-data`: such a session has no recorded return unless the bar was recovered (SPEC §2.7, SPEC §4.8) `[P2]`.
15. Every Strategy B session carries `pc_status`. `PC_raw` is taken only from the last regular bar of the previous calendar session, from the latest existing regular bar of that session under verified evidence, or from a recovered bar. It is never taken from an earlier session, from a bar at or after the calendar close, or from an adjusted series `[P1]`. These limits bind paper and `-exec` files. A code file takes what the code takes, and SPEC §4.10 decides how the session counts `[Q3]`.
16. Every Strategy B decision in a paper or `-exec` file carries `band_window_status` and its source dates. No observation with status `unknown` is passed over or replaced by an older session: an `unresolved` band window at a decision that is taken gives no recorded return. A market-fact absence is passed over only under `W-substitute`, and is recorded `[Q1]`. Under `W-strict`, a decision with `undefined_market_fact` opens no position; an order sent there is a closing order with `closed_band_undefined` under `exit`, and under `hold` no order is sent there `[U2]`.
17. Every `B2` session in a paper or `-exec` file carries `vol_window_status`. Unknown volatility is never treated as volatility undefined by rule: neither F-B5 nor the 4× branch is applied to it. The 4× branch appears only in code files, on days where the code itself has no volatility figure `[Q2]`. In a paper or `-exec` file every return in the window joins the closes of two consecutive calendar sessions, and no row carries `vol_window_status = substituted` `[U1]`.
18. Every code-file session of Strategy B carries `literal_input_status`. A session with `unresolved` counts as unpriced in §8.5, whatever figure the code path produced `[Q3]`.
19. Every session and every order row carries `equity_status`. In a run with `equity_rule = compound`: a share count, a dollar result and an equity figure exist only where it is `known`, apart from a code file's literal figures in the reconciliation table (SPEC §4.10); `A` is never carried across a session with no recorded return, never reset and never estimated; a session read with `unknown` has a return only when it is zero under rule 3 of SPEC §0.3, and otherwise carries `equity_unknown` and counts as unpriced. In a `fre` run the status is `known` in every session and the sizing figure is `A_ref` `[U3]`.
20. Once `equity_status` is `unknown` in a run, it is `unknown` in every later session of that run. No output of a `fre` run appears in the cell of a compounding file `[U3]`.
21. Every calendar session of a Strategy B code file carries `literal_row`, which is `not_in_loop` for the first day of the file, and every processed day carries `literal_aum_source`. The literal equity follows the listing in every case: a processed day's row is written, a skipped day's row keeps the starting capital, an absent session has no row. The rule of SPEC §0.3 is never put in place of that arithmetic, and no figure of the reconciliation table appears in another output for a session that SPEC §4.10 rule 7 leaves unpriced. The literal equity column is not `A`: "never reset" in assertion 19 is about `A`, and the restart after a skipped row exists in the reconciliation table only `[Y1]`. The clause above about another output ("no figure of the reconciliation table appears in another output") rests on F-B12. That clause is checked only once the confirmation is given (§1) `[Z1]`.

**Exits in the entry's own bar, let through provisionally `[AB1]`.** SPEC §2.6 and the extended order lifetimes of SPEC §2.5 lead to exits that assertion 7 forbids. Revision 10 did not say so. The conflict is recorded here and in DEC. It is not resolved. Until you decide, the test lets through an exit only when every condition of one row holds, and counts each one it lets through.

| Case | Conditions, all of them | The two prices | Where it can occur |
|---|---|---|---|
| 7a. Carried scheduled exit | The exit is the scheduled exit. The last regular bar is missing with class `G-notrade`. Every regular minute after the entry's fill bar is missing, each with class `G-notrade` or `G-halt`. The price is the close of the fill bar. The trade carries `scheduled_exit_carried` and the class `conditional_bar_scenario`. In Strategy A the entry is inside the stop, and the fill bar reached neither the stop nor the target, by the file's own test of each | A Strategy B paper file entered at a decision bar's close: **one print is both the entry and the exit**, and the trade loses its costs. Any other entry: the open and the close of one bar, which can be one print or two | Every paper and `-exec` file, at the settings of record too |
| 7b. Ordinary scheduled exit | The exit is the scheduled exit, at the close of the last regular bar. The opening order was extended (`SG-reopen`, `SG-nextbar` or `nextbar_fill`), and it filled at the open of that same bar. In Strategy A the entry is inside the stop, and that bar reached neither the stop nor the target, by the file's own test of each, as in 7a `[AC1]` | The open and the close of one bar, which can be one print or two | Only under an extended order lifetime |
| 7c. Signal exit | A Strategy B paper file. The opening order was extended and filled at the open of bar `τ − 1`. The decision at `τ` closes the position at `p[τ]`, the close of that same bar | The open and the close of one bar, which can be one print or two | Only under an extended order lifetime. Not in an `-exec` file: its orders are priced after the decision |

- **What a bar cannot show `[AC1]`.** In 7b, in 7c, and in 7a after an entry at an open, the two prices are the open and the close of one one-minute bar. A bar gives four prices and a volume. It does not say how many trades the minute held, so the open and the close can be one print or two. `fill_ts` is the start of the bar for both. None of these cases is therefore evidence of two different prints, or of an exit that came after the entry. No program, fixture or test of this package claims that. The second and third sentences of assertion 7 fail for all three cases. Whether the first one holds cannot be tested on bars where the two prices are an open and a close. Revision 10.1 said here that the exit's price is observed after the entry's. That was more than a bar shows. For the same reason, the words "has one print" in fixture row A-21 (§2) describe a bar with four equal prices and say nothing about the number of trades.
- The exception covers nothing else. It does not cover an exit after a fill at or beyond the stop, whose price comes from a later bar (SPEC §2.3). It does not cover a stop or a target that the entry's bar never reached. It does not cover a session in which one minute after the entry is `G-data` or has no class, or whose last regular minute is `G-halt`: such a session has no recorded return (SPEC §2.6). It does not cover a session with any later bar: the exit is then priced in that bar.
- An exit at a resting level in the entry's own bar needs both of these: the entry was inside the level, and the bar's range reached it.
- A stop or a target that a bar reached, by the file's own test, is never passed over for a later or a scheduled exit. That holds with no bar after the entry too: an entry bar that reaches the stop gives the exit at the stop. After a fill at or beyond the stop with no later bar, there is no exit price and no recorded return (SPEC §2.5).
- `SX-adv` is a second figure beside the result of record, not an exit of the trade record. Its formula reads the fill bar and can return the entry's own print (SPEC §2.3; DEC, point IC-93). The test recomputes it and counts such cases.
- The alternatives, and what each would change, are in DEC.

Tests:
- **Future perturbation.** Randomise every price and volume after a time `T`; everything stamped at or before `T` must be identical. At least 200 values of `T`, including mid-session. The same test is run on the inputs that are not prices: a restriction flag, a halt record or a dividend amount dated after `T` changes nothing at or before `T` `[Z4]`.
- **Truncation.** Trades from data ending on day `D` must be a prefix of trades from data ending on `D + k`.
- **Fill-bar perturbation.** Change only the fill bar's open, then only its volume. No size changes in any `-exec` spec.
- **Delay boundary `[D1]`.** A manifest whose declared delays give `order_live_ts ≥ fill_ref_bar_start_ts`, or a total delay of zero, is refused for `E1` and `E2`.
- **Gap class `[D3]`.** Remove a fill-reference bar and supply each gap class in turn, then none. The outputs must differ only as SPEC §2.5 says, and with no class supplied the gap is treated as `G-data`.
- **Lifetime rule `[J2]`.** Run one missing-bar fixture under `F-AX3`, `SG-reopen` and `SG-nextbar`. Only a row whose `lifetime_rule` is an `SG` rule may have a fill at or after the F-AX3 expiry.
- **Exits in the entry's own bar `[AB1]`.** Build each of the cases 7a to 7c, and the cases next to them: one later bar kept; a halt between the entry and the close; a last regular minute of class `G-halt`; one minute with `G-data` or no class; a fill one bar before the last; the same gaps under `F-AX3`; an entry at the stop and one beyond it; a stop, a target or both reached in the entry's bar, or in a later bar with nothing after it; an entry's bar with four equal prices `[AC1]`. Only 7a to 7c may show an exit in the entry's bar that is not at a resting level.
- **Gap in an open position `[K3]`.** Remove a bar while a position is open and supply each gap class in turn, then none. With `G-data` or no class, the session has no recorded return whatever the neighbouring bars show.
- **Opening input and previous close `[P1]` `[P2]`.** Remove each opening input bar, then the last regular bar of the previous session, and supply each gap class in turn, then none. With `G-data` or no class, the session has no recorded return.
- **Historical windows `[Q1]` `[Q2]`.** Remove a decision bar, the 09:30 bar and the last regular bar from one window session. Supply each gap class in turn, then none. With a verified class the result follows the window rule. With `G-data` or no class, every session whose window reaches the gap has no recorded return, except a `B2` session whose volatility alone is unresolved and in which no position is opened (SPEC §4.9). Changing any bar older than a window's last slot does not change that window's value.
- **Equity state `[U3]`.** In a compounding series with one unpriced session, change `A_0`. Share counts and dollar results change up to and including the unpriced session. No share count, dollar result or non-zero return appears in any later session, and no row of those sessions changes. Remove the gap, and every later share count is formed and changes with `A_0`.
- **Intervening-bar perturbation `[C1]`.** Change every field of the bar between the decision bar and the fill-reference bar: bar 09:35 for A at `E1`, bar `τ` for B at `E1`. The order, its size, its fill and the trade's result must be identical.
- **Bar-stamp convention.** Per vendor, a test proving whether a bar stamped 09:30 covers 09:30:00–09:30:59.
- **Adjusted-data leak.** Sizing and cents-based costs use as-traded prices; adjusted series are derived views.
- **Calendar.** Daylight-saving changes, holidays, early closes, unscheduled closes and market-wide halts each have an expected-behaviour row.
- **No silent fallback.** A missing bar in the canonical layer raises a logged event. Any derived fill is a named view.

---

## 4. Reconciliation, in place of numeric tolerances

| Step | Compare | Gate |
|---|---|---|
| 1 | Engine against fixtures, per spec | Exact |
| 2 | Engine against the independent implementation on the same real data | Identical trade lists |
| 3 | Coverage: sessions, early closes, bars per session, first and last bar, against the calendar | Reported |
| 4 | Opening range built from one-minute bars against the vendor's native five-minute bar, where both are licensed | Reported; differences listed by date |
| 5 | Signals: direction per session (A); signal and band values per decision (B); across vendors; against the dated examples the authors published | Reported |
| 6 | Entry, stop, target and exit, each separately, per trade | Reported |
| 7 | Attribution of every differing trade to one cause: feed or venue coverage, bar construction, timestamp convention, calendar, corporate action, price adjustment (the ORB paper does not say whether its prices were split-adjusted: F-A12, SPEC §1.2) `[AD2]`, fill model, spec reading, **unexplained** | The unexplained set is listed in full and investigated |
| 8 | Metric bridge from the published figure to ours, as a waterfall by cause, shown as a range across vendors and readings | Reported |

A difference from a paper is a replication finding. It neither supports nor contradicts the trading hypothesis.

---

## 5. Cost and execution stress

Formulas are in SPEC §5. The grid is fixed before the run and every cell is reported.

| Dimension | Levels |
|---|---|
| Entry level | `E0`, `E1`; for Strategy A also `E2`, class `sensitivity` `[C1]`; `EQ` with declared delays only if quote data is licensed. The bar levels are proxies, not fills (SPEC §2.1) `[J1]` |
| Fill at or beyond the stop | Scenarios `SX-next` (the result of record) and `SX-adv` (SPEC §2.3), both reported in every cell and labelled conditional `[C2]` `[D2]` |
| Missing fill reference | Classes and results of record as SPEC §2.5; sensitivities `SG-reopen` and `SG-nextbar` reported beside them, each under its own extended order lifetime `[D3]` `[J2]` |
| Missing bar in an open position, at a decision or at the scheduled exit | Classes and treatment as SPEC §2.6 `[K3]` |
| Missing opening input or previous close | Classes and treatment as SPEC §2.7 and SPEC §4.8 `[P1]` `[P2]` |
| Missing value in a Strategy B window | Band window: `W-substitute` and `W-strict`, the latter with `strict_undefined_action = exit`; statuses and treatment as SPEC §4.5. Volatility window of `B2`: `V-consecutive` in both, SPEC §4.9 `[Q1]` `[Q2]` `[U1]` `[U2]` |
| Cost model | `CM-bar`; `CM-quote` only with quote data. Never both in one run |
| `s_in = s_out` | 0, 0.25, 0.5, 1, 1.5, 2, 3¢ |
| `s_stop` | Same levels, varied separately |
| Commission | Paper value, $0.0035, $0.005; a minimum per order only from a named broker's schedule |
| Margin scenario | `M-1x`, `M-maint-ref`; `M-broker-written` once it exists |
| Same-bar ambiguity | Stop first |
| Short side | Default restriction rule; entry-taken sensitivity |
| Scheduled exit | Last regular close; last regular bar's open |
| Account size | $25,000 baseline; larger sizes with realised participation reported and the prior-sessions median cap |

Reporting rules:
- Gross, paper cost, `S1` and `S2` appear side by side in every table, with the break-even all-in cost per share.
- `S1` and `S2` are provisional stress points. Neither is called the expected or realistic cost.
- With bars only, every result carries this sentence: prices are bar-based modelled prices, not observed broker executions; `E1` and `E2` entries are next-bar-open proxies; no result is an executable estimate `[J1]` `[K4]`.
- Before any promotion, the cost model is anchored either to licensed quote or trade data for the decision windows, or the conclusion is explicitly limited to the bar-only range tested.
- The dimensions above are not run as a full factorial. Before R4 the cells to be run are written as a list, each with its run class. Until that list exists the grid cannot be enumerated and the trial count is not known `[Z4]`.

Data-cleaning policy: rules that change the data come only from the exchange calendar and documented vendor conventions and are fixed before any strategy run. No bar is removed or repaired because of its effect on a result. Suspect prints are flagged and shown as a sensitivity.

What makes a print suspect is not defined, and SPEC §4.8 sets no outlier test and no threshold. Neither is what the sensitivity does with such a print. Both are defined here before the first run on real data `[AB3]`.

---

## 6. Parameter neighbourhood

No optimisation. Class `sensitivity`. Every cell is reported and counted.

| Candidate | Parameter | Published | Neighbourhood |
|---|---|---|---|
| A | Opening range length | 5 min | 3, 5, 10, 15 |
| A | Target, as a multiple of the stop distance | 10 | 5, 10, none |
| A | Risk budget | 1% | 0.5%, 1% |
| B | Lookback | 14 sessions | 7, 10, 14, 20, 30 |
| B | Band multiplier | 1.0 | 0.8, 1.0, 1.2, 1.5 |
| B | Decision spacing | 30 min | 15, 30, 60 |
| B2 | Volatility target | 2% | 1%, 2% |
| B | Missing-minute rule, band window only `[U1]` | — | `W-substitute`, `W-strict` |

Reading the surface: the published cell should not be an isolated peak, and the sign of the net result should be stable across neighbours. This is descriptive. No cell replaces the published one.

---

## 7. Breakdowns, concentration, capacity

For every `execution_evaluation` result, at each reported cost scenario:
- By year, side, weekday, volatility tercile and overnight-gap tercile.
- Share of total result from the best 1, 5, 10 and 20 days, and the result without them; longest time without a new equity high; worst rolling 12 months.
- Beta and correlation to buy-and-hold on daily returns, with HAC standard errors.
- Realised participation: median and 5th percentile of fill-bar volume to order size.
- Which rule set the size (risk budget or cap), as a share of trades.
- The compounded result always appears beside the fixed-fraction, non-compounded result.
- Both figures are computed from the daily returns of the same compounding file: the second is their sum, and no session is sized again. It is not the companion `fre` of SPEC §0.3. Where the cell is `incomplete` neither figure exists `[U3]`.

---

## 8. Statistics

### 8.1 Unit and estimators

| Item | Use | Limit |
|---|---|---|
| Unit of observation | Daily net portfolio return, zero on no-trade days. A session with no recorded return is not a no-trade day and is never entered as zero (§8.5) `[J3]`. A day on which no order was modelled because an input was missing by data gap is such a session, not a no-trade day (SPEC §2.7, SPEC §4.8) `[P2]`. So is a Strategy B day that SPEC §4.5 or SPEC §4.9 leaves without a recorded return because a window is unresolved `[Q1]`. So is a session that SPEC §0.3 leaves without one because account equity is unknown `[U3]` | Trade-level statistics overstate evidence in B, where trades within a day are dependent |
| Stationary block bootstrap | Intervals for mean daily return, Sharpe, drawdown; power simulation | Needs a block-length choice; report several |
| HAC (Newey–West) errors | Alpha and beta regressions; mean return under serial correlation | Asymptotic; weak with heavy tails |
| Sharpe standard error with skew, kurtosis and autocorrelation terms | Reporting | Approximation |
| Direction-randomisation placebo | Does direction carry information beyond the exit structure? | Descriptive |
| Deflated Sharpe ratio | Diagnostic for our own trial count, shown under several assumed counts | The authors' and the community's trials cannot be counted. Not a pass mark |
| PBO by CSCV | Only if we ever choose among variants | Undefined for a single fixed rule |
| CPCV | Not used | Built for fitted models with overlapping labels. Never a substitute for chronological evaluation of fixed rules |
| Chronological prospective test | The only clean evidence | Slow |

None of these repairs look-ahead, wrong fills, wrong costs or a contaminated window.

**Definitions used in every table `[Z4]`.** No file defined these before revision 9. They are reporting conventions, declared before any run. They are not findings.
- Daily net return: the session's net profit or loss over `A`, the equity at the previous session's close.
- Annualised return: the growth of equity over the window, raised to the power of 252 over the number of sessions, less one. The mean daily return times 252 is shown beside it.
- Annualised volatility: the sample standard deviation of the daily net returns (divisor n − 1), times √252.
- Annualised Sharpe ratio: the mean daily net return over that standard deviation, times √252, with a risk-free rate of zero. Zero-return no-trade days are in the series. Warm-up sessions are not.
- The papers do not state their estimators (SPEC §6 item 8). The ORB notebooks divide by n, and the 2025 one subtracts a risk-free term that it sets to 0 (SPEC §1.3) `[AD1]`. The Strategy B listings print their own statistics. A reconciliation run reports the source's own figure beside this one. A difference that comes from the estimator is attributed to it in the metric bridge of §4 and is not a replication failure.
- A different estimator is a change to this section, registered before the run that uses it.
- **Figures that are required and not yet defined `[AB3]`.** Five figures have a requirement in this package and no formula: the hit rate (named in §8.5); the opening-range size and the overnight gap of an unpriced session (§8.5, step 3); the break-even all-in cost per share "read off the grid" (§5, SPEC §5.4); and the net result of a whole cell under `SX-adv` (SPEC §2.3), which does not say whether equity compounds on the `SX-adv` figures. Each gets its definition in this section, registered before the first run that reports it. None is defined here. The breakdowns of §7 name their figures and leave choices open: which volatility and which sample fix the terciles, the overnight gap again, how the last 12 months are counted, the percentile rule, and the lag of the standard errors. So does the share of the net result that trades filled beyond the stop make up (SPEC §2.3) when the net result is near zero or negative. Those are defined in the same way, before the gate that reports them. The state of every required output is in `07_synthetic_prototype/reports/REPORTING_REQUIREMENTS.md`.

### 8.2 Minimum effect, chosen before confirmatory evaluation

1. After the cost feasibility review (R4 on W1, or licensed quote evidence), you state, per candidate, the smallest net result that would make it worth continuing, and the cost scenario it applies to.
2. It is stated in one of: annualised net Sharpe; net `R_budget` per day; or net annual return against a named benchmark.
3. It is recorded before R7, R9 or W4. It is not revised after any of them.
4. No figure is fixed in this document. A net Sharpe of 0.5 appeared in earlier drafts as a suggestion only.
5. The minimum effect is also the bar a candidate must meet to be proposed for prospective tracking (§10). Because you declare it after seeing the R4 results on W1, meeting it on W1 is a consistency condition and not evidence `[D4]`.
6. The record of step 1 also names what the figure applies to `[Z4]`. §10 already fixes the window (W1) and the entry level (`E1`), and step 1 gives the cost scenario. Still to be named: the margin scenario, the `window_rule` setting and the account size of the cell of record, and what counts as one candidate. For the prospective window it names the test as well: the statistic, the null value, whether it is one- or two-sided, the level, how the scheduled looks share that level, and how many candidates are tested together. None of the items still to be named is fixed in this document. Until they are recorded, R7 cannot publish a power statement for a defined test.

### 8.3 Power

The illustration from the High pass is kept as an illustration: with a daily dispersion of about 1.83 `R_budget`, which is the paper's published 29% annual volatility over √252 at 1% of equity for one `R_budget` (derived here; the paper does not publish it) `[Z7]`, and independent, normal daily results, detecting 0.13 `R_budget` at one-sided 5% and 80% power needs about 1,225 sessions; rounding of the inputs moves this between about 1,100 and 1,370. Equivalently about 6.2 ÷ Sharpe² years. This is not a required sample size, not a pass threshold and not a universal minimum. The payoff is skewed, exposure changes when caps bind, results may be dependent, and the 0.13 is in-sample and after the paper's commission, which is its only cost (SPEC §1.4) `[AD1]`.

Procedure once our own returns exist:
1. Take daily net returns from W1 under the declared cost scenario. Keep their dispersion, skew and dependence; remove their mean.
2. Add the declared minimum effect.
3. Resample with a stationary block bootstrap at several block lengths.
4. Report power at horizons of 1, 2, 3 and 5 years, with the assumptions listed.
5. Publish before W3 or W4 is opened.

Verdicts are supported, inconclusive or contradicted. Inconclusive is acceptable and, for horizons of one to three years, likely.

### 8.4 Trial accounting

- A trial is any run whose results someone could look at: every spec, vendor, cost cell and sensitivity cell, and every failed or abandoned run. A run on synthetic fixtures in Phase S is not a trial: it holds no market data and says nothing about a strategy. It is recorded in the test report of its gate `[Z4]`.
- Each ledger row has: trial ID, run class, spec hash, data hash, code commit, window, who or what launched it, whether results were viewed, the order-lifetime rule (`lifetime_rule`), the count of unpriced sessions and the completeness class of §8.5 `[J2]` `[J3]`. The full list of fields is in ARCH §7, the one list both files use `[Z6]`.
- Counts are kept per class. `source_reconciliation` and `baseline_replication` runs are counted and are not treated as newly discovered strategies. `sensitivity` cells are counted and flagged as non-selective.
- Each row also carries `equity_rule`. A `fre` run, if H-17 registers it, is a `sensitivity` cell: counted, flagged as non-selective, and never reported as the original strategy (SPEC §0.3) `[U3]`.
- `E2`, `SG-reopen` and `SG-nextbar` runs are `sensitivity` cells: counted, flagged as non-selective, reported apart from the `E1` headline and never in place of it `[D1]` `[D3]`. An `SG` row differs from the row of record in its order lifetime as well as its price, and its `lifetime_rule` records that `[J2]`.
- The deflated Sharpe diagnostic uses the `execution_evaluation` and `new_hypothesis` counts as its base case, and all runs as its conservative case.

### 8.5 Sessions with no recorded return `[J3]` `[K1]`

Pending your decision H-13. Until you decide, this is the default the documents are drafted on. It is not approved.

A session has no recorded return when its outcome exists in the market but cannot be priced from the data held: flags `execution_unobservable` and `data_quality_unresolved` (SPEC §2.5, SPEC §2.6, SPEC §2.7, SPEC §4.5, SPEC §4.8, SPEC §4.9) and, for a code file, `literal_input_unresolved` (SPEC §4.10) `[Q3]`. A code-file day that the listing skips after its first processed day has no return in the listing either. It is counted the same way, flagged `literal_skipped_row` (SPEC §4.10 rule 7) `[Y1]`. That counting is F-B12. It waits on its own confirmation under H-17, and a yes to H-13 does not give it `[Z1]`. A session that would open a position and cannot be sized, because an earlier session is unpriced, carries `equity_unknown` (SPEC §0.3) `[U3]`. These are called *unpriced sessions* here.

**Why leaving them out is not neutral.**
- A session is unpriced because of what happened in it: a halt, or a feed that failed. Both can be more common on disorderly days. The missing outcomes are therefore not a random sample of all outcomes (INFERENCE).
- A mean daily return, a Sharpe ratio or a drawdown computed on the priced sessions alone can be biased, in either direction. The size of the bias cannot be estimated from the priced sessions.
- Entering zero is not a remedy. It invents an outcome and understates dispersion. An unknown return is never replaced by zero. One convention in this package does enter a zero for an outcome that is not known: the default of H-12 for a verified no-trade minute (SPEC §2.5). It is flagged, listed and pending your decision, and it is the one stated exception `[Z7]`.

**Order of handling.**
1. *Recover.* For every `G-data` gap in a regular session of the sample, look for the bar in a second licensed source. This is done for all such gaps at R2, before any strategy run, and never by reference to a result. The second source must have its own bar-convention proof. A recovered session is priced by the ordinary rules and carries `recovered_second_source`. A gap on a date the second source does not cover cannot be recovered. A halt case (`execution_unobservable`) is not a data fault and no bar source can resolve it; quote or trade data might (H-04).
2. *Disclose.* Every cell shows the sessions in the window, the priced sessions, the unpriced sessions by flag with their dates, and the recovered sessions.
3. *Describe the missing sessions.* Their dates are listed with the opening-range size and the overnight gap, where those exist, beside the same figures for priced sessions. This is description, not a test.
4. *Classify.*

| Class | When | What may be reported |
|---|---|---|
| `complete` | No unpriced session | Headline metrics |
| `complete_recovered` | Every unpriced session was recovered in step 1 | Headline metrics, with the recovered count |
| `incomplete` | Any session is still unpriced after step 1 | No headline metric of any kind and no headline conclusion. What is shown is listed below, in a table marked incomplete |

5. *Show, for an incomplete cell, as description only:* the metrics on priced sessions, each labelled "priced sessions only, n of N"; the dates of the unpriced sessions; and the two observed-range scenarios.

**Observed-range scenarios `[K1]`.** `OR-low` gives every unpriced session the lowest daily net return among the priced sessions of the same cell. `OR-high` gives each the highest. Every reported metric is recomputed under each.
- They are sensitivity scenarios drawn from the observed range. They are not bounds: a real missing outcome can lie outside that range.
- They show how far the figures move under two stated assumptions, and nothing more. A conclusion that holds under both has survived two scenarios. It has not been shown to be safe from the unknown outcomes.
- They never change the class. No cell, and no single metric, is labelled "unaffected" on their strength. The revision 3 class `conclusion_unaffected` is withdrawn.

**Scope: every metric, not only the H-08 comparison `[K1]`.** Completeness is a property of the cell's return series, so it applies to everything computed from that series: mean return, Sharpe ratio, drawdown, hit rate, every interval, the H-08 comparison and the power statement. An incomplete cell has no headline value for any of them.

**A missing input before any order `[P2]`.** A session is also unpriced when no order was modelled because an input was missing by data gap: an opening-range bar or the 09:30 bar (SPEC §2.7), or the previous-session close (SPEC §4.8). Revision 4 recorded those days as zero-return no-trade days.
- They count like any other unpriced session. Recovery is attempted first, under step 1. One of them left unrecovered makes the cell `incomplete`.
- A no-trade day caused by a verified halt or a verified no-trade minute stays a zero. It is flagged, listed, and does not affect completeness.
- Completeness therefore depends on more than the minutes in which a position was open. It also depends on the opening bars of every session: five or six for Strategy A, one for Strategy B, and for Strategy B the last regular bar of the session before.
- The earlier zero hid these sessions among true no-trade days. The count of incomplete evaluations may rise. That reflects the data, not a change to either strategy.

**A missing value in a historical window `[Q1]` `[Q2]` `[Q3]`.** Strategy B reads two windows built from earlier sessions: the 14-session band window and, for `B2`, the daily-volatility window (SPEC §4.5, SPEC §4.9). A session is also unpriced when a window it reads is unresolved. There is one exception: a `B2` session whose volatility alone is unresolved, and in which no position is opened, has a return of zero whatever the share count (SPEC §4.9). A window is unresolved when an unrecovered data gap, an unclassified gap or an invalid price sits where an observation should be.
- These sessions count like any other unpriced session, after recovery under step 1. Recovery covers the warm-up sessions before the sample as well as the sample.
- One gap reaches many sessions. An unrecovered gap at a decision bar leaves that minute's band unresolved for the next 14 sessions. An unrecovered gap in a session's last regular bar leaves the `B2` volatility unresolved for the next 15, and the next session unpriced for every B file (SPEC §4.8). Those counts are the sessions touched through a window; through account equity the first unpriced session reaches every later session of the run `[U3]`.
- A verified market fact in a window is handled by rule and does not affect completeness. In the band window it is passed over under `W-substitute`; under `W-strict` no position is opened at that decision and an open one follows `strict_undefined_action` `[U2]`. In the volatility window it gives a no-trade day for the `B2` file (`V-consecutive`) `[U1]`.
- A number is not completeness. A code file passes over a gap without knowing its cause and still produces a return (SPEC §4.10). That session is unpriced here, flagged `literal_input_unresolved`. Its literal figure appears only in the source-reconciliation table, labelled. A day that a listing skips after its first processed day has no return at all in the listing. It is unpriced here as well, flagged `literal_skipped_row`, and the listing's restart of its equity column at the starting capital is reproduced in the reconciliation table only (SPEC §4.10 rule 7) `[Y1]`. The `literal_skipped_row` counting is F-B12, as said above `[Z1]`.
- A warm-up session, whose window would need data from before the declared start of the history, is outside the evaluated sample. It is neither priced nor unpriced (SPEC §4.5).
- For these windows, completeness therefore depends on bar 09:30, the twelve decision bars and the last regular bar of every session in the sample and of the 14 to 16 sessions before it.
- A history held from one vendor, with no second source on the same dates, cannot recover a gap. Any such gap that reaches a session leaves the cell `incomplete`.

**Account equity after an unpriced session `[U3]`.** Pending your decision H-17. Not approved. Share counts are computed from the equity at the previous session's close. After an unpriced session that equity is unknown (SPEC §0.3).
- Every later session of the same run is read with `equity_status = unknown`. It is a zero if no position would be opened whatever the equity. Otherwise it has no recorded return, flag `equity_unknown`, and is an unpriced session like any other.
- Step 2 discloses the two kinds apart: the sessions that are unpriced for a reason of their own, and those unpriced only because equity is unknown, with the date on which the status changed.
- The "priced sessions only, n of N" description then covers the sessions before that date and no others. It can be a short stretch. It is not lengthened by sizing later sessions from a carried, reset or reference figure.
- The zeros recorded after that date are counted and disclosed, and enter no descriptive figure. After the change only days without a position can be priced, and a sample of those describes nothing about the strategy.
- The observed-range scenarios treat every session without a recorded return alike, the `equity_unknown` ones included. They widen accordingly. That describes what is not known; it is not repaired.
- The class does not change. The cell is already `incomplete` because of the first unpriced session.
- The companion analysis `fre`, if H-17 registers it, is reported in its own table under its own name, with its own class. It never supplies a figure to the compounding cell, and it is never described as the original strategy.

**No bound is proposed `[K1]`.** A defensible bound on a missing session's return would need independent evidence: for example a named broker's written margin and liquidation terms (H-05) and the exchange price-limit rules, read from the source. Neither is held. None is invented here. If a bound is ever proposed, it is registered as a change to this section before any run that uses it, and approved by you.

- One unpriced session is enough. No count or percentage is used as a threshold.
- A cell can be `incomplete` for a reason that no data source repairs `[Z4]`. If a market-wide halt begins after the Strategy A decision at 09:35:00 and before any print in the fill-reference minute, the `E1` order is `execution_unobservable` and the session is unpriced in every vendor's bars. Market-wide halts fall inside W1, in March 2020. By an official record the one of 12 March 2020 began at 09:35:44 and lasted 15 minutes. That meets this condition, unless that day's first candle was flat (SPEC §6 item 25, with the source) `[AD1]`. The `E1` cell of W1 is then `incomplete` under this default, and under the default of H-17 the later sessions that would trade are unpriced as well. The times are checked again at R2.
- An `incomplete` cell cannot support a promotion proposal (§10). Any statistic derived from it (§8.1, §8.3) carries the same label.
- Only pricing the missing outcome from an independent licensed source moves a cell out of `incomplete`. Shortening the window or dropping the day after results are seen does not.

---

## 9. Time windows

| Label | Strategy A | Strategy B | Supports |
|---|---|---|---|
| **W1** Published-sample replication | 1 Jan 2016 → 17 Feb 2023 | May 2007 → Apr 2024, or 2016 → Apr 2024 labelled partial | A replication finding |
| **W2** Publicly reported post-publication period | 18 Feb 2023 → freeze | May 2024 → freeze | Description only. Outcomes are already public and are why these strategies were picked |
| **W3** Historical implementation check | A slice of W2 not yet run by us, fixed in a manifest beforehand | Same | Whether our engine and costs behave on data we did not tune on. Not independent evidence |
| **W4** Prospective | First session after the freeze record | Same | The only clean evidence |

- No historical window is called a holdout.
- The freeze record is one signed tag covering spec hashes, engine commit, protocol version and data contract. W4 begins at the next NYSE session after its timestamp.
- Interim looks at W4 are scheduled in advance, logged by the runner, and descriptive only. No spec, cost or threshold changes after a look.
- The final confirmatory horizon is declared in the freeze record. It is your decision (H-08).
- W3 runs once. A second run requires a new candidate version and is reported as a second look.
- Gates R3 to R7 read W1 only. No run reads any part of W2 until the W3 slice has its own date range in the allow-list and the permitted range of W2 there leaves it out (ARCH §5.3). The runner's refusal of a date range that exceeds its window then keeps a W2 run out of the slice `[Z4]`.

---

## 10. Promotion and prohibited shortcuts

A candidate may be proposed for prospective tracking only if all of the following hold `[C5]` `[D4]`:
- gates through R9 exist;
- your H-08 record exists: the minimum effect, its unit, and the cost scenario it applies to, with the items of §8.2 step 6 `[Z4]` (§8.2);
- on W1, at `E1`, under that cost scenario, the net result in that unit is at or above the minimum effect. This is the result of record: fills at or beyond the stop priced by `SX-next` (SPEC §2.3) and missing fill references handled as in SPEC §2.5. Its entry prices are next-bar-open proxies, not fills (SPEC §2.1) `[J1]`. A positive result below the minimum effect does not qualify;
- that W1 evaluation is not classed `incomplete` (§8.5) `[J3]`;
- shown beside it: the same result under `SX-adv`, under `SG-reopen` and under `SG-nextbar`; the `E0` result and, for Strategy A, the `E2` result; the W3 result; and the number of sessions recovered from a second source (§8.5) `[K1]`. If the result falls below the minimum effect under `SX-adv` or either `SG` sensitivity, the proposal says so;
- the power statement, the trial counts, the number of sessions in the evaluated window and the concentration figures of §7 are disclosed beside the result;
- the limitation sentence in §5 is attached;
- you approve in writing.

The minimum effect is the only numeric bar, and it is yours (H-08). Nothing else is added: no significance level, no condition on an interval, and no pass mark on W3, which is run once and is not independent evidence.

What meeting it does and does not show: you declare the minimum effect after seeing the R4 results on W1 (§8.2), so meeting it on W1 shows only that the proposal is consistent with what you said was worth continuing. It is not evidence that the effect is real. That is left to W4, whose power statement (§8.3) is built on the same minimum effect.

No minimum number of days, sessions or trades is a promotion condition. The 26 December text named a "pre-declared number of days" that no document defined; it is removed. Sample length is addressed by the power statement (§8.3) and concentration by §7. Both are disclosed, and your written approval is where they are weighed.

If you ever want a numeric condition on either, you set it as part of H-08. It is written into the same dated record as the minimum effect (§8.2), before R7, and is not revised afterwards. None is proposed here.

Prohibited:
- Choosing between spec readings, vendors or target rules by which performs better.
- Adding a filter after seeing a drawdown. That is a new hypothesis.
- Calling an `E0` or paper result executable, or calling an `E1` or `E2` price an actual fill or an executable estimate `[J1]`.
- Calling an `EQ` or `CM-quote` result an observed fill or an actual execution. It is a quote-based simulated estimate `[K2]`.
- Treating a result that survives the observed-range scenarios as shown to be robust to the missing outcomes `[K1]`.
- Entering an unknown return as zero, or reporting a headline metric from a series that silently omits unpriced sessions `[J3]`.
- Calling any margin ratio broker-feasible without a broker's written schedule.
- A second run of W3, or an unscheduled look at W4, without recording it as such.
- Any model-produced "confidence" in position size.
- Reporting compounded dollar outcomes alone.

---

## References (methods)

Carried from the Medium protocol; not re-read in this pass.

- Bailey and López de Prado (2014), The Deflated Sharpe Ratio. <https://ssrn.com/abstract=2460551>
- Bailey, Borwein, López de Prado and Zhu (2017), The Probability of Backtest Overfitting. <https://doi.org/10.21314/JCF.2016.322>
- López de Prado (2018), Advances in Financial Machine Learning, ch. 7 and 12.
- Lo (2002), The Statistics of Sharpe Ratios. <https://doi.org/10.2469/faj.v58.n4.2453>
- Politis and Romano (1994), The Stationary Bootstrap. <https://doi.org/10.1080/01621459.1994.10476870>
- Harvey, Liu and Zhu (2016). <https://doi.org/10.1093/rfs/hhv059>
- McLean and Pontiff (2016). <https://doi.org/10.1111/jofi.12365>

---

<!-- ===== PART 5 OF 7: FINAL_USER_DECISIONS.md ===== -->

# FINAL_USER_DECISIONS.md

**Final reconciliation — the eighteen decisions that are yours.** Prepared 26 December 2026. Ten were issued then; H-11 to H-13 were added in revision 3 `[J4]`, H-14 in revision 4 `[K3]`, and H-15 and H-16 in revision 5 `[P1]` `[P2]`. Revision 6 rewrote H-07 and added one row each to H-03 and H-16 `[Q1]` `[Q4]` `[Q5]`. Revision 7 divided H-07 into three parts, added H-17, and added one row each to H-13 and H-16 `[U1]` `[U2]` `[U3]`. Revision 8 corrected one sentence of H-17 and added one row to it `[Y1]`. Revision 9 added H-18, set the F-B12 confirmation under H-17 apart as its own row, and wrote into H-04, H-06 to H-08 and H-10 to H-17 what each one blocks `[Z1]` `[Z2]` `[Z3]` `[Z4]` `[Z5]`. Revision 10 recorded your two approvals G-1 and G-2, which are not H-numbered, and changed no decision `[AA1]`.

No H-numbered decision in this file is approved. The only approvals on record are G-1 and G-2, given on 28 December 2026 and set out under "Approvals on record" below. They answer none of H-01 to H-18 and do not give the F-B12 confirmation `[AA1]`. Each decision has a recommended default and a **provisional planning assumption** (PA) used only so the architecture and specifications can be drafted. A PA is not your approval and is replaced by your answer.

Items marked **USER DECISION** depend on your budget, broker, account, risk tolerance or Claude plan. I have not inferred any of them.

Names used here (`E0`, `E1`, `S1`, `S2`, `M-1x`, `M-maint-ref`, `M-broker-written`, `W-substitute`, `W-strict`, `V-consecutive`, tiers O1–O3) are defined in `FINAL_STRATEGY_SPEC_REGISTER.md` and `FINAL_ARCHITECTURE_AND_THREAT_MODEL.md`.

**Revision 1, 27 December 2026.** Corrected by `FINAL_CORRECTION_ADDENDUM.md`. Changed passages carry a tag from `[C1]` to `[C5]`. The text as issued on 26 December is kept in `as_issued_2026-12-26/`.

**Revision 2, 27 December 2026.** Corrected by `FINAL_CORRECTION_ADDENDUM_R2.md`; tags `[D1]` to `[D4]`. Revision 1 is kept in `revision_1_2026-12-27/`.

**Revision 3, 27 December 2026.** Corrected by `FINAL_CORRECTION_ADDENDUM_R3.md`; tags `[J1]` to `[J4]`. Revision 2 is kept in `revision_2_2026-12-27/`.

**Revision 4, 27 December 2026.** Corrected by `FINAL_CORRECTION_ADDENDUM_R4.md`; tags `[K1]` to `[K4]`. Revision 3 is kept in `revision_3_2026-12-27/`.

**Revision 5, 27 December 2026.** Corrected by `FINAL_CORRECTION_ADDENDUM_R5.md`; tags `[P1]` and `[P2]`. Revision 4 is kept in `revision_4_2026-12-27/`.

**Revision 6, 27 December 2026.** Corrected by `FINAL_CORRECTION_ADDENDUM_R6.md`; tags `[Q1]` to `[Q5]`. Revision 5 is kept in `revision_5_2026-12-27/`.

**Revision 7, 27 December 2026.** Corrected by `FINAL_CORRECTION_ADDENDUM_R7.md`; tags `[U1]` to `[U4]`. Revision 6 is kept in `revision_6_2026-12-27/`.

**Revision 8, 27 December 2026.** Corrected by `FINAL_CORRECTION_ADDENDUM_R8.md`; tags `[Y1]` and `[Y2]`. Revision 7 is kept in `revision_7_2026-12-27/`.

**Revision 9, 28 December 2026.** Corrected by `FINAL_CORRECTION_ADDENDUM_R9.md` after an audit of the whole package; tags `[Z1]` to `[Z5]` and `[Z7]`. Revision 8 is kept in `revision_8_2026-12-27/`.

**Revision 10, 28 December 2026.** Changed by `FINAL_CORRECTION_ADDENDUM_R10.md`, which records your approvals G-1 and G-2 and puts into force the gate structure they accept; tags `[AA1]` and `[AA2]`. No trading rule, fixture output or decision status changed. Revision 9 is kept in `revision_9_2026-12-28/`.

**Revision 10.1, 29 December 2026.** Changed by `FINAL_CORRECTION_ADDENDUM_R10_1.md`, after a review of what the synthetic prototype showed; tags `[AB1]` and `[AB2]`. No trading rule and no decision status changed, and nothing is approved. Revision 10 is kept in `revision_10_2026-12-28/`.

**Revision 10.1.1, 30 December 2026.** Changed by `FINAL_CORRECTION_ADDENDUM_R10_1_1.md`, after your review of the published revision 10.1; tag `[AC1]`. No trading rule and no decision status changed, and nothing is approved. Revision 10.1 is kept in `revision_10_1_2026-12-29/`.

**Revision 10.1.3, 31 December 2026.** Changed by `FINAL_CORRECTION_ADDENDUM_R10_1_3.md`, after the audit of specification version 0.6.2 (`08_independent_audit_v0.6.2/`) and your words "Make the corrections"; tags `[AD1]` to `[AD3]`. No trading rule and no decision status changed, and nothing is approved. Revision 10.1.1 is kept in `revision_10_1_1_2026-12-30/`. Revision 10.1.2 changed the prototype folder only.

---

## Approvals on record `[AA1]`

Two approvals were given on 28 December 2026. They are not H-numbered. They were asked as G-1 and G-2 in `FINAL_CORRECTION_ADDENDUM_R9.md` §7.0.

| ID | Question asked | Your answer, word for word | Status |
|---|---|---|---|
| G-1 | Do you give the go-ahead to write synthetic-only project code: specification files, fixture files, the engine and the independent implementation? | "G-1: YES. I authorise synthetic-only project development, including versioned specification files, synthetic fixture files, the primary engine, the independent implementation and causality tests." | APPROVED, 28 December 2026 |
| G-2 | Do you accept the division of gate S0 proposed in section 8, so that the prototype can start before the decisions of group 1 are answered? | "G-2: YES. I accept the proposed division of gate S0 in R9 §8, allowing parameterised synthetic development to begin with provisional configurations." | APPROVED, 28 December 2026 |

Conditions you attached, word for word:
- "All unresolved decisions must remain explicitly labelled. Unapproved alternatives must not be represented as registered strategies. Synthetic outputs are not research results."
- "No real market data, vendor downloads, broker connections, purchases, paper orders or live orders are authorised by these approvals."

What the approvals cover, and what they do not:
- G-1 authorises synthetic-only project development. It names five kinds of artefact, and they are those of gates S1 to S5 (`FINAL_VALIDATION_PROTOCOL.md` §1): versioned specification files, synthetic fixture files, the primary engine, the independent implementation and the causality tests.
- The run-zone prototype (S6) is not among the five, and it needs H-09, which is unanswered. Nothing is built for it yet.
- G-2 puts the gate structure of `FINAL_CORRECTION_ADDENDUM_R9.md` §8.3 into force `[AA2]`: S0 becomes "Prototype configuration recorded", and gates F0 and F1 stand before R3.
- Neither approval answers any of H-01 to H-18, gives the F-B12 confirmation, registers a hypothesis or a sensitivity, or passes a gate by itself. S0 passes when the configuration register has been written and you have reviewed it. You reviewed it on 28 December 2026, in the words "Reviewed, pass S0". That review passes S0 and approves none of the fifteen settings in the register.
- The dated record is `07_synthetic_prototype/S0_RECORD_2026-12-28.md`. The configuration register is `07_synthetic_prototype/CONFIGURATION_REGISTER.md`.
- G-1 and G-2 here are the two approvals of `FINAL_CORRECTION_ADDENDUM_R9.md` §7.0. They are not the High package's gates "G-1 to G11" named in row F5 of `FINAL_CHANGELOG.md`.

## Order of consequence

| Rank | Decision | Why it ranks here |
|---|---|---|
| 1 | H-01 Data rights | Blocks every real-data step |
| 2 | H-09 Run zone | Blocks the run-zone prototype (S6) and every real-data step; cheap to settle now `[C4]` |
| 3 | H-10 Output tier and your Claude plan | Determines what the assistant may ever see |
| 4 | H-05 Broker and margin | Decides whether any result can be called achievable |
| 5 | H-08 Economic hurdle, costs, horizon | Decides what "worth continuing" means; must precede evaluation |
| 6 | H-03 Strategy B history | Decides whether Table 3 of the SPY paper can be reconciled at all |
| 7 | H-02 Strategy A source | Follows from H-01 |
| 8 | H-04 Quote data | Decides whether any result can rest on a quote-based execution estimate instead of a bar proxy `[K2]` |
| 9 | H-06 Strategy B signal | One extra trial against an unforced choice |
| 10 | H-07 Window rule for Strategy B | With H-13 to H-16 it decides how often a Strategy B evaluation is incomplete. It must be fixed before the first B fixture is written `[Q1]` |
| 11 | H-13 Sessions with no recorded return | Decides when a result may be shown as a headline at all `[J4]` |
| 12 | H-11 Order lifetime | Changes results only on sessions with a missing fill-reference bar `[J4]` |
| 13 | H-12 No-trade minute | Expected to affect very few sessions, possibly none `[J4]` |
| 14 | H-14 Missing bar in an open position | Ranks with H-13 in consequence: together they decide how often an evaluation is incomplete. Numbered late because it was added late `[K3]` |
| 15 | H-15 Missing opening bar | Same consequence as H-14, on the opening bars of every session `[P2]` |
| 16 | H-16 Previous-session close | Strategy B only. Affects the session after a missing or invalid last bar `[P1]` |
| 17 | H-17 Account equity after an unpriced session | Decides what every later session of a run is sized from, in both strategies. With H-13 it decides how much of an incomplete evaluation can be described at all. Ranked last only because it was added last; it is needed at F0, and was needed at S0 until revision 9 `[U3]` `[AA2]`. The separate F-B12 confirmation sits under it and is not given by an answer to (a) or (b) `[Z1]` |
| 18 | H-18 A missing bar after the entry in a paper file | The same consequence as H-14, for the paper files. Numbered last because it was found last; needed before R3 `[Z2]` `[Z3]` |

When each decision is needed `[C4]`:

| Needed before | Decisions |
|---|---|
| The synthetic prototype starts (gate S0) | No H-numbered decision. Your approvals G-1 and G-2, given on 28 December 2026, and the configuration register reviewed by you `[AA1]` `[AA2]` |
| The research specification is frozen (gates F0 and F1, before R3) | H-06, H-07 (three parts), H-17 (questions (a) and (b)), the structure of H-08 `[U1]` `[U2]` `[U3]`. Until revision 9 these four were needed at S0. F0 also needs H-13, H-15, H-16, H-18 and the F-B12 confirmation, which the rows below name as well `[AA2]`, and H-11 and H-12 for `B0-paper`, `B1-paper` and `B2-paper` `[AD3]` |
| The same gates, for the points found while the prototype was built `[AB1]` | F0: IC-71, IC-72, IC-73, and case 7a of IC-83 and IC-91 for the paper files. Second step of F1: IC-17, IC-74, IC-75, IC-93, IC-83 and IC-91 for the `-exec` files, and IC-83 for the extended lifetimes. They are listed after H-18. For `B0-paper`, `B1-paper` and `B2-paper`, IC-75 and cases 7b and 7c of IC-83 move to F0 if you choose a longer order lifetime or a next-bar price there `[AD3]`. Of the two further questions after them, `SSR` is needed at the second step of F1 and `R2-GAP` before gate R2 `[AD2]` `[AD3]` |
| A code-file output outside the reconciliation table is written or checked: the second output of fixture B-63 and one clause of B-55 (inside S2), the other-output clause of assertion 21 (inside S5) | The separate F-B12 confirmation under H-17, together with an answer to H-17 (a). Nothing else in S1 to S5 waits for it `[Z1]` |
| The run zone is built (gate S6, then R1) | H-09 |
| The first run of any file on real data (gate R3) | H-13, H-15, H-16, H-18; and H-11 and H-12 for the three Strategy B paper files `[AD3]`. In Phase S, H-15, H-16 and H-18 are declared parameters and the fixtures cover every defined setting; H-13 is specified at its default `[P1]` `[P2]` `[Z5]` |
| The cost and margin grid is fixed (gate R4), and before any result is called achievable | H-05. Until then the two reference scenarios run side by side with no broker named |
| The first `-exec` run on real data (gate R4) | H-11 and H-12 for the `-exec` files, and H-14 `[AD3]`. In Phase S, H-11 and H-12 are declared parameters and the fixtures cover every setting; H-14 is specified at its default. H-13 moved to the R3 row `[J4]` `[K3]` `[Z5]` |
| Any real data (gates R0 onward) | H-01, H-02, H-03, H-04, H-10. H-01 and H-10 block R0 itself. H-02 blocks R2 for Strategy A, H-03 only the full-sample B replication, and H-04 only a quote-based estimate. Each is taken with the rights answers at R0, because it decides which vendor is asked `[Z5]` |
| Statistics and any confirmatory run (gate R7) | The H-08 numbers, with the test, the family and the cell of record they apply to (H-08, row added in revision 9) `[Z4]` |

---

## H-01 — Data-rights route, before any download · USER DECISION

| | |
|---|---|
| Research resolves | What each vendor's public terms say (see `FINAL_DATA_AND_LICENCE_DECISION.md`). It cannot resolve which Alpaca agreement governs a data-only or paper-only login, or how any vendor treats outputs shown to an AI assistant |
| Needs you | Whether you are willing to write to vendors and wait; whether you have university or employer access to a research database |
| Recommended default | No download from any source until its rights are confirmed in writing for: raw bars, derived features, trade lists with and without prices, daily returns, equity curves, AI-assisted processing, retention, deletion, and use on a second account or machine. You send the questions; I do not contact vendors |
| Alternatives | (b) Rely on my reading of public terms: faster, and risks breaching a clause I read wrongly. (c) Use only a source whose licence text already permits AI tools and permanent retention: avoids waiting, costs money, and leaves provenance open |
| Depends on / blocks | Blocks gates R0 onward. Does not block synthetic work |
| PA-1 | No real data is planned for until written answers exist. Not approved `[Z7]` |
| **Question** | **Will you send the prepared written questions to Alpaca and to one archive vendor and wait for answers before any download? And do you have access to WRDS or a similar research database through a university or employer?** |

## H-02 — Primary source for Strategy A (QQQ, TQQQ; 2016 onward) · USER DECISION

| | |
|---|---|
| Research resolves | Coverage, bar conventions and published terms per vendor |
| Needs you | Budget; tolerance for a deletion duty; H-01 outcome |
| Recommended default | The free Alpaca route **only if** its written answer permits your intended use; cross-checked against a second, independently sourced vendor on an overlapping period. No source is recommended for purchase at this point |
| Alternatives | A one-off archive purchase: most permissive published licence, upstream source not documented, so not acceptable as the only source. A monthly subscription with full history: quotes available, nothing retained after cancelling |
| Depends on / blocks | H-01. Blocks R2 for Strategy A |
| Added in revision 10.1.3 `[AD1]` | The free second source of the data plan (`FINAL_DATA_AND_LICENCE_DECISION.md` §3.2) reaches back two years from the day of the request, so to about December 2024. The first window of Strategy A ends on 17 February 2023. That source therefore covers no session of it and cannot repair a gap there. On the free route, a missing bar that a file needs stays missing |
| PA-2 | Design assumes one-minute bars stamped at bar start, regular session, unadjusted, from a source to be named. Not approved `[Z7]` |
| **Question** | **If Alpaca's written answer is acceptable, do you accept it as the primary source for Strategy A? If it is not, do you want to consider a paid source, and up to what amount?** |

## H-03 — Strategy B history · USER DECISION

| | |
|---|---|
| Research resolves | No free source reaching 2007 was found in the sources reviewed. The paper's sample is May 2007 to April 2024 |
| Needs you | Whether a partial replication is acceptable; budget for the optional 2007–2015 path |
| Recommended default | Start with the cost-free path: SPY from 2016 onward, every result labelled **partial replication**. Defer any purchase for 2007–2015 until provenance, history, adjustment and licence are documented in writing |
| Alternatives | Buy an archive now: gives the full sample, resting on one vendor of undocumented provenance. Institutional access, if you have it: best provenance, governed by the institution's terms |
| Consequences of the default | About half of the paper's sample, including 2008, is untested. Table 3 cannot be reconciled; only the 2016–2024 portion can be compared |
| Depends on / blocks | H-01. Blocks the full-sample B replication only |
| Added in revision 6 | A full-sample run needs SPY bars from Monday 9 April 2007, which is 16 sessions before 1 May 2007, not 14. The calculation is in `FINAL_DATA_AND_LICENCE_DECISION.md` §2 `[Q4]` |
| Added in revision 10.1.3 `[AD1]` | The free second source of the data plan (`FINAL_DATA_AND_LICENCE_DECISION.md` §3.2) reaches back two years from the day of the request, so to about December 2024. The first window of Strategy B ends in April 2024, so that source covers no session of it either. One table of the paper does fit a start in 2016: the monthly returns on its p.31, for `B2` only and with a limit (`FINAL_STRATEGY_SPEC_REGISTER.md` §4.7) |
| PA-3 | B is planned as 2016 onward, partial. Not approved `[Z7]` |
| **Question** | **Is a 2016-onward partial replication of Strategy B acceptable as the starting point, with the 2007–2015 history deferred?** |

## H-04 — Quote or trade data · USER DECISION

| | |
|---|---|
| Research resolves | With bars only, the entry is represented by two reference prices: `E0` (idealised) and `E1` (a next-bar-open proxy). Neither is a fill, and the real fill need not lie between them. No bar-only result is an executable estimate `[J1]` |
| Needs you | Whether that limitation is acceptable for a first pass; budget if not |
| Recommended default | Bars only for the first pass, with the limitation sentence attached to every result. Revisit only for a candidate that survives the cost grid at `E1` |
| Alternatives | Licensed historical quotes for the decision windows: allows the quote-based fill model (`EQ`, `CM-quote`), a simulated execution estimate that is better than a bar proxy and is still not an observed fill `[K2]`; costs money and usually carries a deletion duty |
| Depends on / blocks | H-01. Without quotes, the cost model stays an assumption and every entry price stays a proxy `[J1]`. It blocks `EQ` and `CM-quote` only, and no gate `[Z5]` |
| PA-4 | Bars only. Not approved `[Z7]` |
| **Question** | **Do you accept bars-only for the first pass, knowing no result will be called executable?** |

## H-05 — Broker and margin · USER DECISION

| | |
|---|---|
| Research resolves | What the FINRA rule and Regulation T say; that the 4.00×, 3.33×, 1.33× and 1.11× figures are maintenance-only reference ratios, not buying power and not caps (`FINAL_RECONCILIATION_REPORT.md`, issue 1) |
| Needs you | Which broker, which legal entity of that broker, which account type, and your country of residence as the broker treats it. I have assumed none of these. US rules should not be presumed to apply to an account carried by a non-US entity |
| Recommended default | Report executable results under `M-1x` and `M-maint-ref` side by side. Select no multiplier. Call nothing broker-feasible until `M-broker-written` exists |
| Alternatives | Name a broker now and obtain its schedule: the only route to a feasible figure. `M-1x` only: simplest; removes leverage from the question |
| Depends on / blocks | Blocks any statement that a result is achievable. Needed before the grid is fixed at R4. Does not block replication, and is not needed for any Phase S gate `[C4]` |
| PA-5 | `M-1x` and `M-maint-ref` side by side; `M-broker-written` unset. Not approved `[Z7]` |
| Not part of this decision `[AB2]` | `M-paper`, the cap of 4 in the paper files. It is a figure of the source, fixed in those files, and no executable file can select it (SPEC §3) |
| **Question** | **Do you have a broker and account type in mind? If yes, which broker entity and account type, so the written margin questions can be addressed to it? If no, do you accept the two reference scenarios side by side with no feasibility claim?** |

## H-06 — Which Strategy B signal is evaluated · NOT APPROVED

| | |
|---|---|
| Research resolves | The paper text enters on the band alone; all public code also requires price beyond VWAP. Both are fully specified (`B1-exec.text`, `B1-exec.code`). One figure of the paper bears on the choice `[AD1]`. In Figure 5(b) (p.13; 20 January 2022, 13:30) the price is above the upper band and below VWAP, and no new order is shown. That fits the code and not the paper's words (pp.9, 36). It is one day, and the paper does not explain it (`FINAL_STRATEGY_SPEC_REGISTER.md` §4.2) |
| Needs you | Only whether to spend one extra trial |
| Recommended default | Both, as two registered candidates, both reported. Neither is chosen by result |
| Alternatives | One only: saves a trial. The evidence now on record points both ways: the words of the paper to `.text`, its Figure 5(b) and both listings to `.code` `[AD1]`. A third reading fits the words and the figure and is in neither listing: after a stop-out, no new entry on that side until the price has been back inside the Noise Area. It is unregistered, it is not built, and it has no fixture. Choosing it means a new rule and new fixtures first `[AD1]` |
| Depends on / blocks | Needed at gate F0. Until revision 9 it was needed at S0 `[AA2]`. Both readings are already written as separate files, so the answer changes which files are run and changes no rule `[Z5]` |
| PA-6 | Both. Not approved `[Z7]` |
| **Question** | **Evaluate both readings of the Strategy B signal as two registered candidates?** |

## H-07 — The window rule for Strategy B when a value is missing (F-B2, F-B10, F-B11, F-BX3) · NOT APPROVED

Three parts, each answered on its own `[U1]` `[U2]`. None is approved.

| | |
|---|---|
| Research resolves | The paper says "previous 14 days" and gives no rule for a missing value (p.6). The public code keeps no calendar: it takes the next older row whatever the reason a bar is absent, and records nothing (read again 27 December 2026). `FINAL_STRATEGY_SPEC_REGISTER.md` §4.5, §4.9 and §4.10 give a rule for the band window, for the `B2` daily-volatility window and for the code files `[Q1]` `[Q2]` `[Q3]`. Revision 7 looked again at two points. The paper's volatility formula has one return for each day and gives no rule for a session without a close (p.15); the code forms a return across an absent day only because it keeps no calendar. And no source says what a file does with an open position when its band cannot be formed |
| Needs you | (a) The band window: which setting is the default in the paper and executable files; whether an unrecovered data gap in a window leaves the session with no recorded return; whether a code file's literal result may count toward a complete evaluation when it passed over such a gap. (b) The `B2` volatility window: whether each of its 14 returns must cover exactly one session. (c) Under `W-strict` only: what happens to an open position at a decision whose band cannot be formed |
| Recommended default, part (a) | `W-substitute` for the band window, limited to verified market facts: an early close, a verified halt, a verified no-trade minute. Each is passed over, flagged, with the source dates recorded. `W-strict` is reported beside it as the pre-declared sensitivity. A data gap, an unclassified gap or an invalid price in either window is never passed over. After a recovery attempt the session has no recorded return, except a `B2` session whose volatility alone is unresolved and in which no position is opened. Code files keep the code's literal behaviour; a session whose literal inputs include such a gap counts as unpriced. A session whose window would need data from before the declared start of the history is a warm-up session, outside the evaluated sample |
| Recommended default, part (b) | `V-consecutive`: the 15 calendar sessions immediately before the session, 14 returns, each between two consecutive sessions. A close absent on verified evidence makes the volatility undefined by rule: no `B2` trade that session, zero return. A close missing by data gap makes it unknown, as in part (a). No session is passed over in this window `[U1]` |
| Recommended default, part (c) | `exit`: the open position is closed by an ordinary closing order at that decision and nothing is opened. It applies to the `W-strict` sensitivity only. The result of record is not affected, because `W-substitute` never leaves a band undefined by a market fact `[U2]` |
| Alternatives, part (a) | (1) `W-strict` as the default: closer to a literal reading of "previous 14 days". After every early close it then has no band at the five decisions from 13:30 on, for 14 sessions, and the trade list moves away from what the authors' code does. What the file does at those decisions is part (c). (2) Pass over data gaps in every file, as the code does: gives a figure for every session, hides the gap, and contradicts the defaults of H-13 and H-15. Not recommended. (3) Give a verified halt or no-trade minute in the window a carried price: consistent with §2.6, but it matches neither the code nor a literal reading. Not registered |
| Alternatives, part (b) | (1) `V-span`, the revision 6 text: pass over a session with no close and use the return across it, unadjusted. It keeps the file trading, and it enters a return that covers two sessions among returns that cover one. It is what the code's arithmetic does on a file that lacks a day. (2) `V-scaled`: the same, with that return divided by the square root of the sessions it covers. It needs an assumption the paper does not make and is no longer the paper's formula. (3) Either of these as a registered sensitivity beside the default. Each is one more trial |
| Alternatives, part (c) | (1) `hold`: no order at that decision, no stop check, and the position stays until the next decision that has a band or until the close. It keeps exposure through decisions at which the paper's stop would have been checked. (2) Run `exit` and `hold` as two `W-strict` sensitivities. One more trial for each B file. (3) Close only when price is beyond VWAP, otherwise hold. Defined for `B1-paper` only; not registered |
| Consequence of the defaults | One unrecovered gap at a decision bar leaves 14 sessions unpriced. One in a session's last regular bar leaves up to 15 `B2` sessions unpriced: those in which a position is opened. With H-13, any of these makes the evaluation incomplete, and with H-17 the sessions after the first of them have no recorded return either. On a history held from one vendor only, such as 2007 to 2015 under H-03, no gap can be recovered. Under part (b), a session in which SPY did not print at all would leave a `B2` file without a trade for 15 sessions, each a zero. Under part (c), the `W-strict` sensitivity ends positions at 13:30 on the 14 sessions after every early close |
| Depends on / blocks | Needed at gate F0. Until revision 9 it was needed at S0 `[AA2]`. Fixture outputs exist for both settings of `window_rule`, for `V-consecutive`, and for `exit` and `hold`. `V-span` has a read table only (B-47). `V-scaled`, alternatives (2) and (3) of part (a) and alternative (3) of part (c) have none, so choosing one of them means new fixtures first `[Z5]` |
| PA-7 | (a) `W-substitute` for verified market facts, flagged; `W-strict` as sensitivity; no recorded return for a data gap in either window; code files literal with an input status. (b) `V-consecutive`. (c) `exit`. Not approved |
| **Question (a)** | **Do you accept `W-substitute` limited to verified market facts as the default for the band window, with `W-strict` reported beside it; no recorded return when an unrecovered data gap sits in a window that a decision depends on; and a code file's literal figure not counting toward a complete evaluation in that case?** |
| **Question (b)** | **Should every return in the `B2` volatility window cover exactly one session, so that a session with no close on verified evidence means no `B2` trade for the next 15 sessions; or do you want returns that span the missing session, unadjusted or scaled?** |
| **Question (c)** | **Under the `W-strict` sensitivity, when a position is open at a decision whose band cannot be formed, should the file close it, hold it without a stop check until a decision that has a band, or should both be run?** |

## H-08 — Economic hurdle, cost range and horizon · USER DECISION

| | |
|---|---|
| Research resolves | How the hurdle is used (`FINAL_VALIDATION_PROTOCOL.md` §8.2), the power procedure, and that 1¢ and 2¢ are provisional stress points |
| Needs you | The smallest net result worth your continued time and capital, the cost scenario it applies to, and how long you are prepared to wait for an answer. These are preferences, not research findings |
| Recommended default | Decide the **structure** now: one hurdle per candidate, stated in one unit, recorded before any confirmatory run, and used as the bar a candidate must meet to be proposed for prospective tracking (`FINAL_VALIDATION_PROTOCOL.md` §10) `[D4]`. Decide the **numbers** after the cost feasibility review, not before. Provisional prospective looks at 1, 2 and 3 years, descriptive only |
| Alternatives | Fix numbers now (earlier drafts suggested net Sharpe 0.5 at 1¢): simpler, and risks anchoring on a cost that later proves wrong |
| Consequence to accept | A three-year prospective window will most likely end inconclusive unless the true effect is close to the published one |
| Depends on / blocks | The structure is needed at gate F0, and changes no fixture. Until revision 9 it was needed at S0 `[AA2]`. The numbers are needed before R7 `[Z5]` |
| Added in revision 9 | The later record of the numbers must also name what they apply to, where no file fixes it. The window (W1) and the entry level (`E1`) are fixed already (`FINAL_VALIDATION_PROTOCOL.md` §10), and the cost scenario comes with the hurdle. Still to be named: the margin scenario, the `window_rule` setting and the account size of the cell of record; what counts as one candidate; the test for the prospective window (statistic, null value, one- or two-sided, level); how the scheduled looks share that level; and how many candidates are tested together. A hurdle stated as a Sharpe ratio uses the estimator of `FINAL_VALIDATION_PROTOCOL.md` §8.1 unless you name another. None of this is needed before R7, and none is decided here `[Z4]` |
| PA-8 | No hurdle fixed; `S1` and `S2` are stress points only; looks at 1, 2, 3 years. Not approved `[Z7]` |
| **Question** | **Do you agree to set the hurdle and cost range after the cost feasibility review, in the structure described? And what is the longest prospective horizon you are prepared to commit to?** |

## H-09 — Run zone · USER DECISION

| | |
|---|---|
| Research resolves | Which mechanisms are boundaries and which are guard-rails (`FINAL_ARCHITECTURE_AND_THREAT_MODEL.md` §2). A container or virtual machine controlled by the same account as the assistant is not a boundary |
| Needs you | What hardware you have; whether you will demote your everyday account to a standard account; how much friction you accept |
| Recommended default | A second standard macOS account as the run zone, with the eight reachability checks passed and recorded. A separate machine if you have one |
| Alternatives | Separate machine: strongest; more carrying of files. Same account with rules and hooks only: gives no licence protection and no credible prospective window |
| Depends on / blocks | Blocks S6 and R1. Does not block specifications, fixtures or the engines (S0 to S5). Once answered, the zone can be built and tested with synthetic data `[C4]` |
| PA-9 | Second standard account on the same machine. Not approved `[Z7]` |
| **Question** | **Will the run zone be a second account on this machine, or a separate machine? And is your everyday account an administrator account that you are willing to change to standard?** |

## H-10 — Output tier, and your Claude plan · USER DECISION

| | |
|---|---|
| Research resolves | Anything the assistant reads is sent to the model provider; a training opt-out is not a vendor licence |
| Needs you | Which Claude plan you use and whether model training is enabled. I have not inspected this and will not infer it |
| Recommended default | Tier O1 only (aggregates) until a vendor's written answer allows more. Daily returns and equity curves are treated as O2 until then |
| Alternatives | O2 or O3 where a vendor permits in writing: makes trade-level reconciliation by the assistant possible |
| Consequence of the default | Trade-level reconciliation is done inside the run zone by you and deterministic tooling; the assistant sees counts and attributions |
| Depends on / blocks | Blocks R0 for any tier above O1. Does not block synthetic work `[Z5]` |
| PA-10 | O1 only; plan assumed to be the least favourable case for planning. Not approved `[Z7]` |
| **Question** | **Which Claude plan are you on, and is the model-training setting on or off? And do you accept aggregates-only until a vendor says otherwise in writing?** |

## H-11 — Order lifetime when a fill-reference bar is missing (F-AX3) · NOT APPROVED

| | |
|---|---|
| Research resolves | With bars, an opening order can be priced only at a print. If the fill-reference minute has none, the model needs a rule for how long the order stays eligible. The papers and the public code are silent (FILL-IN F-AX3, `FINAL_STRATEGY_SPEC_REGISTER.md` §2.5) |
| Needs you | Whether a modelled opening order lapses at the end of the fill-reference minute, and whether an opening order is withheld during a halt the strategy knows of |
| Recommended default | F-AX3 as written: the modelled order lapses at the end of the fill-reference minute; no opening order during a known halt; closing orders never lapse. Longer lifetimes are run as the sensitivities `SG-reopen` and `SG-nextbar` |
| Alternatives | An order left working to the end of the session: makes the `SG` fills the result of record, and prices orders long after the signal that produced them. An order left working for a stated number of minutes: needs a number nobody has a basis for |
| Consequence of the default | On an affected session the result of record is "no fill" or "no return recorded", and the later-fill figures appear only as sensitivities |
| Depends on / blocks | Needed before R4 for the `-exec` files, and at F0 for `B0-paper`, `B1-paper` and `B2-paper`, which carry the setting too and are frozen and run before R4 `[AD3]`. In Phase S it is the declared parameter `lifetime_rule`, with fixture outputs under `F-AX3`, `SG-reopen` and `SG-nextbar` `[Z5]` |
| PA-11 | F-AX3 as written. Not approved |
| **Question** | **Should a modelled opening order lapse at the end of the fill-reference minute, with longer lifetimes shown only as sensitivities?** |

## H-12 — Result of record for a verified no-trade minute · NOT APPROVED

| | |
|---|---|
| Research resolves | A real market order in an open market would execute against the quote even in a minute with no trade, and bars show no price for it. The true outcome of such a session is therefore unknown, and any result of record is a convention (`FINAL_STRATEGY_SPEC_REGISTER.md` §2.5). For SPY, QQQ and TQQQ near the open the case should be rare; that is expected, not verified |
| Needs you | Which convention is the result of record |
| Recommended default | No modelled fill and a zero return for the session, flagged `entry_expired_no_print`, listed, with the `SG-nextbar` figure beside it. This is the revision 2 rule, unchanged |
| Alternatives | (a) The reverse: next-bar fill of record, no-fill as the sensitivity. (b) No return recorded: the session is treated as unpriced and handled under H-13. Option (b) is the strictest reading, because the default enters a zero for an outcome that is in fact unknown |
| Consequence of the default | A zero is entered for a session whose real outcome is unknown. If the R2 audit finds this class is not close to empty, revisit this before R4 |
| Depends on / blocks | Needed before R4 for the `-exec` files, and at F0 for `B0-paper`, `B1-paper` and `B2-paper`, which carry the setting too and are frozen and run before R4 `[AD3]`. In Phase S it is the declared parameter `notrade_record`: `zero_no_fill` (the default), `nextbar_fill` (alternative a) and `unpriced` (alternative b), each with an expected output in fixture A-31 `[Z5]` |
| PA-12 | No fill, zero return, `SG-nextbar` shown. Not approved |
| **Question** | **For a verified no-trade minute, should the result of record be "no fill, zero return", the next-bar fill, or "no return recorded"?** |

## H-13 — Sessions with no recorded return · NOT APPROVED

| | |
|---|---|
| Research resolves | Such sessions are not missing at random, so leaving them out can bias the mean and the Sharpe ratio, and entering zero invents an outcome (`FINAL_VALIDATION_PROTOCOL.md` §8.5). No bound on a missing return can be justified from the evidence held, so no test can show that the missing outcomes could not change a conclusion `[K1]` |
| Needs you | Whether any unpriced session makes an evaluation incomplete |
| Recommended default | `FINAL_VALIDATION_PROTOCOL.md` §8.5: recover from an independent licensed source where one covers the date; never enter zero; if any session is still unpriced, class the evaluation `incomplete`, with no headline metric of any kind and no promotion proposal. Priced-session metrics, the dates and two observed-range scenarios are still shown, labelled descriptive `[K1]` |
| Alternatives | (a) Let an evaluation keep a headline when it survives the two observed-range scenarios. This was the revision 3 text. It is withdrawn: the scenarios are not bounds, so surviving them proves nothing. (b) Leave unpriced sessions out and show the count only. That hides a possible bias behind a count. (c) An ex-ante bound on a missing return, built from a named broker's written margin terms and the exchange price-limit rules. Not available now: it needs H-05 and sources that have not been read |
| Consequence of the default | One unrecovered session leaves the whole evaluation without a headline and unable to support promotion. Recovery depends on a second source, which the data plan has only for an overlap period (`FINAL_DATA_AND_LICENCE_DECISION.md` §2). The free one covers no session of the first window of either strategy (H-02, H-03) `[AD1]` |
| Added in revision 7 | Under the default of H-17 the sessions after an unpriced one are sized from an unknown equity, and are themselves unpriced unless the file would not have traded. The priced-session description of an incomplete evaluation can therefore end at the first unpriced session `[U3]` |
| Depends on / blocks | Needed before R3, not R4 as earlier revisions said: a paper file can hold an unpriced session since revision 5, and R3 reports figures that need this rule. Specified at its default only; alternatives (b) and (c) have no fixture output `[Z5]` |
| Added in revision 9 | A cell can be incomplete for a reason no data source repairs. A market-wide halt that begins after the 09:35:00 decision and before any print in the fill-reference minute leaves the `E1` order unobservable in every vendor's bars. One halt in the sample does this, unless that day's first candle was flat: the one of 12 March 2020, from 09:35:44 for 15 minutes, by an official record (`FINAL_STRATEGY_SPEC_REGISTER.md` §6 item 25) `[AD1]`. The `E1` cell of W1 is then incomplete under this default. Under the default of H-17 every later session of that run that would trade is unpriced too: up to 740 of the 1,795 sessions, about 41%. `E0`, `E2` and the paper files keep a result for that day. The times are checked again at R2 `[Z4]` |
| PA-13 | `FINAL_VALIDATION_PROTOCOL.md` §8.5 as written. Not approved |
| **Question** | **Do you accept that any unpriced session makes the evaluation incomplete, or do you want one of the alternatives?** |

## H-14 — A missing bar while a position is open (F-AX4, F-BX1) · NOT APPROVED

| | |
|---|---|
| Research resolves | Gate R2 requires gaps to be explained, not absent, so a missing minute can fall inside a holding period and can conceal a stop or a target (`FINAL_STRATEGY_SPEC_REGISTER.md` §2.6). Research cannot reconstruct what happened in a minute with no data `[K3]` |
| Needs you | Whether the §2.6 treatment is the rule: carry the position through a verified halt or a verified no-trade minute, and record no return across a data gap |
| Recommended default | §2.6 as written. For Strategy B, the close of the latest existing bar stands in for a decision price lost to a verified halt or no-trade minute |
| Alternatives | Stricter: record no return for any session with a missing bar while a position is open, whatever the class. Simpler, and discards sessions where the evidence shows nothing traded. Looser: carry the position across a data gap and test the next bar. That infers no stop or target was reached, which is the inference this rule exists to prevent; not recommended |
| Moved | The question about F-A1 and F-B1 days, raised here in revision 4, is now its own decision, H-15 `[P2]` |
| Consequence of the default | Together with H-13, one unrecovered data gap during an open position makes the whole evaluation incomplete. On a long one-minute sample that may be the usual result until a second source is licensed. That is a statement about the data, not about the strategy |
| Depends on / blocks | Needed before R4. Specified at its default only: "stricter" and "looser" have no named setting and no fixture output. For the paper files the same question is H-18, which is needed earlier, before R3, and stands on its own `[Z5]` |
| PA-14 | §2.6 as written. Not approved |
| **Question** | **Do you accept the §2.6 treatment of a missing bar while a position is open?** |

## H-15 — How a day with a missing opening bar is recorded (F-AX5, F-BX2) · NOT APPROVED

| | |
|---|---|
| Research resolves | F-A1 and F-B1 send no order when an opening-range bar or the 09:30 bar is missing. Recorded as zero, that covers two different things: a market that did not trade, and a data file with a hole. In the second case a system with complete data would have formed its signal and may have traded, so the outcome is unknown (`FINAL_STRATEGY_SPEC_REGISTER.md` §2.7) `[P2]` |
| Needs you | Whether a day whose opening bar is missing by data gap is unpriced instead of zero |
| Recommended default | Record by cause (`by_cause`). Verified halt or verified no-trade minute: no trade, zero return, flagged and listed. Data gap or no evidence: no return recorded, after a recovery attempt from a second licensed source. The trading rule itself is unchanged |
| Alternatives | Stricter (`unpriced_any`): any missing opening bar leaves the session unpriced, whatever the cause. Simpler, and it discards days on which the evidence shows the market did not trade. The revision 4 behaviour, zero whatever the cause, is withdrawn and is not offered |
| Consequence of the default | With H-13, one unrecovered data gap in an opening bar makes the whole evaluation incomplete. Opening bars exist in every session, so more minutes now matter: five or six a session for Strategy A and one for Strategy B. Recovery needs a second source, which the data plan has for an overlap period only. The free one covers no session of the first window of either strategy (H-02, H-03) `[AD1]` |
| Depends on / blocks | Needed before R3. In Phase S it is the declared parameter `opening_gap_record`, with fixture outputs under both settings `[Z5]` |
| PA-15 | By cause. Not approved |
| **Question** | **Should a day whose opening bar is missing by data gap be recorded as unpriced, with zero kept only for a verified halt or a verified no-trade minute?** |

## H-16 — Strategy B's previous-session close when the bar is missing (F-B9) · NOT APPROVED

| | |
|---|---|
| Research resolves | The bands of session `t` need the previous session's close. The papers and the code review give no rule for a missing or invalid last bar. `FINAL_STRATEGY_SPEC_REGISTER.md` §4.8 now gives one: seven cases, tested in order, each with one outcome `[P1]` |
| Needs you | Whether the close may be carried from the latest existing bar of the same session when the evidence shows nothing traded after it |
| Recommended default | `carry_verified`. A valid last regular bar is used. If it is missing and every minute to the close is a verified halt or a verified no-trade minute, the latest existing regular bar of the same session gives the close, flagged. If any of those minutes is a data gap, or the close is invalid, nothing is substituted and the next session has no recorded return, after a recovery attempt. An older close, a forward-filled value, a bar after the calendar close and an adjusted series are never used |
| Alternatives | (a) `strict`: never carry. A missing last bar with verified evidence means no trading the next session, at zero. (b) The official daily close as the definition. It is a different number from the last one-minute close, needs a licensed daily source, and would be a separate registered reading, not a fallback. Not recommended as a substitute |
| Source implications | The exchange calendar with early closes decides which bar is the close. Halt records decide whether carrying is allowed. Only an unadjusted second source can recover a close, and only on dates it covers. The dividend record is needed for the code reading. None of these sources has been licensed or read |
| Consequence of the default | One data gap in the last regular minute of a session leaves the next session unpriced and, with H-13, the evaluation incomplete |
| Depends on / blocks | Needed before R3. In Phase S it is the declared parameter `pc_rule`, with fixture outputs under `carry_verified` and `strict` `[Z5]` |
| Added in revision 6 | Case 5 now covers a previous session in which no trade printed for any verified reason: a halt for the whole session, a whole session of verified no-trade minutes, or a mixture. Revision 5 named the halt only and sent the others to the data-gap case. One data-gap or unclassified minute still gives no recorded return. The register also now states what the public code does when the last bar or the whole day is absent, which revision 5 marked as not verified `[Q3]` `[Q5]` |
| Added in revision 7 | Under the alternative `strict`, a last bar missing with a verified cause leaves that session with no close. With `V-consecutive` (H-07 part b) a `B2` file then does not trade for the next 15 sessions. Under `carry_verified` the carried close is a value and the volatility window is not affected `[U1]` |
| PA-16 | `carry_verified`, §4.8 as written. Not approved |
| **Question** | **Do you accept the §4.8 rule for a missing or invalid previous-session close, including carrying the close from the same session under verified evidence?** |

## H-17 — Account equity after a session with no recorded return (F-X1) · NOT APPROVED

| | |
|---|---|
| Research resolves | Every share count is computed from the equity at the previous session's close, in both papers and in every file (`FINAL_STRATEGY_SPEC_REGISTER.md` §2.3, §4.3). After a session with no recorded return that equity is unknown, and no paper gives a rule. Both public Strategy B listings give every row the starting capital before their loop, and a day the loop skips keeps it. The day after a skipped day is therefore sized from the starting capital, whatever the equity before it. In a complete file that happens only before the first trade; a later skip would restart the equity column (read 27 December 2026; sentence corrected in revision 8 `[Y1]`). The result per share, the `B2` leverage term and the term that sets the Strategy A size do not depend on equity. The share count, the dollar result and the return do `[U3]` |
| Needs you | (a) Whether equity is unknown from the first unpriced session to the end of the run. (b) Whether a fixed-reference-equity companion analysis is registered beside each file. Separately from (a) and (b): your confirmation of F-B12, which is how a code file's sessions count outside the reconciliation table. An answer to (a) or (b) does not give it `[Z1]` |
| Recommended default | (a) `FINAL_STRATEGY_SPEC_REGISTER.md` §0.3 as written. After the first session with no recorded return, `equity_status` is `unknown` for the rest of that run. Later sessions record everything that does not depend on equity and form no share count. A later session is a zero only if no position would be opened whatever the equity; otherwise it has no recorded return, flagged `equity_unknown`. Nothing is carried, reset or estimated. (b) Register the companion `fre` as a pre-declared sensitivity for each paper and executable file: every session sized from the starting capital, no compounding, reported under its own name and never as the original strategy |
| Alternatives | (1) Carry the last known equity forward. It sizes the later sessions as if the unpriced one had returned zero, which contradicts H-13. Not recommended. (2) Restart from the starting capital after the gap and compound again. A different simulation with an arbitrary restart date, and what the public code does after a day it skips. Not registered. (3) Stop the file at the first unpriced session and record nothing after it. Simpler, and it discards the signals, prices and per-share results that are known. (4) Part (a) without the companion: nothing after the first unrecovered gap can then be described in return terms |
| Consequence of the default | One unrecovered gap leaves the compounding file with no recorded return from that session to the end of the run, apart from days on which it would not have traded. On a 17-year history held from one vendor, a gap in the first year would leave the remaining years without a headline and without a priced-session description. The companion analysis would then be the only return series that covers them, and it is not the papers' strategy. By the sizing formulas, a session's return under the companion differs from the compounding file's only through share rounding (INFERENCE; nothing was run): it describes the daily returns closely and follows a different dollar path |
| Depends on / blocks | Needed at gate F0. Until revision 9 it was needed at S0 `[AA2]`. It fixes what `A` means in every spec file, and no engine is complete without it. In Phase S the rule of §0.3 is built as the provisional default and labelled as such; no engine is reported as matching a frozen specification until the answer is recorded and F1 has re-run it. Related to H-13, which decides how an incomplete evaluation is reported. The separate F-B12 confirmation is recorded at F0 beside it and is not given by it. With an answer to (a), it is needed before any code-file output outside the reconciliation table is written or checked: the second output of fixture B-63, one clause of B-55 and the other-output clause of assertion 21 (`FINAL_VALIDATION_PROTOCOL.md` §1). Until then no code file is reported as matching outside its reconciliation table `[Z1]` |
| Added in revision 8 | Code files keep the listings' equity arithmetic in the reconciliation table in every case: a processed day writes its row, a skipped day leaves the starting capital in its row, and a session absent from the file has no row (`FINAL_STRATEGY_SPEC_REGISTER.md` §4.10, rule 7). That is a reading of the code and needs no decision. How those sessions count outside that table is a fill-in, F-B12: a session with unresolved inputs, a day the listing skips after its first processed day, and a session absent other than by a verified market fact have no recorded return, and every later session of that code file is a zero under rule 3 of §0.3 or unpriced under rule 4. F-B12 is not part of question (a), and a yes to (a) does not approve it. It needs your own confirmation: **do the code files count this way outside the reconciliation table?** Not approved `[Y1]` |
| PA-17 | §0.3 as written; `fre` listed and not registered until you answer; F-B12 as written in §4.10 rule 7, used for drafting only and not confirmed `[Z1]`. Not approved |
| **Question (a)** | **After a session with no recorded return, should account equity be treated as unknown for the rest of that run, with no later share count, dollar result or return formed from a carried or reset figure?** |
| **Question (b)** | **Do you want a fixed-reference-equity companion analysis registered beside each file, reported under its own name and never as the original strategy's result?** |
| **Separate confirmation: F-B12** | **Outside the reconciliation table, should a code file's session count as unpriced when its inputs are unresolved, when the listing skips it after its first processed day, or when it is absent from the file other than by a verified market fact, with every later session of that code file a zero or unpriced under rules 3 and 4 of §0.3? A yes to question (a) or (b) is not a yes to this.** `[Z1]` |

## H-18 — A missing bar after the entry in a paper file (F-AX6, F-BX4) · NOT APPROVED

Added in revision 9 `[Z2]` `[Z3]`.

| | |
|---|---|
| Research resolves | `FINAL_STRATEGY_SPEC_REGISTER.md` §2.6 gives the rule for a bar missing while a position is open, at a decision or at the scheduled exit, for the `-exec` files (H-14). §2.7 covers a paper file's opening bars. Between them, no rule said what a paper file does when a bar is missing after its entry: in the exit scan of Strategy A, at a decision or inside the VWAP sum of Strategy B, or at the last regular bar. Neither paper says. The notebooks and the public listings read the rows present, so a missing bar counts as a minute in which no stop, target or signal was reached |
| Needs you | Whether a paper file treats such a bar by cause, as the `-exec` files do under H-14 |
| Recommended default | `paper_gap_rule = as_exec`: the §2.6 tables apply to a paper file. A price from a bar that exists is the paper file's own; a price or an order outcome that §2.5 or §2.6 supplies for a missing bar is used as given there. A row applies only to a file that reads what is missing, so `B0-paper` is unaffected by a bar that is only a VWAP input. A verified halt or a verified no-trade minute carries the position, or the decision price. A data gap leaves the session with no recorded return, after a recovery attempt. The rule is the text of the §2.6 tables as they stand in revision 9. It does not wait for H-14, which is needed later, at R4, and a later answer to H-14 changes the paper files only if you say so |
| Alternatives | (1) Read the rows present, as the notebooks and listings do. It gives a figure for every session, and it infers that nothing was reached in the missing minute, which is the inference H-14 exists to prevent. The notebook and code files already do this and stay as they are. (2) Any bar missing after the entry leaves the session unpriced, whatever the cause. Simpler, and it discards sessions on which the evidence shows nothing traded. Neither is registered and neither has a fixture output |
| Consequence of the default | With H-13, one unrecovered data gap after a paper file's entry makes that file's evaluation incomplete, as for the `-exec` files. The paper files are the replication baseline at R3, so a replication figure may be unavailable for a window that holds such a gap |
| Depends on / blocks | Needed before R3. In Phase S it is the declared parameter `paper_gap_rule`, with one defined setting and fixtures A-51 and B-64. Related to H-13 and H-14 |
| PA-18 | `as_exec`. Not approved |
| **Question** | **Should a paper file treat a bar missing after its entry by cause, as the `-exec` files do: the position or the decision price carried through a verified halt or no-trade minute, and no recorded return across a data gap?** |

---

## Points found while the prototype was built · NOT APPROVED `[AB1]`

Building and testing the prototype showed ten points where two passages of this package disagree, or where a rule leads somewhere its own principle does not. They are not H-numbered. One reading of each is built, so that the programs can run. **That reading is provisional and no choice has been made for you.** The full text is in `07_synthetic_prototype/specs/rules/IC_IMPLEMENTATION_CONVENTIONS.md`, section 15.

| Point | The conflict | Built, provisionally | The other reading, and what it changes | Needed |
|---|---|---|---|---|
| IC-71 | Strategy B, no position, price above the upper band and exactly on VWAP (or the mirror). SPEC §4.1 and VAL B-7: no entry in any file. SPEC §4.2: `B0-paper` and `B1-paper` test the band only | SPEC §4.2. `B0-paper`, `B1-paper`, `B2-paper` and both `.text` files enter | SPEC §4.1: they do not enter. Changes trades in those five files, only at an exact tie | F0 |
| IC-72 | Strategy A paper files and `E2`. A flat first candle on a day whose 09:35 bar is lost to a data gap. The table of SPEC §2.7: unpriced. The principle above that table: a zero, because the strategy would not have traded | The table: unpriced | The principle: a zero. Fewer incomplete evaluations | F0 |
| IC-73 | The observed range of an incomplete cell. VAL §8.5: "the priced sessions of the same cell". The same section keeps the zeros after equity became unknown out of every descriptive figure | The sessions before the first unpriced one | All priced sessions, later zeros included. Two descriptive figures change | F0, with H-13 |
| IC-74 | SPEC §2.3 gives `λ_stop` no upper limit. At 60 seconds or more the closing order goes live after the open that `SX-next` prices it at | Accepted, as the text stands | Refuse 60 seconds or more | Second step of F1 |
| IC-75 | Strategy B, `SG-nextbar` or `nextbar_fill`. An extended order never fills, so the day's result is a certain zero, and a later input is unknown | Unpriced | A zero, by the principle of SPEC §2.7 | Second step of F1, with H-11 and H-12. For `B0-paper`, `B1-paper` and `B2-paper`: at F0, if you choose `SG-nextbar` or `nextbar_fill` there `[AD3]` |
| IC-83, case 7a | No bar exists after the entry's own. SPEC §2.6 prices the scheduled exit at the close of the latest bar, which is the entry's. VAL §3, assertion 7, forbids an exit there. In a Strategy B paper file that entered at the close of its decision bar, the entry and the exit are then one print. After an entry at an open, in any file, they are the open and the close of one bar, which can be one print or two `[AC1]` | SPEC §2.6, flagged `scheduled_exit_carried`; assertion 7 lets it through under exact conditions. In Strategy A one of them is that the entry was inside the stop and the bar reached neither the stop nor the target `[AC1]` | (1) No recorded return for such a session. Assertion 7 then stands without this case, and the evaluation becomes incomplete (H-13). (2) Keep the price and drop the prohibition for this case: that would settle what is built | F0 for the paper files, with H-18; second step of F1 for `-exec`, with H-14 |
| IC-83, cases 7b and 7c | An extended opening order fills at the open of a bar whose close then prices the exit: the scheduled exit at the last regular bar (7b), or a signal exit of a Strategy B paper file (7c). 7c was found in the review of revision 10.1 and was not recorded before. A one-minute bar does not say how many trades it held, so the entry and the exit can be one print or two, and bars cannot tell which `[AC1]` | The prices as SPEC gives them; assertion 7 lets them through under exact conditions, in Strategy A the condition of 7a on the stop and the target among them | No fill for an extended order that leaves no later bar for its exit, or no recorded return. It changes sensitivity runs, and the result of record where `notrade_record` is `nextbar_fill` `[AD3]` | Second step of F1, with H-11 and H-12. For `B0-paper`, `B1-paper` and `B2-paper`: at F0, if you choose a longer order lifetime than `F-AX3` or `nextbar_fill` there `[AD3]` |
| IC-91 | A halt begins inside the last regular minute, and nothing printed in the rest of that minute. SPEC §2.6 records no return when a halt is in force at the close, because the position cannot be closed. Its table goes by the class of the last minute, and a minute covered only in part is `G-notrade`. The same question arises when something did print in that minute before the halt: its bar exists, and the exit is priced at its close as an ordinary scheduled exit | The class or the bar: the exit is priced in both cases, flagged `scheduled_exit_carried` in the first and only `scheduled_exit_approx` in the second | The halt record: no recorded return in either case. A session of a market-wide halt at the close would become unpriced | F0 for the paper files, with H-18; second step of F1 for `-exec`, with H-14 |
| IC-93 | Strategy A `-exec`, a fill at or beyond the stop. SPEC §2.3 gives the adverse scenario `SX-adv` as the worse of the fill bar's low and the next open (its high, for a short). The same section says the entry print is never the exit price, and VAL A-16 says the two prints differ. When the fill bar opens at its low and the next open is not worse, `SX-adv` is the entry print | The formula. Only the adverse figures shown beside the result can be affected | Leave the entry print out. Bars do not show the low of the prints after it, so the figure needs a new definition or an upper limit | Second step of F1 |
| IC-17 | The end of a halt, for an opening order. SPEC §2.5 and VAL §3, assertion 6, give the notice of a halt its own arrival time. Neither says whether the resumption is such a notice. VAL A-53 tests a case in which the order is sent after the recorded end | The recorded end, with no delay. An order can be sent before the strategy could have heard that trading resumed | The recorded end plus the declared `δ_feed`. Some orders are then not sent. No price changes | Second step of F1, with H-11 |

### Two further questions · NOT APPROVED `[AD2]` `[AD3]`

The audit of specification version 0.6.2 found two choices that no earlier file had put to you. Neither is a conflict between two passages, so they stand apart from the ten points above. Neither is H-numbered. **Nothing is decided here.**

| Question | What stands now | The choices, and what each changes | Needed |
|---|---|---|---|
| `SSR`. While a short-sale restriction is in force, may a strategy open a short? | Strategy A, `-exec` files: no short entry that session, a zero (F-AX7, SPEC §2.3). Strategy B, `-exec` files: short orders are sent, and the restriction has no effect (F-BX5, SPEC §4.6; IC-35). Both are choices of this project. The papers trade both sides and do not mention restrictions, and the paper, notebook and code files follow them | (a) Keep the two rules, and report them as two different rules. (b) One rule for both strategies. (c) Show both results. For (b) and (c) a part is not built: the short entry taken under a restriction in Strategy A, and the short left out in Strategy B. The US rule limits the price of a short sale and does not forbid it (17 CFR 242.201). Restrictions fall on days of large moves. Which way the choice moves a result is not known | Second step of F1 |
| `R2-GAP`. A gap in a regular session whose cause is never found: does it stop gate R2, or does the gate pass with that session unpriced? | Not settled. VAL §1, row R2, asks for no unexplained gap. SPEC §2.5 treats a bar whose absence nobody can explain as a data gap, which is never priced | (a) It stops the gate, and the first run waits for a better source. (b) The gate passes, the gap is listed, and every file that reads the missing bar has no recorded return for that session. Under the default of H-13 its evaluation is then incomplete | Before gate R2 is judged. It can be answered with the F0 decisions |

---

## Not decisions — settled unless you object

- `E0` is an idealised reference and never the promotion result; `E1` is the bar-only result of record. Both are reference prices, not fills `[J1]`.
- `E1` reads nothing from bar 09:35 (A) or from the bar that starts at the decision time (B). It is causally admissible for a total delay under 60 seconds, counted from the end of the decision bar to the order being live `[C1]` `[D1]`. It is a next-bar-open proxy: a market order live in the intervening minute would execute earlier, at a price bars do not show `[J1]`.
- `E2` (Strategy A only: check on the 09:35 close, fill at the 09:37 open) is a sensitivity, accepted in review on 27 December. It is reported apart from the `E1` headline and counted in the trial ledger `[C1]` `[D1]`.
- A fill at or beyond the stop stands and is not rejected after the fact. It is closed at a later price, never at the entry print. This is about the result of record. Whether the adverse scenario may equal the entry print is open and not settled: point IC-93 above `[AB1]`. With bars the exit is priced by two conditional scenarios, the next bar's open (the result of record) and an adverse one; neither is called a fill or a bound `[C2]` `[D2]`.
- A missing bar at a fill reference is classed as a verified halt, a verified no-trade minute, or a data gap. A data gap is never priced at the next observed bar `[D3]`. Three choices inside that rule are **not** settled and are not on this list: they are H-11, H-12 and H-13 `[J4]`. The handling of a missing bar while a position is open is H-14, also not settled `[K3]`. Nor are the record for a day with a missing opening bar (H-15) or the previous-close rule (H-16) `[P1]` `[P2]`. Nor is the window rule for Strategy B (H-07) `[Q1]`. Nor is the rule for account equity after an unpriced session (H-17) `[U3]`. Nor is a bar missing after the entry in a paper file (H-18) `[Z2]` `[Z3]`.
- To be proposed for prospective tracking a candidate must meet your H-08 minimum effect on the published sample. A merely positive result is not enough `[D4]`.
- Planned risk of zero or less sends no order, logged `[C3]`.
- A share count of zero or less sends no order: zero return, logged `no_order_zero_size`. That covers an equity of zero or less. No margin call or added capital is modelled `[Z2]`.
- A short-sale restriction counts for a session only if it could be known at the decision `[Z2]`.
- Paper files keep a fill at the bar's open when a bar opens beyond the stop or the target (F-A5, F-A7), on the basis of both notebooks. The ORB paper's sentence that losses were capped at −1R is recorded beside them as unresolved, and the R3 reconciliation counts the exits it affects `[Z2]`. Figures 3 and 6 of that paper each show one loss well beyond −1R, and neither confirms the rule (SPEC §1.1) `[AD1]`.
- `B1-code` is two files, one for each public listing, as `B2-code` already is. Nothing is chosen between the listings `[Z3]`.
- A code file treats a dividend amount missing from the record as zero, as both listings do, and the session's inputs are then `unresolved`. How such a session counts outside the reconciliation table is not settled here: that is rule 4 of §4.10, pending H-07 part (a) `[Z3]`.
- H-13 is needed before R3, where earlier revisions said R4. Its status is unchanged `[Z5]`.
- The reported Sharpe ratio is the mean daily net return over its sample standard deviation, times √252, with a zero risk-free rate. A source's own figure is shown beside it in a reconciliation (`FINAL_VALIDATION_PROTOCOL.md` §8.1) `[Z4]`.
- A run on synthetic fixtures is not a trial `[Z4]`.
- No minimum number of days, sessions or trades is a promotion condition `[C5]`.
- Target rule kept as two paper specs (touch, through); executable spec requires trade-through.
- No mirrored stop, no minimum stop distance, no fill-bar volume in sizing.
- No numeric replication tolerance; no fixed trade-count threshold.
- DSR as a diagnostic; PBO only if selecting among variants; CPCV not used.
- The independent implementer sees spec text only.
- No broker connection, no live or paper order code, no Reddit collection in this phase.

---

<!-- ===== PART 6 OF 7: FINAL_PREIMPLEMENTATION_CHECKLIST.md ===== -->

# FINAL_PREIMPLEMENTATION_CHECKLIST.md

**Final reconciliation — prerequisites in dependency order.** Prepared 26 December 2026.

Until 28 December 2026 nothing on this list had been started. On that day you gave G-1 and G-2 (`FINAL_USER_DECISIONS.md`, "Approvals on record"). They authorise synthetic-only development, which is items 3.1 to 3.6, and nothing that touches real data, a vendor or a broker `[AA1]`. Items 1.10 to 1.12 were done the same day, so gate S0 is passed. When revision 10 was issued no project code had been written; the status of each later item is kept in `07_synthetic_prototype/GATE_STATUS.md`. Completing this list is not approval to implement; every other stage needs your go-ahead.

Legend for the "Blocked by" column: **—** nothing; **You** a decision in `FINAL_USER_DECISIONS.md`; **Vendor** a written vendor answer; **Broker** a written broker answer.

Gate names (S0–S6, F0, F1, R0–R11 `[AA2]`) are those in `FINAL_VALIDATION_PROTOCOL.md` §1.

**Revision 1, 27 December 2026.** Corrected by `FINAL_CORRECTION_ADDENDUM.md`. Changed passages carry a tag from `[C1]` to `[C5]`. The text as issued on 26 December is kept in `as_issued_2026-12-26/`.

**Revision 2, 27 December 2026.** Corrected by `FINAL_CORRECTION_ADDENDUM_R2.md`; tags `[D1]` to `[D4]`. Revision 1 is kept in `revision_1_2026-12-27/`.

**Revision 3, 27 December 2026.** Corrected by `FINAL_CORRECTION_ADDENDUM_R3.md`; tags `[J1]` to `[J4]`. Revision 2 is kept in `revision_2_2026-12-27/`.

**Revision 4, 27 December 2026.** Corrected by `FINAL_CORRECTION_ADDENDUM_R4.md`; tags `[K1]` to `[K4]`. Revision 3 is kept in `revision_3_2026-12-27/`.

**Revision 5, 27 December 2026.** Corrected by `FINAL_CORRECTION_ADDENDUM_R5.md`; tags `[P1]` and `[P2]`. Revision 4 is kept in `revision_4_2026-12-27/`.

**Revision 6, 27 December 2026.** Corrected by `FINAL_CORRECTION_ADDENDUM_R6.md`; tags `[Q1]` to `[Q5]`. Revision 5 is kept in `revision_5_2026-12-27/`.

**Revision 7, 27 December 2026.** Corrected by `FINAL_CORRECTION_ADDENDUM_R7.md`; tags `[U1]` to `[U4]`. Revision 6 is kept in `revision_6_2026-12-27/`.

**Revision 8, 27 December 2026.** This file was not changed in revision 8.

**Revision 9, 28 December 2026.** Corrected by `FINAL_CORRECTION_ADDENDUM_R9.md` after an audit of the whole package; tags `[Z1]`, `[Z4]`, `[Z5]` and `[Z7]`. Revision 8 is kept in `revision_8_2026-12-27/`.

**Revision 10, 28 December 2026.** Changed by `FINAL_CORRECTION_ADDENDUM_R10.md`, which records your approvals G-1 and G-2 and puts into force the gate structure they accept; tags `[AA1]` and `[AA2]`. No trading rule, fixture output or decision status changed. Revision 9 is kept in `revision_9_2026-12-28/`.

**Revision 10.1, 29 December 2026.** Changed by `FINAL_CORRECTION_ADDENDUM_R10_1.md`, after a review of what the synthetic prototype showed; tags `[AB1]`. No trading rule and no decision status changed, and nothing is approved. Revision 10 is kept in `revision_10_2026-12-28/`.

**Revision 10.1.3, 31 December 2026.** Changed by `FINAL_CORRECTION_ADDENDUM_R10_1_3.md`, after the audit of specification version 0.6.2 (`08_independent_audit_v0.6.2/`) and your words "Make the corrections"; tags `[AD1]` to `[AD3]`. No trading rule and no decision status changed, and nothing is approved. Revision 10.1.1 is kept in `revision_10_1_1_2026-12-30/`. Revision 10.1.2 changed the prototype folder only.

---

## Stage 0 — Review of this package

| # | Item | Who | Blocked by |
|---|---|---|---|
| 0.1 | Send the package for external review: `FINAL_RECONCILIATION_REPORT.md`, the latest correction addendum and `FINAL_SUPPORTING_FILES_COMBINED.md`, which holds the seven supporting files `[Z7]` | You | — |
| 0.2 | Record corrections from that review in a dated addendum that gives every revised passage. Then update the affected passages in place, each tagged, and keep the as-issued copies `[C4]` | Assistant | 0.1 |

## Stage 1 — Decisions that unblock synthetic work `[C4]`

**1.0. Needed to start the synthetic prototype (gate S0) `[AA1]` `[AA2]`.**

| # | Item | Who | Blocked by |
|---|---|---|---|
| 1.10 | Give G-1 (go-ahead for synthetic-only project code) and G-2 (the gate structure of `FINAL_CORRECTION_ADDENDUM_R9.md` §8.3). Given on 28 December 2026 | You | — |
| 1.11 | Record G-1 and G-2 word for word in a dated record, and write the configuration register (`07_synthetic_prototype/`). Done on 28 December 2026 | Assistant | 1.10 |
| 1.12 | Review the configuration register. Gate S0 passes when you have. Done on 28 December 2026, in the words "Reviewed, pass S0" | You | 1.11 |

**1A. Needed to freeze the research specification (gate F0). Until revision 9 these stood at gate S0 and held up items 3.1–3.6. They no longer do `[AA2]`.**

| # | Item | Who | Blocked by |
|---|---|---|---|
| 1.1 | Answer H-06 (both B signals?) | You | — |
| 1.2 | Answer H-07, all three parts: the band window and what a data gap in either window does; the `B2` volatility window; an open position at a `W-strict` decision with no band `[Q1]` `[U1]` `[U2]` | You | — |
| 1.3 | Agree the structure of H-08 (numbers come later) | You | — |
| 1.7 | Answer H-17, questions (a) and (b): account equity after a session with no recorded return; whether the fixed-reference companion is registered `[U3]`. An answer here does not give the F-B12 confirmation, which is item 1.8 `[Z1]` | You | — |
| 1.5 | Record the answers to 1.1–1.3, 1.7 and 1.14 `[AD3]`, and to item 4.10, in a dated decisions file (gate F0, with item 1.9; until revision 9 this was gate S0, without 4.10) `[AA2]` | Assistant | 1.1–1.3, 1.7, 1.14, 4.10 |
| 1.8 | Give or withhold the separate F-B12 confirmation under H-17: how a code file's sessions count outside the reconciliation table. A yes to H-17 (a) or (b) does not give it. It is not a condition of S0; your answer is recorded at F0 `[AA2]`. It is needed for item 3.3 to write the second output of fixture B-63 and one clause of B-55, and for item 3.6 to check the other-output clause of assertion 21 (VAL §1) `[Z1]` | You | — |
| 1.9 | Record the F-B12 answer in the same decisions file `[Z1]` | Assistant | 1.8 |
| 1.13 | Answer the ten points found while the prototype was built (DEC, after H-18). Five are needed at F0 and the others before the second step of F1. No Phase S gate waits for them `[AB1]`. The two further questions after them: `SSR` before the second step of F1, `R2-GAP` before item 5.2 is judged `[AD2]` `[AD3]` | You | — |
| 1.14 | Answer H-11 and H-12 for `B0-paper`, `B1-paper` and `B2-paper`, which carry both settings and are frozen before R3 `[AD3]` | You | — |

**1B. Needed only before the run zone is built (gate S6, then R1). Does not hold up 1A or items 3.1–3.6.**

| # | Item | Who | Blocked by |
|---|---|---|---|
| 1.4 | Answer H-09 (second account or separate machine) | You | — |
| 1.6 | Record the H-09 answer in the same decisions file | Assistant | 1.4 |

H-05 is not in Stage 1. The two reference margin scenarios run in parallel with no broker named; H-05 is item 4.6.

## Stage 2 — Letters you may send in parallel (no data, no purchase)

Drafts are in `FINAL_DATA_AND_LICENCE_DECISION.md` §6 and `FINAL_RECONCILIATION_REPORT.md` §4. I do not send them.

| # | Item | Who | Blocked by |
|---|---|---|---|
| 2.1 | Answer H-01 (will you write and wait?) | You | — |
| 2.2 | Send the Alpaca questions | You | 2.1 |
| 2.3 | Send the archive-vendor questions (provenance, bar construction, licence date) | You | 2.1 |
| 2.4 | Check whether you have institutional access to a research database | You | — |
| 2.5 | Tell me your Claude plan and training setting (H-10) | You | — |
| 2.6 | If you have a broker in mind (H-05), send the margin questions to it | You | H-05 |
| 2.7 | Confirm the TQQQ split dates from the fund sponsor's own page | Assistant, reading a public page | — |
| 2.8 | Identify an official source of trading-halt records and read its terms (SPEC §2.5) `[D3]` | Assistant, reading public pages | — |
| 2.9 | Identify the official exchange calendar, with early closes, for every year of the sample, and read its terms (SPEC §6 item 17) `[Z5]` | Assistant, reading public pages | — |
| 2.10 | Identify the source of the SPY dividend record (SPEC §4.8) and of the official record of market-wide halts (SPEC §6 item 25), and read their terms `[Z5]`. For the four halts of March 2020 the record is read `[AD1]` | Assistant, reading public pages | — |

## Stage 3 — Possible with no market data at all (Phase S)

| # | Item | Gate | Who | Blocked by |
|---|---|---|---|---|
| 3.1 | Split the spec register into one versioned file per spec ID, each with its configuration block; hash each | S1 | Assistant drafts, you review | 1.12 `[AA2]` |
| 3.2 | Write the evidence register and the trial-ledger schema with the five run classes | — | Assistant | — |
| 3.3 | Author synthetic fixtures and expected outputs from the spec text | S2 | A session that will not write the engine | 3.1; for the second output of B-63 and one clause of B-55 also 1.9 `[Z1]` |
| 3.4 | Build the engine against the fixtures | S3 | Main session | 3.1; your go-ahead to write code, given as G-1 `[AA1]`; 3.3 before the gate can pass `[Z5]` |
| 3.5 | Build the independent implementation from spec text only | S4 | Independent implementer, blind | 3.1; your go-ahead, given as G-1 `[AA1]`; 3.3 before the gate can pass `[Z5]` |
| 3.6 | Run the causality tests on synthetic data | S5 | Main session | 3.4; for the other-output clause of assertion 21 also 1.9 `[Z1]` |
| 3.7 | Create the run zone and pass the eight reachability checks | part of R1 | You, with instructions from me | 1.6 `[C4]` |
| 3.8 | Build the runner with manifest validation and refusals; exercise it on synthetic data only | S6 | Main session writes; you install in the run zone | 3.4, 3.7 |
| 3.9 | Set up release signing with a key that needs your presence | — | You | 3.7 |
| 3.10 | Set up the run log, hash chain and an external anchor location | — | You | 3.7 |
| 3.11 | Read-only audit of specs, engine and fixtures | — | Auditor session | 3.4, 3.5 |
| 3.12 | Freeze. Re-issue and hash the spec files with the recorded answers; rewrite any fixture whose expected output changed; re-run 3.4 to 3.6 and 3.11 on the frozen configuration. The paper, notebook and code files first; the `-exec` files in a second step once item 4.9 is answered `[AA2]` | F1 | As for 3.1 to 3.6 and 3.11 | 1.5, 1.9, 3.4 to 3.6; for the second step also 4.9 |

Until revision 9, items 3.1 to 3.6 all stood behind item 1.5, and so behind H-17 as well as H-06, H-07 and the H-08 structure. From revision 10 they stand behind item 1.12 only, and are built on the provisional configuration of the register `[AA2]`. The equity rule is still part of every spec file (3.1), of the fixture set (3.3), of both engines (3.4, 3.5) and of the causality assertions (3.6) `[U3]`. Each of those is therefore provisional until H-17 is recorded at F0 and item 3.12 has re-run them. H-17 here means questions (a) and (b). The separate F-B12 confirmation (items 1.8 and 1.9) holds up only the code-file outputs outside the reconciliation table: the second output of fixture B-63, one clause of B-55 and the other-output clause of assertion 21 (VAL §1). A yes to (a) or (b) does not release them `[Z1]`.

Stage 3 writes code. This document does not authorise it. Your approval G-1 of 28 December 2026 does, for synthetic-only work: items 3.1 to 3.6 `[AA1]`. It authorises no real market data, vendor download, broker connection, purchase, paper order or live order. Items 3.7 to 3.10 concern the run zone and wait for H-09.

The division of gate S0 proposed in `FINAL_CORRECTION_ADDENDUM_R9.md` §8 is in force from revision 10: you accepted it as G-2 on 28 December 2026 `[AA2]`. A parameterised synthetic prototype may begin once item 1.12 is done, before item 1.5. At revision 9 this was a proposal `[Z5]`.

## Stage 4 — Blocked by written answers or by your decisions

| # | Item | Gate | Blocked by |
|---|---|---|---|
| 4.1 | Choose the Strategy A source (H-02) | — | Vendor (2.2 or 2.3), You |
| 4.2 | Decide Strategy B history: partial from 2016, or the optional paid 2007–2015 path (H-03) | — | You; Vendor for the paid path |
| 4.3 | Decide on quote data (H-04) | — | You; Vendor |
| 4.4 | Fix the permitted output tier per source (H-10) | — | Vendor (2.2, 2.3), You (2.5) |
| 4.5 | Record the rights answers | R0 | 4.1–4.4 |
| 4.6 | Fix the margin scenario before the R4 grid is fixed; obtain `M-broker-written` if any result is to be called achievable (H-05). Until then `M-1x` and `M-maint-ref` run side by side `[C4]` | — | You; Broker (2.6) |
| 4.7 | Fix the short-sale restriction rule and locate assumption. The rule is question `SSR` in DEC `[AD2]` | — | You for the rule; Broker for the locate part |
| 4.8 | Any purchase | — | You. Not recommended until 2.3 is answered |
| 4.9 | Answer H-11 and H-12 for the `-exec` files, and H-14 `[AD3]`: order lifetime, the no-trade minute, a missing bar in an open position. Until then H-11 and H-12 are declared parameters, H-14 is specified at its default, and none is approved `[Z5]` `[J4]` `[K3]` | — | You |
| 4.10 | Answer H-13, H-15, H-16 and H-18: sessions with no recorded return, how a day with a missing opening bar is recorded, Strategy B's previous-session close, and a bar missing after the entry in a paper file. Until then H-15, H-16 and H-18 are declared parameters, H-13 is specified at its default, and none is approved `[Z5]` `[P1]` `[P2]` | — | You |

## Stage 5 — Real data, inside the run zone only (Phase R)

| # | Item | Gate | Blocked by |
|---|---|---|---|
| 5.1 | Finish and re-verify the run zone with the data vendor's network route as the only outbound path | R1 | 3.7, 4.5 |
| 5.2 | Ingest; data contract; bar-convention proof; halt records and gap classes (SPEC §2.5); quality audit; a recovery attempt from the second source for every `G-data` gap in a regular session, the 16 warm-up sessions of Strategy B included `[D3]` `[J3]` `[K3]` `[Q4]` | R2 | 5.1, 2.7 to 2.10 `[Z5]` `[AD3]`; the answer to `R2-GAP` before the gate is judged `[AD3]` |
| 5.3 | Source reconciliation and baseline replication on W1 | R3 | 5.2, 4.10 `[P1]` `[P2]`, 3.12 `[AA2]` |
| 5.4 | Cost and execution stress on W1. Bar-level entry prices are proxies, not fills `[J1]` | R4 | 5.3, 4.6, 4.7, 4.9 `[Z5]`, the second step of 3.12 `[AA2]` |
| 5.5 | **Set the H-08 numbers** (hurdle, cost range, horizon, and the items of VAL §8.2 step 6 `[Z4]`). The hurdle is also the promotion bar in VAL §10 `[D4]` | — | 5.4, You |
| 5.6 | Neighbourhood, breakdowns, statistics and the power statement | R5–R7 | 5.4 for R5 and R6; 5.5 for R7 `[Z5]` |
| 5.7 | Read-only audit | R8 | 5.6 |
| 5.8 | Single W3 run from a pre-registered manifest | R9 | 5.7 |
| 5.9 | Freeze record; anchor the log head | R10 | 5.8, You |
| 5.10 | Prospective tracking | R11 | Separate approval; later phase |

## Not on this list

Broker connection, order code of any kind (paper or live), position sizing for real money, Reddit collection, futures versions of either strategy, and any strategy variant beyond the registered specs.

---

<!-- ===== PART 7 OF 7: FINAL_CHANGELOG.md ===== -->

# FINAL_CHANGELOG.md

**Final reconciliation — every substantive change from the High package.** Prepared 26 December 2026.

- The High and Medium files are unchanged. Each row names the High location, what it said, what the final package says instead, why, and the evidence.
- Type: **Error** (High was wrong), **Conflict** (High contradicted itself), **Refine** (right in substance; wording or scope tightened), **Gap** (High missed it or left it unverified), **Withdrawn** (a High recommendation no longer made).
- Origin: **Review** (raised by the reconciliation review and verified here), **Own** (found in this pass), **Both**.
- Evidence labels: DIRECT, AGENT, INFERENCE as defined in `FINAL_RECONCILIATION_REPORT.md` §2.
- Abbreviations for High files: H-SPEC = `HIGH_STRATEGY_SPEC_CORRECTIONS.md`; H-ARCH = `HIGH_ARCHITECTURE_AND_VALIDATION_REVISIONS.md`; H-DATA = `HIGH_DATA_AND_LICENCE_REVIEW.csv`; H-DEC = `HIGH_OPEN_DECISIONS.md`; H-VER = `HIGH_SOURCE_AND_CODE_VERIFICATION.md`; H-AUDIT = `HIGH_SECOND_PASS_AUDIT.md`.
- Final files: REPORT, SPEC, DATA, ARCH, VAL, DEC, CHECK (the `FINAL_` files by their middle word).
- **Revision 1, 27 December 2026.** Section L, at the end, lists the corrections made after a second independent review. Sections A to K are as issued. Rows B1, B3 and B4 are qualified by L1 and L2; the full text is in `FINAL_CORRECTION_ADDENDUM.md`.
- **Revision 2, 27 December 2026.** Section M lists four further corrections after a third review; the full text is in `FINAL_CORRECTION_ADDENDUM_R2.md`. Rows L1, L2 and L6 are qualified by M1 to M3.
- **Revision 3, 27 December 2026.** Section N lists four final corrections after a fourth review; the full text is in `FINAL_CORRECTION_ADDENDUM_R3.md`. Rows L1, M1 and M3 are qualified by N1 to N4.
- **Revision 4, 27 December 2026.** Section O lists four narrow corrections after a fifth review; the full text is in `FINAL_CORRECTION_ADDENDUM_R4.md`. Rows N1 and N3 are qualified by O1, O2 and O4; row M3 by O3.
- **Revision 5, 27 December 2026.** Section P closes two specification gaps after a sixth review; the full text is in `FINAL_CORRECTION_ADDENDUM_R5.md`. Row O3 is qualified by P1 and P2.
- **Revision 6, 27 December 2026.** Section Q gives the rule for Strategy B's two historical windows, the warm-up dates and one correction after a seventh review; the full text is in `FINAL_CORRECTION_ADDENDUM_R6.md`. Rows P1 and P2 are qualified by Q3 and Q5; the open point they left (SPEC §6 item 16) is closed by Q1 and Q2.
- **Revision 7, 27 December 2026.** Section U gives the corrections after an eighth review of three points in revision 6; the full text is in `FINAL_CORRECTION_ADDENDUM_R7.md`. Row Q2 is qualified by U1, row Q1 by U2, and the open point of revision 6 (SPEC §6 item 18) is closed by U3. The letters R, S and T are not used as tags: R and S already name the gates.
- **Revision 8, 27 December 2026.** Section Y gives two corrections after a ninth review; the full text is in `FINAL_CORRECTION_ADDENDUM_R8.md`. Row U3 is qualified by Y1 and row U1 by Y2. The letters V, W and X are not used as tags: they already name settings and a fill-in.
- **Revision 9, 28 December 2026.** Section Z lists the corrections made after an audit of the whole package; the full text, the decision sheet and the gate proposal are in `FINAL_CORRECTION_ADDENDUM_R9.md`. Row Y1 is qualified by Z1. No rule that an earlier review accepted is reversed.
- **Revision 10.1.3, 31 December 2026.** Section AD records the corrections that the audit of specification version 0.6.2 led to; the full text is in `FINAL_CORRECTION_ADDENDUM_R10_1_3.md`. Rows Z2, Z3, Z4 and AA2 are qualified by AD1 to AD3. No trading rule and no decision status changed. Revision 10.1.2 changed `07_synthetic_prototype/` only.
- **Revision 10.1.1, 30 December 2026.** Section AC records two corrections after your review of the published revision 10.1; the full text is in `FINAL_CORRECTION_ADDENDUM_R10_1_1.md`. Row AB1 is qualified by AC1. No trading rule and no decision status changed.
- **Revision 10.1, 29 December 2026.** Section AB records three corrections that building the synthetic prototype showed to be needed; the full text is in `FINAL_CORRECTION_ADDENDUM_R10_1.md`. Row L2 is qualified by AB1. No trading rule and no decision status changed.
- **Revision 10, 28 December 2026.** Section AA records your approvals G-1 and G-2 and the gate structure they put into force; the full text is in `FINAL_CORRECTION_ADDENDUM_R10.md`. Row L4 is qualified by AA2. No trading rule, fixture output or decision status changed. The two-letter tag follows Z and names no setting.

---

## A. Margin and leverage

| # | High | Final | Type · Origin | Why and evidence |
|---|---|---|---|---|
| A1 | H-SPEC: scenario `M-rule-min`, described as a rule-minimum inference | Renamed `M-maint-ref`, "maintenance-only reference ratio" | Refine · Review | The amended rule sets no multiple and no position cap. A trade beyond the ratio creates a deficit to be satisfied; it is not prohibited. Rule 4210(a)(17)–(19), (d)(2), DIRECT |
| A2 | H-DEC H-05: `M-rule-min` recommended as the headline | No multiplier selected. `M-1x` and `M-maint-ref` side by side; nothing called broker-feasible without `M-broker-written` | Withdrawn · Review | Broker, entity, account type and jurisdiction are unknown; a firm may be on either regime until 20 Oct 2027 and may set house rates. Rule 4210(d)(1), DIRECT; SEC order 91 FR 20735, DIRECT passage |
| A3 | Regulation T not read | Read. 50% long, 150% short; computed on the day's combined transactions; no intraday requirement; silent on leveraged funds | Gap · Own | 12 CFR 220.4(c)(1), 220.12, DIRECT passages; rest AGENT |
| A4 | Old regime described loosely | Under the old regime the limit was four times the **previous day's** maintenance excess, with no long/short split. 1.333 for a 3× long fund is stated in the 2009 notice. 3.33× and 1.11× appear in no regulator text | Refine · Own | Regulatory Notice 09-53, DIRECT passage; deleted rule text, AGENT |
| A5 | Short ratios given without conditions | 3.33× holds only where 30% exceeds the $5-a-share floor (above about $16.67). Whether the floor scales for leveraged funds: not found | Gap · Own | Rule 4210(c)(3), DIRECT; interpretation 4210(c)/13, DIRECT passage |
| A6 | Closing the trade the same day not addressed | It does not cancel a deficit | Gap · Own | Rule 4210(d)(2)(B)(iv)b., (C)(ii), DIRECT |
| A7 | Scope for non-US customers not addressed | No residence rule found. The duty follows the carrying member firm (INFERENCE). One broker's FAQ shows it depends on the carrying entity. US figures are not presumed | Gap · Review | Rule 4210(a)(3), AGENT; broker FAQ, DIRECT passage |
| A8 | Short-sale rules mentioned, not read | Locate requirement and the 10% price-test trigger read | Gap · Own | 17 CFR 242.203(b)(1), 242.201(b), DIRECT passages |
| A9 | — | Draft questions for a broker added | Gap · Own | REPORT §4 |

## B. Execution timing and fills

| # | High | Final | Type · Origin | Why and evidence |
|---|---|---|---|---|
| B1 | H-SPEC: `E0` (09:35 open) is the baseline of `A1-exec`. H-ARCH: the 09:35 open is `paper_idealised` and barred from evaluation | `E0` is idealised: an optimistic bound, always reported, never the promotion result. `E1` (09:36 open) is the bar-only headline | Conflict · Review | The first print at or after 09:35:00 can precede an order that depends on the 09:34 close. Timing logic |
| B2 | "Executable" used for bar-based results | With bars only nothing is called executable. Fill classes are `idealised`, `causal_bar_approx`, `quote_based` | Refine · Own | Same |
| B3 | H-SPEC: at the `E1` fill, a trade already through the stop "is rejected and logged". The review asked the same for `E0` and `E1` | **Not adopted.** A pre-submission check on the last completed bar; if a fill still lands beyond the stop the trade stands as an immediate stop-out, flagged and counted | Error · Own | Rejecting on the fill price uses information available only after the fill and removes the worst fills. INFERENCE |
| B4 | Strategy B `-exec`: fill at the open of the bar stamped at the decision time | B has `E0` and `E1` too | Gap · Own | Same defect as B1. Neither High nor the review raised it |
| B5 | `EQ` not named | Quote-based level `EQ` defined, with the data it needs | Refine · Review | SPEC §2.2 |
| B6 | End-of-day exit at the last close less `s` | Labelled `scheduled_exit_approx`; sensitivity at the last bar's open | Refine · Own | The last print cannot be assumed for a market order. INFERENCE |
| B7 | Short-sale restriction days not handled | Flagged sessions; default no short entry; sensitivity | Gap · Own | 17 CFR 242.201 |

## C. Costs

| # | High | Final | Type · Origin | Why and evidence |
|---|---|---|---|---|
| C1 | One all-in `s` plus `s_stop`; formulas partly in prose | One formula per order type; separate `s_in`, `s_out`, `s_stop`; each order pays exactly one or none | Refine · Both | Prevents double counting. SPEC §5 |
| C2 | 1¢ "central", 2¢ "pessimistic" | `S1` and `S2`, provisional stress points; never called expected or realistic | Refine · Review | No independent cost measurement exists in the material |
| C3 | — | Gross, paper cost, `S1`, `S2` and the break-even cost per share shown together in every table | Gap · Review | VAL §5 |
| C4 | Target fill not tied to the cost model | Limit fill at the target pays no spread term and needs a trade through by one tick | Refine · Own | SPEC §5.2 |
| C5 | Impact and regulatory fees unstated | Explicit terms: impact zero at baseline as a labelled assumption; fees zero and flagged until a broker schedule exists | Gap · Own | SPEC §5.1 |
| C6 | H-DEC H-08: Sharpe 0.5 at 1¢ recommended as the threshold | No number fixed. Structure agreed first; numbers after the cost feasibility review | Withdrawn · Review | The hurdle is a preference, and the cost level is unknown |

## D. Strategy A specifications

| # | High | Final | Type · Origin | Why and evidence |
|---|---|---|---|---|
| D1 | Bar source of the opening range not stated | Both notebooks build it from one-minute bars, by row count. Final specs use five one-minute bars by clock time; row counting stays in the notebook specs; native five-minute bars are a reconciliation comparison | Gap · Review | Notebook cells, DIRECT |
| D2 | `A1-paper`, `A1-paper-strict` | Renamed `A1-paper.touch`, `A1-paper.through`; `A2-paper` gets the same pair | Refine · Own | Symmetry; neither is preferred |
| D3 | Status of the notebooks relative to the paper not stated explicitly | Described as later educational implementations on other data: reconciliation targets, not the paper's private code | Refine · Review | Notebook text, DIRECT |
| D4 | H-VER: ORB paper has 23 pages | 18 pages. Pinpoints were correct | Error · Own | PDF metadata and extracted text, DIRECT |
| D5 | Fill-ins listed in prose | Numbered fill-in table F-A1 to F-A11 | Refine · Own | SPEC §1.1 |

## E. Strategy B specifications

| # | High | Final | Type · Origin | Why and evidence |
|---|---|---|---|---|
| E1 | `W-substitute` as default for all specs | It is the public code's behaviour. In paper and executable specs it is a declared implementation assumption; `W-strict` is a pre-declared sensitivity; your choice (H-07) | Refine · Review | The paper states no rule. Paper p.6, DIRECT; Python cell 7, DIRECT |
| E2 | — | The 14 source dates are recorded at every band calculation; no forward-fill in the canonical data layer | Gap · Review | ARCH §6; VAL §3 |
| E3 | `B1-exec`, `B2-exec` with the signal left to H-06 | Written as `.text` and `.code` variants with every other rule common | Refine · Review | SPEC §4.6 |
| E4 | Order of operations in `B1-paper` implicit | Stated as fill-in F-B4: exit check first; no same-direction re-entry at that decision; alternation counted | Gap · Own | Paper pp.9, 13, DIRECT |
| E5 | B0 and B1 share-count rounding inferred | Floor confirmed from the rendered page | Refine · Own | Paper p.10, DIRECT (image) |
| E6 | Paper's slippage study cited as support for the executable fill | Kept as author evidence for SPY only, at the authors' size; says nothing about QQQ or TQQQ | Refine · Own | Paper p.25, DIRECT |

## F. Validation and statistics

| # | High | Final | Type · Origin | Why and evidence |
|---|---|---|---|---|
| F1 | 1,225 sessions presented as the requirement for 80% power | Illustration only, with a range of about 1,100 to 1,370. No sample-size threshold | Refine · Review | Depends on normality, independence and an in-sample gross effect |
| F2 | Minimum effect proposed in the decisions file | Chosen by you, after the cost review, before any confirmatory run; procedure in VAL §8.2 | Refine · Review | — |
| F3 | Runs counted without classes | Five run classes; all counted; counts kept per class | Gap · Review | SPEC §0.1; VAL §8.4 |
| F4 | Agreement of two implementations treated as the replication gate | Necessary, not sufficient | Refine · Review | Shared spec errors survive it |
| F5 | Gates G-1 to G11 in one list | Split into Phase S (synthetic, no data) and Phase R (real data) | Refine · Own | Makes clear what can proceed now. VAL §1 |
| F6 | Fixture for entry through the stop: "rejected" in `-exec` | Fixtures A-3, A-15, A-16 follow B3 | Error · Own | Consequence of B3 |
| F7 | — | Reconciliation step added: one-minute-built against native five-minute opening range | Gap · Review | VAL §4 |
| F8 | — | Data-cleaning policy: rules fixed before any strategy run; none chosen by effect on results | Gap · Own | The authors' own update shows cleaning choices moving results. AUTHOR |

## G. Data and licences

| # | High | Final | Type · Origin | Why and evidence |
|---|---|---|---|---|
| G1 | H-DEC H-03: buy the Kibot set "if you are willing to spend about $145" | **Withdrawn.** No purchase recommended until provenance and bar rules are answered in writing | Withdrawn · Review | Upstream source and trade-condition rules are not published. Vendor pages, DIRECT and AGENT |
| G2 | H-DEC H-03: on a 2016 start "three quarters of the B sample is untested" | About half | Error · Own | May 2007 to Dec 2015 is about 8.7 of 17 years |
| G3 | Alpaca free plan treated as giving consolidated history | Its documentation pages disagree on this; added to the written questions. If not available, no adequate cost-free source is confirmed | Gap · Own | Three documentation pages, DIRECT |
| G4 | FirstRate: "AI permitted" | The permission is in the FAQ; the licence text speaks only of service providers | Refine · Own | Licence and FAQ, AGENT |
| G5 | IQFeed terms "not found" | General DTN terms found (14 Apr 2026): internal use, licences end on termination. The IQFeed subscriber agreement itself is still not public | Refine · Own | AGENT; termination passage DIRECT |
| G6 | Databento: consolidated set starts 30 Jun 2025 | Confirmed for every schema; nothing in its US-equity list starts before 1 May 2018; use rights end on termination | Refine · Own | AGENT; termination clause DIRECT |
| G7 | Massive Developer "misses most of 2016" | Today its rolling window reaches back to about late December 2016; quotes exist only at the $199 tier | Refine · Own | Knowledge-base page, DIRECT passage |
| G8 | Institutional access listed as an option without terms | Published terms: institutions only; academic, non-commercial research. Whether this use qualifies is for the institution | Gap · Review | Terms of use, DIRECT passage. No specific institution was looked up |
| G9 | Bar conventions per vendor not recorded | Kibot, FirstRate and Alpaca all state start-of-bar stamps and omit no-trade minutes | Gap · Own | Vendor pages, DIRECT and AGENT |
| G10 | Vendor questions as a CSV column | Full, paste-ready questions per vendor, including output tiers, second account, retention | Refine · Review | DATA §6 |
| G11 | A single-exchange feed not ruled out explicitly | Stated as inadequate for these strategies | Gap · Own | Vendor documentation gives its share as about 2.5% of volume, DIRECT |

## H. Architecture

| # | High | Final | Type · Origin | Why and evidence |
|---|---|---|---|---|
| H1 | H-DEC H-09: recommended a virtual machine or container holding key, data and runner | A container or local VM controlled by the assistant's own account is **not** a boundary. Minimum: a second standard account passing eight reachability checks. Stronger: a separate machine | Refine · Own | High required "no route from the assistant's environment" but did not say that a same-account container or VM fails that test. Whoever controls the runtime, image file or mounts controls the contents. Claude Code documentation, DIRECT; operating-system reasoning, INFERENCE |
| H2 | Second account described as "lighter and adequate only if…" | Conditions made into a checklist that is a gate (R1) | Refine · Own | ARCH §3.2 |
| H3 | Signed release required | The signature must need your presence; a key held in an agent in the research account does not qualify | Gap · Own | INFERENCE |
| H4 | Manifests and allow-list implied | Runner contract written out: manifest fields, allow-list contents, refusal conditions, single-use windows | Gap · Review | ARCH §5 |
| H5 | Tier O1 included daily returns and the equity curve | O1 is aggregates only. Daily returns and equity curves are O2 until a vendor permits them | Refine · Both | One vendor's agreement counts derived data as market data. Contract §1, DIRECT |
| H6 | Hash-chained log "with external anchor" | Stated limits: tamper-evident back to the anchor, never tamper-proof; nothing protects against the owner | Refine · Review | ARCH §7, §8 |
| H7 | Independent implementer sees "the frozen spec and the fixtures" | Sees spec text and the data contract only, and writes its own fixtures. Never the engine, its outputs, its expected results or the main session's reasoning | Refine · Review | ARCH §4 |
| H8 | — | Table of what each mechanism does and does not do, including Keychain, environment variables and network limits | Gap · Review | ARCH §2 |
| H9 | — | Threat table T1–T6 with what is and is not achievable for a personal project | Gap · Review | ARCH §1, §8 |

## I. Decisions

| # | High | Final | Type · Origin |
|---|---|---|---|
| I1 | Each decision had one recommended option | Each has: what research resolves, what needs you, default, alternatives, dependencies, one exact question, and a labelled provisional planning assumption | Refine · Review |
| I2 | H-02 recommended Alpaca, else Kibot | Alpaca only if its written answer permits; no purchase recommended | Withdrawn · Review |
| I3 | H-05 recommended a headline scenario | None selected | Withdrawn · Review |
| I4 | H-08 recommended numbers | Structure now, numbers later | Withdrawn · Review |
| I5 | H-09 recommended VM or container | Second standard account or separate machine | Refine · Own |
| I6 | H-10 allowed O3 under two licences | O1 until each vendor answers the specific question | Refine · Review |
| I7 | Decisions listed H-01 to H-10 | Same numbering, with an order of consequence and which ones unblock synthetic work | Refine · Own |

## J. What did not change

- Source hierarchy: paper, then authors' code, then authors' later commentary, then independent sources, then anecdote.
- Two target rules for the ORB paper specs; no mirrored stop outside the notebook specs; no minimum stop distance; no fill-bar volume in sizing.
- The SPY absolute-move formula, band anchors, decision clock and sampled stops.
- Separate paper, Python and MATLAB specifications for Strategy B.
- Windows W1 to W4 and the signed freeze.
- No numeric replication tolerance; no universal trade-count rule.
- DSR as a diagnostic, PBO only when selecting, CPCV not used.
- One small custom runner; no framework stack; no agent swarm.
- Reddit: nothing collected; manual reading only if ever.
- No broker connection and no order code in this phase.

## K. Still unverified after three passes

| Item | Status |
|---|---|
| The ORB paper's private code and its original data | Unavailable |
| Sharpe and trade-count conventions in both papers | Unknown |
| TQQQ split dates from the fund sponsor | Relayed only |
| Any broker's actual margin treatment | No broker named or asked |
| Every vendor point listed in DATA §5 | Needs written answers |
| Real trading costs at 09:35 and at the half-hours | No quote data examined |
| Operating-system isolation on your machine | Not tested |
| The sec.gov copy of the SEC order; SEC Rule 15c6-1 | Not read |

## L. Revision 1 — corrections to the 26 December final package

These rows change the final package itself, not the High package. Origin is the second independent review unless marked Own. Each tag matches `FINAL_CORRECTION_ADDENDUM.md`.

| # | Final package, 26 December | Revision 1, 27 December | Type · Origin | Where |
|---|---|---|---|---|
| L1 `[C1]` | `E1` filled at the 09:36 open while its pre-submission check read the 09:35 close | `E1` reads nothing from bar 09:35 and stays at the 09:36 open, valid for a total delay under 60 seconds. One admissibility rule for all bar-based fills. The check on the 09:35 close moves to a new sensitivity level `E2`, filled at the 09:37 open. Strategy B audited: no change needed | Error · Review | SPEC §2.1–§2.3, §4.6; VAL §2, §3, §5; ARCH §6 |
| L2 `[C2]` | A fill beyond the stop closed "in the fill bar", which priced entry and exit off the same opening print | The trade stands and is closed at a later price. Quotes: first eligible quote after the fill plus a declared delay. Bars: next bar's open as the central figure, with an adverse bound shown beside it | Error · Review | SPEC §2.3, §5.2, §5.3; VAL §2, §3, §5, §10 |
| L3 `[C3]` | `R_plan` "> 0 by construction"; the `E0` check "always passes" | `R_plan ≤ 0` sends no order, logged. Positive planned risk holds only for well-formed bars, and the spec no longer relies on it | Refine · Review | SPEC §2.3; VAL §2, §3 |
| L4 `[C4]` | Three different lists of decisions needed before synthetic work (VAL S0, CHECK Stage 1, DEC) | One list. S0: H-06, H-07, H-08 structure. H-09 before the run zone (S6, R1). H-05 not needed in Phase S; needed before R4 | Conflict · Review | VAL §1; CHECK Stages 0, 1, 3, 4; DEC; REPORT §1; SPEC §6; ARCH §9 |
| L5 `[C5]` | Promotion required "a pre-declared number of days", defined nowhere | Removed. Sample length and concentration are disclosed, not thresholded. A numeric condition exists only if you set one under H-08 | Error · Review | VAL §10 |
| L6 `[C1]` | `-exec` files: any missing bar among 09:30–09:35 meant no trade | A missing fill-reference bar provisionally fills at the next bar that exists, flagged. Pending your acceptance | Refine · Own | SPEC §2.3, §6; VAL §2 (A-11) |

Unchanged by revision 1: every strategy rule in the paper and notebook specs, the cost parameters and scenario values, the margin scenarios, the data and licence findings, the statistical methods, the windows, and all ten user decisions.

## M. Revision 2 — further corrections after the third review

The third review accepted C3, C4 and C5 as resolved and accepted `E2` as a Strategy A sensitivity, kept apart from the `E1` headline and counted in the trial ledger. It asked for four more corrections. Each tag matches `FINAL_CORRECTION_ADDENDUM_R2.md`.

| # | Revision 1 | Revision 2 | Type · Origin | Where |
|---|---|---|---|---|
| M1 `[D1]` | Total delay was the sum of feed, processing and transmission delay. The time between a bar arriving and the rule being evaluated was left out | Total delay is defined directly as `order_live_ts − decision_bar_end_ts`, with a four-part breakdown that includes the wait. `order_live_ts` must be strictly earlier than the start of the fill-reference bar. Applied to A `E1`, A `E2` and B `E1` | Error · Review | SPEC §2.1, §2.2, §4.6; VAL §2, §3; ARCH §6 |
| M2 `[D2]` | The exit after a fill beyond the stop had a "central figure" and an "adverse bound"; `λ_stop` was undefined; the text assumed how a stop order behaves | `λ_stop` is the whole time from the entry fill to the closing order being live. The two conditions the figures depend on are stated. Both figures are labelled conditional bar-based scenarios, `SX-next` and `SX-adv`. The favourable figure and the broker-behaviour sentence are withdrawn | Refine · Review | SPEC §2.3, §5.2; VAL §2, §3, §5; ARCH §6 |
| M3 `[D3]` | A missing fill-reference bar filled at the next bar that exists, whatever the reason | Three classes, set by evidence outside the bars: verified halt, verified no-trade minute, data gap. Opening orders expire at the end of the fill-reference minute. A data gap is never priced. Next-bar and reopening fills are sensitivities only | Error · Review | SPEC §2.3, §2.5, §4.6, §6; VAL §1, §2, §3, §5, §8.4; ARCH §6; DATA §2, §6; CHECK 2.8, 5.2 |
| M4 `[D4]` | Promotion required only a positive net result, while VAL §8.2 required a declared minimum effect | The minimum effect is the promotion bar. No other threshold is added. The text says that meeting it on W1 is a consistency condition, not evidence | Conflict · Review | VAL §8.2, §10; DEC H-08; CHECK 5.5; REPORT §1 |
| M5 `[D1]` | `E2` awaited acceptance | Accepted in review; reported apart from the headline; counted in the trial ledger | Refine · Review | SPEC §2.2, §6; VAL §8.4; DEC |

Unchanged by revision 2: every paper and notebook rule, direction, stop, target and sizing, the `E0`, `E1` and `E2` fill references, the cost parameters and grid, the margin scenarios, every vendor and licence finding, the statistical methods, the windows, the gate order, and all ten user decisions.

## N. Revision 3 — final corrections after the fourth review

The fourth review accepted D2 and D4, and the arithmetic of D1. It asked for four more corrections. Each tag matches `FINAL_CORRECTION_ADDENDUM_R3.md`. The tags run `J1` to `J4`: the letters E to I already name entry levels, fill-ins, gap classes, decisions and the impact term.

| # | Revision 2 | Revision 3 | Type · Origin | Where |
|---|---|---|---|---|
| N1 `[J1]` | `E1` and `E2` required the order to be live before the fill-reference bar and then took that bar's open as the fill. A market order live in the intervening minute would execute earlier | `E1` and `E2` (A) and `E1` (B) are defined as next-bar-open proxies: causally admissible reference prices, not estimates of a market order's fill. `EQ` is the only level that models an actual fill. `fill_class` value renamed `next_bar_open_proxy`. `E0` is called an idealised reference, no longer a bound | Error · Review | SPEC §0.1, §2.1, §2.2, §4.6, §5.1, §5.2; VAL §3, §5, §10; ARCH §6; DEC H-04; DATA §2; REPORT §1, issue 2 |
| N2 `[J2]` | F-AX3 expired opening orders at the end of the fill-reference minute, while `SG-reopen` and `SG-nextbar` filled later with no stated lifetime | Both sensitivities are defined as overriding F-AX3 with an extended lifetime. `lifetime_rule` and the extended expiry are recorded in the event ledger and the trial ledger. The result of record is unchanged | Conflict · Review | SPEC §2.5; VAL §2, §3, §5, §8.4; ARCH §6 |
| N3 `[J3]` | Sessions with no recorded return were left out of the return series, with a count | The text states that this is a non-random missing-data problem that can bias the mean and Sharpe. Order of handling: recover from a second licensed source, disclose, test under two extreme-case imputations, and class the evaluation `incomplete` when the unknown outcomes could change the conclusion. Never zero | Refine · Review | VAL §1, §2, §3, §8.1, §8.4, §8.5, §10; SPEC §2.5; ARCH §6; DATA §2; CHECK 5.2 |
| N4 `[J4]` | F-AX3, the no-trade result of record and the treatment of unpriced sessions were listed for acceptance in the addendum only | Each is a numbered pending decision, H-11 to H-13, marked not approved, with its own provisional assumption and question | Refine · Review | DEC; SPEC §2.5, §6; VAL §1; CHECK 4.9, 5.4; REPORT §1 |

Unchanged by revision 3: every paper and notebook rule, direction, stop, target and sizing, every fill reference and timestamp condition, the stop-exit scenarios (D2), the gap classes and every result of record in SPEC §2.5, the promotion bar (D4), the cost parameters and grid, the margin scenarios, every vendor and licence finding, the statistical methods of VAL §8.1 to §8.4, the windows, the gate order and the Phase S prerequisites, and decisions H-01 to H-10.

## O. Revision 4 — narrow corrections after the fifth review

The fifth review accepted J1, J2 and J4. It raised three substantive points and one of wording. Each tag matches `FINAL_CORRECTION_ADDENDUM_R4.md`.

| # | Revision 3 | Revision 4 | Type · Origin | Where |
|---|---|---|---|---|
| O1 `[K1]` | An evaluation with unpriced sessions could be classed `conclusion_unaffected` if two "extreme-case imputations" left the sign and the H-08 comparison unchanged. The same text said the imputations were not bounds | Any session still unpriced after the recovery attempt makes the evaluation `incomplete`, for every metric. The two figures are renamed observed-range scenarios (`OR-low`, `OR-high`), shown as description only. `conclusion_unaffected` is withdrawn. No bound is proposed | Error · Review | VAL §2, §3, §8.5, §10; DEC H-13 |
| O2 `[K2]` | `EQ` was called the only level that models an actual market-order fill | `EQ` and `CM-quote` are a quote-based fill model whose output is a simulated execution estimate. "Observed fill" and "actual execution" are reserved for broker execution records. The model's assumptions on quote freshness, displayed size, partial fills, impact and routing are listed, with what quote data can and cannot establish | Refine · Review | SPEC §2.1, §2.2, §4.6, §5.3; VAL §3, §10; ARCH §6; DATA §2; DEC H-04; REPORT issue 2 |
| O3 `[K3]` | A missing bar while a position was open was left to gate R2 | R2 requires gaps to be explained, not absent, so it does not keep them out. New SPEC §2.6 defines the handling by gap class for Strategy A, Strategy B and the scheduled exit. A data gap is never read as "no stop or target reached"; the session has no recorded return. New pending decision H-14 | Error · Review | SPEC §2.5, §2.6, §6; VAL §1, §2, §3, §5, §8.5; ARCH §6; DATA §2; DEC H-14; CHECK 4.9, 5.2 |
| O4 `[K4]` | Every bar-only result carried "entry and exit prices are bar-open proxies, not fills" | "Prices are bar-based modelled prices, not observed broker executions; `E1` and `E2` entries are next-bar-open proxies." SPEC §5.2 lists the four kinds of bar-based price | Refine · Review | VAL §5; SPEC §5.2 |

Unchanged by revision 4: every paper and notebook rule, direction, stop, target and sizing, every fill reference and timestamp condition (D1), the stop-exit scenarios (D2), the gap classes and every result of record in SPEC §2.5 (D3), the promotion bar (D4), the proxy definition of the bar levels (J1), the sensitivity order lifetimes (J2), decisions H-11 and H-12 (J4), the cost parameters and grid, the margin scenarios, every vendor and licence finding, the statistical methods of VAL §8.1 to §8.4, the windows, the gate order and the Phase S prerequisites, and decisions H-01 to H-10.

## P. Revision 5 — two specification gaps closed after the sixth review

The sixth review accepted K1 to K4 in principle. It asked for two gaps to be closed before the Phase S specifications are frozen. Each tag matches `FINAL_CORRECTION_ADDENDUM_R5.md`.

| # | Revision 4 | Revision 5 | Type · Origin | Where |
|---|---|---|---|---|
| P1 `[P1]` | Strategy B's previous-session close had no rule for a missing or invalid last bar. Noted as open in SPEC §2.6 and §6 item 14 | New SPEC §4.8 (FILL-IN F-B9): the bar is fixed by the exchange calendar, early closes included; seven cases tested in order, each with one outcome; no older close, forward-filled value, post-close bar or adjusted series is ever used; a two-source table; one missing-data rule for paper, code and executable files. New ledger field `pc_status`. New pending decision H-16 | Gap · Review | SPEC §4.1, §4.4, §4.8, §6; VAL §1, §2, §3, §5, §8.5; ARCH §6; DATA §2; DEC H-16; CHECK 4.10, 5.3 |
| P2 `[P2]` | F-A1 and F-B1 recorded a zero-return no-trade day when an opening bar was missing, whatever the cause. Noted as a weakness in SPEC §2.6 and raised inside H-14 | New SPEC §2.7 (F-AX5, F-BX2): the trading rule is unchanged; the record depends on the cause. Verified halt or verified no-trade minute: zero, flagged. Data gap: no return recorded after a recovery attempt, which makes the evaluation incomplete under VAL §8.5. New pending decision H-15; the question is moved out of H-14 | Error · Review | SPEC §1.1, §2.5, §2.6, §2.7, §4.4, §6; VAL §1, §2, §3, §5, §8.1, §8.5; ARCH §6; DATA §2; DEC H-14, H-15; CHECK 4.10, 5.3 |

Unchanged by revision 5: the trading rules F-A1 and F-B1 themselves, every other paper and notebook rule, direction, stop, target and sizing, the band formulas, every fill reference and timestamp condition (D1), the stop-exit scenarios (D2), the gap classes and every result of record in SPEC §2.5 (D3), the promotion bar (D4), the proxy definition of the bar levels (J1), the sensitivity order lifetimes (J2), decisions H-01 to H-13 (H-07 gained one note), the three classes and the incompleteness rule of VAL §8.5 (K1), the quote-based wording (K2), the treatment of a missing bar while a position is open (K3), the general disclaimer (K4), the cost model, the margin scenarios, every vendor and licence finding, the windows, the gate order and the Phase S prerequisites.

---

## Q. Revision 6 — the Strategy B window rules, the warm-up and one correction, after the seventh review

The seventh review accepted the direction of P1 and P2 provisionally. It asked for item 16 of SPEC §6 to be resolved, for each `B2` volatility calculation to be examined separately, for the minimum history to be calculated, and for case 5 of SPEC §4.8 to be reviewed. The paper pages and both public code listings were read again for this pass. Each tag matches `FINAL_CORRECTION_ADDENDUM_R6.md`. The tags are unrelated to fixture `A-Q1`.

| # | Revision 5 | Revision 6 | Type · Origin | Where |
|---|---|---|---|---|
| Q1 `[Q1]` | `W-substitute` was "the 14 most recent sessions that contain the minute". A session with a data gap at that minute does not contain it, so the gap was passed over and an older session used with no record. `W-strict` did not separate a market fact from a data gap either | SPEC §4.5 rewritten (FILL-IN F-B2). Each observation has one status from the calendar, the bars and the gap classes. `W-substitute` passes over verified market facts only. An unknown observation stops the scan; the window is unresolved and the session has no recorded return. `W-strict`: a verified absence gives a flat decision, a data gap an unresolved window. Recovery first. New ledger field `band_window_status` | Error · Review | SPEC §2.7, §4.1, §4.4, §4.5, §6; VAL §1, §2, §3, §5, §8.1, §8.5; ARCH §5.2, §6; DEC H-07; CHECK 1.2 |
| Q2 `[Q2]` | One line said the daily return was last regular close over previous last regular close. F-B5 gave "no trade" for any undefined volatility. The three `B2` calculations had no missing-data rule | New SPEC §4.9 (F-B10). Three calculations kept apart, with the returns and closes each needs. The daily close is the §4.8 close. The same `window_rule` governs it. Undefined by rule: F-B5, no trade. Unknown because of a data gap: no recorded return if a position would be opened; neither F-B5 nor the 4× branch is applied. New fields `vol_window_status`, `vol_window_source_dates` | Gap · Review | SPEC §4.3, §4.4, §4.6, §4.9; VAL §2, §3, §5, §8.5; ARCH §6; DEC H-07 |
| Q3 `[Q3]` | SPEC §4.4 and §4.8 said the code uses the bar stamped 15:59 and marked its behaviour when that bar is absent as NOT VERIFIED. Code files were to apply the §4.8 cases as a fill-in | Read from the code (AGENT, 27 December 2026): the last bar kept on the previous day present in the file, with no calendar; an older row for a missing minute; 4× only on the 15th and 16th days of a file. New SPEC §4.10 (F-BX3): code files stay literal; each session carries `literal_input_status`; a literal figure that passed over an unknown observation is kept for the reconciliation table only and the session counts as unpriced | Error · Own | SPEC §2.7, §4, §4.4, §4.8, §4.10; VAL §3, §8.5; ARCH §6; DEC H-07, H-16 |
| Q4 `[Q4]` | DATA §2 gave the full-sample need as "mid-April 2007 … (14 sessions before May 2007)" | 16 sessions: Monday 9 April 2007 for a first evaluated session of 1 May 2007. 14 sessions serve the paper band only; `B2-paper` needs 15 closes; both code calculations reach `t0 − 16`. Calculation and its two unverified assumptions in DATA §2 | Error · Review | DATA §2; SPEC §4.9, §6 item 17; VAL §2; DEC H-03; CHECK 5.2 |
| Q5 `[Q5]` | SPEC §4.8 case 5 named a verified halt for the whole session and sent every other empty session to the data-gap case, including a whole session of verified no-trade minutes | Case 5 covers any verified mixture of `G-halt` and `G-notrade` over every regular minute: no trading next session, zero. One `G-data` or unclassified minute: no recorded return. The close of `t − 2` is used in neither | Error · Review | SPEC §4.8; VAL §2, §3; DEC H-16 |

**Tightened before issue.** The new sections were read cold by an independent reviewer before this revision was issued. Its findings were checked against the text and these were corrected under the same tags: a declared start of the history (`history_start`) and warm-up sessions outside the evaluated sample; a fixed test order for the window statuses; the one exception for a `B2` session in which no position is opened, stated wherever the rule is stated; the claim about the code's 4× branch limited to absent bars and days; the order of testing in SPEC §4.8 and recovery of an invalid bar; the scope of assertions 15 and 17; three fixture statements that said a change "changes nothing"; B-9 and B-11. The list is in `FINAL_CORRECTION_ADDENDUM_R6.md` §11.

Unchanged by revision 6: every Strategy A rule, the band formulas and position rules of SPEC §4.2, the sizing table of §4.3, the timing and fill rules of §4.6, the gap classes and results of record of §2.5 (D3), §2.6 (K3), the record for a missing opening bar in §2.7 (P2), cases 1 to 4, 6 and 7 of §4.8 and its two-source table (P1), the three classes and the incompleteness rule of VAL §8.5 (K1), the promotion bar (D4), the cost model, the margin scenarios, every vendor and licence finding, and decisions H-01, H-02, H-04 to H-06 and H-08 to H-15. Nothing is approved.

---

## U. Revision 7 — three technical corrections to revision 6, after the eighth review

The eighth review accepted the main result of revision 6 and challenged three points in it: the `B2` volatility window under `W-substitute`, the fate of an open position under `W-strict`, and account equity after an unpriced session. It also asked for the window arithmetic and the code's first days to be verified again from loop bounds and array indices. The SPY paper's text and both public code listings were read again for this pass, and the language documentation was read for the missing-value behaviour. Each tag matches `FINAL_CORRECTION_ADDENDUM_R7.md`.

| # | Revision 6 | Revision 7 | Type · Origin | Where |
|---|---|---|---|---|
| U1 `[U1]` | One parameter, `window_rule`, governed both Strategy B windows. Under `W-substitute` a session with no close on verified evidence was passed over, and the return between the closes on either side of it entered the sample standard deviation as one daily return | The volatility window has its own parameter, `vol_window_rule`, with one registered setting, `V-consecutive`: the 15 calendar sessions before the session, 14 returns, each between two consecutive sessions. A close absent on verified evidence: undefined by rule, no `B2` trade, zero. A data-gap close: unknown, as before. `V-span` and `V-scaled` are listed and not registered. `W-substitute` stays the default for the band window only | Error · Review | SPEC §4.3, §4.4, §4.5, §4.9, §4.10, §6; VAL §1, §2, §3, §5, §6, §8.5; ARCH §6; DEC H-07, H-16, the needed-before table; CHECK 1.2; DATA §2; REPORT §1 |
| U2 `[U2]` | Under `W-strict`, a band undefined by a market fact made the file "flat": an open position was closed. The rule was implied by one word and had no source | Stated as a fill-in of its own (F-B11), with a parameter: `strict_undefined_action`. `exit` is the stated treatment of the `W-strict` sensitivity; `hold` is the alternative and is not registered. Both are assumptions. The result of record is not affected | Gap · Review | SPEC §4.4, §4.5, §6; VAL §1, §2, §3, §5, §8.5; ARCH §6; DEC H-07; CHECK 1.2; REPORT §1 |
| U3 `[U3]` | SPEC §6 item 18 recorded that no rule defines account equity after an unpriced session, and said it blocked only some fixtures at gate S2 | New SPEC §0.3 (F-X1). `equity_status` is `unknown` from the first session with no recorded return to the end of the run. No share count, dollar result or return is formed from a carried, reset or estimated figure. A later session is a zero only if no position would be opened whatever the equity; otherwise `equity_unknown`. A fixed-reference-equity companion (`fre`) is listed and not registered. New decision H-17, needed at S0 | Gap · Own, then review | SPEC §0, §0.3, §2.3, §2.6, §4.3, §4.5, §4.9, §4.10, §6; VAL §1, §2, §3, §7, §8.1, §8.4, §8.5; ARCH §6; DEC H-13, H-17, the rank table, the needed-before table, the settled list; CHECK 1.5, 1.7, Stage 3; DATA §2; REPORT §1 |
| U4 `[U4]` | The counts for the three volatility calculations and the code's first days were stated in words | Verified again from the code lines and set out as an index table for the first 17 days of a file. No count changed. The missing-value behaviour was read in the MATLAB and pandas documentation, with the release of each page. The conditions on the 9 April 2007 start are listed | Clarification · Review | SPEC §4.5, §4.10, §6 item 21; DATA §2; VAL §2; REPORT Issue 5 |

Unchanged by revision 7: every Strategy A trading rule, the band formulas and position rules of SPEC §4.2, the sizing formulas of §4.3, the timing and fill rules of §4.6, the gap classes of §2.5, §2.6 and §2.7, every case of §4.8, the band-window statuses and the two settings of `window_rule` in §4.5, the three volatility calculations and their counts in §4.9, the code-file rule of §4.10, the classes of VAL §8.5, the cost model, the margin scenarios, every vendor and licence finding, the warm-up dates, and decisions H-01 to H-06, H-08 to H-12, H-14 and H-15. Nothing is approved.

An independent read of the revised text, made before issue, found further points. Those that held are corrected in the same files under the same tags; `FINAL_CORRECTION_ADDENDUM_R7.md` §10 lists them.

---

## Y. Revision 8 — code-file equity and one statistical statement, after the ninth review

The ninth review accepted the direction of revision 7 and raised two points. Both listings were read again, directly, for the equity arithmetic and the skip tests. The variance statement of U1 was derived again for simple returns. Each tag matches `FINAL_CORRECTION_ADDENDUM_R8.md`.

| # | Revision 7 | Revision 8 | Type · Origin | Where |
|---|---|---|---|---|
| Y1 `[Y1]` | The code-file part of SPEC §0.3 and rule 7 of §4.10 treated one case: a session after one with unresolved inputs. They said a skipped day "is never written" without saying what the next day then reads in the middle of a file, and said that with finite prices only the days before the first trade are skipped. The two skip tests were named in one table row and not set against each other | Three cases are kept apart: a processed day (row written, the next day reads it), a skipped day (row keeps the starting capital and a missing return, the next day is sized from the starting capital), and a session absent from the file (no row; the next day reads the previous present row and its return and windows pass over the absence). The Python and MATLAB skip tests are stated as different, with the cases in which they disagree. Literal figures are unchanged in every case; outside the reconciliation table each case has a stated treatment (F-B12), which needs its own confirmation under H-17. The claim about finite prices is corrected, and a complete file is defined | Error · Review | SPEC §0.3, §4.4, §4.10, §6 item 18; VAL §2, §3, §8.5; ARCH §6; DEC H-17; REPORT §1; README `[Z7]` |
| Y2 `[Y2]` | SPEC §4.9 said a two-session return has twice the variance, that the expected sample variance is 15/14 of the one-session variance, and that `σd` is about 3.5% too high on average and leverage about 3.4% too low | For simple returns the variance is `2v(1 + m)² + v²` under independence and equal first two moments; twice is its first-order value. The expected sample variance is given exactly, with 15/14 as its first-order ratio. The statements about the expected `σd` and the expected leverage are withdrawn: they were the square root of a ratio of expected variances and its reciprocal, not expected changes | Error · Review | SPEC §4.9 |

Unchanged by revision 8: the recommendation `V-consecutive`, every rule for paper and `-exec` files, the rule of SPEC §0.3 itself, the index table and language table of §4.10, rules 1 to 6 of §4.10, every fixture before B-58 except one clause of B-55, every decision's status, and the gates. Nothing is approved.

An independent read of the revised text, made before issue, found further points. Those that held are corrected in the same files under the same tags; `FINAL_CORRECTION_ADDENDUM_R8.md` §8.1 lists them.

---

## Z. Revision 9 — corrections after an audit of the whole package

Revision 9 was not a response to one review point. The whole active package was read again against the two papers, both ORB notebooks and both Strategy B listings, and the files were checked against each other. No finding prevents a parameterised synthetic prototype. The corrections that could be made without a decision are below, by tag. The findings that need a decision are in `FINAL_USER_DECISIONS.md` (H-18, the F-B12 confirmation, and rows added to other decisions) and in the decision sheet of `FINAL_CORRECTION_ADDENDUM_R9.md` §7.

| # | Revision 8 | Revision 9 | Type · Origin | Where |
|---|---|---|---|---|
| Z1 `[Z1]` | The F-B12 confirmation was named in one row of DEC H-17 only. Every other file said "pending H-17", so a yes to question (a) or (b) read as approving it. VAL §1 listed the fixtures that wait on H-17 as A-44 to A-50 and B-52 to B-56 | F-B12 is a separate confirmation with its own question in DEC, its own items in CHECK (1.8, 1.9) and its own sentence wherever a file says "pending H-17" for it. VAL §1 states what waits on it: the second output of B-63, one clause of B-55, the other-output clause of assertion 21 and two sentences of VAL §8.5, and nothing else. S2 and S5 can pass without them. B-58 to B-62 and the first output of B-63 do not wait on H-17 or F-B12. The H-17 fixture list is completed with B-57 and one clause of B-33 | Gap · Review and own | SPEC §0.3, §4.4, §4.10 rule 7, §6 item 18; VAL §1, §2 (B-55), §3 assertion 21, §8.5; DEC H-17, the rank table, the needed-before table; CHECK 1.7, 1.8, 1.9, 3.3, 3.6, Stage 3; REPORT §1 |
| Z2 `[Z2]` | Strategy A. `P_fill` was used and not defined. The risk-at-stop field left out the entry costs. The `-exec` stop test and the first bar of the target scan were not written. A short-sale restriction had no condition on when it could be known. A zero share count with known equity had no stated result. A halt known at the decision had a row only where the fill-reference bar was missing. No rule covered a bar missing after the entry in a paper file. The notebooks' level arithmetic and equity carriage were not recorded | Each is written down. `P_fill` is the fill reference before costs. The risk field matches the cost model. The restriction counts only if known at the decision. A share count of zero or less sends no order (`no_order_zero_size`). A known halt sends no order whether or not the fill-reference bar exists. Paper files get a provisional by-cause rule (F-AX6), pending the new decision H-18. The notebooks' doubles, their text-against-code difference and their equity loop are recorded. The paper's sentence on capped losses is recorded beside F-A5 and F-A7 as a source limitation; those fill-ins are kept | Gap · Own | SPEC §0.3, §1.1, §1.3, §2.3, §2.5, §2.6, §6 items 22 and 23; VAL A-3, A-8, A-11, A-17, A-42, A-44, A-51 to A-53; ARCH §6; DEC H-18, the settled list |
| Z3 `[Z3]` | Strategy B. `B1-code` was one ID for two listings that differ. SPEC §4.8 said a missing dividend amount left a code file's close undefined, against rule 1 of §4.10. A price exactly on a band with a position held was not recorded by file. The listings' position, lag, order-count and commission lines were not in the register. B paper files had no rule for a bar missing inside the session. The Python page's printed results were not recorded. Nothing said the listings are not shown to be the paper's code | `B1-code` is two files, one for each listing, with nothing chosen between them. A code file keeps the listings' zero for a missing dividend amount and the session is `unresolved`. The effect of equality is stated for each file. The listings' lines are quoted, with what follows from them and two further differences between the listings. Paper files get the provisional by-cause rule (F-BX4), pending H-18. The Python page's figures are recorded as a reference, not a pass mark. The source limitation is stated | Gap and Conflict · Own | SPEC §0.2, §4, §4.1, §4.2, §4.3, §4.4, §4.7, §4.8, §4.10, §6 items 22 and 23; VAL B-6, B-7, B-10, B-30, B-64; DEC H-18, the settled list |
| Z4 `[Z4]` | Statistics. No file defined the annualised return, volatility or Sharpe ratio it reports. The test for the prospective window and the cell of record were not named anywhere. `cap_d` was described as a cap on leverage, and it limits only the planned notional. The causality assertions named prices and volume only. Whether a synthetic run is a trial was not said. The grid was not enumerable. A structural cause of an incomplete `E1` cell was not recorded | The estimators are defined as declared conventions. The H-08 record must name the test, the family and the cell of record before R7. The notional at each fill over equity is recorded. The assertions and the perturbation test cover inputs that are not prices. A synthetic run is not a trial. The cells to be run are listed before R4. A market-wide halt after the decision is recorded as a cause no data source repairs, with its dates NOT VERIFIED | Gap · Own | SPEC §1.3, §3, §4.6, §6 items 8, 24 and 25; VAL §3, §5, §8.1, §8.2, §8.4, §8.5, §9, §10; ARCH §6, §7; DEC H-08, H-13, the settled list; CHECK 5.5 |
| Z5 `[Z5]` | Gates and decisions. VAL §1 said H-11 to H-14 were each a declared parameter with a fixture output under each setting; that held for H-11 only. H-13 was placed before R4 although paper files have needed it since revision 5. CHECK left H-05 and the short-sale rule out of what R4 waits on, had no item for the calendar or the dividend record, and put R5 and R6 behind the H-08 numbers. Seven decisions had no row saying what they block. `hold` had fixture outputs while described as not registered | H-12 gets a named parameter (`notrade_record`) for the three results A-31 already states. H-13 and H-14 are described as specified at their default only. H-13 is needed before R3. CHECK is aligned. Every decision from H-04 on has a row saying what it blocks. `hold` is implemented for its two fixtures and used in no market-data run unless registered. A proposal to divide gate S0 is recorded as a proposal, not in force | Conflict · Own | SPEC §2.5, §4.5, §6; VAL §1; DEC, the needed-before table and H-04 to H-17; CHECK 3.4, 3.5, 4.9, 4.10, 5.2, 5.4, 5.6, items 2.9 and 2.10; REPORT §1 |
| Z6 `[Z6]` | Ledger and manifest. The manifest's field list had no delay parts although SPEC declares them there, and the runner refuses unknown fields. The refusal list omitted the delay boundary. Where `window_rule` and `lifetime_rule` are written was not said. `fill_class` and `stop_exit_ref` lacked values for prices that SPEC §5.2 and §2.5 name. The trial ledger had two different field lists | The manifest lists the delay parts and `λ_stop`; rule-changing settings are in the specification file. The refusal is listed. The two enumerations are completed. ARCH §7 holds the one list of trial-ledger fields and VAL §8.4 refers to it | Conflict · Own | SPEC §2.5, §4.5; VAL §8.4; ARCH §5.2, §5.3, §6, §7 |
| Z7 `[Z7]` | Traceability. The ORB paper's data source was called unknown; it names Interactive Brokers and omits only the bar size. Differences between the paper's text and its Table 2 were not recorded. Several figures were labelled as published or as the paper's own when they are derived. CHECK had no revision 8 note and asked for "the eight `FINAL_` files". Nine provisional assumptions lacked the words "Not approved" | Each is corrected or labelled. No rule changes | Refine · Own | SPEC §0, §1.4, §1.5, §2.2, §2.4, §3, §4.4, §4.6, §4.7; VAL A-10, §8.3, §8.5; ARCH header; DEC PA-1 to PA-10; CHECK header, 0.1; REPORT issues 4 and 5; README |

Unchanged by revision 9: every rule an earlier review accepted; the recommendation `V-consecutive`; the rule of SPEC §0.3; the three-case equity text and rules 1 to 7 of §4.10 apart from the two input-list additions in rule 2 under Z3 and the F-B12 sentence in rule 7 under Z1; every fixture output before A-51 and B-64 except the clauses named above; the gate table of VAL §1; every decision's status. Nothing is approved.

## AA. Revision 10 — two approvals recorded, and the gate structure they put into force

Revision 10 is not a correction. On 28 December 2026 you answered the two questions of `FINAL_CORRECTION_ADDENDUM_R9.md` §7.0. The files that described gate S0, or said that nothing was approved or started, were brought into line with those answers. Each tag matches `FINAL_CORRECTION_ADDENDUM_R10.md`.

| # | Revision 9 | Revision 10 | Type · Origin | Where |
|---|---|---|---|---|
| AA1 `[AA1]` | No approval of any kind was on record. DEC said nothing in it was approved. CHECK said nothing on its list had been started and that Stage 3 was not authorised | G-1 and G-2 are recorded word for word, with the four conditions you attached. G-1 authorises synthetic-only project development. No H-numbered decision is answered and the F-B12 confirmation is not given. A dated record and the configuration register are written in `07_synthetic_prototype/`. You reviewed the register the same day, and gate S0 is passed. When revision 10 was issued no project code had been written | Decision · You | DEC head and "Approvals on record"; VAL §1 (S0 row, status bullet); CHECK head, items 1.10 to 1.12, 3.4, 3.5; REPORT §1 |
| AA2 `[AA2]` | S0 was "Specification decisions recorded" and held S1 to S5 behind H-06, H-07, H-17 and the H-08 structure. The division of S0 was a proposal and not in force | S0 is "Prototype configuration recorded": G-1, G-2 and the configuration register, reviewed by you. New gates F0 ("Decisions recorded") and F1 ("Research specification frozen") stand before R3; the `-exec` files are frozen in a second step before R4. The answers S0 used to need are needed at F0, with H-13, H-15, H-16, H-18 and the F-B12 confirmation. Six controls on Phase S are written into VAL §1. S1 to S6 and R0 to R11 are otherwise as they were | Decision · You | VAL §1; DEC rank 17, the needed-before table, H-06, H-07, H-08, H-17; CHECK Stage 1, items 1.5, 3.1, 3.12, 5.3, 5.4; SPEC §6; REPORT §1 |

Unchanged by revision 10: every trading rule; every fixture row and assertion; the status, question and recommended default of H-01 to H-18; the F-B12 confirmation, which is still not given; gates S1 to S6 and R0 to R11 apart from the two "Requires" clauses on R3 and R4; `FINAL_ARCHITECTURE_AND_THREAT_MODEL.md` and `FINAL_DATA_AND_LICENCE_DECISION.md`, which were not edited. G-1 and G-2 are the approvals of `FINAL_CORRECTION_ADDENDUM_R9.md` §7.0; they are not the High package's gates "G-1 to G11" of row F5.

## AB. Revision 10.1 — three corrections after the prototype was built

Revision 10.1 answers a review of the synthetic prototype. It corrects the text where building the prototype showed a conflict or a gap. It settles none of the open points. Each tag matches `FINAL_CORRECTION_ADDENDUM_R10_1.md`.

| # | Revision 10 | Revision 10.1 | Type · Origin | Where |
|---|---|---|---|---|
| AB1 `[AB1]` | SPEC §2.6 priced a scheduled exit in the entry's own bar when nothing traded afterwards, and VAL §3, assertion 7, forbade it. Neither text named the other. Two further cases under an extended order lifetime broke the same assertion, and one of them, a signal exit in a Strategy B paper file, had not been noticed. Five more conflicts found while building were recorded in folder 07 only. Three more were found during this review: a halt that begins inside the last minute, the end of a halt used before its notice, and an adverse scenario that can be the entry's own print | The conflict is written into both passages. Assertion 7 lets through three cases, 7a to 7c, each under exact conditions, provisionally and without approval. A test of those cases and of the cases next to them is added. DEC lists the ten open points, with the built reading, the alternative and the gate | Correct · Review and own | VAL §1, §3; SPEC §2.3, §2.5, §2.6; DEC "Points found while the prototype was built" and the needed-before table; CHECK 1.13 |
| AB2 `[AB2]` | `M-paper` stood in the table of margin scenarios of the `-exec` files, and the configuration register called it a defined alternative | It is a source figure, fixed in the paper files that have a cap. It is not an alternative within H-05 | Correct · Review | SPEC §3; DEC H-05 |
| AB3 `[AB3]` | Five figures were required in reports and had no formula. "Suspect prints" had no rule that says what one is | VAL §8.1 names the five figures, and the choices that the breakdowns of §7 leave open, and says that each is defined there before the first run that reports it. VAL §5 says the same of suspect prints. None is defined yet | Gap · Review and own | VAL §5, §8.1 |

Unchanged by revision 10.1: every trading rule; every fixture row of VAL §2; assertions 1 to 6 and 8 to 21; the status, question and recommended default of H-01 to H-18; the F-B12 confirmation, which is still not given; the gate tables. `FINAL_ARCHITECTURE_AND_THREAT_MODEL.md` and `FINAL_DATA_AND_LICENCE_DECISION.md` were not edited.

## AC. Revision 10.1.1 — two corrections after the published revision 10.1 was reviewed

Revision 10.1.1 settles none of the open points. Each tag matches `FINAL_CORRECTION_ADDENDUM_R10_1_1.md`.

| # | Revision 10.1 | Revision 10.1.1 | Type · Origin | Where |
|---|---|---|---|---|
| AC1 `[AC1]` | VAL §3 said that in cases 7b and 7c the exit's price is observed after the entry's. A one-minute bar does not say how many trades it held, so its open and its close can be one print. SPEC §4.6 said that no B trade enters and exits on one print, which cases 7a and 7b of an `-exec` file do not bear out. The condition of Strategy A on the stop and the target stood in full under 7a only, and SPEC and DEC did not name it | VAL, SPEC and DEC say what a bar cannot show, and that no case is evidence of two prints. SPEC §4.6 names the two cases. The condition stands in full under 7b as well, and SPEC and DEC name it. The list of tests names the cases next to it. Cases 7a to 7c stay provisional and not approved | Correct · Review | VAL §3; SPEC §2.5, §2.6, §4.6; DEC "Points found while the prototype was built" |
| AC2 `[AC2]` | The addendum of revision 10.1, section 5, said that the revision had not been pushed. It was pushed the same day | A dated note in that section gives the commit. The file as first published is in the snapshot | Correct · Review | `FINAL_CORRECTION_ADDENDUM_R10_1.md` §5 |

Unchanged by revision 10.1.1: every trading rule; every fixture row of VAL §2; the wording of assertions 1 to 21; the built reading, the alternatives and the gate of all ten open points; the status, question and recommended default of H-01 to H-18; the F-B12 confirmation, which is still not given; the gate tables. `FINAL_PREIMPLEMENTATION_CHECKLIST.md`, `FINAL_ARCHITECTURE_AND_THREAT_MODEL.md` and `FINAL_DATA_AND_LICENCE_DECISION.md` were not edited.

## AD. Revision 10.1.3 — the corrections of the audit of specification version 0.6.2

The audit is in `08_independent_audit_v0.6.2/S1_AUDIT_REPORT.md`. Its section C lists 22 corrections, and you asked for them on 31 December 2026. They are made in one batch. The numbers below are those of that list. Revision 10.1.3 settles none of the open points. Each tag matches `FINAL_CORRECTION_ADDENDUM_R10_1_3.md`.

| # | Revision 10.1.1 | Revision 10.1.3 | Type · Origin | Where |
|---|---|---|---|---|
| AD1 `[AD1]` (1 to 9) | The register said that the SPY paper does not cover a price above the band and below VWAP. It gave no unit for the paper's trade counts. It had the March 2020 halt times as not verified. It did not use the ORB paper's figures on losses beyond the stop, called every figure in the SPY paper's answers another sample, and did not say that the free second source misses the first window. It called 0.13 gross, and did not say that the 2025 notebook's risk-free rate is 0 | Each statement is replaced by the evidence, with its page or source and its limit. Figure 5(b) of the SPY paper shows the case, with no new order. A third reading is named, unregistered and not built. The 12 March 2020 halt leaves the `E1` order of Strategy A without a price, unless that day's first candle was flat | Error and Gap · Own (audit) | SPEC §1.1, §1.3, §4.2, §4.4, §4.7, §6; VAL §8.1, §8.3, §8.5; DEC H-02, H-03, H-06, H-13, H-15, "Not decisions"; DATA §2, §3.2; CHECK 2.10; folder 07 |
| AD2 `[AD2]` (10 to 18) | As-traded prices, the fill price of the Strategy B paper files and both short-sale rules carried no label as this project's own choices. The half-hour stop was stated as a fact. The 2025 notebook's published results, the notebooks' samples and the 2026 notebook's second mode were missing | F-A12, F-AX7, F-B13, F-B14 and F-BX5 label the choices. The stop is called the best-supported reading, with its evidence. The missing facts are in. A new question, `SSR`, is put to you | Gap and Refine · Own (audit) | SPEC §0, §1.1 to §1.5, §2.3, §4.1, §4.4, §4.6, §6; VAL §1, §4; DEC; CHECK 1.13, 4.7; folder 07 |
| AD3 `[AD3]` (19 to 21) | H-11 and H-12 were asked after three files that carry them had been frozen and run. The reporting list held up F1 and R4 for reports that VAL did not ask for there. The list of artefacts of R2 left out the calendar, the splits and the dividends, and the treatment of a gap never explained could be read in two ways | H-11 and H-12 are asked at F0 for `B0-paper`, `B1-paper` and `B2-paper`. VAL says when a definition and when a report is needed. The R2 list is complete. The gap is a question to you, `R2-GAP` | Conflict and Gap · Own (audit) | VAL §1; SPEC §2.5, §6; DEC, "When each decision is needed", H-11, H-12 and the points after H-18; CHECK 1.5, 1.14, 4.9, 5.2; folder 07 |
| AD4 (22) | The engine took a list of entry levels that it does not implement, and would have run the level `EQ` with the prices of `E1` | The engine stops, as the second program did. No file had such a list | Error · Own (audit) | Folder 07 only |

Unchanged by revision 10.1.3: every trading rule; every fixture row of VAL §2; the wording of assertions 1 to 21; the built reading and the other reading of all ten open points; the status, question and recommended default of H-01 to H-18; the F-B12 confirmation, which is still not given; every gate row of VAL §1 except F0, F1 and R2. `FINAL_ARCHITECTURE_AND_THREAT_MODEL.md` was not edited.
