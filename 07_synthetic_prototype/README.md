# 07_synthetic_prototype

**Synthetic-only development. Prototype, provisional configuration.** Opened 28 December 2026.

This folder holds the parameterised synthetic prototype that your approvals G-1 and G-2 of 28 December 2026 authorise. `GATE_STATUS.md` says how far it has got.

## Rules of this folder

- Synthetic bars only. No real market data, vendor download, key, broker connection, purchase, paper order or live order.
- Nothing here is a research result. No output is cited, and none enters the trial ledger.
- Every open decision is a labelled setting in `CONFIGURATION_REGISTER.md`. No H-numbered decision is approved, and nothing is registered by being built.
- The gates are those of `06_final_reconciliation/supporting/FINAL_VALIDATION_PROTOCOL.md` §1.

## Contents

| Path | What it is |
|---|---|
| `F0_DECISION_SHEET.md` | **The questions to answer next,** in one list. Nothing in it is decided |
| `reports/S1_REVIEW_PACKAGE.md` | What the S1 review was given. What changed, what is provisional, every open conflict, what to read, what is deferred |
| `GATE_STATUS.md` | The status of every gate, kept in one place |
| `S0_RECORD_2026-12-28.md` | Your two approvals, word for word, and what they do and do not authorise |
| `S1_RECORD_2026-12-31.md`, `S2_TO_S5_RECORD_2026-12-31.md` | Your words for gates S1 to S5, the files they cover, and what they do not approve |
| `CONFIGURATION_REGISTER.md` | The fifteen open settings, the value the prototype uses for each, and its state label |
| `specs/` | Nineteen specification files, the rule modules they are built from, and `MANIFEST.json` with every hash. **Your review of these is gate S1,** passed on 31 December 2026 (`S1_RECORD_2026-12-31.md`) |
| `specs/rules/IC_IMPLEMENTATION_CONVENTIONS.md` | Every point on which the register is silent, and the ten on which it disagrees with itself, with the reading that was built |
| `schemas/` | The interface both programs follow, the JSON schemas, the trial-ledger schema and the evidence register |
| `fixtures/` | The 118 fixtures of VAL §2, twenty-one supplementary ones, and the scripts that hold their hand-worked figures |
| `engine/` | The primary engine |
| `independent/` | The second implementation, written from `specs/` and `schemas/` only |
| `tools/` | Builds the spec files, checks and runs the fixtures, makes random synthetic sets, compares the two programs |
| `tests/` | The causality tests, the test that no value of a frozen file is ignored and no contradiction in it is accepted, the test that the validators give one verdict on every case of IC-94, and planted faults that check the tests themselves |
| `reports/` | The run log with every command and hash, test reports, the triage log, the audit and review memos and what was done about them, the second check of 31 December, and the state of every required report output |

## Running it

Python 3.9 or later, standard library only. Nothing here opens a network connection.

One program runs every check and keeps a record of each command:

```bash
python3 tools/run_all.py --list
```
```bash
python3 tools/run_all.py specs states validators forms fixtures-engine fixtures-independent
```
```bash
python3 tools/run_all.py --log
```

`--list` shows the parts and the command behind each. `--log` writes `reports/RUN_LOG.md`, and refuses when a part is missing or ran on other files than the present ones. The parts with planted faults take several minutes. They write copies of the programs under the folder named in `MUTANT_DIR`, or under the system's temporary folder.

## What a match does and does not show

- A fixture match shows that a program does what the specification text says in that case. It says nothing about whether the strategy makes money.
- The engine, the fixtures and the second program were written in separate contexts by the same model family. A misreading they all share would not show up. Your S1 review is the check on that.
- If your review changes a rule, the spec files get new hashes, and the fixtures and both programs are run again.

The sequence is `06_final_reconciliation/FINAL_CORRECTION_ADDENDUM_R9.md` §9.1. Steps 8 to 10 (the run zone, the freeze, real data) are not started and are not authorised.
