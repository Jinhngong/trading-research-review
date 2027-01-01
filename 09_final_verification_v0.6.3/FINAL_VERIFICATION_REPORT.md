# Final verification of R10.1.3 / specification version 0.6.3

> **Note added on the evening of 1 January 2027. Nothing below this note was changed.** This report was audited after it was published (`10_adversarial_audit_fe6fd63/ADVERSARIAL_AUDIT_REPORT.md`). Its timeline of the halts, its route and its limits held. Six things in it are corrected elsewhere:
>
> 1. **Section 5, point 2, and section 2.2: "550 to 600 days".** Wrong, like the 673 it replaced. About 500 bars of Figure 3 end at −1R, and they are full-size positions only, so the number of all stop-outs cannot be read from the figure. The paper's three statements that it assumed no slippage are not used in section 2.2. They make a fill at the stop level the likelier rule of the paper's own backtest. Triage log T-75 and T-79; the second is a question for the owner of the project.
> 2. **Section 4.3: "a real order would have been filled before the halt".** Not established. With the delays that were tested the modelled order is live 41 seconds before the halt. Whether a real order executed is not in the record, and SPEC §2.5 forbids the inference. T-81.
> 3. **Row 2 of the table in section 2: the order count "corrected today".** It was right for Strategy B only. Row 2.7 of the reporting list is corrected again. The 774 trades of the example are Strategy B. T-76.
> 4. **"758 runs", "774 trades", "48 tries".** No script was published with them. The scripts and outputs are now in `10_adversarial_audit_fe6fd63/supporting/traces_of_the_final_check/`, and all three counts hold. "124 runs, no difference" in section 4 compares the class of the return and the flags, and not the figures. T-82.
> 5. **Section 3 on T-70, and section 8, points 2 to 4.** The first reading of T-70 was recommended without its cost: a day that ends early with a position open then has no return. The rules for a bar inside a halt and for a bad print are needed before the download, and not only before the first run. T-70, T-83.
> 6. **Stale after publication:** "`main` is at commit `aa19644`" and "on this computer only" in section 1, and "disposed of" for T-69 and T-70 in section 6, which are deferred. This report and its corrections were published as commit `fe6fd63`.
>
> Rows 2, 3 and 4 of the table in section 2 hold in part only: nineteen of the 22 corrections hold, and three hold in part.

**1 January 2027.** For Jin. Everything here rests on synthetic data. No figure is a research result.

**Who checked.** I am the author of the specification and of the first program. A second reader checked the 22 corrections against the sources in a separate context. That reader is the same kind of model as I am. **This is not independent third-party verification**, and nothing in it should be described that way.

**What the words mean here.** *Inspected*: I read the file or the source. *Tested*: a program was run on 1 January 2027. *Inferred*: a conclusion that no source states and no test shows. Where I rely on the full test run of 31 December and did not repeat it, I say so.

---

## 1. Verdict

**Version 0.6.3 is fit to go to F0. I found no wrong trading rule, and nothing that has to be repaired before you answer the nineteen questions.**

- **The published state is what it should be.** `main` is at commit `aa19644`. A fresh copy matches this folder, apart from the one file that is redacted on purpose. The hashes of all specifications, programs, fixtures and tests equal those in the run log of 31 December (tested).
- **All 22 corrections of the audit are in version 0.6.3. Twenty hold. Two contain an error of mine** (section 2): a measurement from a figure of the ORB paper, and one row of the reporting list. Neither touches a trading rule or a program.
- **T-69 and T-70 can stay where they are**, with one condition each (section 3).
- **One statement on your decision sheet was too strong.** It said that the halts of March 2020 do not touch the first simulation. They can. It depends on a few half-halted minutes that nobody can judge without the data (section 4). No trading rule changes because of it.
- **Two gaps were in no list.** No text says what to do with a price that a vendor stamps inside an official halt. And no file fixes the declared reaction time of the executable strategies, although that time decides one headline result (section 5).
- **Your confirmations of S1 to S5 stand as you gave them.** I changed no file that they cover.

The small corrections that touch no covered file are made, in one batch, on this computer only. The rest belongs in the one re-issue that F1 needs anyway (section 6). **The next step is F0.**

---

## 2. The 22 findings of the audit, checked against version 0.6.3

**How to read the table.** "Kind" says what sort of statement it is:

| Kind | Meaning |
|---|---|
| Source | Stated in the paper, the filing or the published code |
| Figure | Read from an image, so an inference |
| Code | What the authors' program does |
| Ours | A choice of this project |
| Yours | Waits for your decision |

The numbers are those of the audit's list of corrections (its section C). "Item" is the number in its matrix (section B1). Reviewer A read Strategy A, B read Strategy B, C read execution and validation. "Lead" is me.

| # | Item; found by | Kind | Source evidence | Affected | Correction required | What version 0.6.3 has | Result | Limit that remains |
|---|---|---|---|---|---|---|---|---|
| 1 | 1; B, and Lead separately | Source and Figure; the rule is Yours | SPY p.9 and p.36 (words) against Figure 5(b), p.13 | SPEC §4.2, §4.4, §4.7; DEC H-06; evidence register | Stop saying that the paper is silent on a price above the band and below VWAP | Both the words and the figure are cited. Three readings are listed, the third unregistered | Confirmed. One old row is left in the main report of folder 06 | The figure shows one day. What the authors ran is unknown. H-06 is open |
| 2 | 2; B, checked by Lead | Inference from the source | SPY Table 4 p.16; traded days in Tables 5 and 6, pp.19–21; both listings | SPEC §4.7; reporting list 2.7; the three B paper files | Compare like with like | The paper's "trades" are read as orders, called an inference. Orders and completed trades are both reported | **Confirmed in the specification. Wrong in one row of the reporting list:** the order count for executable files left out the scheduled exits. Corrected today | The paper never says it |
| 3 | 3; A, C, and Lead from the filing | Source | SEC release 34-92428, pp.6–8 | SPEC §6 item 25; VAL §8.5; DEC H-13 | Enter the four halt times and their effect | Times, source and effect are in all three | **Times confirmed. One effect is stated too strongly** (section 4). The filing date is 2 July 2021, not 16 July | Fund-level times and half-halted bars, until R2 |
| 4 | 4; A and C, who differed; Lead | Figure | ORB p.8 and Figure 3; Figure 6, p.12 | SPEC §1.1, §6 item 23; DEC | Add what the figures show | One loss well beyond −1R in each figure, and the words "neither confirms the rule" | **Partly wrong, and my error** (section 2.2). The two outliers hold. The count "673 days" and the pixel argument do not | The figures lean towards the cap and do not settle it. Counted at R3 |
| 5 | 7; Lead | Source | SPY p.31, monthly returns May 2007 to April 2024 | SPEC §4.7; `B2-paper` | Name the table as a comparison | Named, for `B2-paper` only | Confirmed. It is not the only published comparison from 2016, as the file says: p.42 repeats and extends it | It compares a run that starts in 2016 with one that starts in 2007 |
| 6 | 8; C, and Lead separately | Ours (the data plan) | The vendor's two-year window, from an earlier pass | DATA §2, §3.2; DEC H-02, H-03, H-13 | Say that the free second source misses the whole first window | Said in all of them | Confirmed | The vendor's page was not read again |
| 7 | 17; A, C | Source | ORB p.8 | VAL §8.3 | 0.13 is after commission, not gross | Corrected | Confirmed | — |
| 8 | 18, first part; A, Lead | Code | 2025 notebook, cell 4 | SPEC §1.3; VAL §8.1 | The risk-free rate is set to 0 | Said in both | Confirmed | — |
| 9 | 20; Lead | Ours | — | Evidence register | Two outdated counts | IC-01 to IC-94, ten open points | Confirmed | — |
| 10 | 5; A, measured again by Lead | Figure; the choice is Ours | ORB Table 1 p.6 (silent); Figure 6 p.12; SPY paper silent | SPEC §0, §1.1, §1.2, §4.4; VAL §4; seven paper files | Label unadjusted prices as our choice | Fill-ins F-A12 and F-B14, and a listed cause of a difference | Confirmed. VAL §4 names the ORB paper only; the SPY paper is as silent | The figure only suggests adjusted TQQQ prices |
| 11 | 12; B, C, Lead | Code; the choice is Ours | SPY p.25; both listings | SPEC §4.4; three B paper files | The fill at the bar's close is not in the paper | Fill-in F-B13 | Confirmed | Size and sign of the difference unknown |
| 12 | 13; all | Ours | — | File builder; settings register; 19 files | One label covered facts and choices | A table "Fixed entries" in all 19 files gives the basis of each | Confirmed. One entry has the wrong basis: the unadjusted previous close in the three B paper files is ours, not the paper's | The basis is my own classification |
| 13 | 14; Lead. B saw no need | Source; the reading is an inference | SPY p.9, pp.12–13; against: "as soon as", p.13 | SPEC §4.1; evidence register | Call it a reading | "Best-supported reading", with the phrase against it | Confirmed | See 2.2 |
| 14 | 15; A, C | Ours; the rule is Yours | ORB pp.4, 8 (silent on restrictions) | SPEC §2.3, §4.6; IC-35; six `-exec` files; DEC | Label two opposite short-sale rules and ask | F-AX7, F-BX5 and the question `SSR` | Confirmed | The exchange rule was not checked again |
| 15 | 16; B | Source | SPY p.24 | `B2-paper` | Mention the lower commission on about 20% of days | One sentence | Confirmed | Effect of 1 to 2% is an estimate. Whether the printed tables include the lower rate is not stated |
| 16 | 18, second part; A, Lead | Code; author's page | 2025 notebook and its article page; 2026 notebook, cell 16 | SPEC §1.3, §1.4; R-0.0; two notebook files | Published results, second mode, and which rule wins | All three added | Confirmed | The article page was read from a saved copy |
| 17 | 19; A, C | Source; one inference | ORB pp.4, 8, Figure 3 | SPEC §1.1; four A paper files | Dates; "traded every session" is an inference | Both corrected | Confirmed | A lower trade count at R3 is expected |
| 18 | 21; A | Ours | ORB p.8 | SPEC §1.5 | `R_budget` under another cap cannot be compared with the paper | Said, with the reason | Confirmed | Matters at R4 |
| 19 | 6; C, reproduced by Lead | Ours; the answers are Yours | — | VAL §1; DEC; checklist 1.14 | Ask H-11 and H-12 before the three B paper files are frozen | Asked at F0 for these three | Confirmed. The F0 rows in VAL and in the checklist still leave out five other questions | — |
| 20 | 9; C, and Lead separately | Ours | — | Reporting list, section 5; VAL §1 | Two files disagreed on what holds up F1 | VAL governs. F1 waits for no report | Confirmed | — |
| 21 | 10; C, Lead | Ours; the answer is Yours | — | VAL §1, row R2; SPEC §2.5 | Complete R2's list; ask about unexplained gaps | List complete; question `R2-GAP` | Confirmed | Halt times for each fund should join the list (section 4) |
| 22 | 11; C, reproduced by Lead | Ours (program) | — | `engine/config.py`; tests | Refuse an entry level that nobody built | The engine stops | **Confirmed by test:** 70 wrong lists, all refused by both programs | No file ever had such a list |

**Reading and testing.** The second reader opened the source for every row that has one. I checked its findings myself in rows 2 to 5 and 12, where it or I found a fault. Row 22 was tested: a level that nobody built was put into six executable files, and both programs stopped in all 48 tries. The engine of version 0.6.2 ran the changed Strategy B files, so the fault was real.

**The two lists of the audit do not match one to one.** Its matrix also has 22 items. Item 18 became two corrections (8 and 16). Item 22, a traded volume with a decimal part, has no correction on purpose: the program stops on it, and the conversion waits for a vendor's format at R2.

### 2.1 The five priority areas

| Area | Checked again | Result |
|---|---|---|
| A. A Strategy A price that jumps past the stop | ORB p.8, Figures 3 and 6; SPEC §1.1, §6 item 23 | **Still open, and labelled so.** The text of the paper caps losses at −1R. Each figure shows one loss well beyond it, and otherwise they lean towards the cap (section 2.2). The built rule, a fill at the open of that bar, comes from the notebooks. To be counted at R3 |
| B. When Strategy B checks its stop | SPY p.9, pp.12–13 | **Best-supported reading:** at the half hours. One phrase on p.13 speaks against it, and the files now say so |
| C. Band and VWAP for `B1` | SPY p.9, p.36, Figure 5(b) | The words enter on the band alone. The figure shows a price above the band and below VWAP with no new order. **Not settled: your H-06** |
| D. Are stand-in prices shown as real fills? | SPEC §2.1, §2.2, §4.6 | No. `E0`, `E1` and `E2` are called stand-ins in every file |
| E. IC-83 and IC-93 | DEC, SPEC §2.3, §2.5, §2.6, VAL §3 | Both still open everywhere. Neither is approved |

### 2.2 Where the reviewers disagreed, or I overruled one

| Point | Views | My ruling in the audit | Now |
|---|---|---|---|
| **How the ORB paper priced a jump past the stop** | A: the figures lean towards a fill at the stop level. C: they support our rule | Unresolved, because a small overshoot could not be seen | **The result stands. My reason does not, and A was closer than I said.** One pixel is about 0.017 of the planned risk. Where the stop was close to the entry, as it probably often was before 2020, a one-cent overshoot would show. Apart from the one outlier, no loss lies more than a pixel beyond −1R (measured again today with the reader's program) |
| Correct before S1? | B: yes. A: a small batch. C: not required | Correct first | Stands, as a judgement. C was right about the formal condition |
| Date of the QQQ outlier | A: mid-March. C: 16 March 2020 | 16 March, if the axis counts sessions | Stands, with that condition |
| Half-hour stop | B: no change. Lead: label it a reading | Rule kept, label added | Stands |
| Halt times | A and C: from memory | The filing | Stands |
| Weight of the 12 March halt | A: medium. C: high | High for R4. "The first simulation keeps its headline" | High for R4 stands. **The last sentence was too strong** (section 4) |
| Orders or completed trades | B: orders | Agreed, as an inference | Stands. The paper does not say it |

**What the first row means for you.** The four Strategy A paper files fill at the open of the bar that jumps past the stop. That stays a labelled assumption, and no rule changes. R3 counts how often it matters and by how much. If you want a second version that fills at the stop level, ask for it with your F0 answers. It would be one more trial, and asking after a result is known would be worth less. I do not think it is needed for the first run, because the count shows the size of the difference.

### 2.3 Limits of the audit that still hold

- The papers were read from the copies saved on 26 and 27 December. The authors' own programs were never run; ours were rebuilt from reading them.
- Sizes marked "estimate" in the audit are arithmetic on published averages. They are not measurements of QQQ, TQQQ or SPY.
- Dates of single trades in the figures assume that one step on the axis is one session. The paper calls them trades.
- Vendor terms and the exchange rules on short sales were not checked again.
- The audit report still says that its folder is not published. It was, on 1 January. I left the report alone, because it is a dated record. The addendum says when it was added.

---

## 3. T-69 and T-70

### T-69: how an unresolved session of a code file counts

| Question | Answer |
|---|---|
| What is it? | Assertion 18 has two sentences. The first is tested. The second says that such a session counts as unpriced. That rests on your answer to F-B12, so both programs hold the figure back |
| Can it wait? | **Yes, to F0 and the first step of F1.** No output shows the figure, so nothing can be misread before then |
| What has to be defined and tested? | *If you say yes to F-B12:* the rule is built in both programs, and the sentence is tested in the F1 run. *If you say no:* assertions 18 and 21 and two sentences of VAL §8.5 are reworded, because F1 asks that **all** assertions hold. It is not needed for R2 |
| Do the gate records claim too much? | **Your S2 to S5 record and the gate table do not.** Both name the sentence as not tested. Two other places leave it out: VAL §1, which lists four things that wait for F-B12, and the run log's list of what was not run. Both are corrected at F1, because changing them now would change files your confirmation covers |

### T-70: a session that ends early without notice

| Question | Answer |
|---|---|
| What is it? | VAL asks for an expected result for an unscheduled close. There is none by that name, and no text says which closing time the calendar holds on such a day |
| Can it wait? | **Yes, until the calendar for R2 is built, and not longer.** The calendar has to hold one time or the other. I know of no such day in either first window, but that is from memory and **not verified**. The official calendar settles it at R2 |
| What has to be defined and tested? | One sentence on the closing time, one test case in each program, and an expected result for a full holiday, which VAL asks for in the same line. Best done in the first step of F1 |
| Do the gate records claim too much? | No. The S5 row says that the case is missing |

I tried both readings, with trading that stops at 15:30 without notice while a position is open (tested, both programs agree):

| Reading | Result |
|---|---|
| 1. The calendar keeps 16:00, and the rest of the day is a halt | No return for that day |
| 2. The calendar holds 15:30 | The position is sold at the last price before 15:30 |

Reading 2 sells at a planned close that nobody could have known about. Reading 1 needs no new rule. **I recommend reading 1. The choice is yours** (section 8).

**S5 and the words "all assertions hold".** Taken alone, those words are not fully met, because of the withheld sentence, the withheld clause of assertion 21 and the tests that need real files. Your confirmation rested on a table that named them. I have not changed it.

---

## 4. The halts of March 2020

**Source (inspected):** SEC release 34-92428, pp.6–8, an official record. It gives the start of each market-wide halt and the time at which reopening auctions **began**. It does not say when QQQ, TQQQ or SPY first traded again.

**Test (run today):** both programs on synthetic bars with these halt times, 124 runs each, no difference. The script and its output are in `supporting/`. The runs show what our rules do. They show nothing about the real prices of those days.

### 4.1 The two statements

| Statement | Verdict |
|---|---|
| **A.** 12 March leaves the `E1` result of `A1-exec` and `A2-exec` incomplete | **Right under the built settings, with three conditions.** The day's first candle is not flat. The declared waiting time is under 44 seconds. The vendor has no bar stamped inside the halt. Then that day and up to 740 later ones have no return, about 41% of 1,795. That is an upper limit |
| **B.** 9 and 16 March leave every Strategy A paper and executable file without a headline | **Right only if you answer question 10 (H-15) with "never a zero" and leave question 2 as built, and then because of 16 March alone.** On 9 March that answer hits the paper files and `E2`; `E0` and `E1` stay at zero. **As built, both days are zeros and no headline is lost**, if the half-halted bars exist |
| **Third statement, on the sheet and in DEC and SPEC:** paper files, `E0` and `E2` keep a result on 12 March, so the first simulation is not touched | **Too strong.** It holds only if the half-halted bars exist, or if evidence shows why one is missing. `E2` needs only bar 09:35 |

### 4.2 Day by day: which minutes the halt covers

| Day | Halt | Covered whole | Half-halted minutes: trades possible in the open part |
|---|---|---|---|
| 9 March | 09:34:13 to 09:49:13 | 09:35 to 09:48 | 09:34 (first 13 seconds); 09:49 |
| 12 March | 09:35:44 to 09:50:44 | 09:36 to 09:49 | 09:35 (first 44 seconds); 09:50 (last 16 seconds) |
| 16 March | 09:30:01 to 09:45:01 | 09:31 to 09:44 | 09:30 (first second only); 09:45 |
| 18 March | 12:56:17 to 13:11:17 | 12:57 to 13:10 | 12:56 (first 17 seconds); 13:11 |

**The rule that matters (SPEC §2.6, IC-19).** A minute that the halt covers whole is explained by the official record. A half-halted minute is not. If its bar is missing, that is a hole in the data, unless evidence shows that nothing traded in the open part.

### 4.3 Result for each kind of file, built settings

The declared delays are those of the test cases: data arrives after 1 second, no wait, 1 second to compute, 1 second to send. The decision falls at 09:35:01 and the order is live at 09:35:03.

| | Files | 9 March | 12 March | 16 March |
|---|---|---|---|---|
| Opening bars 09:30 to 09:34 | all | All could trade. 09:34 only for 13 seconds | Complete | 09:30 for one second. The other four are halted whole |
| Bar 09:35 | paper, `E2` | Halted whole | Could trade for 44 seconds | Halted whole |
| Price for the order | `E0` | The 09:35:00 opening price: halted | The same: before the halt | Halted |
| | `E1`, bar 09:36 | Halted | **Halted whole** | Halted |
| | `E2`, bar 09:37 | Halted | Halted whole | Halted |
| Halt known at the decision? | `E0`, `E1` | Yes, since 09:34:14, one second after it began | **No. It began about 41 seconds after the order was live** | Yes |
| | `E2` | Yes | Yes, at every allowed delay | Yes |
| **Result if the half-halted bars exist** | paper | Zero | A priced trade, held through the halt | Zero |
| | `E0` | Zero | A priced trade, held through the halt | Zero |
| | `E1` | Zero | **No return. Every later trading day has none either** | Zero |
| | `E2` | Zero | Zero | Zero |
| **Result if one is missing without evidence** | all | 09:34 missing: no return | 09:35 missing: no return. 09:50 missing: no return for paper and `E0` if the trade is still open | 09:30 missing: no return |

- **On 12 March a real order would have been filled before the halt.** One-minute bars cannot show the price, and the rules do not invent one.
- **The waiting time.** At 43.999 seconds the result is "no return". At 44 seconds it is a zero, because the halt is known and no order is sent. It must not be picked for that reason (section 5, point 4).
- **`E2` was checked by itself.** Its decision comes at 09:36:00 or later, after the halt is known. No allowed delay changes that.
- **18 March** touches a position that is already open. It is held through the halt and priced if bars 12:56 and 13:11 exist. If 13:11 is missing without evidence, there is no return, `B0-paper` excepted, which does not use VWAP.
- **Strategy B on 16 March** has a result if bar 09:30 exists. If it is missing without evidence, none of the five Strategy B files I ran has one.
- **9 and 16 March with "never a zero".** On 16 March every Strategy A file loses its return. On 9 March the paper files and `E2` do. Every later trading day follows, through H-17.

### 4.4 What stays unknown until R2

1. Whether the vendor has a bar for each half-halted minute.
2. When QQQ, TQQQ and SPY first traded after each halt. If one started a few minutes late, those minutes are holes too, unless the listing exchange's record for that fund gives its own time.
3. Whether the first candle of 12 March was flat.
4. Whether a paper trade of 12 or 18 March was already closed when the halt began. Then the later minutes do not matter to it.
5. Whether the vendor stamps any bar inside a halt.

**No rule has to change for this.** The list for R2 needs one more record: halt and resumption times for each fund, from its listing exchange.

---

## 5. What is still wrong or missing, in order of weight

None of these blocks F0.

| # | Point | Kind | Why it matters | When it must be closed |
|---|---|---|---|---|
| 1 | SPEC §6 item 25 and DEC H-13 say too firmly that paper files, `E0` and `E2` keep a result on 12 March 2020 (T-71). The audit's own table says the same | My error in the text | You might expect a headline from the first simulation that the data cannot give | The sheet is corrected. SPEC and DEC at the first step of F1 |
| 2 | **What Figure 3 of the ORB paper shows** (T-75). SPEC §1.1 says that 673 days end in a full stop-out, and that small overshoots cannot be seen. 673 is a count of pixel columns; my estimate is 550 to 600 days. The second statement is not true in general | My error in the text | It makes the evidence for our fill rule look more even than it is. The text sits in files that you reviewed at S1 | First step of F1. No rule changes |
| 3 | **A vendor's bar inside an official halt** (T-73). One of our conventions says that nothing trades during a halt. Both programs would still use such a bar as an ordinary price. On 12 March it would give `E1` a price (tested) | No rule exists | A wrong print would turn "incomplete" into a figure | Before the first run of R3. Wording in section 8 |
| 4 | **The declared delays are fixed nowhere** (T-72). The specification asks only for a total above 0 and under 60 seconds | An unlisted choice | It decides whether `E1` has a headline. Left open, somebody could choose it after seeing the result | Before the second step of F1 |
| 5 | A yes to F-B12 was shown as if it were free. It has to be built in both programs, with tests | Understated consequence | You would have found out after answering | Corrected on the sheet |
| 6 | T-70, the closing time on a day that ends early | No rule exists | The calendar for R2 needs it | Before that calendar is built |
| 7 | The gate table said that R0, R1 and R2 wait for F1. The protocol says that only R3 does | My error | It would have made the route longer than it has to be | Corrected |
| 8 | The prepared letter to Alpaca does not ask how a quiet minute, a halt or a gap looks in its data. The letter to the archive vendors does | Omission | Points 1 and 3 depend on the answer | Before you send it. Wording in section 8 |
| 9 | The order count for executable files in the reporting list left out the scheduled exits (T-76) | My error | The comparison at R4 would have counted too few. The count for the paper files, used at R3, was right | Corrected |
| 10 | T-69, the list of things that wait for F-B12 | Incomplete list | See section 3 | First step of F1 |
| 11 | VAL's F0 row names fourteen of the nineteen questions and leaves the other five to a sentence above it. The checklist and the main report leave them out too | Consistency | Read alone, those rows would let F0 pass with five questions open. The sheet, DEC and the gate table have all nineteen | First step of F1 |
| 12 | Small statements about sources, and one tag (T-74, T-77) | Consistency | None on a result | First step of F1 |

**Checked and in order (inspected):** H-11 and H-12 are asked at F0 for the three Strategy B paper files in all five places that mention it. `SSR` is due before the second step of F1 and `R2-GAP` before R2 is judged, in every file. The nineteen questions are the same in the sheet, in DEC and in the gate table. The reporting list and the protocol agree that F1 waits for no report. No live file calls an earlier version the current one, and the folder list now says that the audit is of an earlier version. The second program's own notes still name 0.6.2, the last version that changed anything it does.

**Tested today:** specification files against folder 06 (48 files, 0 differ); setting labels (0 problems); validators (3,442 cases, no disagreement); fixtures in both programs (5,919 expected outputs each, 0 differ); both programs on new synthetic data (758 runs, 0 differ); the halts and the early close (sections 3 and 4); the order counts of row 2 (774 trades); entry levels that nobody built (48 tries, all refused).
**Not run today:** the causality tests, the planted faults, the frozen-value tests, the second program's own tests and the three large comparisons. For these I rely on the run log of 31 December, made on files with the same hashes.

---

## 6. The corrections, as one batch

**Made now.** They touch no specification, program, fixture or test.

| File | Change |
|---|---|
| `07_synthetic_prototype/F0_DECISION_SHEET.md` | The halts of March 2020; rows 5, 10 and 12; the declared delays and T-70 in the last table |
| `07_synthetic_prototype/GATE_STATUS.md` | What R0 to R3 wait for; a pointer to this report. Every pass is as it was |
| `07_synthetic_prototype/reports/REPORTING_REQUIREMENTS.md` | Row 2.7, the count of orders |
| `07_synthetic_prototype/reports/TRIAGE_LOG.md` | T-69 and T-70 disposed of; T-71 to T-77 added |
| `README.md` | This folder; the audit marked as one of an earlier version |

**Left for the first step of F1**, where every file gets a new hash and every test is repeated anyway:

1. SPEC §6 item 25 and DEC H-13: the conditions of section 4.
2. SPEC §1.1: what Figure 3 shows (section 2.2).
3. VAL §1 and §3: assertion 18 among the things that wait for F-B12, or its new wording.
4. VAL's calendar line: the closing time you choose under T-70, a holiday, and a test case for each.
5. SPEC §2.5 or VAL §5: a bar inside an official halt, as you answer.
6. DATA §2 and §6: halt times for each fund, and the two added questions for the vendor.
7. The test program's list of what was not run.
8. Points 11 and 12 of section 5: the F0 rows, the small statements listed under T-77, and the tag.

**Why not today?** These changes would end your confirmations of S1 to S5, and the same files change again after F0. That would be one more round for no gain. **One thing you should know:** item 2 corrects a statement of evidence in files that you passed at S1. No rule in them is affected. If you would rather have it corrected and confirm the gates again first, say so.

---

## 7. The fastest defensible route to the first simulation (R3)

**Three things can start today, side by side. Only the vendor's answer is outside our control, and it is likely to decide the date.**

| | Track 1: rules | Track 2: data rights | Track 3: the separate account |
|---|---|---|---|
| **Now** | You answer the nineteen questions (F0) | You answer H-01 to H-03 and H-10, and send the letter | You answer H-09 |
| **Next** | I record them word for word and freeze the thirteen files (F1, first step) | The vendor answers | I build the runner on synthetic data (S6). You create the account |
| **Meanwhile** | I build the few outputs that the first run needs | — | You run the eight access checks (R1) |
| **Then** | — | The answer is recorded, with the output level you choose (R0) | You install the runner |

**After all three:** you approve the download, separately. Then the data audit (R2). Then the first run (R3).

### A. F0: what your answers cost

| Answers | Effect on the work |
|---|---|
| "As built" on questions 1, 2, 3 and 7 to 19 | None. The built version is frozen |
| **4, 5 and 6 need a plain yes or no.** No built setting stands for an answer | 4 (fixed-equity companion): built. 6 (one hurdle for each candidate): text only. **5 (F-B12): work with either answer** |
| A choice marked ‡ (13, 14, 15, 16, 17) | A small change in both programs and a few test cases |
| A choice marked † (in 1, 2, 3, 7, 8, 9, 11, 12) | A new rule, new test cases, and both programs. A different answer to 3 is the largest: about thirteen test cases |
| Another built setting (one reading only in 1, the strict window in 7, "hold" in 9, "never a zero" in 10, "never carry" in 11) | None on the programs. The result changes, as the sheet says |
| 18 or 19 answered otherwise | Built, and IC-75 and two cases of IC-83 then need an answer at once |

Nothing is missing from the nineteen for F0. Seven smaller points are needed before R3 and can go in the same message (section 8). Four consequences were understated and are corrected on the sheet: rows 5, 10 and 12, and the halts.

### B. F1

| | First step, before R3 | Second step, before R4 |
|---|---|---|
| Files | 13: four Strategy A paper files, two notebook files, three Strategy B paper files, four code files | 6: `A1-exec`, `A2-exec`, `B1-exec` and `B2-exec` in two versions each |
| Needs | The nineteen answers | H-14; H-11 and H-12 for these files; `SSR`; IC-17, IC-74, IC-75, IC-93; IC-83 and IC-91 for these files; **the four declared delays** |
| Produces | Files with your answers and new hashes; the corrections of section 6; changed test cases; a new run log; a dated freeze record | The same for the six |
| Tests | S3, S4 and S5 in full, on the frozen files. The last full run took 34 minutes | The same |

The second step does not hold up the first simulation.

### C. S6 and R1: the separate account

- S6 needs H-09 on record. Then a runner that has no vendor connection and refuses a run that is not on the approved list. Its run log and its output screening are built and tested here.
- R1 is eight checks from the everyday account. Each must fail to reach the data, the keys, the unscreened results or the runner. You run them and record the date.
- One further check needs the vendor to be known: that its address is the only one the account can reach. All else can be done before.

### D. R0: data rights in writing

- Needed from the vendor: which agreement applies; whether consolidated one-minute history is allowed on that login; storage and a second account; what counts as derived data; **which outputs an AI assistant may read**; what must be deleted and when.
- Until a vendor allows more in writing, I see totals only (H-10).
- This can run beside F0 and F1. The protocol makes neither wait for the other.
- **If the vendor says no, there is no confirmed free source**, and the question goes back to you.

### E. R2: the data audit

| Check | Note |
|---|---|
| Manifest, stamps and bar construction | Proof that a stamp is the start of the minute |
| Official calendar with early closes | For every year of the sample. T-70 is needed first |
| TQQQ splits, SPY dividends | From the fund sponsor |
| Halts, for each fund | The minutes of section 4.2 first |
| The class of every missing minute | Halt, no trade with evidence, or a hole |
| Second source | **The free one reaches back to about December 2024 and covers none of the first window.** On the free route, no hole there can be repaired |
| `R2-GAP` | Your answer, before the gate is judged |

### F. R3: the first run

- **Before it:** the unpriced-session report (2.3), the label that keeps a headline off an incomplete result (2.5), the check for bad prints (3.7), the run log and output screening (2.11, 2.12, from S6), and the two-source comparison (2.25, from R2). Three definitions: hit rate, opening range and overnight gap.
- **Before its report is issued:** the other fourteen outputs on the list. **They do not hold up F1 or the run.**
- **Order (VAL §4):** both programs on the same real data must give identical trade lists. Then coverage, signals and prices are compared. Then every difference from a published figure gets a cause, or is listed as unexplained.
- **A limit:** R3 reads the first window only. The published results of the two notebooks run on to 2025 and 2026, so they cannot be matched in full there.
- **What it covers:** Strategy A from 1 January 2016 to 17 February 2023. Strategy B from 2016 to April 2024, labelled *partial replication*.
- **Labels:** an incomplete result shows no headline, only what was priced, with the count and the dates.

**Passing synthetic tests shows that two programs follow one text. It does not show that the strategies made money, or that the text reads the papers correctly.**

---

## 8. What waits for you

### Needed for F0

The nineteen answers, on `07_synthetic_prototype/F0_DECISION_SHEET.md`. Lines 4, 5 and 6 need a yes or a no.

### Can go in the same message

Nothing here is built or decided. Each is a proposal.

| # | Question | My proposal |
|---|---|---|
| 1 | `R2-GAP`: does a gap whose cause is never found stop the data gate? | None. (a) It stops it, and the first run waits for a better source. (b) The gate passes, and that session has no return |
| 2 | T-70: which closing time does the calendar hold when a day ends early without notice? | The scheduled one. The rest of the day is a halt |
| 3 | A vendor's bar inside an official halt | The official record wins. The bar is set aside at R2, before any run, and listed. The rules already say this for the second source |
| 4 | Any other bad print | A bar that contradicts itself (its high below its low, or its open or close outside them), or whose high or low lies more than ten times the usual bar range from its neighbours. The main result uses the data as delivered. A second run treats these minutes as holes. The ten is a number I chose without seeing a price |
| 5 | Hit rate | Days with a trade and a net gain, divided by days with a trade |
| 6 | Opening range of an unpriced session | Strategy A: high minus low of the five opening bars, as a share of the 09:30 opening price; "not available" if one of them is a hole. Strategy B: "does not apply" |
| 7 | Overnight gap of an unpriced session | The 09:30 opening price against the last regular close before it, after splits and dividends; "not available" if either is missing |

### Needed for the data track

H-01 (will you write and wait?), H-02 and H-03 (sources), H-09 (separate account or machine), H-10 (your Claude plan and its training setting). For H-04, "bars only" is enough for the first run.

**Two questions to add to the Alpaca letter before you send it.** I do not send it.

> 9. In your historical one-minute bars, how can I tell a minute in which nothing traded from a gap in your own data? How do early closes and market-wide halts appear, and can a bar carry a stamp inside a halt?
> 10. Do you supply, or can you point me to, the halt and resumption times of single securities, such as QQQ, TQQQ and SPY in March 2020?

### Later

| Before | Questions |
|---|---|
| R4 | H-05, H-14, H-11 and H-12 for the executable files, `SSR`, IC-17, IC-74, IC-75, IC-93, IC-83 and IC-91 for those files, and the four declared delays |
| R7 | The H-08 numbers, and how many years of live tracking you would commit to |

**Not authorised by anything in this report:** real data, vendor contact by me, accounts, keys, purchases, brokers or orders.

---

## 9. Conclusion

**NARROW CONSOLIDATED CORRECTIONS REQUIRED:** those of section 6. The first group is made. The second goes into the first step of F1. **Neither blocks F0, which is the next step.**
