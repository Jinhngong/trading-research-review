# S1 review package

**Prototype, provisional configuration.** Specification version 0.6, revision 10.1 of the package. 29 December 2026.

**S1 waits for your review. Nothing here passes it.** S2 to S5 are not passed. No H-numbered decision, F-B12 or IC-83 is approved. All data is synthetic, and no figure is a research result.

## 1. What changed since the version you saw (0.5)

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

**No reviewer has read the last corrections,** those after the second reading. The tests, the planted faults and the second program were run on them. That is why your review matters most for IC-92, IC-94 and the wording of cases 7a and 7b.

## 2. What the tests show

| Check | Result |
|---|---|
| Specification files are the text of folder 06 | 48 files, 0 differ |
| State labels | 203 labels in 19 files, 0 problems. 6 of 6 planted wrong labels caught |
| Fixtures, both programs | 137 fixture files, 5,086 expected outputs. Engine: 0 differ. Second program: 0 differ. A-Q1 has no output that can be written |
| Second program's own tests | 251 run, all passed |
| Comparison, ordinary data | 2,016 runs on 16 data sets, 0 differ |
| Comparison, rare events | 2,280 runs on 24 data sets, 0 differ |
| Comparison, gaps next to the close or a decision (new) | 2,280 runs on 24 data sets, 0 differ |
| Causality assertions | Engine: 1,570,414 checks, 0 failed. Second program, without ledger: 1,332,710 checks, 0 failed |
| Same-bar exits, engine | Let through: 1,024 of case 7a (135 of them one print for entry and exit), 784 of 7b, 30 of 7c. With one condition broken at a time, 20,240 variants, all refused |
| Frozen files, one edit at a time: another value, a setting that is not built, a missing key (new) | 1,042 edits of 19 files. Ignored by the engine: 0. By the second program: 0 |
| Planted faults | 89 planted, 88 caught, 0 missed, 1 known gap (rounding at an exact half, which VAL B-10 avoids) |

Exit codes: all 0.

`RUN_LOG.md` has every command, exit code, count and hash. **Not run:** the bar-stamp test and the daylight-saving test, which need a vendor's data; the clause of assertion 21 that waits for F-B12; checks on quote-based fills, which are not built; ledger checks on the independent program, which writes no ledger.

**How to read the counts.** They count evaluated assertions and compared runs on generated data, not independent tests of a strategy. One session can be read by many assertions. Ledger rows that a check only looks at are counted apart and are not in these figures.

A match shows that a program does what the text says. It does not show that the text is right, and it says nothing about profit or real execution.

## 3. How independent the checks are

**None of this is a genuinely independent verification.** The engine, the second program, the fixtures and both reviews come from the same kind of model in separate contexts. They catch slips. They can share a misreading, and matching outputs would not show it. Your review is the first check of another kind.

| | What the record shows | What weakens it |
|---|---|---|
| Second program | A scan of its transcript (273 tool calls): it opened its own folder, which holds the specifications and the interface, and the output of its own commands. No line of the engine or of the fixtures appears in what it read | The separation was an instruction, not a lock. Only its first version was written with no knowledge of a difference: it disagreed with the engine in 80 and 3 of 2,032 runs. Several texts were then changed after differences had been seen |
| Fixtures | Their authors saw no engine code and no output of a program | They had some readings from me, for example which day is traded first in the code files |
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
| IC-83, 7a | Nothing trades after the entry. Is the exit priced in the entry's own bar? In a Strategy B paper file that is **one print for both** | Yes, flagged | F0 for paper files; second step of F1 for `-exec` |
| IC-83, 7b and 7c | An extended order fills in the bar whose close prices the exit. Does it stand? | Yes | Second step of F1 |
| IC-91 | A halt begins inside the last minute and is in force at the close. A priced exit, or no return? | Priced: at the last bar if it exists, else carried | F0 for paper files; second step of F1 for `-exec` |
| IC-71 | Strategy B, flat, price outside the band and exactly on VWAP. Enter? | `B0-paper`, `B1-paper`, `B2-paper` and `.text` enter | F0 |
| IC-72 | Strategy A, flat first candle, and bar 09:35 lost to a data gap. Unpriced, or a zero? | Unpriced | F0 |
| IC-73 | Observed range of an incomplete cell. With the zeros after equity became unknown? | Without | F0 |
| IC-74 | An exit delay of 60 seconds or more. Accept? | Accepted | Second step of F1 |
| IC-75 | An extended order that never fills, then an unknown input. Unpriced, or a zero? | Unpriced | Second step of F1 |
| IC-93 | The adverse scenario after a fill beyond the stop can be the entry's own print. Let the formula stand? | It stands. The result of record is not touched | Second step of F1 |
| IC-17 | When does a halt end for an order: at the recorded time, or when the notice could arrive? | At the recorded time | Second step of F1 |
| F-B12 | How a code file's session counts outside its own table | Withheld | F0 |
| Report figures | Hit rate, range and gap of unpriced sessions, break-even cost, a whole cell under `SX-adv`, what a suspect print is, and some breakdown choices have **no definition** | Not built | Before the first run that reports each |

## 5. What stays provisional

- The fifteen settings of `CONFIGURATION_REGISTER.md`. H-01 to H-18 are unanswered. The register is now version 0.2, and you have reviewed version 0.1 only.
- Every convention in `IC_IMPLEMENTATION_CONVENTIONS.md`. They are mine. Its section 19 says which of them a decision of yours could change.
- Cases 7a to 7c, as above.

## 6. What to review for S1

1. `CONFIGURATION_REGISTER.md`: row 14 and sections 3.1 and 3.2. They are new.
2. `specs/rules/IC_IMPLEMENTATION_CONVENTIONS.md`: section 15 (the conflicts) first, then section 18 (new), then the rest.
3. The nineteen files in `specs/`. Read one of each kind in full, for example `A1-paper.touch`, `A1-exec`, `B1-paper`, `B1-exec.text`, `A-nb2025` and `B1-code-py`. The others differ from them in the configuration block and in a few modules.
4. `reports/REPORTING_REQUIREMENTS.md`, section 3: figures the specification asks for and does not define.
5. `reports/REVIEW_MEMO_R10_1.md` and `REVIEW_MEMO_R10_1_SECOND_READING.md`: what the fresh reviewer found. The answers are in `reports/AUDIT_DISPOSITION.md`.

S1 passes when you say that you have reviewed the specification files. It is not a freeze. It approves no setting and none of the conflicts in section 4.

## 7. What waits for later gates

| Gate | What |
|---|---|
| S6 | The run zone, trial ledger and output screening. Needs H-09. Not started |
| F0 | Your answers to H-06, H-07, the H-08 structure, H-13, H-15 to H-18, F-B12, and the F0 rows of section 4 |
| F1, step 1 | The missing report outputs that the paper, notebook and code files need. All of S3 to S5 again |
| F1, step 2 | H-11, H-12, H-14, the other rows of section 4, the missing outputs of the `-exec` files |
| R0 and later | Everything with real data. Not authorised |
