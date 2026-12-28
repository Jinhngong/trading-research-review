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
| `GATE_STATUS.md` | The status of every gate, kept in one place |
| `S0_RECORD_2026-12-28.md` | Your two approvals, word for word, and what they do and do not authorise |
| `CONFIGURATION_REGISTER.md` | The fifteen open settings, the value the prototype uses for each, and its state label |
| `specs/` | Nineteen specification files, the rule modules they are built from, and `MANIFEST.json` with every hash. **Your review of these is gate S1** |
| `specs/rules/IC_IMPLEMENTATION_CONVENTIONS.md` | Every point on which the register is silent, and the six on which it disagrees with itself, with the reading that was built. Start the S1 review here |
| `schemas/` | The interface both programs follow, the JSON schemas, the trial-ledger schema and the evidence register |
| `fixtures/` | The 118 fixtures of VAL §2, twelve supplementary ones, and the scripts that hold their hand-worked figures |
| `engine/` | The primary engine |
| `independent/` | The second implementation, written from `specs/` and `schemas/` only |
| `tools/` | Builds the spec files, checks and runs the fixtures, makes random synthetic sets, compares the two programs |
| `tests/` | The causality tests, and planted faults that check the tests themselves |
| `reports/` | Test reports, the triage log, the audit memo and what was done about it |

## Running it

Python 3.9 or later, standard library only. Nothing here opens a network connection.

```bash
python3 tools/build_specs.py --check
```
```bash
python3 tools/check_fixtures.py
```
```bash
python3 tools/run_fixtures.py
```
```bash
python3 tools/run_fixtures.py --impl independent
```
```bash
python3 tools/compare_impl.py --seeds 0:16
```
```bash
python3 tools/compare_impl.py --rare --seeds 0:24
```
```bash
python3 tests/causality.py
```
```bash
python3 tests/mutants.py /tmp/mutants
```

## What a match does and does not show

- A fixture match shows that a program does what the specification text says in that case. It says nothing about whether the strategy makes money.
- The engine, the fixtures and the second program were written in separate contexts by the same model family. A misreading they all share would not show up. Your S1 review is the check on that.
- If your review changes a rule, the spec files get new hashes, and the fixtures and both programs are run again.

The sequence is `06_final_reconciliation/FINAL_CORRECTION_ADDENDUM_R9.md` §9.1. Steps 8 to 10 (the run zone, the freeze, real data) are not started and are not authorised.
