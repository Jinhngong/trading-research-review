# What was done about the audit findings

**Prototype, provisional configuration.** 28 December 2026, brought up to date on 29 December after your review R10.1 on 30 December after your reviews of the published revision 10.1 and of the published version 0.6.1, and on 31 December after the audit of version 0.6.2. Part 1 answers `AUDIT_MEMO.md`, the audit of 28 December. Part 2 answers `REVIEW_MEMO_R10_1.md`, the fresh review of 29 December. Part 3 answers `REVIEW_MEMO_R10_1_SECOND_READING.md`, the same reviewer's reading of the corrections of part 2. None found anything blocking. The corrections were made by the engine's author.

## Part 1. The audit of 28 December

| Finding | Done |
|---|---|
| AUD-01 entry and exit at the same print | Conflict in the register. Recorded as IC-83 and built as SPEC §2.6 says. **Your decision.** The first correction was not enough: the test let through more than this case, and assertion 7 of VAL still forbade it. Revision 10.1 writes the conflict into SPEC, VAL and DEC. The review found a third case, 7c. The test now asks for every condition of cases 7a to 7c |
| AUD-02 class of a code file | IC-88. The class rests on processed days only; how a skipped day counts stays with F-B12. Both programs changed |
| AUD-03 stop touched exactly | Fixture S-1 |
| AUD-04 which cost is charged | Fixture S-2, with four different costs |
| AUD-05 other wrong rules that passed | Fixtures S-3 to S-8. Each wrong rule is now a planted fault in `tests/mutants.py` |
| AUD-06 `λ_stop` check never ran | It runs. The ledger row now has the time the closing order goes live |
| AUD-07 checks that could not fail | Replaced: every missing minute must be in the log, every order and exit price must be a price of the bar it names, a notice is used only once it has arrived, no order goes into a known halt or restriction, an order comes after its inputs. Ledger rows are counted apart, so the total is now a count of checks. The check that tested a constant is gone |
| AUD-08 stale report | Written again. Every saved report now names the specification version and the hash of the program it ran |
| AUD-09 missing fields | `equity_status` is on every order row (IC-85). The ledger has `total_delay`, `gap_context`, `fill_price_source`, the source of the gap class, both legs of every trade, and every window observation with its status |
| AUD-10 narrow perturbation tests | All three kinds of data, `E0`, `E1` and `E2`, random settings, `G-halt` in the window test, and sizes checked against `A_0`. Ledger checks still run on the engine only, and the report says so |
| AUD-11 undefined values accepted | IC-86 and IC-87. Both programs refuse them |
| AUD-12 which decision a convention touches | Table in the conventions, section 19 |
| AUD-13 conflicts built one way | They stay open. **Your decision** |
| AUD-14 module lists | V-8.5 and R-2.3 added. Sections that are in no module are listed in the conventions, section 20 |
| AUD-15 figures not produced | Partly closed. Nine outputs were added in version 0.6. Thirty-four are still missing, and seven of those have no definition. `REPORTING_REQUIREMENTS.md` gives each its source, gate and test. **The reporting system is not complete** |
| AUD-16 settings missing from reports | The comparison reports list every setting combination and how often it ran. The fixture report points to the fixture files, which hold their runs |
| AUD-17 state labels | Corrected after your review R10.1. `target_R` of `A-nb2025` is `inf`, SETTLED, with no alternative. The value 10 is a test input, handed over beside a run and refused inside one (IC-89). `M-paper` is a fixed figure of the paper files and not an alternative (SPEC §3, register row 14). `tools/check_states.py` reads every label in all nineteen files, the schema and the register. **The register is version 0.2, which you have not reviewed** |
| AUD-18 trial-ledger schema | A third value for `equity_rule`: "as coded (notebook and code files)" |
| AUD-19 false comments | Corrected |
| AUD-20 log entry from an unusable source | Corrected |
| AUD-21 adjoining halt records | Stated as a convention, IC-84. Behaviour unchanged |
| AUD-22 stale text | Status, README and triage log updated |

The fresh reviewer read these answers again. Its verdict on each is in the table "AUD-01 to AUD-22" of its memo: fourteen confirmed, six partly, one open, one not judged. Part 2 says what was done about the six.

## Part 2. The fresh review of 29 December

| Finding | Checked | Done |
|---|---|---|
| RV-01 the same-bar test let a forbidden trade through | True. The test asked only whether the price was the stop | An exit at a resting level now needs an entry inside the level and a bar whose range reached it, in the entry's bar and in every later one. VAL §3 says so. The reviewer's fault and a second one, a target the bar never reached, are planted faults, and both are caught |
| RV-02 an invalid bar of the second source | True. The text was silent and the programs read it differently | IC-92: such a bar must pass one test, the same for every file, or it is not used. Fixture S-18. The random sets now contain such bars. Both programs changed |
| RV-03 values of the frozen file that the engine ignored | True, and wider than the three examples | IC-94: a program takes each value from the file or stops. `tests/frozen_values.py` changes every value of all nineteen files, one at a time, and asks for another result or a stop. The first run found values that were passed over in both programs. Five planted faults |
| RV-04 a halt at the close with a bar present | True. The question put to you covered one half | IC-91, SPEC §2.6 and DEC now put both halves. The built reading is unchanged. **Your decision** |
| RV-05 outputs missing from the list | True, all six, and the gate of 2.19 | `REPORTING_REQUIREMENTS.md` 2.19, 2.23 to 2.27 and 3.7. None is built |
| RV-06 the adverse scenario can be the entry's own print | True. A conflict inside SPEC §2.3 | IC-93, SPEC §2.3 and DEC. The formula stands, provisionally. The causality tests now recompute the figure and count the cases. **Your decision** |
| RV-07 the end of a halt used before its notice | True | IC-17 is now an open point in the conventions, SPEC §2.5 and DEC. The recorded time stands, provisionally. **Your decision** |
| RV-08 two dividend records for one date | True | IC-87: an error of the input. Both programs stop. A causality test checks it, because a fixture cannot hold an error |
| RV-09 malformed inputs | True | IC-87 says what a decimal string is and what happens to a field that should hold an object. Fixtures S-12 and S-13. Both programs changed |
| RV-10 leftover text | True | SPEC §2.5 names cases 7b and 7c. S-2 has its new wording. The files that were named and missing now exist. The sentence about a second review was written too early; it is true now, and says what that review did not read |

**The message about `gap_class`.** The reviewer could not settle from the record which came first, the difference between the programs or the change of the text. The time stamps settle it. The engine's author saw the difference first, changed INTERFACE §3.4 a minute later, and then told the second implementer that no program's result had led to the changes. For `gap_class` that was false. The message held no figure and no value beyond the text. The implementer has been told, and `independent/AMBIGUITIES.md` records it. For this passage the agreement of the two programs is agreement on a text that was changed after a difference had been seen.

## Part 3. The second reading of 29 December

The reviewer read the corrections of part 2 and judged five fixed (RV-02, RV-04, RV-05, RV-07, RV-08) and five partly fixed. Each point below was checked and is true, except where the table says otherwise.

| Point | Done |
|---|---|
| RV-01 case 7a let two wrong exits through | The condition is in VAL §3 (7a and 7b) and in IC-83: in Strategy A the entry is inside the stop, and the bar reached neither level. The test now reads every bar from the entry to the exit again and asks what came first. Fixture S-19 has the case that no fixture had. Both of the reviewer's faults are planted |
| RV-03 the engine ran with a key missing | It stops on a missing or unknown key, as the second program did. `tests/frozen_values.py` removes every key once |
| RV-06 one point both open and settled | The sentence under "Not decisions" in DEC and the one in SPEC §5.2 now name IC-93 as open |
| RV-09 a list as a scenario name; prices such as `.5` | Refused with the reason of the field. A price that is no decimal string is not a number in every file. Tests in `tests/causality.py` |
| RV-10 the package did not exist | It was written after the last test run. It exists now |
| RV-11 a setting that is not built ran under its own name | IC-94 now covers the settings, the margin scenarios with their caps, and the cost model. Both programs stop. **This is the edit your own answers will lead to,** so it matters for F0 |
| RV-12 IC-92 went against SPEC §4.8 | True, and the convention was wrong. It now follows SPEC. Both programs changed. It is not a point for DEC, because SPEC answers it |
| RV-13 the version number stayed 0.6 | Left as it is. The last version you were given is 0.5. Every working state since then was 0.6, and the hashes in `specs/MANIFEST.json` name the one you review. The published state was 0.6, so the corrections of part 4 are 0.6.1 |
| RV-14 the price of a later stop was not tested | Every stop and target price of the paper and `-exec` files is now recomputed. A fault is planted |
| `R_budget` uses `risk_fraction` | Named in the S1 package. No figure changes, since every file has 1% |
| T-26 named one program only | Corrected |

## Part 4. Your review of the published revision 10.1, 30 December

| Your point | Done |
|---|---|
| 1. IC-92, IC-63 and IC-80 (AMB-59) | True. Your reading is the one the text requires. IC-63 says that a source that cannot be used is "not used at all", and SPEC §4.8 and VAL §8.5 give a second source no use but recovery and evidence, both only when it is unadjusted and proven. IC-80 did not say in which rows a volume is tested, so it did not ask for more. It now names them. The engine changed. T-50, T-51 |
| 2. IC-94 (AMB-65) | True for both programs and for the state checker. All three now refuse a label in two places. IC-94 says what each program tests and what only the schema and the checker test. T-52, T-53 |
| 3. IC-83, cases 7a to 7c | Two sentences claimed more than a bar shows, in VAL §3 and in SPEC §4.6. Corrected. The conditions you list were in place. Missing cases were added to the tests and as fixture S-21. S-19 is unchanged. No reading was chosen. T-54, T-55 |
| 4. Publication history | A dated note in the addendum of revision 10.1, section 5 |
| 5. Verification | `RUN_LOG.md` |

**What the two programs still do differently with an altered file.** In 17 of the tested changes to a number or a text of the `fixed` block, one program follows the file and the other stops: the band window, the target test and the list of entry levels. IC-94 allows either. None of them is a label with two states, and neither program gives the old figures under the changed file.

**What was tested with your findings put back.** The published engine fails 912 of the 2,538 checks of the new second-source test, and 38 of the 266 on invalid volumes in the primary source. In the extended frozen-file test it lets 1,818 cases through that must stop, and the published second program 1,046. The published state checker catches none of the 619 contradictions that the present one plants.

## Part 5. Your review of the published version 0.6.1, 30 December (R10.1.2)

| Your point | Done |
|---|---|
| 1. `manifest_fields` in files that are not `-exec` files | True. Your reading is built: only `null` is `null`. It is the reading of the 19 files and of the independent program. IC-94 now says it, and it says what an `-exec` file must hold. The schema and the state checker had a gap of their own here, which is closed. T-58, T-59 |
| 2. The name of a label | True. Your rule is built in all three validators: the text before the first comma, without the white space around it, without regard to case. T-60 |
| 3. Verification | `tests/validators.py` puts every case to all validators. `RUN_LOG.md` has the full run. T-61 |

**What did not change.** No trading rule, setting, fixture or figure. Folder 06 was not edited, so the package stays at revision 10.1.1, and only the specification files have a new version, 0.6.2.

**What the published version did with the new cases.** Of 3,366 cases, 1,643 did not get the right verdict from all. The engine accepted 65 forms of `manifest_fields` that it must refuse, and stopped 25 others with an error that was not its own. The schema accepted 38 and the state checker 38. The independent program accepted 1,440 labels that have the name of another one: all those with white space around the name. The engine and the checker accepted 56, all with a letter that only case folding treats as an `s`.

## Part 6. The audit of version 0.6.2, 30 December, and your words "Make the corrections", 31 December

The report is `08_independent_audit_v0.6.2/S1_AUDIT_REPORT.md`. Its section C lists 22 corrections. All are made, in one batch: specification version 0.6.3, with revision 10.1.3 of the package. Every changed passage of folder 06 is in `FINAL_CORRECTION_ADDENDUM_R10_1_3.md`, with before and after.

| Correction | Done in |
|---|---|
| 1. The state above the band and below VWAP | SPEC §4.2, §4.4, §4.7; DEC H-06; evidence register, B4; the reading of `B1-paper`, `B2-paper` and the two `.text` files |
| 2. The paper's "trades" are orders | SPEC §4.7, §6 item 8; `REPORTING_REQUIREMENTS.md` 2.7; the reading of the three Strategy B paper files |
| 3. The halts of March 2020 | SPEC §6 item 25; VAL §8.5; DEC H-13; DATA §2; CHECK 2.10 |
| 4. Figures 3 and 6 of the ORB paper | SPEC §1.1, §6 item 23; DEC, "Not decisions"; evidence register, A4 |
| 5. The monthly table on p.31 of the SPY paper | SPEC §4.7; the reading of `B2-paper` |
| 6. The free second source misses the first window | DATA §2, §3.2; DEC H-02, H-03, H-13, H-15 |
| 7. 0.13 is after commission | VAL §8.3 |
| 8. The risk-free rate is coded as 0 | SPEC §1.3; VAL §8.1 |
| 9. The counts of conventions and conflicts | Evidence register, C5 and C6 |
| 10. As-traded prices are our choice | SPEC §0, §1.1 (F-A12), §1.2, §4.4 (F-B14), §6 item 26; VAL §4; evidence register, A12 and B17; the reading of the seven paper files |
| 11. The fill price of the Strategy B paper files is our choice | SPEC §4.4 (F-B13); evidence register, B16; the reading of the three files |
| 12. The basis of every fixed entry | `tools/build_specs.py`; the table "Fixed entries" in all nineteen files; `CONFIGURATION_REGISTER.md` §2 |
| 13. The half-hour stop | SPEC §4.1; evidence register, B5a |
| 14. The two short-sale rules | SPEC §2.3 (F-AX7), §4.6 (F-BX5), §6 item 5; IC-35; DEC, question `SSR`; CHECK 4.7; `CONFIGURATION_REGISTER.md` §3.2; the reading of the six `-exec` files |
| 15. The lower commission tier | The reading of `B2-paper`; evidence register, B19 |
| 16. The notebooks' results, samples and second mode; which rule wins | SPEC §0, §1.3, §1.4; the reading of `A-nb2025` and `A-nb2026` |
| 17. The sample dates and the 1,795 trades | SPEC §1.1; the reading of the four Strategy A paper files |
| 18. `R_budget` under another cap | SPEC §1.5; the reading of `A1-exec` and `A2-exec` |
| 19. H-11 and H-12 at F0 | VAL §1; SPEC §6; DEC; CHECK 1.5, 1.14, 4.9; `GATE_STATUS.md` |
| 20. When a definition and a report are needed | VAL §1; `REPORTING_REQUIREMENTS.md`; the conventions, section 20 |
| 21. Gate R2 | VAL §1; SPEC §2.5, §6 item 27; DEC, question `R2-GAP`; CHECK 1.13, 5.2 |
| 22. The engine refuses an entry level that nobody built | `engine/config.py`; IC-94; `tests/`. T-63 |

**What did not change.** No trading rule, no setting, no default, no alternative, no fixture and no expected figure. The configuration block of every file is the one of version 0.6.2, apart from the version and the hashes. The independent program and the fixtures were not edited.

**What this relaxes.** Correction 20 takes away a block that I had written into the reporting list: F1 no longer waits for the reports. VAL never asked for it. The reports that keep a headline figure off an incomplete result still come before the first run on real data.

## Not covered

- No reviewer has read the corrections of part 6. The audit of 30 December read version 0.6.2, so it covered those of parts 3 to 5. The tests, the planted faults, the fixtures and the second program were run on them.
- Both reviewers, the fixture authors and both programs come from the same kind of model. The reviews are separate readings, **not a genuinely independent verification**. That needs a person, or a differently built system, reading the papers and the published code.
- The separation of the second implementer was by instruction and by an own folder. The project folder was not locked. The transcripts show that it opened nothing there. They cannot show more than that.
