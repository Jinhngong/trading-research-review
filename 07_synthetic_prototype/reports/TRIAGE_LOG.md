# Triage log, synthetic prototype

**Prototype, provisional configuration.** 28 December 2026. Synthetic data only. Nothing here is a research result.

R9 §9.1 step 5 asks for exactly one cause per mismatch: **specification** (the text allowed two readings), **fixture** (the expected output was wrong) or **implementation** (the code did not follow the text). A specification cause is fixed in the text, never in a fixture and never by making one program copy the other.

## 1. Mismatches

| # | Where | What differed | Cause | What was done |
|---|---|---|---|---|
| T-01 | Engine, fixtures B-26, B-28, B-30, B-44 (39 outputs) | The session flag `pc_carried` was never raised. SPEC §4.8 case 2 asks for it | Implementation (engine) | Engine corrected |
| T-02 | Independent, fixtures A-7, A-18 (4 outputs) | A notebook session did not repeat the `ambiguous_bar` flag of its trade | Specification: INTERFACE did not say | IC-46 |
| T-03 | Engine against independent, 80 of 2,032 runs | `or_low` and `or_high` when no session could be described: five nulls, or one null | Specification: no text | IC-67 |
| T-04 | Engine against independent, 3 of 2,032 runs | `PC_raw` in `.code` on an ex-dividend date with no amount: null, or the known raw close | Specification: SPEC §4.8 undefines `PC` only, and INTERFACE was silent on `PC_raw` | IC-60. Engine changed |

Found by reading version 0.2 of the conventions against the engine, before any test showed them:

| # | Where | What was wrong | Cause | What was done |
|---|---|---|---|---|
| T-05 | Engine | An adjusted or unproven second source turned a `G-notrade` minute into `G-data` | Specification: SPEC §4.8 allowed both | IC-63. Engine changed |
| T-06 | Engine | A minute inside a halt record, listed as `G-data` or unclassed, could be recovered | Specification | IC-64. Engine changed |
| T-07 | Engine | After an `SG-nextbar` order that found no bar, Strategy B acted again at later decisions | Specification | IC-54. Engine changed |
| T-08 | Engine | Expiry shown for a search that ended at a data gap | Specification | IC-53. Engine changed |
| T-09 | Engine | A `Grid` cost below zero was accepted | Specification | INTERFACE §2. Engine changed |
| T-10 | Causality test, assertion 15 | The test required `PC_raw` to be null whenever `pc_status` is `undefined`. VAL §3 does not ask for that | Test | Test corrected after IC-60 |
| T-11 | Engine against independent, first rare-event set, 1 of 1,140 runs | A halt with no recorded resumption ended the search for a later bar at once, so a `G-data` minute after it was not seen (IC-21) | Implementation (engine) | Engine corrected |

Found by larger rare-event comparisons, against the first and second versions of the independent program:

| # | Where | What differed | Cause | What was done |
|---|---|---|---|---|
| T-12 | Engine against independent, rare sets | Flags of a decision whose band is unknown | Specification: nothing said what such a row shows | IC-58 |
| T-13 | Engine against independent, rare sets | `recovered_second_source` at a decision that stays unresolved, and on a notebook day without a direction | Specification: nothing said what counts as read | IC-76 |
| T-14 | Engine against independent, 1 of 1,710 runs | `lifetime_rule` of an order whose search ended at a data gap under `nextbar_fill` | Implementation (engine): IC-53 already said it | Engine corrected |

Found by the read-only audit (`AUDIT_MEMO.md`):

| # | Where | What was wrong | Cause | What was done |
|---|---|---|---|---|
| T-15 | Both programs | A code file's class became `incomplete` on a skipped day, which rests on F-B12 | Specification: INTERFACE said so | IC-88. Both changed |
| T-16 | Both programs | Order rows had no `equity_status` | Specification: INTERFACE left it out | IC-85. Both changed |
| T-17 | Both programs | Cost, margin and date values that no rule defines were accepted | Specification | IC-86, IC-87. Both changed |
| T-18 | Engine | An unusable second source still left a log entry | Implementation (engine) | Engine corrected |
| T-19 | Causality tests | Checks that could not fail, one that never ran, and tests narrower than VAL §3 | Test | Tests corrected and extended |

Found while these corrections were made:

| # | Where | What was wrong | Cause | What was done |
|---|---|---|---|---|
| T-20 | Engine, rare set | A crash when two halt records start together and one has no resumption | Implementation (engine) | Engine corrected |
| T-21 | Engine against independent, by reading | Two halt records over one minute with different ends: the first, or the later one | Specification: no text | IC-84. Engine changed |
| T-22 | Engine | A bad price after an early close did not make a code-file day `unresolved` | Implementation (engine): IC-41 says "wherever it stands in the day" | Engine corrected |
| T-23 | Planted-fault runner | It never ran the ledger checks, and its share of the seeds held no rare sets. Three planted faults were missed for that reason only | Test | Runner corrected. All three are caught |

No mismatch was put down to a fixture. One question from the supplementary fixtures (S-8, the size rule at a tie) was closed in IC-30.

## 2. What the text left open

The fixture authors and the blind implementer raised more than 80 points, many of them the same. Each is now a numbered convention in `specs/rules/IC_IMPLEMENTATION_CONVENTIONS.md` (IC-43 to IC-70 and IC-76 to IC-88), or a field the fixtures leave unasserted. The conventions are mine, provisional and not approved. None was chosen by looking at a profit figure.

## 3. Conflicts in the register

Two passages disagree. One reading is built. None is settled.

| # | The two passages | Built | If you choose the other |
|---|---|---|---|
| IC-71 | A price above the upper band and exactly on VWAP, no position. SPEC §4.1 and VAL B-7: no entry in any file. SPEC §4.2: `B0-paper` and `B1-paper` test the band only | §4.2: they enter | One case of B-7 and one comparison in each program change. Trades change in five files |
| IC-72 | A flat first candle with bar 09:35 lost to a data gap. SPEC §2.7 table: unpriced. The principle above that table: zero | The table | One test order in each program changes |
| IC-73 | The observed range. VAL §8.5: "the priced sessions of the same cell". The same section keeps later zeros out of every descriptive figure | Sessions before the first unpriced one | Two figures of an incomplete cell change |
| IC-75 | Strategy B, `SG-nextbar` or `nextbar_fill`. An order that never fills works to the close, so the result is a certain zero (the principle of SPEC §2.7). A later unknown input leaves any other session unpriced | Unpriced | A few sessions become zeros, in these two sensitivities only |
| IC-83 | Nothing trades from the entry to the close. SPEC §2.6 prices the exit at the close of the latest bar, which is the entry's own. VAL §3 assertion 7 forbids that | SPEC §2.6, with the flag `scheduled_exit_carried` | Such sessions would need another price or no return |
| IC-74 | SPEC §2.3 sets no upper limit on `λ_stop`. At 60 s or more, the closing order is live only after the open that prices it | Accepted | One more refusal |

## 4. Gaps in the register for its next revision

- Both notebooks' share count, the five-row test, the direction and entry lines and the short-side expressions are not in SPEC §1.3 (IC-04, IC-05, IC-43, IC-44).
- `target_R` of `A-nb2025` is a parameter of the notebook and is not in the configuration register.
- Two sensitivities that SPEC names are not in the configuration register: a short entry taken under the short-sale restriction, and a scheduled exit at the last bar's open. Neither is built.
- SPEC has no short-sale rule for Strategy B.
- SPEC gives `Paper cost` no value for `s_stop` (IC-34), and VAL §8.1 names a hit rate it does not define.
- VAL B-46 names a field `vol_window_source_dates`. The interface calls it `vol_dates`.
- VAL B-40 lists the unresolved code-file sessions as `s+1` to `s+16`. IC-41 also makes `s` unresolved.
- VAL B-58 says `literal_input_status` is `resolved` on every day. The file's first day has no status, because it is not processed.

These are notes for a later revision. Folder 06 was not changed.

## 5. Limits

- The engine, the fixtures and the independent program were written by the same model family in separate contexts. A misreading they share would not show up as a mismatch. Your review at S1 is the check on that.
- The interface and the conventions were written before the fixtures by the engine's author. They settle points of form for everybody.
- The conventions from version 0.2 on were written after the first comparison. The blind implementer received the new text and no result, fixture or engine code.
- NOT VERIFIED: what the authors' own listings do with prices that are not numbers, and `round` at an exact half (B-40, SPEC §4.10).
- Withheld until F-B12 is confirmed: the second output of B-63, one clause of B-55, the other-output clause of assertion 21, and two sentences of VAL §8.5.
