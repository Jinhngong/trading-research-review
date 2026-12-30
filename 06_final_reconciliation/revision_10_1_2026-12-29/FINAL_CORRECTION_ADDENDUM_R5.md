# FINAL_CORRECTION_ADDENDUM_R5.md

**Revision 5 of the final reconciliation package.** Prepared 27 December 2026.

This pass closes the two specification gaps named by the sixth independent review. The review accepted K1 to K4 in principle; they were not reopened. This was a document correction only: no engine code, no fixture files, no fixture runs, no tests, no backtests, no data, no vendor contact, no purchase. The package is a research blueprint in draft. Nothing in it claims that either strategy is profitable or executable.

**Later revision.** `FINAL_CORRECTION_ADDENDUM_R6.md` (revision 6, the same day) changes three things in this file. Case 5 of the previous-close rule now covers a whole session of verified no-trade minutes. The statement that the code's behaviour for an absent 15:59 bar is not verified is withdrawn: it was read from the code. The windows left open as item 16 now have a rule. Where the two files differ, revision 6 governs.

How to read this file:
- The two corrections have tags `P1` and `P2`. The same tag marks every changed passage inside the final files. The letter L was skipped because `L1` names the opening-range low; M, N and O name changelog rows; P matches the changelog section for this revision.
- A quoted block is revised text, word for word as it now stands in the named file. The blocks were cut from the files by script.
- This file adds to the four earlier addenda. Where they differ, this one governs.
- Revision 4 is kept in `revision_4_2026-12-27/`. Earlier copies are in `revision_3_2026-12-27/`, `revision_2_2026-12-27/`, `revision_1_2026-12-27/` and `as_issued_2026-12-26/`.
- File short names: SPEC, VAL, CHECK, DEC, ARCH, DATA, REPORT, as in `FINAL_CHANGELOG.md`.
- Evidence: the definition of the previous close rests on the earlier passes (paper p.7; the public code, as read in the Medium source reconciliation). Everything else here is INFERENCE from the package's own text. No new external source was read.

---

## 1. Summary

| Tag | Gap | Resolution | New decision | Files changed |
|---|---|---|---|---|
| P1 | Strategy B's previous-session close had no rule for a missing or invalid last bar | New SPEC §4.8. The bar is fixed by the exchange calendar. Seven cases are tested in order and each has one outcome. Nothing is substituted across sessions | H-16, not approved | SPEC, VAL, ARCH, DATA, DEC, CHECK |
| P2 | A missing opening bar gave a zero-return no-trade day whatever the cause | New SPEC §2.7. The trading rule is unchanged. The record depends on the cause: zero for a verified halt or a verified no-trade minute; no return recorded for a data gap | H-15, not approved | SPEC, VAL, ARCH, DATA, DEC, CHECK |

Three things you should know before reading the detail:
- **Recommendation on P2.** Yes, a session whose opening bar is missing by data gap should be unpriced, not zero. Section 3 gives the reason and the consequence for VAL §8.5.
- **One judgment call in P1.** When the last bar is missing and every minute after the latest existing bar is a verified halt or a verified no-trade minute, the default carries that bar's close. It is the same session's last regular traded price, it is flagged, and a stricter setting that never carries is defined and tested by the same fixture. You choose under H-16.
- **One neighbouring gap found and left open.** Two other Strategy B inputs are built from earlier sessions: the 14-session window and the daily-volatility window. Neither rule distinguishes a data gap from a market fact. This is recorded as SPEC §6 item 16 and noted under H-07, which already blocks the Phase S freeze. It is not written in this pass.

---

## 2. P1 — Strategy B's previous-session close

**Finding.** The bands of session `t` use `PC[t]`. SPEC §4.1 defined it as the previous session's last regular one-minute close and said nothing about a missing or invalid bar. Revision 4 recorded that as open.

**Resolution.** SPEC §4.8, FILL-IN F-B9. Each point the review listed has one answer.

| Point raised | Answer | Where |
|---|---|---|
| Missing previous-session final bar | If every minute after the latest existing regular bar of that session is a verified halt or a verified no-trade minute, that bar's close is the previous close, flagged. If any of those minutes is a data gap, the close is unknown and the next session has no recorded return | Cases 2 and 3 |
| Missing or invalid close | An invalid close is treated as a data gap. It is not repaired and not replaced by the bar's open, high or low. "Invalid" has a fixed meaning with no outlier test | Case 4 |
| Early-close sessions | The calendar close decides which bar is the last regular bar. A bar stamped at or after that close is never used | Case 6 |
| A close in one source but not the other | Four situations, each with one rule. A second-source close is used only under the pre-run recovery procedure, only from a licensed unadjusted series with its own bar-convention proof. Differing values are never averaged or chosen by result | The two-source table; case 7 |
| Paper and code variants | One missing-data rule for all files. `.text` and `.code` take the same raw close and differ only in the dividend step. Code files keep the notebook's choice of bar | The last block of §4.8 |
| No older close, no forward fill, no mixed adjustment | Stated as a list of five things never used | "Never used for `PC`" |

Limits, stated plainly:
- Carrying the close under verified evidence is INFERENCE: with no trade after that bar, its close is the session's last regular traded price. It was not checked against any exchange's closing-price rules (NOT VERIFIED).
- What the public code does when the bar stamped 15:59 is absent was not established in the code review (NOT VERIFIED). No code behaviour is claimed for that case.
- The rule depends on three sources that have not been identified or licensed: an official exchange calendar, official halt records, and an unadjusted second source.

**Revised passages.**

*SPEC §4.8 — new, in full.*

> ### 4.8 The previous-session close `PC` `[P1]`
>
> Pending your decision H-16. Not approved. FILL-IN F-B9. It closes item 14 of §6.
>
> **Definition.** `PC_raw[t]` is the close of the last regular one-minute bar of session `t − 1`.
> - Session `t − 1` is the previous session on the exchange calendar, not the previous session present in the data.
> - The last regular bar starts at `T_close − 1 min` of that session (§0): bar 15:59 on a full day, bar 12:59 when the calendar close is 13:00.
> - The price is as traded, from the unadjusted series.
> - Paper files and `.text`: `PC = PC_raw`. Code files and `.code`: `PC = PC_raw` less the cash dividend whose ex-dividend date is `t`.
> - Evidence: the paper's formula writes the close at 16:00 (p.7). The public code takes the close of the bar stamped 15:59 and subtracts the dividend (the Medium source reconciliation, in its row on the prior close). The official closing-auction price is a third value and is not used.
>
> **Cases.** Parameter `pc_rule`, default `carry_verified`. The cases are tested in this order.
>
> | # | Case | Rule | Recorded as |
> |---|---|---|---|
> | 1 | The last regular bar of `t − 1` exists and its close is valid | `PC_raw` is that close | `pc_status = last_bar` |
> | 2 | That bar is missing. Every minute from the latest existing regular bar of `t − 1` to `T_close` has class `G-halt` or `G-notrade` | No trade printed after that bar, so its close is the last regular traded price of `t − 1`. `PC_raw` is that close | `pc_status = carried`, with the bar's time; flag `pc_carried` |
> | 3 | That bar is missing, and any of those minutes has class `G-data` or no class | `PC_raw` is unknown. Nothing is put in its place. The bands of session `t` cannot be formed, and a system with the missing bar would have formed them. Session `t` has no recorded return | `pc_status = undefined`; `data_quality_unresolved`; `gap_context = previous_close` |
> | 4 | The bar exists and its close is invalid | As case 3. The value is not repaired and not replaced by the bar's open, high or low | As case 3 |
> | 5 | Session `t − 1` has no regular bar at all | Verified halt for the whole session: `PC_raw` is undefined for any system, so there is no trading in session `t`; zero return. Otherwise as case 3 | `pc_status = undefined`; `no_trade_pc_undefined`, or as case 3 |
> | 6 | Session `t − 1` closed early | The calendar close decides which bar is the last regular bar. A bar stamped at or after `T_close` is not a regular bar and is never used, whatever the vendor supplies. Cases 1 to 5 then apply | As the case that applies |
> | 7 | A recovered bar is available from the second source (see below) | Tested before cases 3 and 4. `PC_raw` is the recovered close | `pc_status = recovered`; `recovered_second_source` |
>
> - *Invalid* means: not a finite number greater than zero; or outside the bar's own low-to-high range; or marked invalid by the vendor's own flag. A close is not rejected for being far from its neighbours. No outlier test and no threshold is set.
> - Under the alternative setting `strict`, case 2 is not used. A missing last bar with verified evidence gives `PC_raw` undefined, no trading in session `t` and a zero return, flagged `no_trade_pc_undefined`.
> - The setting is written in the specification file, so the spec hash in the trial ledger covers it.
>
> **Never used for `PC`.**
> - A close from session `t − 2` or earlier.
> - A forward-filled value. The canonical data layer stores none (§4.5).
> - A bar after the calendar close, a pre-market price or an after-hours price.
> - The official daily close or closing-auction price as a stand-in. It is a different definition. Using it would be a separate registered reading with its own daily source, not a fallback.
> - An adjusted series. `PC_raw` always comes from the unadjusted series. The dividend step is applied once, to the raw value, from the corporate-action record. If an ex-dividend date has no dividend amount in that record, `PC` is undefined for code files and `.code` only, as case 3.
>
> **One source has the close and the other does not.**
>
> | Situation | Rule |
> |---|---|
> | The primary source has the bar; the second source lacks it | The primary value is used. The difference is logged at R2 and has no effect |
> | The primary source lacks the bar; the second source has it | Recovery under VAL §8.5: done for every such gap before any strategy run, never by reference to a result. The second-source bar is used only if that source is licensed, unadjusted, and has its own bar-convention proof. Otherwise case 3 |
> | Both have the bar and the values differ | The primary value is used. The difference goes in the reconciliation report (R3). Values are not averaged and not chosen by result. No tolerance is set here |
> | The second source supplies only an adjusted series | Not used |
>
> **Paper, code and executable files use the same missing-data rule.**
> - Paper files, `.text` and `.code` use cases 1 to 7 as written. `.text` and `.code` take the same `PC_raw` and differ only in the dividend step.
> - Code files keep the notebook's choice of bar, the one stamped 15:59 with no calendar (§4.4), because they exist to reproduce the code. When that bar is missing or invalid they apply cases 2 to 5 and 7 as a fill-in, flagged. What the public code itself does when the 15:59 bar is absent was not established in the code review (NOT VERIFIED), so no code behaviour is claimed for that case.
>
> **What this means for data.**
> - The exchange calendar, with early closes, decides which bar is the previous close.
> - Halt records decide whether case 2 or case 5 may be used.
> - Only an unadjusted second source can recover a previous close, and only on dates it covers.
> - The dividend record is needed for code files and `.code`.
>
> **Effect on completeness.** One data gap in the last regular minute of a session leaves the next session unpriced. Unrecovered, it makes the evaluation `incomplete` (VAL §8.5).

*SPEC §4.1, §4.4 and the fill-in table.*

> - `PC[t]` is the previous session's last regular one-minute close. Paper: raw. Code: less the cash dividend on the ex-dividend date. Which bar that is, and what happens when it is missing or invalid, is in §4.8 `[P1]`.

> | Point | Paper files | Code files |
> |---|---|---|
> | Previous close missing or invalid | §4.8 (FILL-IN F-B9) `[P1]` | The bar stamped 15:59 is used. Behaviour when it is absent was not established (NOT VERIFIED); §4.8 applies as a fill-in |

> | # | Point | Rule used |
> |---|---|---|
> | F-B9 | Previous-session close missing, invalid, or after an early close | §4.8 `[P1]` |

*VAL §3 assertion 15. ARCH §6.*

> 15. Every Strategy B session carries `pc_status`. `PC_raw` is taken only from the last regular bar of the previous calendar session, from the latest existing regular bar of that session under verified evidence, or from a recovered bar. It is never taken from an earlier session, from a bar at or after the calendar close, or from an adjusted series `[P1]`.

> | Field | Meaning |
> |---|---|
> | `pc_status` | Strategy B, once per session: `last_bar`, `carried`, `recovered` or `undefined`, with the date, time and source of the bar used and, for code files and `.code`, the dividend subtracted (SPEC §4.8) `[P1]` |

*DATA §2.*

> | Need | For | Minimum |
> |---|---|---|
> | Exchange calendar with early closes | Session bounds, and which bar is the last regular bar of a session. That bar gives Strategy B's previous close (SPEC §4.8) `[P1]` | An official exchange source for every year of the sample. Not yet identified or read |
> | A second, independently sourced vendor on an overlap | Reconciliation; and the only way to price a `G-data` gap, at a fill reference, while a position is open, among the opening bars, or at the previous close (VAL §8.5) `[J3]` `[K3]` `[P2]`. It must be unadjusted to recover a previous close (SPEC §4.8) `[P1]` | At least the most recent two years. A gap on a date outside the overlap cannot be recovered |

*DEC H-16 — new, in full.*

> ## H-16 — Strategy B's previous-session close when the bar is missing (F-B9) · NOT APPROVED
>
> | | |
> |---|---|
> | Research resolves | The bands of session `t` need the previous session's close. The papers and the code review give no rule for a missing or invalid last bar. `FINAL_STRATEGY_SPEC_REGISTER.md` §4.8 now gives one: seven cases, tested in order, each with one outcome `[P1]` |
> | Needs you | Whether the close may be carried from the latest existing bar of the same session when the evidence shows nothing traded after it |
> | Recommended default | `carry_verified`. A valid last regular bar is used. If it is missing and every minute to the close is a verified halt or a verified no-trade minute, the latest existing regular bar of the same session gives the close, flagged. If any of those minutes is a data gap, or the close is invalid, nothing is substituted and the next session has no recorded return, after a recovery attempt. An older close, a forward-filled value, a bar after the calendar close and an adjusted series are never used |
> | Alternatives | (a) `strict`: never carry. A missing last bar with verified evidence means no trading the next session, at zero. (b) The official daily close as the definition. It is a different number from the last one-minute close, needs a licensed daily source, and would be a separate registered reading, not a fallback. Not recommended as a substitute |
> | Source implications | The exchange calendar with early closes decides which bar is the close. Halt records decide whether carrying is allowed. Only an unadjusted second source can recover a close, and only on dates it covers. The dividend record is needed for the code reading. None of these sources has been licensed or read |
> | Consequence of the default | One data gap in the last regular minute of a session leaves the next session unpriced and, with H-13, the evaluation incomplete |
> | PA-16 | `carry_verified`, §4.8 as written. Not approved |
> | **Question** | **Do you accept the §4.8 rule for a missing or invalid previous-session close, including carrying the close from the same session under verified evidence?** |

---

## 3. P2 — a missing opening bar

**Finding.** F-A1 and F-B1 send no order when an opening-range bar or the 09:30 bar is missing. That is a trading rule and it stands. The fault was in the record: the day was entered as a zero-return no-trade day whatever the cause. A hole in the data file was treated like a market that did not trade.

**Recommendation.** Such sessions should be unpriced when the cause is a data gap. A no-trade day is a true zero only when a system holding complete data would also not have traded. With a verified halt or a verified no-trade minute that holds: the bar did not exist for anyone. With a data gap it does not: the market may have traded, and a system with the bar would have formed its signal and may have placed an order.

**Resolution.** SPEC §2.7, FILL-IN F-AX5 and F-BX2.

| Cause of the missing bar | Record |
|---|---|
| Verified trading halt | No trade; zero return; flagged `no_trade_opening_verified`; listed |
| Verified no-trade interval | The same |
| Vendor outage or unexplained gap | No order is modelled. No return is recorded. The session is unpriced, after a recovery attempt from a second licensed source |

- It applies to both strategies and to paper and `-exec` files alike. For Strategy A the bars are 09:30 to 09:34, plus 09:35 for the paper file and for `E2`. For Strategy B the bar is 09:30.
- Code files keep the notebooks' behaviour, because they exist to reproduce it. Affected sessions are listed.
- The question raised inside H-14 in revision 4 is now its own decision, H-15.

**Consequences for the completeness rule in VAL §8.5.**
1. A session unpriced for this reason counts like any other. One of them, unrecovered, makes the evaluation `incomplete`: no headline metric and no promotion proposal.
2. A verified no-trade day stays a zero and does not affect completeness. It is listed separately from days with no trade by rule.
3. Completeness now depends on more minutes: the opening bars of every session, and for Strategy B the last regular bar of the session before. Until revision 4 it depended only on fill references; revision 4 added the minutes in which a position was open.
4. More evaluations may be classed incomplete than before. That reflects the data. The earlier zero hid these sessions among true no-trade days.
5. The three classes and the rest of §8.5 are unchanged, and H-13 is still pending.

**Revised passages.**

*SPEC §2.7 — new, in full.*

> ### 2.7 A missing opening bar `[P2]`
>
> Pending your decision H-15. Not approved. FILL-IN F-AX5 for Strategy A and F-BX2 for Strategy B. It applies to every paper and `-exec` file of both strategies.
>
> The trading rule does not change. F-A1 and F-B1 still send no order when an opening bar is missing. What changes is how that session is recorded.
>
> **Principle.** A day with no trade is recorded as a zero return only when a system holding complete data would also not have traded. That is true of a rule outcome, such as `d = 0`, and of a verified market fact. It is not true of a hole in the data file: the market may have traded, and a system with the missing bar would have formed its signal and may have placed an order. That outcome is unknown, and an unknown outcome is not entered as zero.
>
> **Which bars are opening inputs.**
>
> | Strategy and file | Bars |
> |---|---|
> | A, paper files | 09:30 to 09:34 (the opening range) and 09:35 (the entry bar) |
> | A, `-exec` files | 09:30 to 09:34 (the opening range; 09:34 is also the decision bar). For `E2`, also 09:35, its decision bar. A missing fill-reference bar follows §2.5 |
> | B, paper and `-exec` files | 09:30, which gives `Oday` |
>
> Strategy B's previous-session close is the subject of §4.8.
>
> **How the session is recorded.** Parameter `opening_gap_record`, default `by_cause`.
>
> | Class of the missing bar (§2.5) | What is known | Record | Flag |
> |---|---|---|---|
> | `G-halt` | No trade printed in that minute. A system with complete data would have had no bar either, and F-A1 or F-B1 would have sent no order | No trade; zero return; counted and listed | `no_trade_opening_verified` |
> | `G-notrade` | The same | The same | `no_trade_opening_verified` |
> | `G-data`, or no class supplied | Nothing. The market may have traded | No order is modelled. No return is recorded. The session is unpriced | `data_quality_unresolved` |
>
> - If several opening bars are missing, each needs its own class. One `G-data` bar makes the session `G-data`.
> - Recovery from a second licensed source is attempted first, before any strategy run (VAL §8.5). A recovered bar is used only from an unadjusted series with its own bar-convention proof. The session is then priced by the ordinary rules and carries `recovered_second_source`, also when the other range bars come from the primary source.
> - Every affected row carries `gap_class` and `gap_context = opening_input` (ARCH §6).
> - Every result table lists the verified no-trade days separately from days with no trade by rule, with their dates.
> - Under the alternative setting `unpriced_any`, every row of the table records no return.
> - The setting is written in the specification file, so the spec hash in the trial ledger covers it.
> - The revision 4 behaviour, zero whatever the cause, is withdrawn. It is not a setting.
>
> **Code files.** They exist to reproduce the notebooks, which use the next rows (A) or the first available bar's open (B) when an opening bar is absent (§1.3, §4.4). That behaviour is kept. A code-file session that touched a missing opening bar is listed with its gap class beside the replication result.
>
> **Effect on completeness.** A session left unpriced here counts like any other unpriced session. One of them, unrecovered, makes the evaluation `incomplete` (VAL §8.5).
>
> **Not covered here.** Two Strategy B inputs are built from several earlier sessions: the 14-session window of §4.5, and the daily-volatility window of `B2` (F-B5). Neither rule yet distinguishes a session that lacks a value because of a data gap from one that lacks it because of a market fact such as an early close. The principle above would apply to them. That is item 16 of §6. It is not written in this pass.

*SPEC §1.1, §2.5, §2.6, §4.4 and the fill-in table.*

> | # | Point | Rule used | Basis |
> |---|---|---|---|
> | F-A1 | Opening-range bars | Five one-minute bars by clock; if any is missing, or bar 09:35 is missing, no trade, logged. How the session is then recorded depends on why the bar is missing (§2.7) `[P2]` | Both notebooks use one-minute bars but count rows, not clock time |

> The zero in the `G-notrade` row is a convention of the modelled order, which found no proxy price inside its lifetime. It is not an observation that a real order went unfilled. Here this register enters a return for a session whose real outcome is unknown, which is why it is a pending decision (H-12). A second such case, found in revision 4, was a no-trade day caused by a data gap in an opening bar. §2.7 removes it `[P2]`. The decision is recorded with "no return recorded" among the alternatives `[J4]`.

> **Opening bars and the previous close.** A missing opening-range bar and a missing 09:30 bar are handled by §2.7. Strategy B's previous-session close is handled by §4.8 `[P1]` `[P2]`.

> | Point | Paper files | Code files |
> |---|---|---|
> | Missing 09:30 bar | No trading that session (FILL-IN F-B1). Recorded by cause, §2.7 `[P2]` | First available bar's open is used (cell 7 L41) |

> | # | Point | Rule used |
> |---|---|---|
> | F-B1 | 09:30 bar missing | No trading that session. Recorded by cause, §2.7 `[P2]` |

*VAL §8.1 and §8.5.*

> | Item | Use | Limit |
> |---|---|---|
> | Unit of observation | Daily net portfolio return, zero on no-trade days. A session with no recorded return is not a no-trade day and is never entered as zero (§8.5) `[J3]`. A day on which no order was modelled because an input was missing by data gap is such a session, not a no-trade day (SPEC §2.7, SPEC §4.8) `[P2]` | Trade-level statistics overstate evidence in B, where trades within a day are dependent |

> A session has no recorded return when its outcome exists in the market but cannot be priced from the data held: flags `execution_unobservable` and `data_quality_unresolved` (SPEC §2.5, SPEC §2.6, SPEC §2.7, SPEC §4.8). These are called *unpriced sessions* here.

> **A missing input before any order `[P2]`.** A session is also unpriced when no order was modelled because an input was missing by data gap: an opening-range bar or the 09:30 bar (SPEC §2.7), or the previous-session close (SPEC §4.8). Revision 4 recorded those days as zero-return no-trade days.
> - They count like any other unpriced session. Recovery is attempted first, under step 1. One of them left unrecovered makes the cell `incomplete`.
> - A no-trade day caused by a verified halt or a verified no-trade minute stays a zero. It is flagged, listed, and does not affect completeness.
> - Completeness therefore depends on more than the minutes in which a position was open. It also depends on the opening bars of every session: five or six for Strategy A, one for Strategy B, and for Strategy B the last regular bar of the session before.
> - The earlier zero hid these sessions among true no-trade days. The count of incomplete evaluations may rise. That reflects the data, not a change to either strategy.

*VAL §3 assertion 14.*

> 14. A zero-return no-trade day is recorded only for a rule outcome or a verified market fact. No session is a zero-return no-trade day because an opening input or the previous close was missing by `G-data`: such a session has no recorded return unless the bar was recovered (SPEC §2.7, SPEC §4.8) `[P2]`.

*DEC H-15 — new, in full. DEC H-14 — the row and question that changed. DEC H-07 — one added row.*

> ## H-15 — How a day with a missing opening bar is recorded (F-AX5, F-BX2) · NOT APPROVED
>
> | | |
> |---|---|
> | Research resolves | F-A1 and F-B1 send no order when an opening-range bar or the 09:30 bar is missing. Recorded as zero, that covers two different things: a market that did not trade, and a data file with a hole. In the second case a system with complete data would have formed its signal and may have traded, so the outcome is unknown (`FINAL_STRATEGY_SPEC_REGISTER.md` §2.7) `[P2]` |
> | Needs you | Whether a day whose opening bar is missing by data gap is unpriced instead of zero |
> | Recommended default | Record by cause (`by_cause`). Verified halt or verified no-trade minute: no trade, zero return, flagged and listed. Data gap or no evidence: no return recorded, after a recovery attempt from a second licensed source. The trading rule itself is unchanged |
> | Alternatives | Stricter (`unpriced_any`): any missing opening bar leaves the session unpriced, whatever the cause. Simpler, and it discards days on which the evidence shows the market did not trade. The revision 4 behaviour, zero whatever the cause, is withdrawn and is not offered |
> | Consequence of the default | With H-13, one unrecovered data gap in an opening bar makes the whole evaluation incomplete. Opening bars exist in every session, so more minutes now matter: five or six a session for Strategy A and one for Strategy B. Recovery needs a second source, which the data plan has for an overlap period only |
> | PA-15 | By cause. Not approved |
> | **Question** | **Should a day whose opening bar is missing by data gap be recorded as unpriced, with zero kept only for a verified halt or a verified no-trade minute?** |

> | Moved | The question about F-A1 and F-B1 days, raised here in revision 4, is now its own decision, H-15 `[P2]` |
> | **Question** | **Do you accept the §2.6 treatment of a missing bar while a position is open?** |

> | Added in revision 5 | Neither setting yet says what happens when a window session lacks the minute because of a data gap, not an early close. The same holds for the daily-volatility window. Listed as item 16 of `FINAL_STRATEGY_SPEC_REGISTER.md` §6, to be drafted with this decision `[P2]` |

---

## 4. Synthetic fixtures

Ten fixtures are added to VAL §2. Each states its expected output. None has been written as a file and none has been run.

> | # | Situation | What differs by spec |
> |---|---|---|
> | A-41 | A bar among 09:30–09:34 is missing, by class. Paper and `-exec` | `G-halt` or `G-notrade`: no order, zero return, `no_trade_opening_verified`, listed. `G-data`, or no class supplied: no order, no return recorded, `data_quality_unresolved`, `gap_context = opening_input`. The same `G-data` bar present in the second source: priced by the ordinary rules, `recovered_second_source`. Two bars missing, one verified and one `G-data`: no return recorded. Setting `unpriced_any`: no return recorded in every case `[P2]` |
> | A-42 | Bar 09:35 is missing, by class. Paper file (its entry bar) and `E2` (its decision bar) | As A-41 for each. `E1` is unaffected, because it does not read that bar `[P2]` |
> | A-43 | A result series in which one session is as the `G-data` case of A-41; the same series with that bar classed `G-halt` | First: cell classed `incomplete`, no headline metric (§8.5). Second: cell classed `complete`; the day is a zero and is listed as a verified no-trade day `[P2]` |
> | B-25 | The 09:30 bar is missing, by class. Paper and `-exec` | As A-41, with one bar. A cell containing the `G-data` case: `incomplete`, as A-43 `[P2]` |
> | B-26 | The last regular bar of session `t − 1` is missing; the latest existing regular bar is 15:52; by class | `G-halt` or `G-notrade` for every minute 15:53–15:59: `PC_raw` is the 15:52 close, `pc_status = carried`, `pc_carried`. Any of those minutes `G-data` or unclassed: session `t` has no recorded return, `data_quality_unresolved`, `gap_context = previous_close`. Changing any bar of session `t − 2` changes nothing. Setting `strict`, verified case: no trading in `t`, zero, `no_trade_pc_undefined` `[P1]` |
> | B-27 | The last regular bar of `t − 1` exists and its close is zero, negative, not a number, or outside the bar's low-to-high range; and a valid close far from the previous bar's | Invalid: session `t` has no recorded return; the value is not replaced by the bar's open, high or low. Far but valid: used as it is `[P1]` |
> | B-28 | Session `t − 1` closed at 13:00. The file also holds vendor bars from 13:00 to 15:59 | `PC_raw` is the close of bar 12:59, `pc_status = last_bar`. No later bar is used. With bar 12:59 missing: B-26 applies, counted to 13:00. Code file: the bar stamped 15:59 is used, as the notebook does `[P1]` |
> | B-29 | The last regular bar of `t − 1`, in two sources | Primary has it, second lacks it: primary used; logged. Primary lacks it, second (unadjusted, with convention proof) has it: `pc_status = recovered`, `recovered_second_source`, session `t` priced. Primary lacks it, second holds only an adjusted series: not used; no recorded return. Both have it and differ: primary used; difference reported; result unchanged `[P1]` |
> | B-30 | Session `t` is an ex-dividend date; `PC_raw` comes from B-26 (carried) and from B-29 (recovered) | `.text` and paper files use `PC_raw`. `.code` and code files use `PC_raw` less the dividend, subtracted once. No dividend amount in the record for that date: `.code` and code files have no recorded return for `t`; `.text` is unaffected `[P1]` |
> | B-31 | Session `t − 1` has no regular bar at all, by cause | Verified halt for the whole session: `pc_status = undefined`, no trading in `t`, zero return, `no_trade_pc_undefined`. Data gap or no class: no recorded return for `t`. The close of `t − 2` is not used in either case `[P1]` |

Two existing fixtures now point to them:

> | # | Situation | What differs by spec |
> |---|---|---|
> | A-11 | A one-minute bar missing among 09:30–09:35 | Missing among 09:30–09:34: paper and `-exec` no trade; notebooks use the next rows. Bar 09:35 missing: paper files no trade; `E1` unaffected, because it does not read that bar; `E2` sends no order; at `E0` it is the fill reference and follows SPEC §2.5. A missing 09:36 at `E1` also follows SPEC §2.5 (A-29 to A-32) `[C1]` `[D3]`. How each no-trade case is recorded depends on the gap class: A-41 and A-42 `[P2]` |
> | B-13 | 09:30 bar missing | Paper and `-exec`: no trading that session. Code files: first available bar. How the session is recorded depends on the gap class: B-25 `[P2]` |

How the fixtures cover the rules:

| Rule | Fixture |
|---|---|
| §2.7, each cause, Strategy A opening range | A-41 |
| §2.7, bar 09:35 for the paper file and `E2` | A-42 |
| §2.7, each cause, Strategy B | B-25 |
| Effect on the completeness class | A-43, B-25 |
| §4.8 cases 2 and 3, and the `strict` setting | B-26 |
| §4.8 case 4 | B-27 |
| §4.8 cases 1 and 6 | B-28 |
| §4.8 case 7 and the two-source table | B-29 |
| Paper against code; the dividend step | B-30 |
| §4.8 case 5 | B-31 |

---

## 5. Other revised passages, shared by both corrections

*VAL §1 gate note, §3 test, §5 grid row.*

> - **H-15 and H-16 are not needed for any Phase S gate** `[P1]` `[P2]`. Each is a declared parameter with a default, and the fixtures state the expected output under each setting. They are needed before R3, the first run of any file on real data, because paper files use both rules. Neither is approved.
> - **Opening input and previous close `[P1]` `[P2]`.** Remove each opening input bar, then the last regular bar of the previous session, and supply each gap class in turn, then none. With `G-data` or no class, the session has no recorded return.

> | Dimension | Levels |
> |---|---|
> | Missing opening input or previous close | Classes and treatment as SPEC §2.7 and SPEC §4.8 `[P1]` `[P2]` |

*ARCH §6.*

> | Field | Meaning |
> |---|---|
> | `gap_context` | Where the missing bar fell: `fill_reference`, `open_position`, `decision_bar`, `vwap_input`, `scheduled_exit`, `opening_input` or `previous_close` (SPEC §2.5, SPEC §2.6, SPEC §2.7, SPEC §4.8) `[K3]` `[P1]` `[P2]` |
> | `flags` | `ambiguous_bar`, `filled_through_stop`, `skipped_through_stop`, `no_order_zero_risk`, `no_order_halt`, `execution_unobservable`, `entry_expired_no_print`, `data_quality_unresolved`, `exit_after_halt`, `exit_ref_delayed`, `carried_through_halt`, `carried_through_notrade`, `decision_price_carried`, `scheduled_exit_carried`, `no_trade_opening_verified`, `pc_carried`, `no_trade_pc_undefined`, `recovered_second_source`, `scheduled_exit_approx`, `short_restriction`, `cap_bound` `[C1]` `[C2]` `[C3]` `[D3]` `[J3]` `[K3]` `[P1]` `[P2]` |

*SPEC §6.*

> Which gate each item blocks `[C4]`: items 2 and 3 block the spec drafts and fixtures (gate S0). Item 10 is closed. Items 9 and 11 are needed at gate R2 and do not block Phase S, because fixtures supply their own gap classes and halt records. Item 12 is needed before R4 and does not block Phase S, because each of its three choices is a declared parameter `[J4]`. Item 13 likewise `[K3]`. Items 14 and 15 are needed before R3 and do not block Phase S, for the same reason `[P1]` `[P2]`. Item 16 goes with item 3. The rest block a Phase R gate or the freeze, not Phase S `[D3]`.

> | # | Item | Needs |
> |---|---|---|
> | 14 | The previous-session close `PC` in Strategy B. Rule written in §4.8 (F-B9) `[P1]` | Your decision H-16. Not approved |
> | 15 | How a session with a missing opening bar is recorded (F-AX5, F-BX2), §2.7 `[P2]` | Your decision H-15. Not approved |
> | 16 | The 14-session window (§4.5) and the daily-volatility window (F-B5) when a session in the window lacks a value because of a data gap. Neither rule distinguishes that from a market fact `[P2]` | A rule drafted with your decision H-07, before gate S0 closes. Noted in §2.7; not written in this pass |

*DEC — title line, rank rows, when-needed row, settled item.*

> **Final reconciliation — the sixteen decisions that are yours.** Prepared 26 December 2026. Ten were issued then; H-11 to H-13 were added in revision 3 `[J4]`, H-14 in revision 4 `[K3]`, and H-15 and H-16 in revision 5 `[P1]` `[P2]`.

> | Rank | Decision | Why it ranks here |
> |---|---|---|
> | 15 | H-15 Missing opening bar | Same consequence as H-14, on the opening bars of every session `[P2]` |
> | 16 | H-16 Previous-session close | Strategy B only. Affects the session after a missing or invalid last bar `[P1]` |

> | Needed before | Decisions |
> |---|---|
> | The first run of any file on real data (gate R3) | H-15, H-16. In Phase S each is a declared parameter and the fixtures cover every setting `[P1]` `[P2]` |

> - A missing bar at a fill reference is classed as a verified halt, a verified no-trade minute, or a data gap. A data gap is never priced at the next observed bar `[D3]`. Three choices inside that rule are **not** settled and are not on this list: they are H-11, H-12 and H-13 `[J4]`. The handling of a missing bar while a position is open is H-14, also not settled `[K3]`. Nor are the record for a day with a missing opening bar (H-15) or the previous-close rule (H-16) `[P1]` `[P2]`.

*CHECK. REPORT.*

> | # | Item | Gate | Blocked by |
> |---|---|---|---|
> | 4.10 | Answer H-15 and H-16: how a day with a missing opening bar is recorded, and Strategy B's previous-session close. Until then each is a declared parameter and neither is approved `[P1]` `[P2]` | — | You |
> | 5.3 | Source reconciliation and baseline replication on W1 | R3 | 5.2, 4.10 `[P1]` `[P2]` |

> | File | Contents |
> |---|---|
> | `FINAL_USER_DECISIONS.md` | H-01 to H-16 with defaults and exact questions `[J4]` `[K3]` `[P1]` `[P2]` |
> | `FINAL_CORRECTION_ADDENDUM_R5.md` | Revision 5, 27 December 2026: the previous-session close rule and the record for a missing opening bar, with fixtures, a consistency check, and the remaining decisions |

---

## 6. Cross-document consistency check

Run by script over the report and the seven supporting files after the last edit.

| # | Check | Result | Detail |
|---|---|---|---|
| 1 | SPEC §4.8 gives Strategy B's previous-session close one deterministic rule: the bar is fixed by the exchange calendar, seven cases are tested in order, and each has one outcome. It covers a missing last bar, an invalid close, an early close, two sources, and the paper and code readings | Pass | 20 statements agree |
| 2 | The rule never substitutes an older close, a forward-filled value, a post-close bar, the official close or an adjusted series. A close is carried only from the same session, and only when every minute after it is a verified halt or a verified no-trade minute | Pass | 9 statements agree; 0 loose phrases |
| 3 | SPEC §2.7 records a day with a missing opening bar by cause, for Strategy A and Strategy B. A verified halt or a verified no-trade minute gives a zero-return no-trade day. A data gap never does: the session has no recorded return. The trading rules F-A1 and F-B1 are unchanged | Pass | 14 statements agree; 0 passages still describe the earlier zero |
| 4 | VAL §8.5 states the consequence: a session unpriced because an opening bar or the previous close is missing by data gap counts like any other unpriced session and, unrecovered, makes the evaluation `incomplete`. The three classes and the rest of §8.5 are unchanged | Pass | 9 statements agree |
| 5 | Ten synthetic fixtures (A-41 to A-43, B-25 to B-31) state an expected output for every case of §4.8 and every row of the §2.7 table, under both settings of each parameter. Two assertions, a perturbation test and a grid row carry the rules into the validation protocol | Pass | 8 statements agree; every expected output names its flag |
| 6 | The event ledger (ARCH §6) declares what the two rules write: two new values of `gap_context`, the field `pc_status` with its four values, and three new flags. Each is used in SPEC and VAL under the same name | Pass | 5 statements agree |
| 7 | The two rules are numbered pending decisions, H-15 and H-16, each marked not approved, with a default, alternatives, a consequence, a provisional assumption and one question. The question raised inside H-14 has moved to H-15. They are cited the same way in SPEC, VAL, CHECK, DATA, REPORT and the README, and no line calls them approved | Pass | 19 statements agree; 0 lines call them approved |
| 8 | Accepted text is word for word as in revision 4: the timing condition and all of SPEC §2.3 and §2.4 (D1, D2), the results of record in §2.5 (D3), VAL §10 (D4), the proxy and quote wording of §2.1, §2.2 and §5 (J1, K2), the order lifetimes (J2), the tables and rules of §2.6 (K3), VAL §5 but for one new grid row (K4), VAL §8.2 to §8.4, and the B position and sizing rules | Pass | 11 passages identical or present |
| 9 | No passage gives a zero return to an unpriced session or to a day whose input is missing by data gap. The new sections contain no numeric threshold or tolerance. One zero for an uncertain outcome remains, the `G-notrade` order expiry, which is disclosed and pending under H-12 | Pass | 0 exceptions; the remaining convention is disclosed in SPEC §2.5 and DEC H-12; 0 numeric thresholds |
| 10 | The accepted Phase S prerequisites (S0: H-06, H-07, H-08 structure; H-09 before S6; H-05 not in Phase S) are as in revision 4. H-15 and H-16 are declared parameters in Phase S and are needed before R3; H-11 to H-14 before R4 | Pass | identical in VAL, CHECK, DEC, REPORT; the SPEC §6 sentence gained only its note on items 14 to 16 |
| 11 | Fixture numbers are unique and every fixture cited anywhere exists | Pass | 75 fixtures; 0 duplicates; 0 dangling references |
| 12 | Every flag and ledger field used by SPEC or VAL exists in ARCH §6, including the new `pc_status` and the three new flags | Pass | 17 flags and 11 fields present; 0 undeclared |
| 13 | Every section cited by number exists in the file it names, including the new SPEC §2.7 and §4.8 | Pass | all section references resolve |
| 14 | Changes since revision 4 fall only in the sections the two corrections name. No line changed in SPEC §0, §1.2 to §1.5, §2.1 to §2.4, §3, §4.2, §4.3, §4.5 to §4.7 or §5, or in VAL §4, §6, §7, §8.2 to §8.4, §9 or §10 | Pass | see the table of sections touched |
| 15 | Every table row has the same number of columns as its header | Pass | 9 files; 0 mismatches |
| 16 | The combined file contains each of the seven supporting files word for word | Pass | 7 of 7 |
| 17 | Folders 01 to 05 and the five earlier copies (26 December, revisions 1 to 4) were not modified. The revision 4 copy matches the published revision 4 byte for byte | Pass | 83 files, none modified; matches the published copy |

| File | Lines changed since revision 4 | Sections touched |
|---|---|---|
| REPORT | 4 | (header); 1. Verdict |
| SPEC | 109 | (header); 1.1 `A1-paper` (both target variants); 2.5 A missing bar at a fill reference `[D3]`; 2.6 A missing bar while a position is open, or at a decision `[K3]`; 2.7 A missing opening bar `[P2]`; 4.1 Shared definitions; 4.4 Paper against code, point by point; 4.8 The previous-session close `PC` `[P1]`; 6. Unresolved before any spec can be frozen |
| VAL | 27 | (header); 1. Gates; 2. Synthetic fixtures; 3. Causality tests and the event ledger; 5. Cost and execution stress; 8.1 Unit and estimators; 8.5 Sessions with no recorded return `[J3]` `[K1]` |
| ARCH | 5 | (header); 6. Event ledger |
| DEC | 36 | (header); Order of consequence; H-07 — Missing-minute rule for the Strategy B bands; H-14 — A missing bar while a position is open (F-AX4, F-BX1) · NOT APPROVED; H-15 — How a day with a missing opening bar is recorded (F-AX5, F-BX2) · NOT APPROVED; H-16 — Strategy B's previous-session close when the bar is missing (F-B9) · NOT APPROVED; Not decisions — settled unless you object |
| CHECK | 4 | (header); Stage 4 — Blocked by written answers or by your decisions; Stage 5 — Real data, inside the run zone only (Phase R) |
| DATA | 5 | (header); 2. What the project needs from a source |

The addendum itself: 178 quoted lines, each found word for word in the file it is attributed to.

---

## 7. Remaining user decisions

None of these is answered. A provisional planning assumption exists for each so that drafting can proceed; it is not an approval.

| # | Decision | Needed before | Status |
|---|---|---|---|
| H-01 | Data-rights route, before any download | Any real data (R0) | Open |
| H-02 | Primary source for Strategy A (QQQ, TQQQ; 2016 onward) | Any real data (R0) | Open |
| H-03 | Strategy B history | Any real data (R0) | Open |
| H-04 | Quote or trade data | Any real data (R0) | Open |
| H-05 | Broker and margin | The cost and margin grid (R4) | Open |
| H-06 | Which Strategy B signal is evaluated | Specifications and fixtures (S0) | Open |
| H-07 | Missing-minute rule for the Strategy B bands | Specifications and fixtures (S0) | Open. One point added in revision 5 |
| H-08 | Economic hurdle, cost range and horizon | Structure: S0. Numbers: statistics (R7) | Open |
| H-09 | Run zone | The run zone (S6, then R1) | Open |
| H-10 | Output tier, and your Claude plan | Any real data (R0) | Open |
| H-11 | Order lifetime when a fill-reference bar is missing (F-AX3) | The first `-exec` run on real data (R4) | Open. Not approved |
| H-12 | Result of record for a verified no-trade minute | The first `-exec` run on real data (R4) | Open. Not approved |
| H-13 | Sessions with no recorded return | The first `-exec` run on real data (R4) | Open. Not approved |
| H-14 | A missing bar while a position is open (F-AX4, F-BX1) | The first `-exec` run on real data (R4) | Open. Not approved; one question moved to H-15 |
| H-15 | How a day with a missing opening bar is recorded (F-AX5, F-BX2) | The first run of any file on real data (R3) | Open. New in revision 5; not approved |
| H-16 | Strategy B's previous-session close when the bar is missing (F-B9) | The first run of any file on real data (R3) | Open. New in revision 5; not approved |

For Phase S:
- The accepted prerequisites are unchanged: H-06, H-07 and the structure of H-08.
- H-15 and H-16 are written into the specifications as declared parameters with a default, and the fixtures state the expected output under each setting. They do not block the freeze. They are needed before R3, the first run of any file on real data.
- H-07 now carries one more open point: what the window rules do when a session in the window lacks a value because of a data gap (SPEC §6 item 16). It should be settled with H-07, which already blocks the freeze.

Open items that are not your decisions:

| # | Item | What would close it |
|---|---|---|
| 1 | An official source of trading-halt records has not been identified or read | CHECK item 2.8, then R2 |
| 2 | An official exchange calendar with early closes has not been identified or read. It now also decides Strategy B's previous close | A source read and recorded before R2 |
| 3 | Each vendor's convention for a minute with no trade, and evidence the feed was delivering | The vendor answer to DATA §6.2 questions 3 and 4 |
| 4 | The 14-session window and the daily-volatility window when a window session has a data gap (SPEC §6 item 16) | A rule drafted with H-07, before gate S0 closes |
| 5 | What the public code does when the bar stamped 15:59 is absent | Reading that part of the notebook; until then SPEC §4.8 applies as a fill-in |
| 6 | Whether carrying the close under a halt agrees with exchange closing-price rules | Reading the listing exchange's rule |
| 7 | No execution has been observed. Bar prices are modelled; a quote-based estimate would also be a simulation | Quote data improves the estimate (H-04). Only broker execution records are observed fills |
| 8 | Every delay, including `λ_stop`, is declared and none is measured | A named feed and broker; measurement |
| 9 | Whether an archived bar equals what was knowable when the bar ended | The vendor answer on bar construction |
| 10 | Whether an ill-formed bar, other than an invalid previous close, should be treated as missing | A rule at the R2 data audit |
| 11 | The data plan has a second source for an overlap period only, so most data gaps cannot be recovered | Your data decisions H-02 and H-03 |
| 12 | No defensible bound on a missing session's return exists | A named broker's written margin terms (H-05) and the exchange price-limit rules, read from source |
| 13 | The H-08 minimum effect is declared after W1 is seen, so the promotion test on W1 is a consistency condition only | Nothing, unless you choose under H-08 to declare it earlier |

---

## 8. What was not changed

- The trading rules F-A1 and F-B1. Only the record of the session changed.
- Every other paper and notebook specification, the band formulas, direction, stop, target and sizing.
- Every fill reference, every timestamp and the strict timing condition (D1); the exit after a fill beyond the stop (D2); the gap classes and every result of record in SPEC §2.5 (D3); the promotion bar (D4).
- The proxy definition of the bar levels (J1), the order lifetimes (J2), and decisions H-11 and H-12 (J4).
- The three completeness classes and the rule that any unpriced session makes an evaluation incomplete (K1). VAL §8.5 gained one paragraph and one longer cross-reference.
- The quote-based wording and SPEC §5 (K2); the tables and rules of SPEC §2.6 (K3); the general disclaimer (K4).
- Decisions H-01 to H-13, word for word, except one added row in H-07. In H-14 one row and the question changed, because that question moved to H-15.
- The cost model, the margin scenarios, the windows, VAL §8.2 to §8.4 and §10, the gate order and the Phase S prerequisites.
- Every vendor and licence finding. DATA gained one row and had two reworded.
- The Medium and High packages, the 26 December package, and revisions 1 to 4.
