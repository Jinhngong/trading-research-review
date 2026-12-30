# GATE_STATUS.md

**The one place where the status of each gate is kept.** The gates themselves are defined in `06_final_reconciliation/supporting/FINAL_VALIDATION_PROTOCOL.md` §1. A gate that needs your review passes on your recorded words, not on my judgement.

| Gate | Status | Date | Basis |
|---|---|---|---|
| S0 | **Passed** | 28 December 2026 | G-1, G-2 and your review of the configuration register: "Reviewed, pass S0" (`S0_RECORD_2026-12-28.md` §7). You reviewed register version 0.1. Version 0.2 corrects two labels and lists the settings that were missing |
| S1 | **Waiting for your review** | — | Nineteen specification files, version 0.6.2, hashed in `specs/MANIFEST.json`. Start with `reports/S1_REVIEW_PACKAGE.md`. The gate passes only when you have reviewed the files |
| S2 | Not passed. Evidence ready | — | 118 fixtures of VAL §2 and twenty-one supplementary ones, written from the text by authors who had not seen the engine. `python3 tools/check_fixtures.py`. A-Q1 has no output that can be written |
| S3 | Not passed. Evidence ready | — | `reports/fixtures_engine.json` |
| S4 | Not passed. Evidence ready | — | `reports/fixtures_independent.json`, `reports/compare_ordinary.json`, `reports/compare_rare.json`, `reports/compare_boundary.json` |
| S5 | Not passed. Evidence ready | — | `reports/causality_engine.json`, `reports/causality_independent.json`, `reports/planted_faults.txt`, and `reports/frozen_engine.json` and `frozen_independent.json` for IC-94. What was not run is listed in the reports |
| S6 | Not started | — | Needs H-09 |
| F0, F1 | Not passed | — | H-06, H-07, H-08 structure, H-13, H-15, H-16, H-17, H-18, F-B12 and the ten points of DEC after H-18 are unanswered. The report outputs of `reports/REPORTING_REQUIREMENTS.md` are not complete |
| R0 to R11 | Blocked | — | F1, and everything Phase R needed before |

**Why S2 to S5 are not marked as passed.** Each rests on the specification files, and those wait for your review. If your review changes a rule, the files get new hashes and everything after S1 is run again. If it changes nothing, the evidence above stands as it is.

**One record for all runs.** `reports/RUN_LOG.md` has every command, exit code, count and hash of the last full run. It is written only when all parts ran on the same files.

**Reviews.** The audit of R9 §9.1 step 7 found nothing blocking (`reports/AUDIT_MEMO.md`). A second read-only review, by a reviewer who had not seen the project before, read the corrections and found nothing blocking and five important points (`reports/REVIEW_MEMO_R10_1.md`). The same reviewer then read what was done about them: nothing blocking, five points only partly fixed, and two new important ones (`reports/REVIEW_MEMO_R10_1_SECOND_READING.md`). All answers are in `reports/AUDIT_DISPOSITION.md`. The corrections made after the second reading have been tested, and no reviewer has read them. Version 0.6.1 answered your review of the published revision 10.1 (`reports/AUDIT_DISPOSITION.md`, part 4). Your review of the published version 0.6.1 raised two points about the validators of IC-94, and version 0.6.2 answers them (part 5): **no reviewer has read version 0.6.2**. Both reviewers are the same kind of model as the author, in separate contexts. Neither is an independent third party.

Steps 8 to 10 (the run zone, the freeze, real data) are not started and not authorised.
