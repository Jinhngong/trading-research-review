# GATE_STATUS.md

**The one place where the status of each gate is kept.** The gates themselves are defined in `06_final_reconciliation/supporting/FINAL_VALIDATION_PROTOCOL.md` §1. A gate that needs your review passes on your recorded words, not on my judgement.

| Gate | Status | Date | Basis |
|---|---|---|---|
| S0 | **Passed** | 28 December 2026 | G-1, G-2 and your review of the configuration register: "Reviewed, pass S0" (`S0_RECORD_2026-12-28.md` §7) |
| S1 | **Waiting for your review** | — | Nineteen specification files, version 0.5, hashed in `specs/MANIFEST.json`. The gate passes only when you have reviewed them |
| S2 | Not passed. Evidence ready | — | 118 fixtures of VAL §2, written from the text by authors who had not seen the engine. `python3 tools/check_fixtures.py`. A-Q1 has no output that can be written |
| S3 | Not passed. Evidence ready | — | `reports/fixtures_engine.json` |
| S4 | Not passed. Evidence ready | — | `reports/fixtures_independent.json`, `reports/compare_ordinary.json`, `reports/compare_rare.json` |
| S5 | Not passed. Evidence ready | — | `reports/causality_engine.json`, `reports/planted_faults.txt`. What was not run is listed in the report |
| S6 | Not started | — | Needs H-09 |
| F0, F1 | Not passed | — | H-06, H-07, H-08 structure, H-13, H-15, H-16, H-17, H-18 and F-B12 are unanswered |
| R0 to R11 | Blocked | — | F1, and everything Phase R needed before |

**Why S2 to S5 are not marked as passed.** Each rests on the specification files, and those wait for your review. If your review changes a rule, the files get new hashes and everything after S1 is run again. If it changes nothing, the evidence above stands as it is.

**The audit of R9 §9.1 step 7** found nothing blocking (`reports/AUDIT_MEMO.md`). Its findings were dealt with afterwards by the engine's author (`reports/AUDIT_DISPOSITION.md`). No separate auditor has read those corrections.

Steps 8 to 10 (the run zone, the freeze, real data) are not started and not authorised.
