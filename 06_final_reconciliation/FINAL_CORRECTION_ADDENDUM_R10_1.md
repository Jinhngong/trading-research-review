# FINAL_CORRECTION_ADDENDUM_R10_1.md

**Revision 10.1 of the final reconciliation package.** Prepared 28 and 29 December 2026, in answer to your review "R10.1 — Consolidated Post-Implementation Review and S1 Readiness".

Building the synthetic prototype showed two passages that contradict each other, one figure with a wrong label, and some report figures with no definition. Revision 10.1 corrects the text of this package for those three things. **It decides none of the open points.** It changes no trading rule, no fixture row and no decision's status.

How to read this file:
- Section 1 says what changed, under three tags: `AB1`, `AB2` and `AB3`. The same tag marks every changed passage inside the final files.
- Section 2 gives the ten points that wait for your answer. Section 3 is the list of files.
- Appendix A gives every changed passage, cut from the edit script. "Before" is revision 10 as published.
- This file adds to the ten earlier addenda. Where they differ, this one governs. Revision 10 is kept in `revision_10_2026-12-28/`. No archive folder and no earlier addendum was modified.
- What the prototype itself changed, and every test result, is in `07_synthetic_prototype/reports/`. It is not repeated here.
- File short names: SPEC, VAL, CHECK, DEC, ARCH, DATA, REPORT, CL, as in `FINAL_CHANGELOG.md`.

---

## 1. What changed

| Tag | Revision 10 | Revision 10.1 | Where |
|---|---|---|---|
| `AB1` | SPEC §2.6 prices a scheduled exit in the entry's own bar when nothing trades afterwards. VAL §3, assertion 7, forbids that. Neither passage named the other. Two more cases, under an extended order lifetime, break the same assertion. One of them, a signal exit in a Strategy B paper file, had not been noticed. Five more conflicts found while building were recorded in folder 07 only. Three were found during this review, the last two by the fresh reviewer: a halt that begins inside the last minute; the end of a halt used before its notice could arrive; an adverse scenario that can be the entry's own print | Both passages now name the conflict. Assertion 7 lets through three cases, 7a to 7c, each under exact conditions, **provisionally and without approval**. Tests of those cases and of the cases next to them are required. DEC lists the ten open points, each with the reading that is built, the other reading, and the gate that needs the answer | VAL §1 and §3; SPEC §2.3, §2.5 and §2.6; DEC, after H-18, and the needed-before table; CHECK 1.13 |
| `AB2` | `M-paper` stood in the table of margin scenarios of the `-exec` files. The configuration register called it a defined alternative | It is a figure of the source: the cap of 4 in the four Strategy A paper files and in `B2-paper`. It is not an answer to H-05, and no `-exec` file can select it | SPEC §3; DEC H-05 |
| `AB3` | Five figures were required in reports and had no formula. The breakdowns of VAL §7 left some choices open. VAL §5 asks for suspect prints as a sensitivity and does not say what makes a print suspect | VAL §8.1 names them, and says that each is defined there before the first run that reports it. VAL §5 says the same of suspect prints. **None is defined yet** | VAL §5 and §8.1 |

---

## 2. The ten points that wait for you

DEC gives each in full. The prototype needs one reading of each to run. That reading is provisional.

| Point | In one line | Needed |
|---|---|---|
| IC-71 | Strategy B, flat, price outside the band and exactly on VWAP: enter or not | F0 |
| IC-72 | Strategy A, a flat first candle on a day whose 09:35 bar is lost to a data gap: unpriced or a zero | F0 |
| IC-73 | The observed range of an incomplete cell: with or without the zeros after equity became unknown | F0, with H-13 |
| IC-74 | An exit delay `λ_stop` of 60 seconds or more: accepted or refused | Second step of F1 |
| IC-75 | An extended order that never fills, followed by an unknown input: unpriced or a zero | Second step of F1 |
| IC-83, case 7a | Nothing trades after the entry: exit in the entry's bar, or no recorded return | F0 for paper files; second step of F1 for `-exec` files |
| IC-83, cases 7b and 7c | An extended order fills in the bar whose close prices the exit: let it stand, or not | Second step of F1 |
| IC-91 | A halt begins inside the last minute and is in force at the close, with or without a bar for that minute: price the exit, or record no return | F0 for paper files; second step of F1 for `-exec` files |
| IC-93 | The adverse scenario `SX-adv` can be the entry's own print: let the formula stand, or define it without that print | Second step of F1 |
| IC-17 | The end of a halt: counted from the recorded time, or from the time its notice could arrive | Second step of F1 |

No gate of Phase S waits for them. A specification cannot be frozen at F1 while one it needs is open.

---

## 3. Files changed

| File | Passages | Tags | What changed |
|---|---|---|---|
| `FINAL_VALIDATION_PROTOCOL.md` | 7 | `AB1`, `AB3` | §1, one bullet on what waits for you. §3, assertion 7, the three cases under it, and the tests of them. §5, suspect prints. §8.1, the figures with no definition |
| `FINAL_STRATEGY_SPEC_REGISTER.md` | 8 | `AB1`, `AB2` | §2.3, the adverse scenario that can be the entry print. §2.5, an extended order whose fill leaves no later bar, and the end of a halt. §2.6, the conflict with assertion 7 and the halt that begins inside the last minute. §3, the `M-paper` row and what it is. §5.2, one sentence that names the open point IC-93 |
| `FINAL_USER_DECISIONS.md` | 5 | `AB1`, `AB2` | The section "Points found while the prototype was built", one row of the needed-before table, one row of H-05, and one sentence under "Not decisions" that names the open point IC-93 |
| `FINAL_PREIMPLEMENTATION_CHECKLIST.md` | 2 | `AB1` | New item 1.13 |
| `FINAL_RECONCILIATION_REPORT.md` | 2 | `AB1` to `AB3` | The addendum row |
| `FINAL_CHANGELOG.md` | 2 | `AB1` to `AB3` | The bullet for revision 10.1 and section AB |
| `FINAL_SUPPORTING_FILES_COMBINED.md` | rebuilt | — | Recompiled from the seven supporting files as they now stand |
| `README.md` (project root) | — | — | Revision 10.1 in the tree, the send list and the reading order; the revision 10 snapshot |
| `FINAL_CORRECTION_ADDENDUM_R10_1.md` | new | — | This file |
| `revision_10_2026-12-28/` | new folder | — | The package as it stood at revision 10, copied before any edit |
| `FINAL_ARCHITECTURE_AND_THREAT_MODEL.md`, `FINAL_DATA_AND_LICENCE_DECISION.md` | 0 | — | Not edited |

26 passages changed in all, the five notes at the heads of the files included.

---

## 4. What did not change

- Every trading rule. The passages added to SPEC §2.3, §2.5, §2.6 and §3 describe conflicts and a label.
- Every fixture row of VAL §2, and assertions 1 to 6 and 8 to 21 of VAL §3.
- The status, the question and the recommended default of H-01 to H-18. All are unanswered.
- The F-B12 confirmation. It is not given.
- The gate tables. S0 is passed, and no other gate is.
- The verdict in REPORT §1: the design is not ready for specification freeze.

---

## 5. What was and was not executed

Executed for this package: a copy of revision 10 to its snapshot folder; the text edits, by a script that starts from that snapshot; a rebuild of the combined file, by a script that also reproduces the combined file of revision 10; and the check in section 6. The runs of the prototype are recorded in `07_synthetic_prototype/reports/RUN_LOG.md`.

Not executed: nothing was run on real data, and none was read, downloaded or requested. No vendor or broker was contacted. No order of any kind was placed. No decision was answered or approved. No gate was passed. When this file was written, revision 10.1 had not been pushed to the published repository.

**Publication, added on 30 December 2026 by revision 10.1.1 `[AC2]`.** Revision 10.1 was pushed to the published repository on 29 December 2026, after your words "Push revision 10.1". It is commit `c998dd47f84364489d48b6f70a5ae4dcc97f8c21`. The commit before it is `dbd4c1b4ff42e92cd90fedf3bc185f55fa991dcf`. This file went out with the sentence "Revision 10.1 has not been pushed to the published repository", which the push itself made out of date. The push passed no gate and approved nothing. This note, and the first words of the sentence before it, are the only changes to this file since that commit. The file as published then is kept in `revision_10_1_2026-12-29/`.

---

## 6. Consistency check

A scripted check that the files agree. It is not proof that a rule is right.

| # | Check | Result | What was compared |
|---|---|---|---|
| 1 | Archives and earlier passes untouched | Pass | 168 archived files and earlier addenda compared with the published copy at `dbd4c1b`. The only difference is the one line the published copy redacts (1 file). Snapshot `revision_10_2026-12-28/`: 19 files, each equal to the published one |
| 2 | Scope of the change | Pass | ARCH and DATA equal revision 10. Lines of revision 10 that no longer stand word for word: STRATEGY_SPEC_REGISTER 2, VALIDATION_PROTOCOL 1, USER_DECISIONS 1. The only new tags are AB1 to AB3 |
| 3 | No decision answered | Pass | 18 decision sections. Every heading and status is word for word as in revision 10. One section changed, H-05, by the added row on `M-paper` |
| 4 | Fixture rows, assertions and gates | Pass | VAL §2 equals revision 10. Of 21 assertions only 7 changed. The gate tables are word for word as before |
| 5 | The ten open points | Pass | Each is in DEC and in the conventions of folder 07, and cases 7a, 7b and 7c are named in VAL, DEC and the conventions |
| 6 | Combined file | Pass | It contains the seven supporting files word for word |
| 7 | Wording and private details | Pass | 56 new or changed lines. None says that a decision or one of the ten points is approved or settled. No e-mail address or local path |

---

## Appendix A. Every changed passage

"Before" is revision 10 as published. The revision notes at the heads of the files are not repeated.

### A.1 `FINAL_VALIDATION_PROTOCOL.md` (VAL)

**1. Gates**

New, after the unchanged text before it:

> - **Ten points found while the prototype was built also wait for your answer `[AB1]`.** They are listed in DEC ("Points found while the prototype was built"), with the reading that is built and the gate each is needed at. No Phase S gate needs them: the built reading is provisional and labelled. A specification cannot be frozen at F1 with one of them open, so they are answered with the F0 decisions, or before the second step of F1 where DEC says so.

**3. Causality tests and the event ledger**

Before:

> In bars, an exit that is not at a resting order's level (`S` or `T`) takes its price from a bar that starts after the entry's fill bar starts `[C2]`.

After:

> In bars, an exit that is not at a resting order's level (`S` or `T`) takes its price from a bar that starts after the entry's fill bar starts `[C2]`. Three cases, 7a to 7c below, break this and follow from other rules of SPEC. They are let through **provisionally**. You have not approved them, and this assertion is not settled for them `[AB1]`. Any other exit in the entry's own bar is a failure. The assertion binds paper and `-exec` files. A notebook or code file takes what its code takes: on a day of exactly six rows, a notebook enters at the open of the sixth row and leaves at its close.

**3. Causality tests and the event ledger**

Before:

> That clause is checked only once the confirmation is given (§1) `[Z1]`.
>
> Tests:

After:

> That clause is checked only once the confirmation is given (§1) `[Z1]`.
>
> **Exits in the entry's own bar, let through provisionally `[AB1]`.** SPEC §2.6 and the extended order lifetimes of SPEC §2.5 lead to exits that assertion 7 forbids. Revision 10 did not say so. The conflict is recorded here and in DEC. It is not resolved. Until you decide, the test lets through an exit only when every condition of one row holds, and counts each one it lets through.
>
> | Case | Conditions, all of them | The two prices | Where it can occur |
> |---|---|---|---|
> | 7a. Carried scheduled exit | The exit is the scheduled exit. The last regular bar is missing with class `G-notrade`. Every regular minute after the entry's fill bar is missing, each with class `G-notrade` or `G-halt`. The price is the close of the fill bar. The trade carries `scheduled_exit_carried` and the class `conditional_bar_scenario`. In Strategy A the entry is inside the stop, and the fill bar reached neither the stop nor the target, by the file's own test of each | A Strategy B paper file entered at a decision bar's close: **one print is both the entry and the exit**, and the trade loses its costs. Any other entry: the open and the close of one bar | Every paper and `-exec` file, at the settings of record too |
> | 7b. Ordinary scheduled exit | The exit is the scheduled exit, at the close of the last regular bar. The opening order was extended (`SG-reopen`, `SG-nextbar` or `nextbar_fill`), and it filled at the open of that same bar. In Strategy A the condition of 7a on the stop and the target holds here too | The open and the close of one bar | Only under an extended order lifetime |
> | 7c. Signal exit | A Strategy B paper file. The opening order was extended and filled at the open of bar `τ − 1`. The decision at `τ` closes the position at `p[τ]`, the close of that same bar | The open and the close of one bar | Only under an extended order lifetime. Not in an `-exec` file: its orders are priced after the decision |
>
> - In 7b and 7c the exit's price is observed after the entry's, because a bar closes after it opens. The bar stamps cannot show that: `fill_ts` is the start of the bar for both. If the bar holds a single trade, the two prices are one print.
> - The exception covers nothing else. It does not cover an exit after a fill at or beyond the stop, whose price comes from a later bar (SPEC §2.3). It does not cover a stop or a target that the entry's bar never reached. It does not cover a session in which one minute after the entry is `G-data` or has no class, or whose last regular minute is `G-halt`: such a session has no recorded return (SPEC §2.6). It does not cover a session with any later bar: the exit is then priced in that bar.
> - An exit at a resting level in the entry's own bar needs both of these: the entry was inside the level, and the bar's range reached it.
> - A stop or a target that a bar reached, by the file's own test, is never passed over for a later or a scheduled exit. That holds with no bar after the entry too: an entry bar that reaches the stop gives the exit at the stop. After a fill at or beyond the stop with no later bar, there is no exit price and no recorded return (SPEC §2.5).
> - `SX-adv` is a second figure beside the result of record, not an exit of the trade record. Its formula reads the fill bar and can return the entry's own print (SPEC §2.3; DEC, point IC-93). The test recomputes it and counts such cases.
> - The alternatives, and what each would change, are in DEC.
>
> Tests:

**3. Causality tests and the event ledger**

New, after the unchanged text before it:

> - **Exits in the entry's own bar `[AB1]`.** Build each of the cases 7a to 7c, and the cases next to them: one later bar kept; a halt between the entry and the close; a last regular minute of class `G-halt`; one minute with `G-data` or no class; a fill one bar before the last; the same gaps under `F-AX3`. Only 7a to 7c may show an exit in the entry's bar that is not at a resting level.

**8.1 Unit and estimators**

New, after the unchanged text before it:

> - **Figures that are required and not yet defined `[AB3]`.** Five figures have a requirement in this package and no formula: the hit rate (named in §8.5); the opening-range size and the overnight gap of an unpriced session (§8.5, step 3); the break-even all-in cost per share "read off the grid" (§5, SPEC §5.4); and the net result of a whole cell under `SX-adv` (SPEC §2.3), which does not say whether equity compounds on the `SX-adv` figures. Each gets its definition in this section, registered before the first run that reports it. None is defined here. The breakdowns of §7 name their figures and leave choices open: which volatility and which sample fix the terciles, the overnight gap again, how the last 12 months are counted, the percentile rule, and the lag of the standard errors. So does the share of the net result that trades filled beyond the stop make up (SPEC §2.3) when the net result is near zero or negative. Those are defined in the same way, before the gate that reports them. The state of every required output is in `07_synthetic_prototype/reports/REPORTING_REQUIREMENTS.md`.

**5. Cost and execution stress**

New, after the unchanged text before it:

> What makes a print suspect is not defined, and SPEC §4.8 sets no outlier test and no threshold. Neither is what the sensitivity does with such a print. Both are defined here before the first run on real data `[AB3]`.

### A.2 `FINAL_STRATEGY_SPEC_REGISTER.md` (SPEC)

**2.6 A missing bar while a position is open, or at a decision `[K3]`**

New, after the unchanged text before it:

> **When no bar exists after the entry's own `[AB1]`.** The latest existing bar is then the bar the entry was priced in, and the `G-notrade` row above takes the exit from it. VAL §3, assertion 7, forbids that. The two texts conflict. The conflict is not resolved and waits for your answer (DEC, "Points found while the prototype was built"). Until then the prototype follows the row above, provisionally, and assertion 7 lets the case through under the exact conditions of its case 7a. No approval is implied.
>
> **When a halt begins inside the last minute `[AB1]`.** The minute is covered only in part, so by the Principle above it is `G-notrade` if nothing printed in the rest of it. The halt is still in force at the close. The first two rows of the table then disagree. That is point IC-91 in the same section of DEC. It is not resolved either. The prototype goes by the class, provisionally. When something did print in that minute before the halt, its bar exists and the exit is the ordinary scheduled exit at its close, with the halt in force at the close here too. The question covers both halves.

**2.3 Sizing and order rules (`A1-exec`; `A2-exec` repeats them on TQQQ)**

New, after the unchanged text before it:

> - **`SX-adv` can be the entry's own print `[AB1]`.** When bar `b` opens at its own low (its high, for a short) and `O[b+1]` is not worse, the formula returns `O[b]`, which is the entry's price. That conflicts with "The entry print is never used as the exit price" above and with VAL A-16. It is not resolved and waits for your answer (DEC, point IC-93). Until then the formula stands, provisionally. `SX-next`, the result of record, is not touched.

**2.5 A missing bar at a fill reference `[D3]`**

New, after the unchanged text before it:

> - **A fill that leaves no later bar for the exit `[AB1]`.** The bar that an extended order fills in can be the last one of the session, or, in a Strategy B paper file, the one whose close is the next decision price. The exit is then priced at the close of the entry's own bar, which VAL §3, assertion 7, forbids. The conflict is not resolved (DEC, point IC-83, cases 7b and 7c). Assertion 7 lets these two cases through under exact conditions, provisionally. Under `F-AX3` neither can occur.

**2.5 A missing bar at a fill reference `[D3]`**

New, after the unchanged text before it:

> **When a halt ends `[AB1]`.** The first row gives the notice that a halt has begun its own `data_available_ts`. It says nothing about the notice that trading has resumed. The prototype takes the recorded resumption time with no delay, provisionally, so an order can be sent before the strategy could have heard that trading resumed. VAL §3, assertion 6, can be read as forbidding that. The point waits for your answer (DEC, point IC-17).

**3. Margin scenarios**

Before:

> | `M-paper` | 4.00 | 4.00 | The papers' assumption. Paper files only |

After:

> | `M-paper` | 4.00 | 4.00 | The papers' assumption. Paper files only. A fixed source figure, not a scenario that an `-exec` run can select `[AB2]` |

**3. Margin scenarios**

New, after the unchanged text before it:

> **What `M-paper` is `[AB2]`.** It is listed in the table above for comparison. It is a figure the papers state, and it is written as a fixed cap of 4 in the files that reproduce a leveraged paper rule: the four Strategy A paper files and `B2-paper`. `B0-paper` and `B1-paper` trade the full notional and have no cap. It is not an answer to H-05, not an alternative within H-05, and not a level of the margin dimension in VAL §5. Until revision 10.1 the configuration register listed it as a defined alternative.

**5.2 `CM-bar` (bars only)**

New, after the unchanged text before it:

>  One case is open: the formula of `SX-adv` can return a price equal to the entry print (§2.3; DEC, point IC-93) `[AB1]`.

### A.3 `FINAL_USER_DECISIONS.md` (DEC)

**H-05 — Broker and margin · USER DECISION**

New, after the unchanged text before it:

> | Not part of this decision `[AB2]` | `M-paper`, the cap of 4 in the paper files. It is a figure of the source, fixed in those files, and no executable file can select it (SPEC §3) |

**H-18 — A missing bar after the entry in a paper file (F-AX6, F-BX4) · NOT APPROVED**

Before:

> ## Not decisions — settled unless you object

After:

> ## Points found while the prototype was built · NOT APPROVED `[AB1]`
>
> Building and testing the prototype showed ten points where two passages of this package disagree, or where a rule leads somewhere its own principle does not. They are not H-numbered. One reading of each is built, so that the programs can run. **That reading is provisional and no choice has been made for you.** The full text is in `07_synthetic_prototype/specs/rules/IC_IMPLEMENTATION_CONVENTIONS.md`, section 15.
>
> | Point | The conflict | Built, provisionally | The other reading, and what it changes | Needed |
> |---|---|---|---|---|
> | IC-71 | Strategy B, no position, price above the upper band and exactly on VWAP (or the mirror). SPEC §4.1 and VAL B-7: no entry in any file. SPEC §4.2: `B0-paper` and `B1-paper` test the band only | SPEC §4.2. `B0-paper`, `B1-paper`, `B2-paper` and both `.text` files enter | SPEC §4.1: they do not enter. Changes trades in those five files, only at an exact tie | F0 |
> | IC-72 | Strategy A paper files and `E2`. A flat first candle on a day whose 09:35 bar is lost to a data gap. The table of SPEC §2.7: unpriced. The principle above that table: a zero, because the strategy would not have traded | The table: unpriced | The principle: a zero. Fewer incomplete evaluations | F0 |
> | IC-73 | The observed range of an incomplete cell. VAL §8.5: "the priced sessions of the same cell". The same section keeps the zeros after equity became unknown out of every descriptive figure | The sessions before the first unpriced one | All priced sessions, later zeros included. Two descriptive figures change | F0, with H-13 |
> | IC-74 | SPEC §2.3 gives `λ_stop` no upper limit. At 60 seconds or more the closing order goes live after the open that `SX-next` prices it at | Accepted, as the text stands | Refuse 60 seconds or more | Second step of F1 |
> | IC-75 | Strategy B, `SG-nextbar` or `nextbar_fill`. An extended order never fills, so the day's result is a certain zero, and a later input is unknown | Unpriced | A zero, by the principle of SPEC §2.7 | Second step of F1, with H-11 and H-12 |
> | IC-83, case 7a | No bar exists after the entry's own. SPEC §2.6 prices the scheduled exit at the close of the latest bar, which is the entry's. VAL §3, assertion 7, forbids an exit there. In a Strategy B paper file the entry and the exit are then one print | SPEC §2.6, flagged `scheduled_exit_carried`; assertion 7 lets it through under exact conditions | (1) No recorded return for such a session. Assertion 7 then stands without this case, and the evaluation becomes incomplete (H-13). (2) Keep the price and drop the prohibition for this case: that would settle what is built | F0 for the paper files, with H-18; second step of F1 for `-exec`, with H-14 |
> | IC-83, cases 7b and 7c | An extended opening order fills at the open of a bar whose close then prices the exit: the scheduled exit at the last regular bar (7b), or a signal exit of a Strategy B paper file (7c). 7c was found in this review and was not recorded before | The prices as SPEC gives them; assertion 7 lets them through under exact conditions | No fill for an extended order that leaves no later bar for its exit, or no recorded return. It changes sensitivity runs only | Second step of F1, with H-11 and H-12 |
> | IC-91 | A halt begins inside the last regular minute, and nothing printed in the rest of that minute. SPEC §2.6 records no return when a halt is in force at the close, because the position cannot be closed. Its table goes by the class of the last minute, and a minute covered only in part is `G-notrade`. The same question arises when something did print in that minute before the halt: its bar exists, and the exit is priced at its close as an ordinary scheduled exit | The class or the bar: the exit is priced in both cases, flagged `scheduled_exit_carried` in the first and only `scheduled_exit_approx` in the second | The halt record: no recorded return in either case. A session of a market-wide halt at the close would become unpriced | F0 for the paper files, with H-18; second step of F1 for `-exec`, with H-14 |
> | IC-93 | Strategy A `-exec`, a fill at or beyond the stop. SPEC §2.3 gives the adverse scenario `SX-adv` as the worse of the fill bar's low and the next open (its high, for a short). The same section says the entry print is never the exit price, and VAL A-16 says the two prints differ. When the fill bar opens at its low and the next open is not worse, `SX-adv` is the entry print | The formula. Only the adverse figures shown beside the result can be affected | Leave the entry print out. Bars do not show the low of the prints after it, so the figure needs a new definition or an upper limit | Second step of F1 |
> | IC-17 | The end of a halt, for an opening order. SPEC §2.5 and VAL §3, assertion 6, give the notice of a halt its own arrival time. Neither says whether the resumption is such a notice. VAL A-53 tests a case in which the order is sent after the recorded end | The recorded end, with no delay. An order can be sent before the strategy could have heard that trading resumed | The recorded end plus the declared `δ_feed`. Some orders are then not sent. No price changes | Second step of F1, with H-11 |
>
> ---
>
> ## Not decisions — settled unless you object

**Not decisions — settled unless you object**

New, after the unchanged text before it:

>  This is about the result of record. Whether the adverse scenario may equal the entry print is open and not settled: point IC-93 above `[AB1]`.

**Order of consequence**

New, after the unchanged text before it:

> | The same gates, for the points found while the prototype was built `[AB1]` | F0: IC-71, IC-72, IC-73, and case 7a of IC-83 and IC-91 for the paper files. Second step of F1: IC-17, IC-74, IC-75, IC-93, IC-83 and IC-91 for the `-exec` files, and IC-83 for the extended lifetimes. They are listed after H-18 |

### A.4 `FINAL_PREIMPLEMENTATION_CHECKLIST.md` (CHECK)

**Stage 1 — Decisions that unblock synthetic work `[C4]`**

New, after the unchanged text before it:

> | 1.13 | Answer the ten points found while the prototype was built (DEC, after H-18). Five are needed at F0 and the others before the second step of F1. No Phase S gate waits for them `[AB1]` | You | — |

### A.5 `FINAL_RECONCILIATION_REPORT.md` (REPORT)

**1. Verdict**

New, after the unchanged text before it:

> | `FINAL_CORRECTION_ADDENDUM_R10_1.md` | Revision 10.1, 29 December 2026: what the prototype showed. The conflict between SPEC §2.6 and assertion 7, stated and left open; the state of `M-paper`; five reported figures that have no definition; with before and after |

### A.6 `FINAL_CHANGELOG.md` (CL)

**FINAL_CHANGELOG.md**

Before:

> - **Revision 10, 28 December 2026.** Section AA records your approvals G-1 and G-2

After:

> - **Revision 10.1, 29 December 2026.** Section AB records three corrections that building the synthetic prototype showed to be needed; the full text is in `FINAL_CORRECTION_ADDENDUM_R10_1.md`. Row L2 is qualified by AB1. No trading rule and no decision status changed.
> - **Revision 10, 28 December 2026.** Section AA records your approvals G-1 and G-2

**Section AB, new**

The section is not repeated here. It is the last one of `FINAL_CHANGELOG.md`.

