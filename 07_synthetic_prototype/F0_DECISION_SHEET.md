# F0_DECISION_SHEET.md

**The questions for gate F0, "Decisions recorded", in one list.** Prepared 31 December 2026, for specification version 0.6.3. Corrected the same day, before any answer: the first copy left out known consequences in rows 2, 3, 5, 7, 8, 10 and 12. Please use this one.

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
| 5 | F-B12 | In a code file, does a session count as unpriced when its inputs are unresolved, when the listing skips it after the first day it processed, or when it is missing from the file for no verified reason? **And is every later session of that file then a zero or unpriced, as under 3?** | Withheld | Not given as a recommendation; it needs your own confirmation | *Yes:* code files can be reported outside their own reconciliation table, and one such session ends their returns from that day on. *No:* they stay inside that table. A yes to 3 or 4 is not a yes to this |
| 6 | H-08, structure | One hurdle for each candidate, in one unit, recorded before any confirmatory run, and used as the bar for being proposed for live tracking, with the numbers set only after costs have been studied? | No hurdle set | Yes | *Fix the numbers now:* simpler, and they may rest on a wrong cost |

**What 2 and 3 mean together.** With both at yes, one minute that cannot be explained or repaired leaves a run that needs it without a headline, and without returns from that day on, apart from days on which it would not have traded. The free second source covers no session of the first window, so nothing can be repaired there with it. Answer 4 is what still describes the later sessions. That is the price of not inventing an outcome.

**One case is known already.** On 12 March 2020 a market-wide halt began at 09:35:44, by an official record. The `E1` order of `A1-exec` and `A2-exec` would have been live, with no price to fill it at. With 2 and 3 as built, their `E1` result for the first window is then **incomplete whatever data you buy**, unless that day's first candle was flat (DEC, H-13). Up to 740 of its 1,795 sessions, about 41%, have no return. `E1` is the result of record for those two files. The paper files, `E0` and `E2` keep a result for that day, so the first simulation (R3) is not touched by it. The times are checked again at R2.

---

## Part 2. Thirteen answers for days with missing data or an exact tie

| # | ID | Question | Built now | DEC recommends | What another answer means |
|---|---|---|---|---|---|
| 7 | H-07 (a) | A past day lacks a value for the 14-day band because of a verified market fact: an early close, a halt, or a minute in which nothing traded. Is that day passed over, and never when the data has a hole? A code file's session whose window has such a hole then counts as unpriced | Yes. The strict version is shown beside it | Yes | *As built:* one hole at a decision minute leaves 14 sessions without a return. *Strict as the default:* after an early close, no band from 13:30 on for 14 sessions. *Pass over data holes too †:* a figure for every day, with the holes hidden. *Use a carried price for a halt or a quiet minute †:* fits neither the code nor a literal reading |
| 8 | H-07 (b) | Must each of the 14 volatility returns of `B2` cover exactly one session? | Yes | Yes | *As built:* one hole in a day's last bar leaves up to 15 `B2` sessions without a return. *Span the missing session, as it is † or scaled †:* the file keeps trading and mixes one-day with two-day returns |
| 9 | H-07 (c) | Strict version only: a position is open and the band cannot be formed. Close it? | Close | Close | *Hold:* no stop check until there is a band again. *Both:* one more trial for each Strategy B file. *Close only when the price is beyond VWAP †:* could apply to `B1-paper` only |
| 10 | H-15 | The opening bar is missing. A zero if the market did not trade, and no return if the data has a hole? | Yes, by cause | By cause | *Never a zero:* stricter. For Strategy A it is certain to matter: by an official record, halts covered opening minutes on 9 and 16 March 2020. With 2 and 3 as built, its paper and `-exec` files then have no headline for the first window |
| 11 | H-16 | Yesterday's last bar is missing, and the evidence shows that nothing traded after the latest bar that exists. Is the price of that bar carried as the close? | Yes, only with evidence | Yes | *Never carry:* no trading the next session, and with 8 at yes no `B2` trade for 15 sessions. *The official daily close †:* a different number, from a source that needs a licence |
| 12 | H-18 | A bar is missing after the entry in a paper file. Carry through a verified halt or a minute without a trade, and give no return across a data hole? | Yes, by cause | By cause | *Read only the bars present †:* always a figure, and it assumes that nothing happened in the hole. *Never carry †:* stricter. If a Strategy A paper file still holds its position when the halt of 12 March 2020 begins, it loses its headline too. With either, 13 and 14 have to be asked again or fall away |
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
3. If every line keeps what is built, no rule has to be rewritten. A line with † or ‡ adds work before the freeze.

F0 authorises no real data. Before the first simulation the data questions H-01 to H-03, H-09 and H-10, written vendor permission, the run zone, your separate approval of the download and the data audit are still needed. They do not wait for F0, and the vendor's answer is the only step that nobody here controls.

## Not on this sheet

| Question | Needed |
|---|---|
| H-01, H-02, H-03, H-04, H-09, H-10 | Before real data, or before the run zone. They can be answered at any time |
| `R2-GAP`: does a gap whose cause is never found stop the data gate? | Before R2 is judged. You may add it to your F0 answers |
| The definitions of hit rate, opening range and overnight gap of an unpriced session, and suspect print | Before the first run. I will put the wording to you separately |
| H-05, H-14, H-11 and H-12 for the `-exec` files, `SSR`, IC-17, IC-74, IC-75, IC-93, and IC-83 and IC-91 for the `-exec` files | Before cost and execution stress (R4) |
| H-08, the numbers, and how many years of live tracking you would commit to | Before the statistics (R7) |
