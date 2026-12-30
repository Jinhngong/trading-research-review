# Run log

**Prototype, provisional configuration.** Synthetic data only. Written by `tools/run_all.py --log`, which refuses when a part is missing or ran on other files than the present ones. A pass here is a test result and passes no gate.

Run from the folder `07_synthetic_prototype` with Python 3.9.6, 2026-12-30 08:02:06 to 2026-12-30 08:23:08.

## Files the runs were made on

| Files | SHA-256 over names and contents |
|---|---|
| `specs/` | `923a5cf329494bb46f3280ca3512c534cd77b64459821307358bcf4337bdaac8` |
| `schemas/` | `c8b9fffabb3811c60543afbf4dfce8ddb235d5e17b943f422dad2ec3e46ddd6d` |
| `engine/` | `94723fa085de5b6d7bfd0c254ba0dfc194c9ed1964478e8b51358e5780bc06eb` |
| `independent/` | `c87bcdcd3e32c9a8e3301d6a7a326feb768d150a306b5b69059aa73284bfd44e` |
| `independent/tests/` | `be1ebb54b20c2f8c5432a6c585cc8ce1fc06224f552392fe7595c899ca19b338` |
| `fixtures/` | `4641747ccbec42b618fbbd1907ca62394d5ff99f8eb6141c16d51e1002bae8ee` |
| `tools/ and tests/` | `9fe16550e093aa5d33ca32f6800b87c1873e2f3afdc7ca1403f151fac9a688cc` |

The hash of each specification file is in `specs/MANIFEST.json`.

## Commands

| Part | What it shows | Command | Exit code | Seconds |
|---|---|---|---|---|
| specs | Specification files are the text of folder 06, unchanged | `python3 tools/build_specs.py --check` | 0 | 0 |
| states | Every setting has one of the four states and no label has two (IC-94); wrong labels and contradictions are planted | `python3 tools/check_states.py` | 0 | 0 |
| forms | Fixture files have the required form | `python3 tools/check_fixtures.py` | 0 | 4 |
| fixtures-engine | Expected outputs of the fixtures, primary engine | `python3 tools/run_fixtures.py --impl engine --workers 6 --out reports/fixtures_engine.json` | 0 | 26 |
| fixtures-independent | The same, independent implementation | `python3 tools/run_fixtures.py --impl independent --workers 6 --out reports/fixtures_independent.json` | 0 | 48 |
| own-tests | The independent implementation's own tests | `python3 -m unittest discover -s independent/tests -t . -q` | 0 | 237 |
| compare-ordinary | Both programs on ordinary data sets, every defined setting | `python3 tools/compare_impl.py --sets ordinary --seeds 0:16 --show 5 --out reports/compare_ordinary.json` | 0 | 63 |
| compare-rare | Both programs on sets built from rare events, random settings | `python3 tools/compare_impl.py --sets rare --seeds 200:224 --show 5 --out reports/compare_rare.json` | 0 | 67 |
| compare-boundary | Both programs on gaps that end next to the close or to a decision | `python3 tools/compare_impl.py --sets boundary --seeds 400:424 --show 5 --out reports/compare_boundary.json` | 0 | 30 |
| causality-engine | Assertions of VAL 3, primary engine with its ledger | `python3 tests/causality.py --impl engine --workers 7 --out reports/causality_engine.json` | 0 | 273 |
| causality-independent | The same, independent implementation, which has no ledger | `python3 tests/causality.py --impl independent --workers 7 --out reports/causality_independent.json` | 0 | 243 |
| frozen-engine | A changed value in a frozen file stops the program or changes its result (IC-94), primary engine | `python3 tests/frozen_values.py --impl engine --workers 6 --out reports/frozen_engine.json` | 0 | 40 |
| frozen-independent | The same, independent implementation | `python3 tests/frozen_values.py --impl independent --workers 6 --out reports/frozen_independent.json` | 0 | 35 |
| faults-causality | Planted faults the causality tests must catch | `python3 tests/mutants.py WORKDIR/a causality` | 0 | 412 |
| faults-fixtures | Planted faults the fixtures must catch | `python3 tests/mutants.py WORKDIR/b fixtures` | 0 | 752 |
| faults-frozen | Planted faults the frozen-values test must catch | `python3 tests/mutants.py WORKDIR/c frozen` | 0 | 191 |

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
6 wrong labels planted, 6 caught; 0 problems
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
Ran 270 tests in 236.907s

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
  allowed, and the same result 416
  another result       86
  refused              147
  stopped              3242
```

**frozen-independent**

```
  allowed, and the same result 416
  another result       89
  refused              141
  stopped              3245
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
18 planted faults, 18 caught, 0 known gap, 0 missed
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
