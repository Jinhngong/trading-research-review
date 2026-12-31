# GATE_STATUS.md

**The one place where the status of each gate is kept.** The gates themselves are defined in `06_final_reconciliation/supporting/FINAL_VALIDATION_PROTOCOL.md` §1. A gate that needs your review passes on your recorded words, not on my judgement.

| Gate | Status | Date | Basis |
|---|---|---|---|
| S0 | **Passed** | 28 December 2026 | G-1, G-2 and your review of the configuration register: "Reviewed, pass S0" (`S0_RECORD_2026-12-28.md` §7). You reviewed register version 0.1. Versions 0.2 and 0.3 correct labels and explanations and add no setting |
| S1 | **Passed** | 31 December 2026 | "Reviewed, pass S1" (`S1_RECORD_2026-12-31.md`). Nineteen specification files, version 0.6.3, hashed in `specs/MANIFEST.json`. Not a freeze, and no setting or open point is approved |
| S2 | **Passed** | 31 December 2026 | "confirm and push as well" (`S2_TO_S5_RECORD_2026-12-31.md`). 118 fixtures of VAL §2 and twenty-one supplementary ones, written from the text by authors who had not seen the engine. `python3 tools/check_fixtures.py`. A-Q1 has no output that can be written |
| S3 | **Passed** | 31 December 2026 | "confirm and push as well" (`S2_TO_S5_RECORD_2026-12-31.md`). `reports/fixtures_engine.json` |
| S4 | **Passed** | 31 December 2026 | "confirm and push as well" (`S2_TO_S5_RECORD_2026-12-31.md`). `reports/fixtures_independent.json`, `reports/compare_ordinary.json`, `reports/compare_rare.json`, `reports/compare_boundary.json` |
| S5 | **Passed** | 31 December 2026 | "confirm and push as well" (`S2_TO_S5_RECORD_2026-12-31.md`). `reports/causality_engine.json`, `reports/causality_independent.json`, `reports/planted_faults.txt`, and `reports/frozen_engine.json` and `frozen_independent.json` for IC-94. What was not run is listed in the reports |
| S6 | Not started | — | Needs H-09 |
| F0, F1 | Not passed | — | The F0 questions are in one list, `F0_DECISION_SHEET.md`. F0 needs H-06, H-07, the H-08 structure, H-13, H-15, H-16, H-17, H-18, F-B12, five of the ten points of DEC after H-18, and H-11 and H-12 for `B0-paper`, `B1-paper` and `B2-paper`. The second step of F1 needs H-14, H-11 and H-12 for the `-exec` files, the other points and the question `SSR`. All are unanswered. F1 does not wait for a report (`reports/REPORTING_REQUIREMENTS.md` section 5) |
| R0 to R11 | Blocked | — | F1, and everything Phase R needed before. R2 also needs the question `R2-GAP` answered. Some outputs must exist before the first run (`reports/REPORTING_REQUIREMENTS.md` section 5) |

**What S2 to S5 rest on.** You passed S1 without a change, so the files kept their hashes and the evidence of the run of 31 December stands. You then confirmed the four gates, after a second check that you asked for. What each condition asks, what the record shows and what it leaves out:

| Gate | Condition (VAL §1) | What the record shows | What it leaves out |
|---|---|---|---|
| S2 | Written from the specification text by someone who has not seen the engine | 139 fixture files. Their authors worked in separate contexts and were given no engine code and no output of a program | The separation was an instruction, not a lock. A-Q1 has no output. The fixtures name 20 things that they do not state. Fourteen wait for F-B12, as VAL allows. Six do not: in A-16, A-36 (two), A-47 and A-50 the result has no field for the item, or it waits for H-08, or another fixture covers it; in B-40 it is what the authors' loaders do with a price that is not a number, which is NOT VERIFIED |
| S3 | Exact match | 5,919 expected outputs, 0 differ | — |
| S4 | Exact match, and trade lists identical to the engine's on a larger synthetic set | 5,919 expected outputs, 0 differ. 6,576 runs compared, 0 differ | The second program is by the same kind of model. A shared misreading would not show |
| S5 | All assertions of VAL §3 hold | 1,645,817 checks on the engine and 1,408,113 on the second program, 0 failed. 121 of 122 planted faults caught, and the last is a known gap | One clause of assertion 21 waits for F-B12, and so does the second sentence of assertion 18, on how an unresolved session of a code file counts. The protocol asks for an expected-behaviour row for an unscheduled close, and there is none by that name: what the closing time is when the market shuts early without notice is not stated (T-69, T-70). The part of assertion 4 on quotes waits for quote data. The bar-stamp test needs a vendor's file and belongs to R2. Daylight-saving changes cannot be tested on data that is already in exchange time. The second program writes no ledger |

A pass here is a pass on the provisional configuration. F1 runs S3 to S5 again on the frozen one.

**A second check, 31 December.** Before your answer on S2 to S5 the author checked the evidence again on new data and with a third calculation written from the text. No difference was found, and two open items that no list had named were (T-69, T-70): `reports/vetting_2026-12-31/README.md`. It is not an independent verification.

**One record for all runs.** `reports/RUN_LOG.md` has every command, exit code, count and hash of the last full run. It is written only when all parts ran on the same files.

**Reviews.** The audit of R9 §9.1 step 7 found nothing blocking (`reports/AUDIT_MEMO.md`). A second read-only review, by a reviewer who had not seen the project before, read the corrections and found nothing blocking and five important points (`reports/REVIEW_MEMO_R10_1.md`). The same reviewer then read what was done about them: nothing blocking, five points only partly fixed, and two new important ones (`reports/REVIEW_MEMO_R10_1_SECOND_READING.md`). All answers are in `reports/AUDIT_DISPOSITION.md`. The corrections made after the second reading were tested, and the reviews named next read them. Version 0.6.1 answered your review of the published revision 10.1 (`reports/AUDIT_DISPOSITION.md`, part 4). Your review of the published version 0.6.1 raised two points about the validators of IC-94, and version 0.6.2 answers them (part 5). On 30 December three reviewers read version 0.6.2 against both papers and the authors' code (`08_independent_audit_v0.6.2/S1_AUDIT_REPORT.md`). They found no wrong trading rule, and 22 corrections to statements, labels, gate text and one check of the engine. You asked for them on 31 December, and version 0.6.3 makes them (part 6): **no reviewer has read version 0.6.3**. All of these reviewers are the same kind of model as the author, in separate contexts. None is an independent third party.

Steps 8 to 10 (the run zone, the freeze, real data) are not started and not authorised.
