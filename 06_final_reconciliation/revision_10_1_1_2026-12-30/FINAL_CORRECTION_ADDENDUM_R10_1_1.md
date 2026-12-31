# FINAL_CORRECTION_ADDENDUM_R10_1_1.md

**Revision 10.1.1 of the final reconciliation package.** Prepared 30 December 2026, in answer to your review of the published revision 10.1, commit `c998dd47f84364489d48b6f70a5ae4dcc97f8c21`.

Two passages of this package said more, or something other, than the facts bear out. One read more out of a one-minute bar than a bar shows. The other said that revision 10.1 had not been pushed. Revision 10.1.1 corrects both. **It decides none of the open points.** It changes no trading rule, no fixture row, no assertion and no decision's status.

How to read this file:
- Section 1 says what changed, under two tags: `AC1` and `AC2`. The same tag marks every changed passage inside the final files.
- Section 2 names the points of your review that concern folder 07 only. Section 3 is the list of files.
- Appendix A gives every changed passage, cut from the edit script. "Before" is revision 10.1 as published.
- This file adds to the eleven earlier addenda. Where they differ, this one governs. Revision 10.1 is kept in `revision_10_1_2026-12-29/`. No archive folder was modified. One earlier addendum was, the one of revision 10.1, by the dated note of `AC2` that you asked for.
- File short names: SPEC, VAL, CHECK, DEC, ARCH, DATA, REPORT, CL, as in `FINAL_CHANGELOG.md`.

---

## 1. What changed

| Tag | Revision 10.1 | Revision 10.1.1 | Where |
|---|---|---|---|
| `AC1` | VAL §3 said that in cases 7b and 7c the exit's price is observed after the entry's. SPEC §4.6 said that no B trade enters and exits on one print. A one-minute bar gives four prices and a volume, and not the number of trades. Its open and its close can be one print. The condition of Strategy A, that the entry is inside the stop and the bar reached neither level, stood in full under case 7a only | VAL, SPEC and DEC say what a bar cannot show, and that **no case is evidence of two different prints or of an exit that came after the entry**. The condition of Strategy A stands in full under 7a and 7b, and SPEC and DEC name it. SPEC §2.5 and §2.6 say that a level a bar reached comes before a scheduled exit. The list of tests in VAL §3 names the cases next to 7a, 7b and 7c | VAL §3; SPEC §2.5, §2.6 and §4.6; DEC, after H-18 |
| `AC2` | Section 5 of `FINAL_CORRECTION_ADDENDUM_R10_1.md` said that revision 10.1 had not been pushed. That was so when it was written. The push the same day made it out of date | A dated note in that section names the commit, the commit before it and the words that asked for the push. The sentence now says that it speaks of the time of writing. The file as first published is in the snapshot | `FINAL_CORRECTION_ADDENDUM_R10_1.md` §5 |

Cases 7a, 7b and 7c stay as they were: provisional, let through under exact conditions, and **not approved**. The other reading of each is still open to you (DEC, points IC-83).

---

## 2. What your review raised in folder 07

These points concern the conventions and the programs, not the text of this package. They are answered in `07_synthetic_prototype/reports/`, in the triage log from row T-50 on.

| Point | In one line |
|---|---|
| IC-63, IC-80, IC-92 (AMB-59) | A second source that cannot be used is not read, its volumes included |
| IC-94 (AMB-65) | A label may not be in use, or a defined alternative, and `not_built` at the same time |

---

## 3. Files changed

| File | Passages | Tags | What changed |
|---|---|---|---|
| `FINAL_VALIDATION_PROTOCOL.md` | 6 | `AC1` | §3: cases 7a to 7c in the table, the bullet on what a bar cannot show, and the list of tests |
| `FINAL_STRATEGY_SPEC_REGISTER.md` | 4 | `AC1` | §2.5, §2.6 and §4.6, one or two sentences each |
| `FINAL_USER_DECISIONS.md` | 4 | `AC1` | The two rows of IC-83 under "Points found while the prototype was built" |
| `FINAL_RECONCILIATION_REPORT.md` | 2 | `AC1`, `AC2` | The addendum row |
| `FINAL_CORRECTION_ADDENDUM_R10_1.md` | 1 | `AC2` | §5, the publication record. No head note |
| `FINAL_CHANGELOG.md` | 2 | `AC1`, `AC2` | The bullet for revision 10.1.1 and section AC |
| `FINAL_SUPPORTING_FILES_COMBINED.md` | rebuilt | — | Recompiled from the seven supporting files as they now stand |
| `README.md` (project root) | — | — | Revision 10.1.1 in the tree, the send list and the reading order; the revision 10.1 snapshot |
| `FINAL_CORRECTION_ADDENDUM_R10_1_1.md` | new | — | This file |
| `revision_10_1_2026-12-29/` | new folder | — | The package as it stood at revision 10.1, copied before any edit |
| `FINAL_PREIMPLEMENTATION_CHECKLIST.md`, `FINAL_ARCHITECTURE_AND_THREAT_MODEL.md`, `FINAL_DATA_AND_LICENCE_DECISION.md` | 0 | — | Not edited |

19 passages changed in all, the four notes at the heads of the files included.

---

## 4. What did not change

- Every trading rule. The sentences added to SPEC §2.5, §2.6 and §4.6 say what the rules already did, and what a bar cannot show.
- Every fixture row of VAL §2, and the wording of assertions 1 to 21 of VAL §3.
- The ten open points: the built reading, the other reading and the gate of each.
- The status, the question and the recommended default of H-01 to H-18. All are unanswered.
- The F-B12 confirmation. It is not given.
- The gate tables. S0 is passed, and no other gate is. S1 waits for your review.
- The verdict in REPORT §1: the design is not ready for specification freeze.

---

## 5. What was and was not executed

Executed for this package: a copy of revision 10.1 to its snapshot folder; the text edits, by a script that starts from that snapshot; a rebuild of the combined file, by a script that also reproduces the combined file of revision 10.1; and the check in section 6. The runs of the prototype are recorded in `07_synthetic_prototype/reports/RUN_LOG.md`.

Not executed: nothing was run on real data, and none was read, downloaded or requested. No vendor or broker was contacted. No key was used. No order of any kind was placed. No decision was answered or approved. No gate was passed.

The reviewer of revision 10.1 has not read these corrections. The writer of the text made and checked them. That is not an independent verification.

Publication of earlier revisions: the addenda of revisions 9 and 10 also say that their revision had not been published. That was so when each was written, and those files are not edited. Revision 9 is commit `be8d9b11db4c2cdda24c7557237bf568b08ec65a`, revision 10 is commit `342ab1106f8f1f68b9e5c8fa58ba8629eef9f917`, the prototype of 28 December is commit `dbd4c1b4ff42e92cd90fedf3bc185f55fa991dcf`, and revision 10.1 is commit `c998dd47f84364489d48b6f70a5ae4dcc97f8c21`.

Publication of this revision: this file cannot name the commit that holds it. When it was written, on 30 December 2026, revision 10.1.1 was not in the published repository, whose latest commit was `c998dd47f84364489d48b6f70a5ae4dcc97f8c21`. If you read this in the published repository, it has been pushed since.

---

## 6. Consistency check

A scripted check that the files agree. It is not proof that a rule is right.

| # | Check | Result | What was compared |
|---|---|---|---|
| 1 | Archives and earlier passes untouched | Pass | 187 archived files and earlier addenda compared with the published copy at `c998dd4`. The only difference is the one line the published copy redacts (1 file). Snapshot `revision_10_1_2026-12-29/`: 20 files, each equal to the published one |
| 2 | Scope of the change | Pass | CHECK, ARCH and DATA equal revision 10.1. Lines of revision 10.1 that no longer stand word for word: STRATEGY_SPEC_REGISTER 3, VALIDATION_PROTOCOL 5, USER_DECISIONS 2. The only new tags are AC1 and AC2 |
| 3 | No decision answered | Pass | 18 decision sections, word for word as in revision 10.1 |
| 4 | Fixture rows, assertions and gates | Pass | VAL §2 and the wording of the 21 assertions equal revision 10.1. The gate tables are word for word as before |
| 5 | The ten open points | Pass | Each is in DEC and in the conventions of folder 07, and cases 7a, 7b and 7c are named in VAL, DEC and the conventions. In DEC only the two rows of IC-83 changed, and their columns "alternative" and "needed" did not |
| 6 | Combined file | Pass | It contains the seven supporting files word for word |
| 7 | Publication record | Pass | Of the addendum of revision 10.1, one paragraph changed by its last sentence, and one dated note was added after it. The commit named is the one the published repository holds |
| 8 | Wording and private details | Pass | 22 new or changed lines. None says that a decision or one of the ten points is approved or settled. No e-mail address or local path |

---

## Appendix A. Every changed passage

"Before" is revision 10.1 as published. The revision notes at the heads of the files are not repeated.

### A.1 `FINAL_VALIDATION_PROTOCOL.md` (VAL)

**3. Causality tests and the event ledger**

Before:

> and the trade loses its costs. Any other entry: the open and the close of one bar | Every paper and `-exec` file, at the settings of record too |

After:

> and the trade loses its costs. Any other entry: the open and the close of one bar, which can be one print or two | Every paper and `-exec` file, at the settings of record too |

**3. Causality tests and the event ledger**

Before:

> In Strategy A the condition of 7a on the stop and the target holds here too | The open and the close of one bar | Only under an extended order lifetime |

After:

> In Strategy A the entry is inside the stop, and that bar reached neither the stop nor the target, by the file's own test of each, as in 7a `[AC1]` | The open and the close of one bar, which can be one print or two | Only under an extended order lifetime |

**3. Causality tests and the event ledger**

Before:

> the close of that same bar | The open and the close of one bar | Only under an extended order lifetime. Not in an `-exec` file

After:

> the close of that same bar | The open and the close of one bar, which can be one print or two | Only under an extended order lifetime. Not in an `-exec` file

**3. Causality tests and the event ledger**

Before:

> - In 7b and 7c the exit's price is observed after the entry's, because a bar closes after it opens. The bar stamps cannot show that: `fill_ts` is the start of the bar for both. If the bar holds a single trade, the two prices are one print.

After:

> - **What a bar cannot show `[AC1]`.** In 7b, in 7c, and in 7a after an entry at an open, the two prices are the open and the close of one one-minute bar. A bar gives four prices and a volume. It does not say how many trades the minute held, so the open and the close can be one print or two. `fill_ts` is the start of the bar for both. None of these cases is therefore evidence of two different prints, or of an exit that came after the entry. No program, fixture or test of this package claims that. The second and third sentences of assertion 7 fail for all three cases. Whether the first one holds cannot be tested on bars where the two prices are an open and a close. Revision 10.1 said here that the exit's price is observed after the entry's. That was more than a bar shows. For the same reason, the words "has one print" in fixture row A-21 (§2) describe a bar with four equal prices and say nothing about the number of trades.

**3. Causality tests and the event ledger**

Before:

> a fill one bar before the last; the same gaps under `F-AX3`. Only 7a to 7c may show

After:

> a fill one bar before the last; the same gaps under `F-AX3`; an entry at the stop and one beyond it; a stop, a target or both reached in the entry's bar, or in a later bar with nothing after it; an entry's bar with four equal prices `[AC1]`. Only 7a to 7c may show

### A.2 `FINAL_STRATEGY_SPEC_REGISTER.md` (SPEC)

**2.5 A missing bar at a fill reference `[D3]`**

New, after the unchanged text before it:

>  In Strategy A this is about the scheduled exit only. A stop or a target that the bar reached, and a fill at or beyond the stop, come first (§1.1, §2.3). A one-minute bar does not say how many trades it held. Its open and its close can be one print or two, so neither case shows that the exit was a different print from the entry `[AC1]`.

**2.6 A missing bar while a position is open, or at a decision `[K3]`**

New, after the unchanged text before it:

>  In Strategy A the row is reached only while the position is still open: the entry was inside the stop, and the bar reached neither the stop nor the target (§1.1, §2.3). When the entry was at the bar's open, the bar does not show whether its open and its close are one print or two `[AC1]`.

**4.6 Executable B specifications**

Before:

> and can first be closed at the next decision's fill, 30 minutes later. No B trade enters and exits on one print. A reversal is

After:

> and can first be closed at the next decision's fill, 30 minutes later. Under an extended order lifetime the opening order can fill later than that, and the next decision then follows sooner. No signal exit is priced in the bar of its own entry. A scheduled exit can be: the close of the entry's bar, in cases 7a and 7b of VAL §3, assertion 7. The two prices are then the open and the close of one bar, which can be one print or two (§2.5, §2.6) `[AC1]`. A reversal is

### A.3 `FINAL_USER_DECISIONS.md` (DEC)

**Points found while the prototype was built · NOT APPROVED `[AB1]`**

Before:

> In a Strategy B paper file the entry and the exit are then one print | SPEC §2.6

After:

> In a Strategy B paper file that entered at the close of its decision bar, the entry and the exit are then one print. After an entry at an open, in any file, they are the open and the close of one bar, which can be one print or two `[AC1]` | SPEC §2.6

**Points found while the prototype was built · NOT APPROVED `[AB1]`**

Before:

> SPEC §2.6, flagged `scheduled_exit_carried`; assertion 7 lets it through under exact conditions |

After:

> SPEC §2.6, flagged `scheduled_exit_carried`; assertion 7 lets it through under exact conditions. In Strategy A one of them is that the entry was inside the stop and the bar reached neither the stop nor the target `[AC1]` |

**Points found while the prototype was built · NOT APPROVED `[AB1]`**

Before:

> 7c was found in this review and was not recorded before | The prices as SPEC gives them; assertion 7 lets them through under exact conditions |

After:

> 7c was found in the review of revision 10.1 and was not recorded before. A one-minute bar does not say how many trades it held, so the entry and the exit can be one print or two, and bars cannot tell which `[AC1]` | The prices as SPEC gives them; assertion 7 lets them through under exact conditions, in Strategy A the condition of 7a on the stop and the target among them |

### A.4 `FINAL_RECONCILIATION_REPORT.md` (REPORT)

**1. Verdict**

New, after the unchanged text before it:

> | `FINAL_CORRECTION_ADDENDUM_R10_1_1.md` | Revision 10.1.1, 30 December 2026: what a one-minute bar cannot show in cases 7a to 7c, the exact conditions in every file, and the publication record of revision 10.1; with before and after |

### A.5 `FINAL_CORRECTION_ADDENDUM_R10_1.md` (addendum of revision 10.1)

**5. What was and was not executed**

Before:

> No gate was passed. Revision 10.1 has not been pushed to the published repository.

After:

> No gate was passed. When this file was written, revision 10.1 had not been pushed to the published repository.
>
> **Publication, added on 30 December 2026 by revision 10.1.1 `[AC2]`.** Revision 10.1 was pushed to the published repository on 29 December 2026, after your words "Push revision 10.1". It is commit `c998dd47f84364489d48b6f70a5ae4dcc97f8c21`. The commit before it is `dbd4c1b4ff42e92cd90fedf3bc185f55fa991dcf`. This file went out with the sentence "Revision 10.1 has not been pushed to the published repository", which the push itself made out of date. The push passed no gate and approved nothing. This note, and the first words of the sentence before it, are the only changes to this file since that commit. The file as published then is kept in `revision_10_1_2026-12-29/`.

### A.6 `FINAL_CHANGELOG.md` (CL)

**FINAL_CHANGELOG.md**

Before:

> - **Revision 10.1, 29 December 2026.** Section AB records three corrections

After:

> - **Revision 10.1.1, 30 December 2026.** Section AC records two corrections after your review of the published revision 10.1; the full text is in `FINAL_CORRECTION_ADDENDUM_R10_1_1.md`. Row AB1 is qualified by AC1. No trading rule and no decision status changed.
> - **Revision 10.1, 29 December 2026.** Section AB records three corrections

**Section AC, new**

The section is not repeated here. It is the last one of `FINAL_CHANGELOG.md`.

