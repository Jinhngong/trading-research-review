# Adversarial audit of the published repository at commit `fe6fd63`

**1 January 2027.** Read-only. Baseline `aa19644`, audited commit `fe6fd63d51cde4faa0657c87162a6d7fe8122793`. Everything tested here ran on synthetic bars. No figure is a research result.

**Who did this, and how far it is independent.** I am a Claude model, and a different one from the model that wrote the audited files. I work in the same session as that author and had its summary in front of me. Two further readers worked in separate contexts: one re-checked the 22 corrections at the baseline commit, and one measured the two figures of the ORB paper. Neither was told what the final verification report had concluded. All three of us are models of the same family as the author. **This is not an independent third-party audit**, and it should not be described as one.

**What I changed.** During the audit, nothing that existed: no file of the repository or of the local folder was edited, nothing was committed and nothing was pushed. Afterwards, on your word ("Apply group 1"), the first group of section E was applied to files that no hash covers. Section G lists it. Sections A to F are the audit as it was delivered and describe the files as they stood at `fe6fd63`.

**What the words mean.** *Inspected*: I read the committed file or the source. *Tested*: I ran a program today and give the command or script. *Inferred*: a conclusion that no source states and no test shows. *Reader A* and *reader B* mark results that rest on a blind reader and that I did not repeat.

**Sources fetched for this audit**, from the three addresses named in the request:

| Source | What I found |
|---|---|
| SEC notice, Federal Register of 22 July 2021 (86 FR 38776) | Read in full for the passages on March 2020 |
| ORB paper, current public PDF | SHA-256 `bb800b06…51fc8`, byte for byte the copy archived in the project on 26 December. It is the version dated 22 September 2025 |
| SPY paper, current public PDF | SHA-256 `865010df…86ebb`, byte for byte the archived copy |

So the question whether the archived papers match the published ones is settled: they are the same files.

---

## A. Overall verdict

**Accept with narrow corrections.**

- No trading rule in version 0.6.3 is shown to be wrong, and both programs still agree on every fixture (tested).
- The final verification report is honest about its own limits, and its halt timeline is correct.
- It is not accurate enough to stand as written. It withdraws one wrong number about Figure 3 and puts a second wrong number in its place. Its corrected order-count row is still wrong for one strategy. It states one thing about a real order that no evidence here establishes. Several of its test counts cannot be reproduced from the repository.
- One point is more than wording: the evidence that the ORB paper booked its stop exits at the stop price is stronger than the specification or the report says, and the choice that follows is not on your decision sheet (finding 2).

None of this blocks your nineteen F0 answers. Two points should reach you together with them (findings 2 and 7). I do not recommend another audit cycle.

---

## B. Findings that I verified

Severity: **Important** means it can mislead a decision or a result. **Moderate** means a wrong or unsupported statement with no effect on a rule. **Minor** is wording or consistency. "Blocks" names the latest stage by which it must be closed.

| # | Where (file:line at `fe6fd63`) | Severity | Evidence | Recommended action | Blocks |
|---|---|---|---|---|---|
| 1 | `09_final_verification_v0.6.3/FINAL_VERIFICATION_REPORT.md`:83, :206; `reports/TRIAGE_LOG.md`:132; the passage it corrects, `specs/rules/R-1.1_A_paper.md`:50 | Important | **The replacement estimate for Figure 3 is also wrong.** The figure is a raster of 2,127 × 975 pixels with 1.104 pixel columns for each trade (reader B, measured). On the row at −0.98R, 671 columns carry bar colour; that is the old "673". 544 columns are at least half covered. The report does not say how it reached "550 to 600"; the figure is close to such column counts (544 to 572 on the rows just above the floor) and above every count of bars. The bars that reach the floor number about **500**: 491 by reader B's bar-by-bar reconstruction, 502 to 504 by my own count of ink on the native image (tested, `supporting/ink_count_figure3.py`). Second, the paper sizes a position as the smaller of the risk budget and four times the account (p.5), and its footnote 3 on p.8 points at this very figure: a stop-out at reduced size ends above −1R. So the figure gives the number of full-size stop-outs only, and no count of all stop-outs can be read from it. Third, the new sentence that a one-cent overshoot would show "where the stop was close to the entry" holds only in a narrow band. Where the stop is closer than 0.25% of the price, the leverage cap binds and the bar is not at the floor at all. On a full-size day one cent is at most about 2.3 pixels in 2016 and 0.8 pixels in 2023 | At the first step of F1, replace the passage. Say: about 500 trades (no exact count is defensible, ±2% at best) end within 0.02R of −1R; they are full-size positions only; the floor is flat to about 0.002R; one trade, number 1,057, goes to −2R or beyond, where the axis cuts it off. Withdraw "550 to 600" in the triage log now | F1, first step |
| 2 | `specs/rules/R-1.1_A_paper.md`:50 ("not stated: SOURCE LIMITATION"); `FINAL_VERIFICATION_REPORT.md`:73, :91; `F0_DECISION_SHEET.md` (no row) | Important | **How the ORB paper priced a stop exit is better supported than "not stated".** Text (inspected): the paper says it assumed no slippage (p.6, p.14), and on p.16 it names "slippage (i.e., stops not properly executed)" as a risk outside its model. The specification lists "slippage none" and never connects it to this question. Figure 3 (reader B, and my own check of the floor rows): the floor is flat to 0.13 pixel, with no bar but one more than a pixel beyond −1R. A rule that fills at the open of a bar that opens beyond the stop, which is what the four Strategy A paper files do (F-A5, taken from the notebooks), would leave a ragged floor in 2016 to 2019. Figure 6 (reader B): the floor is not flat, and the excess shrinks from about 0.05R to 0.006R along the axis, which fits commission on split-adjusted prices and not gaps. Against a pure cap stand two unexplained losses, at least 2R in Figure 3 and 1.48R in Figure 6. **My reading (inferred):** for ordinary stop-outs the paper's backtest very probably booked the stop price. The files called "paper" therefore follow the notebooks on a point where the paper probably did otherwise. That is labelled in the text, so it is not a silent choice. But it is frozen at the first step of F1, it is not one of the nineteen questions, and the report raises it only in a paragraph | Put it to the user beside the F0 answers, as its own question: keep F-A5, fill at the stop level, or run both as separately counted trials. **USER DECISION. I do not choose.** Correct the passage with finding 1 | F1, first step. Ask with F0 |
| 3 | `FINAL_VERIFICATION_REPORT.md`:180; `F0_DECISION_SHEET.md`:31 ("is sent before the halt") | Moderate | **"On 12 March a real order would have been filled before the halt" is not established.** It needs three things. The declared delays must be those of the test (order live at 09:35:03); with the same feed, processing and sending delays and a wait of 41 seconds or more, the order becomes live at or after 09:35:44, and the delays are fixed nowhere (T-72). QQQ and TQQQ must have been trading in those 41 seconds, which the official record does not say. And the order must have been marketable. The specification itself forbids the inference: `specs/rules/R-2.5_missing_fill_reference.md`:45 says the engine may not infer "whether it executed before the halt, was held, or was cancelled" | Reword both places: with the tested delays the modelled order is live 41 seconds before the halt began, and bars cannot show whether or at what price a real order executed | Nothing. Next batch of unhashed files |
| 4 | `FINAL_VERIFICATION_REPORT.md`:65, :220; `reports/TRIAGE_LOG.md`:133; `supporting/march_2020_halts.py`:47–62 | Moderate | **Test counts without a trace.** "758 runs, 0 differ", "774 trades = 1,304 + 236 + 8" and "48 tries, all refused" appear in no script, command, seed or output in the repository (searched). The halt script compares, for two sessions, the class of the return (none, zero, priced) and the flags. It does not compare the figures. "124 runs, no difference" is true in that sense only. What I could reproduce: see section B2 | Publish the commands and outputs, or withdraw the three counts. Say what the halt script compares | Nothing |
| 5 | `reports/REPORTING_REQUIREMENTS.md`:48; `reports/TRIAGE_LOG.md`:133 ("Corrected") | Moderate | **The corrected order count is still wrong for Strategy A.** The row now counts, for an `-exec` file, the filled orders plus one for each scheduled exit. In Strategy A a resting stop and a target also write no order row: `leave` records the exit on the trade only (`engine/strategy_a.py`:122–125, called at :185 and :190). Tested on every Strategy A fixture input (`supporting/order_count.py`): 270 trades, 298 filled orders, 116 scheduled exits, 26 stops, 50 targets. The row's formula gives 414; two for each trade with an exit is 440. For Strategy B the identity holds only when the trades without an exit are added (582 + 403 + 67 = 2 × 526). The triage log's own example adds them ("8 trades without an exit"), and the row does not | Define the count from the trade rows: one for the entry and one for the exit, whatever ended the trade; say what a trade without an exit counts as; say which strategy the row covers | The R3 report. Not F0, F1 or the run |
| 6 | `06_final_reconciliation/supporting/FINAL_STRATEGY_SPEC_REGISTER.md`:830; `FINAL_VERIFICATION_REPORT.md`:43 ("Confirmed in the specification") | Moderate | **Correction 2 rests on arithmetic that the report did not check.** The passage divides the 5,494 trades of the first variant by 2,620 traded days. That day count comes from Tables 5 and 6, which describe the final variant. The paper's own Table 4 (p.16) prints trades per day, 1.3 and 1.8, which are trades over all days of the sample. The specification's passage never cites it. The report's row 2 lists Table 4 among its sources and still calls the passage confirmed. Table 4 also gives a hit ratio and a largest loss for each trade, which are round-trip ideas, and the passage does not deal with them. (Found by reader A; I read Table 4 myself.) **My reading (inferred):** "orders" still fits better. Half of 5,494 is about one round trip a traded day, and the hit ratio for each trade, 53%, is close to the daily one, 54%. But "almost certainly", and "never" compared with round trips in the reporting row, claim more than the source carries | At the first step of F1: cite Table 4, say that the day count is borrowed and why that may be allowed, and report both comparisons | R3 report. Text at F1, first step |
| 7 | `GATE_STATUS.md`:15 against `S0_RECORD_2026-12-28.md`:70; `F0_DECISION_SHEET.md`:32 | Moderate | **The gate table now lets the data audit come before your answers about gaps.** The new row says that R0, R1 and R2 do not wait for F1. The protocol supports that for the letter of the gates: only R3 "Requires F1" (`FINAL_VALIDATION_PROTOCOL.md`:95). The record you reviewed for S0 said that R0 to R11 were blocked by F1. More important is what no file says: the answers that decide what a missing minute does (questions 2, 3, 10, 11 and 12, `R2-GAP`, the closing time of T-70, the halt bar of T-73, the threshold for a bad print) should be on record before anybody sees which minutes are missing. The sheet now explains that these answers decide whether a headline survives. The report's own route does put R2 after F0, but nothing binds it | One sentence in the gate table and on the sheet: the download and R2 do not start before F0 and those four smaller points are on record. Whether you want that order is yours to say: **USER DECISION** | R2 |
| 8 | `specs/rules/R-2.5_missing_fill_reference.md`:14 against `specs/rules/R-2.6_missing_bar_in_session.md`:13 | Moderate | **Two passages disagree on the minutes that matter most.** To class a missing minute as "verified, nothing traded", the first asks for "No halt record for the minute". The second says that the part of a minute which a halt does not cover "needs `G-notrade` evidence". Read word for word, a missing bar in a partly halted minute can never be verified, and the day has no return. The minute 09:30 of 16 March 2020 is the sharpest case. Trading lasted one second, and the SEC notice says that the vast majority of S&P 500 stocks had not completed their opening auction. If that bar is absent for a fund and cannot be verified, every file of both strategies has no return that day, and with questions 2 and 3 as built no headline for the first window (tested on synthetic bars: the report's script, and `supporting/b_halts.py`). The report says the matter "is settled at R2" and does not see that the rule for settling it is unclear | Add one sentence on what evidence shows that nothing traded in the open part of a partly halted minute. If that is a choice and not a clarification, it is yours | R2 |
| 9 | `F0_DECISION_SHEET.md`:102; `reports/REPORTING_REQUIREMENTS.md`:91; `FINAL_VERIFICATION_REPORT.md`:341–342 | Minor | The proposal for a vendor bar inside a halt sets the bar aside "at R2", while the deadline is given as "before the first run". A rule applied at R2 has to exist before R2. The same holds for the threshold of ten bar ranges, which the report rightly says was chosen without seeing a price; that stays true only if it is recorded before the download | Move both deadlines to "before the download" | R2 |
| 10 | `FINAL_VERIFICATION_REPORT.md`:127–130, :340; `supporting/unscheduled_close.py` | Moderate | **The recommended answer to T-70 comes without its price.** Reading 1 gives no return for a day that ends early with a position open. With questions 2 and 3 as built, that one day leaves the whole window without a headline. The recommendation does not say so, although the report criticises the same omission elsewhere. Reading 1 also needs an official record that classes the lost minutes as a halt; without one they are data holes, with the same result. The script tries one Strategy A paper file and one `E1` file, each with a position open, and no Strategy B file | State the consequence in the question. No such day is known in the first window; that remains unverified here too | Before the calendar is built for R2 |
| 11 | `FINAL_STRATEGY_SPEC_REGISTER.md`:1236; `reports/TRIAGE_LOG.md`:128 | Minor | T-71 names one sentence of item 25 as too strong. Two more need the same condition: "9 and 16 March … record a zero", and "The six Strategy B files … keep a result on all four days". The published script never runs Strategy B on 9 or 12 March, although the sheet makes claims about 9 March. I ran it (tested, 60 runs in each program, `supporting/b_halts.py`): the sheet's claims hold on that synthetic day | Widen T-71 to the whole of item 25 | F1, first step |
| 12 | `reports/TRIAGE_LOG.md`:119–120 against :126–127; `FINAL_VERIFICATION_REPORT.md`:234 | Minor | T-69 and T-70 stand twice in the log, once "**Open**" and once "**Deferred**". The report calls them "disposed of". They are deferred, and neither is closed | One status for each: deferred, with the stage | Nothing |
| 13 | `FINAL_VERIFICATION_REPORT.md`:15, :22; `README.md`:86 | Minor | Stale after publication: "`main` is at commit `aa19644`" and "on this computer only". The README explains the first. The folder list names one script, and there are two | A dated note under the report's title. Do not rewrite the report | Nothing |
| 14 | `FINAL_VERIFICATION_REPORT.md`:3 | Minor | The line under the title, "For" and a first name, is the first place in the published text that names the owner. The baseline has no such word. The account name already contains it, so nothing new is exposed. I found no e-mail address, no local path, no key or token and no other private detail in the ten files (searched), and both commits carry the no-reply address | Your call. If you want it gone, it needs a new commit; the old one stays in the history | Nothing |
| 15 | `FINAL_VERIFICATION_REPORT.md`:138; `F0_DECISION_SHEET.md`:29 | Minor | The official times are the moments at which the index crossed the 7% threshold. Only for 18 March does the notice also show a venue's own effective time, and it is the same second. For a single fund the second at which trading stopped is not in the record. The citation "pp.6–8" is to the SEC's PDF and cannot be checked against the Federal Register text, where the passage is at 86 FR 38777–38778 | Say "triggered at". Cite the Federal Register page beside the PDF page | F1, first step |
| 16 | `FINAL_DATA_AND_LICENCE_DECISION.md`:164–173; `FINAL_VERIFICATION_REPORT.md`:353–354 | Minor | The two questions proposed for the Alpaca letter are right and not enough. That letter also lacks what the letter to the archive vendors asks: whether a stamp is the start of the minute in Eastern time, and which trades form a bar. Whether late or out-of-sequence prints are included decides whether a bar can appear inside a halt | Add one question on stamps and one on trade conditions, before you send it | R0, in practice |
| 17 | `GATE_STATUS.md`:12, :24 | Minor | S5's condition reads "all assertions hold". Not all were tested, and the table says which. Your confirmation was given on a record that named them (`S2_TO_S5_RECORD_2026-12-31.md`:43). So the records do not claim more than they list. The single word "Passed" is stronger than the condition taken alone, as the report admits | None from me. The record is yours, and F1 runs S3 to S5 again | Nothing |

### B2. What I reproduced today

| Check | Result |
|---|---|
| `python3 tools/build_specs.py --check` | 48 files, 0 differ |
| `python3 tools/check_states.py` | 0 problems |
| `python3 tests/validators.py` | 3,442 cases, 0 without agreement; 70 lists of entry levels refused by all |
| `python3 tools/run_fixtures.py`, both programs | 138 fixture files pass in each, and A-Q1 has no output, as recorded |
| `march_2020_halts.py`, from a clean copy of `fe6fd63` | Output identical to the committed file; 124 runs counted by hand from the script |
| `unscheduled_close.py`, the same way | Output identical |
| 1,795 sessions; 740 after 12 March 2020; 41% | Recomputed from the calendar: correct |

**Not run by me:** the causality tests, the planted faults, the frozen-value tests, the second program's own tests and the three large comparisons.

### B3. The 22 corrections

My count differs from the report's. **Nineteen hold, one of them with wording gaps. Three hold only in part: 2, 3 and 4.** The report counts 3 as holding and says in the same row that one of its effects is stated too strongly.

"Mine" means I opened the source or ran the test myself. "A" means the row rests on reader A.

| # | Original finding | Where in 0.6.3 | Verdict | Resolved or deferred | Touches | Checked by |
|---|---|---|---|---|---|---|
| 1 | The SPY paper was called silent on a price above the band and below VWAP | SPEC §4.2, §4.4, §4.7; DEC H-06 | Holds | Rule deferred to H-06 | Rule statement; F0 | Mine (section 6 below) |
| 2 | The paper's trades compared with round trips | SPEC l.830; reporting row 2.7; three B paper files | **Partly** (findings 5 and 6) | Counts not built | Reporting; R3 | Mine and A |
| 3 | Halt times not verified | SPEC l.1236; VAL §8.5; DEC H-13 | **Partly.** Times right. Effects too firm (findings 3, 8, 11). Filing date wrong | Re-check deferred to R2 | R2, R4; H-13, H-17 | Mine and A |
| 4 | "Capped at −1R" stood against the code alone | SPEC §1.1; R-1.1 l.50 | **Partly, one count wrong** (findings 1 and 2) | Size of the effect deferred to R3 | Statement of evidence; a rule choice that is yours | Mine, A and B |
| 5 | The p.31 table not named as a comparison | SPEC l.836 | Holds. Not the only one: p.42 extends it | Resolved | Documentation | Mine |
| 6 | Free second source and the first window | DATA §2, §3.2; DEC | Holds | Resolved | Decisions; R2 | A. The vendor's page was not read |
| 7 | 0.13 called gross | VAL §8.3 | Holds | Resolved | Reporting | Mine (p.8) |
| 8 | Risk-free rate in the 2025 notebook | SPEC §1.3; VAL §8.1 | Holds | Resolved | Reporting | A |
| 9 | Two outdated counts | Evidence register | Holds | Resolved | Documentation | A |
| 10 | Unadjusted prices not labelled as our choice | SPEC §0, §1.1, §1.2, §4.4 | Holds. Figure 6 gives it more support than the text says (reader B) | Cause of a difference deferred to R3 | Labels | A and B |
| 11 | Fill at the bar's close not in the paper | SPEC §4.4 | Holds | Resolved | Label | A |
| 12 | One label for facts and choices | All 19 files | Holds | Resolved | Specification files | A |
| 13 | Half-hour stop stated as a rule | SPEC §4.1 | Holds | Resolved | Label | A; Figure 5(b) is consistent with it |
| 14 | Two opposite short-sale rules | SPEC §2.3, §4.6; DEC `SSR` | Holds | Question deferred | `-exec` rule; F1, second step | A. The exchange rule was not read |
| 15 | Lower commission tier | `B2-paper` | Holds | Not modelled | Documentation | A |
| 16 | Notebook results and second mode | SPEC §1.3, §1.4 | Holds. "(cell 16)" can be counted from 0 or 1 | Resolved | Documentation | A |
| 17 | Sample dates; "traded every session" | SPEC §1.1 | Holds. Reader B adds: the figures have 1,795 slots and 21 to 24 of them show no bar, so the paper's "1,795 trades" looks like a count of days | Resolved | Documentation | Mine and B |
| 18 | `R_budget` under another cap | SPEC §1.5 | Holds | Resolved | Reporting | A |
| 19 | H-11 and H-12 asked too late for three files | VAL §1; DEC; checklist | Holds, with gaps: the four A paper files carry the same two labels and are not named; VAL and DEC word one condition differently | Resolved | F0 | A; I read VAL §1 |
| 20 | Two files disagreed on what holds up F1 | VAL §1; reporting list §5 | Holds. It relaxes an earlier block, by the author's text. You should know that F1 now waits for no report | Resolved | F1, R3, R4 | Mine |
| 21 | R2's list incomplete | VAL §1, row R2; DEC | Holds | Question `R2-GAP` deferred | R2 | Mine |
| 22 | The engine accepted an entry level that nobody built | `engine/config.py`; tests | Holds, by test | Resolved | Evidence of S3 to S5 | Mine (validators) and A |

---

## 3. The halts of March 2020, from the official record

**What the record proves (inspected, 86 FR 38777–38778).**

| Day | Threshold crossed | Reopening auctions began |
|---|---|---|
| 9 March | 09:34:13 | 09:49:13 |
| 12 March | 09:35:44 | 09:50:44 |
| 16 March | 09:30:01 | 09:45:01 |
| 18 March | 12:56:17 | 13:11:17 |

All eight times in the repository match. Each halt lasted 15 minutes. The exchange filed on 2 July 2021; 16 July is the date of the notice, so T-77 is right and SPEC l.1236 is wrong on that date.

**What the record does not prove.** When QQQ, TQQQ or SPY stopped or first traded again. Whether any of them traded in the first second of 16 March. Whether any print carries a stamp inside a halt. The report says the first of these clearly, and it does not infer a first trade. On that point it is careful.

**The `E1` sequence on 12 March, rebuilt from the specification (inspected `R-2.1`, `R-2.5`, IC-17; tested).**

| Step | Time with the tested delays (feed 1 s, wait 0, processing 1 s, sending 1 s) |
|---|---|
| Decision bar 09:34 ends | 09:35:00 |
| Bar reaches the strategy | 09:35:01 |
| Decision | 09:35:01 |
| Notice of the halt arrives (start plus feed delay) | 09:35:45, so not known at the decision |
| Order sent; order live | 09:35:02; 09:35:03 |
| Minute that prices the order | 09:36, covered whole by the halt |
| Recorded | No return, flag `execution_unobservable` |

These are six different things: sent, live, executed in the market, a bar existing, the model's stand-in price, and a recorded return. The report keeps them apart in its table. It merges them in one sentence (finding 3).

**The 44 seconds.** The halt counts as known when start plus feed delay is at or before the decision, which is 09:35:00 plus feed delay plus wait. The feed delay cancels. Known means wait ≥ 44 seconds, equality included, because the rule says "at or before". Both programs give no return at 43.999 and a zero at 44 (tested). The arithmetic is right. Two limits: the record has whole seconds and gives the moment the index crossed the threshold, so the boundary is exact in the model and not in the market; and a wait of 44 seconds is allowed only if the other three delays together stay under 16 seconds.

**Other days and files (tested on synthetic bars, the report's script and mine).**

| Statement in the report | Result |
|---|---|
| `E2` always knows the halt of 12 March | Right. Its decision is at 09:36:00 or later at every allowed delay |
| 9 and 16 March are zeros as built, if the partly halted bars exist | Right |
| With "never a zero": 16 March unprices every Strategy A file, 9 March the paper files and `E2` | Right |
| 18 March: an open position is carried and priced if 12:56 and 13:11 exist | Right for 13:11 (run). The case "12:56 missing" is not in the published script. Mine shows no return for all five Strategy B files |
| Strategy B on 9 and 12 March | Not in the published script. Mine: a result if the partly halted bars exist; without 09:34, 09:35, 09:49 or 09:50, no return, except `B0-paper` |

**A pointer for R2 and R3 (inferred).** If one slot on the axis of Figure 3 is one session, the paper's largest QQQ loss, at slot 1,057, falls on 16 March 2020, the day with one second of trading before the halt. Figure 6 shows a gain of about 6.9R in the same slot (reader B). The authors' data evidently had bars that produced a trade on that day. Ours will have to be examined there first.

---

## 4. The two scripts

- Both reproduce their committed output from a clean copy. The run count of 124 is right.
- The inputs represent what they claim: official start and end times with seconds, whole minutes removed and classed as a halt, the partly halted minutes present or removed one at a time.
- The comparison between the programs is coarse, as finding 4 says.
- One case is weak evidence: `B2-exec.code` "has a result" on 16 March because the synthetic day has no trade in that file. "Has a result" covers a zero and a priced trade alike.
- Nothing in either output contradicts the report's tables.
- The report does not present the synthetic runs as market evidence. Its section 4 says so in plain words. The one lapse is the sentence of finding 3.

---

## 5. The ORB paper's figures

Findings 1 and 2 give the result. The answers to the single questions:

| Question | Answer |
|---|---|
| Is 673 a count of trades? | No. It is a count of pixel columns with bar colour near −0.98R (671 by my count) |
| Is 550 to 600 defensible? | No. It matches the columns that are at least half covered. About 500 bars reach the floor: 491 (reader B), 502 to 504 (mine) |
| Does the chart support a precise number? | No. About ±2% at best, and only for full-size stop-outs |
| Is the pixel-to-R conversion right? | Yes. 59.5 pixels for 1R, so one pixel is 0.0168R |
| Could a small overshoot be seen? | In Figure 3, one cent is at most 2.3 pixels in 2016 and under one pixel by 2023, on full-size days only. Two cents on every stop-out would leave a ragged floor, and the floor is smooth. One cent on days with a wide stop cannot be excluded |
| Are the two outliers the only losses beyond −1R? | In Figure 3, yes: one bar, cut off at −2R. In Figure 6, no: about 500 bars lie 0.01R to 0.12R beyond, nearly all among the first 500 trades, in a pattern that fits commission |
| Is the specification's statement on loss limits supported? | Its conclusion "unresolved" is too cautious in one direction (finding 2). Its sentence that one such day rules out an exit at the level on every trade is sound |

---

## 6. The SPY paper and T-77

| Point | Result |
|---|---|
| Figure 5(b) | **Supports correction 1, within its limit.** On the one day shown, the position is sold at 13:00 below VWAP. At 13:30 the price is above the upper band and below VWAP, and no buy is marked; the day's return is printed as 0%. The text beside it describes VWAP as part of the stop only. The figure is consistent with a VWAP condition on entry and with the third reading on the sheet. It shows one day and proves neither |
| Filed 2 July, notice 16 July | Confirmed |
| Published comparisons from 2016 on | Confirmed. The monthly table on p.31 is repeated and extended on p.42, through September 2025, and p.32 gives the ten worst quarters |
| Do the papers address the four halts? | No. Neither paper contains the word halt or circuit (searched). The SPY paper does print a return for March 2020, so its backtest traded through them |
| Previous close and dividends | A project choice. The SPY paper does not mention dividends or price adjustment (searched) |

---

## 7. T-69 to T-77

| Item | Real? | Status in the log | My reading | Must be closed by |
|---|---|---|---|---|
| T-69 | Yes | Open and Deferred, both | **Deferred.** Safe: no output shows the withheld figure. F-B12 means work with either answer | F1, first step |
| T-70 | Yes | Open and Deferred, both | **Deferred, and a user decision.** Safe until the calendar is built, with finding 10 | Before the R2 calendar |
| T-71 | Yes | Sheet corrected | **Partly closed.** The sheet is right. SPEC and DEC are unchanged, and two more sentences belong to it (finding 11) | F1, first step |
| T-72 | Yes | Open | **Open.** The specification already admits that a declared delay can change whether an order is sent (`R-2.5`:26). What is new is that nobody fixes it. Before the second step of F1 is late enough, because the first window's `-exec` results come only at R4. It must be fixed before any `-exec` result is seen | F1, second step |
| T-73 | Yes, by test | Open | **Open, and the deadline is too late** (finding 9). The programs already refuse a second-source bar inside a halt and accept a primary one | Before the download |
| T-74 | Yes | Left | **Open, harmless** | Next change of folder 06 |
| T-75 | Yes | Open | **Open, and its own correction is wrong** (findings 1 and 2) | F1, first step; the question with F0 |
| T-76 | Yes | "Corrected" | **Not closed** (finding 5) | R3 report |
| T-77 | Yes, each point checked in section 6 | Open | **Open.** Add finding 6 to it | F1, first step |

---

## 8. The route to the first historical simulation

| Question | Answer |
|---|---|
| Are the nineteen questions shown correctly? | Yes. The built setting and the recommendation in each row match the decisions file. Five IC points are shown with no recommendation, as that file has them |
| Is any answer assumed or preselected? | No. The answer form is empty, and lines 4, 5 and 6 demand a yes or a no |
| T-69 and T-70 safe to defer? | Yes, as in section 7 |
| Does R3 need F0, the first step of F1 and R2? | Yes (`FINAL_VALIDATION_PROTOCOL.md`:95, and the F1 row). It also needs R0 and R1 through R2 |
| Do R0, R1 and R2 have their own prerequisites? | R0: your answers H-01 and H-10 and the vendor's written reply. R1: H-09 and the runner of S6. R2: both, your separate approval of the download, `R2-GAP`, and in my view F0 first (finding 7) |
| Do reports hold up F1 or R3 wrongly? | No. F1 waits for none. R3 waits for six outputs and three definitions, and the reporting list and the protocol agree on them |
| Are the S0 to S5 records too strong? | No, with the remark of finding 17 |

**The shortest valid route.** It is the report's route, with two additions.

1. You give the nineteen answers, and beside them the stop-fill question of finding 2, `R2-GAP`, T-70, the halt bar and the bad-print threshold.
2. At the same time you answer H-01 to H-03, H-09 and H-10 and send the vendor letter, with the added questions. The runner for the separate account is built.
3. The thirteen files are frozen with your answers and the corrections of section E, and S3 to S5 are run again.
4. The vendor's written answer is recorded. The access checks pass. You approve the download.
5. The data audit. The eight partly halted minutes come first.
6. The first run.

Step 2 does not wait for step 1. Step 5 should wait for step 1. No essential control is skipped.

---

## 9. Security, privacy and publication

Finding 14 is the whole result. No file added by `fe6fd63` implies an independent third-party audit: the report's second paragraph, the gate table and the README each say that the reviewers are the same kind of model as the author.

---

## C. What I could not verify

- Whether QQQ, TQQQ or SPY traded in any partly halted minute, when each first traded after a halt, and whether a vendor has a bar inside a halt. No market data was used.
- The exact second at which trading in a single fund stopped on 9, 12 and 16 March.
- The page numbers "pp.6–8" of the SEC's PDF.
- The report's 758 comparison runs, its order-count example and its 48 refused tries (finding 4).
- The causality tests, planted faults, frozen-value tests and large comparisons of 31 December, which I did not run.
- Whether any session of the first window ended early without notice.
- The calendar dates of the outliers in Figures 3 and 6. The axis counts trades or slots, not dates.
- What caused the two outliers, and the true size of the one in Figure 3.
- Whether the excess in Figure 6 is commission, and which TQQQ prices the paper used.
- The vendor's two-year free window, the exchange's short-sale rule, and the estimates "1% to 2%" and "about a fifth" in correction 15 (reader A could not check them either).
- Anything about real fills.

---

## D. Contradictions

| Between | What |
|---|---|
| Report :180 and `R-2.5`:45 | The report asserts an execution that the specification says may not be inferred |
| Triage log :132 and the figure | "550 to 600 days" against about 500 bars |
| Triage log :133 ("Corrected") and the engine | The corrected row fails for Strategy A |
| Reporting list :48 and triage log :133 | The row's formula has two terms. The log's example needs a third, the trades without an exit |
| Triage log :119–120 and :126–127 | Open against Deferred, for the same two items |
| Gate table :15 and S0 record :70 | What R0 to R2 wait for |
| `R-2.5`:14 and `R-2.6`:13 | What evidence a partly halted minute needs |
| Sheet :102 and the report's own proposal :341 | "Before the first run" against "set aside at R2" |
| Report row 2 and SPEC l.830 with Table 4 | "Confirmed in the specification" against unchecked arithmetic |
| Sheet :31 ("whoever sells the bars") and the same bullet | It then names a vendor's bar as one of three things that change the result |

---

## E. One consolidated correction list for the author

**Group 1. Unhashed files, one batch, now.** Your confirmations of S1 to S5 are not touched by any of it.

1. Triage log: withdraw "550 to 600"; write about 500 full-size stop-outs, with the leverage cap (finding 1). Mark T-76 as not closed. Give T-69 and T-70 one status each. Widen T-71. Add finding 6 to T-77 and finding 8 as a new item.
2. Decision sheet: reword the 12 March bullet (finding 3). Add the stop-fill question as a question beside the nineteen (finding 2). Add the order of R2 and F0 (finding 7). Move the two deadlines (finding 9). Add the consequence to T-70 (finding 10).
3. Gate table: the sentence on R2 and F0, if you agree to it.
4. Reporting list, row 2.7: the count from the trade rows (finding 5).
5. A dated note under the title of the final verification report, listing what this audit found in it. Publish the commands behind its three counts or withdraw them (finding 4).
6. The vendor letter: the added questions (finding 16). It is in a hashed file of folder 06, so keep the wording beside the sheet until the freeze.

**Group 2. At the first step of F1, with everything the report's section 6 already lists.**

7. SPEC §1.1: the figures, the paper's three statements on slippage, and the outcome of your answer to finding 2.
8. SPEC §4.7: Table 4 and the borrowed day count (finding 6).
9. SPEC §6 item 25 whole, with "triggered at" and the Federal Register page (findings 11 and 15).
10. SPEC §2.5 against §2.6: the evidence for a partly halted minute (finding 8).
11. The labels of H-11 and H-12 in the four Strategy A paper files, and the two wordings of one condition (correction 19).

No further round is needed for these. Each can be checked by reading the changed passage.

---

## F. What can proceed, and what must wait

**Can proceed now**

- Your nineteen F0 answers. No finding here changes a question or makes an answer unsafe.
- The questions of group 1, which are best answered in the same message.
- H-01 to H-03, H-09 and H-10, the vendor letter (only you send it), and the runner on synthetic data.

**Must wait**

| What | Waits for |
|---|---|
| The freeze of the thirteen files | F0, the stop-fill answer, and group 2 |
| The download and the data audit | The vendor's written answer, the access checks, your separate approval, and in my view F0 with the four smaller points |
| The first run | All of the above, and the six outputs |
| Any `-exec` result | The four declared delays, and the second step of F1 |

**Still barred, and not touched by this audit:** real data, vendor contact by anyone but you, keys, purchases, brokers and orders. No H-numbered decision, F-B12 or IC-83 is approved here, and none of your S0 to S5 confirmations is changed.

---

## G. Afterwards: group 1 applied, 1 January 2027

Applied on your word, "Apply group 1". No program, fixture, specification file or file of folder 06 was touched, and the checks at the end of this section show it. Nothing was committed or pushed.

| File | What changed |
|---|---|
| `07_synthetic_prototype/reports/TRIAGE_LOG.md` | A new table for this audit. T-70, T-71, T-75, T-76 and T-77 get a later row that replaces their status. T-78 to T-84 are new. The four older rows they correct each carry a pointer. "550 to 600" is withdrawn |
| `07_synthetic_prototype/F0_DECISION_SHEET.md` | The 12 March bullet (finding 3). "Triggered at" for the halt times. A new section with two questions beside the nineteen: the stop fill of the Strategy A paper files (finding 2) and whether R2 waits for F0 (finding 7). The deadline for the suspect print moved to "before the download" (finding 9). The cost of the first reading of T-70 (finding 10). Two more questions for the Alpaca letter (finding 16) |
| `07_synthetic_prototype/GATE_STATUS.md` | The row R0 to R11 names the R2 order as a proposal that is not in force. A paragraph on this audit. No status changed |
| `07_synthetic_prototype/reports/REPORTING_REQUIREMENTS.md` | Row 2.7: the order count of an `-exec` file is taken from the rows of `trades` (finding 5). Row 3.7: the definition is due before the download |
| `09_final_verification_v0.6.3/FINAL_VERIFICATION_REPORT.md` | A dated note at its head with six points. Not one line below the note changed |
| `README.md` | Folder 10 in the layout; two scripts named for folder 09 |

**Two things I did not decide.** Both questions on the sheet are asked with no answer assumed. The R2 order is not written as a rule: the gate table calls it a proposal that is not in force.

**Finding 4 is closed by trace, not by withdrawal.** The three scripts of the morning were still in the working folder. They are now in `supporting/traces_of_the_final_check/`, with a relative folder path as the only change, and were run again:

| Count in the report | Command or script | Result today |
|---|---|---|
| 758 runs, 0 differ | `python3 tools/compare_impl.py --sets ordinary --seeds 9000:9003` and `--sets rare --seeds 9200:9204` | 378 + 380 runs, 0 differ |
| 774 trades = 1,304 + 236 + 8 | `order_counts_strategy_b.py`, `order_counts_trades_without_exit.py` | The same figures, in both programs. Strategy B files only, which is why the example hid the fault of finding 5 |
| 48 tries, all refused | `entry_level_nobody_built.py` | 48 tries, all stopped; the 19 unmodified files run |

**Still open from section E.** Group 2, all of it, at the first step of F1. From group 1, item 6 only in part: the added letter questions are kept on the sheet, because the letter itself is in a hashed file.

**Checks after the edits (run today).**

| Check | Result |
|---|---|
| SHA-256 of `specs/MANIFEST.json` | `8417d5ef…7f369`, the hash your S1 to S5 confirmations cover. Unchanged |
| `python3 tools/build_specs.py --check` | 48 files, 0 differ |
| `python3 tools/check_states.py` | 0 problems |
| `python3 tests/validators.py` | 3,442 cases, 0 without agreement |
| `python3 tools/run_fixtures.py`, both programs | 5,919 expected outputs each, 0 differ; A-Q1 has no output, as recorded |
| Every file of the local folder against a fresh copy of `fe6fd63` | Six files differ, the six of the table above, and this folder is new. The one file that is redacted in the published copy differs as before |

**Not run:** the causality tests, the planted faults, the frozen-value tests and the three large comparisons. No file they read was changed.
