# F0_DECISION_SHEET.md

**The questions for gate F0, "Decisions recorded", in one list.** Prepared 31 December 2026, for specification version 0.6.3. Corrected three times before any answer. On 31 December: known consequences that the first copy had left out, in rows 2, 3, 5, 7, 8, 10 and 12. On 1 January 2027: what the halts of March 2020 do and do not settle (below part 1, and rows 10 and 12), and the work that a yes in row 5 needs. The same evening, after an audit of the published copy (`10_adversarial_audit_fe6fd63/ADVERSARIAL_AUDIT_REPORT.md`): the wording on 12 March, two questions beside the nineteen, two deadlines, and what the first reading of T-70 costs. Please use this one.

**Nothing here is decided.** There are nineteen answers to give. This sheet shortens the questions. The full text is in `06_final_reconciliation/supporting/FINAL_USER_DECISIONS.md` (DEC) under each ID, and it governs where the two differ. The points named `IC-` are there too, after H-18.

How to read the tables:
- **Built now** is the provisional setting that the programs run with. It is not your answer until you give it.
- **DEC recommends** gives the recommendation on record. For the five `IC-` points there is none, and I do not add one.
- **†** marks a choice that needs a new rule and new test cases before the freeze. **‡** marks one that needs a small change in both programs and in a few test cases. The other choices are built and tested.
- A **trial** is one more variant that the statistics have to count against every result.
- None of these can be chosen by its result. No strategy has run on real data.

---

## Part 1. Six answers that decide what you will be able to see

| # | ID | Question | Built now | DEC recommends | What another answer means |
|---|---|---|---|---|---|
| 1 | H-06 | Which Strategy B entry is evaluated? The SPY paper's words enter on the band alone. Its Figure 5(b) and both public listings do not enter while the price is on the wrong side of VWAP | Both, as separate files | Both, neither chosen by result | *One only:* one trial fewer, chosen without data. *Third reading †:* after a stop-out, no new entry on that side until the price has been back inside the band. It fits the words and the figure and is in no listing |
| 2 | H-13 | Does one session without a recorded return make the whole evaluation incomplete, with no headline figure? | Yes | Yes | *Leave the session out and show a count †:* a headline survives, with a possible bias. *A bound on the missing return †:* needs a broker's written terms first |
| 3 | H-17 (a) | After such a session, is account equity unknown for the rest of that run? | Yes | Yes | *Carry the last figure †, restart from the starting capital †,* or *stop there †.* The first two rest on an invented balance. Any of the three needs a new rule and new test cases |
| 4 | H-17 (b) | Do you want a companion run with fixed equity, under its own name? | Built, not registered | Yes | *Yes:* one more reported run for each paper and `-exec` file, never shown as the strategy itself. *No:* nothing after the first such session can be described in return terms |
| 5 | F-B12 | In a code file, does a session count as unpriced when its inputs are unresolved, when the listing skips it after the first day it processed, or when it is missing from the file for no verified reason? **And is every later session of that file then a zero or unpriced, as under 3?** | Withheld | Not given as a recommendation; it needs your own confirmation | *Yes:* code files can be reported outside their own reconciliation table, and one such session ends their returns from that day on. *No:* they stay inside that table, and three passages of VAL that rest on this rule have to be reworded before the freeze. **Either answer means work:** a yes has to be built in both programs, with the outputs that were held back and their tests. A yes to 3 or 4 is not a yes to this |
| 6 | H-08, structure | One hurdle for each candidate, in one unit, recorded before any confirmatory run, and used as the bar for being proposed for live tracking, with the numbers set only after costs have been studied? | No hurdle set | Yes | *Fix the numbers now:* simpler, and they may rest on a wrong cost |

**What 2 and 3 mean together.** With both at yes, one minute that cannot be explained or repaired leaves a run that needs it without a headline, and without returns from that day on, apart from days on which it would not have traded. The free second source covers no session of the first window, so nothing can be repaired there with it. Answer 4 is what still describes the later sessions. That is the price of not inventing an outcome.

**The halts of March 2020: what is known, and what waits for the data.** Four market-wide halts of 15 minutes fall in both first windows. They were triggered at 09:34:13 on 9 March, 09:35:44 on 12 March, 09:30:01 on 16 March and 12:56:17 on 18 March, by an official record. Those are the seconds at which the index crossed the threshold. The second at which a single fund stopped trading is not in the record. On this point the sheet is newer than DEC (H-13) and SPEC (§6 item 25), whose text is corrected with the freeze.

- **Known, for a later run (R4).** On 12 March, with the delays that were tested (one second each for feed, processing and sending, and no wait), the modelled `E1` order of `A1-exec` and `A2-exec` is live at 09:35:03, which is 41 seconds before the halt, and the minute that prices it is halted whole. So it has no price. Bars cannot show whether a real order would have executed in those 41 seconds, or at what price, and the rules do not infer it. With 2 and 3 as built, their `E1` result for the first window is then **incomplete**. That day and up to 740 later ones have no return, about 41% of the 1,795 sessions. `E1` is the result of record for those two files. Three things would change it. The first candle of that day is flat. Or the declared waiting time before the decision is 44 seconds or more, because the halt is then known and no order is sent; no file fixes that delay yet (last table). Or the vendor has a bar inside the halt, where nothing should have traded. Both programs would use such a bar as an ordinary price, and no rule says that they may. That is a gap in the text, to be closed before the first real run (last table).
- **Not known, and it can touch the first run (R3).** The paper files have a result on these days only if the bars of the partly halted minutes exist, or if evidence shows why one is missing. The minutes are 09:34 on 9 March; 09:35 and 09:50 on 12 March; 09:30 on 16 March, when trading lasted one second; 12:56 and 13:11 on 18 March; and for `B1-paper` and `B2-paper` also 09:49 on 9 March and 09:45 on 16 March. A missing one without evidence is a hole in the data. A file that needs it then has no return for that day, and with 2 and 3 as built no headline. Not every file needs every minute: `B0-paper` reads no VWAP, and a Strategy A trade that is already closed needs none of the later ones. The record says when reopening auctions began and not when QQQ, TQQQ or SPY first traded again. **An earlier copy of this sheet said that the first simulation is not touched. That was too strong.** It is settled at R2, by the vendor's bars and the listing exchange's record for each fund.
- **No question of this sheet is decided by it.** The built rules already say what happens in each case.

---

## Part 2. Thirteen answers for days with missing data or an exact tie

| # | ID | Question | Built now | DEC recommends | What another answer means |
|---|---|---|---|---|---|
| 7 | H-07 (a) | A past day lacks a value for the 14-day band because of a verified market fact: an early close, a halt, or a minute in which nothing traded. Is that day passed over, and never when the data has a hole? A code file's session whose window has such a hole then counts as unpriced | Yes. The strict version is shown beside it | Yes | *As built:* one hole at a decision minute leaves 14 sessions without a return. *Strict as the default:* after an early close, no band from 13:30 on for 14 sessions. *Pass over data holes too †:* a figure for every day, with the holes hidden. *Use a carried price for a halt or a quiet minute †:* fits neither the code nor a literal reading |
| 8 | H-07 (b) | Must each of the 14 volatility returns of `B2` cover exactly one session? | Yes | Yes | *As built:* one hole in a day's last bar leaves up to 15 `B2` sessions without a return. *Span the missing session, as it is † or scaled †:* the file keeps trading and mixes one-day with two-day returns |
| 9 | H-07 (c) | Strict version only: a position is open and the band cannot be formed. Close it? | Close | Close | *Hold:* no stop check until there is a band again. *Both:* one more trial for each Strategy B file. *Close only when the price is beyond VWAP †:* could apply to `B1-paper` only |
| 10 | H-15 | The opening bar is missing. A zero if the market did not trade, and no return if the data has a hole? | Yes, by cause | By cause | *As built:* the halts of 9 and 16 March 2020 give Strategy A a zero on both days, if the partly halted bars exist (below part 1). *Never a zero:* stricter, and it matters for certain. On 16 March the halt covers 09:31 to 09:34 whole, so with 2 and 3 as built every paper and `-exec` file of Strategy A loses its headline for the first window. On 9 March it covers 09:35, which only the paper files and `E2` read as an opening bar |
| 11 | H-16 | Yesterday's last bar is missing, and the evidence shows that nothing traded after the latest bar that exists. Is the price of that bar carried as the close? | Yes, only with evidence | Yes | *Never carry:* no trading the next session, and with 8 at yes no `B2` trade for 15 sessions. *The official daily close †:* a different number, from a source that needs a licence |
| 12 | H-18 | A bar is missing after the entry in a paper file. Carry through a verified halt or a minute without a trade, and give no return across a data hole? | Yes, by cause | By cause | *Read only the bars present †:* always a figure, and it assumes that nothing happened in the hole. *Never carry †:* stricter. If a Strategy A paper file still holds its position when the halt of 12 or 18 March 2020 begins, it loses its headline too. With either, 13 and 14 have to be asked again or fall away |
| 13 | IC-83, case 7a, paper files | Nothing trades after the entry's own bar. Is the exit priced in that bar? In a Strategy B paper file that entered at the bar's close, entry and exit are then one print | Yes, flagged | None | *No ‡:* that session has no return, and the evaluation becomes incomplete under 2 |
| 14 | IC-91, paper files | A halt begins in the last minute and is still in force at the close. Is the exit priced? | Yes | None | *No ‡:* that session has no return |
| 15 | IC-71 | Strategy B, no position, price beyond the band and exactly on VWAP. Enter? | The three paper files and the two `.text` files enter | None | *No entry ‡:* changes trades at exact ties only |
| 16 | IC-72 | Strategy A paper files and `E2`: the first candle is flat, and the 09:35 bar is lost to a data hole. No return, or a zero? | No return | None | *Zero ‡:* the strategy would not have traded that day. Fewer incomplete results |
| 17 | IC-73 | Does the range that describes an incomplete result include the zeros recorded after equity became unknown? | No | None | *Yes ‡:* two descriptive figures change |
| 18 | H-11, for `B0-paper`, `B1-paper`, `B2-paper` | The minute of an opening order has no bar. Does the order lapse at the end of that minute? (No opening order is sent during a halt that the strategy knows of, and closing orders never lapse) | Yes. Longer lives are shown beside it | Yes | *Longer:* a price from later than the signal. IC-75 and IC-83, cases 7b and 7c, then need an answer now |
| 19 | H-12, for the same three files | The market was open and nobody traded in that minute. What is recorded? | No fill, a zero | No fill, a zero | *The next bar's price:* the points of row 18 then need an answer now. *No return:* the evaluation becomes incomplete under 2 |

H-11 and H-12 are asked again for the `-exec` files before the second step of F1. Your answers there may differ.

---

## How to answer

Copy the lines and fill them in. "As built" is enough where the table shows a built setting that you want. **Lines 4, 5 and 6 need a yes or a no,** because nothing built stands for an answer there.

```text
F0 answers, specification version 0.6.3
 1 H-06:
 2 H-13:
 3 H-17 (a):
 4 H-17 (b), yes or no:
 5 F-B12, yes or no:
 6 H-08 structure, yes or no:
 7 H-07 (a):
 8 H-07 (b):
 9 H-07 (c):
10 H-15:
11 H-16:
12 H-18:
13 IC-83 case 7a, paper files:
14 IC-91, paper files:
15 IC-71:
16 IC-72:
17 IC-73:
18 H-11, three Strategy B paper files:
19 H-12, three Strategy B paper files:
```

You can also answer some now and leave the others open. F0 passes when all nineteen are on record.

## What happens then

1. Your answers go into a dated decisions file, word for word, and the settings they cover become registered.
2. The thirteen paper, notebook and code files are issued again with your answers and get new hashes. S3 to S5 are run again on them. That is the first step of F1.
3. If every other line keeps what is built, no rule has to be rewritten. Line 5 needs work with either answer, and a line with † or ‡ adds work before the freeze.

F0 authorises no real data. Before the first simulation the data questions H-01 to H-03, H-09 and H-10, written vendor permission, the run zone, your separate approval of the download and the data audit are still needed. They do not wait for F0, and the vendor's answer is the only step that nobody here controls.

## Beside the nineteen: two questions from the audit of 1 January 2027

Neither belongs to F0 as the protocol defines it, and F0 still passes on the nineteen. Both are yours to decide, and no answer is assumed. T-79 and T-80 of `reports/TRIAGE_LOG.md` give the evidence.

| ID | Question | Built now | Recommended | What each answer means | Needed |
|---|---|---|---|---|---|
| F-A5, the four Strategy A paper files | A bar opens beyond the stop. Is the exit priced at that bar's open, or at the stop level? | The bar's open, on the basis of both notebooks. Labelled as a fill-in, and never asked | None | *The open, as built:* follows the authors' code. The ORB paper says that it assumed no slippage, and the floor of its Figure 3 is flat at −1R. So the paper's own backtest very probably booked ordinary stop-outs at the stop level, and a difference from the paper's figures is then expected. R3 counts it. *The stop level:* closer to what the paper probably ran. The exit is then booked at a price at which that bar may never have traded. The rule, the fixtures and both programs change before the freeze. *Both:* one more trial for each of the four files, counted as a trial | Before the first step of F1, where these files are frozen |
| R2 after F0 | May the download and the data audit (R2) start before the answers that decide what a missing minute does are on record? They are lines 2, 3, 10, 11 and 12, `R2-GAP`, T-70, and the suspect print with its threshold | No order is required. The protocol makes R2 wait for R0 and R1, and only R3 for F1 | None. The audit proposes: not before | *Not before:* the rules for gaps are fixed before anybody sees which minutes are missing. It costs no time if you answer F0 first anyway. *No order:* a gap can be seen before its rule is chosen, and the choice could then follow the data, knowingly or not | Before the download |

To answer, add two lines to the list above, for example `F-A5 stop fill:` and `R2 after F0:`.

## Two more questions for the letter to Alpaca

The letter is in DATA §6.1, a file that is changed only with a numbered revision. Until then the additions are kept here. Only you send it. Questions 9 and 10 are in `09_final_verification_v0.6.3/FINAL_VERIFICATION_REPORT.md`, section 8.

> 11. Are your one-minute bars stamped with the start of the minute in US Eastern time?
> 12. Which trades form a bar: which trade conditions set the open, high, low, close and volume, and are odd lots, late, out-of-sequence, corrected or cancelled trades, and off-exchange prints included?

## Not on this sheet

| Question | Needed |
|---|---|
| H-01, H-02, H-03, H-04, H-09, H-10 | Before real data, or before the run zone. They can be answered at any time |
| `R2-GAP`: does a gap whose cause is never found stop the data gate? | Before R2 is judged. You may add it to your F0 answers |
| What a suspect print is, a vendor's bar inside an official halt included, and the threshold for any other bad print | **Before the download**, so that the rule is written without sight of a price, and because the proposed rule is applied at R2. Proposed wording: `09_final_verification_v0.6.3/FINAL_VERIFICATION_REPORT.md`, section 8 |
| The definitions of hit rate, opening range and overnight gap of an unpriced session | Before the first run. Proposed wording: the same section |
| The four declared delays of an `-exec` run: feed, wait, processing, transmission. SPEC §2.1 asks only for a total above 0 and under 60 seconds, and no file fixes them. They change no price, but they decide whether an order is sent on a halt day such as 12 March 2020. They have to be fixed before any `-exec` result is seen | Before the second step of F1 |
| Which closing time the calendar holds for a session that ends early without notice (T-70). Two readings: the scheduled time, with the rest of the day as a halt; or the actual time. The first needs no new rule, but a position that is open then has no return for that day, and with 2 and 3 as built that one day leaves the window without a headline. It also needs an official record of the early close. The second sells at a close that nobody could have planned. No such day is known in either window; that is not verified | Before the calendar is built for R2 |
| H-05, H-14, H-11 and H-12 for the `-exec` files, `SSR`, IC-17, IC-74, IC-75, IC-93, and IC-83 and IC-91 for the `-exec` files | Before cost and execution stress (R4) |
| H-08, the numbers, and how many years of live tracking you would commit to | Before the statistics (R7) |
