# Trading Research — folder index

Research and design review. On 28 December 2026 a synthetic-only prototype folder was opened (`07_synthetic_prototype/`); it holds synthetic-only project code and hand-built fixtures. This folder contains no market data and no results of any backtest.

**Published copy.** This repository mirrors a local working folder so the documents can be sent for independent review. Two things differ from the local folder: the two SSRN PDFs and the two video transcripts in `01_source_material/` are not included (see the note in that folder for links), and one personal detail was removed from one input file. Apart from these, and from one subfolder of folder 11 named below, everything is word for word. The folder `08_independent_audit_v0.6.2/` was added on 1 January 2027. It audits version 0.6.2, not the current version 0.6.3, and its remark that it is not published was true when it was written. Its 22 corrections have been made; `06_final_reconciliation/FINAL_CORRECTION_ADDENDUM_R10_1_3.md` lists them. As its section H says, it is not an independent verification: the reviewers are the same kind of model as the author of the files. The folder `09_final_verification_v0.6.3/` was added later the same day. It checks version 0.6.3 and finds that 20 of the 22 corrections hold and that two contain an error, which it describes. The commit it names for `main` is the one from before it was added. It is not an independent verification either. The folder `10_adversarial_audit_fe6fd63/` was added on the evening of 1 January 2027. It audits the commit before it, `fe6fd63`, and its sections A to F describe the files as they stood then. Its first group of corrections is made in this commit, in files that no hash covers: section G of its report lists them, and the report in folder 09 carries a dated note at its head. Two tables of per-trade readings taken from the ORB paper's figures are kept in the local folder only; the scripts that produce them are here. It is not an independent verification either: the auditor and its two readers are models of the same family as the author. The folder `11_phase0_owner_decision_pack/` was added on 2 January 2027. It holds revision 2 of a decision pack for the project owner. It records no answer, passes no gate and freezes nothing, and its remark that it exists on one computer only was true when it was written. Its subfolder `revision_1_as_issued_2027-01-01/` is kept in the local folder only, because revision 1 repeats material from websites that revision 2 excludes; the incident note in `supporting/` says which and why. That note also lists statements in folders 02, 04 and 06 that rest on those websites. They are not corrected yet. Nothing here is investment advice.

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
├── 06_final_reconciliation/           final reconciliation before implementation (revision 10.1.3)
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
    ├── FINAL_CORRECTION_ADDENDUM_R10.md     28 Dec, revision 10: approvals G-1 and G-2 recorded; the gate structure they put into force
    ├── FINAL_CORRECTION_ADDENDUM_R10_1.md   29 Dec, revision 10.1: what the prototype showed; a conflict recorded, a label corrected, figures with no definition named
    ├── FINAL_CORRECTION_ADDENDUM_R10_1_1.md 30 Dec, revision 10.1.1: what a one-minute bar cannot show; the publication record of revision 10.1
    ├── FINAL_CORRECTION_ADDENDUM_R10_1_3.md 31 Dec, revision 10.1.3: the corrections of the audit of version 0.6.2; two further questions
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
    ├── revision_8_2026-12-27/               the package as it stood at revision 8
    ├── revision_9_2026-12-28/               the package as it stood at revision 9
    ├── revision_10_2026-12-28/              the package as it stood at revision 10
    ├── revision_10_1_2026-12-29/            the package as it stood at revision 10.1
    └── revision_10_1_1_2026-12-30/          the package as it stood at revision 10.1.1
├── 07_synthetic_prototype/            synthetic-only prototype; provisional configuration; see its GATE_STATUS.md
    ├── README.md                            rules of the folder, its contents and how to run it
    ├── GATE_STATUS.md                       the status of every gate; S0 to S5 are passed
    ├── S0_RECORD_2026-12-28.md              approvals G-1 and G-2, word for word
    ├── S1_RECORD_2026-12-31.md              your review of the nineteen specification files, version 0.6.3
    ├── S2_TO_S5_RECORD_2026-12-31.md       your confirmation of gates S2 to S5, version 0.6.3
    ├── F0_DECISION_SHEET.md                 the questions for gate F0 in one list; nothing in it is decided
    ├── CONFIGURATION_REGISTER.md            the fifteen open settings and the value the prototype uses for each
    ├── specs/                               nineteen hashed specification files and their rule modules
    ├── schemas/                             the interface, JSON schemas and the evidence register
    ├── fixtures/                            118 listed fixtures and twenty-one supplementary ones
    ├── engine/                              the primary engine
    ├── independent/                         the second implementation, written from the specification only
    ├── tools/  tests/                       builders, comparison tools, causality tests, planted faults
    └── reports/                             test reports, triage log, audit memo and what was done about it
├── 08_independent_audit_v0.6.2/       read-only audit of an earlier version, 0.6.2, 30 Dec; its 22 corrections are made in 0.6.3
    ├── S1_AUDIT_REPORT.md                   verdict, matrix, the 22 corrections, your decisions, the route to a first simulation
    ├── S1_AUDIT_SUPPORTING_AIO.md           the three reviewers' reports in one document
    └── supporting/                          the same three reports individually
├── 09_final_verification_v0.6.3/      final check of the current version, 0.6.3, 1 Jan 2027
    ├── FINAL_VERIFICATION_REPORT.md         verdict, the 22 corrections checked, the halts of March 2020, what is left, the route to a first simulation; a dated note at its head lists what the later audit corrected
    └── supporting/                          the two scripts (halts, early close) and their outputs; synthetic bars only
├── 10_adversarial_audit_fe6fd63/      audit of the published commit fe6fd63, 1 Jan 2027; not an independent third party
    ├── ADVERSARIAL_AUDIT_REPORT.md          verdict, 17 findings by file and line, what could not be verified, one correction list, and which of it is applied
    ├── ADVERSARIAL_AUDIT_SUPPORTING_AIO.md  the supporting files in one document
    └── supporting/                          the two blind readers' reports, the figure measurement, the audit's own test scripts, and the traces of three counts of the final check
└── 11_phase0_owner_decision_pack/     owner decision pack for Phase 0, revision 2, 2 Jan 2027; recommendations only, no answer recorded, no gate passed
    ├── PHASE0_OWNER_DECISION_PACK_AND_BLUEPRINT.md   main report; the decision sheet is section 15, the register is Appendix A
    ├── PHASE0_ALL_IN_ONE.md                 the main report and its supporting files in one document
    └── supporting/                          source register, change log, incident note with its address list, vendor and broker notes, check record
```

## What to send for review

| Package | Files |
|---|---|
| Medium (first pass) | `02_medium_review/DECISION_REVIEW_REPORT.md` and `02_medium_review/SUPPORTING_FILES_COMBINED.md` |
| High (second pass) | `04_high_second_pass/HIGH_SECOND_PASS_AUDIT.md` and `04_high_second_pass/HIGH_SUPPORTING_FILES_COMBINED.md` |
| Final reconciliation, revision 10.1.3 | `06_final_reconciliation/FINAL_CORRECTION_ADDENDUM_R10_1_3.md`, `06_final_reconciliation/FINAL_CORRECTION_ADDENDUM_R10_1_1.md`, `06_final_reconciliation/FINAL_CORRECTION_ADDENDUM_R10_1.md`, `06_final_reconciliation/FINAL_CORRECTION_ADDENDUM_R10.md`, `06_final_reconciliation/FINAL_RECONCILIATION_REPORT.md` and `06_final_reconciliation/FINAL_SUPPORTING_FILES_COMBINED.md`. Add the earlier addenda if the reviewer has not seen them |
| Synthetic prototype, for gate S1 | `07_synthetic_prototype/reports/S1_REVIEW_PACKAGE.md` first. Then `07_synthetic_prototype/README.md`, `GATE_STATUS.md`, `CONFIGURATION_REGISTER.md`, `specs/rules/IC_IMPLEMENTATION_CONVENTIONS.md`, the nineteen files in `specs/`, `schemas/INTERFACE.md`, and in `reports/` the triage log, the audit memo and its disposition |
| Phase 0 owner decision pack, revision 2 | `11_phase0_owner_decision_pack/PHASE0_ALL_IN_ONE.md`, or the main report and the files in its `supporting/` folder |

Each combined file is a word-for-word copy of the files in the neighbouring `supporting/` folder, so only one of the two forms needs sending.

## Where to start reading

1. `06_final_reconciliation/FINAL_RECONCILIATION_REPORT.md` — current verdict and the issue register.
   `06_final_reconciliation/FINAL_CORRECTION_ADDENDUM_R10_1_3.md` — revision 10.1.3: the corrections of the audit of version 0.6.2, and two further questions for you. It decides nothing. Revision 10.1.2 changed the prototype folder only.
   `06_final_reconciliation/FINAL_CORRECTION_ADDENDUM_R10_1_1.md` — revision 10.1.1: two corrections to the text of revision 10.1. It decides nothing.
   `06_final_reconciliation/FINAL_CORRECTION_ADDENDUM_R10_1.md` — revision 10.1: what building the prototype showed, and the ten points that wait for your answer.
   `06_final_reconciliation/FINAL_CORRECTION_ADDENDUM_R10.md` — revision 10: your approvals G-1 and G-2, the gate structure they put into force, and where the gates stood that day.
   `07_synthetic_prototype/CONFIGURATION_REGISTER.md` — the open settings of the synthetic prototype. Reviewed 28 December 2026. `07_synthetic_prototype/GATE_STATUS.md` keeps the status of every gate.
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
