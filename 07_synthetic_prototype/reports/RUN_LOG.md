# Run log

**Prototype, provisional configuration.** Synthetic data only. Written by `tools/run_all.py --log`, which refuses when a part is missing or ran on other files than the present ones. A pass here is a test result and passes no gate.

Run from the folder `07_synthetic_prototype` with Python 3.9.6, 2026-12-31 09:00:41 to 2026-12-31 09:34:36.

## Files the runs were made on

| Files | SHA-256 over names and contents |
|---|---|
| `specs/` | `22cbc4681bd9f512e4840739b427ee1c11b406180ea70c90651fbb3365ea4e1f` |
| `schemas/` | `3cb63072aa59988d1ecbf0264c5c94478c9069a5f0f4c61869f669e076fbca0f` |
| `engine/` | `71746604f0e9c4ad52c44f45a7e16a8b476b4413344d375981a0f0d034d61f61` |
| `independent/` | `2779b9ca05ec2bb75a96a58bf8f475f884ba8161b0b30b6e30650171b17cd934` |
| `independent/tests/` | `ccca517bf383cc96f48569ed57510307d573530385bc3f8759719f0fb81af57d` |
| `fixtures/` | `4641747ccbec42b618fbbd1907ca62394d5ff99f8eb6141c16d51e1002bae8ee` |
| `tools/ and tests/` | `b7281dafe05229ff2f682eadb44104a5a756e4063c6a9bfaf7887b12ada882c8` |

The hash of each specification file is in `specs/MANIFEST.json`.

## Commands

| Part | What it shows | Command | Exit code | Seconds |
|---|---|---|---|---|
| specs | Specification files are the text of folder 06, unchanged | `python3 tools/build_specs.py --check` | 0 | 0 |
| states | Every setting has one of the four states and no label has two (IC-94); wrong labels, contradictions and wrong blocks are planted | `python3 tools/check_states.py` | 0 | 1 |
| validators | Both programs, the schema and the state checker give one verdict on every form of `manifest_fields` and on every spelling of a label, and both programs on every list of entry levels (IC-94) | `python3 tests/validators.py` | 0 | 1 |
| forms | Fixture files have the required form | `python3 tools/check_fixtures.py` | 0 | 4 |
| fixtures-engine | Expected outputs of the fixtures, primary engine | `python3 tools/run_fixtures.py --impl engine --workers 6 --out reports/fixtures_engine.json` | 0 | 28 |
| fixtures-independent | The same, independent implementation | `python3 tools/run_fixtures.py --impl independent --workers 6 --out reports/fixtures_independent.json` | 0 | 52 |
| own-tests | The independent implementation's own tests | `python3 -m unittest discover -s independent/tests -t . -q` | 0 | 351 |
| compare-ordinary | Both programs on ordinary data sets, every defined setting | `python3 tools/compare_impl.py --sets ordinary --seeds 0:16 --show 5 --out reports/compare_ordinary.json` | 0 | 112 |
| compare-rare | Both programs on sets built from rare events, random settings | `python3 tools/compare_impl.py --sets rare --seeds 200:224 --show 5 --out reports/compare_rare.json` | 0 | 132 |
| compare-boundary | Both programs on gaps that end next to the close or to a decision | `python3 tools/compare_impl.py --sets boundary --seeds 400:424 --show 5 --out reports/compare_boundary.json` | 0 | 64 |
| causality-engine | Assertions of VAL 3, primary engine with its ledger | `python3 tests/causality.py --impl engine --workers 7 --out reports/causality_engine.json` | 0 | 338 |
| causality-independent | The same, independent implementation, which has no ledger | `python3 tests/causality.py --impl independent --workers 7 --out reports/causality_independent.json` | 0 | 388 |
| frozen-engine | A changed value in a frozen file stops the program or changes its result (IC-94), primary engine | `python3 tests/frozen_values.py --impl engine --workers 6 --out reports/frozen_engine.json` | 0 | 94 |
| frozen-independent | The same, independent implementation | `python3 tests/frozen_values.py --impl independent --workers 6 --out reports/frozen_independent.json` | 0 | 108 |
| faults-causality | Planted faults the causality tests must catch | `python3 tests/mutants.py WORKDIR/a causality` | 0 | 674 |
| faults-fixtures | Planted faults the fixtures must catch | `python3 tests/mutants.py WORKDIR/b fixtures` | 0 | 1309 |
| faults-frozen | Planted faults the frozen-values test must catch | `python3 tests/mutants.py WORKDIR/c frozen` | 0 | 629 |

`WORKDIR` is any empty folder outside the project. Exit code 0 means that the part passed.

## Results

**specs**

```
48 files checked, 0 differ
```

**states**

```
19 specification files, 203 state labels: 79 DEFINED ALTERNATIVE — UNREGISTERED; 103 PROVISIONAL DEFAULT; 21 SETTLED
619 contradictions planted, 619 caught: cost_model 90 of 90; margin_scenarios 36 of 36; settings 493 of 493
2456 labels under one name planted, 2456 caught; 720 near names, 720 let through; 171 wrong manifest_fields, 171 caught; 19 right ones, 19 let through
6 wrong labels planted, 6 caught; 0 problems
```

**validators**

```
forms of manifest_fields: 19 that IC-94 accepts, 19 with that verdict from all
forms of manifest_fields: 171 that IC-94 refuses, 171 with that verdict from all
labels under not_built: 2456 that IC-94 refuses, 2456 with that verdict from all
labels under not_built: 720 that IC-94 accepts, 720 with that verdict from all
lists of entry levels: 6 that IC-94 accepts, 6 with that verdict from all
lists of entry levels: 70 that IC-94 refuses, 70 with that verdict from all
3442 cases in 19 files, 0 without agreement
```

**forms**

```
139 fixture files, 704 cases, 5919 expected outputs, 20 withheld notes; 0 with problems or missing
```

**fixtures-engine**

```
engine: 5919 expected outputs, 0 differ
  no output expected     1  A-Q1
  pass                 138
```

**fixtures-independent**

```
independent: 5919 expected outputs, 0 differ
  no output expected     1  A-Q1
  pass                 138
```

**own-tests**

```
Ran 282 tests in 350.729s

OK
```

**compare-ordinary**

```
16 data sets, 2016 runs, 76000 sessions, 316205 decisions, 33471 orders, 55353 trades: 0 runs differ
```

**compare-rare**

```
24 data sets, 2280 runs, 86374 sessions, 325835 decisions, 18071 orders, 49325 trades: 0 runs differ
```

**compare-boundary**

```
24 data sets, 2280 runs, 53274 sessions, 140711 decisions, 7920 orders, 30560 trades: 0 runs differ
```

**causality-engine**

```
engine: 1645817 checks, 0 failed
```

**causality-independent**

```
independent: 1408113 checks, 0 failed
```

**frozen-engine**

```
  allowed, and the same result 1155
  another result       86
  refused              141
  stopped              7412
```

**frozen-independent**

```
  allowed, and the same result 1155
  another result       89
  refused              141
  stopped              7409
```

**faults-causality**

```
47 planted faults, 47 caught, 0 known gap, 0 missed
```

**faults-fixtures**

```
50 planted faults, 49 caught, 1 known gap, 0 missed
```

**faults-frozen**

```
25 planted faults, 25 caught, 0 known gap, 0 missed
```

## Not run

| Test | Reason |
|---|---|
| bar-stamp convention | It tests a vendor's file; no vendor data is authorised |
| daylight-saving changes | The synthetic input is in exchange time; there is no conversion to test |
| assertion 21, other-output clause | Withheld until F-B12 is confirmed |
| assertions on quote_based fills | EQ is not built (H-04) |
| ledger assertions on the second implementation | Only the engine writes the event ledger |
| Expected output of fixture A-Q1 | VAL gives no output that can be written: it rests on quotes, and `EQ` is not built |
| Tests of the 34 report outputs in sections 2 and 3 of `REPORTING_REQUIREMENTS.md` | The outputs do not exist |
| Every test on real data | Not authorised |

## What the counts mean

- A causality check is one comparison or one condition tested on one output. It is not a separate test of a strategy.
- Ledger rows that a check looks through are counted apart, in the `counts` field of `causality_engine.json`. They are not in the number of checks.
- The comparison runs use random synthetic prices. Their figures mean nothing.
- Two programs that agree can share an error of understanding.
