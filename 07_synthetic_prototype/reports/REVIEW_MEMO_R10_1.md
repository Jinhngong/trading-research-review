> **What this file is.** The memo of the fresh, read-only reviewer asked for in R10.1, point 4. It was written on 29 December 2026 on version 0.6 of the prototype as it stood before the corrections it led to. The text below the line is the reviewer's, word for word.
> The reviewer is another run of the same kind of model, in a separate context. It had not written the engine, the second implementation, the fixtures or the texts. **That is a separate reading, not a genuinely independent verification.**
> It changed no project file: the hashes of all files before and after its work are the same.
> What was done about each finding is in [AUDIT_DISPOSITION.md](AUDIT_DISPOSITION.md).

---

# Review memo R10.1: synthetic prototype

## First

**Is there a blocking finding for the S1 review? No.** At the settings of record, on valid data, I found no wrong figure. Five findings are important. RV-03 bears directly on S1: an edit to a frozen file can fail to reach the engine.

**Read:** SPEC, VAL, DEC, the conventions (v0.6), INTERFACE, the configuration register, audit memo and disposition, triage log, REPORTING_REQUIREMENTS, all of `engine/` and `independent/`, the same-bar and assertion parts of `tests/causality.py`, the main tools, the lists for S-10, S-14 and S-15, and transcripts of the second implementer and three fixture writers.

**Read only in extracts:** the R10.1 addendum, ARCH, and the perturbation tests.

**Not read:** fixture builders line by line, most fixture JSON, `independent/tests/`, PREIMPLEMENTATION_CHECKLIST. `reports/S1_REVIEW_PACKAGE.md` did not exist when I finished, so I have not reviewed it.

**Run:**

| Check | Result |
|---|---|
| Spec files against their sources | 48 files, 0 differ |
| State labels | 203 labels, 0 problems |
| Fixtures, each program | 4,338 outputs, 0 differ |
| Project's comparison tool, seeds I chose | 1,520 runs, 0 differ |
| My damaged data, ordinary | 2,700 runs, 0 differ |
| My damaged data, invalid second source | 2,700 runs, 4 differ (RV-02) |

All 471 project files have the same hash before and after. My first few runs briefly used more than six workers.

## Findings

### RV-01. The same-bar test lets a forbidden trade through. Important.
- **Where:** `tests/causality.py`, `exit_after_entry`; VAL §3 assertion 7.
- **Wrong:** in the fill bar, an exit typed `stop` passes if its price equals the stop. The test never asks whether the entry was inside the stop, or whether the bar reached it. VAL says the exception does not cover an exit after a fill at or beyond the stop, whose price comes from a later bar.
- **Confirmed by running:** I planted this fault in an engine copy: a fill beyond the stop exits at the stop in the same bar, a better price than the entry.
  - Whole causality suite at the planted-fault scale: 281,301 checks, 0 failed.
  - Full scale, same-bar part: 112,463 checks, 0 failed. Assertions part: 1,135,081 checks, 0 failed.
  - The fixtures do catch it: 54 outputs differ, in 13 fixtures.
- **Suggestion:** require `R_real > 0` and a bar range that reaches the level. Add this fault to `tests/mutants.py`, which has only a different variant.

Cases 7a to 7c themselves hold. I could not break one of their stated conditions and pass. DEC, VAL and IC-83 describe them alike, and all call them provisional.

### RV-02. The two programs disagree when a second-source bar is itself invalid. Important.
- **Where:** IC-07, IC-08, IC-09, IC-69. None says what happens in this case.
- **Confirmed by running**, three forms:
  - *B0-paper, 09:30 bar with no valid open; second source has a valid open but a close above its high.* The engine prices the session (`complete_recovered`). The second program leaves it unpriced (`incomplete`).
  - *Both 09:30 closes invalid, both opens valid (100 and 100.5).* The engine replaces the primary open and uses 100.5. The second program keeps 100.
  - *Code files, 15:59 missing, second-source close invalid.* The previous close is 56.24 in the engine and 51.19 in the second program. The B2-code-matlab net is −232.13 against −267.20.
- **Consequence:** "0 differ" holds only for data the project's generator can make. It never makes an invalid second-source bar.
- **Suggestion:** add a convention, a fixture and a generator option.

### RV-03. The engine ignores some values in the frozen file. Important.
- **Where:** `engine/`; the `fixed` block of each spec file.
- **Confirmed by running**, on a copy of the A1-exec file:
  - `target_R` changed from 10 to 3: engine target stays 121, second program gives 107.
  - `risk_fraction` changed from 0.01 to 0.001: engine stays at 125 shares, second program gives 12.
  - The engine still records the edited file's hash.
- **By reading:** the 14-day window, volatility divisors and notebook constants are also written into the engine code.
- **Consequence:** if S1 changes such a value, the engine keeps the old one under the new hash. Only a fixture or a comparison would show it.
- **Suggestion:** read the values, or refuse to run when the file and the code differ.

### RV-04. A halt at the close with a bar present is priced as an ordinary exit. Important.
- **Where:** SPEC §2.6; IC-91; DEC.
- **Confirmed by running:** halt from 15:59:30 with no resumption, and a 15:59 bar exists. Both programs exit at that bar's close, flagged only `scheduled_exit_approx`. The position could not have been closed at the close.
- IC-91 and DEC put only the twin case to the owner, where nothing printed in the last minute. The programs follow the text; the question is incomplete.
- **Suggestion:** ask both halves together.

### RV-05. Required report outputs are missing from the list of missing outputs. Important.
- **Where:** `reports/REPORTING_REQUIREMENTS.md`. Confirmed by reading and search.
- **Not listed:**
  - `E0` and `E1` published together (SPEC §2.2; VAL §10).
  - `M-1x` and `M-maint-ref` side by side (SPEC §3).
  - The count of exits that F-A5 or F-A7 prices away from the level (SPEC §1.1).
  - Suspect prints shown as a sensitivity (VAL §5).
  - Bars the second source lacks, logged at R2 (SPEC §4.8).
  - Mean `R_budget`, the unit of the paper's 0.13 and 0.18 (SPEC §1.4, §1.5).
- **Gate that looks wrong:** 2.19, the share of trades bound by the cap, is placed late. The paper's 60% and 10% figures (SPEC §1.4) are replication targets, so paper files need it at R3.
- **The new outputs:** I recomputed the return figures, account risk, participation, band/VWAP counts and flag counts from the sources, on six random sets in both programs. About 10,300 comparisons, 0 differ.

### RV-06. The adverse stop scenario can use the entry print. Minor in size, but the texts conflict.
- **Where:** SPEC §2.3 and §5.2; IC-83; DEC.
- **Wrong:** `SX-adv` takes the worse of the fill bar's low and the next open. If the fill bar opens at its low, that price is the entry print. SPEC §2.3 says the entry print is never the exit price.
- **Confirmed by running:** both programs return 98.5 for entry and adverse exit, `adv_net` 0.
- No causality check reads `adv_exit_ref` (by reading). The fixtures catch a planted fault there: 44 outputs differ.
- **Suggestion:** name it as an exception, or change the definition.

### RV-07. A resumption time is used before its notice arrives. Minor.
- **Where:** IC-17; VAL §3 assertion 6.
- **Confirmed by running:** feed delay 20 s, halt ends 09:35:19, decision 09:35:20. The order is sent although the notice would arrive at 09:35:39.
- IC-17 says no delay is added. The causality test shares that reading, so it cannot object. IC-17 is absent from the decision table in conventions section 19.
- **Suggestion:** put it to the owner under H-11 or H-14.

### RV-08. Two dividend records for one date are read differently. Minor.
- **Confirmed by running:** the engine keeps the last record, the second program adds them. With 0.50 and 2.00 on a raw close of 100, the previous close is 98 against 97.5. INTERFACE is silent.
- **Suggestion:** refuse duplicates, or define the sum.

### RV-09. The programs refuse different malformed inputs. Minor.
- **Confirmed by running:** the engine accepts "1/3" as a number; the second program refuses. A `cost` given as text crashes the engine. Empty `test_inputs` run in the engine and are refused by the second program.

### RV-10. Leftover and early text. Minor. By reading.
- IC-83 says both texts name the conflict. SPEC §2.6 names case 7a only; §2.5 does not mention 7b or 7c.
- `fixtures/SUPPLEMENT_LIST.md`, S-2, still names the cost scenario `fixture`, which IC-89 retired.
- `GATE_STATUS.md` and `README.md` point to files that did not exist when I finished: the S1 package, the run log, `compare_boundary.json` and this memo.
- `GATE_STATUS.md` already says a second review has read the corrections. That was written before this memo existed. `AUDIT_DISPOSITION.md` says no separate auditor has.

**Test-only values:** an ordinary run cannot reach them. Every route I tried was refused by both programs.

## AUD-01 to AUD-22

| | Verdict | Note |
|---|---|---|
| 01 | Partly | 7a to 7c narrow and disclosed; RV-01 and RV-06 remain |
| 02 | Confirmed | Input rebuilt; both programs withhold the class for F-B12 |
| 03 | Confirmed | S-1 |
| 04 | Confirmed | S-2 has four different costs |
| 05 | Confirmed | S-3 to S-8 and planted faults |
| 06 | Confirmed | I set the delay to zero; the check failed as it should |
| 07 | Partly | Emptied log, moved price, moved exit and early notice are all caught; RV-01 is not |
| 08 | Not judged | Reports are to be replaced |
| 09 | Confirmed | Fields present in ledger output I generated |
| 10 | Confirmed from extracts | Ledger checks run on the engine only, as stated |
| 11 | Partly | The audit's inputs are refused; see RV-09 |
| 12 | Partly | IC-17 missing from the table |
| 13 | Open | Correctly left to the owner |
| 14 | Confirmed | Checked in two spec files |
| 15 | Partly | Nine added, 28 listed as missing; the list is short (RV-05) |
| 16 | Confirmed | By reading |
| 17 | Confirmed | `check_states.py` |
| 18 | Confirmed | Third value in the schema |
| 19 | Confirmed | By reading |
| 20 | Confirmed | Rebuilt; log is empty |
| 21 | Confirmed as a convention | Joined and split halts still give different results, as IC-84 says |
| 22 | Partly | RV-10 |

## Blindness and separation

**Checked:** every command, file read and result in the four transcripts, with my own scripts and the author's; messages from the lead to the second implementer; line-by-line overlap of code.

**Shows:**
- The second implementer opened nothing in `engine/`, `fixtures/`, `tests/` or `reports/`. Its delivered code is byte-identical to the project copy.
- The fixture writers saw no engine code and no engine output. One saw engine file names in a listing, and said so.
- Eight module names, some function names and 14 short lines match between the programs. The core algorithms are written differently, and RV-02, RV-03, RV-08 and RV-09 show different behaviour. That speaks against copying.

**Weakens the claim:**
- Separation was by instruction. The full project folder was readable from the implementer's working directory.
- Only the first version was first-blind. It differed from the engine in 80 and 3 of 2,032 runs. The engine's author then wrote convention text after seeing mismatches (IC-46, IC-58, IC-60, IC-67, IC-76), and the implementer followed it. The triage log discloses this. Later agreement is agreement on text shaped by those differences.
- One message told the implementer a `gap_class` change was not the result of any program. Triage T-26 records the same point as a difference between the programs. The record cannot settle which came first.
- Fixture writers received some readings from the lead, for example which day is first traded in the code files. They received no expected outputs.

**Cannot show:** what the lead had in mind when writing the texts, anything outside the transcripts, or independent judgement. All authors are the same model.

## Shared conceptual risks

| Rule | Why matching outputs hide it | Owner told? |
|---|---|---|
| B2 sizes at min(cap, 2% / volatility). Under `M-1x`, whenever daily volatility is 2% or less, B2 **is** B1. Run: all 60 such trades had equal shares; none of 436 above 2% did | Both programs do it correctly. The B1/B2 comparison is then empty, not evidence that volatility sizing adds nothing | New |
| Strategy A risks 1%, limited by the cap. The paper's 4× cap already bound about 60% of QQQ trades; at 1× it binds at least as many | Results under `M-1x` mostly measure a full-size position, not the 1% rule. `R_budget` figures are then not comparable with the paper's | Parts are in SPEC §1.4 and §1.5; the consequence is new |
| Conventions IC-01 to IC-91 were written by the engine's author | Programs and fixtures all follow them. A misreading there cannot appear as a mismatch | Partly |
| Exit at the 15:59 close during a halt (RV-04) | Both follow the table. Direction unknown; it matters most on extreme days | Half |
| Stops fill at exactly the level, less a fixed number of cents | Fast markets and higher prices cost more. Flatters Strategy A | Partly, H-08 |
| Per-order minimum commission applies only if a broker schedule has one | Understates cost for small orders in every `-exec` result until a broker is named | Stated in SPEC §5.1; effect not stated |
| The target is live at the instant of the fill, though its price depends on the fill. An exit after a through-stop fill must wait | Slightly favourable, rare | New |
| Stop and target are not rounded to the $0.01 tick. Run: stop 99.9943, target 111.0977 in both | Such orders could not be placed. Small, direction unknown | New |
| Drawdown is taken from daily results only | Hides loss within the day and any margin call. Understates risk | Margin call told; drawdown new |
| Volatility uses raw closes across ex-dividend days | Slightly raises volatility and lowers B2 size | Rule stated; effect new |
| `E1` is the next bar's open, not a fill | Difference unbounded | Yes |
| Unpriced sessions are not random | Bias either way | Yes, H-13 |
| Code-file rules come from one reading of the listings | Both programs share that reading until R3 | Yes |

## My own position

I am the same kind of model as the author, in a separate context that had not seen this work. The author's session launched me and wrote my brief. So this is a separate check, not an independent verification. I can catch slips and gaps, as above. I am likely to share the author's blind spots on what the papers mean, how markets behave and what counts as reasonable.

The same limit applies to the second program and the fixtures: they are separate contexts of one author. Genuine independence needs a person, or a differently built system, reading the original papers and code. The S1 review is the first point where that can happen.
