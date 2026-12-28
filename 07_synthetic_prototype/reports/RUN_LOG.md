# Run log

**Prototype, provisional configuration.** Synthetic data only. Written by `tools/run_all.py --log`, which refuses when a part is missing or ran on other files than the present ones. A pass here is a test result and passes no gate.

Run from the folder `07_synthetic_prototype` with Python 3.9.6, 2026-12-29 03:22:32 to 2026-12-29 03:37:07.

## Files the runs were made on

| Files | SHA-256 over names and contents |
|---|---|
| `specs/` | `50aa5cfe57c5480a7afea016cf6b7dbbfb122fdd2b53f821e2d8e914f0b3be7f` |
| `schemas/` | `60e5206c358f3b245132c2bcaf51691a9c1c60243382723f3f5046e845b36e96` |
| `engine/` | `3526609b916fdb0a30e36f793849904da94225b723cf7d186d55a49461c55cba` |
| `independent/` | `2f7c4afbea9aa610b43a8ebfbb4c5f7dae1bb67c126dfde160f22b404add491d` |
| `independent/tests/` | `470b88faf262205b6edd572e9d92ebf2f371f605150fc9092ca5a371e23bf9a2` |
| `fixtures/` | `02d363090d44b7372ec2f986c38f79eb86a464d9bccac43d1773277b94a8c581` |
| `tools/ and tests/` | `ff8d660f22953595fcdb6f2ad053c9ce95eb9840495911625be072007aa8c545` |

The hash of each specification file is in `specs/MANIFEST.json`.

## Commands

| Part | What it shows | Command | Exit code | Seconds |
|---|---|---|---|---|
| specs | Specification files are the text of folder 06, unchanged | `python3 tools/build_specs.py --check` | 0 | 0 |
| states | Every setting has one of the four states; six wrong labels are planted | `python3 tools/check_states.py` | 0 | 0 |
| forms | Fixture files have the required form | `python3 tools/check_fixtures.py` | 0 | 3 |
| fixtures-engine | Expected outputs of the fixtures, primary engine | `python3 tools/run_fixtures.py --impl engine --workers 6 --out reports/fixtures_engine.json` | 0 | 17 |
| fixtures-independent | The same, independent implementation | `python3 tools/run_fixtures.py --impl independent --workers 6 --out reports/fixtures_independent.json` | 0 | 30 |
| own-tests | The independent implementation's own tests | `python3 -m unittest discover -s independent/tests -t . -q` | 0 | 162 |
| compare-ordinary | Both programs on ordinary data sets, every defined setting | `python3 tools/compare_impl.py --sets ordinary --seeds 0:16 --show 5 --out reports/compare_ordinary.json` | 0 | 54 |
| compare-rare | Both programs on sets built from rare events, random settings | `python3 tools/compare_impl.py --sets rare --seeds 200:224 --show 5 --out reports/compare_rare.json` | 0 | 57 |
| compare-boundary | Both programs on gaps that end next to the close or to a decision | `python3 tools/compare_impl.py --sets boundary --seeds 400:424 --show 5 --out reports/compare_boundary.json` | 0 | 26 |
| causality-engine | Assertions of VAL 3, primary engine with its ledger | `python3 tests/causality.py --impl engine --workers 7 --out reports/causality_engine.json` | 0 | 276 |
| causality-independent | The same, independent implementation, which has no ledger | `python3 tests/causality.py --impl independent --workers 7 --out reports/causality_independent.json` | 0 | 247 |
| frozen-engine | A changed value in a frozen file stops the program or changes its result (IC-94), primary engine | `python3 tests/frozen_values.py --impl engine --workers 6 --out reports/frozen_engine.json` | 0 | 18 |
| frozen-independent | The same, independent implementation | `python3 tests/frozen_values.py --impl independent --workers 6 --out reports/frozen_independent.json` | 0 | 15 |
| faults-causality | Planted faults the causality tests must catch | `python3 tests/mutants.py WORKDIR/a causality` | 0 | 194 |
| faults-fixtures | Planted faults the fixtures must catch | `python3 tests/mutants.py WORKDIR/b fixtures` | 0 | 467 |
| faults-frozen | Planted faults the frozen-values test must catch | `python3 tests/mutants.py WORKDIR/c frozen` | 0 | 104 |

`WORKDIR` is any empty folder outside the project. Exit code 0 means that the part passed.

## Results

**specs**

```
48 files checked, 0 differ
```

**states**

```
19 specification files, 203 state labels: 79 DEFINED ALTERNATIVE — UNREGISTERED; 103 PROVISIONAL DEFAULT; 21 SETTLED
6 wrong labels planted, 6 caught; 0 problems
```

**forms**

```
137 fixture files, 608 cases, 5086 expected outputs, 19 withheld notes; 0 with problems or missing
```

**fixtures-engine**

```
engine: 5086 expected outputs, 0 differ
  no output expected     1  A-Q1
  pass                 136
```

**fixtures-independent**

```
independent: 5086 expected outputs, 0 differ
  no output expected     1  A-Q1
  pass                 136
```

**own-tests**

```
Ran 251 tests in 162.015s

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
engine: 1570414 checks, 0 failed
```

**causality-independent**

```
independent: 1332710 checks, 0 failed
```

**frozen-engine**

```
engine: 1042 changed values in 19 files, 0 ignored
  another result       98
  refused              6
  stopped              938
```

**frozen-independent**

```
independent: 1042 changed values in 19 files, 0 ignored
  another result       89
  stopped              953
```

**faults-causality**

```
35 planted faults, 35 caught, 0 known gap, 0 missed
```

**faults-fixtures**

```
47 planted faults, 46 caught, 1 known gap, 0 missed
```

**faults-frozen**

```
7 planted faults, 7 caught, 0 known gap, 0 missed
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
