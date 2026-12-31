# Second check of the S2 to S5 evidence, 31 December 2026

**Prototype, provisional configuration. Synthetic data only.** Asked for before the answer on gates S2 to S5. No specification, fixture, program or test was changed. **It passes no gate, and it is not an independent verification:** the author of the engine did it.

| Gate | What was checked | Result |
|---|---|---|
| S2 | The rows of VAL §2 against the fixture files. Whether a fixture builder uses either program | 118 rows, 118 files, none missing and none extra, and 21 supplementary files. No builder imports a program. That their authors saw no engine code rests on the instruction given to them |
| S3, S4 | Both programs on 64 data sets neither had been run on: `compare_impl.py`, seeds 7000 to 7015, 7200 to 7223 and 7400 to 7423 | 6,576 runs, 0 differ |
| S3, S4 | A third calculation, written from the text of SPEC §1.1, §2.1 to §2.4, §4.1 to §4.6, §5.2 and §5.4: `third_calculation.py`. Complete data with two early closes, 27 data sets | 2,025 runs, 58,320 sessions, 56,432 trades and 176,820 decisions with each program, 0 differ |
| S5 | The causality tests unchanged, on new data and new random choices: `causality_new_seeds.py`, 78 parts where the full plan has 257 | 497,160 checks on the engine and 423,424 on the second program, 0 failed |
| S5 | Assertions 13 and 14 from the input alone, not from a program's own flags: `holes_from_input.py`, 36 data sets | 454 sessions with a hole in something the file reads, 0 given a figure. 13,332 priced sessions met no hole |
| S5 | Each assertion and required test of VAL §3 against the test code | Two things that no list of open items named: T-69 and T-70 of `reports/TRIAGE_LOG.md` |

**Does the third calculation notice a mistake?** Twelve were planted in it, one at a time. The first form compared sessions and trades only and missed two: a code reading with the raw close, and a VWAP that reads one bar too many. It now compares price, band, VWAP, position and volatility at every decision as well, and all twelve are noticed.

**What it does not cover.** The third calculation has no missing bars, no notebook or code file, no setting other than the default, and not the cell figures. The other checks cover those. All of it is by the same kind of model.
