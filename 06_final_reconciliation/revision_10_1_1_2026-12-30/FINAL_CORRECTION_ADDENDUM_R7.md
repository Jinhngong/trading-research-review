# FINAL_CORRECTION_ADDENDUM_R7.md

**Revision 7 of the final reconciliation package.** Prepared 27 December 2026.

**Later revision.** `FINAL_CORRECTION_ADDENDUM_R8.md` (revision 8, the same day) corrects two things in this file. The statement in §1 and §5.1 that a code file skips only the days before its first trade was too strong, and the code-file equity rule now separates processed, skipped and absent sessions. The figures in §2.2, §3.1, §3.2 and §10 for the expected change in `σd` and in leverage (3.5% and 3.4%) are withdrawn; the variance statement is first-order for simple returns. Where the two files differ, revision 8 governs.

This pass is a technical challenge to revision 6. It examined three rules that revision 6 wrote or left open: the `B2` volatility window under `W-substitute`, an open position under `W-strict`, and account equity after an unpriced session. It also verified again, from loop bounds and array indices, the counts and first days that revision 6 stated in words. It was a documentation and specification audit only: no engine code, no fixture files, no fixture runs, no tests, no backtests, no market data, no vendor contact, no purchase. Nothing in the package claims that a fixture, a test or an engine exists or has been run.

How to read this file:
- The four corrections have tags `U1` to `U4`. The same tag marks every changed passage inside the final files. The letters R, S and T were passed over because R and S already name the gates.
- A quoted block is revised text, word for word as it now stands in the named file. The blocks were cut from the files by script.
- This file adds to the six earlier addenda. Where they differ, this one governs.
- Revision 6 is kept in `revision_6_2026-12-27/`. Earlier copies are in `revision_5_2026-12-27/` back to `revision_1_2026-12-27/`, and `as_issued_2026-12-26/`.
- File short names: SPEC, VAL, CHECK, DEC, ARCH, DATA, REPORT, as in `FINAL_CHANGELOG.md`.

---

## 1. Verdict on revision 6

**Is the package ready for specification freeze? No.** Seventeen decisions are open and none is answered.

Revision 6's main result stands. Three of its statements did not.

| | |
|---|---|
| Stands | The band-window rule of SPEC §4.5: observation statuses, `W-substitute` limited to verified market facts, an unknown observation never passed over. The three volatility calculations and their counts. The code-file rule of §4.10. The warm-up arithmetic and the 9 April 2007 date. Case 5 of the previous-close rule |
| Wrong, corrected (U1) | Revision 6 let `W-substitute` govern the `B2` volatility window. A session with no close on verified evidence was passed over, and the return across it entered the standard deviation as one daily return. That return covers two sessions. The result is not the paper's daily volatility and is not a defensible estimate of it. The review's concern was right |
| Unstated, now explicit (U2) | Revision 6 said a `W-strict` file is "flat" at a decision whose band is undefined by a market fact. That closed any open position: a forced-exit rule, with no source, hidden in one word. It applies at five decisions on each of the 14 sessions after every early close. It is now a stated fill-in with a parameter and an alternative |
| Understated, corrected (U3) | Revision 6 recorded that no rule defines account equity after an unpriced session, and said this blocked only some fixtures at gate S2. It blocks S0, and through it S1 to S5: `A` is in every specification file and in every share count. The rule is now written, with its own decision, H-17 |
| Verified again, unchanged (U4) | Every count: the 14-session band lookback; 14 returns from 15 closes for `B2-paper`; 15 from 16 for MATLAB; 14 ending at `t − 2` from 15 for Python; the code's 4× sizing on the 15th and 16th days of a file and nowhere else; the 9 April 2007 start. Recomputed from the code lines, set out as an index table in §6 |
| Found in this pass | Both public listings set the equity column to the starting capital on every row. A day their loop skips is never written, so the day after it is sized from the starting capital. With complete data that happens only before the first trade, where it is harmless. The paper states that its tests ran in MATLAB R2023a; neither public page states a release |
| Not resolved | H-07 now has three parts and H-17 is new. None is answered, and I have not answered them. Gate S0 needs H-06, H-07, H-17 and the H-08 structure |

**What the equity rule costs.** It is the strictest rule in the package, and you should see the price before deciding H-17.
- Under the recommended default, one unrecovered data gap leaves the compounding file with no recorded return from that session to the end of the run, apart from days on which the file would not have traded.
- The window rules of revision 6 already made one gap cost 14 or 15 sessions. This rule makes it cost the rest of the run.
- On a history held from one vendor, with no second source on the same dates, no gap can be recovered. That describes 2007 to 2015 under the current data plan. A full-sample Strategy B evaluation there produces a complete compounded series only if that vendor's file has no unresolved gap in any bar the rules read.
- The alternatives that avoid this each put an invented figure into every later share count: carrying the last known equity treats the unknown return as zero; restarting from the starting capital is a different simulation. I do not recommend either. Both are listed under H-17 so the choice is visible.
- A fixed-reference-equity companion analysis would give a return series that survives a gap. It is not the papers' strategy and is never reported as such. Whether it is registered is the second question of H-17.

---

## 2. Evidence

### 2.1 What was read in this pass

| # | Source | Type | Document date | Read | Status |
|---|---|---|---|---|---|
| 1 | SPY paper, SSRN 4824172, <https://papers.ssrn.com/sol3/papers.cfm?abstract_id=4824172>. The PDF held in folder 01 | Paper | Version 22 September 2025 | 27 December 2026. Extracted text of pp.6, 10 and 15, read by me. The rendered pages were viewed in earlier passes and could not be rendered again in this one | DIRECT |
| 2 | Python listing printed in the authors' article, <https://concretumgroup.com/python-backtesting-beat-the-market-an-effective-intraday-momentum-strategy-for-the-sp500-etf-spy/> | Public code | Published 23 May 2024, modified 29 October 2024, as recorded in the High pass | 27 December 2026, by a research helper, for the loop bounds, the array indices, the missing-value guards and the equity arithmetic. The lines are quoted in SPEC §4.10 | AGENT. Static reading; nothing was run |
| 3 | MATLAB listing printed in the authors' article, <https://concretumgroup.com/backtesting-riding-intraday-trends-in-us-markets-using-matlab/> | Public code | Published 13 May 2024, modified 1 June 2024, as recorded in the High pass | 27 December 2026, the same way | AGENT. Static reading; nothing was run |
| 4 | MathWorks documentation: `std`, `min`, `movmean` reference pages, <https://www.mathworks.com/help/matlab/ref/std.html>, <https://www.mathworks.com/help/matlab/ref/min.html>, <https://www.mathworks.com/help/matlab/ref/movmean.html>, and the archived R2023a and R2024a copies | Vendor documentation | Release R2023a, R2024a and the current release (R2026b), as each page states | 27 December 2026, by a research helper. The current `std` page returned an error; the R2023a and R2024a copies were read | AGENT |
| 5 | pandas documentation: `Series.std`, `Series.rolling`, `Series.iloc` reference pages and the user guide on missing data, windowing and indexing, <https://pandas.pydata.org/docs/> | Vendor documentation | pandas 3.1.2 | 27 December 2026, by a research helper | AGENT |
| 6 | NASD Notice to Members 06-73, <https://www.finra.org/rules-guidance/notices/06-73> | Regulator notice | Published 29 December 2006 | Revision 6; not read again | AGENT, as in revision 6 |

### 2.2 Evidence table

| Claim | Label | Basis |
|---|---|---|
| The band uses the average move at the same time of day over the previous 14 days | DIRECT | Paper p.6 |
| The paper's sizing volatility is the sample standard deviation of `ret[t − i]`, `i` from 1 to 14, divisor 13, and the paper calls it the daily volatility of SPY. It does not define `ret` and gives no rule for a session without a close | DIRECT | Paper p.15 |
| Shares are sized from the equity at the end of the previous day; the starting equity is $100,000 | DIRECT | Paper pp.10, 15 |
| The paper's own tests ran in MATLAB R2023a | DIRECT | Paper p.6 |
| The loop bounds, guards, slices and equity lines quoted in SPEC §4.10 | AGENT | Sources 2, 3 |
| A day's return in both listings is the last close of that day over the last close of the previous day present in the file. Neither listing holds a calendar | AGENT | Sources 2, 3 |
| When a whole day is absent from the file, the listings form a return that spans it and enter it in the standard deviation unadjusted | INFERENCE | From the lines above. Nothing was run. The authors state no treatment of a missing day |
| The index table of §6: first traded day, band and volatility contents on days 15 to 17, 4× on days 15 and 16 | INFERENCE | Index arithmetic on the quoted lines, recomputed by the check script. It also rests on the language behaviour in the next rows |
| MATLAB `std` returns a missing value when its input holds one; default divisor `N − 1`. `movmean` with `'omitnan'` averages what remains | AGENT | Source 4, R2023a pages among them |
| MATLAB `min(NaN, 4)` is 4 | INFERENCE | Source 4 states that `min` omits missing values by default. The page gives no worked two-argument example |
| pandas `std(skipna=False)` returns a missing value when the series holds one; default `ddof` 1; `min_periods` counts non-missing values; `.iloc` slices leave out the end | AGENT | Source 5, pandas 3.1.2 |
| The same pandas behaviour in the version the authors ran | NOT VERIFIED | The public page names no pandas or Python version. No older documentation was read |
| Which MATLAB release the public listing was run on | NOT VERIFIED | The public page names none. The paper names R2023a for its own tests |
| A return over two sessions has twice the variance of a one-session return; the 15/14 ratio and the 3.5% and 3.4% figures | INFERENCE | Arithmetic under the assumption of independent one-session returns with equal variance. No data was used |
| Both listings size the day after a skipped day from the starting capital | INFERENCE | From the equity lines quoted in SPEC §0.3 and §4.10. Nothing was run |
| How often SPY has a session with no close on verified evidence | NOT VERIFIED | No data and no exchange record has been read. I expect it to be rare; that is an expectation |
| How each Strategy A notebook carries equity from day to day | NOT VERIFIED in this pass | Not read again. The notebook files have no unpriced sessions of their own |
| Every rule in SPEC §0.3, the rule of §4.9 and the no-band rule of §4.5 | FILL-IN | My design. No source states them |
| Whether 1 May 2007 is the first session the paper trades; early closes from the exchange's own record | NOT VERIFIED | As in revision 6 |
| The band window default; the volatility window rule; the open position under `W-strict` | USER DECISION | H-07, parts (a), (b), (c) |
| Account equity after an unpriced session; whether the companion analysis is registered | USER DECISION | H-17 |

---

## 3. U1 — the daily-volatility window of `B2`

### 3.1 The five questions

**1. Is the revision 6 treatment statistically defensible? No.**
- A sample standard deviation estimates the spread of one distribution. A return over two sessions is a draw from a different one: if one-session returns are independent with equal variance, its variance is twice as large.
- With one two-session return among the 14, the expected sample variance is 15/14 of the one-session variance. `σd` is then about 3.5% too high on average and the leverage about 3.4% too low where the cap does not bind.
- That average understates the problem. In a single window the error can be several times larger and of either sign, because one observation carries two sessions' movement and can be near zero or near double.
- An illustration on invented returns. It is arithmetic, not a test of anything, and uses no market data:

| Invented window | `σd` from the 14 one-session returns | Leverage `0.02 / σd` | `σd` if the close of `t − 4` is passed over | Leverage | Change in leverage |
|---|---|---|---|---|---|
| Returns alternate +1% and −1% | 1.038% | 1.927 | 0.997%. The merged return is −0.01% | 2.005 | +4.1% |
| The same, but the two merged sessions are both +1% | 1.027% | 1.947 | 1.123%. The merged return is +2.01% | 1.781 | −8.5% |

- In each row the right-hand figure is what revision 6 would have produced. Neither it nor the left-hand figure is available to a rule that does not know the missing close; the table shows only that the substitution moves the result in a direction the data decides.

**2. Does the paper support it? No.** The formula indexes the returns by day, `ret[t − i]` for `i` from 1 to 14, and the text calls the result daily volatility (p.15). Fourteen one-session returns is the only reading in which every term is what the formula names. The paper is silent on a session without a close. Silence is not support for either treatment; it is the reason the rule is a fill-in.

**3. Is it in the public code? Yes, as a side effect.** Both listings take a day's return as its last close over the last close of the previous day present in the file, and both count rows, not calendar sessions. If a whole day is absent, the return spans it and enters `std` unadjusted. The listings do this because they keep no calendar. Nothing on either page says the authors chose it. This is INFERENCE from the lines; nothing was run.

**4. Should the two windows have separate parameters? Yes.**
- The band window averages 14 observations of the same kind: each is a move inside one session, from that session's open to minute `m`. Taking an older session in place of one with no value changes which sessions are averaged. Every observation is still the same kind of quantity.
- The volatility window differences consecutive closes. Removing one close changes the horizon of a return. The substitution alters the quantity itself.
- One parameter for both hid that difference. They are now `window_rule` and `vol_window_rule`.

**5. Which rule is the most defensible?** The three approaches the review named:

| Approach | What it is | Assessment |
|---|---|---|
| A. Strict consecutive sessions | 15 consecutive calendar sessions; 14 one-session returns; no value if any close is absent | The only one in which the figure is the paper's formula. Its cost is known and stated: no `B2` trade for 15 sessions after a session with no close. **Recommended: `V-consecutive`** |
| B. Substitution with a variable-length return | Pass over the missing close; use the multi-session return unadjusted (`V-span`), or divide it by the square root of its length (`V-scaled`) | `V-span` is what revision 6 wrote and is not defensible. `V-scaled` needs an assumption the paper does not make, about variance across a session in which nothing printed, and it is no longer the paper's formula. It would be a new hypothesis |
| C. Separate settings | The band window keeps `W-substitute`; the volatility window has its own rule | This is the structure adopted. C is not an alternative to A: it is how A is applied without disturbing the band window |

I did not choose by performance. No data exists in this project, and the choice rests on what the formula names.

### 3.2 The rule, as it now reads

SPEC §4.9:

> **The rule `[U1]`.** Parameter `vol_window_rule`. It is separate from `window_rule`, and one setting is registered: `V-consecutive`. It is written in the specification file, so the spec hash in the trial ledger covers it.
>
> Revision 6 let `window_rule` govern this window as well. Under `W-substitute` it passed over a session with no close and took a return between the closes on either side of it. That return covers two sessions or more. It was then entered, unadjusted, among one-session returns in a figure the paper calls daily volatility. That treatment is withdrawn.
>
> | Setting | Rule | Window status |
> |---|---|---|
> | `V-consecutive` | The 15 calendar sessions immediately before `t`, and no others. `σd` is defined only if all 15 closes are values. The 14 returns are then `ret[t − 1]` to `ret[t − 14]`, each between the closes of two consecutive calendar sessions | Tested in this order. `insufficient_history` if fewer than 15 calendar sessions lie between `history_start` and `t − 1`. `undefined_market_fact` if any of the 15 closes is a market-fact absence. `unresolved` if any is `unknown`. `complete` otherwise |
> | `V-span` | The revision 6 default: pass over a session with no close and take the return between the neighbouring closes that are held, unadjusted | Not registered. Listed so it cannot appear later unregistered |
> | `V-scaled` | As `V-span`, with each return divided by the square root of the number of sessions it covers | Not registered. Listed for the same reason |
>
> Why `V-consecutive`:
> - The paper indexes the returns by day, `ret[t − i]` for `i` from 1 to 14, and calls the result the daily volatility of SPY (p.15). Fourteen one-session returns is the only reading in which every term is what the formula names. The paper gives no rule for a session without a close.
> - A return over `k` sessions is not a draw from the same distribution as a one-session return. If one-session returns are independent with equal variance, its variance is `k` times as large. A sample standard deviation over a mixture of the two estimates neither horizon. With one two-session return among the 14, the expected sample variance is 15/14 of the one-session variance, so `σd` is about 3.5% too high on average and the leverage about 3.4% too low where the cap does not bind (INFERENCE; arithmetic under that assumption). In any one window the error can be far larger and of either sign, because one observation carries two sessions' movement.
> - The public code does form such a return when a whole day is absent from its file. A day's return is its last close over the last close of the previous day present, and the window counts rows (§4.10; INFERENCE from the lines, nothing was run). It does so because it keeps no calendar. The authors state no treatment. Code files keep that behaviour literally, with `literal_input_status`. It is not carried into a paper or `-exec` file.
> - `V-scaled` would need the assumption that variance grows in proportion to the number of sessions, across a session in which nothing printed. The paper does not make it. The figure would also no longer be the paper's: the mean `μ` in the formula grows with `k` and not with its square root. It would be a `new_hypothesis` (§0.1).
> - The band window is a different object. Each of its 14 observations is a move inside one session, from that session's open to minute `m`. Taking an older session in place of one that has no value at `m` changes which sessions are averaged. It leaves every observation the same kind of quantity. That is why `W-substitute` stays the default there and is not used here.
>
> What follows from the rule:
> - A weekend, a holiday or an announced closure is not a missing session. A return between two consecutive calendar sessions spans those days, as every daily return does. The session calendar decides which days are sessions: the exchange's own record of the days on which it opened for regular trading (DATA §2), and not the bars. A day on which the exchange did not open, whenever that was announced, is not a session. A day on which it opened and SPY did not print is a session with no close.
> - `undefined_market_fact`: `σd` is undefined by rule. F-B5 applies: no trade in session `t`, zero return, flag `no_trade_vol_undefined`. No older close is drawn on.
> - That outcome decides session `t` whatever else the session is missing. The file sends no order in it, so an unknown previous close (§4.8), a `G-data` opening bar (§2.7) or an unresolved band (§4.5) cannot change its result. This is the principle of §2.7: a system holding complete data would not have traded either. The session is a zero and is priced. A `B0` or `B1` file, which does not read `σd`, is not covered by this and follows its own rule.
> - A close is absent on verified evidence in two cases only: no trade printed in the whole session (§4.8 case 5), or, under `pc_rule = strict`, the last bar is missing with a verified cause. Neither is expected to be common for SPY. That is an expectation and has not been checked against data (NOT VERIFIED).
> - `insufficient_history`: session `t` is a warm-up session of the `B2` file, as in §4.5. The file sends no order, and the session is outside its evaluated sample. A longer history would have given a figure, so no zero is recorded as a result.
> - If the 14 returns are all equal, `σd` is zero and the leverage term takes its cap. This is stated so that the case has one outcome.
> - The `W-strict` sensitivity of §4.5 changes the band window only. A `B2` file run under it uses the same `σd`.

The return, the reach and the warm-up, in the same section:

> - `ret[s] = DC[s] / DC[s − 1] − 1`, where `s − 1` is the calendar session before `s`. Every return in the window covers exactly one session `[U1]`. The paper writes `ret` and does not define it (p.15), so close over previous close is part of the fill-in.
> **How far one gap reaches.** One unrecovered `unknown` close at session `s` leaves `σd` unresolved for the 15 sessions after `s`: the windows of `s + 1` to `s + 15` hold that close. A close absent on verified evidence at `s` leaves `σd` undefined by rule for the same 15 sessions `[U1]`. A `B2` file does not trade in them, and each is a zero-return day, priced and listed. Session `s + 1` is already without a previous close for every B file by §4.8. Through account equity an unpriced session reaches every later session of the run (§0.3) `[U3]`.
> - A market-fact absence inside the warm-up moves the `W-substitute` scan of the band window one session further back for each one. It does not extend the volatility window: a close absent on verified evidence among the 15 sessions before `t0` leaves `σd` undefined by rule at `t0` `[U1]`. An unrecovered data gap inside the warm-up leaves the sessions whose windows reach it unpriced (§4.5).

SPEC §4.3 and the fill-in table of §4.4:

> Daily return, paper and `-exec` files: the daily close over the daily close of the previous calendar session, unadjusted `[U1]`. Every row of the table needs `A`; when `equity_status = unknown` no share count is formed (§0.3) `[U3]`. Code files: the close of the last bar present that day over the same on the previous day present in the file. Each window, the closes it needs and what happens when one is missing are in §4.9 and §4.10 `[Q2]` `[Q3]`.

> | # | Point | Rule used |
> |---|---|---|
> | F-B5 | Daily volatility undefined by rule | No trade. Volatility that is unknown because of a data gap is a different case, §4.9 `[Q2]` |
> | F-B10 | A close missing from the daily-volatility window of `B2` | By cause; its own parameter `vol_window_rule`, with one registered setting, `V-consecutive`: 14 returns, each between two consecutive calendar sessions, §4.9 `[Q2]` `[U1]` |

### 3.3 What changes and what does not

- A close missing by **data gap** is treated as in revision 6: the volatility is unknown, the session has no recorded return unless no position is opened, and recovery from the second source comes first.
- A close absent on **verified evidence** changes. Revision 6: pass over it and keep trading. Revision 7: `σd` is undefined by rule for the next 15 sessions; the `B2` file does not trade in them; each is a zero.
- That case arises in two ways only: no trade printed in SPY in a whole session, or, under the alternative `pc_rule = strict` of H-16, a last bar missing with a verified cause. Under the default `carry_verified` the second way does not arise, because the carried close is a value.
- The status `substituted` no longer exists for this window. `W-strict` no longer changes `σd`.
- The three calculations of §4.9 are unchanged, and so are the code files: they keep the listing's behaviour, a spanning return included, with `literal_input_status`.
- The rule is part (b) of H-07. It is not approved.

---

## 4. U2 — an open position at a `W-strict` decision with no band

### 4.1 The questions

| Question | Answer |
|---|---|
| What does the file do if it is flat? | Nothing. No position is opened at that decision, under either setting. This was already the rule |
| If it is long or short? | It depends on `strict_undefined_action`. Under `exit`, one ordinary closing order and no reversal. Under `hold`, no order and no check; the position stays |
| Can the trailing stop be evaluated without the band? | In `B0`, no. In `B1-paper`, half of it: a long with price below VWAP is below `max(UB, VWAP)` whatever the band is, so that exit is certain. With price at or above VWAP the stop depends on the band and cannot be evaluated. No entry can be evaluated in any file |
| Is closing the position an assumption? | Yes. No source states it. The paper has no rule for a decision without a band, and its three position rules, read with a missing band, disagree with one another. The public code closes the position, as a side effect of a comparison with a missing value being false |
| Is holding materially different? | Yes. After an early close, `exit` ends the positions of each of the next 14 sessions at 13:30. `hold` leaves a position that is open at 13:00 without a stop check until the close |
| Which is the result of record and which is a sensitivity? | Neither is the result of record. The result of record is `W-substitute`, which always forms a band and never reaches this rule. `W-strict` with `exit` is the registered sensitivity. `hold` is listed as an alternative and is not registered; registering it would add one trial for each B file |

### 4.2 The rule, as it now reads

SPEC §4.5:

> **The two settings.** Parameter `window_rule`. The default is `W-substitute`. `W-strict` is the pre-declared `sensitivity` for every paper and `-exec` B file, as before. The parameter governs the band window only. The daily-volatility window of `B2` has its own rule (§4.9) `[U1]`.
> - `undefined_market_fact` is a known outcome, and the session is priced. No position is opened at that decision. What the file does with a position that is already open is a rule of its own, stated below under *A decision with no band* `[U2]`.

> **A decision with no band (`W-strict` only) `[U2]`.** FILL-IN F-B11. Pending your decision H-07, part (c). Not approved.
>
> Under `W-strict` the band at a decision can be undefined by a market fact while the file holds a position that it opened at an earlier decision of the same session. This is not a rare case. After an early close it happens at the five decisions from 13:30 on, in each of the next 14 sessions. Revision 6 said only that the file is "flat" at such a decision. That word carried a rule of its own: a forced exit that no source states.
>
> *What the sources give.* The paper has no rule for a decision without a band. The three position rules of §4.2, read with an undefined band, do not agree with one another. `B0-paper` says "otherwise unchanged", which reads as holding. The stateless rule of `B1-code` gives zero, which is flat. The stop of `B1-paper`, `max(UB, VWAP)`, has no value. In the public code a comparison with a missing band is false, so the signal at that row is zero and the position is closed (§4.10; INFERENCE from the lines, nothing was run). That is what the code does with a band it could not form. It is not a rule the authors state. Any treatment here is therefore an assumption.
>
> *What can still be evaluated.* In `B0`, nothing. In `B1-paper`, half of the stop: a long with `p[τ] < VWAP` is below `max(UB, VWAP)` whatever `UB` is, so that exit is certain. With `p[τ] ≥ VWAP` the stop depends on the band and cannot be evaluated. No entry can be evaluated in any file, because every entry needs a band.
>
> Parameter `strict_undefined_action`. It is read only at a decision with `band_window_status = undefined_market_fact`. It is written in the specification file, so the spec hash in the trial ledger covers it.
>
> | Setting | Flat at the decision | Long or short at the decision | Later decisions of the session |
> |---|---|---|---|
> | `exit`. The stated treatment of the `W-strict` sensitivity | No order. Flag `band_undefined_market_fact` | One closing order, sent and priced like any other closing order of that file (§4.2, §4.6, §2.5). No reversal. Flags `band_undefined_market_fact` and `closed_band_undefined` | A decision with a defined band is taken by the ordinary rules, starting from flat, and may open a position. A decision with an undefined band sends no order and carries `band_undefined_market_fact` |
> | `hold`. The alternative. Not registered | No order. Flag `band_undefined_market_fact` | No order. No stop check and no entry check is made. The position is unchanged. Flags `band_undefined_market_fact` and `held_band_undefined` | The next decision with a defined band applies the ordinary rules to the position held. If none follows, the scheduled final exit closes it |
>
> - Both settings are assumptions. `exit` removes exposure that the paper's rule might have kept. `hold` keeps exposure through decisions at which the paper's stop would have been checked. They are materially different. After an early close, `exit` ends the positions of each of the next 14 sessions at 13:30. `hold` leaves a position that is open at 13:00 without a stop check until the close.
> - `exit` is the stated treatment for two reasons. It is what a stateless position rule gives, and what the public code does, when a band is missing. And it never carries a position past a decision at which the file cannot check its own stop.
> - Evaluating the VWAP half of the stop alone was considered: close when price is beyond VWAP, otherwise hold. It is a third rule, defined for `B1-paper` only. It is not registered.
> - The result of record is not affected. The default `W-substitute` never gives `undefined_market_fact`, because it draws on an older session. This parameter changes the `W-strict` sensitivity only. A complete window gives the same `σ` under both settings of `window_rule`. A `W-strict` run therefore differs from the default at these decisions, and at any decision where the older session that `W-substitute` draws on is itself `unknown` or lies before `history_start`.
> - Under `exit`, if a closing order from an earlier decision is still working (§2.5), no second order is sent.
> - The report of a `W-strict` run states how many decisions were closed or held under this rule.
> - The session is priced under either setting. In `B1-paper` the no-re-entry rule of F-B4 concerns the same decision only. It does not prevent an entry at a later decision.

The fill-in table of §4.4:

> | # | Point | Rule used |
> |---|---|---|
> | F-B11 | An open position at a decision whose band is undefined by a market fact. `W-strict` only | Parameter `strict_undefined_action`; stated treatment `exit`, §4.5 `[U2]` |

### 4.3 Why `exit` and not `hold`

Two reasons, neither of them performance.
- It is what a stateless position rule gives when a band is missing, and what the public code does.
- It never carries a position past a decision at which the file cannot check its own stop.

The partial evaluation of the `B1-paper` stop (close when price is beyond VWAP, otherwise hold) is defined for one file only and would be a third rule. It is listed and not registered. This is part (c) of H-07. It is not approved.

---

## 5. U3 — account equity after an unpriced session

### 5.1 The rule

Under the recommended default, in one sentence: after the first session with no recorded return, account equity is unknown for the rest of that run, and nothing that needs it is formed.

| Point in the run | Consequence |
|---|---|
| The unpriced session itself | Read with known equity and sized from it. Its return is unknown, for its own reason |
| The next session | Reads `equity_status = unknown`. Everything that does not depend on equity is formed and recorded. No share count, no dollar result, no return. Flag `equity_unknown`. Exception: a session in which no position would be opened at any equity is a zero |
| Every later session | The same. A zero does not restore the status, and nothing inside the run does |
| A later session with complete data | The same. Its data is complete; its size is not known. The register records the direction, the prices, the levels and the result per share, and for `B2` the volatility and the leverage term. It records no share count |
| Recovery from the second source | Done at R2, before any strategy run. A recovered session is priced and the status never changes. A return recovered later is not patched into an existing run; a new run is registered against the new data snapshot |
| Strategy A | Direction, prices, stop, target, exit and result per share are known. The term that sets the size is known too, because both terms of the size formula are the equity times a factor without equity in it. The share count, the dollar result and the return are not |
| Strategy B, `B0` and `B1` | Bands, VWAP, signals, prices and result per share are known. The share count `A / Oday` is not |
| `B2` | The same, and the leverage term `min(4, 0.02 / σd)` is known when `σd` exists. The share count is not: it is the equity times that term over the open |
| Code files | They keep the listing's equity arithmetic for the reconciliation table. For every other purpose the same two rules apply |

Why the return is not recorded even though it is almost known. For a session read with unknown equity the return would differ from the true one only through the rounding of the share count, and in the code files through the minimum commission. The register still records none: the share count is part of the result, and how far rounding moves it depends on the figure that is missing. I state this so the cost is not hidden behind the word "unknown".

SPEC §0.3, whole:

> ### 0.3 Account equity after a session with no recorded return `[U3]`
>
> Pending your decision H-17. Not approved. FILL-IN F-X1. It applies to every paper and `-exec` file of both strategies; the last part says what code files do. It closes item 18 of §6.
>
> **Why a rule is needed.** Every share count is computed from `A` (§1.1, §2.3, §4.3). Both papers size from the equity at the end of the previous day. The ORB paper compounds from $25,000 (§1.1). The SPY paper writes `AUM` at the end of day `t − 1` in both sizing formulas and starts from $100,000 (pp.10, 15). A session with no recorded return (VAL §8.5) has an unknown profit or loss, so the equity at its close is unknown. Neither paper gives a rule for that, because neither expects a session without a result.
>
> **The state.** Every run of every file carries `equity_status`. It has one value per session: the status of `A` as that session reads it. `A_0` is the starting capital written in the specification file.
> - The table and the four rules below are for `equity_rule = compound`, the value of record. Under the companion `fre`, described at the end of this section, the sizing figure is the constant `A_ref`: `equity_status` is `known` in every session and no session carries `equity_unknown`.
> - The first session of a run is the first session of the date range written in its manifest (ARCH §5.2). Sessions between `history_start` and that session feed the windows only. The file sends no order in them, and they change neither `A` nor `equity_status`.
>
> | Session `t` is read with | What happens in session `t` | Session `t + 1` reads |
> |---|---|---|
> | `known`. The first session of a run reads `A = A_0` | A return is recorded, zero included | `A` plus the net profit or loss of `t`; `known` |
> | `known` | A warm-up session (§4.5): no order is sent | `A` unchanged; `known` |
> | `known` | No return is recorded, under any flag of VAL §8.5 | No value; `unknown` |
> | `unknown` | Anything | No value; `unknown` |
>
> Once the status is `unknown` it stays `unknown` to the end of the run. Nothing inside a run restores it.
>
> **What is never done.**
> - The last known equity is not carried forward. That would size the later sessions as if the unpriced session had returned zero, and an unknown outcome is never entered as zero (VAL §8.5).
> - Equity is not reset to `A_0`, or to any other figure, inside the file. A path that restarts is a different simulation with an arbitrary restart date.
> - Equity is not estimated from the observed-range scenarios of VAL §8.5. They are not bounds.
>
> **A session read with `unknown`.**
> 1. Everything that does not depend on `A` is formed and recorded as usual: the opening range, the bands, VWAP, the window statuses, the direction, every decision, every reference price, the stop and target levels, and the result per share.
> 2. No share count is formed. `N` is empty in every order row of the session. No dollar result and no equity figure is written.
> 3. The session's return is zero, and is recorded, when no position is opened whatever `A` is. That covers no trade by rule or by a verified market fact (`d = 0` in §1.1, and the zero-return cases of §2.3, §2.5, §2.7, §4.8 and §4.9), a Strategy B session with no signal at any decision, and an opening order that ends without a fill by a known result of §2.5. The profit or loss is then zero at any share count, so it does not depend on the missing figure. The row keeps `equity_status = unknown`.
> 4. In every other case the session has no recorded return: flag `equity_unknown`. It is an unpriced session and counts as one in VAL §8.5. A session that is also unpriced for a reason of its own carries that flag as well. A share count that might round to zero is not a case of rule 3: whether it does depends on `A`.
>
> What is and is not known in such a session (INFERENCE from the sizing formulas; nothing was run):
>
> | | Does not depend on `A` | Depends on `A` |
> |---|---|---|
> | Strategy A | Direction, `P_ref`, `R_plan`, stop, target, the fill reference, the exit, the result per share. Which term sets the size: `min(0.01·A / R_plan, cap_d·A / P_ref)` is `A` times a factor without `A` in it, so the smaller term is the same at any equity | `N`, the dollar result, `R_budget`, the return |
> | `B0`, `B1` | Bands, VWAP, every signal and decision price, the result per share | The share count `A / Oday`, rounded down or to nearest; the dollar result; the return |
> | `B2` | The same, and the leverage term `min(4, 0.02 / σd)` when `σd` exists; in an `-exec` file `cap_d` takes the place of 4 | The share count; the dollar result; the return |
>
> - The return of such a session would differ from the true one only through the rounding of the share count, and in the code files through the minimum commission. The register still records none. The share count is part of the result, and how far rounding moves it depends on the equity that is missing.
>
> **How far it reaches.** One session with no recorded return leaves every later session of that file, in that run, either a zero under rule 3 or unpriced under rule 4. The counts in §4.5 and §4.9 (14 and 15 sessions) are the sessions a gap touches through a window. Through equity the effect runs to the end of the run. The cell is `incomplete` in either case (VAL §8.5).
>
> **Recovery.** Recovery from the second licensed source is done at R2, before any strategy run (VAL §8.5). A recovered session is priced and never changes the status. A return recovered later, from a source licensed later, is not patched into a run that exists: the data snapshot hash changes, and a new run is registered (VAL §8.4).
>
> **Code files.**
> - The Strategy B code files reproduce the listings. Both set the equity column to the starting capital on every row and size each day from the previous row (Python `strat['AUM'] = AUM_0` and `strat.loc[prev_day, 'AUM']`; MATLAB `strat.AUM = AUM_0*ones(length(all_days),1)` and `strat.AUM(d-1)`). A day the listing's own test skips is never written, so the day after it is sized from the starting capital. AGENT, read 27 December 2026; nothing was run.
> - With finite prices in every kept row the listing skips only the days before its first trade, where the starting capital is the right figure (INFERENCE). A code file keeps this arithmetic as it is.
> - Under §4.10 a session with `literal_input_status = unresolved` counts as unpriced for every purpose except the reconciliation table. The sessions after it are sized from an equity that includes that figure. They keep their literal figures in the reconciliation table, labelled "literal, equity from an unresolved session". For every other purpose rules 3 and 4 apply to them.
> - The Strategy A notebook files reproduce the notebooks, equity arithmetic included. They have no unpriced sessions of their own (§2.7), so this section changes nothing in them. How each notebook carries equity from day to day was not read again in this pass.
>
> **Companion analysis: fixed reference equity.** Listed here so that it cannot appear later unregistered. It is not registered unless your answer to H-17 registers it.
> - Parameter `equity_rule`. The value of record is `compound`, the rule above. The companion is `fre`.
> - Under `fre` every session is sized from the constant `A_ref = A_0`. Equity is not compounded. A session's return is its net profit or loss over `A_ref`.
> - One session's result then never enters another session's size, so an unpriced session leaves the later sessions priced.
> - By the table above, a session's return under `fre` differs from its return in the compounding file only through the rounding of the share count, and in a code file through the minimum commission (INFERENCE; nothing was run). The dollar path and the equity curve are different, because nothing is compounded.
> - It is a different simulation from the papers'. Its share counts differ from the compounding file's as soon as equity has moved away from `A_0`. No output of it is reported as the result of the original strategy, and none fills a cell of the compounding file.
> - If registered: class `sensitivity` (§0.1), one trial-ledger row for each file it is run on, and its own completeness class under VAL §8.5. An unpriced session still makes its cell `incomplete`.
>
> **What is recorded.** `equity_status` once per session and on every order row, with `A` when it is known; the flag `equity_unknown`; and `equity_rule` (ARCH §6). `equity_rule` and `A_0` are written in the specification file, so the spec hash in the trial ledger covers them.

VAL §8.5:

> **Account equity after an unpriced session `[U3]`.** Pending your decision H-17. Not approved. Share counts are computed from the equity at the previous session's close. After an unpriced session that equity is unknown (SPEC §0.3).
> - Every later session of the same run is read with `equity_status = unknown`. It is a zero if no position would be opened whatever the equity. Otherwise it has no recorded return, flag `equity_unknown`, and is an unpriced session like any other.
> - Step 2 discloses the two kinds apart: the sessions that are unpriced for a reason of their own, and those unpriced only because equity is unknown, with the date on which the status changed.
> - The "priced sessions only, n of N" description then covers the sessions before that date and no others. It can be a short stretch. It is not lengthened by sizing later sessions from a carried, reset or reference figure.
> - The zeros recorded after that date are counted and disclosed, and enter no descriptive figure. After the change only days without a position can be priced, and a sample of those describes nothing about the strategy.
> - The observed-range scenarios treat every session without a recorded return alike, the `equity_unknown` ones included. They widen accordingly. That describes what is not known; it is not repaired.
> - The class does not change. The cell is already `incomplete` because of the first unpriced session.
> - The companion analysis `fre`, if H-17 registers it, is reported in its own table under its own name, with its own class. It never supplies a figure to the compounding cell, and it is never described as the original strategy.

### 5.2 Whose decision it is

| Candidate | Why not, or why |
|---|---|
| H-13, sessions with no recorded return | H-13 decides how an incomplete evaluation is reported. The equity rule decides what the engine computes in every later session. An answer to one does not answer the other. H-13 gained one row stating the interaction |
| SPEC §0, as a convention | It is written there, as §0.3, because every file reads `A`. But it is not a convention I can settle: the alternatives give different numbers and one of them is what the public code does |
| A decision of its own | Yes: **H-17**. Two questions: the rule, and whether the companion analysis is registered |

DEC, H-17:

> ## H-17 — Account equity after a session with no recorded return (F-X1) · NOT APPROVED
>
> | | |
> |---|---|
> | Research resolves | Every share count is computed from the equity at the previous session's close, in both papers and in every file (`FINAL_STRATEGY_SPEC_REGISTER.md` §2.3, §4.3). After a session with no recorded return that equity is unknown, and no paper gives a rule. Both public Strategy B listings set the equity to the starting capital on the row after a day their own loop skips; with complete data that happens only before the first trade (read 27 December 2026). The result per share, the `B2` leverage term and the term that sets the Strategy A size do not depend on equity. The share count, the dollar result and the return do `[U3]` |
> | Needs you | (a) Whether equity is unknown from the first unpriced session to the end of the run. (b) Whether a fixed-reference-equity companion analysis is registered beside each file |
> | Recommended default | (a) `FINAL_STRATEGY_SPEC_REGISTER.md` §0.3 as written. After the first session with no recorded return, `equity_status` is `unknown` for the rest of that run. Later sessions record everything that does not depend on equity and form no share count. A later session is a zero only if no position would be opened whatever the equity; otherwise it has no recorded return, flagged `equity_unknown`. Nothing is carried, reset or estimated. (b) Register the companion `fre` as a pre-declared sensitivity for each paper and executable file: every session sized from the starting capital, no compounding, reported under its own name and never as the original strategy |
> | Alternatives | (1) Carry the last known equity forward. It sizes the later sessions as if the unpriced one had returned zero, which contradicts H-13. Not recommended. (2) Restart from the starting capital after the gap and compound again. A different simulation with an arbitrary restart date, and what the public code does after a day it skips. Not registered. (3) Stop the file at the first unpriced session and record nothing after it. Simpler, and it discards the signals, prices and per-share results that are known. (4) Part (a) without the companion: nothing after the first unrecovered gap can then be described in return terms |
> | Consequence of the default | One unrecovered gap leaves the compounding file with no recorded return from that session to the end of the run, apart from days on which it would not have traded. On a 17-year history held from one vendor, a gap in the first year would leave the remaining years without a headline and without a priced-session description. The companion analysis would then be the only return series that covers them, and it is not the papers' strategy. By the sizing formulas, a session's return under the companion differs from the compounding file's only through share rounding (INFERENCE; nothing was run): it describes the daily returns closely and follows a different dollar path |
> | Depends on / blocks | Needed at gate S0. It fixes what `A` means in every spec file, so it stands before S1 to S5 as well: no engine is complete without it. Related to H-13, which decides how an incomplete evaluation is reported |
> | PA-17 | §0.3 as written; `fre` listed and not registered until you answer. Not approved |
> | **Question (a)** | **After a session with no recorded return, should account equity be treated as unknown for the rest of that run, with no later share count, dollar result or return formed from a carried or reset figure?** |
> | **Question (b)** | **Do you want a fixed-reference-equity companion analysis registered beside each file, reported under its own name and never as the original strategy's result?** |

DEC, the row added to H-13:

> | Added in revision 7 | Under the default of H-17 the sessions after an unpriced one are sized from an unknown equity, and are themselves unpriced unless the file would not have traded. The priced-session description of an incomplete evaluation can therefore end at the first unpriced session `[U3]` |

### 5.3 Which gates it blocks

All of Phase S. Revision 6 said the open point blocked only the fixtures in which a priced session follows an unpriced one. That was too narrow.

| Gate | Why H-17 stands before it |
|---|---|
| S0, decisions recorded | H-17 is one of the decisions |
| S1, spec drafts reviewed | `A` is a quantity in every specification file. Its meaning after an unpriced session must be fixed before a file is hashed |
| S2, fixtures written | Fixtures A-44 to A-50 and B-52 to B-56 state the transitions. They cannot be written from a provisional rule |
| S3, engine against fixtures; S4, second implementation | An engine without the rule is incomplete: it must do something on the session after an unpriced one, and whatever it does is a rule |
| S5, causality tests | Assertions 19 and 20 are part of the set |

VAL §1:

> | # | Gate | Artefact | Pass condition |
> |---|---|---|---|
> | S0 | Specification decisions recorded `[C4]` | Your answers to H-06, H-07 (all three parts), H-17 and the H-08 structure, written down `[U3]` | Exists |
>
> - **S0 to S5 (specifications, fixtures, engines, causality tests)** need H-06, H-07, H-17 and the H-08 structure, and nothing else `[U3]`. The H-08 structure changes no fixture; it is taken here because the cost-scenario labels in every `-exec` file are reviewed at S1.
> - **H-07 has three parts** `[U1]` `[U2]`: (a) the band window; (b) the daily-volatility window of `B2`; (c) an open position at a `W-strict` decision with no band. S0 needs all three.
> - **H-17 is needed for S0** `[U3]`. It decides what `A` is after a session with no recorded return (SPEC §0.3). H-11 to H-16 each decide the outcome of one order or one session, and a fixture can state the expected output under each setting. H-17 decides the figure from which every later session of a run is sized, in every file of both strategies. It is therefore taken before the spec files are reviewed. Without it, S1 has no settled meaning for `A`; S2 cannot write the state-transition fixtures (A-44 to A-50, B-52 to B-56); S3 and S4 cannot report an engine as matching; and S5 cannot check assertions 19 and 20. Revision 6 said the open point blocked only the fixtures in which a priced session follows an unpriced one. That understated it: no engine is complete without the rule.
> - S0 is not passed: H-06, H-07, H-17 and the H-08 structure are unanswered.

---

## 6. U4 — the code's first days, by index

### 6.1 The table

Day `k` is the `k`-th day present in a file with finite prices in every kept row. SPEC §4.10:

> **The first 17 days of a complete file `[U4]`.** Day `k` is the `k`-th day present in the file, with finite prices in every kept row. For the last two columns `history_start` is day 1. Python counts `d` from 0 and its slices leave out the end; MATLAB counts `d` from 1 and its ranges include both ends.
>
> | Day `k` | Python `d` | MATLAB `d` | Return of day `k` | Code `sigma_open` | Code trades | Python `spy_dvol` | MATLAB `spy_dvol` | Code size | Paper band, 14 sessions | `B2-paper` `σd` |
> |---|---|---|---|---|---|---|---|---|---|---|
> | 1 | 0 | 1 | Never set | Missing | Not in the loop | Missing | Missing | — | Warm-up | Warm-up |
> | 2 to 14 | 1 to 13 | 2 to 14 | Set | Missing | Skipped | Missing: guard false | Missing: guard false | — | Warm-up | Warm-up |
> | 15 | 14 | 15 | Set | 13 observations: days 2 to 14 | Yes | Missing: `d > 14` is false | Missing: `d > 15` is false | 4× | Days 1 to 14 | Warm-up: 14 closes held |
> | 16 | 15 | 16 | Set | 14: days 2 to 15 | Yes | Missing: `iloc[0:14]` holds day 1's unset return | Missing: `(1:15)` holds day 1's unset return | 4× | Days 2 to 15 | Closes of days 1 to 15; returns of days 2 to 15 |
> | 17 | 16 | 17 | Set | 14: days 3 to 16 | Yes | `iloc[1:15]`: returns of days 2 to 15; closes of days 1 to 15 | `(2:16)`: returns of days 2 to 16; closes of days 1 to 16 | From `σd` | Days 3 to 16 | Closes of days 2 to 16; returns of days 3 to 16 |
>
> The lines the table rests on (AGENT, read 27 December 2026 from the authors' pages; nothing was run):
>
> | Step | Python | MATLAB |
> |---|---|---|
> | Day loop, both passes | `for d in range(1, len(all_days)):` | `for d = 2:length(all_days)` |
> | Return array | `spy_ret = pd.Series(index=all_days, dtype=float)`: every entry starts missing | `spy_return = NaN(length(all_days), 1);` |
> | Volatility | `if d > 14:` then `spy_ret.iloc[d - 15:d - 1].std(skipna=False)` | `if d > 15` then `std(spy_return(d-15:d-1))` |
> | Band average | `rolling(window=14, min_periods=13).mean()` by minute of day, then `x.shift(1)` | `movmean(price, [window-1 0], 1, nanflag)` with `window = 14` and `'omitnan'`, then `y(1:window-1) = NaN;`, then a lag of one row |
> | Day skipped | `current_day_data['sigma_open'].isna().all()` | `isnan(spy_intra_data.sigma_open(idx(1)))` |
> | Size with no volatility | `if math.isnan(spx_vol):` then the cap | `min(target_vol/spx_vol,max_leverage)` |
>
> - For any day `k` from 17 on: Python uses the returns of days `k − 15` to `k − 2`, MATLAB those of days `k − 15` to `k − 1`, and the paper those of days `k − 14` to `k − 1`.
> - The code's band on day 15 has 13 observations because the move of day 1 is never computed. The paper band on day 15 has 14, because a paper file does compute it.
> - The two listings are not made to agree. The Python window leaves out the day before `t`; the MATLAB window has 15 returns. Each code file keeps its own.

### 6.2 Revision 6's statements against the table

| Revision 6 said | Table | Result |
|---|---|---|
| The band looks back 14 sessions | Paper band on day 15 uses days 1 to 14; on day 17, days 3 to 16 | Confirmed |
| `B2-paper`: 14 returns from 15 closes | Day 16: closes of days 1 to 15, returns of days 2 to 15 | Confirmed. First defined on day 16 |
| MATLAB: 15 returns from 16 closes | Day 17: `(2:16)`, returns of days 2 to 16, closes of days 1 to 16 | Confirmed |
| Python: 14 returns ending at `t − 2`, from 15 closes | Day 17: `iloc[1:15]`, returns of days 2 to 15, closes of days 1 to 15. Day 16's return is left out | Confirmed |
| The code does not trade on the first 14 days | Days 2 to 14 skipped; day 1 is not in the loop | Confirmed |
| The code sizes at 4× on the 15th and 16th days and nowhere else, given finite prices | Day 15: the guard is false in both. Day 16: the window holds day 1's unset return in both. Day 17: sized from `σd` | Confirmed |
| Not stated in revision 6 | The code's band on day 15 has 13 observations, days 2 to 14, because the move of day 1 is never computed. A paper file has 14 | Added |
| Not stated in revision 6 | Day 15 is sized from the starting capital because days 2 to 14 are never written | Added (U3) |

The two listings differ from each other and from the paper, and they are left that way. No rule was changed to make them agree.

### 6.3 The language behaviour

> **The language behaviour this relies on `[U4]`.** Read from the vendors' documentation on 27 December 2026 (AGENT). The statements are paraphrased.
>
> | Behaviour | Documentation | What it says | Release of the page |
> |---|---|---|---|
> | MATLAB `std` over a range that holds a missing value | `std` reference page | Missing values are included by default, and the result is then missing. The default divisor is `N − 1` | R2023a and R2024a archive pages. The current-release page returned an error when fetched |
> | MATLAB `min` of a missing value and 4 | `min` reference page | Missing values are omitted by default. The page gives no worked two-argument example; that the result is 4 follows from the stated default (INFERENCE) | R2023a archive page and the current page (R2026b) |
> | MATLAB `movmean(A, [kb kf])` with `'omitnan'` | `movmean` reference page | The window is the current element, `kb` before it and `kf` after it. `'omitnan'` averages the values that remain; a window with none gives a missing result | R2023a archive page and the current page (R2026b) |
> | pandas `std(skipna=False)` | `Series.std` reference page; user guide, calculations with missing data | The default `ddof` is 1. Reductions skip missing values unless `skipna=False` is passed. The guide's own example of `std(skipna=False)` on a series holding a missing value returns a missing value. The reference page does not state that result in words | pandas 3.1.2 |
> | pandas `rolling(window=14, min_periods=13)` | `Series.rolling` reference page; user guide, windowing | `min_periods` is the smallest number of non-missing values a window must hold to give a result. The window ends at the current row | pandas 3.1.2 |
> | pandas `.iloc[a:b]` | `Series.iloc` reference page; user guide, indexing | Positions count from 0, the start is included and the end is left out | pandas 3.1.2 |
>
> - Which release the authors ran is known only in part. The paper says its backtests were run in MATLAB R2023a (p.6). The public MATLAB page names no release, and the public Python page names no pandas or Python version (AGENT). The MATLAB behaviour above was therefore read on the R2023a pages as well as later ones. No pandas page older than 3.1.2 was read, so for the authors' pandas version the two pandas rows are NOT VERIFIED.

### 6.4 The warm-up dates and their conditions

The dates of revision 6 are unchanged. DATA §2 now lists what they depend on:

> - The minimum for a full-sample replication is therefore SPY from Monday 9 April 2007. That date is conditional on three things `[U4]`. (1) The first evaluated session is 1 May 2007, which the paper does not state to the day. (2) The session calendar used above is right: 6 April 2007 is the only closure between 5 April and 1 May, read from a settlement-date notice and not from the exchange's own record. (3) None of those 16 sessions has a verified absence or an unrecovered gap at a bar the windows read. If (3) fails: under `W-substitute` each verified absence at a minute moves the band window's start for that minute one session earlier (SPEC §4.5). The band needs 14 of the 16 sessions, so the date itself moves only at the third. In a paper or `-exec` file a close absent on verified evidence does not move the start: it leaves the `B2` volatility undefined by rule for the 15 sessions after it (SPEC §4.9) `[U1]`. A code file counts the days present in its file, so a session with no bars at all moves the start for the two `B2` code files one session earlier, to 5 April 2007 (SPEC §4.10). Beyond that, an earlier start is margin, not a requirement.

---

## 7. Fixture specifications

These are specifications of fixtures: rows of VAL §2 stating an input and an expected output. No fixture file has been written and none has been executed.

New in revision 7:

> | # | Situation | What differs by spec |
> |---|---|---|
> | A-44 | Three sessions. Session 1 is priced, with a gain. Session 2 has no recorded return: in `A1-exec`, the `G-data` case of A-38; in `A1-paper`, a `G-data` opening bar (A-41), because SPEC §2.6 does not apply to a paper file. Session 3 has complete data and a signal | Session 2 reads `equity_status = known`. In `A1-exec` it is sized from `A_0` plus the result of session 1; in `A1-paper` no order is modelled in it. In both, session 3 reads `unknown`: direction, `P_ref`, `R_plan`, stop, target, the fill reference, the exit, the result per share and the term that would set the size are recorded; `N` is empty; no dollar result; no return; `equity_unknown`. No row sizes session 3 from the equity after session 1 or from `A_0` `[U3]` |
> | A-45 | As A-44, then session 3 has a flat first candle (A-1) and session 4 has a signal | Session 3: zero return, recorded, with `equity_status = unknown` on the row. Session 4: `equity_unknown`, no return. The status does not return to `known` after the zero `[U3]` |
> | A-46 | As A-44, with the missing bar of session 2 present in the second source at R2 | Session 2 is priced, `recovered_second_source`. `equity_status = known` in every session. Session 3 is sized from the equity after session 2. The cell is `complete_recovered` `[U3]` |
> | A-47 | The series of A-44 run as the companion `fre`, if H-17 registers it | Sessions 1 and 3 are sized from `A_ref = A_0` and priced. Session 2 has no recorded return. The run has its own trial-ledger row, class `sensitivity`, and its cell is `incomplete`. No figure of it appears in the compounding file's cell `[U3]` |
> | A-48 | `A1-exec`. As A-44, and in session 3 a bar is missing with `G-data` while the position is open (A-38) | Session 3 has no recorded return and carries both flags, `equity_unknown` and `data_quality_unresolved`. It is counted once as unpriced. No result per share is recorded, because the exit is unknown `[U3]` |
> | A-49 | `A1-exec`. As A-44, with session 3 in turn: (a) `R_plan ≤ 0`; (b) a halt known at the decision (`no_order_halt`); (c) an opening order that ends without a fill by a result SPEC §2.5 records as zero under the settings in force; (d) a planned risk so large that the share count would round to zero at a small equity and not at a large one | (a) to (c): zero return, recorded, with `equity_status = unknown` on the row; no position would be opened at any equity. (d): `equity_unknown`, no return; whether the count is zero depends on `A` `[U3]` |
> | A-50 | `A1-exec` and a Strategy B file. The first session of the run has no recorded return | Session 1 reads `known` with `A = A_0`. Every later session reads `unknown`. No row after session 1 holds a share count `[U3]` |
> | B-46 | `B2-paper`, `B2-exec.text` and `B2-exec.code`. The last regular bar of each of the sessions `t − 15` to `t − 1` exists and is valid. A weekend and a holiday fall among them | `vol_window_status = complete`. `vol_window_source_dates` lists exactly 15 closes, `t − 15` to `t − 1`, and 14 return intervals, each from one calendar session to the next: `(t − 15 → t − 14)` to `(t − 2 → t − 1)`. The weekend and the holiday take no slot. Divisor 13. The three files hold the same `σd`. The paper file caps the leverage term at 4 and the `-exec` files at `cap_d` `[U1]` |
> | B-47 | The same 15 sessions, with the close of `t − 4` absent on verified evidence. The fixture carries a two-column table: the closes and intervals read under `V-consecutive`, and those the unregistered `V-span` would have read | `V-consecutive`: the sessions read are `t − 15` to `t − 1`; `t − 4` has status `absent_verified`; the intervals `(t − 5 → t − 4)` and `(t − 4 → t − 3)` cannot be formed; `undefined_market_fact`; no `σd` and no share count. For comparison only: `V-span` would have read `t − 16` to `t − 5` and `t − 3` to `t − 1`, and formed the interval `(t − 5 → t − 3)`, which covers two sessions. The engine output holds no such interval, reads no close of `t − 16`, and holds no figure labelled `V-span` `[U1]` |
> | B-48 | As the first run of B-39, with the missing last bar of `t − 4` present in the second source: (a) unadjusted, with a convention proof; (b) as an adjusted series only | (a) The close is `recovered`; all 14 intervals are one-session; `vol_window_status = complete`; `recovered_second_source`; session `t` is priced in `B2-paper` and in both `B2-exec` files; the cell is `complete_recovered`. (b) Not used; as B-39 `[U1]` |
> | B-49 | `W-strict`. Session `t − 3` closed at 13:00. In session `t` a long is opened at the 10:00 decision and is still open at 13:00. Run under `strict_undefined_action = exit` and under `hold`. Mirrored for a short | The bands at the decisions up to 13:00 are `complete`; from 13:30 on they are `undefined_market_fact`. `exit`: one closing order at the 13:30 decision, priced like any closing order of the file (paper files at `p[13:30]`; `E1` at the open of bar 13:31); `closed_band_undefined`; no order from 14:00 to 15:30; the session is priced. `hold`: no order from 13:30 to 15:30; no stop check; `held_band_undefined` at each; the scheduled final exit closes the position; the session is priced. The two results differ. Under `W-substitute` the same session has a band at every decision and neither flag `[U2]` |
> | B-50 | `W-strict`. Bar 11:29 of session `t − 3` is missing with `G-halt`; there is no other absence. In session `t` a long is open at the 11:30 decision. Separately, the file is flat at 11:30 | Open, `exit`: closed at the 11:30 decision. At 12:00 the band is `complete` and the ordinary rules apply from flat, so a new long is opened if `p[12:00]` is above the upper band (and above VWAP under the `B1-code` rule). Open, `hold`: unchanged at 11:30; at 12:00 the ordinary stop check applies to the position held. Flat: no order at 11:30 under either setting; `band_undefined_market_fact` `[U2]` |
> | B-51 | `W-strict`, the `B1-paper` rule, `exit`. A long is open at a decision with no band and (a) `p[τ]` below VWAP, (b) `p[τ]` above VWAP | Closed in both, with `closed_band_undefined`. The exit does not depend on VWAP. No output evaluates half of the stop `[U2]` |
> | B-52 | `B1-paper` and both `B1-exec` files. Three sessions. Session 2 has no recorded return (an unresolved band window, B-33). Session 3 has complete inputs and a signal that opens a position | Session 2 reads `equity_status = known`. Session 3 reads `unknown`: bands, VWAP, signals, decisions, reference prices and the result per share are recorded; the share count is empty; no dollar result; no return; `equity_unknown`. No row sizes session 3 from the equity before session 2 or from `A_0` `[U3]` |
> | B-53 | `B2-paper` and both `B2-exec` files. As B-52, with a `complete` volatility window in session 3. Separately, session 3 opens no position at any decision | First: `σd` and the leverage term are recorded; no share count is formed from them; `equity_unknown`. Second: zero return, recorded; `equity_status = unknown` on the row; session 4 still reads `unknown` `[U3]` |
> | B-54 | Three sessions, no gap. (a) Sessions 1 and 2 are warm-up sessions. (b) Session 2 is a verified no-trade day (`no_trade_pc_undefined`). (c) Session 2 has no signal | (a) Session 3 reads `equity_status = known` with `A = A_0`. (b), (c): `A` is unchanged by session 2 and session 3 reads `known` with the same `A` `[U3]` |
> | B-55 | Code files. Session 2 has `literal_input_status = unresolved`; session 3 has `resolved`. Separately, a complete file of 17 days | First: session 3 keeps its literal figure, sized as the listing sizes it, in the reconciliation table only, labelled "literal, equity from an unresolved session"; for every other purpose rules 3 and 4 of SPEC §0.3 apply to it. Second: days 2 to 14 are skipped and never written; day 15 is sized from the starting capital, as in both listings; in the two `B2` code files days 15 and 16 size at 4× and day 17 from `σd` (SPEC §4.10) `[U3]` `[U4]` |
> | B-56 | As A-46 and A-47, for a Strategy B file | Same expected outputs `[U3]` |
> | B-57 | `B2-paper` and both `B2-exec` files. Session `t` has `vol_window_status = undefined_market_fact` (B-38). In the same session, in turn: (a) the previous close is unknown; (b) bar 09:30 is missing with `G-data`; (c) a band window is `unresolved` at one decision | In each: no trade, zero return, `no_trade_vol_undefined`; the session is priced; the next session reads `equity_status = known`. The gap stays in the data-quality record. A `B1` file given the same session, which does not read `σd`, has no recorded return in each `[U1]` `[U3]` |

Reworded in revision 7:

> | # | Situation | What differs by spec |
> |---|---|---|
> | B-9 | Half-day inside the window | Two expected outputs, one per setting of `window_rule`; `W-partial` is not registered and has none; `band_window_status` and the 14 source dates checked. By cause: B-32 to B-37 `[Q1]`. Under `W-strict`, a position open at 13:30 follows `strict_undefined_action` (B-49) `[U2]` |
> | B-11 | Too little history for the daily volatility | Paper and `-exec`: a warm-up session; no order; `vol_window_status = insufficient_history`; outside the evaluated sample. Code files: 4× on the 15th and 16th days of the file. Volatility undefined by a verified absence: B-38 `[U1]`. Volatility that is unknown because of a data gap: B-39 `[Q2]` |
> | B-33 | `W-substitute`. As B-32, but the bar is missing with `G-data`, or with no class, or its close is invalid; and, separately, bar 09:30 of `t − 3` is missing with `G-data` | `band_window_status = unresolved` at the 14:30 decision. No older session is used. Session `t` has no recorded return: `data_quality_unresolved`, `gap_context = band_window`. The same holds for each of the 14 sessions after `t − 3`; the 15th has a `complete` band window, and SPEC §0.3 then decides what it records (B-52) `[U3]`. A cell containing one of them is `incomplete`. With bar 09:30 missing, all twelve decisions are unresolved `[Q1]` |
> | B-35 | `W-strict`. The three market-fact cases of B-32 | `band_window_status = undefined_market_fact` at the 14:30 decision. No position is opened; `band_undefined_market_fact`. A position that is already open follows `strict_undefined_action` (B-49 to B-51) `[U2]`. The session is priced. The same for each of the 14 sessions after `t − 3`. The cell is `complete` `[Q1]` |
> | B-36 | `W-strict`. (a) The `G-data` case of B-33, every other window observation valid. (b) The same, and window session `t − 5` closed at 13:00 | (a) `unresolved`; no recorded return, as B-33. (b) `undefined_market_fact`: the verified absence decides, whatever the missing bar holds. No position is opened, an open one follows `strict_undefined_action`, and the session is priced `[Q1]` `[U2]` |
> | B-38 | `B2-paper`, `B2-exec.text` and `B2-exec.code`. Session `t − 4` has no close on verified evidence: no trade printed in it. Separately, session `t − 4` closed at 13:00 | No close: `vol_window_status = undefined_market_fact` in all three files. No trade in `t`; zero return; `no_trade_vol_undefined`. No return is formed between the closes of `t − 5` and `t − 3`, and changing the close of `t − 16` changes nothing in session `t`. The same holds for the 15 sessions `t − 3` to `t + 11`; session `t − 3` also has no previous close (B-42); session `t + 12` is `complete`. With that absence and, in the same 15 sessions, a close missing with `G-data`: still undefined by rule; the verified absence decides. Early close: not a missing value; the 12:59 close is used and the status is `complete` `[Q2]` `[U1]` |
> | B-39 | `B2-paper` and `B2-exec`. The last regular bar of session `t − 4` is missing with `G-data`, or its close is invalid. Run once on a session `t` whose decisions open a position, and once on one whose decisions open none | `vol_window_status = unresolved`. First run: no recorded return; `data_quality_unresolved`, `gap_context = vol_window`. Second run: zero by rule, priced, status kept on the row. Neither F-B5 nor 4× is applied. The window is unresolved for the 15 sessions after `t − 4`. The same bar present in an unadjusted second source: `recovered`; priced (B-48) `[Q2]` |

How the rows answer the review's list:

| Asked for | Rows |
|---|---|
| A verified missing daily close under the proposed default | B-38, B-47; with another gap in the same session, B-57 |
| A data-gap close | B-39, unchanged in outcome |
| A multi-session return that `W-substitute` would have created | B-38 and B-47 state that no such interval is formed |
| Exactly which closes and intervals enter the `B2` volatility | B-46 for a complete window; B-47 for the comparison |
| Recovery from a second source | B-48 |
| Both paper and executable `B2` variants | B-38, B-46, B-48, B-53 each name `B2-paper` and both `B2-exec` files |
| An open position when the band becomes undefined | B-49, B-50, B-51 |
| Each equity state transition | A-44 (known to unknown), A-45 (a zero does not restore it), A-46 (recovery keeps it known), B-54 (warm-up, no-trade and no-signal days keep it known), B-52 and B-53 (Strategy B and `B2`), B-55 (code files), A-47 and B-56 (the companion), A-48 (unknown equity and a gap of its own), A-49 (which zeros survive unknown equity), A-50 (the first session unpriced) |

Assertions and one perturbation test, VAL §3:

> 16. Every Strategy B decision in a paper or `-exec` file carries `band_window_status` and its source dates. No observation with status `unknown` is passed over or replaced by an older session: an `unresolved` band window at a decision that is taken gives no recorded return. A market-fact absence is passed over only under `W-substitute`, and is recorded `[Q1]`. Under `W-strict`, a decision with `undefined_market_fact` opens no position; an order sent there is a closing order with `closed_band_undefined` under `exit`, and under `hold` no order is sent there `[U2]`.
> 17. Every `B2` session in a paper or `-exec` file carries `vol_window_status`. Unknown volatility is never treated as volatility undefined by rule: neither F-B5 nor the 4× branch is applied to it. The 4× branch appears only in code files, on days where the code itself has no volatility figure `[Q2]`. In a paper or `-exec` file every return in the window joins the closes of two consecutive calendar sessions, and no row carries `vol_window_status = substituted` `[U1]`.
> 19. Every session and every order row carries `equity_status`. In a run with `equity_rule = compound`: a share count, a dollar result and an equity figure exist only where it is `known`, apart from a code file's literal figures in the reconciliation table (SPEC §4.10); `A` is never carried across a session with no recorded return, never reset and never estimated; a session read with `unknown` has a return only when it is zero under rule 3 of SPEC §0.3, and otherwise carries `equity_unknown` and counts as unpriced. In a `fre` run the status is `known` in every session and the sizing figure is `A_ref` `[U3]`.
> 20. Once `equity_status` is `unknown` in a run, it is `unknown` in every later session of that run. No output of a `fre` run appears in the cell of a compounding file `[U3]`.
> - **Equity state `[U3]`.** In a compounding series with one unpriced session, change `A_0`. Share counts and dollar results change up to and including the unpriced session. No share count, dollar result or non-zero return appears in any later session, and no row of those sessions changes. Remove the gap, and every later share count is formed and changes with `A_0`.

---

## 8. Other revised passages

SPEC §0, §2.3, §2.6 and §4.10:

> | Term | Meaning |
> |---|---|
> | `A` | Account equity at the previous session's close, in the file's own simulation. It has a value only while `equity_status = known`; §0.3 says what happens when it has none `[U3]` |
>
> - `A` has a value only while `equity_status = known`. When it has none, no `N` is formed and §0.3 applies `[U3]`.
> - The sessions that follow an unpriced session in the same run are governed by §0.3 `[U3]`.
> 7. Equity `[U3]`. A code file keeps the listing's equity arithmetic (§0.3). A session that follows one with `unresolved` keeps its literal figure in the reconciliation table, labelled "literal, equity from an unresolved session". For every other purpose rules 3 and 4 of §0.3 apply to it.
>
> | Point | Python | MATLAB |
> |---|---|---|
> | Equity `[U3]` | `strat['AUM'] = AUM_0` on every row. A day is sized from `strat.loc[prev_day, 'AUM']`. A skipped day is never written | `strat.AUM = AUM_0*ones(length(all_days),1)`. A day is sized from `strat.AUM(d-1)`. The same |

SPEC §6:

> Which gate each item blocks `[C4]`: items 2 and 3, and the structure of item 4, block the spec drafts and fixtures (gate S0). Item 10 is closed. Items 9 and 11 are needed at gate R2 and do not block Phase S, because fixtures supply their own gap classes and halt records. Item 12 is needed before R4 and does not block Phase S, because each of its three choices is a declared parameter `[J4]`. Item 13 likewise `[K3]`. Items 14 and 15 are needed before R3 and do not block Phase S, for the same reason `[P1]` `[P2]`. Item 16 is written in §4.5, §4.9 and §4.10 and waits on item 3 `[Q1]`. Item 17 is needed at gate R2 and does not block Phase S `[Q4]`. Item 18 is written in §0.3 and waits on H-17. It blocks gate S0, and through it S1 to S5. Revision 6 said it blocked only some fixtures at S2, which understated it `[U3]`. Items 19 and 20 wait on H-07 and block S0 with item 3 `[U1]` `[U2]`. Item 21 blocks no gate `[U4]`. The rest block a Phase R gate or the freeze, not Phase S `[D3]`.

> | # | Item | Needs |
> |---|---|---|
> | 3 | The window rule for Strategy B: the default setting, and what a data gap in either window does (§4.5, §4.9, §4.10) `[Q1]` | Your decision H-07, part (a). Not approved |
> | 18 | Account equity `A` after a session with no recorded return, in A and B. Found in revision 6; the rule is now written in §0.3 (F-X1) `[U3]` | Your decision H-17. Not approved. It blocks gate S0: `A` is part of every spec file, and no engine is complete without the rule |
> | 19 | The rule for the daily-volatility window of `B2`: `V-consecutive`, §4.9 `[U1]` | Your decision H-07, part (b). Not approved |
> | 20 | What a `W-strict` file does with an open position at a decision with no band (F-B11), §4.5 `[U2]` | Your decision H-07, part (c). Not approved |
> | 21 | The software releases the public listings were run on `[U4]` | Not stated on either page. The missing-value behaviour in §4.10 was read on MATLAB R2023a pages, the release the paper names for its own tests, and on current pandas pages. Confirmed against the code when the code files are first reconciled (R3) |

VAL §5, §7, §8.1, §8.4 and §8.5:

> | Dimension | Levels |
> |---|---|
> | Missing value in a Strategy B window | Band window: `W-substitute` and `W-strict`, the latter with `strict_undefined_action = exit`; statuses and treatment as SPEC §4.5. Volatility window of `B2`: `V-consecutive` in both, SPEC §4.9 `[Q1]` `[Q2]` `[U1]` `[U2]` |
>
> | Item | Use | Limit |
> |---|---|---|
> | Unit of observation | Daily net portfolio return, zero on no-trade days. A session with no recorded return is not a no-trade day and is never entered as zero (§8.5) `[J3]`. A day on which no order was modelled because an input was missing by data gap is such a session, not a no-trade day (SPEC §2.7, SPEC §4.8) `[P2]`. So is a Strategy B day that SPEC §4.5 or SPEC §4.9 leaves without a recorded return because a window is unresolved `[Q1]`. So is a session that SPEC §0.3 leaves without one because account equity is unknown `[U3]` | Trade-level statistics overstate evidence in B, where trades within a day are dependent |
>
> - Each row also carries `equity_rule`. A `fre` run, if H-17 registers it, is a `sensitivity` cell: counted, flagged as non-selective, and never reported as the original strategy (SPEC §0.3) `[U3]`.
> - One gap reaches many sessions. An unrecovered gap at a decision bar leaves that minute's band unresolved for the next 14 sessions. An unrecovered gap in a session's last regular bar leaves the `B2` volatility unresolved for the next 15, and the next session unpriced for every B file (SPEC §4.8). Those counts are the sessions touched through a window; through account equity the first unpriced session reaches every later session of the run `[U3]`.
> - A verified market fact in a window is handled by rule and does not affect completeness. In the band window it is passed over under `W-substitute`; under `W-strict` no position is opened at that decision and an open one follows `strict_undefined_action` `[U2]`. In the volatility window it gives a no-trade day for the `B2` file (`V-consecutive`) `[U1]`.
> - Both figures are computed from the daily returns of the same compounding file: the second is their sum, and no session is sized again. It is not the companion `fre` of SPEC §0.3. Where the cell is `incomplete` neither figure exists `[U3]`.

ARCH §6:

> | Field | Meaning |
> |---|---|
> | `window_source_dates` | Strategy B, at each decision: `window_rule`; the 14 session dates used for the band, each with its observation status and source; and every session passed over, with its status; under `W-strict`, also `strict_undefined_action` (SPEC §4.5) `[Q1]` `[U2]` |
> | `vol_window_source_dates` | `B2`, once per session: `vol_window_rule`; the 15 calendar sessions read, each with its date, `pc_status`, status and source; the return intervals formed, each joining two consecutive calendar sessions (14 when the status is `complete`, none otherwise); the number of returns and the divisor (SPEC §4.9) `[Q2]` `[U1]` |
> | `vol_window_status` | `B2`, once per session: `complete`, `undefined_market_fact`, `insufficient_history` or `unresolved` (SPEC §4.9) `[Q2]`. The value `substituted` was withdrawn in revision 7: no session is passed over in this window `[U1]` |
> | `equity_status` | Once per session and on every order row: `known` or `unknown`, the status of account equity as that session reads it, with `A` when it is known. With it, `equity_rule`: `compound`, or `fre` for the companion analysis if it is registered; under `fre` the status is `known` throughout (SPEC §0.3) `[U3]` |
> | `flags` | `ambiguous_bar`, `filled_through_stop`, `skipped_through_stop`, `no_order_zero_risk`, `no_order_halt`, `execution_unobservable`, `entry_expired_no_print`, `data_quality_unresolved`, `exit_after_halt`, `exit_ref_delayed`, `carried_through_halt`, `carried_through_notrade`, `decision_price_carried`, `scheduled_exit_carried`, `no_trade_opening_verified`, `pc_carried`, `no_trade_pc_undefined`, `band_undefined_market_fact`, `closed_band_undefined`, `held_band_undefined`, `no_trade_vol_undefined`, `literal_input_unresolved`, `equity_unknown`, `recovered_second_source`, `scheduled_exit_approx`, `short_restriction`, `cap_bound` `[C1]` `[C2]` `[C3]` `[D3]` `[J3]` `[K3]` `[P1]` `[P2]` `[Q1]` `[Q2]` `[Q3]` `[U2]` `[U3]` |

DEC, H-07 as it now reads, and the row added to H-16:

> ## H-07 — The window rule for Strategy B when a value is missing · NOT APPROVED
>
> Three parts, each answered on its own `[U1]` `[U2]`. None is approved.
>
> | | |
> |---|---|
> | Research resolves | The paper says "previous 14 days" and gives no rule for a missing value (p.6). The public code keeps no calendar: it takes the next older row whatever the reason a bar is absent, and records nothing (read again 27 December 2026). `FINAL_STRATEGY_SPEC_REGISTER.md` §4.5, §4.9 and §4.10 give a rule for the band window, for the `B2` daily-volatility window and for the code files `[Q1]` `[Q2]` `[Q3]`. Revision 7 looked again at two points. The paper's volatility formula has one return for each day and gives no rule for a session without a close (p.15); the code forms a return across an absent day only because it keeps no calendar. And no source says what a file does with an open position when its band cannot be formed |
> | Needs you | (a) The band window: which setting is the default in the paper and executable files; whether an unrecovered data gap in a window leaves the session with no recorded return; whether a code file's literal result may count toward a complete evaluation when it passed over such a gap. (b) The `B2` volatility window: whether each of its 14 returns must cover exactly one session. (c) Under `W-strict` only: what happens to an open position at a decision whose band cannot be formed |
> | Recommended default, part (a) | `W-substitute` for the band window, limited to verified market facts: an early close, a verified halt, a verified no-trade minute. Each is passed over, flagged, with the source dates recorded. `W-strict` is reported beside it as the pre-declared sensitivity. A data gap, an unclassified gap or an invalid price in either window is never passed over. After a recovery attempt the session has no recorded return, except a `B2` session whose volatility alone is unresolved and in which no position is opened. Code files keep the code's literal behaviour; a session whose literal inputs include such a gap counts as unpriced. A session whose window would need data from before the declared start of the history is a warm-up session, outside the evaluated sample |
> | Recommended default, part (b) | `V-consecutive`: the 15 calendar sessions immediately before the session, 14 returns, each between two consecutive sessions. A close absent on verified evidence makes the volatility undefined by rule: no `B2` trade that session, zero return. A close missing by data gap makes it unknown, as in part (a). No session is passed over in this window `[U1]` |
> | Recommended default, part (c) | `exit`: the open position is closed by an ordinary closing order at that decision and nothing is opened. It applies to the `W-strict` sensitivity only. The result of record is not affected, because `W-substitute` never leaves a band undefined by a market fact `[U2]` |
> | Alternatives, part (a) | (1) `W-strict` as the default: closer to a literal reading of "previous 14 days". After every early close it then has no band at the five decisions from 13:30 on, for 14 sessions, and the trade list moves away from what the authors' code does. What the file does at those decisions is part (c). (2) Pass over data gaps in every file, as the code does: gives a figure for every session, hides the gap, and contradicts the defaults of H-13 and H-15. Not recommended. (3) Give a verified halt or no-trade minute in the window a carried price: consistent with §2.6, but it matches neither the code nor a literal reading. Not registered |
> | Alternatives, part (b) | (1) `V-span`, the revision 6 text: pass over a session with no close and use the return across it, unadjusted. It keeps the file trading, and it enters a return that covers two sessions among returns that cover one. It is what the code's arithmetic does on a file that lacks a day. (2) `V-scaled`: the same, with that return divided by the square root of the sessions it covers. It needs an assumption the paper does not make and is no longer the paper's formula. (3) Either of these as a registered sensitivity beside the default. Each is one more trial |
> | Alternatives, part (c) | (1) `hold`: no order at that decision, no stop check, and the position stays until the next decision that has a band or until the close. It keeps exposure through decisions at which the paper's stop would have been checked. (2) Run `exit` and `hold` as two `W-strict` sensitivities. One more trial for each B file. (3) Close only when price is beyond VWAP, otherwise hold. Defined for `B1-paper` only; not registered |
> | Consequence of the defaults | One unrecovered gap at a decision bar leaves 14 sessions unpriced. One in a session's last regular bar leaves up to 15 `B2` sessions unpriced: those in which a position is opened. With H-13, any of these makes the evaluation incomplete, and with H-17 the sessions after the first of them have no recorded return either. On a history held from one vendor only, such as 2007 to 2015 under H-03, no gap can be recovered. Under part (b), a session in which SPY did not print at all would leave a `B2` file without a trade for 15 sessions, each a zero. Under part (c), the `W-strict` sensitivity ends positions at 13:30 on the 14 sessions after every early close |
> | PA-7 | (a) `W-substitute` for verified market facts, flagged; `W-strict` as sensitivity; no recorded return for a data gap in either window; code files literal with an input status. (b) `V-consecutive`. (c) `exit`. Not approved |
> | **Question (a)** | **Do you accept `W-substitute` limited to verified market facts as the default for the band window, with `W-strict` reported beside it; no recorded return when an unrecovered data gap sits in a window that a decision depends on; and a code file's literal figure not counting toward a complete evaluation in that case?** |
> | **Question (b)** | **Should every return in the `B2` volatility window cover exactly one session, so that a session with no close on verified evidence means no `B2` trade for the next 15 sessions; or do you want returns that span the missing session, unadjusted or scaled?** |
> | **Question (c)** | **Under the `W-strict` sensitivity, when a position is open at a decision whose band cannot be formed, should the file close it, hold it without a stop check until a decision that has a band, or should both be run?** |

> | Added in revision 7 | Under the alternative `strict`, a last bar missing with a verified cause leaves that session with no close. With `V-consecutive` (H-07 part b) a `B2` file then does not trade for the next 15 sessions. Under `carry_verified` the carried close is a value and the volatility window is not affected `[U1]` |

DEC, the list of decisions and when each is needed:

> | Rank | Decision | Why it ranks here |
> |---|---|---|
> | 17 | H-17 Account equity after an unpriced session | Decides what every later session of a run is sized from, in both strategies. With H-13 it decides how much of an incomplete evaluation can be described at all. Ranked last only because it was added last; it is needed at S0 `[U3]` |
>
> | Needed before | Decisions |
> |---|---|
> | Specifications are finalised and fixtures written (gate S0) | H-06, H-07 (three parts), H-17, the structure of H-08 `[U1]` `[U2]` `[U3]` |

CHECK:

> | # | Item | Who | Blocked by |
> |---|---|---|---|
> | 1.2 | Answer H-07, all three parts: the band window and what a data gap in either window does; the `B2` volatility window; an open position at a `W-strict` decision with no band `[Q1]` `[U1]` `[U2]` | You | — |
> | 1.7 | Answer H-17 (account equity after a session with no recorded return; whether the fixed-reference companion is registered) `[U3]` | You | — |
> | 1.5 | Record the answers to 1.1–1.3 and 1.7 in a dated decisions file (gate S0) | Assistant | 1.1–1.3, 1.7 |
>
> Items 3.1 to 3.6 all stand behind item 1.5, and so behind H-17 as well as H-06, H-07 and the H-08 structure. The equity rule is part of every spec file (3.1), of the fixture set (3.3), of both engines (3.4, 3.5) and of the causality assertions (3.6) `[U3]`.

REPORT:

> | File | Contents |
> |---|---|
> | `FINAL_USER_DECISIONS.md` | H-01 to H-17 with defaults and exact questions `[J4]` `[K3]` `[P1]` `[P2]` `[U3]`. H-07 was rewritten in revision 6 `[Q1]` and divided into three parts in revision 7 `[U1]` `[U2]` |
> | `FINAL_CORRECTION_ADDENDUM_R7.md` | Revision 7, 27 December 2026: the `B2` volatility window on consecutive sessions, an open position under `W-strict`, account equity after an unpriced session, and the verified index table for the code's first days, with fixtures, a consistency check, and the remaining decisions |

---

## 9. Files changed

| File | What changed and why |
|---|---|
| `FINAL_STRATEGY_SPEC_REGISTER.md` | New §0.3 (U3). §0: the `A` row. §2.3 and §2.6: one pointer each. §4.3: the daily-return sentence. §4.4: F-B10 rewritten, F-B11 added. §4.5: the scope of `window_rule`, one bullet replaced, the new no-band block, one reach sentence, the recorded fields (U1, U2, U3). §4.9: the return definition, the rule block replacing "The two settings", the reach paragraph, one warm-up bullet (U1). §4.10: one row and one sentence in the code table, the index table, the code-line table, the language table, rule item 7 (U3, U4). §6: the gate sentence, which now also names the H-08 structure, items 3 and 18, new items 19 to 21. §4.5: one sentence on warm-up corrected |
| `FINAL_VALIDATION_PROTOCOL.md` | §1: the S0 row and four gate notes. §2: nineteen new fixture specifications (A-44 to A-50, B-46 to B-57) and seven reworded (B-9, B-11, B-33, B-35, B-36, B-38, B-39). §3: assertions 16 and 17 extended, 19 and 20 added, one perturbation test. §5 and §6: the grid rows naming the window settings. §7: one clarifying line. §8.1: the unit. §8.4: one bullet. §8.5: three sentences and one new paragraph |
| `FINAL_ARCHITECTURE_AND_THREAT_MODEL.md` | §6 only: `equity_status` added; `vol_window_status` loses `substituted`; `vol_window_source_dates` and `window_source_dates` extended; three flags added; one sentence on the trial ledger |
| `FINAL_USER_DECISIONS.md` | H-07 divided into three parts with three questions. New H-17. One row added to H-13 and to H-16. The count, the rank table, the needed-before table and the settled list |
| `FINAL_PREIMPLEMENTATION_CHECKLIST.md` | Item 1.2 reworded, new item 1.7, item 1.5 now waits on it, one note on Stage 3 |
| `FINAL_DATA_AND_LICENCE_DECISION.md` | §2: the conditions on the 9 April 2007 start, the effect of a verified absence on each window and on the code files, and the reach of an unrecoverable gap through equity |
| `FINAL_RECONCILIATION_REPORT.md` | Header note, the verdict's list of decisions, two rows in the file table, one stale cell in the Issue 5 table. The verdict is unchanged: not ready for freeze |
| `FINAL_CHANGELOG.md` | Section U, rows U1 to U4 |
| `FINAL_SUPPORTING_FILES_COMBINED.md` | Rebuilt from the seven supporting files |
| `FINAL_CORRECTION_ADDENDUM_R6.md` | One paragraph at the top pointing to this file. Its text is otherwise unchanged; the untouched copy is in `revision_6_2026-12-27/` |
| `README.md` (top folder) | Tree, reading order and the files-to-send row |
| `revision_6_2026-12-27/` | New folder: the package as it stood at revision 6 |

Not changed: folders 01 to 05, the seven earlier copies, and addenda 1 to 5.

---

## 10. Cross-document consistency check

Run by script over the report and the seven supporting files after the last edit.

| # | Check | Result | Detail |
|---|---|---|---|
| 1 | U1. SPEC §4.9 gives the `B2` volatility window its own rule, `V-consecutive`: the 15 calendar sessions before the session, 14 returns, each between two consecutive sessions. A close absent on verified evidence gives volatility undefined by rule; a data-gap close gives unknown volatility. No passage still lets a session be passed over in this window, and the band window keeps `W-substitute` | Pass | 23 statements agree; 0 stale lines |
| 2 | U2. What a `W-strict` file does with an open position at a decision with no band is a stated fill-in (F-B11) with a parameter, `strict_undefined_action`. `exit` and `hold` are each defined for a flat, long and short file and for later decisions. Both are labelled assumptions; the result of record is not affected; the word "flat" no longer carries the rule | Pass | 19 statements agree |
| 3 | U3. SPEC §0.3 defines account equity after a session with no recorded return: `unknown` from the next session to the end of the run; never carried, reset or estimated; no share count, dollar result or return formed, except a zero where no position would be opened at any equity. The companion `fre` is listed and not registered. VAL, ARCH and DEC carry the same rule | Pass | 29 statements agree; 0 lines carry stale equity |
| 4 | U4. The index table of SPEC §4.10 follows from the loop bounds and slices quoted under it, recomputed here on day indices alone: both listings first trade on day 15 with a 13-observation band, size at 4× on days 15 and 16, and form volatility from day 17 (Python: 14 returns, days 2 to 15; MATLAB: 15 returns, days 2 to 16). No count of revision 6 changed | Pass | 15 statements agree |
| 5 | The warm-up start is unchanged and conditional: Monday 9 April 2007 is the 16th session before 1 May 2007 (recomputed here with 6 April closed), given the first evaluated session, the calendar used, and no further verified absence or unrecovered gap in those 16 sessions | Pass | 7 statements agree |
| 6 | There are seventeen decisions and none is approved. H-07 has three parts with a default, alternatives and a question each. H-17 is new, with two questions. H-13 and H-16 gained one row each. H-01 to H-06, H-08 to H-12, H-14 and H-15 are word for word as revision 6. No line calls any pending rule approved | Pass | 16 statements agree; 0 lines call them approved |
| 7 | Gate S0 now needs H-06, H-07 (three parts), H-17 and the H-08 structure, and VAL, DEC, CHECK, SPEC §6 and REPORT §1 say so in the same terms. No line keeps the earlier list. Every other gate row and prerequisite is as in revision 6. No line declares S0 passed, Phase S ready or the design ready for freeze | Pass | 9 statements agree; 0 lines with the earlier list; other gates unchanged |
| 8 | Accepted text is word for word as in revision 6: all of Strategy A (SPEC §1, §2.1 to §2.5; §2.3 and §2.6 gained one pointer each), §2.7, §3, §4.1, §4.2, the sizing table of §4.3, §4.4 but for two fill-in rows, the observation statuses, settings table, unresolved-window and recovery text of §4.5, §4.6 to §4.8, the three calculations and the unresolved-volatility rule of §4.9, rule items 1 to 6 of §4.10, §5; VAL §4, §7 but for one added line, §8.2, §8.3, the classes of §8.5, §9, §10, assertions 1 to 15 and 18, and every earlier fixture but B-9, B-11, B-33, B-35, B-36, B-38 and B-39 | Pass | 28 passages identical |
| 9 | No passage enters a zero for an unknown outcome. The only zeros beside an unknown figure are the stated cases in which no position is opened and the result is zero at any share count. The new sections set no threshold or tolerance; the two percentages in §4.9 are arithmetic under a stated assumption | Pass | 0 exceptions; 0 thresholds; 0 loose phrases |
| 10 | Fixture numbers are unique, every fixture cited anywhere exists, and the fixtures the review asked for are present: the volatility window under the default (verified absence, data gap, the multi-session return, closes and intervals, recovery, paper and executable), an open position under `W-strict`, and each equity state transition | Pass | 108 fixtures, 19 new; 0 duplicates; 0 dangling references; 13 required cases present |
| 11 | Every flag, ledger field and parameter used by SPEC or VAL exists in ARCH §6, including `equity_status`, the three new flags and the three new parameters | Pass | 23 flags and 17 fields present; 0 undeclared |
| 12 | Every section cited by number exists in the file it names, including the new SPEC §0.3, and SPEC §6 lists items 1 to 21 | Pass | all section references resolve |
| 13 | Changes since revision 6 fall only in the sections this pass names. No line changed in SPEC §0.1, §0.2, §1, §2.1, §2.2, §2.4, §2.5, §2.7, §3, §4.1, §4.2, §4.6, §4.7, §4.8 or §5, in VAL §4, §8.2, §8.3, §9 or §10, or in ARCH outside §6 | Pass | see the table of sections touched |
| 14 | Every table row has the same number of columns as its header | Pass | 9 files; 0 mismatches |
| 15 | The combined file contains each of the seven supporting files word for word | Pass | 7 of 7 |
| 16 | Folders 01 to 05 and the seven earlier copies (26 December, revisions 1 to 6) were not modified. The revision 6 copy matches the published revision 6 byte for byte. Addenda 1 to 5 are untouched, and the revision 6 addendum gained one pointer paragraph and nothing else | Pass | 112 files, none modified; matches the published copy |
| 17 | The counts in the new text follow from the definitions, recomputed here: 15 sessions for a missing close under `V-consecutive`, the ranges of B-38 and B-47, the 15/14 variance ratio with its 3.5% and 3.4%, and five decisions on 14 sessions after an early close | Pass | 8 figures agree |
| 18 | Every live file carries the revision 7 note; the changelog, the report and the folder index name the new addendum; the revision 6 copy exists; only tags U1 to U4 are used | Pass | 7 statements agree |
| 19 | The corrections made after the independent read are present in every file they touch: the paper-file fixture, the scope of the equity state under `fre` and in code files, the first session of a run, the precedence of a verified no-trade rule, the reach through equity in VAL and DATA, the gate sentence of SPEC §6, the header notes, and the reworded fixtures | Pass | 23 statements agree |

| File | Lines changed since revision 6 | Sections touched |
|---|---|---|
| REPORT | 6 | (header); 1. Verdict; Issue 5 — Strategy B, paper against Python and MATLAB |
| SPEC | 171 | (header); 0. Conventions; 0.3 Account equity after a session with no recorded return `[U3]`; 2.3 Sizing and order rules (`A1-exec`; `A2-exec` repeats them on TQQQ); 2.6 A missing bar while a position is open, or at a decision `[K3]`; 4.3 Sizing; 4.4 Paper against code, point by point; 4.5 The 14-session window when a value is missing `[Q1]`; 4.9 The daily-volatility window of `B2` `[Q2]`; 4.10 Code files: the literal result and the status of its inputs `[Q3]`; 6. Unresolved before any spec can be frozen |
| VAL | 56 | (header); 1. Gates; 2. Synthetic fixtures; 3. Causality tests and the event ledger; 5. Cost and execution stress; 6. Parameter neighbourhood; 7. Breakdowns, concentration, capacity; 8.1 Unit and estimators; 8.4 Trial accounting; 8.5 Sessions with no recorded return `[J3]` `[K1]` |
| ARCH | 8 | (header); 6. Event ledger |
| DEC | 38 | (header); Order of consequence; H-07 — The window rule for Strategy B when a value is missing · NOT APPROVED; H-13 — Sessions with no recorded return · NOT APPROVED; H-16 — Strategy B's previous-session close when the bar is missing (F-B9) · NOT APPROVED; H-17 — Account equity after a session with no recorded return (F-X1) · NOT APPROVED; Not decisions — settled unless you object |
| CHECK | 7 | (header); Stage 1 — Decisions that unblock synthetic work `[C4]`; Stage 3 — Possible with no market data at all (Phase S) |
| DATA | 4 | (header); 2. What the project needs from a source |

The addendum itself: 256 quoted lines, each found word for word in the file it is attributed to.

**What this check does and does not show.** It shows that the documents say the same thing in every place, that the index table follows from the code lines quoted under it, that the counts follow from the definitions, that accepted text did not move, and that nothing is called approved. It does not show that the rules are right. Their support is in §2 to §6: the paper's formula, the code lines, the language documentation, and reasoning from them.

**Independent read before issue.** Because agreement between documents proves nothing about a rule, the revised files were given cold to a second reviewer with no access to my reasoning, with instructions to look for contradictions, rules that two readers could implement differently, uncovered cases and wrong arithmetic. It also fetched both public code pages and compared the quoted lines.

What it confirmed:
- Every row of the index table against the quoted lines, and the quoted lines against the two pages. No off-by-one was found.
- Every count and range: 14 returns from 15 closes, 15 from 16, 14 ending at `t − 2`; the reach of 15 sessions under `V-consecutive`; `t − 3` to `t + 11` in B-38; the 15/14 ratio; the four April 2007 dates.
- The order of the status tests in `V-consecutive`, and that no path remains for a multi-session return into a paper or `-exec` file.
- That the equity state cannot return to `known` inside a run, and that no passage approves a decision or claims anything was run.

What it found, checked against the text and corrected in the passages quoted above:
- **The equity state was undefined for the companion `fre` and wrong for code files.** The state table and assertion 19 are now scoped to the compounding run, with the code file's literal figures excepted.
- **"The first session of a run" was not defined.** Two readers could start equity at different sessions. It is now the first session of the manifest's date range; earlier sessions feed windows only.
- **No precedence was stated** between a verified no-trade rule and a data gap in the same session. Under the equity rule the two outcomes differ for the whole remaining run. For undefined `B2` volatility the verified rule decides, by the principle already in SPEC §2.7 (fixture B-57).
- **Fixture A-44 assumed a case a paper file cannot have.** It is split by file.
- **Three unchanged passages had become false:** fixture B-33 ("the 15th is priced"), the second-vendor row of DATA §2, and VAL §7, whose non-compounded figure could be read as the companion analysis. Each is corrected or clarified.
- **The gate sentence of SPEC §6 omitted the H-08 structure.** This predates revision 7. It is added.
- **Two header notes** had been moved from the revision 6 line to the revision 7 line. Restored.
- **DATA §2:** the statement that a verified-absent close does not move the start was true only of paper and `-exec` files, and the band statement was loose. Both are corrected, with 5 April 2007 for the `B2` code files.
- **Smaller points:** the flag at a flat decision; an overstated sentence that `W-substitute` "always forms a band"; which record decides whether a day is a session; where the three new parameters are stored; the perturbation test, which now changes `A_0`; the descriptive figures, which no longer include the zeros recorded after the status change; rule 3's list; four fixture rows reworded; four fixtures added (A-48 to A-50, B-57); the changelog's location columns; one stale cell in the report.
- **A point about framing, which matters for H-17.** By the sizing formulas a session's return does not depend on equity except through share rounding. The companion's daily returns would therefore be close to the compounding file's; what differs is the dollar path. The text now says so. I had described the companion only as "a different simulation", which was true and one-sided.

Left as they are, and known:
- Fixture A-41 records no return when one opening bar is absent on verified evidence and another by data gap. That is the opposite precedence to B-57. It is accepted text of revision 5 and outside this pass. It is not a contradiction in outcome, because the two rules cover different inputs, but the asymmetry is real and you may want it reviewed.
- A closing order still working from an earlier decision, and a missing decision bar in a paper B file, have one sentence each or none; the second predates revision 7.
- The ledger is described as one row per input and per order; `equity_status` is recorded once per session, like the window statuses. No separate session-row schema is drawn.
- No fixture yet covers a session that is both a warm-up session and has a gap.

The corrected text was not read cold a second time. The script checks that it is consistent; it does not show that no further gap of this kind remains.

---

## 11. Remaining user decisions

None of these is answered. A provisional planning assumption exists for each so that drafting can proceed. It is not an approval.

| # | Decision | Needed before | Status |
|---|---|---|---|
| H-01 | Data-rights route, before any download | Any real data (R0) | Open |
| H-02 | Primary source for Strategy A (QQQ, TQQQ; 2016 onward) | Any real data (R0) | Open |
| H-03 | Strategy B history | Any real data (R0) | Open |
| H-04 | Quote or trade data | Any real data (R0) | Open |
| H-05 | Broker and margin | The cost and margin grid (R4) | Open |
| H-06 | Which Strategy B signal is evaluated | Specifications and fixtures (S0) | Open |
| H-07 | The window rule for Strategy B when a value is missing | Specifications and fixtures (S0) | Open. Not approved. Divided into three parts in revision 7 |
| H-08 | Economic hurdle, cost range and horizon | Structure: S0. Numbers: statistics (R7) | Open |
| H-09 | Run zone | The run zone (S6, then R1) | Open |
| H-10 | Output tier, and your Claude plan | Any real data (R0) | Open |
| H-11 | Order lifetime when a fill-reference bar is missing (F-AX3) | The first `-exec` run on real data (R4) | Open. Not approved |
| H-12 | Result of record for a verified no-trade minute | The first `-exec` run on real data (R4) | Open. Not approved |
| H-13 | Sessions with no recorded return | The first `-exec` run on real data (R4) | Open. Not approved. One row added in revision 7 (the interaction with H-17) |
| H-14 | A missing bar while a position is open (F-AX4, F-BX1) | The first `-exec` run on real data (R4) | Open. Not approved |
| H-15 | How a day with a missing opening bar is recorded (F-AX5, F-BX2) | The first run of any file on real data (R3) | Open. Not approved |
| H-16 | Strategy B's previous-session close when the bar is missing (F-B9) | The first run of any file on real data (R3) | Open. Not approved. One row added in revision 7 (the effect of `strict` on the volatility window) |
| H-17 | Account equity after a session with no recorded return (F-X1) | Specifications and fixtures (S0) | Open. Not approved. New in revision 7 |

**What H-07 now asks.** Three questions, each answered on its own:
1. Part (a), the band window. The revision 6 question, unchanged: `W-substitute` limited to verified market facts as the default, `W-strict` beside it; no recorded return when an unrecovered data gap sits in a window a decision depends on; a code file's literal figure not counting toward a complete evaluation in that case.
2. Part (b), the `B2` volatility window. Every return covers exactly one session (`V-consecutive`, recommended), or returns span a missing session, unadjusted or scaled.
3. Part (c), the `W-strict` sensitivity only. An open position at a decision with no band is closed (`exit`, recommended), held without a stop check (`hold`), or both are run.

**What H-17 asks.** Two questions:
1. Whether account equity is unknown from the first unpriced session to the end of the run, with nothing carried, reset or estimated (recommended).
2. Whether a fixed-reference-equity companion analysis is registered beside each file. I recommend registering it, because without it nothing after the first unrecovered gap can be described in return terms. It is one more trial for each file and is never the original strategy's result.

Open items that are not decisions of yours but are still open: SPEC §6 items 5 to 9, 11, 17 and 21; the vendor and broker questions in the checklist.

---

## 12. Gates still blocked

| Gate | Blocked by | Why |
|---|---|---|
| S0, specification decisions recorded | H-06, H-07 (three parts), H-17, the H-08 structure | None is answered |
| S1, spec drafts reviewed | S0 | A spec file cannot be hashed while its window rules, its equity rule and its signal reading are provisional |
| S2, fixtures written | S0 | Fixtures are written from frozen spec text. The nineteen new rows are specifications, not fixture files |
| S3, S4, S5 | S2, and so H-17 | No engine exists, and none is complete without the equity rule |
| S6, run-zone prototype | H-09 | Unanswered |
| R0 onward, anything with real data | H-01 to H-04, H-10; vendor answers in writing; the run zone | No source is cleared for use |
| R2, data audit | An official exchange calendar with early closes; an official source of halt records; each vendor's convention for a minute with no trade | None has been identified or read |
| R3, first run of any file | H-15, H-16 | Not approved |
| R4, first `-exec` run | H-05, H-11 to H-14 | Not approved |

Phase S is not declared ready and S0 is not passed.

---

## 13. What is documentation only

Everything.

| | Status |
|---|---|
| The rules of SPEC §0.3, §4.5, §4.9 and §4.10 | Written text. Not implemented |
| The fixtures of VAL §2, all 108 rows | Specifications. No fixture file exists. None has been executed |
| The assertions and tests of VAL §3 | Specifications. No test exists |
| The engine, the second implementation, the run zone | Do not exist |
| Market data | None obtained. No vendor contacted |
| The index table of §6 | A static reading of printed code, with index arithmetic. The listings were not run |
| The arithmetic in §3.1 | Invented numbers and a variance identity. Not a backtest and not evidence about SPY |
| The consistency check of §10 | A script that reads the documents and compares text and counts. It is the only thing that was executed in this pass, with the scripts that applied the edits |
| Decisions H-01 to H-17 | None approved |

---

## 14. What was not changed

Every Strategy A trading rule. The band formulas and the position rules of SPEC §4.2. The sizing formulas of §4.3. The timing and fill rules of §4.6. The gap classes and every result of record in §2.5, §2.6 and §2.7. Every case of the previous-close rule in §4.8. The observation statuses, the two settings of `window_rule`, the unresolved-window rule and the recovery rule of §4.5. The three volatility calculations and their counts, and the unresolved-volatility rule, of §4.9. Rule items 1 to 6 of §4.10. The completeness classes of VAL §8.5. The cost model and the margin scenarios. Every vendor and licence finding. The warm-up dates. Decisions H-01 to H-06, H-08 to H-12, H-14 and H-15.
