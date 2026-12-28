# What was done about the audit findings

**Prototype, provisional configuration.** 28 December 2026. The findings are in `AUDIT_MEMO.md`. None was blocking. Corrections were made by the engine's author, so they need a second look: see the last section.

| Finding | Done |
|---|---|
| AUD-01 entry and exit at the same print | Conflict in the register. Recorded as IC-83 and built as SPEC §2.6 says. **Your decision.** The causality test now lets through this case only, and counts it |
| AUD-02 class of a code file | IC-88. The class rests on processed days only; how a skipped day counts stays with F-B12. Both programs changed |
| AUD-03 stop touched exactly | Fixture S-1 |
| AUD-04 which cost is charged | Fixture S-2, with four different costs |
| AUD-05 other wrong rules that passed | Fixtures S-3 to S-8. Each wrong rule is now a planted fault in `tests/mutants.py` |
| AUD-06 `λ_stop` check never ran | It runs. The ledger row now has the time the closing order goes live |
| AUD-07 checks that could not fail | Replaced: every missing minute must be in the log, every order and exit price must be a price of the bar it names, a notice is used only once it has arrived, no order goes into a known halt or restriction, an order comes after its inputs. Ledger rows are counted apart, so the total is now a count of checks. The check that tested a constant is gone |
| AUD-08 stale report | Written again. Every saved report now names the specification version and the hash of the program it ran |
| AUD-09 missing fields | `equity_status` is on every order row (IC-85). The ledger has `total_delay`, `gap_context`, `fill_price_source`, the source of the gap class, both legs of every trade, and every window observation with its status |
| AUD-10 narrow perturbation tests | All three kinds of data, `E0`, `E1` and `E2`, random settings, `G-halt` in the window test, and sizes checked against `A_0`. Ledger checks still run on the engine only, and the report says so |
| AUD-11 undefined values accepted | IC-86 and IC-87. Both programs refuse them |
| AUD-12 which decision a convention touches | Table in the conventions, section 18 |
| AUD-13 conflicts built one way | They stay open. **Your decision** |
| AUD-14 module lists | V-8.5 and R-2.3 added. Sections that are in no module are listed in the conventions, section 19 |
| AUD-15 figures not produced | Listed in the conventions, section 19. **Not built.** The status of each window date is now in the ledger |
| AUD-16 settings missing from reports | The comparison reports list every setting combination and how often it ran. The fixture report points to the fixture files, which hold their runs |
| AUD-17 state labels | Not changed. You reviewed that register at S0, so the two notes go to you: `target_R` carries a label that is not one of the four, and `M-paper` is called an alternative although the paper files fix the cap at 4 |
| AUD-18 trial-ledger schema | A third value for `equity_rule`: "as coded (notebook and code files)" |
| AUD-19 false comments | Corrected |
| AUD-20 log entry from an unusable source | Corrected |
| AUD-21 adjoining halt records | Stated as a convention, IC-84. Behaviour unchanged |
| AUD-22 stale text | Status, README and triage log updated |

## Not covered

- No separate auditor has read these corrections. They were checked by the tests, by the planted faults and by the blind implementer working from the same new text.
- The auditor did not read the independent program and could not confirm that it was written blind. The record for that is how the work was set up: a separate workspace holding `specs/` and `schemas/` only.
