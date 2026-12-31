# S1 review package

**Prototype, provisional configuration.** Specification version 0.6.3, revision 10.1.3 of the package. 31 December 2026.

**Note, 31 December 2026: you have reviewed the files and passed S1 (`S1_RECORD_2026-12-31.md`), and later that day S2 to S5 (`S2_TO_S5_RECORD_2026-12-31.md`). The rest of this file is as you were given it.**

**S1 waits for your review. Nothing here passes it.** S2 to S5 are not passed. No H-numbered decision, F-B12 or IC-83 is approved. All data is synthetic, and no figure is a research result.

## 1. What changed

### 1.1 Since the published version 0.6.2 (R10.1.2)

Three reviewers read version 0.6.2 against both papers and the authors' code (`08_independent_audit_v0.6.2/S1_AUDIT_REPORT.md`). They found no wrong trading rule. They found 22 things to correct, and you said "Make the corrections". They are made in one batch. **No trading rule, setting, fixture or expected figure changed.**

| Group | What was wrong | Now |
|---|---|---|
| **Statements about the sources** (1 to 9) | The files said that the SPY paper is silent on a price above the band and below VWAP. Its Figure 5(b) shows one, and no new order. The paper's trade counts were taken for round trips. The halt times of March 2020 were not verified | Each statement has its evidence and its limit. The figure is in front of you for H-06. Orders are compared with orders. The halt of 12 March 2020 leaves the `E1` result of Strategy A incomplete under the built settings, unless that day's first candle was flat |
| **Labels and missing facts** (10 to 18) | Some choices of this project looked like facts of the source: as-traded prices, the fill price of the Strategy B paper files, both short-sale rules, the half-hour stop | Each has a label. Every specification file prints where each fixed entry comes from. The opposite short-sale rules of the two strategies are a new question for you, `SSR` |
| **Gate text** (19 to 21) | H-11 and H-12 were asked after three files that carry them had been run. My reporting list held up F1 for reports that the protocol does not ask for there | H-11 and H-12 are asked at F0 for those three files. F1 waits for no report. What must exist before the first real run is listed. The treatment of a gap that nobody can explain is a new question, `R2-GAP` |
| **One check in the engine** (22) | The engine accepted a list with an entry level that nobody built. No file had one | It stops, as the second program did |

**No reviewer has read these corrections.** The full list, with the place of each, is in `AUDIT_DISPOSITION.md`, part 6. Before and after are in `FINAL_CORRECTION_ADDENDUM_R10_1_3.md`.

### 1.2 Since the published version 0.6.1 (R10.1.2)

This answers your review of commit `2f32199`. It concerns IC-94 and the programs that check a specification file. No trading rule, setting, fixture or figure changed, and folder 06 was not edited.

| Your point | What was wrong | Now |
|---|---|---|
| **1. `manifest_fields` outside the `-exec` files** | The engine took `{}`, `[]`, `""`, 0 and `false` for `null`. The second program refused them | Only `null` is accepted there, and only the full block in an `-exec` file. IC-94 says it. Both programs, the schema and the state checker enforce it. The schema and the checker had a gap of their own |
| **2. The name of a label** | The engine and the checker ignored white space around a name. The second program did not | One rule in IC-94 and in all three: the text before the first comma, without the white space around it, without regard to case |

The audit of 30 December read these two corrections and found nothing against them.

### 1.3 Since the published version 0.6 (revision 10.1)

This answers your review of commit `c998dd4`. No trading rule changed, and no figure of an ordinary run changed.

| Your point | What was wrong | Now |
|---|---|---|
| **1. IC-63, IC-80, IC-92** | An adjusted or unproven second source with an invalid volume stopped the engine. The second program did not read it. IC-80 did not say which rows it covers | IC-63 governs: such a source is not read, its volumes included. IC-80 names the rows and says what a volume is. In a **usable** source an invalid volume still stops the program, and an invalid price recovers nothing and contradicts `G-notrade` (IC-92) |
| **2. IC-94** | A label could be in use, or a defined alternative, and `not_built` at once. Neither program nor the state checker noticed | All three refuse it, for settings, margin scenarios and the cost model. IC-94 says what each program tests, and what only the schema and the checker test |
| **3. IC-83, cases 7a to 7c** | VAL §3 said that the exit's price is observed after the entry's. SPEC §4.6 said that no B trade enters and exits on one print. A one-minute bar shows neither | Both say what a bar cannot show: how many trades it held. No case is evidence of two prints. Missing cases are tested, and S-19 is unchanged. **Still provisional, not approved, and your decision** |
| **4. Publication** | The addendum of revision 10.1 said it had not been pushed | A dated note names the commit |

Found on the way, and corrected:

- The engine took `true`, and `1000.0` after a 1000, as a volume.
- The engine ran a `signal_reading` with the rule of the other reading. The second program stopped.
- The output tests accepted a price that stands only in a source nobody may read.
- My first wording of IC-94 contradicted itself about notes. The second implementer saw it.

These corrections were published as version 0.6.1. Your review of it raised the two points of 1.2.

### 1.4 Since version 0.5

| Subject | Before | Now |
|---|---|---|
| **IC-83 and assertion 7** | SPEC §2.6 allowed an exit that VAL §3, assertion 7, forbade. The test let through more than the convention did | SPEC, VAL, DEC and the conventions name the same conflict. The test lets through three exact cases, 7a to 7c, and nothing else. **Provisional: still your decision** |
| **`target_R` = 10 in `A-nb2025`** | Listed under a label that is not one of the four states | The file has one value, `inf`, SETTLED. 10 is a test input, handed over beside a run. An ordinary run that asks for it is refused |
| **`M-paper`** | Called a defined alternative | A fixed figure of the paper files that have a cap. No `-exec` run can select it |
| **State labels** | One label outside the four | 203 labels in 19 files. All are one of the four |
| **Report outputs** | Some left out, listed in a few lines | Nine added. Thirty-four still missing, each with its source, gate and test. Seven of them have no definition. **The reporting system is not complete** |
| **Three new conflicts** | Not noticed | IC-91, a halt at the close. IC-93, an adverse scenario that can be the entry's own print. IC-17, the end of a halt used before its notice. Recorded in SPEC and DEC, **your decision** |
| **Engine** | — | Before the review, four corrections that touch no price or size: the gap class of a closing order with no later bar, the context of a ledger row, the settings shown by a refused run, and an annualised return too large for a number. After it, those of the next table |

**The fresh review.** A reviewer who had not seen the project read the corrections, both programs and the record. Then it read the corrections that this led to. Neither reading found anything that blocks S1. What it found:

| Finding | What was done |
|---|---|
| The same-bar test let forbidden trades through, for example a stop that was reached and ignored when nothing traded afterwards | The conditions of 7a and 7b are complete. The test reads every bar from entry to exit again. New fixture S-19 |
| The programs disagreed on an invalid bar of the second source. My first rule for it, IC-92, then went against SPEC §4.8 | IC-92 now follows SPEC: such a bar repairs nothing, and it still shows that something was recorded. Such a session has no recorded return |
| **Both programs ignored some values of a frozen file.** In the engine, a changed target multiple changed nothing, and the run still carried the new file's hash | A program takes each value from the file or stops (IC-94). A new test changes every value, one at a time |
| **A setting that was never built ran under its own name with the default rule** | Both programs stop. This is the kind of edit your answers at F0 will lead to |
| The question about a halt at the close covered one half | Both halves are in the question |
| One point stood as open and as settled in two files | Both files now say that it is open (IC-93) |
| Six required report outputs were missing from the list, and one stood at too late a gate | Listed. None is built |
| Malformed input, wording, one stale entry | Corrected. Two of these points are new conflicts (IC-93, IC-17) |

**One statement of mine was false.** I told the second implementer that a change of the interface text did not follow from a program's result. For one field, `gap_class`, it did. The message held no figure. It is corrected with the implementer and recorded in `TRIAGE_LOG.md`, T-39.

**One thing to know about `R_budget`.** SPEC §1.5 prints 1%. The programs now take that figure from `risk_fraction`, as in the sizing rule. No figure changes, because every file has 1%.

**No reviewer has read the last corrections,** those of 1.1. The tests, the planted faults and the second program were run on them. They are mostly text, and no program can test whether a sentence about a paper is true. That is why your review matters most for the places named in section 6.

## 2. What the tests show

| Check | Result |
|---|---|
| Specification files are the text of folder 06 | 48 files, 0 differ |
| State labels | 203 labels in 19 files, 0 problems. 6 of 6 planted wrong labels caught |
| One label, one state | 619 contradictions planted in copies of the files, one at a time, 619 caught by the state checker (cost model 90 of 90; margin scenarios 36 of 36; settings 493 of 493) |
| The state checker on the points of 1.2 | 2,456 spellings of a name, 2,456 caught. 720 names that only look alike, 720 let through. 171 wrong forms of `manifest_fields`, 171 caught. 19 right ones, 19 let through |
| One verdict from every validator: labels, `manifest_fields` and, for the two programs, lists of entry levels (new) | 3,442 cases in 19 files, 0 without agreement |
| Fixtures, both programs | 139 fixture files, 5,919 expected outputs. Engine: 0 differ. Second program: 0 differ. A-Q1 has no output that can be written |
| Second program's own tests | 282 run, all passed |
| Comparison, ordinary data | 2,016 runs on 16 data sets, 0 differ |
| Comparison, rare events | 2,280 runs on 24 data sets, 0 differ |
| Comparison, gaps next to the close or a decision | 2,280 runs on 24 data sets, 0 differ |
| Causality assertions | Engine: 1,645,817 checks, 0 failed. Second program, without ledger: 1,408,113 checks, 0 failed |
| Same-bar exits, engine | Let through: 1,024 of case 7a (in 135 of them the same close is the entry and the exit), 1,864 of 7b, 30 of 7c. With one condition broken at a time, 20,240 variants, all refused |
| Frozen files, one edit at a time: another value, a label that is not built, a missing key, a label with two states, a wrong `manifest_fields`, a list of entry levels that nobody built (new), an allowed edit | 8,794 cases on 19 files. Wrong in the engine: 0. In the second program: 0 |
| Of the causality checks: an unusable source against a usable one with an invalid bar | Engine 2,766, second program 2,766 |
| Planted faults | 122 planted, 121 caught, 0 missed, 1 known gap (rounding at an exact half, which VAL B-10 avoids) |

Exit codes: all 0.

`RUN_LOG.md` has every command, exit code, count and hash. **Not run:** the bar-stamp test and the daylight-saving test, which need a vendor's data; the clause of assertion 21 that waits for F-B12; checks on quote-based fills, which are not built; ledger checks on the independent program, which writes no ledger.

**How to read the counts.** They count evaluated assertions and compared runs on generated data, not independent tests of a strategy. One session can be read by many assertions. Ledger rows that a check only looks at are counted apart and are not in these figures.

A match shows that a program does what the text says. It does not show that the text is right, and it says nothing about profit or real execution.

## 3. How independent the checks are

**None of this is a genuinely independent verification.** The engine, the second program, the fixtures, both reviews and the audit come from the same kind of model in separate contexts. They catch slips. They can share a misreading, and matching outputs would not show it. Your review is the first check of another kind.

| | What the record shows | What weakens it |
|---|---|---|
| Second program | A scan of its transcript (321 tool calls): it opened its own folder, which holds the specifications and the interface, and the output of its own commands. Five short lines that it read stand word for word in the engine, the project's tests or a fixture script as well: two lists of the interface's field names and three lines of common code. It read all five in files of its own. Once it wrote a log one folder too high for a few seconds, and said so | The separation was an instruction, not a lock. Only its first version was written with no knowledge of a difference: it disagreed with the engine in 80 and 3 of 2,032 runs. Several texts were then changed after differences had been seen, IC-63 and IC-94 of version 0.6.1 among them |
| Fixtures | Their authors saw no engine code and no output of a program | They had some readings from me, for example which day is traded first in the code files. For S-20 and S-21 I named the cases, and the author worked out the figures. That author also read VAL §3 in folder 06, which was not on the list of texts it was given |
| Fresh reviewer | It changed no file. It ran its own damaged data through both programs | I wrote its brief |

**Shared assumptions that agreement would not expose.** The reviewer named thirteen. The first five in this list are new, or their effect was not stated before.

- **Under `M-1x`, B2 is the same strategy as B1 whenever daily volatility is 2% or less.** The cap of 1 then binds. A comparison of the two at that margin says almost nothing about volatility sizing.
- **Under `M-1x`, Strategy A mostly trades a full-size position, not a 1% risk.** The paper's cap of 4 already bound about 60% of its QQQ trades. `R_budget` figures are then not comparable with the paper's 0.13 and 0.18.
- Stop and target are not rounded to the one-cent tick, so some modelled orders could not be placed.
- The target counts from the instant of the fill, although its price depends on the fill.
- Drawdown comes from daily results and hides losses within the day.
- Stops fill at their level, or at the open beyond it, less a fixed cost. In a fast market that flatters Strategy A.
- A broker's minimum commission is in no `-exec` cost until a broker is named.
- The rules for the code files come from one reading of the published listings, which both programs share until R3.

The full table is in `REVIEW_MEMO_R10_1.md`.

## 4. Unresolved conflicts

One reading of each is built, so that the programs run. None is approved. The full text is in `FINAL_USER_DECISIONS.md`, after H-18. None blocks S1.

| # | The question | Built for now | Needed |
|---|---|---|---|
| IC-83, 7a | Nothing trades after the entry. Is the exit priced in the entry's own bar? In a Strategy B paper file that entered at the close of its decision bar, that is **one print for both** | Yes, flagged | F0 for paper files; second step of F1 for `-exec` |
| IC-83, 7b and 7c | An extended order fills in the bar whose close prices the exit. Does it stand? The bar does not show whether that is one print or two | Yes | Second step of F1. For the Strategy B paper files at F0, if you choose a longer order lifetime or a next-bar price there |
| IC-91 | A halt begins inside the last minute and is in force at the close. A priced exit, or no return? | Priced: at the last bar if it exists, else carried | F0 for paper files; second step of F1 for `-exec` |
| IC-71 | Strategy B, flat, price outside the band and exactly on VWAP. Enter? | `B0-paper`, `B1-paper`, `B2-paper` and `.text` enter | F0 |
| IC-72 | Strategy A, flat first candle, and bar 09:35 lost to a data gap. Unpriced, or a zero? | Unpriced | F0 |
| IC-73 | Observed range of an incomplete cell. With the zeros after equity became unknown? | Without | F0 |
| IC-74 | An exit delay of 60 seconds or more. Accept? | Accepted | Second step of F1 |
| IC-75 | An extended order that never fills, then an unknown input. Unpriced, or a zero? | Unpriced | As the row for 7b and 7c |
| IC-93 | The adverse scenario after a fill beyond the stop can be the entry's own print. Let the formula stand? | It stands. The result of record is not touched | Second step of F1 |
| IC-17 | When does a halt end for an order: at the recorded time, or when the notice could arrive? | At the recorded time | Second step of F1 |
| F-B12 | How a code file's session counts outside its own table | Withheld | F0 |
| `SSR` (new) | While a short-sale restriction is in force, may a strategy open a short? | Strategy A no, Strategy B yes, in the `-exec` files. Both are choices of this project | Second step of F1 |
| `R2-GAP` (new) | A gap in the data whose cause is never found. Does it stop gate R2, or does that session stay unpriced? | Nothing. No program needs it before real data | Before R2 is judged |
| Report figures | Hit rate, range and gap of unpriced sessions, break-even cost, a whole cell under `SX-adv`, what a suspect print is, and some breakdown choices have **no definition** | Not built | Before the first run that reports each |

## 5. What stays provisional

- The fifteen settings of `CONFIGURATION_REGISTER.md`. H-01 to H-18 are unanswered. The register is now version 0.3, and you have reviewed version 0.1 only.
- Every convention in `IC_IMPLEMENTATION_CONVENTIONS.md`. They are mine. So are the fixed entries that the specification files call a choice of this project. Section 19 of the conventions says which of them a decision of yours could change.
- Cases 7a to 7c, as above.

## 6. What to review for S1

1. The nineteen files in `specs/`. Read one of each kind in full, for example `A1-paper.touch`, `A1-exec`, `B1-paper`, `B1-exec.text`, `A-nb2025` and `B1-code-py`. The others differ from them in the configuration block, the reading and a few modules. **The reading and the table "Fixed entries" are where this version differs most from the last.** What that table calls a choice of this project is not in the papers. You accept it by passing S1, or you say what to change.
2. SPEC §4.2 (module R-4.2): the three readings of a price above the band and below VWAP. You need not choose one for S1.
3. `CONFIGURATION_REGISTER.md`: row 14, the meaning of SETTLED in section 2, and sections 3.1 and 3.2.
4. `specs/rules/IC_IMPLEMENTATION_CONVENTIONS.md`: section 15 (the conflicts) first, then IC-63, IC-80, IC-87 and IC-94, then the rest of section 18, then the rest. Version 0.6.1 changed five conventions: these four and IC-83. Version 0.6.2 changed IC-94 once more. Version 0.6.3 changed IC-35 and one bullet of IC-94.
5. `reports/REPORTING_REQUIREMENTS.md`, section 3: figures the specification asks for and does not define. Section 5: when each must be there. This version relaxed it.
6. `08_independent_audit_v0.6.2/S1_AUDIT_REPORT.md`, and `reports/REVIEW_MEMO_R10_1.md` and `REVIEW_MEMO_R10_1_SECOND_READING.md`: what the reviewers found. The answers are in `reports/AUDIT_DISPOSITION.md`.

S1 passes when you say that you have reviewed the specification files. It is not a freeze. It approves no setting and none of the questions in section 4. The words are yours. To tie them to these files, name version 0.6.3 and the hash of `specs/MANIFEST.json`, which holds the hash of every file and module:

`8417d5ef75c4ceb618bbc3ee055f13ae5b115c4ffd53bfb55f0ffa278077f369`

## 7. What waits for later gates

| Gate | What |
|---|---|
| S6 | The run zone, trial ledger and output screening. Needs H-09. Not started |
| F0 | Your answers to H-06, H-07, the H-08 structure, H-13, H-15 to H-18, F-B12, the F0 rows of section 4, and H-11 and H-12 for `B0-paper`, `B1-paper` and `B2-paper` |
| F1, step 1 | All of S3 to S5 again, on the paper, notebook and code files with your answers in them |
| F1, step 2 | H-14, H-11 and H-12 for the `-exec` files, and the other rows of section 4 apart from `R2-GAP` |
| R2 | Your answer to `R2-GAP` |
| The first run on real data | Six outputs that do not exist yet, and the definitions of 3.1 to 3.3 (`REPORTING_REQUIREMENTS.md` section 5). The other reports are due before the report that shows them |
| R0 and later | Everything with real data. Not authorised |
