# Change log of the Phase 0 pack

| Revision | Date | State |
|---|---|---|
| 1 | 1 January 2027 | Reviewed by you. **Not all recommendations accepted.** Kept unchanged in `revision_1_as_issued_2027-01-01/` |
| 2 | 2 January 2027 | This one. A draft for your review. Records no answer |

**Numbers.** The nineteen F0 questions, lines 20 to 38, entry 39, N-1 to N-10 and T-69 to T-84 keep their numbers. Nothing was renumbered or merged. New are N-11 to N-20, I-1, I-2 and the sub-numbers 39.1 to 39.34 and 16a to 16c, 24a and 24b.

## 1. Withdrawn from revision 1

| Statement or proposal | Where it was | Why |
|---|---|---|
| A source passes if at most 0.5% of sessions stay unexplained | R2-GAP | Arbitrary, and against VAL §8.5 |
| A halted order may be priced from licensed quotes | N-1 | A quote is not a fill |
| Strategy A's executable files can never qualify | Sections 1, 6, 13 | It follows from rules that you can still set |
| The papers' leverage of 4 "does not fit TQQQ or any short" | Sections 1, 11 | A minimum rate was turned into a limit |
| No new short under a restriction, as the result of record | SSR | It treated a price test as a ban and replaced original signals |
| No clean historical test is left | Sections 1, 9 | Too short. Each period supports a different claim |
| A blanket yes to all definitions | Entry 39 | You asked for single decisions |
| Nine warning levels, among them a net Sharpe ratio of 0.5 | Section 9.5 | My own numbers, without a source |
| Alpaca first, Interactive Brokers second | N-4 | Nobody had chosen a broker |
| A decision text with every answer written in | Section 15.1 | It looked like an approval |
| Vendor rows read with a browser's identity | Section 8 | The method was wrong |
| Results from Alpaca data may have to stay private | Section 10.7 | The agreement allows results from which the data cannot be rebuilt |

## 2. Every changed passage

| Tag | What changed | Where | Your point |
|---|---|---|---|
| Ch-01 | Three layers kept apart; new status words | 1, 9.1 | 1, 11 |
| Ch-02 | "Cannot qualify" replaced by a conditional statement | 1, 6.4, 13.4 | 3 |
| Ch-03 | Leverage: replication and deployment apart | 1, 3, 4, 11.2; 35 | 4 |
| Ch-04 | Historical testing plan, with a map of public tests | 1, 9.3 | 6 |
| Ch-05 | No statement that the gate has passed; list of outstanding tests | 2.2, 14.3 | 10 |
| Ch-06 | Jumped stop and target: both readings, with roles | 3; 20 | 2 |
| Ch-07 | Flat candle and missing 09:35 bar kept apart | 6.2; 16 | 2 |
| Ch-08 | Four outcomes defined | 6.2 | 2 |
| Ch-09 | Order caught by a halt: evidence of a fill, validity, venue, first defensible time | 6.3; 30 | 3 |
| Ch-10 | Classes *incomplete* and *inadmissible*; three policies; eight checks | 6.4; 2, N-11 | 3 |
| Ch-11 | What proves a halt; bars inside it; partly halted minutes | 4, 6.5; 24, 25 | 2 |
| Ch-12 | Gap ledger and three findings in place of a percentage | 6.6; 22 | 2 |
| Ch-13 | Scheduled close as intended end only; events apart | 6.7; 23 | 2 |
| Ch-14 | Each definition has its own row, effect and status | Appendix A.6 | 2 |
| Ch-15 | Quiet minute: no return in place of a zero | 19, 28 | 2 |
| Ch-16 | Exit in the entry's own bar and exit at a stale print, executable files: no return | 29, N-14 | 2, 3 |
| Ch-17 | Short selling: five things apart; original signals kept | 3, 11.3; 27 | 5 |
| Ch-18 | Dated fees; no zero-fee baseline | 9.6; N-9 | 7 |
| Ch-19 | Vendors read again; cheaper plans; candidates only | 8 | 8 |
| Ch-20 | Incident, excluded sites | 8.5, 11; incident note | 9 |
| Ch-21 | Warning levels withdrawn | 9.5; 38 | 11 |
| Ch-22 | No broker order | 11.1; N-4 | 8 |
| Ch-23 | Order of work and tests before a freeze | 14.2, 14.3 | 10 |
| Ch-24 | Blank decision sheet | 15 | 11, 12 |
| Ch-25 | Nine items for every entry. In Appendix A the *Previous* and *Revised* items show each change; no other tags are used there | Appendix A | 11 |
| Ch-26 | What the report rests on, rewritten | Appendix B | 9, 12 |
| Ch-27 | New questions N-11 to N-20, I-1, I-2 | Appendix A.5 | 2 to 9 |
| Ch-28 | Hurdle: unit and margin scenario; no number named | 6, 38 | 11 |
| Ch-29 | Which results may be public | 10.7, 8.3 | 8 |
| Ch-30 | Bars, trades and quotes are three needs | 8.1; 34 | 3, 8 |
| Ch-31 | What a sample from 2016 can be compared with, `B0` and `B1` included | 4.2; 1, 33 | 6 |
| Ch-32 | List of short names | 6 | 12 |
| Ch-33 | The five closing items | 16 | 12 |
| Ch-34 | The conditional policy partly reopens an option that the project withdrew, and uses the companion run for a proposal | 6.4; N-11 | 3 |

*In the column "Where", a number with a point is a section of the report; a plain number from 2 to 38 after a semicolon is a line of Appendix A.*

## 3. What did not change

- No answer of yours was recorded. No gate passed.
- No file in folders 01 to 10, no specification, fixture, program, test or hash was touched.
- Test results are the same as in revision 1. **No project test was run for revision 2.**
- Sections 3.1, 3.2, 4 and 5 keep their content, apart from the tagged rows. Section 10 is the earlier design with the changes named above.

## 4. Added facts since revision 1

| Fact | Source |
|---|---|
| FINRA's activity fee rose on 1 January 2022, 2023 and 2024 to $0.000130, $0.000145 and $0.000166 | O-12 |
| The older tick test for short sales ended in July 2007 | O-6 |
| On 16 March 2020 most index stocks had not finished their opening auction when the halt began | O-1 |
| Alpaca's data agreement lets individuals keep and use results from which the data cannot be rebuilt | V-1 |
| Public tests cover most dates after both papers' samples | F-1 to F-11, S-4 |

## 5. Changed after two fresh readers had read the draft

Both read a draft of this revision on 2 January 2027. They are the same kind of model as the author, so this is not an independent verification. The check record lists their points. These corrections could change an answer:

| Where | The draft said | Now |
|---|---|---|
| N-11 | The conditional policy only costs "more rules, and some judgement" | It reopens a withdrawn option and needs changes in six places. Policy 1 needs none |
| 6.4 | One missing session, 12 March 2020 | 9 and 16 March can add more, and then the conditional policy does not help |
| Line 14 | Any halt that lasts to the close | Only a halt that begins inside the last regular minute |
| Lines 7, 8, 19 and 28, N-14 | Some sessions lose their return | With lines 2 and 3, the window also loses its headline |
| Line 5 | Half of the question | Both halves |
| Line 20 | A new setting | It overturns a listed default of the project |
| Line 27 | Two forms, neither of record | `short-kept` is proposed as the result of record |
| Lines 32, 33 | One source to choose | A second licensed source is needed too, and the free one covers none of either sample |
| Lines 1, 33 | A sample from 2016 tests the order counts | It cannot. Only the full sample can |
| Section 15.2 | Several deadlines too late | H-05, N-13 and ten definitions moved forward |
