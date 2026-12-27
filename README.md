# Trading Research — folder index

Research and design review only. This folder contains no code, no market data and no results of any backtest.

**Published copy.** This repository mirrors a local working folder so the documents can be sent for independent review. Two things differ from the local folder: the two SSRN PDFs and the two video transcripts in `01_source_material/` are not included (see the note in that folder for links), and one personal detail was removed from one input file. Everything else is word for word. Nothing here is investment advice.

Folders are numbered in the order the work happened. Organised 26 December 2026; file contents were not changed by the move. Folders 05 and 06 were added the same day by the final reconciliation. On 27 December a correction addendum was added to folder 06 and the affected final files were revised in place.

## Layout

```
Trading Research/
├── README.md                          this index
├── 01_source_material/                what the review was based on
│   ├── ssrn-4416622.pdf               ORB paper (QQQ / TQQQ opening range breakout)
│   ├── ssrn-4824172.pdf               SPY paper (Noise Area intraday momentum)
│   ├── [English (auto-generated)] I Hate That I Couldn't Break This Day Trading Strategy [DownSub.com].txt
│   ├── [English (auto-generated)] The Only Day Trading Strategy I Couldn't Break [DownSub.com].txt
│   └── quant_research_design_review.md   original design brief
├── 02_medium_review/                  first pass
│   ├── DECISION_REVIEW_REPORT.md      main report
│   ├── SUPPORTING_FILES_COMBINED.md   the eight supporting files in one document
│   └── supporting/                    the same eight files individually
├── 03_second_pass_inputs/             what the second pass was asked to check
│   ├── FABLE_HIGH_SECOND_PASS_PROMPT.md
│   ├── CHATGPT_AUDIT_OF_MEDIUM_REVIEW.md
│   └── GOOGLE_RESEARCH_SUMMARY_FOR_AUDIT.md
├── 04_high_second_pass/               second pass
│   ├── HIGH_SECOND_PASS_AUDIT.md      main audit and correction matrix
│   ├── HIGH_SUPPORTING_FILES_COMBINED.md   the six supporting files in one document
│   └── supporting/                    the same six files individually
├── 05_final_reconciliation_inputs/    what the final reconciliation was asked to resolve
│   ├── CLAUDE_FINAL_RECONCILIATION_PROMPT.md
│   └── high_results_reconciliation_review.md
└── 06_final_reconciliation/           final reconciliation before implementation (revision 9)
    ├── FINAL_RECONCILIATION_REPORT.md       main report and issue register
    ├── FINAL_CORRECTION_ADDENDUM.md         27 Dec, revision 1: five corrections, with every revised passage
    ├── FINAL_CORRECTION_ADDENDUM_R2.md      27 Dec, revision 2: four further corrections and a consistency check
    ├── FINAL_CORRECTION_ADDENDUM_R3.md      27 Dec, revision 3: four final corrections, consistency check, pending decisions
    ├── FINAL_CORRECTION_ADDENDUM_R4.md      27 Dec, revision 4: four narrow corrections, consistency check, what awaits approval
    ├── FINAL_CORRECTION_ADDENDUM_R5.md      27 Dec, revision 5: two specification gaps closed, fixtures, consistency check, remaining decisions
    ├── FINAL_CORRECTION_ADDENDUM_R6.md      27 Dec, revision 6: Strategy B window rules, warm-up dates, one correction, fixtures, consistency check
    ├── FINAL_CORRECTION_ADDENDUM_R7.md      27 Dec, revision 7: B2 volatility window, open position under W-strict, equity after an unpriced session, index table
    ├── FINAL_CORRECTION_ADDENDUM_R8.md      27 Dec, revision 8: code-file equity for processed, skipped and absent sessions; the variance statement
    ├── FINAL_CORRECTION_ADDENDUM_R9.md      28 Dec, revision 9: audit of the whole package, corrections, one decision sheet, gate proposal, readiness recommendation
    ├── FINAL_SUPPORTING_FILES_COMBINED.md   the seven supporting files in one document
    ├── supporting/                          the same seven files individually
    ├── as_issued_2026-12-26/                the package exactly as issued, before revision 1
    ├── revision_1_2026-12-27/               the package as it stood at revision 1
    ├── revision_2_2026-12-27/               the package as it stood at revision 2
    ├── revision_3_2026-12-27/               the package as it stood at revision 3
    ├── revision_4_2026-12-27/               the package as it stood at revision 4
    ├── revision_5_2026-12-27/               the package as it stood at revision 5
    ├── revision_6_2026-12-27/               the package as it stood at revision 6
    ├── revision_7_2026-12-27/               the package as it stood at revision 7
    └── revision_8_2026-12-27/               the package as it stood at revision 8
```

## What to send for review

| Package | Files |
|---|---|
| Medium (first pass) | `02_medium_review/DECISION_REVIEW_REPORT.md` and `02_medium_review/SUPPORTING_FILES_COMBINED.md` |
| High (second pass) | `04_high_second_pass/HIGH_SECOND_PASS_AUDIT.md` and `04_high_second_pass/HIGH_SUPPORTING_FILES_COMBINED.md` |
| Final reconciliation, revision 9 | `06_final_reconciliation/FINAL_CORRECTION_ADDENDUM_R9.md`, `06_final_reconciliation/FINAL_RECONCILIATION_REPORT.md` and `06_final_reconciliation/FINAL_SUPPORTING_FILES_COMBINED.md`. Add the earlier addenda if the reviewer has not seen them |

Each combined file is a word-for-word copy of the files in the neighbouring `supporting/` folder, so only one of the two forms needs sending.

## Where to start reading

1. `06_final_reconciliation/FINAL_RECONCILIATION_REPORT.md` — current verdict and the issue register.
   `06_final_reconciliation/FINAL_CORRECTION_ADDENDUM_R9.md` — revision 9: the audit of the whole package, every correction with before and after, the one decision sheet, the proposed division of gate S0, and the recommendation on starting a synthetic prototype.
   `06_final_reconciliation/FINAL_CORRECTION_ADDENDUM_R8.md` — what revision 8 changed: the code-file equity rule for processed, skipped and absent sessions, the Python and MATLAB skip tests, the variance statement for simple returns, the new fixtures, the consistency check, and the remaining decisions.
   `06_final_reconciliation/FINAL_CORRECTION_ADDENDUM_R7.md` — what revision 7 changed: three technical corrections to revision 6, the verified index table, the new fixtures, the consistency check, and the remaining decisions.
   `06_final_reconciliation/FINAL_CORRECTION_ADDENDUM_R6.md` — what revision 6 changed.
   `06_final_reconciliation/FINAL_CORRECTION_ADDENDUM_R5.md` — what revision 5 changed.
   `06_final_reconciliation/FINAL_CORRECTION_ADDENDUM_R4.md` — what revision 4 changed.
   `06_final_reconciliation/FINAL_CORRECTION_ADDENDUM_R3.md` — what revision 3 changed.
   `06_final_reconciliation/FINAL_CORRECTION_ADDENDUM_R2.md` — what revision 2 changed.
   `06_final_reconciliation/FINAL_CORRECTION_ADDENDUM.md` — what revision 1 changed.
2. `06_final_reconciliation/supporting/FINAL_USER_DECISIONS.md` — the eighteen decisions still needed, with the exact questions.
3. `06_final_reconciliation/supporting/FINAL_CHANGELOG.md` — what changed from the High package and why.
4. `04_high_second_pass/HIGH_SECOND_PASS_AUDIT.md` and `02_medium_review/DECISION_REVIEW_REPORT.md` — the earlier passes, unchanged. Where passes disagree, the latest takes precedence.

## Notes

- The documents were written while everything sat in one flat folder. They refer to each other by file name only, so those references still work. `HIGH_SOURCE_AND_CODE_VERIFICATION.md` lists the source material as being in `untitled folder/`; that folder is now `01_source_material/`.
- `FABLE_HIGH_SECOND_PASS_PROMPT.md` and the two files in `05_final_reconciliation_inputs/` are copies; the originals are still in Downloads.
- File names inside `01_source_material/` were kept exactly, because the reports cite them by name.
