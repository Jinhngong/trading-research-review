# FINAL_CORRECTION_ADDENDUM_R10_1_3.md

**Revision 10.1.3 of the final reconciliation package.** Prepared 31 December 2026, after the audit of specification version 0.6.2 and your words "Make the corrections".

The audit compared the nineteen specification files with both papers and the authors' code. It found no wrong trading rule. It found 22 things to correct: statements about the sources, choices of this project without a label, gate text, and one check in the engine. This revision makes the first 21 in the text of the package. The last one is in folder 07 only. **It decides none of your open points.** It changes no trading rule, no setting, no fixture row and no assertion.

How to read this file:
- Section 1 says what changed, under three tags: `AD1`, `AD2` and `AD3`. The same tag marks the changed passages inside the final files.
- Section 2 is the part that changes when something is asked or needed. **Please read it even if you skip the rest.**
- Section 3 names what changed in folder 07 only. Section 4 is the list of files.
- Appendix A gives every changed passage, cut from the edit script. "Before" is revision 10.1.1 as published.
- This file adds to the twelve earlier addenda. Where they differ, this one governs. Revision 10.1.1 is kept in `revision_10_1_1_2026-12-30/`. No archive folder and no earlier addendum was modified.
- Revision 10.1.2 changed folder 07 only. There is no addendum with that number.
- File short names: SPEC, VAL, CHECK, DEC, ARCH, DATA, REPORT, CL, as in `FINAL_CHANGELOG.md`. The numbers 1 to 22 are those of section C of `08_independent_audit_v0.6.2/S1_AUDIT_REPORT.md`.

---

## 1. What changed

### `AD1`. Statements about the sources (corrections 1 to 9)

| # | Revision 10.1.1 | Revision 10.1.3 | Where |
|---|---|---|---|
| 1 | The SPY paper does not say what happens when price is above the band and below VWAP | Its text gives one reading (p.9, p.36). Its worked example, Figure 5(b), shows such a point with no new order. Three readings are set out. **None is chosen.** The third, which needs price beyond VWAP to enter, is not registered and not built | SPEC §4.2, §4.4, §4.7; DEC H-06 |
| 2 | How the paper counted trades is unknown | Its figures fit orders and not round trips (an inference, with the arithmetic). Three counts are defined, and orders are set beside the paper's | SPEC §4.7, §6 item 8 |
| 3 | The halt times of March 2020 were not verified | The four times come from an SEC filing. The one of 12 March began before the `E1` order could fill. Under the built settings the headline result of Strategy A's `E1` cell is then incomplete, unless that day's first candle was flat. The check at R2 stays | SPEC §6 item 25; VAL §8.5; DEC H-13; DATA §2; CHECK 2.10 |
| 4 | "Losses capped at −1R" stood against the code alone | The paper's own Figures 3 and 6 show losses beyond −1R. How its backtest priced them stays unresolved | SPEC §1.1, §6 item 23; DEC, "Not decisions" |
| 5 | All figures in the SPY paper's answers are for other samples | Except the monthly table on p.31. It is a comparison for `B2-paper`, with its limit | SPEC §4.7 |
| 6 | A free second source could repair gaps "for an overlap period" | That source reaches back two years. It covers no session of the first window | DATA §2, §3.2; DEC H-02, H-03, H-13, H-15 |
| 7 | The ORB paper's 0.13 was called gross | It is after commission | VAL §8.3 |
| 8 | The 2025 notebook subtracts a risk-free term | It does, and its code sets that rate to 0 | SPEC §1.3; VAL §8.1 |
| 9 | Two counts in the evidence register were old | IC-01 to IC-94, and ten conflicts | Folder 07 |

### `AD2`. Labels and missing facts (corrections 10 to 18)

| # | Now labelled or added | Where |
|---|---|---|
| 10 | As-traded prices are a choice of this project in the paper files: F-A12 and F-B14. A wrong adjustment is on the list of causes of a difference | SPEC §0, §1.1, §1.2, §4.4, §6 item 26; VAL §4 |
| 11 | The fill at the decision bar's close is a choice of this project in the Strategy B paper files, taken from the authors' code: F-B13 | SPEC §4.4 |
| 12 | Every specification file prints where each fixed entry comes from: the source, the code, or this project | Folder 07 |
| 13 | The half-hour stop is the best-supported reading, with its evidence, and not a stated rule | SPEC §4.1 |
| 14 | Both short-sale rules of the `-exec` files are choices of this project, and they are opposite: F-AX7 for Strategy A, F-BX5 for Strategy B. A new question, `SSR`, puts them to you | SPEC §2.3, §4.6, §6 item 5; VAL §1; DEC, after H-18; CHECK 1.13, 4.7 |
| 15 | The SPY paper's lower commission tier | Folder 07 |
| 16 | The 2025 notebook's published results, both notebooks' samples, and the second mode of the 2026 notebook. Where a notebook's own rule and the general convention differ, the notebook's rule governs in its file | SPEC §0, §1.3, §1.4 |
| 17 | The sample dates of the ORB paper, and "1,795 trades" as an inference about sessions | SPEC §1.1 |
| 18 | `R_budget` cannot be compared with the paper's figures under another leverage cap | SPEC §1.5 |

### `AD3`. Gate text (corrections 19 to 21)

See section 2.

---

## 2. What changes in the gates

| # | Before | Now | For you |
|---|---|---|---|
| 19 | H-11 and H-12 were asked before R4. Three files that carry these settings, `B0-paper`, `B1-paper` and `B2-paper`, are frozen and run before that | They are asked at F0 for those three files, and before the second step of F1 for the `-exec` files | Two short questions come earlier. No new gate |
| 20 | VAL asks for each report figure before the first run that reports it. My reporting list in folder 07 was stricter than VAL and held up F1 and R4 for all of them | VAL governs, and says it in one sentence. A definition is fixed before the first run that reports the figure. A report is built before it is issued | **This removes a block that I had written.** The outputs that keep a headline figure off an incomplete result must still exist before the first run on real data. If you prefer the stricter version, say so, and VAL is changed instead |
| 21 | The list of artefacts of R2 left out the calendar, the splits and the dividends. What a gap nobody can explain does to the gate could be read in two ways | The list is complete. The gap is a new question, `R2-GAP` | One question, before R2 is judged. Nothing is built on either answer |

---

## 3. What changed in folder 07 only

| # | Point |
|---|---|
| 9, 12, 15 | The evidence register, the table "Fixed entries" in all nineteen files, and the reading of `B2-paper` |
| 20 | `reports/REPORTING_REQUIREMENTS.md`, section 5: what must exist by when |
| 22 | The engine stops when a file lists an entry level that nobody built. The second program did so already. No file had such a list |

The specification files are now version 0.6.3. The configuration block of each is the one of version 0.6.2, apart from the version and the hashes. Every synthetic test was repeated: `07_synthetic_prototype/reports/RUN_LOG.md`.

---

## 4. Files changed

| File | Passages | Tags | What changed |
|---|---|---|---|
| `FINAL_VALIDATION_PROTOCOL.md` | 12 | `AD1` to `AD3` | §1 (order of approvals, rows F0, F1 and R2), §4, §8.1, §8.3 and §8.5 |
| `FINAL_STRATEGY_SPEC_REGISTER.md` | 31 | `AD1` to `AD3` | §0, §1.1 to §1.5, §2.3, §2.5, §4.1, §4.2, §4.4, §4.6, §4.7 and §6 |
| `FINAL_USER_DECISIONS.md` | 18 | `AD1` to `AD3` | "When each decision is needed", H-02, H-03, H-06, H-11 to H-13, H-15, two of the ten points, two further questions, "Not decisions" |
| `FINAL_RECONCILIATION_REPORT.md` | 2 | — | The addendum row |
| `FINAL_DATA_AND_LICENCE_DECISION.md` | 4 | `AD1` | §2 and §3.2 |
| `FINAL_PREIMPLEMENTATION_CHECKLIST.md` | 8 | `AD1` to `AD3` | Rows 1.5, 1.13, 1.14, 2.10, 4.7, 4.9 and 5.2, and the gate table |
| `FINAL_CHANGELOG.md` | 2 | — | The bullet for revision 10.1.3 and section AD |
| `FINAL_SUPPORTING_FILES_COMBINED.md` | rebuilt | — | Recompiled from the seven supporting files as they now stand |
| `README.md` (project root) | — | — | Revision 10.1.3 in the tree, the send list and the reading order; the revision 10.1.1 snapshot; folder 08 |
| `FINAL_CORRECTION_ADDENDUM_R10_1_3.md` | new | — | This file |
| `revision_10_1_1_2026-12-30/` | new folder | — | The package as it stood at revision 10.1.1, copied before any edit |
| `FINAL_ARCHITECTURE_AND_THREAT_MODEL.md` | 0 | — | Not edited |

77 passages changed in all, the notes at the heads of the files included.

---

## 5. What did not change

- Every trading rule, formula, time, size and cost. The new sentences in SPEC say where a rule comes from, or what a source shows.
- Every fixture row of VAL §2, and assertions 1 to 21 of VAL §3.
- The ten open points: the question and the built reading of each. For two of them the gate changed, with H-11 and H-12.
- The status, the question and the recommended default of H-01 to H-18. All are unanswered.
- The F-B12 confirmation. It is not given.
- The gate tables, except the rows F0, F1 and R2 of VAL §1. S0 is passed, and no other gate is. S1 waits for your acknowledgement.
- The verdict in REPORT §1: the design is not ready for specification freeze.

---

## 6. What was and was not executed

Executed for this package: a copy of revision 10.1.1 to its snapshot folder; the text edits, by a script that starts from that snapshot; a rebuild of the combined file, by a script that also reproduces the combined file of revision 10.1.1; and the check in section 7. The two papers, the authors' published code and an SEC filing were read again for the figures quoted. The runs of the prototype are recorded in `07_synthetic_prototype/reports/RUN_LOG.md`.

Not executed: nothing was run on real data, and none was read, downloaded or requested. No vendor or broker was contacted. No key was used. No order of any kind was placed. No decision was answered or approved. No gate was passed.

**No reviewer has read these corrections.** The writer of the text made and checked them. That is not an independent verification. The audit that asked for them was made by the same kind of model as the author, in separate contexts.

Publication of this revision: this file cannot name the commit that holds it. When it was written, on 31 December 2026, revision 10.1.3 was not in the published repository, whose latest commit was `8c2f53c719df332ccd57b8bbf9f4133a437b57fb`. Neither was the audit report. If you read this in the published repository, the revision has been pushed since. The audit report was not part of that push; it was added on 1 January 2027.

---

## 7. Consistency check

A scripted check that the files agree. It is not proof that a rule is right.

| # | Check | Result | What was compared |
|---|---|---|---|
| 1 | Archives and earlier addenda untouched | Pass | 209 archived files and earlier addenda compared with the published copy at `8c2f53c`. The only difference is the one line the published copy redacts (1 file). Snapshot `revision_10_1_1_2026-12-30/`: 21 files, each equal to the published one |
| 2 | Scope of the change | Pass | ARCH equals revision 10.1.1. Lines of revision 10.1.1 that no longer stand word for word: STRATEGY_SPEC_REGISTER 22, VALIDATION_PROTOCOL 9, USER_DECISIONS 14, PREIMPLEMENTATION_CHECKLIST 6, DATA_AND_LICENCE_DECISION 3. Every changed passage of SPEC, VAL, DEC, DATA and CHECK carries one of the tags AD1 to AD3, or stands next to one |
| 3 | No decision answered | Pass | 18 decision sections. Heading, status, question and recommended default are word for word as in revision 10.1.1 in all of them. Rows of evidence, consequence, alternatives and timing changed in H-02, H-03, H-06, H-11, H-12, H-13, H-15 |
| 4 | Fixture rows, assertions and gates | Pass | VAL §2 (every fixture row) and VAL §3 (the 21 assertions and the list of tests) equal revision 10.1.1 word for word. Of 21 gate rows, three changed as asked: F0, F1 and R2 |
| 5 | Formulas | Pass | The 8 formula blocks of SPEC equal revision 10.1.1 word for word |
| 6 | The ten open points | Pass | Question and built reading are word for word as before. In the rows of IC-75 and of cases 7b and 7c the gate changed, and the second says where the choice also reaches the result of record |
| 7 | New labels and questions | Pass | F-A12, F-AX7, F-B13, F-B14 and F-BX5 are new, and each is defined once. The questions `SSR` and `R2-GAP` stand in DEC, and VAL, SPEC and CHECK point to them |
| 8 | Combined file | Pass | It contains the seven supporting files word for word |
| 9 | Wording and private details | Pass | 105 new or changed lines. None says that a decision or an open point is approved or settled. No e-mail address or local path |
| 10 | Configuration blocks of the specification files | Pass | In 19 of 19 files the block differs from version 0.6.2 only in the version, the revision and the hashes |

---

## Appendix A. Every changed passage

"Before" is revision 10.1.1 as published. The revision notes at the heads of the files are not repeated.

### A.1 `FINAL_VALIDATION_PROTOCOL.md` (VAL)

**1. Gates**

Before:

> H-11, H-12 and H-14 are needed before R4, the first `-exec` run on real data.

After:

> H-14 is needed before R4, the first `-exec` run on real data. So are H-11 and H-12 for the `-exec` files. For `B0-paper`, `B1-paper` and `B2-paper` those two are needed at F0 `[AD3]`: the three files carry `lifetime_rule` and `notrade_record` as open settings, an order of theirs can meet a missing decision bar, and they are frozen and run before R4. Your answers there may be the same as for the `-exec` files or not.

**1. Gates**

Before:

> H-06, H-07, the H-08 structure, H-13, H-15, H-16, H-17, H-18 and the F-B12 confirmation. Where a bullet above says a decision is needed before R3, it is recorded at F0. H-11, H-12 and H-14 are recorded before the second step of F1, which comes before R4.

After:

> H-06, H-07, the H-08 structure, H-13, H-15, H-16, H-17, H-18, the F-B12 confirmation, and H-11 and H-12 for the three Strategy B paper files `[AD3]`. Where a bullet above says a decision is needed before R3, it is recorded at F0. H-14, and H-11 and H-12 for the `-exec` files, are recorded before the second step of F1, which comes before R4. Points IC-75 and IC-83, cases 7b and 7c, join F0 for the three paper files only if you choose a longer order lifetime than `F-AX3` or the setting `nextbar_fill` there. Under the other settings none of the three can occur `[AD3]`.

**1. Gates**

New, after the unchanged text before it:

> - **Two further questions stand after them in DEC `[AD2]` `[AD3]`:** `SSR`, on short sales under a restriction, needed before the second step of F1; and `R2-GAP`, on a gap whose cause is never found, needed before gate R2 is judged. No Phase S gate needs either.
> - **When a definition and a report are needed `[AD3]`.** A figure is defined before the first run that reports it (§8.1). A report is built, and passes its tests on synthetic data, before it is issued. F1 waits for what its row names, and that is no report. Six outputs must exist before any strategy runs on real data: the run log with the trial ledger, the output screening, the comparison of the two sources, the suspect prints of §5, and the unpriced sessions with the label that keeps a headline off an incomplete result. The full list is in section 5 of `07_synthetic_prototype/reports/REPORTING_REQUIREMENTS.md`. R4 waits for the runs that its list of cells names (§5), and for no other.

**1. Gates**

Before:

> H-17 (questions (a) and (b)); H-18; and the separate F-B12 confirmation, given or withheld; in a dated decisions file.

After:

> H-17 (questions (a) and (b)); H-18; H-11 and H-12 for `B0-paper`, `B1-paper` and `B2-paper` `[AD3]`; and the separate F-B12 confirmation, given or withheld; in a dated decisions file.

**1. Gates**

Before:

> in a second step before R4, once H-11, H-12 and H-14 are recorded |

After:

> in a second step before R4, once H-14, and H-11 and H-12 for those files, are recorded `[AD3]` |

**1. Gates**

Before:

> halt records and the gap-class table of SPEC §2.5 `[D3]`, and a recovery attempt

After:

> the exchange calendar with early closes, the split and dividend records `[AD3]`, halt records and the gap-class table of SPEC §2.5 `[D3]`, and a recovery attempt

**1. Gates**

Before:

> an explained gap is still missing (SPEC §2.6) `[K3]` |

After:

> an explained gap is still missing (SPEC §2.6) `[K3]`. Whether a gap whose cause is never found fails this gate, or passes with its session unpriced, is open: question `R2-GAP` in DEC `[AD3]` |

**4. Reconciliation, in place of numeric tolerances**

Before:

> timestamp convention, calendar, corporate action, fill model, spec reading, **unexplained** |

After:

> timestamp convention, calendar, corporate action, price adjustment (the ORB paper does not say whether its prices were split-adjusted: F-A12, SPEC §1.2) `[AD2]`, fill model, spec reading, **unexplained** |

**8.1 Unit and estimators**

Before:

> The ORB notebooks divide by n, and the 2025 one subtracts a risk-free term (SPEC §1.3).

After:

> The ORB notebooks divide by n, and the 2025 one subtracts a risk-free term that it sets to 0 (SPEC §1.3) `[AD1]`.

**8.3 Power**

Before:

> results may be dependent, and the 0.13 is gross and in-sample.

After:

> results may be dependent, and the 0.13 is in-sample and after the paper's commission, which is its only cost (SPEC §1.4) `[AD1]`.

**8.5 Sessions with no recorded return `[J3]` `[K1]`**

Before:

> Their times were not read from an official record, and whether any of them meets this condition is NOT VERIFIED. It is checked at R2 (SPEC §6 item 25). If one does, the `E1` cell of W1 is `incomplete` under this default, and under the default of H-17 the sessions after it are unpriced as well.

After:

> By an official record the one of 12 March 2020 began at 09:35:44 and lasted 15 minutes. That meets this condition, unless that day's first candle was flat (SPEC §6 item 25, with the source) `[AD1]`. The `E1` cell of W1 is then `incomplete` under this default, and under the default of H-17 the later sessions that would trade are unpriced as well. The times are checked again at R2.

### A.2 `FINAL_STRATEGY_SPEC_REGISTER.md` (SPEC)

**0. Conventions**

Before:

> | `O, H, L, C, V` | That bar's open, high, low, close and volume. Prices are as-traded (unadjusted) |

After:

> | `O, H, L, C, V` | That bar's open, high, low, close and volume. Prices are as-traded (unadjusted). For the paper files that is a fill-in, because neither paper says whether its prices were adjusted: F-A12 (§1.1) and F-B14 (§4.4) `[AD2]` |

**0. Conventions**

New, after the unchanged text before it:

> **Which rule wins in a notebook or code file `[AD2]`.** These files follow their source. Where the source handles rows in another way than the rows *Session* and *Opening range* of this table say, the source wins (§1.3, §4.4, §4.10). In the two notebook files the opening range is the first five rows of the day, whatever their clock time, and only `A-nb2026` removes the rows after an early close. In the code files the rows that a vendor reports after an early close are used.

**1.1 `A1-paper` (both target variants)**

Before:

> | F-A10 | Early closes | Calendar close | Paper silent; it traded all 1,795 sessions |

After:

> | F-A10 | Early closes | Calendar close | Paper silent. That it traded on every session is an inference from its count of 1,795, below `[AD2]` |

**1.1 `A1-paper` (both target variants)**

New, after the unchanged text before it:

> | F-A12 | Price adjustment `[AD2]` | As-traded (unadjusted) one-minute bars | Paper silent: its Table 1 (p.6) and the text beside it name the data source and say nothing about splits. Both notebooks ask for unadjusted one-minute bars. Figure 6 (p.12) suggests split-adjusted TQQQ prices (§1.2) |

**1.1 `A1-paper` (both target variants)**

Before:

> How the paper's own backtest priced such a bar is not stated: SOURCE LIMITATION. F-A5 and F-A7 are kept.

After:

> How the paper's own backtest priced such a bar is not stated: SOURCE LIMITATION. Two of its figures bear on the point and do not settle it `[AD1]`. In Figure 3 (QQQ, p.8) 673 days end in a full stop-out, and one day goes to −2R or beyond. By its place on the axis it is about the 1,057th; if the axis counts sessions, that is 16 March 2020. In Figure 6 (TQQQ, p.12) one day is at about −1.5R, about 24 December 2019. No gain in either figure is above 10R. One such day in each figure rules out an exit exactly at the level on every trade. An overshoot of a cent or two is smaller than one pixel, so the figures do not confirm F-A5 either. (Measured on the rendered pages: INFERENCE.) F-A5 and F-A7 are kept.

**1.1 `A1-paper` (both target variants)**

New, after the unchanged text before it:

>  A run of the stated rules should show fewer trades. A first candle that closes where it opened opens no position (p.5), and halts covered opening minutes on 9 and 16 March 2020 (§6 item 25). A small shortfall is expected and is not an error `[AD2]`.

**1.2 `A2-paper` (both target variants)**

Before:

> The 4× cap is kept because the paper used it. As-traded prices; splits handled through a corporate-action table

After:

> The 4× cap is kept because the paper used it. As-traded prices (FILL-IN F-A12 `[AD2]`); splits handled through a corporate-action table

**1.2 `A2-paper` (both target variants)**

New, after the unchanged text before it:

> **A possible cause of a difference `[AD2]`.** The paper does not say which TQQQ prices it used. In its Figure 6 (p.12) the full stop-outs run past −1R by more in 2016 than in later years. A commission fixed in dollars a share has that effect when the share price is low, which is what split-adjusted TQQQ prices of 2016 are. That is an INFERENCE from a figure, and nothing was run to test it. If it is right, a run on as-traded prices pays less commission in the early years and could end up to about a fifth higher than the paper's result (rough estimate). VAL §4 lists it among the causes. F-A12 is kept.

**1.3 `A-nb2025` and `A-nb2026` — as coded (DIRECT)**

Before:

> The 2025 notebook subtracts a risk-free term first; the 2026 notebook does not.

After:

> The 2025 notebook subtracts a risk-free term first and sets that rate to 0, so its figure is what it would be without the term `[AD1]`. The 2026 notebook has no such term.

**1.3 `A-nb2025` and `A-nb2026` — as coded (DIRECT)**

New, after the unchanged text before it:

> - *Samples, vendors and a second mode `[AD2]`.* The 2025 notebook runs from 1 January 2016 to 21 February 2025 on Polygon bars, the 2026 notebook from 1 January 2016 to 20 April 2026 on Alpaca bars. The 2026 notebook also runs a second mode: a stop of 5% of the 14-day average true range, and no target (cell 16). `A-nb2026` covers the first mode only, with the stop at the end of the opening range and the target at ten times its distance. A curve or a table of the second mode is not a target for it.

**1.4 Replication targets (AUTHOR)**

New, after the unchanged text before it:

> **The 2025 notebook's own published results `[AD2]`** (AUTHOR; read from the saved copy of its article page). They are the only published figures for `A-nb2025`: 1 January 2016 to 21 February 2025, Polygon bars, no target.
>
> | Final equity from $25,000 | Total return | Return a year | Volatility | Sharpe ratio | Maximum drawdown |
> |---|---|---|---|---|---|
> | $606,941.49 | 2,327.77% | 41.90% | 39.90% | 1.067 | −37.09% |
>
> | Year | 2016 | 2017 | 2018 | 2019 | 2020 | 2021 | 2022 | 2023 | 2024 | 2025, to 21 February |
> |---|---|---|---|---|---|---|---|---|---|---|
> | Return, % | 92.20 | 11.55 | 89.84 | 50.16 | 12.85 | 44.14 | 32.63 | 13.12 | 33.16 | 22.23 |
>
> Only the returns of 2016 to 2022 lie wholly inside window W1, which ends on 17 February 2023. The totals do not. Those seven years compound to about 1,219% (my multiplication of rounded figures).

**1.5 Two R units**

New, after the unchanged text before it:

>  The cap changes `R_budget`: where it binds, the position is smaller than 1% of equity at risk, and so are the gain and the loss in this unit. A mean in `R_budget` from an `-exec` file, whose cap differs from the paper's 4, is therefore not comparable with the paper's 0.13 and 0.18 `[AD2]`.

**2.3 Sizing and order rules (`A1-exec`; `A2-exec` repeats them on TQQQ)**

Before:

> **Short side.** Sessions under a short-sale price restriction are flagged from a rule fixed before the run

After:

> **Short side.** This rule is a choice of this project (FILL-IN F-AX7 `[AD2]`): the paper trades both sides (pp.4, 8) and says nothing about restrictions. Strategy B has the opposite default (F-BX5, §4.6). Neither choice has been put to you before; the question is `SSR` in DEC. Sessions under a short-sale price restriction are flagged from a rule fixed before the run

**4.1 Shared definitions**

Before:

> - Stops are checked only at decisions (p.9; all code). The p.13 wording "as soon as" is not implemented anywhere.

After:

> - Stops are checked only at decisions. This is the best-supported reading of the paper and not a settled fact `[AD2]`. For it: p.9 says that stop losses too can be triggered only at the half hours, though it says so of the base version; the worked examples exit at 14:00 and at 13:00 (pp.12, 13); in Figure 5(b) the price crosses VWAP some minutes before 13:00 and the sale is at 13:00; both listings do the same. Against it: the words "as soon as" on p.13. No file implements those words. A continuous stop would be a new hypothesis (§0.2).

**4.2 Position rules**

Before:

> The order of steps and the no-same-decision re-entry are FILL-IN F-B4. The paper does not say what happens when price is above the band but below VWAP; under this fill-in the position alternates between long and flat every half hour while that persists. The count of such decisions is reported. `B1-code` never enters in that state.

After:

> The order of steps and the no-same-decision re-entry are FILL-IN F-B4.
>
> **Price beyond the band and on the wrong side of VWAP `[AD1]`.** Until revision 10.1.3 this register said that the paper does not cover the case. It does, and its words and one of its figures point to different rules. The words describe entry on the band alone (p.9, and again p.36). Figure 5(b) (p.13; SPY, 20 January 2022) shows the case itself. At 13:30 the price, about 455.6, is above the upper band, about 455.2, and below VWAP, about 456.6. The figure shows no new order, and the text calls the day a break-even trade. The levels are read off the rendered figure. The paper does not explain why no order follows. For a flat position in that state there are three readings:
>
> | Reading | At 13:30 | The words, pp.9 and 36 | Figure 5(b) | Public listings | State |
> |---|---|---|---|---|---|
> | Entry on the band alone, with F-B4: `B1-paper`, `B2-paper`, `.text` | Buys, and sells at the next decision | Fits | Does not fit | Neither | Built. H-06 is open |
> | Entry beyond the band and beyond VWAP: `B1-code`, `B2-code`, `.code` | No order | Does not fit | Fits | Both | Built. H-06 is open |
> | No new entry on a side after a stop-out there until the price has been back inside the Noise Area | No order | Fits | Fits | Neither | Unregistered, not built, no fixture |
>
> `B1-paper` stays the first reading. Under it the position alternates between long and flat every half hour while the state persists. The count of such decisions is reported. `B1-code` never enters in that state. No reading is chosen here. The question is H-06.

**4.4 Paper against code, point by point**

Before:

> | Fill | `p[τ]`, the decision bar's own close | Same |

After:

> | Fill | `p[τ]`, the decision bar's own close (FILL-IN F-B13, from the listings). The paper states no fill price for its backtest, and measures its own test orders against the open of minute HH:MM (p.25) `[AD2]` | Same |

**4.4 Paper against code, point by point**

Before:

> | F-B4 | Order of operations in `B1-paper` | Exit check first; no same-direction re-entry at that decision |

After:

> | F-B4 | Order of operations in `B1-paper` | Exit check first; no same-direction re-entry at that decision. What the paper shows for a price beyond the band and on the wrong side of VWAP is in §4.2 `[AD1]` |

**4.4 Paper against code, point by point**

Before:

> | F-BX3 | A code file's literal result when one of its inputs is unknown |

After:

> | F-B13 | Paper files: the fill price `[AD2]` | The decision bar's own close, as in both listings. The paper states none. The difference from the open of the next bar has no known sign |
> | F-B14 | Paper files: price adjustment `[AD2]` | As-traded (unadjusted) bars. The paper does not say whether its prices were adjusted. Both listings ask for unadjusted bars |
> | F-BX3 | A code file's literal result when one of its inputs is unknown |

**4.4 Paper against code, point by point**

New, after the unchanged text before it:

> | F-BX5 | `-exec` files: a known short-sale restriction `[AD2]` | Short orders are sent, and the restriction flag has no effect (IC-35 in folder 07). Strategy A has the opposite default, F-AX7 (§2.3). Question `SSR` in DEC |

**4.6 Executable B specifications**

New, after the unchanged text before it:

>  A short order is sent also while a short-sale restriction is in force. That is a choice of this project (FILL-IN F-BX5) and the opposite of Strategy A's default (F-AX7, §2.3). The question is `SSR` in DEC `[AD2]`.

**4.7 Replication targets (AUTHOR; Tables 1–4)**

Before:

> How the paper counted a reversal is unknown; both conventions are reported.

After:

> **What the paper's "trades" count `[AD1]`.** Almost certainly orders, and not round trips (INFERENCE; the paper does not say it). The paper traded on 2,620 days (Tables 5 and 6, pp.19–21), so 5,494 is 2.1 a day. `B0` can leave a position only by a reversal or at the close, so 2.1 a day fits one order in, one order out and now and then a reversal. As round trips it would need more than one full crossing of the Noise Area on an average day. Both listings count orders: every change of the position, the final exit included. A row of `trades` in this package is a round trip and stands for two orders. Beside 5,494 or 7,668 a correct run would show about half in round trips. Orders are therefore reported beside round trips, and the paper's figures are compared with the orders.
>
> How the paper counted a reversal is unknown; both conventions are reported.

**4.7 Replication targets (AUTHOR; Tables 1–4)**

New, after the unchanged text before it:

>  Figure 5(b) is further evidence of the same kind, for one day (§4.2) `[AD1]`.

**4.7 Replication targets (AUTHOR; Tables 1–4)**

Before:

> Figures the paper gives in its answers to readers' questions are for other samples and are not targets.

After:

> Figures the paper gives in its answers to readers' questions are for other samples and are not targets, with one exception `[AD1]`.
>
> **The monthly table on p.31 `[AD1]`.** It gives the monthly returns of the strategy for May 2007 to April 2024, which is the paper's own sample. It is a comparison for `B2-paper`, and the only published one for a run that starts in 2016: the 100 months from January 2016 to April 2024 compound to about 359% (my calculation from rounded figures). It has a limit. All 204 months compound to about 2,010%, against the 1,985% of Table 3, which is more than rounding would normally explain. On the same page the paper's own 14-day setting has a total return of 2,108% and a Sharpe ratio of 1.35, where Table 3 gives 1,985% and 1.33. The answers may therefore rest on a slightly different run. `B0` and `B1` have no such table.

**6. Unresolved before any spec can be frozen**

Before:

> | Unknown; both conventions reported. What the ORB notebooks compute is in §1.3.

After:

> | Unknown; both conventions reported. The SPY paper's trade counts are almost certainly counts of orders (§4.7) `[AD1]`. What the ORB notebooks compute is in §1.3.

**6. Unresolved before any spec can be frozen**

New, after the unchanged text before it:

>  For the three Strategy B paper files the first two choices of item 12 are needed at F0 as well (VAL §1) `[AD3]`. Items 26 and 27 do not block Phase S; item 26 is a replication finding at R3, and item 27 is needed before gate R2 is judged `[AD2]` `[AD3]`.

**6. Unresolved before any spec can be frozen**

Before:

> | 5 | Short-sale restriction rule and locate assumption | Rule text confirmation; broker |

After:

> | 5 | Short-sale restriction rule and locate assumption | Rule text confirmation; broker; and your answer to question `SSR` in DEC. Both default rules are choices of this project, F-AX7 and F-BX5 `[AD2]` |

**6. Unresolved before any spec can be frozen**

Before:

> | Your decisions H-11, H-12 and H-13. None is approved |

After:

> | Your decisions H-11, H-12 and H-13. None is approved. H-11 and H-12 are asked at F0 for `B0-paper`, `B1-paper` and `B2-paper` (VAL §1) `[AD3]` |

**6. Unresolved before any spec can be frozen**

Before:

> | SOURCE LIMITATION. Not resolvable from the documents held. Reported as replication findings at R3 |

After:

> | SOURCE LIMITATION. Not resolvable from the documents held. Figures 3 and 6 of the ORB paper each show one loss well beyond −1R; what they can and cannot show is in §1.1 `[AD1]`. Reported as replication findings at R3 |

**6. Unresolved before any spec can be frozen**

Before:

> | Dates and times not read from an official record: NOT VERIFIED. Checked at R2 against the halt source of item 9. If one does, the `E1` cell of W1 is `incomplete` under the default of H-13, whatever the data quality (VAL §8.5) |

After:

> | **One does, unless that day's first candle was flat `[AD1]`.** Four market-wide halts of 15 minutes, from an official record (SEC release 34-92428, the exchange's filing SR-NYSE-2021-40 of 16 July 2021, <https://sec.gov/files/rules/sro/nyse/2021/34-92428.pdf>, pp.6–8; DIRECT): 9 March 2020 from 09:34:13, 12 March from 09:35:44, 16 March from 09:30:01, 18 March from 12:56:17. The built rules were tried on synthetic bars with halts at those times. Both programs gave equal results. **12 March:** the `E1` order of `A1-exec` is live and no bar prints in its minute, so the session is `execution_unobservable`, and through H-17 every later session that would trade is unpriced: up to 740 of the 1,795 sessions, about 41%. The `E1` cell of W1 is then `incomplete` under the default of H-13, whatever the data quality (VAL §8.5). `E0` and `A1-paper` are priced, with the position carried through the halt. `E2` sends no order and is a zero. **9 and 16 March:** the halt covers an opening bar or the decision, and `A1-paper` and `A1-exec` at all three levels record a zero. The notebook files read the rows present. The six Strategy B files that were tried keep a result on all four days. The times are checked again at R2 against the halt source of item 9 |
> | 26 | Whether the ORB paper used split-adjusted TQQQ prices (F-A12), §1.2 `[AD2]` | SOURCE LIMITATION. The paper is silent. A possible cause of a difference, reported as a replication finding at R3 |
> | 27 | What gate R2 does with a gap in a regular session whose cause is never found: stop, or pass with that session unpriced `[AD3]` | Your answer to question `R2-GAP` in DEC. Needed before gate R2 is judged |

**2.5 A missing bar at a fill reference `[D3]`**

New, after the unchanged text before it:

>  What gate R2 does with a gap whose cause is never found is not settled here: question `R2-GAP` in DEC `[AD3]`.

### A.3 `FINAL_USER_DECISIONS.md` (DEC)

**Order of consequence**

Before:

> F0 also needs H-13, H-15, H-16, H-18 and the F-B12 confirmation, which the rows below name as well `[AA2]` |

After:

> F0 also needs H-13, H-15, H-16, H-18 and the F-B12 confirmation, which the rows below name as well `[AA2]`, and H-11 and H-12 for `B0-paper`, `B1-paper` and `B2-paper` `[AD3]` |

**Order of consequence**

Before:

> They are listed after H-18 |

After:

> They are listed after H-18. For `B0-paper`, `B1-paper` and `B2-paper`, IC-75 and cases 7b and 7c of IC-83 move to F0 if you choose a longer order lifetime or a next-bar price there `[AD3]`. Of the two further questions after them, `SSR` is needed at the second step of F1 and `R2-GAP` before gate R2 `[AD2]` `[AD3]` |

**Order of consequence**

Before:

> | H-13, H-15, H-16, H-18. In Phase S, H-15, H-16 and H-18 are declared parameters

After:

> | H-13, H-15, H-16, H-18; and H-11 and H-12 for the three Strategy B paper files `[AD3]`. In Phase S, H-15, H-16 and H-18 are declared parameters

**Order of consequence**

Before:

> | H-11, H-12, H-14. In Phase S, H-11 and H-12 are declared parameters

After:

> | H-11 and H-12 for the `-exec` files, and H-14 `[AD3]`. In Phase S, H-11 and H-12 are declared parameters

**H-02 — Primary source for Strategy A (QQQ, TQQQ; 2016 onward) · USER DECISION**

New, after the unchanged text before it:

> | Added in revision 10.1.3 `[AD1]` | The free second source of the data plan (`FINAL_DATA_AND_LICENCE_DECISION.md` §3.2) reaches back two years from the day of the request, so to about December 2024. The first window of Strategy A ends on 17 February 2023. That source therefore covers no session of it and cannot repair a gap there. On the free route, a missing bar that a file needs stays missing |

**H-03 — Strategy B history · USER DECISION**

New, after the unchanged text before it:

> | Added in revision 10.1.3 `[AD1]` | The free second source of the data plan (`FINAL_DATA_AND_LICENCE_DECISION.md` §3.2) reaches back two years from the day of the request, so to about December 2024. The first window of Strategy B ends in April 2024, so that source covers no session of it either. One table of the paper does fit a start in 2016: the monthly returns on its p.31, for `B2` only and with a limit (`FINAL_STRATEGY_SPEC_REGISTER.md` §4.7) |

**H-06 — Which Strategy B signal is evaluated · NOT APPROVED**

Before:

> Both are fully specified (`B1-exec.text`, `B1-exec.code`) |

After:

> Both are fully specified (`B1-exec.text`, `B1-exec.code`). One figure of the paper bears on the choice `[AD1]`. In Figure 5(b) (p.13; 20 January 2022, 13:30) the price is above the upper band and below VWAP, and no new order is shown. That fits the code and not the paper's words (pp.9, 36). It is one day, and the paper does not explain it (`FINAL_STRATEGY_SPEC_REGISTER.md` §4.2) |

**H-06 — Which Strategy B signal is evaluated · NOT APPROVED**

Before:

> | Alternatives | One only: saves a trial and requires choosing without evidence |

After:

> | Alternatives | One only: saves a trial. The evidence now on record points both ways: the words of the paper to `.text`, its Figure 5(b) and both listings to `.code` `[AD1]`. A third reading fits the words and the figure and is in neither listing: after a stop-out, no new entry on that side until the price has been back inside the Noise Area. It is unregistered, it is not built, and it has no fixture. Choosing it means a new rule and new fixtures first `[AD1]` |

**H-11 — Order lifetime when a fill-reference bar is missing (F-AX3) · NOT APPROVED**

Before:

> | Needed before R4. In Phase S it is the declared parameter `lifetime_rule`,

After:

> | Needed before R4 for the `-exec` files, and at F0 for `B0-paper`, `B1-paper` and `B2-paper`, which carry the setting too and are frozen and run before R4 `[AD3]`. In Phase S it is the declared parameter `lifetime_rule`,

**H-12 — Result of record for a verified no-trade minute · NOT APPROVED**

Before:

> | Needed before R4. In Phase S it is the declared parameter `notrade_record`:

After:

> | Needed before R4 for the `-exec` files, and at F0 for `B0-paper`, `B1-paper` and `B2-paper`, which carry the setting too and are frozen and run before R4 `[AD3]`. In Phase S it is the declared parameter `notrade_record`:

**H-13 — Sessions with no recorded return · NOT APPROVED**

Before:

> which the data plan has only for an overlap period (`FINAL_DATA_AND_LICENCE_DECISION.md` §2) |

After:

> which the data plan has only for an overlap period (`FINAL_DATA_AND_LICENCE_DECISION.md` §2). The free one covers no session of the first window of either strategy (H-02, H-03) `[AD1]` |

**H-13 — Sessions with no recorded return · NOT APPROVED**

Before:

> Whether a halt in the sample does this is NOT VERIFIED and is checked at R2. If one does, the `E1` cell of W1 is incomplete under this default, and under the default of H-17 so is the rest of that run `[Z4]` |

After:

> One halt in the sample does this, unless that day's first candle was flat: the one of 12 March 2020, from 09:35:44 for 15 minutes, by an official record (`FINAL_STRATEGY_SPEC_REGISTER.md` §6 item 25) `[AD1]`. The `E1` cell of W1 is then incomplete under this default. Under the default of H-17 every later session of that run that would trade is unpriced too: up to 740 of the 1,795 sessions, about 41%. `E0`, `E2` and the paper files keep a result for that day. The times are checked again at R2 `[Z4]` |

**H-15 — How a day with a missing opening bar is recorded (F-AX5, F-BX2) · NOT APPROVED**

Before:

> Recovery needs a second source, which the data plan has for an overlap period only |

After:

> Recovery needs a second source, which the data plan has for an overlap period only. The free one covers no session of the first window of either strategy (H-02, H-03) `[AD1]` |

**Points found while the prototype was built · NOT APPROVED `[AB1]`**

Before:

> | Unpriced | A zero, by the principle of SPEC §2.7 | Second step of F1, with H-11 and H-12 |

After:

> | Unpriced | A zero, by the principle of SPEC §2.7 | Second step of F1, with H-11 and H-12. For `B0-paper`, `B1-paper` and `B2-paper`: at F0, if you choose `SG-nextbar` or `nextbar_fill` there `[AD3]` |

**Points found while the prototype was built · NOT APPROVED `[AB1]`**

Before:

> or no recorded return. It changes sensitivity runs only | Second step of F1, with H-11 and H-12 |

After:

> or no recorded return. It changes sensitivity runs, and the result of record where `notrade_record` is `nextbar_fill` `[AD3]` | Second step of F1, with H-11 and H-12. For `B0-paper`, `B1-paper` and `B2-paper`: at F0, if you choose a longer order lifetime than `F-AX3` or `nextbar_fill` there `[AD3]` |

**Points found while the prototype was built · NOT APPROVED `[AB1]`**

Before:

> ---
>
> ## Not decisions — settled unless you object

After:

> ### Two further questions · NOT APPROVED `[AD2]` `[AD3]`
>
> The audit of specification version 0.6.2 found two choices that no earlier file had put to you. Neither is a conflict between two passages, so they stand apart from the ten points above. Neither is H-numbered. **Nothing is decided here.**
>
> | Question | What stands now | The choices, and what each changes | Needed |
> |---|---|---|---|
> | `SSR`. While a short-sale restriction is in force, may a strategy open a short? | Strategy A, `-exec` files: no short entry that session, a zero (F-AX7, SPEC §2.3). Strategy B, `-exec` files: short orders are sent, and the restriction has no effect (F-BX5, SPEC §4.6; IC-35). Both are choices of this project. The papers trade both sides and do not mention restrictions, and the paper, notebook and code files follow them | (a) Keep the two rules, and report them as two different rules. (b) One rule for both strategies. (c) Show both results. For (b) and (c) a part is not built: the short entry taken under a restriction in Strategy A, and the short left out in Strategy B. The US rule limits the price of a short sale and does not forbid it (17 CFR 242.201). Restrictions fall on days of large moves. Which way the choice moves a result is not known | Second step of F1 |
> | `R2-GAP`. A gap in a regular session whose cause is never found: does it stop gate R2, or does the gate pass with that session unpriced? | Not settled. VAL §1, row R2, asks for no unexplained gap. SPEC §2.5 treats a bar whose absence nobody can explain as a data gap, which is never priced | (a) It stops the gate, and the first run waits for a better source. (b) The gate passes, the gap is listed, and every file that reads the missing bar has no recorded return for that session. Under the default of H-13 its evaluation is then incomplete | Before gate R2 is judged. It can be answered with the F0 decisions |
>
> ---
>
> ## Not decisions — settled unless you object

**Not decisions — settled unless you object**

New, after the unchanged text before it:

>  Figures 3 and 6 of that paper each show one loss well beyond −1R, and neither confirms the rule (SPEC §1.1) `[AD1]`.

### A.4 `FINAL_RECONCILIATION_REPORT.md` (REPORT)

**1. Verdict**

New, after the unchanged text before it:

> | `FINAL_CORRECTION_ADDENDUM_R10_1_3.md` | Revision 10.1.3, 31 December 2026: the corrections of the audit of specification version 0.6.2. Statements about both papers and the March 2020 halts, labels of this project's own choices, and the text of the gates; two further questions for you; with before and after |

### A.5 `FINAL_DATA_AND_LICENCE_DECISION.md` (DATA)

**2. What the project needs from a source**

New, after the unchanged text before it:

>  **The free source of §3.2 covers no session of the first window W1 `[AD1]`:** it reaches back to about December 2024, and W1 ends on 17 February 2023 for Strategy A and in April 2024 for Strategy B. It cannot recover any gap in either.

**2. What the project needs from a source**

Before:

> | An official source giving start and resumption times. Not yet identified or read `[D3]` |

After:

> | An official source giving start and resumption times. For the four market-wide halts of March 2020 one is read: SEC release 34-92428 (SPEC §6 item 25) `[AD1]`. For every other halt: not yet identified or read `[D3]` |

**3.2 A free second source for the overlap**

New, after the unchanged text before it:

>  Two years back from December 2026 is December 2024, after the end of the first window of both strategies. It cannot repair a missing bar there `[AD1]`.

### A.6 `FINAL_PREIMPLEMENTATION_CHECKLIST.md` (CHECK)

**Stage 1 — Decisions that unblock synthetic work `[C4]`**

Before:

> Five are needed at F0 and the others before the second step of F1. No Phase S gate waits for them `[AB1]` | You | — |

After:

> Five are needed at F0 and the others before the second step of F1. No Phase S gate waits for them `[AB1]`. The two further questions after them: `SSR` before the second step of F1, `R2-GAP` before item 5.2 is judged `[AD2]` `[AD3]` | You | — |
> | 1.14 | Answer H-11 and H-12 for `B0-paper`, `B1-paper` and `B2-paper`, which carry both settings and are frozen before R3 `[AD3]` | You | — |

**Stage 1 — Decisions that unblock synthetic work `[C4]`**

Before:

> | 1.5 | Record the answers to 1.1–1.3 and 1.7, and to item 4.10, in a dated decisions file

After:

> | 1.5 | Record the answers to 1.1–1.3, 1.7 and 1.14 `[AD3]`, and to item 4.10, in a dated decisions file

**Stage 1 — Decisions that unblock synthetic work `[C4]`**

Before:

> | Assistant | 1.1–1.3, 1.7, 4.10 |

After:

> | Assistant | 1.1–1.3, 1.7, 1.14, 4.10 |

**Stage 2 — Letters you may send in parallel (no data, no purchase)**

Before:

> and of the official record of market-wide halts (SPEC §6 item 25), and read their terms `[Z5]` |

After:

> and of the official record of market-wide halts (SPEC §6 item 25), and read their terms `[Z5]`. For the four halts of March 2020 the record is read `[AD1]` |

**Stage 4 — Blocked by written answers or by your decisions**

Before:

> | 4.7 | Fix the short-sale restriction rule and locate assumption | — | Broker for the locate part |

After:

> | 4.7 | Fix the short-sale restriction rule and locate assumption. The rule is question `SSR` in DEC `[AD2]` | — | You for the rule; Broker for the locate part |

**Stage 4 — Blocked by written answers or by your decisions**

Before:

> | 4.9 | Answer H-11, H-12 and H-14: order lifetime,

After:

> | 4.9 | Answer H-11 and H-12 for the `-exec` files, and H-14 `[AD3]`: order lifetime,

**Stage 5 — Real data, inside the run zone only (Phase R)**

Before:

> | R2 | 5.1, 2.8, 2.9, 2.10 `[Z5]` |

After:

> | R2 | 5.1, 2.7 to 2.10 `[Z5]` `[AD3]`; the answer to `R2-GAP` before the gate is judged `[AD3]` |

### A.7 `FINAL_CHANGELOG.md` (CL)

**FINAL_CHANGELOG.md**

Before:

> - **Revision 10.1.1, 30 December 2026.** Section AC records two corrections

After:

> - **Revision 10.1.3, 31 December 2026.** Section AD records the corrections that the audit of specification version 0.6.2 led to; the full text is in `FINAL_CORRECTION_ADDENDUM_R10_1_3.md`. Rows Z2, Z3, Z4 and AA2 are qualified by AD1 to AD3. No trading rule and no decision status changed. Revision 10.1.2 changed `07_synthetic_prototype/` only.
> - **Revision 10.1.1, 30 December 2026.** Section AC records two corrections

**Section AD, new**

The section is not repeated here. It is the last one of `FINAL_CHANGELOG.md`.

