# FINAL_CORRECTION_ADDENDUM_R6.md

**Revision 6 of the final reconciliation package.** Prepared 27 December 2026.

**Later revision.** `FINAL_CORRECTION_ADDENDUM_R7.md` (revision 7, the same day) changes three things in this file. The daily-volatility window of `B2` no longer follows `window_rule`: it uses 14 returns between consecutive sessions and passes over nothing (§4 here). What a `W-strict` file does with an open position at a decision with no band is now a stated rule with a parameter (§3 here). Account equity after an unpriced session, left open as item 18, now has a rule and its own decision, H-17. Where the two files differ, revision 7 governs.

This pass resolves the one known blocker left by revision 5, item 16 of SPEC §6: how Strategy B's two historical windows treat a missing value. It also examines each `B2` volatility calculation separately, calculates the history needed before the sample, and reviews case 5 of the previous-close rule. It was a document and specification task only: no engine code, no fixture files, no fixture runs, no tests, no backtests, no market data, no vendor contact, no purchase. Nothing in the package claims that either strategy is profitable or executable. Nothing in it is approved.

How to read this file:
- The five corrections have tags `Q1` to `Q5`. The same tag marks every changed passage inside the final files. Q matches the changelog section for this revision. The tags are unrelated to fixture `A-Q1`.
- A quoted block is revised text, word for word as it now stands in the named file. The blocks were cut from the files by script.
- This file adds to the five earlier addenda. Where they differ, this one governs.
- Revision 5 is kept in `revision_5_2026-12-27/`. Earlier copies are in `revision_4_2026-12-27/` back to `revision_1_2026-12-27/`, and `as_issued_2026-12-26/`.
- File short names: SPEC, VAL, CHECK, DEC, ARCH, DATA, REPORT, as in `FINAL_CHANGELOG.md`.
- Unlike revision 5, this pass read sources again: the SPY paper and both public code listings. §2 says what was read and how far each reading can be trusted.

---

## 1. Verdict

**Is the package ready for specification freeze? No.**

| | |
|---|---|
| Resolved in this pass, as drafted rules | Item 16: both windows now have a deterministic rule that separates a market fact from a data gap (Q1, Q2). Each `B2` calculation is specified on its own (Q2). The code files keep their literal behaviour without that behaviour counting as a complete evaluation (Q3). The warm-up is calculated and the data document corrected (Q4). Case 5 of the previous-close rule is corrected (Q5) |
| Confirmed from the review | `W-substitute`, as revision 5 worded it, did pass over an unresolved data gap and take an older session with no record. The concern was right |
| Found in this pass and corrected | Revision 5 said the code uses "the bar stamped 15:59" and that its behaviour when that bar is absent was not verified. The code takes the last bar present on the previous day present in the file. That behaviour is itself the silent substitution the previous-close rule forbids (Q3) |
| Found in this pass and left open | No rule says what account equity is on the session after an unpriced session, yet share counts depend on it. It is now SPEC §6 item 18. I did not write a rule: it belongs with H-13 and is outside this pass |
| Not resolved | Seven of the sixteen decisions are marked not approved and none of the sixteen is answered. Gate S0 needs H-06, H-07 and the H-08 structure, and has none of them. Five source facts are not verified (§2) |
| What you can do next | Decide H-07. The rule it would approve is in §3 to §5 of this file |

**What the rule costs.** It is strict, and you should see the price before approving it.
- One unrecovered data gap at a decision bar leaves 14 sessions without a recorded return. One in a session's last regular bar leaves up to 15 `B2` sessions without one: those in which a position is opened.
- Under H-13 a single such session makes the evaluation incomplete, with no headline figure.
- On a history held from one vendor, with no second source on the same dates, no gap can be recovered. That describes 2007 to 2015 under the current data plan. A full-sample Strategy B evaluation there is likely to be classed incomplete unless that vendor's file has no gap at all in the bars the rule reads.
- The alternative that avoids this, passing over gaps as the code does, hides exactly the failure the review asked not to hide. I do not recommend it. It is listed under H-07 so the choice is visible.

---

## 2. Evidence

### 2.1 What was read in this pass

| # | Source | Type | Document date | Read | Status |
|---|---|---|---|---|---|
| 1 | SPY paper, SSRN 4824172, <https://papers.ssrn.com/sol3/papers.cfm?abstract_id=4824172>. The PDF held in folder 01 | Paper | Version 22 September 2025 | 27 December 2026. Text of pp.6, 7, 15 and 31 extracted from the local PDF and read by me | DIRECT. The earlier passes viewed the rendered pages; this pass read the extracted text, in which the formulas' indices and divisors are legible |
| 2 | Python listing printed in the authors' article, <https://concretumgroup.com/python-backtesting-beat-the-market-an-effective-intraday-momentum-strategy-for-the-sp500-etf-spy/> | Public code | Published 23 May 2024, modified 29 October 2024, as recorded in the High pass | 27 December 2026, by a research helper, which returned the lines quoted in SPEC §4.9 and §4.10 | AGENT. It agrees with the High pass's own reading of the notebook file on every point both cover. The article listing and the notebook file were not compared line by line |
| 3 | MATLAB listing printed in the authors' article, <https://concretumgroup.com/backtesting-riding-intraday-trends-in-us-markets-using-matlab/> | Public code | Published 13 May 2024, modified 1 June 2024, as recorded in the High pass | 27 December 2026, by a research helper. Read word for word through the back-test loop; the reporting section after it was not relied on | AGENT |
| 4 | NASD Notice to Members 06-73, "2007 Trade Date — Settlement Date Schedule", <https://www.finra.org/rules-guidance/notices/06-73> | Regulator notice | Published 29 December 2006; updated October 2007 for two later holidays | 27 December 2026, by a research helper. The Good Friday line was also returned by a separate search | AGENT |

Not used as evidence: a secondary web page listing 2007 early closes. It was not checked against the exchange.

### 2.2 Evidence table

| Claim | Label | Basis |
|---|---|---|
| The band averages the move at the same time of day over the previous 14 days. The paper gives no rule for a missing value | DIRECT | Paper p.6 |
| `σ` for sizing uses the 14 daily returns `ret[t−1]` to `ret[t−14]` with divisor 13. The paper does not define `ret` | DIRECT | Paper p.15 |
| The data period is May 2007 to April 2024, from IQFeed. A return is reported for May 2007 | DIRECT | Paper pp.6, 31 |
| Both code listings build their day list from dates present in the data and keep no calendar | AGENT | Sources 2, 3 |
| Both take a day's close, and the previous close, from the last bar present that day | AGENT; DIRECT in the High pass for the Python daily return | Sources 2, 3 |
| Both form the band window from rows that exist, 14 rows with a one-row lag | AGENT; DIRECT in the High pass for Python | Sources 2, 3 |
| Python: 14 returns ending at `t − 2`, divisor 13. MATLAB: 15 returns ending at `t − 1`, divisor 14 | AGENT; DIRECT in the High pass | Sources 2, 3 |
| Undefined volatility sizes at 4× in both listings | AGENT; DIRECT in the High pass for Python | Sources 2, 3 |
| No 2007 closure falls between 9 April and 25 May; Good Friday was 6 April | AGENT | Source 4 |
| The code cannot tell a halt, an empty minute and a data gap apart | INFERENCE | From the lines above: it holds no calendar, no halt record and no gap table. Nothing was run |
| In the code an absent bar or day never produces undefined volatility; it produces a different number. A value that is not finite in a kept row would produce it; whether the loaders drop such rows is not verified. The 4× branch is reached only on the 15th and 16th days of a data file | INFERENCE | From the loop bounds, the guards and the unset first return. It also rests on how `std`, `min` and `rolling` treat missing values in each language, taken from my knowledge of the languages and not read from their documentation in this pass |
| The warm-up dates in §6 | INFERENCE | Arithmetic on the window lengths and source 4; recomputed by the check script |
| Every rule in SPEC §4.5, §4.9, §4.10 and case 5 of §4.8 | FILL-IN | My design. No source states them |
| How the authors' own run handled missing bars | NOT VERIFIED | Their MATLAB run on IQFeed data is not public |
| Whether 1 May 2007 is the first session the paper trades or the first session of its data | NOT VERIFIED | The paper does not say |
| Early closes, for any year of the sample, from the exchange's own record | NOT VERIFIED | No exchange calendar has been read |
| Whether the notebook file and the article listing are identical today | NOT VERIFIED | Not compared in this pass |
| The third public implementation (Alpaca data) on these points | NOT VERIFIED | Not read again in this pass |
| Which window setting is the default; whether a data gap in a window leaves the session unpriced; whether a code file's literal result may count | USER DECISION | H-07 |
| Whether both B signal readings are evaluated; the structure of the economic hurdle | USER DECISION | H-06, H-08 |
| The previous-close rule, case 5 included; the record for a missing opening bar; sessions with no recorded return | USER DECISION | H-16, H-15, H-13 |
| Whether to obtain 2007 to 2015 history at all | USER DECISION | H-03 |

---

## 3. Q1 — the 14-session window

**Finding.** Revision 5 defined `W-substitute` as "the 14 most recent sessions that contain the minute". Whether a session contains a minute was tested on the data held. A session whose bar is missing because the vendor lost it does not contain the minute either. It was passed over exactly like a half-day, and an older session filled the slot with no record. `W-strict` had the mirror defect: it gave "band undefined, no position" for a data gap, which records a known flat outcome where the true outcome is unknown.

**The recommended rule, in short.**
- Each observation gets one of six statuses, tested in a fixed order: three kinds of verified market fact, two kinds of unknown, or a value.
- `W-substitute` passes over a verified market fact and takes the next older session. It never passes over an unknown observation. An unknown one stops the scan, and the session has no recorded return.
- `W-strict` uses the 14 calendar sessions before `t` and nothing else. A verified market fact among them gives a flat decision, which is a known outcome. Otherwise an unknown observation gives no recorded return.
- Recovery from the second source is attempted first, for every gap, before any run, warm-up sessions included.
- Every run declares the first session of its data, `history_start`, before the data audit. A session whose window would need data from before it is a warm-up session: no order, and outside the evaluated sample. It is not a zero and not an unpriced session.

**Three choices in it that are mine, not the sources'.**
1. A verified early close, halt and no-trade minute are all treated as an absent observation. None is given a carried price. This follows what the code does when its data is complete. It differs from SPEC §2.6 and §4.8, which carry the last traded price inside one session. The difference is deliberate and stated in the section; a carried-price window would match neither the code nor a literal reading of the paper.
2. Under `W-strict` a verified absence decides the outcome even when another of the 14 observations is unknown, because the band would be undefined with complete data too.
3. An unresolved window at any one decision, the last included, leaves the whole session without a recorded return. I did not try to salvage sessions in which the unknown band "probably" would not have mattered. That would be an inference from prices, which the package forbids elsewhere.

SPEC §4.5, in full:

> ### 4.5 The 14-session window when a value is missing `[Q1]`
>
> Pending your decision H-07. Not approved. FILL-IN F-B2. With §4.9 and §4.10 it closes item 16 of §6. It applies to every paper and `-exec` B file. Code files follow §4.10.
>
> The paper says "previous 14 days" and nothing more (p.6). Revision 5 defined `W-substitute` as the 14 most recent sessions that contain the minute. A session with a data gap at that minute does not contain it either, so that wording passed over the gap and took an older session with no record. This section replaces it.
>
> **What the window reads.** `σ[t, m]` averages 14 observations `move[s, m] = | C[s, m] / Oday[s] − 1 |` (§4.1). Each needs two bars of session `s`: bar 09:30, which gives `Oday[s]`, and bar `m`. Paper and `-exec` files read `σ` only at the twelve decision bars, 09:59 to 15:29. Only those bars and bar 09:30 matter here.
>
> **Status of one observation.** Each pair `(s, m)` gets one status. It comes from the exchange calendar, the bars held after recovery, and the gap classes of §2.5. The rows are tested in this order and the first that applies decides.
>
> | # | Test | Status | Kind |
> |---|---|---|---|
> | 1 | Minute `m` is at or after `T_close` of session `s` | `absent_calendar` | Market fact |
> | 2 | Bar 09:30 of `s` is missing with class `G-halt` or `G-notrade` | `absent_halt` or `absent_notrade` | Market fact |
> | 3 | Bar `m` of `s` is missing with class `G-halt` or `G-notrade` | `absent_halt` or `absent_notrade` | Market fact |
> | 4 | Bar 09:30 of `s` is missing with class `G-data` or no class, or its open is invalid | `unknown` | Unknown |
> | 5 | Bar `m` of `s` is missing with class `G-data` or no class, or its close is invalid | `unknown` | Unknown |
> | 6 | Both bars exist with valid prices | `valid`, or `recovered` if either bar came from the second source | Value |
>
> - A verified absence in either bar is tested first. No system could then form the observation, whatever the other bar holds.
> - *Invalid* has the meaning of §4.8. No outlier test is applied.
> - A day that the exchange calendar does not list as a session takes no slot and has no status. That covers weekends, holidays and any closure the exchange announced, scheduled or not.
> - A missing minute is never given a carried price in the window. §2.6 and §4.8 carry the last traded price inside one session, where a decision or a close has to be formed. Here the public code, given complete data, has no row for a missing minute `m` and takes an older session (§4.10). For bar `m` the default follows the code. For bar 09:30 it does not: the code takes the first bar that exists as the day's open and keeps the session (§4.4). A carried-price window is not registered.
>
> **The start of the history.** Every run declares `history_start`, the first calendar session of the data it is given. It is written in the run manifest before the R2 audit and is not moved afterwards.
> - Sessions before `history_start` are outside the history. They have no status and are not `unknown`.
> - From `history_start` on, every calendar session is in the history and the table above applies to it. A session missing from the data on or after `history_start` is a gap like any other.
> - A window that cannot be filled from the history, even if every gap in it were recovered, has status `insufficient_history`. The tables below say exactly when.
>
> **The two settings.** Parameter `window_rule`. The default is `W-substitute`. `W-strict` is the pre-declared `sensitivity` for every paper and `-exec` B file, as before.
>
> | Setting | Rule | Window status |
> |---|---|---|
> | `W-substitute` | Scan the calendar sessions backward from `t − 1`. A value takes the next slot. A market-fact absence is passed over and recorded. An `unknown` observation stops the scan. The scan ends when 14 slots are filled | Tested in this order. `insufficient_history` if fewer than 14 observations between `history_start` and `t − 1` are values or `unknown`. `unresolved` if the scan stopped at an `unknown` observation. `substituted` if a session was passed over. `complete` otherwise |
> | `W-strict` | The 14 calendar sessions immediately before `t`, and no others. The band is defined only if all 14 are values | Tested in this order. `insufficient_history` if fewer than 14 calendar sessions lie between `history_start` and `t − 1`. `undefined_market_fact` if any of the 14 is a market-fact absence. `unresolved` if any is `unknown`. `complete` otherwise |
> | `W-partial` | Average what exists, minimum 13 | Not used; listed so it cannot appear later unregistered |
>
> - Under `W-substitute` an `unknown` observation is never passed over, and no older session is taken in its place. One that is older than the fourteenth slot is never reached and has no effect.
> - Under `W-strict` a verified market-fact absence decides the outcome even when another of the 14 is `unknown`. The band would be undefined with complete data too.
> - `undefined_market_fact` is a known outcome. At that decision the file is flat: an open position is closed by the ordinary closing order and no position is opened. Flag `band_undefined_market_fact`. The session is priced.
> - `insufficient_history` marks warm-up. A session in which any decision has that status is a warm-up session of that file. The file sends no order in it. The session is outside the file's evaluated sample: it enters no metric and is counted neither as priced nor as unpriced. A longer history would have formed the band, so a zero there would not be a fact about the market. The count that defines the status never falls as `t` advances, so a file that has left warm-up does not return to it. §4.9 gives the history each file needs.
>
> **An unresolved window.** `σ[t, m]` is unknown. A system holding the missing bar would have formed the band and may have traded on it. The decision that reads `σ[t, m]` cannot be evaluated, so the position's state from that decision is unknown, as in the `G-data` column of §2.6. Session `t` has no recorded return: `data_quality_unresolved`, `gap_context = band_window`. This holds whichever decision is affected, the last one included. It applies only where a decision of session `t` reads `σ[t, m]`. A session with no trading by a verified rule (§2.7, §4.8 case 5, F-B5 in §4.9), a warm-up session, and a decision bar at or after the session's own early close read no band and are not affected.
>
> **Recovery comes first.** Recovery from the second licensed source is done at R2 for every `G-data` gap in a regular session, before any strategy run and never by reference to a result (VAL §8.5). It covers the warm-up sessions before the sample as well as the sample. The window is formed on the table as it stands after recovery. A recovered bar is used only from an unadjusted series with its own bar-convention proof. A gap that cannot be recovered leaves the observation `unknown`.
>
> **How far one gap reaches.** One unrecovered `unknown` observation at decision bar `m` of session `s` leaves `σ[·, m]` unresolved for the 14 sessions after `s` under `W-substitute`, and for more than 14 if a market-fact absence falls among them. Under `W-strict` it is at most 14: a verified absence in the same window decides first. A data gap in bar 09:30 of `s` does this for all twelve decision bars. Each of those sessions that takes the decision is unpriced, and one of them makes the evaluation `incomplete` (VAL §8.5).
>
> **What is recorded.** At every decision: `window_rule`, `band_window_status`, the 14 source dates with the status and source of each, and every session passed over with its status (ARCH §6). The canonical data layer stores bars as delivered plus a table of missing bars; nothing is forward-filled there.

Other passages changed for Q1 (SPEC §4.1, §4.4, §2.7):

> - Which 14 sessions enter `σ[t, m]`, and what happens when one of them lacks a value, is in §4.5 `[Q1]`.

> | Point | Paper files | Code files |
> |---|---|---|
> | Missing minute in the window | By cause, §4.5 (FILL-IN F-B2) `[Q1]` | The next older row for that minute is used, whatever the cause, with no record (same lines; MATLAB the same). The session's inputs are audited under §4.10 `[Q3]` |

> | # | Point | Rule used |
> |---|---|---|
> | F-B2 | Value missing from the 14-session window | By cause; declared parameter `window_rule`, §4.5 `[Q1]` |

> **Windows built from earlier sessions `[Q1]` `[Q2]`.** Two Strategy B inputs are built from several earlier sessions: the 14-session window, now §4.5, and the daily-volatility window of `B2`, now §4.9. Both apply the principle above. A verified market fact in a window is handled by rule. A data gap in a window leaves the session unpriced, with the one exception of §4.9: a `B2` session in which no position is opened. Revision 5 left this open as item 16 of §6.

---

## 4. Q2 — the daily-volatility window, one calculation at a time

**Finding.** The register listed three calculations in the sizing table and then gave them one shared sentence for the daily return and one fill-in, F-B5, for "volatility undefined". F-B5 says no trade. Applied to a data gap that would record a zero-return no-trade day for an outcome that is unknown, which is the error revision 5 removed for opening bars.

**What each calculation uses.**

| | `B2-paper` and `B2-exec` | `B2-code-matlab` | `B2-code-py` |
|---|---|---|---|
| Returns | 14, `ret[t−1]` to `ret[t−14]` | 15, the 15 days before `t` in the file | 14, days 2 to 15 before `t` in the file |
| Closes needed | 15, sessions `t−1` to `t−15` | 16 | 15, the earliest 16 days back |
| Divisor | 13 | 14 | 13 |
| Days counted on | The exchange calendar | Days present in the file | Days present in the file |
| The close | The §4.8 close, with its seven cases | The last bar present that day | The last bar present that day |
| A close missing by verified market fact | By `window_rule`: passed over, or volatility undefined by rule and no trade | The code has no such concept. The day, or its last bar, is simply taken from what exists | The same |
| A close missing by data gap | Recovery first. Then volatility is unknown: no recorded return if a position would be opened | The code computes a figure from an earlier bar or an earlier day. The session is then unpriced under §4.10 | The same |
| Too little history | A warm-up session: no order, outside the evaluated sample | The code trades from the 15th day of the file | The same |
| Fallback | None. F-B5 (no trade) for volatility undefined by a verified absence only | 4×, on the 15th and 16th days of a file; by inference also while a kept row holds a close that is not finite | The same |

**Points to note.**
- An early close is not a missing value in this window. The session has a last regular bar and therefore a close.
- Volatility that is unknown does not always leave the session unpriced. If no decision of the session opens a position, the return is zero whatever the share count, and the session is priced. This is exact, not an approximation.
- The 4× fallback is not extended to any research file, and no file applies it because of a data-quality failure. In the code it is reached at the start of a file and, by inference, when a kept row holds a close that is not a finite number.
- One setting, `window_rule`, governs both windows. You could ask for them to be split. I saw no reason to add a second parameter.

SPEC §4.9, the rule:

> ### 4.9 The daily-volatility window of `B2` `[Q2]`
>
> Pending your decision H-07. Not approved. FILL-IN F-B10. F-B5 is kept for volatility that is undefined by rule. It applies to `B2-paper` and both `B2-exec` files. Code files follow §4.10.
>
> **Three calculations, kept apart.**
>
> | File | Daily returns used for session `t` | Closes needed | Divisor | Evidence |
> |---|---|---|---|---|
> | `B2-paper`, `B2-exec.text`, `B2-exec.code` | 14: `ret[t−1]` to `ret[t−14]` | 15: sessions `t−1` to `t−15` | 13 | p.15, DIRECT |
> | `B2-code-matlab` | 15: the 15 days before `t` in the file | 16: the 16 days before `t` in the file | 14 | `std(spy_return(d-15:d-1))` under `d > 15`, 1-based, both ends included. AGENT, read again 27 December 2026 |
> | `B2-code-py` | 14: days 2 to 15 before `t` in the file. The day before `t` is left out | 15: days 2 to 16 before `t` in the file | 13 | `spy_ret.iloc[d - 15:d - 1].std(skipna=False)` under `d > 14`, 0-based, end excluded. AGENT, read again 27 December 2026; DIRECT in the High pass |
>
> The two code rows count days present in the data file, not calendar sessions (§4.10).
>
> **The daily close, paper and `-exec` files.**
> - `DC[s]`, the daily close of session `s`, is `PC_raw[s + 1]` of §4.8: the same bar, the same seven cases, the same `pc_status`. One definition of a session's close serves the bands and the volatility.
> - `ret[s] = DC[s] / DC[s′] − 1`, where `s′` is the session before `s` in the window. The paper writes `ret` and does not define it (p.15), so close over previous close is part of the fill-in.
> - An early close is not a missing value. The session has a last regular bar, one minute before its calendar close, and that bar gives `DC`.
> - A day that is not a session on the exchange calendar is not in the window.
>
> **Status of one close.**
>
> | `pc_status` of the close (§4.8) | Status here | Kind |
> |---|---|---|
> | `last_bar`, `carried` or `recovered` | `valid` or `recovered` | Value |
> | `undefined` on verified evidence: no trade printed in the session (§4.8 case 5), or the last bar is missing with a verified cause under `pc_rule = strict` | `absent_verified` | Market fact |
> | `undefined` by §4.8 case 3 or case 4: a data gap, an unclassified gap or an invalid close | `unknown` | Unknown |
>
> - The status is that of the raw close. The dividend step of §4.8 is not part of `DC`, so a missing dividend amount does not make a close `unknown` here.
> - The two kinds of `undefined` are told apart by the flag recorded with them: `no_trade_pc_undefined` for the verified kind, `data_quality_unresolved` for the unknown kind.
>
> **The two settings.** The parameter is `window_rule` of §4.5. One setting governs both windows.
>
> | Setting | Rule | Window status |
> |---|---|---|
> | `W-substitute` | Scan the calendar sessions backward from `t − 1`. A value takes the next slot. A market-fact absence is passed over and recorded. An `unknown` close stops the scan. The scan ends when 15 closes are held. The 14 returns are taken between neighbouring closes in that list, so a return can span a session that has no close | Tested in this order, as in §4.5. `insufficient_history` if fewer than 15 closes between `history_start` and `t − 1` are values or `unknown`. `unresolved` if the scan stopped at an `unknown` close. `substituted` if a session was passed over. `complete` otherwise |
> | `W-strict` | The 15 calendar sessions immediately before `t`, and no others. `σd` is defined only if all 15 closes are values | Tested in this order. `insufficient_history` if fewer than 15 calendar sessions lie between `history_start` and `t − 1`. `undefined_market_fact` if any of the 15 is a market-fact absence. `unresolved` if any is `unknown`. `complete` otherwise |
>
> - `undefined_market_fact`: `σd` is undefined by rule. F-B5 applies: no trade in session `t`, zero return, flag `no_trade_vol_undefined`. No system could have computed the figure from those 15 sessions.
> - `insufficient_history`: session `t` is a warm-up session of the `B2` file, as in §4.5. The file sends no order, and the session is outside its evaluated sample. A longer history would have given a figure, so no zero is recorded as a result.
> - Passing over a session gives the window a return between two older closes. It does not give session `t` a previous close: `PC` is governed by §4.8, which never uses the close of `t − 2`.
> - If the 14 returns are all equal, `σd` is zero and the leverage term takes its cap. This is stated so that the case has one outcome.
>
> **An unresolved volatility window.** `σd` is unknown, so the share count is unknown.
> - F-B5 is not applied. It is for volatility that no system could compute. Here a system holding the missing close would have computed it and may have traded.
> - The 4× branch of the public code is not applied. It belongs to the code files and, there, to the first days of a data file (§4.10).
> - If no position is opened in session `t`, the return is zero whatever the share count. That is the case when no signal fires, or when every opening order ends without a fill by a known result of §2.5. The session is priced, and `vol_window_status = unresolved` stays on its row.
> - Otherwise session `t` has no recorded return: `data_quality_unresolved`, `gap_context = vol_window`.
> - Recovery comes first, as in §4.5, under the two-source table of §4.8.

> **How far one gap reaches.** One unrecovered `unknown` close at session `s` makes `ret[s]` and the return after it unknown. At least one of them sits in the paper window of each of the 15 sessions after `s`. Session `s + 1` is already unpriced for every B file by §4.8.

Other passages changed for Q2 (SPEC §4.3, §4.4, §4.6):

> Daily return, paper and `-exec` files: the daily close over the previous daily close, unadjusted. Code files: the close of the last bar present that day over the same on the previous day present in the file. Each window, the closes it needs and what happens when one is missing are in §4.9 and §4.10 `[Q2]` `[Q3]`.

> | Point | Paper files | Code files |
> |---|---|---|
> | Undefined daily volatility | Undefined by rule: no trade (FILL-IN F-B5). Unknown because of a data gap: no recorded return if a position would be opened, §4.9 `[Q2]` | 4× (Python cell 9 L64–65; MATLAB through `min`). With finite prices in every kept row, this branch is reached only on the 15th and 16th days of a file. An absent bar or day never triggers it; a value that is not finite in a kept row can (§4.10) `[Q3]` |

> | # | Point | Rule used |
> |---|---|---|
> | F-B5 | Daily volatility undefined by rule | No trade. Volatility that is unknown because of a data gap is a different case, §4.9 `[Q2]` |
> | F-B10 | A close missing from the daily-volatility window of `B2` | By cause; the same `window_rule`, §4.9 `[Q2]` |

> - Everything else is common to both: strict 14-session window, the missing-minute parameter, `floor`, the paper's daily-volatility window for B2, no trade when volatility is undefined by rule (§4.9) `[Q2]`, calendar session bounds.

---

## 5. Q3 — code reproduction is not research-quality evaluation

**Finding.** The code produces a figure for every session, because it takes whatever row is next when one is missing. It cannot know why a row is missing. Revision 5 did two things wrong here. It described the code's previous close as "the bar stamped 15:59" and marked the absent-bar case as not verified, when the code plainly takes the last bar present. And it told the code files to apply the new previous-close cases "as a fill-in", which would have changed what a reproduction file reproduces.

**The rule.** A code file computes exactly what the code computes. Beside each session it records whether every input the code used or passed over was a value or a verified market fact. If one was unknown, the literal figure is kept for the comparison with the code's own output and for nothing else: the session counts as unpriced and the evaluation as incomplete.

SPEC §4.10, in full:

> ### 4.10 Code files: the literal result and the status of its inputs `[Q3]`
>
> Pending your decision H-07. Not approved. FILL-IN F-BX3. It applies to `B1-code`, `B2-code-py` and `B2-code-matlab`.
>
> **What the public code does.** Both listings were read again on 27 December 2026, as printed on the authors' pages (AGENT; static reading, nothing was run). The Python points agree with the notebook read in the High pass. The two were not compared line by line in this pass.
>
> | Point | Python | MATLAB |
> |---|---|---|
> | Which days exist | `all_days = df['day'].unique()`: the dates with at least one kept bar. No calendar | `all_days = unique(spy_intra_data.day);` The same |
> | A day's close, and the previous close | The close of the last bar kept that day (`['close'].iloc[-1]`). The previous day is the previous entry in that list | The same (`ohlc(idx(end), 4)` and `ohlc(idx_y(end), 4)`) |
> | Band window | Rows grouped by minute of day, over rows that exist: `rolling(window=14, min_periods=13).mean()`, then a lag of one row | Rows found by minute of day: `movmean` over 14 rows with `'omitnan'`, the first 13 results blanked, then a lag of one row |
> | Volatility window | §4.9 | §4.9 |
> | Undefined volatility | `if math.isnan(spx_vol):` sizes at the leverage cap, 4× | `min(target_vol/spx_vol, max_leverage)`. MATLAB's `min` ignores a missing value, so 4× |
> | A day is skipped | Only if every `sigma_open` of the day is missing | If `sigma_open` of the day's first bar is missing |
>
> What follows from those lines (INFERENCE; nothing was run):
> - The code holds no information about why a bar or a day is absent. It does not distinguish `G-halt`, `G-notrade` and `G-data`, and this register does not claim that it does.
> - An absent row for a minute is replaced by the next older row for that minute. An absent last bar is replaced by the last bar that exists that day. An absent day is replaced by the day before it: the daily return then spans two sessions, and both windows reach one day further back. The code records none of this.
> - The first return of a file is never set, and the move of a file's first day is never computed. Volatility is therefore undefined on the first 16 days of a file. The Python column starts as missing (`df['spy_dvol'] = np.nan`); in MATLAB `min` returns the cap whether the array starts as missing or as zero. The High pass recorded the same two days from the notebook (its code table, rows 7 and 15, counting days from zero). The code does not trade on the first 14, so with finite prices in every kept row the 4× branch is reached on the 15th and 16th days and nowhere else. An absent bar or day never leads to it. It produces a different number.
> - A value that is not a finite number, in a row the code keeps, is a different case. A missing close in a day's last bar gives a missing daily return. The standard deviation over a window that holds it is then missing in both languages, and the 4× branch is taken on every day whose window holds it. In the band, the average is formed from the 13 values that remain. Whether either loader drops such a row first is NOT VERIFIED.
> - In the Python code, a day on which `sigma_open` is missing at some decision rows only is not skipped. The signal is zero at those rows and the position is flat until the next signal.
>
> **Rule.**
> 1. A code file computes what the code computes, quirks included. Its class stays `source_reconciliation` (§0.1).
> 2. Beside each session's literal result the engine records `literal_input_status`. It applies the statuses of §4.5, §4.8 and §4.9 to every observation the literal calculation used or passed over in that session: the band window, the day open, the previous close, the volatility window, and every bar of session `t` itself that the calculation read or passed over. Days before the first day of the file are outside the history, as in §4.5: reaching the start of the file does not make a session `unresolved`.
>
> | `literal_input_status` | When |
> |---|---|
> | `resolved` | Every such observation is a value or a verified market-fact absence |
> | `unresolved` | At least one is `unknown`: a bar missing with class `G-data` or no class, an invalid price, or a calendar session that is absent from the file with no verified cause |
>
> 3. A session with `unresolved` keeps its literal figure in the source-reconciliation table, labelled "literal, inputs unresolved". That table compares the engine with the code's own output and needs every figure the code would print.
> 4. For every other purpose that session is unpriced: flag `literal_input_unresolved`. After a recovery attempt it makes the cell `incomplete`, with no headline metric and no headline conclusion (VAL §8.5). A number produced by passing over a gap does not make an evaluation complete.
> 5. The 4× branch stays in the code files, on the days where the code applies it. No paper or `-exec` file applies it. Where a code file reaches it because of an invalid value in a kept row, the literal figure is kept and the session is `unresolved` under rule 4.
> 6. `resolved` does not mean that the code and the calendar rule agree. After an early close the code may keep bars that the calendar excludes (§4.4). Those differences are code behaviour and are reported in the reconciliation, as before.

Passages corrected in SPEC §4, §4.4, §4.8 and §2.7:

> **Source.** SPY paper, version dated 22 September 2025, 43 PDF pages. Sample May 2007 to April 2024, IQFeed data (p.6). Formulas on pp.6, 7, 10, 13, 15 (rendered pages viewed, DIRECT). Public code: Python notebook (read cell by cell), MATLAB (page text), a third Python version (page text). The Python and MATLAB listings printed on the authors' pages were read again on 27 December 2026 for §4.9 and §4.10 (AGENT) `[Q3]`.

> | Point | Paper files | Code files |
> |---|---|---|
> | Previous close missing or invalid | §4.8 (FILL-IN F-B9) `[P1]` | The close of the last bar present on the previous day present in the file. There is no calendar and no test for 15:59, so an earlier bar or an earlier day is used with no record. Kept as coded; the session's inputs are audited under §4.10 `[Q3]` |

> | # | Point | Rule used |
> |---|---|---|
> | F-BX3 | A code file's literal result when one of its inputs is unknown | Kept as coded; the session counts as unpriced, §4.10 `[Q3]` |

> - Evidence: the paper's formula writes the close at 16:00 (p.7). The public code takes the close of the last bar kept on the previous day present in the file, which is the bar stamped 15:59 on a complete full day, and subtracts the dividend (§4.10) `[Q3]`. The official closing-auction price is a third value and is not used.

> **Paper and executable files use the same missing-data rule. Code files stay literal `[Q3]`.**
> - Paper files, `.text` and `.code` use cases 1 to 7 as written. `.text` and `.code` take the same `PC_raw` and differ only in the dividend step.
> - Code files reproduce the code: the close of the last bar kept on the previous day present in the file, with no calendar (§4.4, §4.10). Revision 5 marked the code's behaviour for an absent 15:59 bar as not verified. It is now read from the code: an earlier bar of that day is used, and if the whole day is absent the day before it is used. That is the substitution cases 3 to 5 forbid. A code file keeps it, because it exists to reproduce the code, and §4.10 decides how the session counts: when the close the code used stands in for an unknown one, the session is unpriced for every purpose except the comparison with the code's own output.

> **Code files.** They exist to reproduce the notebooks, which use the next rows (A) or the first available bar's open (B) when an opening bar is absent (§1.3, §4.4). That behaviour is kept. A code-file session that touched a missing opening bar is listed with its gap class beside the replication result. For the Strategy B code files, §4.10 says how such a session counts `[Q3]`.

---

## 6. Q4 — the history needed before the sample

**Finding.** DATA §2 said the full sample needs SPY "from mid-April 2007 … (14 sessions before May 2007)". Fourteen sessions serve the band window of the paper files and nothing else. The requirement is 16 sessions.

**The calculation.** `t0` is Tuesday 1 May 2007, the first session of May 2007.

| Input | Daily returns | Closes | Earliest session | Date | Beyond the band window |
|---|---|---|---|---|---|
| Band window, paper and `-exec` files | — | — (14 sessions of intraday bars) | `t0 − 14` | Wednesday 11 April 2007 | — |
| `B2-paper`: 14 returns ending at `t0 − 1` | 14 | 15 | `t0 − 15` | Tuesday 10 April 2007 | 1 session |
| `B2-code-matlab`: 15 returns ending at `t0 − 1` | 15 | 16 | `t0 − 16` | Monday 9 April 2007 | 2 sessions |
| `B2-code-py`: 14 returns ending at `t0 − 2` | 14 | 15 | `t0 − 16` | Monday 9 April 2007 | 2 sessions |

- A return needs two closes, so `n` returns need `n + 1` closes. The Python window ends one day earlier than the paper's, which moves its earliest close one day further back with the same count.
- The sessions before 1 May 2007 are 30, 27, 26, 25, 24, 23, 20, 19, 18, 17, 16, 13, 12 and 11 April (14), then 10 April (15th) and 9 April (16th). Friday 6 April was Good Friday, so the 17th is Thursday 5 April.
- **Corrected earliest data date for a full-sample replication: Monday 9 April 2007.**
- The code files have one further quirk: they never compute the move of a file's first day, so their band needs 15 earlier days in the file to hold 14 observations. Sixteen covers that too.
- Two assumptions are not verified and are stated in the data document: the exchange's own early-close record, and whether 1 May is the first session the paper trades. If the authors' data simply began on 1 May, their first traded session was later and less history would be needed. The date above takes the stricter reading.

SPEC §4.9, history:

> **History needed before the first session `[Q4]`.** `t0` is the first session to be evaluated with every input formed. Sessions are counted on the exchange calendar.
>
> | Input | Returns | What must be held | Earliest session |
> |---|---|---|---|
> | Band window, paper and `-exec` files | — | Bars 09:30 and the decision bars of 14 sessions | `t0 − 14` |
> | Band window, code files, 14 observations | — | 15 earlier days in the file. The code never computes the move of a file's first day (§4.10) | `t0 − 15` |
> | Previous close | — | The last regular bar of one session | `t0 − 1` |
> | `σd`, `B2-paper` and `B2-exec` | 14 | 15 closes | `t0 − 15` |
> | `σd`, `B2-code-matlab` | 15 | 16 closes | `t0 − 16` |
> | `σd`, `B2-code-py` | 14, ending at `t0 − 2` | 15 closes, `t0 − 2` to `t0 − 16` | `t0 − 16` |
>
> - Every registered B file is fully formed at `t0` only if the history starts at `t0 − 16`. Fourteen sessions form the band of the paper and `-exec` files, which is all that `B0` and `B1` need. They form no `B2` volatility.
> - With less history the files do not fail. A paper or `-exec` file is in warm-up until its windows can be formed, and those sessions are outside its evaluated sample. The code files trade from the 15th day of the file: they size at 4× on the 15th and 16th days and form the band from 13 observations on the 15th.
> - A market-fact absence inside the warm-up moves the `W-substitute` scan one session further back for each one. An unrecovered data gap inside the warm-up leaves the sessions whose windows reach it unpriced (§4.5).
> - The dates for the published sample are worked out in DATA §2.

DATA §2, the corrected need and the calculation:

> | Need | For | Minimum |
> |---|---|---|
> | One-minute bars, regular session, unadjusted, consolidated across exchanges | A and B | QQQ and TQQQ from 1 Jan 2016. SPY for the full B sample: from Monday 9 April 2007, which is 16 sessions before 1 May 2007. SPY for the partial sample: 16 sessions before its first evaluated session. The calculation is below the table `[Q4]` |

> **Strategy B warm-up `[Q4]`.** Revision 5 gave this need as 14 sessions. That covers the band window of the paper files and nothing else. The full requirement is 16 sessions, counted below (SPEC §4.9).
>
> | Input | Returns | Closes or sessions | Earliest session for `t0` = Tuesday 1 May 2007 | Beyond the band window |
> |---|---|---|---|---|
> | Band window, paper and `-exec` files | — | 14 sessions | Wednesday 11 April 2007 | — |
> | `σd`, `B2-paper` and `B2-exec`: 14 returns ending at `t0 − 1` | 14 | 15 closes | Tuesday 10 April 2007 | 1 session |
> | `σd`, `B2-code-matlab`: 15 returns ending at `t0 − 1` | 15 | 16 closes | Monday 9 April 2007 | 2 sessions |
> | `σd`, `B2-code-py`: 14 returns ending at `t0 − 2` | 14 | 15 closes, the earliest at `t0 − 16` | Monday 9 April 2007 | 2 sessions |
> | Band window, code files with 14 observations | — | 15 earlier days in the file | Tuesday 10 April 2007 | 1 session |
>
> - The count. The 14 sessions before 1 May 2007 are 30, 27, 26, 25, 24, 23, 20, 19, 18, 17, 16, 13, 12 and 11 April. The 15th is 10 April and the 16th is 9 April. Friday 6 April 2007 was Good Friday and the exchanges were closed, so the 17th is Thursday 5 April.
> - Source for the closures: NASD Notice to Members 06-73, "2007 Trade Date — Settlement Date Schedule", published 29 December 2006, <https://www.finra.org/rules-guidance/notices/06-73>. Regulator notice; AGENT, read 27 December 2026. It lists Good Friday, 6 April 2007, and no other closure before Memorial Day, 28 May 2007. The weekdays were counted by me.
> - NOT VERIFIED: early closes. The notice does not cover them. None is expected in April 2007. The exchange's own calendar has not been read.
> - NOT VERIFIED: the first session the paper trades. It gives the data period as May 2007 to April 2024 (p.6) and a return for May 2007 (p.31). It does not say whether 1 May is the first session traded or the first session of data. The dates above take the stricter reading, in which every file is fully formed on 1 May.
> - The minimum for a full-sample replication is therefore SPY from Monday 9 April 2007. That holds if none of those 16 sessions has a verified absence or an unrecovered gap at a bar the windows read. Each verified absence moves the start one session earlier under `W-substitute` (SPEC §4.9). Beyond that, an earlier start is margin, not a requirement.
> - The partial sample needs the same 16 sessions before its first evaluated session. If bars are held from the first session of 2016 only, the first session on which every file is fully formed is the 17th session held.
> - The warm-up sessions are in scope for the gap classes and for recovery (VAL §8.5).

DEC H-03, added row:

> | Added in revision 6 | A full-sample run needs SPY bars from Monday 9 April 2007, which is 16 sessions before 1 May 2007, not 14. The calculation is in `FINAL_DATA_AND_LICENCE_DECISION.md` §2 `[Q4]` |

---

## 7. Q5 — a previous session with no bars at all

**Conclusion: case 5 was not correct as written, and is corrected.** It gave "no trading next session, zero return" for a verified halt over the whole session, and sent every other empty session to the data-gap case. A whole session of verified no-trade minutes, and a mixture of halt and no-trade minutes, are not data gaps. In each, the evidence shows that no trade printed, so no system could have a previous close. Treating them as a data gap contradicted SPEC §2.5 and §2.7, where a verified no-trade minute is a market fact.

| Previous session, every regular minute | Outcome for session `t` |
|---|---|
| `G-halt` throughout | No trading; zero return; `no_trade_pc_undefined` |
| `G-notrade` throughout, with feed coverage shown for each minute | The same |
| A mixture of the two covering the whole session | The same |
| Any minute `G-data` or unclassified | No recorded return; `data_quality_unresolved`; the evaluation is incomplete unless recovered |
| The last regular bar present in an unadjusted second source | Recovered close; session `t` is priced |

- The close of session `t − 2` is used in none of these rows.
- Full-session `G-notrade` and `G-data` do not have the same meaning, and the difference is entirely one of evidence. For SPY a whole session without a qualifying trade would be extraordinary. The rule does not rely on that: it asks for the evidence minute by minute and falls back to the data-gap case when one minute lacks it.
- The zero is a rule outcome under this fill-in, not an observation. The public code would behave differently: it would take the close of the day before. That is recorded as code behaviour in §4.10 and is not adopted.

> | # | Case | Rule | Recorded as |
> |---|---|---|---|
> | 5 | Session `t − 1` has no regular bar at all | Every regular minute of the session, from 09:30 to `T_close`, has class `G-halt` or `G-notrade`, in any mixture: no trade printed in the session, so `PC_raw` is undefined for any system. There is no trading in session `t`; zero return. Any minute with class `G-data` or no class: as case 3 `[Q5]` | `pc_status = undefined`; `no_trade_pc_undefined`, or as case 3 |

> - Case 5 does not ask which of the two verified classes applies. A full session of `G-halt`, a full session of `G-notrade` and any mixture of the two have the same outcome, because in each no trade printed. The evidence has to cover every regular minute: a halt record for the minutes it spans and, for every other minute, the vendor's written convention and proof that the feed was delivering (§2.5). One minute without it makes the session a data gap, and case 3 applies. The close of session `t − 2` is used in none of these cases `[Q5]`.
> - Order of testing `[Q5]`. Case 6 comes first: the calendar fixes `T_close`. Recovery (case 7) is applied next, to a last bar that is missing with class `G-data` or no class, or whose close is invalid; an invalid bar counts as missing for this purpose. Then case 1. Then case 5, if the session has no regular bar. Then cases 2, 3 and 4, which need at least one regular bar.
> - Evidence from the second source can contradict a class `[Q5]`. A bar in the second source for a minute that the primary source classes `G-notrade` contradicts that class: the minute is then `G-data`, and recovery applies. A second-source bar inside a minute covered by a halt record does not change the class; the halt record governs and the difference is logged at R2.

DEC H-16, added row:

> | Added in revision 6 | Case 5 now covers a previous session in which no trade printed for any verified reason: a halt for the whole session, a whole session of verified no-trade minutes, or a mixture. Revision 5 named the halt only and sent the others to the data-gap case. One data-gap or unclassified minute still gives no recorded return. The register also now states what the public code does when the last bar or the whole day is absent, which revision 5 marked as not verified `[Q3]` `[Q5]` |

---

## 8. Fixture specifications

These are specifications. No fixture file exists, no engine exists, and nothing was run.

| The review asked for | Fixture |
|---|---|
| `W-substitute` with a verified market-fact absence | B-32 |
| `W-substitute` with an unrecovered `G-data` gap | B-33 |
| `W-substitute` with a recovered observation | B-34 |
| `W-strict` with a verified market-fact absence | B-35 |
| `W-strict` with an unrecovered `G-data` gap | B-36 |
| The order of the status tests | B-37 |
| `B2` volatility: a market-fact absence; an early close | B-38 |
| `B2` volatility: a data gap, with and without a position opened; recovery | B-39 |
| `B2` volatility: the same gap in each of the three calculations | B-40 |
| Code files: the literal figure and its input status | B-41 |
| A previous session made only of `G-notrade` minutes | B-42 |
| A previous session mixing `G-halt` and `G-notrade` | B-43 |
| A previous session with an unresolved `G-data` minute | B-44 |
| The history needed: 14, 15 and 16 sessions | B-45 |

> | # | Situation | What differs by spec |
> |---|---|---|
> | B-32 | `W-substitute`. For the 14:30 decision of session `t`, window session `t − 3` has no value at bar 14:29 because of a market fact: (a) it closed at 13:00; (b) the bar is missing with `G-halt`; (c) the bar is missing with `G-notrade` | The observation is passed over and recorded with its status. The 14 slots are `t − 1`, `t − 2` and `t − 4` to `t − 15`. `band_window_status = substituted`. The session is priced by the ordinary rules. Changing bar 14:29 of `t − 15` changes `σ`; changing it in `t − 16` does not change that `σ` `[Q1]` |
> | B-33 | `W-substitute`. As B-32, but the bar is missing with `G-data`, or with no class, or its close is invalid; and, separately, bar 09:30 of `t − 3` is missing with `G-data` | `band_window_status = unresolved` at the 14:30 decision. No older session is used. Session `t` has no recorded return: `data_quality_unresolved`, `gap_context = band_window`. The same holds for each of the 14 sessions after `t − 3`; the 15th is priced. A cell containing one of them is `incomplete`. With bar 09:30 missing, all twelve decisions are unresolved `[Q1]` |
> | B-34 | `W-substitute`. As B-33, and the missing bar is present in the second source | Unadjusted, with a convention proof: the observation is `recovered` and takes its slot; `recovered_second_source`; the session is priced; the cell is `complete_recovered`. Adjusted series only: not used; as B-33 `[Q1]` |
> | B-35 | `W-strict`. The three market-fact cases of B-32 | `band_window_status = undefined_market_fact` at the 14:30 decision. An open position is closed by the ordinary closing order and none is opened; `band_undefined_market_fact`. The session is priced. The same for each of the 14 sessions after `t − 3`. The cell is `complete` `[Q1]` |
> | B-36 | `W-strict`. (a) The `G-data` case of B-33, every other window observation valid. (b) The same, and window session `t − 5` closed at 13:00 | (a) `unresolved`; no recorded return, as B-33. (b) `undefined_market_fact`: the verified absence decides, whatever the missing bar holds. The file is flat at that decision and the session is priced `[Q1]` |
> | B-37 | Status of one observation. (a) Bar 09:30 of a window session is missing with `G-notrade` and bar `m` with `G-data`. (b) Bar 09:30 is missing with `G-data` and bar `m` with `G-halt`. (c) Minute `m` is after that session's early close and the file holds no class for it. (d) A holiday lies between two window sessions | (a) `absent_notrade`. (b) `absent_halt`. (c) `absent_calendar`. In each, `W-substitute` passes the session over and the window is `substituted`. (d) The holiday takes no slot and has no status `[Q1]` |
> | B-38 | `B2-paper` and `B2-exec`. Session `t − 4` has no close on verified evidence: no trade printed in it. Separately, session `t − 4` closed at 13:00 | `W-substitute`: the 15 closes are `t − 1` to `t − 3` and `t − 5` to `t − 16`; the return of `t − 3` is taken from the close of `t − 5`; `vol_window_status = substituted`; shares are computed. `W-strict`: `σd` is undefined by rule; no trade, zero, `no_trade_vol_undefined`. `W-strict` with that absence and, in the same 15 sessions, a close missing with `G-data`: still undefined by rule; the verified absence decides. Early close: not a missing value; the 12:59 close is used and the status is `complete` `[Q2]` |
> | B-39 | `B2-paper` and `B2-exec`. The last regular bar of session `t − 4` is missing with `G-data`, or its close is invalid. Run once on a session `t` whose decisions open a position, and once on one whose decisions open none | `vol_window_status = unresolved` under either setting. First run: no recorded return; `data_quality_unresolved`, `gap_context = vol_window`. Second run: zero by rule, priced, status kept on the row. Neither F-B5 nor 4× is applied. The window is unresolved for the 15 sessions after `t − 4`. The same bar present in an unadjusted second source: `recovered`; priced `[Q2]` |
> | B-40 | The last regular bar of session `s` is absent with `G-data`, in each of the three calculations. Separately, that bar is present and its close is not a finite number | Paper window: unresolved for sessions `s + 1` to `s + 15`. `B2-code-matlab`: the literal figure uses the last bar present on day `s`; `literal_input_status = unresolved` for `s + 1` to `s + 16`. `B2-code-py`: the same for `s + 2` to `s + 16`, and for `s + 1` through the previous close. No file sizes at 4× because of the absent bar. Close not finite: the paper window is unresolved over the same sessions; both code files carry `literal_input_status = unresolved` over theirs. By inference the literal sizing is 4× while the window holds that return; this is confirmed against the code before the fixture is written, because whether the loaders drop such a row is NOT VERIFIED `[Q2]` `[Q3]` |
> | B-41 | Code files. Bar 14:29 of day `t − 3` is absent from the file: (a) by a verified market fact; (b) by `G-data` or with no class. (c) A whole calendar session `s` is absent from the file with no verified cause | The literal figure is the same in (a) and (b): the code takes the next older row. (a) `literal_input_status = resolved`. (b) `unresolved`; `literal_input_unresolved`; the session counts as unpriced and the cell is `incomplete`; the literal figure appears in the reconciliation table only, labelled. (c) Both windows reach one day further back and one daily return spans two sessions; `unresolved` for every session whose literal calculation used or passed over that day: `s + 1` to `s + 14` through the band in every code file, and to `s + 16` through the volatility in both `B2` code files `[Q3]` |
> | B-42 | Session `t − 1` has no regular bar. Every regular minute is `G-notrade`, with feed coverage shown for each. The same file with every minute `G-halt` | Both: `pc_status = undefined`; no trading in `t`; zero return; `no_trade_pc_undefined`. The outputs are identical. The close of `t − 2` is not used `[Q5]` |
> | B-43 | Session `t − 1` has no regular bar. A halt record covers 09:30 to 11:00; every later minute is `G-notrade` | As B-42 `[Q5]` |
> | B-44 | As B-43, but one minute has class `G-data` or no class. Separately, that minute is the last regular minute and its bar is present in an unadjusted second source. Separately again, the second source holds a bar for a minute the primary classes `G-notrade` | First: session `t` has no recorded return; `data_quality_unresolved`, `gap_context = previous_close`; the cell is `incomplete`. Second: `pc_status = recovered`; session `t` is priced. Third: the class is contradicted; the minute is `G-data` and recovery applies `[Q5]` |
> | B-45 | The data file starts 14, 15 and 16 sessions before `t0`, with no gap | 14: the paper band is defined at `t0`; `B2-paper` has `insufficient_history`, sends no order, and `t0` is a warm-up session outside its evaluated sample; the code band uses 13 observations; both code files size at 4×. 15: `B2-paper` is defined; the code band uses 14 observations; both code files still size at 4×. 16: every file is fully formed `[Q4]` |

Two earlier fixtures now point to them:

> | # | Situation | What differs by spec |
> |---|---|---|
> | B-9 | Half-day inside the window | Two expected outputs, one per setting of `window_rule`; `W-partial` is not registered and has none; `band_window_status` and the 14 source dates checked. By cause: B-32 to B-37 `[Q1]` |
> | B-11 | Daily volatility undefined by rule: too little history | Paper and `-exec`: a warm-up session; no order; `vol_window_status = insufficient_history`; outside the evaluated sample. Code files: 4× on the 15th and 16th days of the file. Volatility undefined by a verified absence under `W-strict`: B-38. Volatility that is unknown because of a data gap: B-39 `[Q2]` |
> | B-26 | The last regular bar of session `t − 1` is missing; the latest existing regular bar is 15:52; by class | `G-halt` or `G-notrade` for every minute 15:53–15:59: `PC_raw` is the 15:52 close, `pc_status = carried`, `pc_carried`. Any of those minutes `G-data` or unclassed: session `t` has no recorded return, `data_quality_unresolved`, `gap_context = previous_close`. Changing any bar of session `t − 2` does not change `PC_raw` `[Q5]`. Setting `strict`, verified case: no trading in `t`, zero, `no_trade_pc_undefined` `[P1]` |

One limit: where a fixture says a priced session follows an unpriced one, its expected share counts cannot be written until SPEC §6 item 18 is settled.

---

## 9. Other revised passages

VAL §8.5, first paragraph and the new consequence paragraph:

> A session has no recorded return when its outcome exists in the market but cannot be priced from the data held: flags `execution_unobservable` and `data_quality_unresolved` (SPEC §2.5, SPEC §2.6, SPEC §2.7, SPEC §4.5, SPEC §4.8, SPEC §4.9) and, for a code file, `literal_input_unresolved` (SPEC §4.10) `[Q3]`. These are called *unpriced sessions* here.

> **A missing value in a historical window `[Q1]` `[Q2]` `[Q3]`.** Strategy B reads two windows built from earlier sessions: the 14-session band window and, for `B2`, the daily-volatility window (SPEC §4.5, SPEC §4.9). A session is also unpriced when a window it reads is unresolved. There is one exception: a `B2` session whose volatility alone is unresolved, and in which no position is opened, has a return of zero whatever the share count (SPEC §4.9). A window is unresolved when an unrecovered data gap, an unclassified gap or an invalid price sits where an observation should be.
> - These sessions count like any other unpriced session, after recovery under step 1. Recovery covers the warm-up sessions before the sample as well as the sample.
> - One gap reaches many sessions. An unrecovered gap at a decision bar leaves that minute's band unresolved for the next 14 sessions. An unrecovered gap in a session's last regular bar leaves the `B2` volatility unresolved for the next 15, and the next session unpriced for every B file (SPEC §4.8).
> - A verified market fact in a window is handled by rule and does not affect completeness. Under `W-substitute` it is passed over. Under `W-strict` it gives a flat decision or a no-trade day.
> - A number is not completeness. A code file passes over a gap without knowing its cause and still produces a return (SPEC §4.10). That session is unpriced here, flagged `literal_input_unresolved`. Its literal figure appears only in the source-reconciliation table, labelled.
> - A warm-up session, whose window would need data from before the declared start of the history, is outside the evaluated sample. It is neither priced nor unpriced (SPEC §4.5).
> - For these windows, completeness therefore depends on bar 09:30, the twelve decision bars and the last regular bar of every session in the sample and of the 14 to 16 sessions before it.
> - A history held from one vendor, with no second source on the same dates, cannot recover a gap. Any such gap that reaches a session leaves the cell `incomplete`.

VAL §3 assertions, §1 gate note, the perturbation test, the §5 grid row and the §8.1 unit:

> 16. Every Strategy B decision in a paper or `-exec` file carries `band_window_status` and its source dates. No observation with status `unknown` is passed over or replaced by an older session: an `unresolved` band window at a decision that is taken gives no recorded return. A market-fact absence is passed over only under `W-substitute`, and is recorded `[Q1]`.
> 15. Every Strategy B session carries `pc_status`. `PC_raw` is taken only from the last regular bar of the previous calendar session, from the latest existing regular bar of that session under verified evidence, or from a recovered bar. It is never taken from an earlier session, from a bar at or after the calendar close, or from an adjusted series `[P1]`. These limits bind paper and `-exec` files. A code file takes what the code takes, and SPEC §4.10 decides how the session counts `[Q3]`.
> 17. Every `B2` session in a paper or `-exec` file carries `vol_window_status`. Unknown volatility is never treated as volatility undefined by rule: neither F-B5 nor the 4× branch is applied to it. The 4× branch appears only in code files, on days where the code itself has no volatility figure `[Q2]`.
> 18. Every code-file session of Strategy B carries `literal_input_status`. A session with `unresolved` counts as unpriced in §8.5, whatever figure the code path produced `[Q3]`.

> - **H-07 now covers both Strategy B windows and what a data gap in either does** `[Q1]`. It is needed for S0, as before. S0 is not passed: H-06, H-07 and the H-08 structure are unanswered.
> - **Historical windows `[Q1]` `[Q2]`.** Remove a decision bar, the 09:30 bar and the last regular bar from one window session. Supply each gap class in turn, then none. With a verified class the result follows the window rule. With `G-data` or no class, every session whose window reaches the gap has no recorded return, except a `B2` session whose volatility alone is unresolved and in which no position is opened (SPEC §4.9). Changing any bar older than a window's last slot does not change that window's value.

> | Dimension | Levels |
> |---|---|
> | Missing value in a Strategy B window | `W-substitute` and `W-strict`; statuses and treatment as SPEC §4.5 and SPEC §4.9 `[Q1]` `[Q2]` |

> | Item | Use | Limit |
> |---|---|---|
> | Unit of observation | Daily net portfolio return, zero on no-trade days. A session with no recorded return is not a no-trade day and is never entered as zero (§8.5) `[J3]`. A day on which no order was modelled because an input was missing by data gap is such a session, not a no-trade day (SPEC §2.7, SPEC §4.8) `[P2]`. So is a Strategy B day that SPEC §4.5 or SPEC §4.9 leaves without a recorded return because a window is unresolved `[Q1]` | Trade-level statistics overstate evidence in B, where trades within a day are dependent |

ARCH §5.2 and §6:

> A manifest is a small declarative file: candidate (spec ID and hash), run class, window label, date range, data snapshot hash, for Strategy B the start of the history (`history_start`, SPEC §4.5) `[Q1]`, cost model and scenario, entry level, margin scenario, output tier. It contains no code.

> | Field | Meaning |
> |---|---|
> | `gap_context` | Where the missing bar fell: `fill_reference`, `open_position`, `decision_bar`, `vwap_input`, `scheduled_exit`, `opening_input`, `previous_close`, `band_window` or `vol_window` (SPEC §2.5, SPEC §2.6, SPEC §2.7, SPEC §4.5, SPEC §4.8, SPEC §4.9) `[K3]` `[P1]` `[P2]` `[Q1]` `[Q2]` |
> | `window_source_dates` | Strategy B, at each decision: `window_rule`; the 14 session dates used for the band, each with its observation status and source; and every session passed over, with its status (SPEC §4.5) `[Q1]` |
> | `band_window_status` | Strategy B, at each decision: `complete`, `substituted`, `undefined_market_fact`, `insufficient_history` or `unresolved` (SPEC §4.5) `[Q1]` |
> | `vol_window_source_dates` | `B2`, once per session: the closes used, each with its date, `pc_status` and source; every session passed over, with its status; the number of returns and the divisor (SPEC §4.9) `[Q2]` |
> | `vol_window_status` | `B2`, once per session: `complete`, `substituted`, `undefined_market_fact`, `insufficient_history` or `unresolved` (SPEC §4.9) `[Q2]` |
> | `literal_input_status` | Strategy B code files, once per session: `resolved` or `unresolved`, with the observation that decided it (SPEC §4.10) `[Q3]` |
> | `flags` | `ambiguous_bar`, `filled_through_stop`, `skipped_through_stop`, `no_order_zero_risk`, `no_order_halt`, `execution_unobservable`, `entry_expired_no_print`, `data_quality_unresolved`, `exit_after_halt`, `exit_ref_delayed`, `carried_through_halt`, `carried_through_notrade`, `decision_price_carried`, `scheduled_exit_carried`, `no_trade_opening_verified`, `pc_carried`, `no_trade_pc_undefined`, `band_undefined_market_fact`, `no_trade_vol_undefined`, `literal_input_unresolved`, `recovered_second_source`, `scheduled_exit_approx`, `short_restriction`, `cap_bound` `[C1]` `[C2]` `[C3]` `[D3]` `[J3]` `[K3]` `[P1]` `[P2]` `[Q1]` `[Q2]` `[Q3]` |

DEC H-07, rewritten:

> ## H-07 — The window rule for Strategy B when a value is missing · NOT APPROVED
>
> | | |
> |---|---|
> | Research resolves | The paper says "previous 14 days" and gives no rule for a missing value (p.6). The public code keeps no calendar: it takes the next older row whatever the reason a bar is absent, and records nothing (read again 27 December 2026). `FINAL_STRATEGY_SPEC_REGISTER.md` §4.5, §4.9 and §4.10 now give a rule for the band window, for the `B2` daily-volatility window and for the code files `[Q1]` `[Q2]` `[Q3]` |
> | Needs you | Three things. Which setting is the default in the paper and executable files. Whether an unrecovered data gap in either window leaves the session with no recorded return. Whether a code file's literal result may count toward a complete evaluation when it passed over such a gap |
> | Recommended default | (a) `W-substitute`, limited to verified market facts: an early close, a verified halt, a verified no-trade minute. Each is passed over, flagged, with the source dates recorded. `W-strict` is reported beside it as the pre-declared sensitivity. (b) The same setting governs the daily-volatility window. (c) A data gap, an unclassified gap or an invalid price in either window is never passed over. After a recovery attempt the session has no recorded return, except a `B2` session whose volatility alone is unresolved and in which no position is opened. (d) Code files keep the code's literal behaviour; a session whose literal inputs include such a gap counts as unpriced. (e) A session whose window would need data from before the declared start of the history is a warm-up session, outside the evaluated sample |
> | Alternatives | (1) `W-strict` as the default: closer to a literal reading of "previous 14 days". After every early close it then removes the five decisions from 13:30 on, for 14 sessions, instead of drawing on an older session, and the trade list moves away from what the authors' code does. (2) Pass over data gaps in every file, as the code does: gives a figure for every session, hides the gap, and contradicts the defaults of H-13 and H-15. Not recommended. (3) Give a verified halt or no-trade minute in the window a carried price: consistent with §2.6, but it matches neither the code nor a literal reading. Not registered |
> | Consequence of the default | One unrecovered gap at a decision bar leaves 14 sessions unpriced. One in a session's last regular bar leaves up to 15 `B2` sessions unpriced: those in which a position is opened. With H-13, any of these makes the evaluation incomplete. On a history held from one vendor only, such as 2007 to 2015 under H-03, no gap can be recovered |
> | PA-7 | `W-substitute` for verified market facts, flagged; `W-strict` as sensitivity; no recorded return for a data gap in either window; code files literal with an input status. Not approved |
> | **Question** | **Do you accept `W-substitute` limited to verified market facts as the default for both windows, with `W-strict` reported beside it; no recorded return when an unrecovered data gap sits in a window that a decision depends on; and a code file's literal figure not counting toward a complete evaluation in that case?** |

> | Rank | Decision | Why it ranks here |
> |---|---|---|
> | 10 | H-07 Window rule for Strategy B | With H-13 to H-16 it decides how often a Strategy B evaluation is incomplete. It must be fixed before the first B fixture is written `[Q1]` |

> - A missing bar at a fill reference is classed as a verified halt, a verified no-trade minute, or a data gap. A data gap is never priced at the next observed bar `[D3]`. Three choices inside that rule are **not** settled and are not on this list: they are H-11, H-12 and H-13 `[J4]`. The handling of a missing bar while a position is open is H-14, also not settled `[K3]`. Nor are the record for a day with a missing opening bar (H-15) or the previous-close rule (H-16) `[P1]` `[P2]`. Nor is the window rule for Strategy B (H-07) `[Q1]`.

SPEC §6:

> Which gate each item blocks `[C4]`: items 2 and 3 block the spec drafts and fixtures (gate S0). Item 10 is closed. Items 9 and 11 are needed at gate R2 and do not block Phase S, because fixtures supply their own gap classes and halt records. Item 12 is needed before R4 and does not block Phase S, because each of its three choices is a declared parameter `[J4]`. Item 13 likewise `[K3]`. Items 14 and 15 are needed before R3 and do not block Phase S, for the same reason `[P1]` `[P2]`. Item 16 is written in §4.5, §4.9 and §4.10 and waits on item 3 `[Q1]`. Item 17 is needed at gate R2 and does not block Phase S `[Q4]`. Item 18 does not block S0; it must be settled before any fixture is written in which a priced session follows an unpriced one (gate S2) `[Q1]`. The rest block a Phase R gate or the freeze, not Phase S `[D3]`.

> | # | Item | Needs |
> |---|---|---|
> | 3 | The window rule for Strategy B: the default setting, and what a data gap in either window does (§4.5, §4.9, §4.10) `[Q1]` | Your decision H-07. Not approved |
> | 16 | The 14-session window and the daily-volatility window when a value is missing. Rule written in §4.5 (F-B2), §4.9 (F-B10) and §4.10 (F-BX3) `[Q1]` `[Q2]` `[Q3]` | Your decision H-07. Not approved. It blocks gate S0 together with item 3 |
> | 17 | The first session the SPY paper trades, and the exchange's own record of early closes for each year of the sample `[Q4]` | Not established from the paper; no calendar source has been read. The warm-up dates in DATA §2 take the stricter reading |
> | 18 | Account equity `A` on the session after an unpriced session, in A and B. Share counts are computed from `A` (§0). No rule says what `A` is when the previous session has no recorded return. Found in revision 6 while writing the window fixtures; not written in this pass `[Q1]` | A rule, to be drafted with your decision H-13. Until then the expected share counts of a priced session that follows an unpriced one cannot be written |

CHECK, DATA §2 and REPORT:

> | # | Item | Who | Blocked by |
> |---|---|---|---|
> | 1.2 | Answer H-07 (the window rule for Strategy B, and what a data gap in either window does) `[Q1]` | You | — |
>
> | # | Item | Gate | Blocked by |
> |---|---|---|---|
> | 5.2 | Ingest; data contract; bar-convention proof; halt records and gap classes (SPEC §2.5); quality audit; a recovery attempt from the second source for every `G-data` gap in a regular session, the 16 warm-up sessions of Strategy B included `[D3]` `[J3]` `[K3]` `[Q4]` | R2 | 5.1, 2.8 |

> | Need | For | Minimum |
> |---|---|---|
> | Exchange calendar with early closes | Session bounds, and which bar is the last regular bar of a session. That bar gives Strategy B's previous close (SPEC §4.8) `[P1]`. The calendar also decides which days take a slot in Strategy B's two windows (SPEC §4.5, SPEC §4.9) `[Q1]` | An official exchange source for every year of the sample. Not yet identified or read |
> | Trading-halt records | Classing a missing bar at a fill reference, while a position is open, among the opening bars, at the previous close, or in a Strategy B window (SPEC §2.5, SPEC §2.6, SPEC §2.7, SPEC §4.5, SPEC §4.8, SPEC §4.9) `[K3]` `[P1]` `[P2]` `[Q1]` | An official source giving start and resumption times. Not yet identified or read `[D3]` |
> | A second, independently sourced vendor on an overlap | Reconciliation; and the only way to price a `G-data` gap, at a fill reference, while a position is open, among the opening bars, or at the previous close (VAL §8.5) `[J3]` `[K3]` `[P2]`. It must be unadjusted to recover a previous close (SPEC §4.8) `[P1]` | At least the most recent two years. A gap on a date outside the overlap cannot be recovered. That includes a gap in a Strategy B window, which then leaves 14 or 15 sessions unpriced (SPEC §4.5, SPEC §4.9) `[Q1]` |

> | File | Contents |
> |---|---|
> | `FINAL_USER_DECISIONS.md` | H-01 to H-16 with defaults and exact questions `[J4]` `[K3]` `[P1]` `[P2]`. H-07 was rewritten in revision 6 `[Q1]` |
> | `FINAL_CORRECTION_ADDENDUM_R6.md` | Revision 6, 27 December 2026: the rule for Strategy B's two historical windows when a value is missing, the code files' literal results, the warm-up dates, and one correction to the previous-close rule, with fixtures, a consistency check, and the remaining decisions |

---

## 10. Files changed

| File | What changed and why |
|---|---|
| `FINAL_STRATEGY_SPEC_REGISTER.md` | §4.5 rewritten (Q1). New §4.9 and §4.10 (Q2, Q3, Q4). §4.8: case 5, the evidence line and the code-files paragraph (Q3, Q5). §4.3: the daily-return sentence. §4.4: three rows and four fill-in rows. §4.1 and §4.6: one pointer each. §2.7: the open note replaced, one sentence added. §6: items 3 and 16 updated, items 17 and 18 added |
| `FINAL_VALIDATION_PROTOCOL.md` | Fourteen fixture specifications, B-32 to B-45; two pointers on B-9 and B-11. Assertions 16 to 18. One perturbation test, one grid row, the §8.1 unit, one paragraph and one sentence in §8.5. One gate note stating that S0 is not passed. One scope sentence on assertion 15 and one phrase in fixture B-26, both from revision 5, corrected because the new rules made them false as written |
| `FINAL_ARCHITECTURE_AND_THREAT_MODEL.md` | §5.2: one clause adding `history_start` to the manifest. §6: two `gap_context` values, four fields, an extended `window_source_dates`, three flags |
| `FINAL_USER_DECISIONS.md` | H-07 rewritten and marked not approved. One row added to H-03 and to H-16. The rank row for H-07, which had called the effect small. One clause in the settled list |
| `FINAL_DATA_AND_LICENCE_DECISION.md` | §2: the bars need corrected from 14 to 16 sessions, with the calculation, its source and its two unverified assumptions. Three rows extended to cover the windows |
| `FINAL_PREIMPLEMENTATION_CHECKLIST.md` | Items 1.2 and 5.2 reworded |
| `FINAL_RECONCILIATION_REPORT.md` | Header note and two rows in the file table. The verdict is unchanged: not ready for freeze |
| `FINAL_CHANGELOG.md` | Section Q, rows Q1 to Q5 |
| `FINAL_SUPPORTING_FILES_COMBINED.md` | Rebuilt from the seven supporting files |
| `FINAL_CORRECTION_ADDENDUM_R5.md` | One paragraph at the top pointing to this file. Its text is otherwise unchanged; the untouched copy is in `revision_5_2026-12-27/` |
| `README.md` (top folder) | Tree, reading order and the files-to-send row |

Not changed: folders 01 to 05, the six earlier copies, and every other addendum.

---

## 11. Cross-document consistency check

Run by script over the report and the seven supporting files after the last edit.

| # | Check | Result | Detail |
|---|---|---|---|
| 1 | SPEC §4.5 gives the 14-session window one deterministic rule. Each observation gets one status from six tests in a fixed order. `W-substitute` passes over verified market facts only; an unknown observation stops the scan and the session has no recorded return. `W-strict` separates a verified absence (flat decision) from a data gap (unresolved) | Pass | 29 statements agree |
| 2 | SPEC §4.9 keeps the three `B2` volatility calculations apart, with the returns and closes each needs. Volatility undefined by rule gives no trade (F-B5). Volatility unknown because of a data gap gives no recorded return when a position would be opened; neither F-B5 nor the 4× branch is applied to it | Pass | 27 statements agree |
| 3 | SPEC §4.10 keeps code files literal and does not claim that the code tells a halt from a data gap. Each code-file session carries an input status; a figure produced by passing over an unknown observation is kept for the reconciliation table only and the session counts as unpriced. The revision 5 statements about the 15:59 bar are corrected | Pass | 21 statements agree |
| 4 | The warm-up dates were recomputed by this script from 1 May 2007, weekdays less the closures in the cited notice, and agree with DATA §2 and SPEC §4.9: 14 sessions (11 April) for the paper band, 15 (10 April) for `B2-paper`, 16 (9 April) for both code calculations. The phrase "14 sessions before May 2007" no longer states the requirement | Pass | 17 statements agree; 17 session dates recomputed |
| 5 | SPEC §4.8 case 5 treats an empty previous session by evidence: any verified mixture of halt and no-trade minutes over the whole session gives no trading next session at zero; one data-gap or unclassified minute gives no recorded return. The close of `t − 2` is used in neither. Cases 1 to 4, 6 and 7 and the two-source table are word for word as revision 5 | Pass | 12 statements agree |
| 6 | VAL §8.5 states the consequence: a session whose band or volatility window is unresolved is unpriced and, unrecovered, makes the evaluation `incomplete`; a code file's literal figure does not make it complete. The three classes and the rest of §8.5 are unchanged | Pass | 13 statements agree |
| 7 | Fourteen fixture specifications (B-32 to B-45) state an expected output for every case the review listed, under both settings of `window_rule`. Three assertions, a perturbation test and a grid row carry the rules into the validation protocol. Nothing says a fixture was run | Pass | 19 statements agree; every expected output names its status or flag |
| 8 | The event ledger (ARCH §6) declares what the rules write: two new values of `gap_context`, four new fields with their values, an extended `window_source_dates`, and three new flags. Each is used in SPEC and VAL under the same name | Pass | 7 statements agree |
| 9 | H-07 is rewritten as a pending decision marked not approved, with a default, alternatives, a consequence, a provisional assumption and one question, and it covers both windows and the code files. H-03 and H-16 gained one row each. Every other decision is word for word as revision 5. No line calls any of them approved, and S0 is stated as not passed | Pass | 19 statements agree; 0 lines call them approved |
| 10 | Accepted text is word for word as in revision 5: all of Strategy A and SPEC §0 to §2.6, §2.7 but for its two closing paragraphs, §3, the position rules and sizing table of §4.2 and §4.3, §4.6 but for one clause, §4.7, the never-used list and data paragraphs of §4.8, §5; VAL §4, §6, §7, §8.2 to §8.4, §9, §10, assertions 1 to 15 but for one scope sentence, and every earlier fixture but for two pointers and one phrase in B-26 | Pass | 20 passages identical |
| 11 | No passage gives a zero return to a session whose window is unresolved, apart from the stated case in which no position is opened and the return is zero whatever the size. The new sections set no numeric threshold or tolerance and use no loose wording for which observation is taken | Pass | 0 exceptions; 0 numeric thresholds; 0 loose phrases |
| 12 | The Phase S prerequisites are as in revision 5 (S0: H-06, H-07, H-08 structure; H-09 before S6; H-05 not in Phase S). No line declares S0 passed, Phase S ready or the design ready for freeze | Pass | identical in VAL, CHECK, DEC, REPORT; VAL §1 and the SPEC §6 sentence gained only their notes on H-07 and items 16 and 17 |
| 13 | Fixture numbers are unique and every fixture cited anywhere exists | Pass | 89 fixtures; 0 duplicates; 0 dangling references |
| 14 | Every flag and ledger field used by SPEC or VAL exists in ARCH §6, including the four new fields and three new flags | Pass | 20 flags and 16 fields present; 0 undeclared |
| 15 | Every section cited by number exists in the file it names, including the new SPEC §4.9 and §4.10 | Pass | all section references resolve |
| 16 | Changes since revision 5 fall only in the sections this pass names. No line changed in any Strategy A section (SPEC §1, §2.1 to §2.6), in SPEC §0, §3, §4.2, §4.7 or §5, in VAL §4, §6, §7, §8.2 to §8.4, §9 or §10, or in ARCH outside one clause of §5.2 and §6 | Pass | see the table of sections touched |
| 17 | Every table row has the same number of columns as its header | Pass | 9 files; 0 mismatches |
| 18 | The combined file contains each of the seven supporting files word for word | Pass | 7 of 7 |
| 19 | Folders 01 to 05 and the six earlier copies (26 December, revisions 1 to 5) were not modified. The revision 5 copy matches the published revision 5 byte for byte | Pass | 97 files, none modified; matches the published copy |
| 20 | The reach figures follow from the window definitions, recomputed here on session indices alone: 14 sessions for the band, 15 for the paper volatility, `s + 1` to `s + 16` for MATLAB, `s + 2` to `s + 16` for Python, and the slot lists of B-32 and B-38 | Pass | 9 figures agree |

| File | Lines changed since revision 5 | Sections touched |
|---|---|---|
| REPORT | 4 | (header); 1. Verdict |
| SPEC | 176 | (header); 2.7 A missing opening bar `[P2]`; 4. Strategy B — specifications; 4.1 Shared definitions; 4.3 Sizing; 4.4 Paper against code, point by point; 4.5 The 14-session window when a value is missing `[Q1]`; 4.6 Executable B specifications; 4.8 The previous-session close `PC` `[P1]`; 4.9 The daily-volatility window of `B2` `[Q2]`; 4.10 Code files: the literal result and the status of its inputs `[Q3]`; 6. Unresolved before any spec can be frozen |
| VAL | 37 | (header); 1. Gates; 2. Synthetic fixtures; 3. Causality tests and the event ledger; 5. Cost and execution stress; 8.1 Unit and estimators; 8.5 Sessions with no recorded return `[J3]` `[K1]` |
| ARCH | 11 | (header); 5.2 How a manifest enters; 6. Event ledger |
| DEC | 15 | (header); Order of consequence; H-03 — Strategy B history · USER DECISION; H-07 — The window rule for Strategy B when a value is missing · NOT APPROVED; H-16 — Strategy B's previous-session close when the bar is missing (F-B9) · NOT APPROVED; Not decisions — settled unless you object |
| CHECK | 4 | (header); Stage 1 — Decisions that unblock synthetic work `[C4]`; Stage 5 — Real data, inside the run zone only (Phase R) |
| DATA | 25 | (header); 2. What the project needs from a source |

The addendum itself: 257 quoted lines, each found word for word in the file it is attributed to.

**What this check does and does not show.** It shows that the documents say the same thing in every place, that the dates follow from the stated window lengths and the cited closures, that accepted text did not move, and that nothing is called approved. It does not show that the rule is right. The rule's support is in §2: the paper's two formulas, the code lines, and reasoning from them. **Independent read before issue.** Because agreement between documents proves nothing about the rule, the new sections were given cold to a second reviewer with no access to my reasoning. It confirmed the arithmetic: every reach figure, slot list, warm-up count and date. It also found that the rules as first drafted were not yet deterministic. Each finding was checked against the text. These were real and are corrected in the passages quoted above:
- **The start of the history was undefined.** A session before the first day of the data could be read as an unknown observation or as too little history, with opposite outcomes, and a short file turned would-be unpriced sessions into zeros. Now: a declared `history_start`, and warm-up sessions outside the evaluated sample.
- **Window statuses could overlap.** They are now tested in a stated order.
- **The no-position exception** for unknown `B2` volatility was stated in SPEC §4.9 and contradicted in five other places. It is now stated in each.
- **The claim that a data gap never leads to the code's 4× branch** was true for an absent bar or day and false for a non-finite value in a kept row. It is limited accordingly, and the loader behaviour is marked not verified.
- **An unresolved band** was said to leave the session unpriced unconditionally. It binds only a decision that is actually taken.
- **SPEC §4.8** said its cases were tested in table order, which they could not be. The order is now stated, with recovery of an invalid bar and a second-source bar that contradicts a no-trade class.
- **Assertions 15 and 17, and fixtures B-9, B-11, B-26, B-32, B-40, B-41 and B-44**, were scoped or completed.

Left as they are, and known: the word "strict" has three uses (`W-strict`, `pc_rule = strict`, and older text); `pc_status = undefined` has two kinds told apart by flag; SPEC §0 says post-close bars are excluded before anything is computed, which the code files do not follow; no fixture yet covers a volatility window of equal returns. None changes an outcome.

The corrected text was not read cold a second time. The script checks that it is consistent; it does not show that no further gap of this kind remains.

---

## 12. Remaining user decisions

None of these is answered. A provisional planning assumption exists for each so that drafting can proceed. It is not an approval.

| # | Decision | Needed before | Status |
|---|---|---|---|
| H-01 | Data-rights route, before any download | Any real data (R0) | Open |
| H-02 | Primary source for Strategy A (QQQ, TQQQ; 2016 onward) | Any real data (R0) | Open |
| H-03 | Strategy B history | Any real data (R0) | Open. One row added in revision 6 (the history needed) |
| H-04 | Quote or trade data | Any real data (R0) | Open |
| H-05 | Broker and margin | The cost and margin grid (R4) | Open |
| H-06 | Which Strategy B signal is evaluated | Specifications and fixtures (S0) | Open |
| H-07 | The window rule for Strategy B when a value is missing | Specifications and fixtures (S0) | Open. Not approved. Rewritten in revision 6 |
| H-08 | Economic hurdle, cost range and horizon | Structure: S0. Numbers: statistics (R7) | Open |
| H-09 | Run zone | The run zone (S6, then R1) | Open |
| H-10 | Output tier, and your Claude plan | Any real data (R0) | Open |
| H-11 | Order lifetime when a fill-reference bar is missing (F-AX3) | The first `-exec` run on real data (R4) | Open. Not approved |
| H-12 | Result of record for a verified no-trade minute | The first `-exec` run on real data (R4) | Open. Not approved |
| H-13 | Sessions with no recorded return | The first `-exec` run on real data (R4) | Open. Not approved. One related open item raised in revision 6 (SPEC §6 item 18) |
| H-14 | A missing bar while a position is open (F-AX4, F-BX1) | The first `-exec` run on real data (R4) | Open. Not approved |
| H-15 | How a day with a missing opening bar is recorded (F-AX5, F-BX2) | The first run of any file on real data (R3) | Open. Not approved |
| H-16 | Strategy B's previous-session close when the bar is missing (F-B9) | The first run of any file on real data (R3) | Open. Not approved. One row added in revision 6 (case 5) |

**What H-07 asks you to decide.** Three things, put as one question in the register:
1. The default setting: `W-substitute` limited to verified market facts (recommended), or `W-strict`.
2. Whether an unrecovered data gap in a window that a decision depends on leaves the session with no recorded return (recommended), or is passed over as the code does. The one exception is a `B2` session whose volatility alone is unknown and in which no position is opened: its return is zero at any size.
3. Whether a code file's literal figure may count toward a complete evaluation when it passed over such a gap. Recommended: no.

Open items that are not decisions of yours but are still open: SPEC §6 items 5 to 9, 11, 17 and 18; the vendor and broker questions in the checklist.

---

## 13. Gates still blocked

| Gate | Blocked by | Why |
|---|---|---|
| S0, specification decisions recorded | H-06, H-07, the H-08 structure | None is answered. This pass wrote the rule H-07 would approve; it did not and could not answer it |
| S1, spec drafts reviewed | S0 | A spec file cannot be hashed while its window rule and signal reading are provisional |
| S2, fixtures written | S0; and SPEC §6 item 18 for fixtures in which a priced session follows an unpriced one | Fixtures are written from frozen spec text |
| S3 to S5 | S2 | No engine or fixture exists |
| S6, run-zone prototype | H-09 | Unanswered |
| R0 onward, anything with real data | H-01 to H-04, H-10; vendor answers in writing; the run zone | No source is cleared for use |
| R2, data audit | An official exchange calendar with early closes; an official source of halt records; each vendor's convention for a minute with no trade | None has been identified or read. The window rule cannot class a single gap without them |
| R3, first run of any file | H-15, H-16 | Not approved |
| R4, first `-exec` run | H-05, H-11 to H-14 | Not approved |

H-15 and H-16 stay provisional parameters for synthetic work. Phase S is not declared ready and S0 is not passed.

---

## 14. What was not changed

Every Strategy A rule. The band formulas, the position rules and the sizing table. The timing and fill rules. The gap classes and every result of record in SPEC §2.5 and §2.6. The record for a missing opening bar. Cases 1 to 4, 6 and 7 of the previous-close rule and its two-source table. The three completeness classes and the incompleteness rule. The promotion bar. The cost model and the margin scenarios. Every vendor and licence finding. Decisions H-01, H-02, H-04 to H-06 and H-08 to H-15.
