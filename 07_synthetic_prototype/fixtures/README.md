# Fixtures

**Prototype, provisional configuration.** Synthetic bars only. No figure here is a research result.

`FIXTURE_LIST.md` is the list of VAL §2, word for word. Each fixture is one JSON file, `A/A-1.json` to `B/B-64.json`, in the form of `schemas/fixture.schema.json`.

- The expected outputs are written from the specification text by authors who have not seen an engine. The scripts `build_A.py`, `build_B1.py` and `build_B2.py` hold the bars and the hand-worked figures; they hold no strategy code.
- An ambiguity is fixed in the specification text and never in a fixture. A fixture that found one says so in `spec_questions`.
- A run entry may have `test_inputs` beside its run: a number no specification file has, such as a target multiple in `A-nb2025`. It is not a setting, and an ordinary run cannot carry one (IC-89).
- Outputs that rest on F-B12 are listed in `withheld` and are not written.
- `python3 tools/check_fixtures.py` checks form and coverage. It runs no strategy.

`SUPPLEMENT_LIST.md` holds twenty-one more rows, `S/S-1.json` to `S/S-21.json`, from `build_S.py`. They are not in VAL §2. They cover what planted faults and the audit showed the 118 rows do not test, and they are proposed for that list at its next revision.
