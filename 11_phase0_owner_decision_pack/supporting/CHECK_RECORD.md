# Check record of the Phase 0 pack

**Revision 2, 2 January 2027.** Part A is new. Part B repeats the record of revision 1, with two corrections marked.

## Part A. Revision 2

### A1. Tests

**No project test, fixture run, causality test or backtest was run for revision 2.** Nothing below is a test of a strategy or a program.

| State of the seventeen parts | Parts |
|---|---|
| Run on 1 January 2027 | 1, 2, 3, 5, 6 |
| **NOT RUN** since 31 December 2026 | 4 and 7 to 17 |
| Required again before any freeze | All seventeen |

### A2. What was done

| Step | Result |
|---|---|
| Papers, decision sheet, specifications, validation protocol, architecture and data notes | Read again in full |
| Incident | Reconstructed from the command records: 490 requests, 398 addresses, 47 hosts |
| Vendor pages used in section 8 | Read again by readers that identify themselves |
| Follow-up tests, section 9.3 | Pages read. None was run |
| Fee dates | Read on SEC and FINRA pages and in two filings. Open steps are named in section 9.6 |
| Arithmetic | Session counts by year, fee per share, minutes inside each halt |
| Two fresh readers on the draft | 48 points: 25 from the first, 23 from the second. See A4 |
| Consistency | By script: statuses agree in Appendix A, section 6.1 and section 15, and all IDs are present. By eye: the deadlines of section 15.2 against Appendix A. Tables, links and section numbers, by script: sound |

### A3. What was not checked

- No vendor's data, so no statement about completeness.
- Interactive Brokers' pages.
- Anything that needs an account.
- The report has not been checked by anybody independent. Two readers in separate contexts read the draft. They are the same kind of model as the author.
- The corrections made after them were checked by the author alone.
- The second reader had no web access, so no reader checked the vendor, broker, regulator and fee statements of sections 8, 9.3, 9.6 and 11.
- The counts from Figures 3 and 6 of the ORB paper were not measured again.

### A4. What the two readers found in revision 2

Every point was looked up in the source before the text was changed.

| Reader | Task | Main points | Done |
|---|---|---|---|
| 1, 25 points | Does the draft answer the request, and does it agree with itself? | 16 March 2020 left out of the 12 March question; missing 09:35 bar described two ways; the scope of line 14; conditions of the conditional policy that cannot be tested; the second licensed source; wording that sounded as if variants were registered; `M-paper` listed for executable files; deadlines; no form lines for seven entries; a citation missing from the incident note | All taken up |
| 2, 23 points | Is every statement about the project and the papers true? | The conditional policy reopens a withdrawn option; the companion run cannot support a proposal today; classes that did not cover every session; consequences missing from lines 7, 8, 19 and 28; checks for `B0` and `B1` left out; a wrong fixture (S-6 and not A-53); a wrong page (ORB p.8 and not p.9) | All taken up |

Found right by the readers: the IDs and questions of all nineteen F0 lines, the seventeen test parts and their times, all other page references and figures from the two papers, Appendix A.7, and the totals of the incident note.

## Part B. Revision 1, 1 January 2027

1 January 2027. Everything here ran on a fresh clone or a throwaway copy. Nothing in the repository or in folders 01 to 10 was changed.

### B1. Repository

| Step | Result |
|---|---|
| Fresh clone of `main`, and `git ls-remote` | `9c69faeae346e0eb56319f94aa5faa0244ff63de` both times |
| `git status` of the clone at the end | Clean |
| SHA-256 of `07_synthetic_prototype/specs/MANIFEST.json` | `8417d5ef75c4ceb618bbc3ee055f13ae5b115c4ffd53bfb55f0ffa278077f369`, unchanged |

### B2. Programs run

| Command, in `07_synthetic_prototype` | Result |
|---|---|
| `python3 tools/build_specs.py --check` | 48 files, 0 differ |
| `python3 tools/check_states.py` | 0 problems |
| `python3 tests/validators.py` | 3,442 cases in 19 files, 0 without agreement |
| `python3 tools/run_fixtures.py --impl engine` | 5,919 expected outputs, 0 differ. A-Q1 has no expected output |
| `python3 tools/run_fixtures.py --impl independent` | The same |

**Not run in this phase:** `tests/causality.py`, `tests/mutants.py`, `tests/frozen_values.py`, `tools/compare_impl.py`, the halt script of folder 10, and any backtest. Their results on record are in folder 07 `reports/` and in folders 09 and 10.

### B3. Papers

| File in `01_source_material` | Pages | SHA-256 begins | Same as the public PDF |
|---|---|---|---|
| ORB paper, `ssrn-4416622.pdf` | 18 | `bb800b06` | Yes, byte for byte |
| SPY paper, `ssrn-4824172.pdf` | 43 | `865010df` | Yes, byte for byte |

No PDF was attached in the chat. These copies were used.

### B4. Measured again for this report

| Point | Method | Result |
|---|---|---|
| SPY Figure 5(b), 20 January 2022 | Pixels, 63.75 to the dollar | 13:30: price about 455.69, upper band about 455.25, VWAP about 456.6. 14:00: price about 0.09 above the band, which is within the resolution |
| SPY Figure 2 | Read from the image | Both days give the same trades under both H-06 readings. No evidence |
| Sessions in the ORB sample | Calendar computed from a holiday list (general knowledge) | 1,795. Number 1,057 is 16 March 2020 |

### B5. Web pages read twice

By a research helper first, then again by a separate reader: FINRA Regulatory Notice 26-10; the SEC's Rule 201 questions; Alpaca's pages on paper trading, historical data, the data FAQ, data plans and its Elite tier; Massive's pages on history, bars, prices and terms. They agreed on what the report uses. **Corrected in revision 2:** the first reading of the vendor pages used a browser's identity. Massive's price page showed only the $199 plan on the second reading, and the last part of its terms could not be read word for word.

Interactive Brokers' main site refused automated reading. Its facts come from a search index, or from two of its other sites, and are marked †. **Corrected in revision 2:** the vendor file of revision 1 also held facts from that site, read with a browser's identity. See the [incident note](INCIDENT_NOTE_2027-01-02.md).

### B6. Two fresh readers on the draft

See B7 for what they found and what was changed.

### B7. What the two readers found, and what was done

Both worked in separate contexts, are the same kind of model, and had read access only. Every point was checked against the source before the text was changed.

| Group | Main points | Done |
|---|---|---|
| Papers, repository, entries (20 points) | The 12 March conclusion had already been drawn in a reviewer's table in folder 08, so it is not new. "Eighteen of nineteen as built" was wrong: fifteen as built, three yes, one change. Three page references. Two missing targets for a 2016 start (SPY p.32, p.40). The 44 seconds is the declared wait and not the total delay. Missing alternatives in entries 9 and 29. Conditions missing from strong sentences | All corrected |
| Vendors, brokers, design, consistency (20 points) | Daily profit in a paper account would break the rule on looking at W4. Kill-switch level 2 would have removed the protective stop. Limits could have blocked exits. The run zone and the trading host were drawn as one place. The download did not wait for F0 in the roadmap. The R3 rule was described wrongly. Two states were overstated. Several vendor and broker cells said more than the research. Results in a public repository need the vendor's permission | All corrected |

Found right by the readers: the gate table, every other number in the results tables, all sixteen rows T-69 to T-84, all nineteen "built now" lines, the agreement of recommendations and confidence between section 6, section 15 and Appendix A, the halt times and the fee figures.

They read the draft and not the corrected text. The corrections were checked by the author alone.
