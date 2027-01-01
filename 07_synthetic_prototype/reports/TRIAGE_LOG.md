# Triage log, synthetic prototype

**Prototype, provisional configuration.** 28 to 31 December 2026. Synthetic data only. Nothing here is a research result.

R9 §9.1 step 5 asks for exactly one cause per mismatch: **specification** (the text allowed two readings), **fixture** (the expected output was wrong) or **implementation** (the code did not follow the text). A specification cause is fixed in the text, never in a fixture and never by making one program copy the other.

## 1. Mismatches

| # | Where | What differed | Cause | What was done |
|---|---|---|---|---|
| T-01 | Engine, fixtures B-26, B-28, B-30, B-44 (39 outputs) | The session flag `pc_carried` was never raised. SPEC §4.8 case 2 asks for it | Implementation (engine) | Engine corrected |
| T-02 | Independent, fixtures A-7, A-18 (4 outputs) | A notebook session did not repeat the `ambiguous_bar` flag of its trade | Specification: INTERFACE did not say | IC-46 |
| T-03 | Engine against independent, 80 of 2,032 runs | `or_low` and `or_high` when no session could be described: five nulls, or one null | Specification: no text | IC-67 |
| T-04 | Engine against independent, 3 of 2,032 runs | `PC_raw` in `.code` on an ex-dividend date with no amount: null, or the known raw close | Specification: SPEC §4.8 undefines `PC` only, and INTERFACE was silent on `PC_raw` | IC-60. Engine changed |

Found by reading version 0.2 of the conventions against the engine, before any test showed them:

| # | Where | What was wrong | Cause | What was done |
|---|---|---|---|---|
| T-05 | Engine | An adjusted or unproven second source turned a `G-notrade` minute into `G-data` | Specification: SPEC §4.8 allowed both | IC-63. Engine changed |
| T-06 | Engine | A minute inside a halt record, listed as `G-data` or unclassed, could be recovered | Specification | IC-64. Engine changed |
| T-07 | Engine | After an `SG-nextbar` order that found no bar, Strategy B acted again at later decisions | Specification | IC-54. Engine changed |
| T-08 | Engine | Expiry shown for a search that ended at a data gap | Specification | IC-53. Engine changed |
| T-09 | Engine | A `Grid` cost below zero was accepted | Specification | INTERFACE §2. Engine changed |
| T-10 | Causality test, assertion 15 | The test required `PC_raw` to be null whenever `pc_status` is `undefined`. VAL §3 does not ask for that | Test | Test corrected after IC-60 |
| T-11 | Engine against independent, first rare-event set, 1 of 1,140 runs | A halt with no recorded resumption ended the search for a later bar at once, so a `G-data` minute after it was not seen (IC-21) | Implementation (engine) | Engine corrected |

Found by larger rare-event comparisons, against the first and second versions of the independent program:

| # | Where | What differed | Cause | What was done |
|---|---|---|---|---|
| T-12 | Engine against independent, rare sets | Flags of a decision whose band is unknown | Specification: nothing said what such a row shows | IC-58 |
| T-13 | Engine against independent, rare sets | `recovered_second_source` at a decision that stays unresolved, and on a notebook day without a direction | Specification: nothing said what counts as read | IC-76 |
| T-14 | Engine against independent, 1 of 1,710 runs | `lifetime_rule` of an order whose search ended at a data gap under `nextbar_fill` | Implementation (engine): IC-53 already said it | Engine corrected |

Found by the read-only audit (`AUDIT_MEMO.md`):

| # | Where | What was wrong | Cause | What was done |
|---|---|---|---|---|
| T-15 | Both programs | A code file's class became `incomplete` on a skipped day, which rests on F-B12 | Specification: INTERFACE said so | IC-88. Both changed |
| T-16 | Both programs | Order rows had no `equity_status` | Specification: INTERFACE left it out | IC-85. Both changed |
| T-17 | Both programs | Cost, margin and date values that no rule defines were accepted | Specification | IC-86, IC-87. Both changed |
| T-18 | Engine | An unusable second source still left a log entry | Implementation (engine) | Engine corrected |
| T-19 | Causality tests | Checks that could not fail, one that never ran, and tests narrower than VAL §3 | Test | Tests corrected and extended |

Found while these corrections were made:

| # | Where | What was wrong | Cause | What was done |
|---|---|---|---|---|
| T-20 | Engine, rare set | A crash when two halt records start together and one has no resumption | Implementation (engine) | Engine corrected |
| T-21 | Engine against independent, by reading | Two halt records over one minute with different ends: the first, or the later one | Specification: no text | IC-84. Engine changed |
| T-22 | Engine | A bad price after an early close did not make a code-file day `unresolved` | Implementation (engine): IC-41 says "wherever it stands in the day" | Engine corrected |
| T-23 | Planted-fault runner | It never ran the ledger checks, and its share of the seeds held no rare sets. Three planted faults were missed for that reason only | Test | Runner corrected. All three are caught |

Found in the pass that answers your review R10.1 (specification version 0.6):

| # | Where | What was wrong | Cause | What was done |
|---|---|---|---|---|
| T-24 | Causality test, assertion 7 | The exception for IC-83 was wider than IC-83. It did not test the class of the missing minutes, and it let any stop leave in the entry's bar at any price | Test | Written again as three cases, each with every condition. The exception itself is now tested by breaking one condition at a time |
| T-25 | VAL §3 against SPEC §2.5 | A second conflict of the same kind: under an extended order lifetime, a signal exit of a Strategy B paper file is priced in the bar that filled the entry | Specification | Recorded as case 7c. **Not settled.** Your decision |
| T-26 | Engine | The class of a closing order whose minute lies at or after the close was `null`. The independent program wrote `none`. None of the 4,312 earlier comparison runs reached it, because no set had a fill in the last bar | Specification: INTERFACE did not name this minute | INTERFACE §3.4 names it. Both programs changed (an earlier version of this row named the engine only). A third kind of data set, gaps that end next to the close or to a decision, was added to the comparison |
| T-27 | Engine, ledger | Rows about a missing closing bar in the volatility window had no `gap_context` | Implementation (engine), found by a new check | Engine corrected |
| T-28 | Causality tests | At `E0`, nothing tested that the price minute starts where the decision bar ends. A planted fault got through | Test | Check added. Every trade is now tied to its order, or in a paper file to its decision |
| T-29 | IC-89, first draft | It refused every `target_R` inside `overrides`. INTERFACE §2 allows a file's own value | Specification, found by the fixture author | IC-89 corrected. One fixture row follows the new text |
| T-30 | SPEC §2.6, within itself | A halt that begins inside the last minute: the class of the minute says priced, "in force at the close" says no return. Both programs go by the class | Specification, found by the independent implementer | Recorded as IC-91. **Not settled.** Your decision |
| T-31 | Engine and independent, by reading | A JSON number as a test input: refused by one, accepted by the other. The settings a refused run shows. An annualised return too large for a number: `null` in one, a crash in the other | Specification: no text | IC-89, IC-90 and INTERFACE §2 say it. Both changed |
| T-32 | Causality tests | The planted fault `gaps_not_logged` got through once the data sets of one group changed. The full suite caught it. The one-fifth sample used for planted faults did not | Test | A directed check of its own, on a bar removed under each class |
| T-33 | Causality tests, assertion 7 | A planted fault got through the whole suite: a fill beyond the stop that leaves at the stop in the same bar. The test never asked whether the entry was inside the stop | Test, found by the fresh reviewer (RV-01) | An exit at a resting level needs an entry inside the level and a bar that reached it. Two planted faults |
| T-34 | Engine and independent, by the reviewer's own data | A bar of the second source that is itself invalid: 4 of 2,700 runs differed. The project's generator never made such a bar | Specification: no text (RV-02) | IC-92, fixture S-18, such bars in the random sets |
| T-35 | Engine | An edited value of a specification file was ignored, and the run still carried the edited file's hash | Implementation (engine), found by the fresh reviewer (RV-03) | IC-94 and `tests/frozen_values.py`. The engine reads the value or stops. The second program passed over text values and was changed as well |
| T-36 | Engine and independent, by the reviewer's own data | Two dividend records for one date; "1/3" as a number; text where an object belongs | Specification: no text (RV-08, RV-09) | IC-87. Both changed |
| T-37 | SPEC §2.3, within itself | `SX-adv` can return the entry's own print | Specification, found by the fresh reviewer (RV-06) | Recorded as IC-93. **Not settled.** Your decision |
| T-38 | IC-17 against VAL §3, assertion 6 | The end of a halt is used without a notice delay | Specification, found by the fresh reviewer (RV-07) | Recorded as an open point. **Not settled.** Your decision |
| T-39 | Record of T-26 | The engine's author told the second implementer that the change of INTERFACE §3.4 (`gap_class`) did not follow from a program's result. It did: the difference was seen first | Process | Corrected with the implementer and recorded here and in `AUDIT_DISPOSITION.md` |
| T-40 | Fixture author, writing S-12 | A malformed delay in a run that uses no delay: refused, or not looked at? | Specification: no text | IC-87: a field that a run does not use is not looked at. The engine tested the shape of `delays` in every run; it changed. So did the second program |
| T-41 | Fixture author, writing S-18 | A sound second-source bar overrides the class `G-notrade`. SPEC says so only in §4.8, on the previous close | Specification: scope not stated | IC-92 says: any minute of a regular session, every file. Both programs already did that |
| T-42 | Second implementer, points AMB-53 to AMB-62 | Data in a form the interface does not have, such as two rows for one minute or a price that is no string | Specification: no text | IC-87 and INTERFACE §1 name the form. Data in another form are a fault of the input, for the data audit at R2. IC-94 ties `R_budget` to `risk_fraction`, and the engine now reads it. AMB-58, 59, 61 and 63 to 65 stay in its list: they concern a damaged file or a source that cannot be used, and change no ordinary run (all but AMB-61 were settled later, T-50 to T-53). AMB-57 is T-46 |
| T-43 | Frozen-values test | In the first full run after T-42 one planted fault was missed. `risk_fraction` now has two uses, and the change in `R_budget` hid a trade size that ignored the file | Test | The test asks for each use apart. A fifth fault is planted, for `R_budget`. Everything was run again on the final files |
| T-44 | Causality tests, assertion 7 | With no bar after the entry, two wrong exits got through as case 7a: a fill beyond the stop that leaves at its own bar's close, and a stop that the entry's bar reached and the trade ignored. No fixture had the second one | Test and text, found by the reviewer's second reading (RV-01) | VAL §3, 7a and 7b, and IC-83 state the condition. The test reads every bar from entry to exit again. Fixture S-19. The faults are planted |
| T-45 | IC-92 against SPEC §4.8 | IC-92 said that an invalid bar of the second source "contradicts nothing". SPEC says that a bar of the second source contradicts `G-notrade`. The convention was narrower than its source, and both programs followed it | Convention, found by the second reading (RV-12) | IC-92 now follows SPEC. Both programs and fixture S-18 changed. Such a session has no recorded return, where it had a price before |
| T-46 | Engine and independent | A frozen file whose setting named a rule that was not built ran with the default rule, and the output carried the other name | Specification: scope of IC-94 too narrow (RV-11). T-42 called this a damaged file, which was wrong | IC-94 covers settings, scenarios, the cap table and the cost model. Both programs stop |
| T-47 | Engine | A missing key of a frozen file went unnoticed. A list as a scenario name crashed the engine. Code and notebook files read `.5` or `1e2` as a price | Implementation (engine), found by the second reading (RV-03, RV-09) | The engine stops, refuses, or reads no number, as IC-94 and IC-87 say |
| T-48 | DEC and SPEC §5.2 against IC-93 | Two sentences still said that no row uses the entry print as an exit price, while IC-93 is open | Specification, found by the second reading (RV-06) | Both sentences now name the open point |
| T-49 | Random rare-event sets | They held no invalid bar of the second source at a `G-notrade` minute, so the comparison agreed without ever testing the corrected IC-92 | Test data | The generator makes such bars. With the old rule put back into a copy of the engine, 45 of 570 runs differ. Everything was run again |

Found in the pass that answers your review of the published revision 10.1 (specification version 0.6.1):

| # | Where | What was wrong | Cause | What was done |
|---|---|---|---|---|
| T-50 | Engine against independent, your point 1 (AMB-59) | An adjusted or unproven second source with an invalid volume stopped the engine. The independent program did not read the source | Specification: IC-63 says "not used at all", IC-80 did not say in which rows a volume is tested | IC-63 governs: the source is not read. IC-80 names the rows it covers. The engine changed, the independent program already did this. Fixture S-20, a causality test, planted faults in both programs, and such rows in the random sets. On those sets the published engine stops in 551 of 6,576 runs and gives the same output as now in the other 6,025 |
| T-51 | Engine | `true` and `1000.0` passed as a volume. The first is a whole number in Python. The second was taken for the 1000 that the loader had already read | Implementation (engine), found while testing T-50 | IC-80 says what a volume is. The engine tests the type, and its memory of bars tells the two apart. Three planted faults |
| T-52 | Both programs and `tools/check_states.py`, your point 2 (AMB-65) | A label could stand under `not_built` and at the same time as the value, a defined alternative or a scenario. None of the three noticed. IC-94 said that the lists under `not_built` are read by people and not by a program | Specification and both programs | IC-94: one label, one state. All three test it, for settings, margin scenarios and the cost model. The checker catches 619 of 619 planted contradictions, and `tests/frozen_values.py` tests both programs |
| T-53 | Both programs, found on the way (AMB-58, 63, 64) | A `signal_reading` whose `fixed` block holds the rule of the other reading ran in the engine and stopped the independent program. Keys inside a setting were tested by one program only. The text did not say that a damaged file stops a run that would be refused | Specification: scope of IC-94 not stated | IC-94 says it: `fixed` follows its setting, every inner key is tested, a damaged file stops a refused run too. The engine changed. It now also takes strategy and family from the spec ID, as the other program does |
| T-54 | VAL §3, SPEC §4.6, IC-83, your point 3 | VAL said that the exit's price is observed after the entry's in 7b and 7c. SPEC §4.6 said that no B trade enters and exits on one print. A one-minute bar shows neither | Text | Revision 10.1.1, tag AC1: a bar does not say how many trades it held, and no case is evidence of two prints. **7a to 7c stay provisional and not approved** |
| T-55 | Causality tests and fixtures, your point 3 | No directed test had a level reached in a later bar with nothing after it, a fill exactly at the stop with nothing after it, the levels inside an extended fill's last bar, or a bar of four equal prices | Test | All added, fixture S-21, three planted faults. Both programs already gave the right outcome |
| T-56 | Causality tests, output assertions | A price that stands only in an unusable second source would have passed as delivered | Test | Only a source that may be read counts |
| T-57 | IC-94, first draft of 0.6.1, points AMB-66 to AMB-69 | One sentence said that a note may be left out and the next that it must be there. Three smaller points were not stated: a scenario in the other list, how far a name counts, and a label twice in one list | Specification, found by the second implementer | IC-94 states all four, the way that program had built them. Agreement on these four is agreement on its own reading. The engine changed on the first of the three: its cap table may now name an alternative |

Found in the pass that answers your review of the published version 0.6.1, commit `2f32199` (R10.1.2, specification version 0.6.2):

| # | Where | What was wrong | Cause | What was done |
|---|---|---|---|---|
| T-58 | Engine against independent, your point 1 | In a file that is no `-exec` file, the engine took an empty object, an empty list, an empty text, 0 and `false` in `manifest_fields` for `null` and ran. The independent program stopped | Implementation (engine). IC-94 did not say what the block may be, and the 19 files did | IC-94, "The block `manifest_fields`": an object in the `-exec` files, `null` in all others. The engine changed. The independent program already did this |
| T-59 | Schema and `tools/check_states.py`, found while testing T-58 | Both accepted an empty object or a full block in a file that is no `-exec` file, and `null` or an empty object in an `-exec` file. Some files made a validator break off with an unrelated error: a list of the two names (the checker, and the engine in the `-exec` files), a text (the checker), and a missing block (both) | Schema: it allowed "an object or null" everywhere | The schema ties the form to the `spec_id`. The checker reports such a file and goes on. The engine stops with its own error |
| T-60 | Engine and checker against independent, your point 2 | `" fre"`, `"fre "` and `"Grid , another tail"` under `not_built` were the names `fre` and `Grid` for the engine and the checker, and other names for the independent program | Specification: IC-94 did not say whether white space counts | IC-94: the text before the first comma, without the white space around it, compared without regard to case. The independent program changed, by its author, from the text. The engine and the checker now fold case in the same way as well |
| T-61 | Tests | Each validator was tested, and no test put the same case to all of them | Test | `tests/validators.py`: 3,366 cases, one verdict required from the engine, the independent program, the schema (for the block) and the checker. On the published version 1,643 of them fail. `tests/frozen_values.py` puts the same cases into files and runs both programs on them. Five new planted faults, three in the engine and two in the independent program |
| T-62 | IC-94, first draft of 0.6.2, points AMB-70 and AMB-71 | It did not say what counts as white space and as case beyond A to Z, or which `spec_id` decides whether a file is an `-exec` file: the ID of the run, or the key in the file | Specification, found by the second implementer | IC-94 states both, the way both programs had them. For the independent program, agreement on these two is agreement on its own reading |

Found in the audit of version 0.6.2 (`08_independent_audit_v0.6.2/S1_AUDIT_REPORT.md`, items of its section C), corrected in specification version 0.6.3 and revision 10.1.3:

| # | Where | What was wrong | Cause | What was done |
|---|---|---|---|---|
| T-63 | Engine against independent, item 22 | The engine took any list in `entry_levels`. A file that named the level `EQ`, which nobody built, ran, and a run that asked for `EQ` got the prices of `E1` under that name. The independent program stopped. No file ever had such a list | Implementation (engine). IC-94 covers every value of `fixed`, and the engine had this key among those it reads from the file | The engine compares the list with the one it implements. IC-94 says that a list counts as one value. 76 cases in `tests/validators.py`, 70 more in `tests/frozen_values.py`, two planted faults. The engine of version 0.6.2 accepts all 70 wrong lists |
| T-64 | SPEC §4.2, §4.4, §4.7, DEC H-06, item 1 | The register said that the SPY paper does not cover a price above the band and below VWAP. Its Figure 5(b) shows one, with no new order | Text, a false statement about a source | The words of the paper and the figure are both cited, and three readings are listed. No reading is chosen. No rule, fixture or program changed |
| T-65 | SPEC §4.7, `REPORTING_REQUIREMENTS.md` 2.7, item 2 | The planned comparison put round trips beside the paper's trade counts, which are almost certainly orders | Text | Three counts are defined. Orders are compared with the paper |
| T-66 | SPEC, VAL, DEC, DATA, this folder's registers, items 3 to 18 | Facts missing or stated too strongly, and choices of this project without a label | Text | Revision 10.1.3, tags `[AD1]` and `[AD2]`. The specification files print the basis of every fixed entry |
| T-67 | VAL §1, `REPORTING_REQUIREMENTS.md` section 5, items 19 and 20 | H-11 and H-12 were asked after three files that carry them had been frozen and run. The reporting list held F1 and R4 up for reports that VAL does not ask for there | Text, conflict between two files | H-11 and H-12 are asked at F0 for those three files. A definition is due before the first run that reports it, a report before it is issued |
| T-68 | VAL §1, row R2, item 21 | The list of artefacts left out the calendar, the splits and the dividends. A gap that nobody can explain could be read as failing the gate or as passing it | Text | The list is complete. The gap is your question, `R2-GAP` in DEC |
| T-69 | VAL §3, assertion 18, second sentence | How an unresolved session of a code file counts rests on F-B12. VAL names only assertion 21 as waiting for it, and the causality report's list of what was not run does the same. The programs hold the figure back, as they should. `S-9` tests the part that does not wait: a processed unresolved day makes the class `incomplete` | Text | **Open.** `GATE_STATUS.md` names it. The wording waits for the next change of VAL, so that the reviewed files keep their hashes |
| T-70 | VAL §3, test "Calendar" | It asks for an expected-behaviour row for an unscheduled close, and VAL §2 has none by that name. SPEC §4.5 says that a day of an announced closure is no session. No text says which closing time the calendar holds when a session ends early without notice. No such day is named in the package's sources | Text | **Open.** To be stated before the calendar is built for R2. A halt in force to the close is tested (A-40, S-15) |

Found in the final check of version 0.6.3, 1 January 2027 (`09_final_verification_v0.6.3/FINAL_VERIFICATION_REPORT.md`). No program, fixture or hashed file changed. Everything open here goes into the one re-issue at the first step of F1, or waits for your answer:

| # | Where | What was wrong | Cause | What was done |
|---|---|---|---|---|
| T-69 | As above | — | — | **Deferred, and safe there.** On a yes to F-B12 the sentence is built and tested at the first step of F1. On a no, assertions 18 and 21 and two sentences of VAL §8.5 are reworded there, because F1 asks that all assertions hold. The list `NOT_RUN` in `tests/causality.py` gets the missing line in the same batch |
| T-70 | As above | Two readings, tried in both programs with a close at 15:30 without notice. Scheduled close kept, with a halt to the close: no return for a position that is open. Actual close in the calendar: the position is priced at 15:29, an exit that nobody could have planned | Text | **Deferred, and safe until the calendar is built for R2.** The first reading uses only rules that are built and tested. The choice is put to you |
| T-71 | SPEC §6 item 25, DEC H-13, `F0_DECISION_SHEET.md` | They say that the paper files, `E0` and `E2` keep a result on 12 March 2020, and the sheet added that the first simulation is not touched. That holds only if the bars of the partly halted minutes exist or their absence is proved | Text, too strong | The sheet is corrected. SPEC and DEC wait for the first step of F1 |
| T-72 | SPEC §2.1 | The four declared delays of an `-exec` run are fixed nowhere. They decide whether an order is sent on 12 March 2020, so they decide whether `E1` of `A1-exec` has a headline | A choice that was in no list of open points | **Open.** On the sheet as a question for the second step of F1 |
| T-73 | IC-18, SPEC §4.8, `REPORTING_REQUIREMENTS.md` 3.7 | IC-18 says that nothing prints during a halt. Both programs take a primary-source bar inside an official halt as an ordinary price. No rule says what such a bar is | Text | **Open.** It belongs to the definition of a suspect print, which is due before the first run of R3 |
| T-74 | `FINAL_CHANGELOG.md` and `FINAL_RECONCILIATION_REPORT.md` against `FINAL_CORRECTION_ADDENDUM_R10_1_3.md` | Two files name a fourth tag, `[AD4]`, for correction 22. The addendum defines three, and no passage carries the fourth | Label | Left until the next change of folder 06. No reader can be misled about a rule by it |
| T-75 | SPEC §1.1 (module `R-1.1`, so also the four Strategy A paper files), correction 4 of version 0.6.3 | It says that 673 days in Figure 3 end in a full stop-out. 673 is a count of pixel columns; about 550 to 600 days is the comparable estimate. It also says that an overshoot of a cent or two is always smaller than a pixel. That fails when the stop is close to the entry, as it probably often was before 2020. Apart from the one outlier, no column lies more than a pixel beyond −1R | Text, my measurement | **Open, for the first step of F1.** The figures lean towards an exit at the level and do not settle it. F-A5 stays a fill-in. No rule changes |
| T-76 | `REPORTING_REQUIREMENTS.md` 2.7, correction 2 | The count of orders in an `-exec` file left out the scheduled exits, which have no order record. A code file has no field for a reversal | Text | Corrected on 1 January 2027. On synthetic data 1,304 filled orders, 236 scheduled exits and 8 trades without an exit make two for each of 774 trades. The report itself is not built |
| T-77 | SPEC §4.7, §6 items 9 and 25; three Strategy B paper files; VAL §1 and §4; CHECK 1.5 and 3.12; `FINAL_RECONCILIATION_REPORT.md` | Small statements. The table on p.31 is not the only published comparison from 2016: p.42 repeats and extends it, and p.32 gives some quarters. The exchange filed on 2 July 2021; 16 July is the date of the release. Item 9 does not say that the four halts of March 2020 are read. `previous_close = raw` is given as the paper's, and the paper does not mention dividends. The list of causes of a difference names the price adjustment for one paper only. The rows for F0 name fourteen of the nineteen questions. The main report still says that the paper does not state a VWAP gate, without Figure 5(b) | Text | **Open, for the first step of F1** |

No mismatch was put down to a fixture that did not follow the text it was written from. One question from the supplementary fixtures (S-8, the size rule at a tie) was closed in IC-30.

## 2. What the text left open

The fixture authors and the blind implementer raised more than 80 points, many of them the same. Each is now a numbered convention in `specs/rules/IC_IMPLEMENTATION_CONVENTIONS.md` (IC-43 to IC-70, IC-76 to IC-92 and IC-94), or a field the fixtures leave unasserted. The conventions are mine, provisional and not approved. None was chosen by looking at a profit figure.

## 3. Conflicts in the register

Two passages disagree. One reading is built. None is settled. Since revision 10.1 they are also in `FINAL_USER_DECISIONS.md`, after H-18, with the gate that needs each answer.

| # | The two passages | Built | If you choose the other |
|---|---|---|---|
| IC-71 | A price above the upper band and exactly on VWAP, no position. SPEC §4.1 and VAL B-7: no entry in any file. SPEC §4.2: `B0-paper` and `B1-paper` test the band only | §4.2: they enter | One case of B-7 and one comparison in each program change. Trades change in five files |
| IC-72 | A flat first candle with bar 09:35 lost to a data gap. SPEC §2.7 table: unpriced. The principle above that table: zero | The table | One test order in each program changes |
| IC-73 | The observed range. VAL §8.5: "the priced sessions of the same cell". The same section keeps later zeros out of every descriptive figure | Sessions before the first unpriced one | Two figures of an incomplete cell change |
| IC-75 | Strategy B, `SG-nextbar` or `nextbar_fill`. An order that never fills works to the close, so the result is a certain zero (the principle of SPEC §2.7). A later unknown input leaves any other session unpriced | Unpriced | A few sessions become zeros, in these two sensitivities only |
| IC-83, 7a | Nothing trades from the entry to the close. SPEC §2.6 prices the exit at the close of the latest bar, which is the entry's own. VAL §3 assertion 7 forbids that | SPEC §2.6, with the flag `scheduled_exit_carried` | Such sessions would need another price or no return |
| IC-83, 7b and 7c | An extended order fills at the open of a bar, and that bar's close prices the exit: the scheduled exit, or a signal exit of a Strategy B paper file. VAL §3 assertion 7 forbids that | The prices SPEC gives | No fill, or no return, for such an order. Sensitivity runs, and the result of record under `nextbar_fill` |
| IC-91 | A halt begins inside the last minute and is in force at the close. If nothing printed in that minute, its class is `G-notrade`. SPEC §2.6, first row of the scheduled-exit table: no return when a halt is in force at the close. Second row: the carried price. If something printed, the bar exists and no row is reached | Priced, by the class or by the bar | Such sessions become unpriced |
| IC-93 | SPEC §2.3 gives `SX-adv` as the worse of the fill bar's low and the next open. The same section, and VAL A-16, say the entry print is never the exit price | The formula | The adverse figure needs another definition. The result of record does not change |
| IC-17 | VAL §3, assertion 6: a halt notice counts from its arrival. Nothing says whether the end of a halt is such a notice | The recorded end, with no delay | Some orders are not sent |
| IC-74 | SPEC §2.3 sets no upper limit on `λ_stop`. At 60 s or more, the closing order is live only after the open that prices it | Accepted | One more refusal |

## 4. Gaps in the register for its next revision

- Both notebooks' share count, the five-row test, the direction and entry lines and the short-side expressions are not in SPEC §1.3 (IC-04, IC-05, IC-43, IC-44).
- SPEC gives `Paper cost` no value for `s_stop` (IC-34).
- VAL B-46 names a field `vol_window_source_dates`. The interface calls it `vol_dates`.
- VAL B-40 lists the unresolved code-file sessions as `s+1` to `s+16`. IC-41 also makes `s` unresolved.
- VAL B-58 says `literal_input_status` is `resolved` on every day. The file's first day has no status, because it is not processed.

These are notes for a later revision. Revisions 10.1, 10.1.1 and 10.1.3 did not take them up: none changes a result. Three notes that stood here are done. SPEC §4.6 now has the short-sale rule of Strategy B (F-BX5). The register now lists `target_R` and three sensitivities that are not built (its sections 3.1 and 3.2). VAL §8.1 now names the report figures that have no definition.

## 5. Limits

- The engine, the fixtures and the independent program were written by the same model family in separate contexts. A misreading they share would not show up as a mismatch. Your review at S1 is the check on that.
- The interface and the conventions were written before the fixtures by the engine's author. They settle points of form for everybody.
- The conventions from version 0.2 on were written after the first comparison. The blind implementer received the new text and no fixture, engine code or figure. Several of those texts were changed after a difference between the programs had been seen (T-26, T-34 to T-36, T-50 and T-53 among them), so later agreement on them is agreement on a text written with that knowledge.
- NOT VERIFIED: what the authors' own listings do with prices that are not numbers, and `round` at an exact half (B-40, SPEC §4.10).
- Withheld until F-B12 is confirmed: the second output of B-63, one clause of B-55, the other-output clause of assertion 21, and two sentences of VAL §8.5.
