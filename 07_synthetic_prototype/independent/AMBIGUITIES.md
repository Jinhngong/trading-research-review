# Points where the text leaves a choice

Prototype, provisional configuration. Blind independent implementation (gate S4). Written from `specs/` and `schemas/` only. In line with version 0.4 of the conventions (IC-01 to IC-88) and of the interface.

Point numbers do not change. An open point carries the same number in the code, on a line marked `# AMBIGUOUS:`. A settled point has no such line; the code cites the convention instead. None of these readings is approved, and none was chosen by a result.

## 1. Open

Both points are new in version 0.4 and concern faulty runs only. No figure of a valid run depends on them.

| No. | Passages | Readings | Built |
|---|---|---|---|
| AMB-41 | IC-87; INTERFACE §2 ("Notebook and code files start at `history_start` and ignore `first`") | A notebook or code file run whose `first` is not a calendar session, or is out of order: the loader stops, or `first` is ignored | Ignored. IC-79 treats the other ignored fields the same way |
| AMB-42 | IC-80; IC-87; INTERFACE §2 ("Refusals") | A run that would be refused, on data or dates that stop the loader: a refusal, or an error | The refusal. It is decided from the run and the specification file, before the data is loaded |

Two passages that pull apart, where a later convention decides and is built:

- IC-42 writes `literal_input_unresolved` on a skipped day because of rule 4 of SPEC §4.10. The same rule says that the flag makes the cell `incomplete`. IC-88 leaves the class `null` when only skipped days carry it. An output can therefore show the flag and no class.
- IC-10 and IC-76 would flag a recovered 09:30 bar in a warm-up session of Strategy B. IC-14 says a warm-up session carries no flag.

## 2. Settled by version 0.4

"Same" means that the reading already built is the one the text now states.

| No. | Point | Settled by | Effect on the code |
|---|---|---|---|
| AMB-15 | `SG-nextbar` finds no bar under `notrade_record = unpriced` | IC-24 | Same |
| AMB-22 | A notebook share count that is not a finite number | IC-69 | Same |
| AMB-25 | A price of zero or less that a listing does not use | IC-41 | Same inside the regular session. **Changed** after an early close: such a price, or a close outside its range, now makes the day `unresolved` too |
| AMB-40 | Flags at an undefined band while an order is working | IC-78 | Same |
| AMB-01 | `Grid` values off the listed levels, settled in version 0.2 as accepted | IC-86 | **Changed**: refused. The new scenario `fixture` takes any four values |

Other changes of version 0.4 that were on no list: `equity_status` on every order row (IC-85); an extra key in `cost` or `margin` is refused, and dates that are not calendar sessions in order are an error (IC-87); a code file is `incomplete` through its processed days only (IC-88). IC-83 and IC-84 were already built that way.

## 3. Settled by version 0.3

| No. | Point | Settled by | Effect on the code |
|---|---|---|---|
| C-1 | Decisions after an extended order that found no bar | IC-25, IC-54 | Same |
| C-2 | A certain zero left unpriced by a later unknown input | IC-75, listed as a conflict | Same |
| C-3 | Fill class under an `SG` lifetime | IC-36, IC-50 | Same |
| C-4 | `PC_raw` with an undefined status | INTERFACE §3.1, IC-60 | Same |
| C-5 | Arithmetic after a price that is not a number | IC-69 | Same |
| C-6 | Recovery inside a halt record | IC-64 | Same |
| C-7 | What "logged" means | IC-81 | Same: nothing is written |
| C-8 | Version numbers | All files say 0.3 | None |
| AMB-02 | A field given to a file that does not have it | IC-79 | Same |
| AMB-03 | `lambda_stop` at `E0` | IC-79 | Same |
| AMB-04 | An invalid volume | IC-80 | Same |
| AMB-07 | `G-notrade` inside a halt record | IC-64 | Same |
| AMB-08 | An out-of-range last close at B's scheduled exit | IC-07 | Same |
| AMB-09 | B's fill-reference bar | IC-07 | Same for an open outside its range. **Changed** for a close outside its range: the bar counts as missing with `G-data`, also when a search meets it |
| AMB-13 | A recovered observation in a window that was not formed | IC-76 | Same |
| AMB-19 | A closing order whose search fails | IC-77 | Same |
| AMB-26 | Flags at an undefined band while an order is working | IC-78 | Same. The word "alone" opened AMB-40 |
| AMB-28 | Where the band audit starts | IC-82 | Same |
| AMB-34 | `lifetime_rule` after a search that ends at a `G-data` minute | IC-53 | Same |
| AMB-35 | A recovered date in the window of an unresolved decision | IC-76 | Same |
| AMB-36 | Input status of a day outside the calendar | IC-70 | Same |
| AMB-37 | A price that is not a number on the first day | IC-69 | Same |
| AMB-38 | A recovered minute that nothing read | IC-65, IC-10 | Same |
| AMB-39 | Flag after a search that ends at a `G-data` minute | IC-21 | Same |

Not a point of this list before: IC-76 says a notebook reads its first six rows together. **Changed** on a day without a direction: a recovered sixth row now sets the flag.

## 4. Settled by version 0.2

| No. | Point | Settled by | Effect on the code |
|---|---|---|---|
| AMB-01 | `Grid` values off the listed levels | INTERFACE §2 | Same. Reversed in version 0.4 |
| AMB-05 | A source that cannot be used contradicts nothing | IC-63 | Same |
| AMB-06 | A second-source bar inside a halt record | IC-64 | **Changed** for an invalid primary bar: not recovered any more |
| AMB-10 | `strict` with a `G-data` minute after the latest bar | IC-66 | Same |
| AMB-11 | A missing dividend amount in `.code` | IC-60 | Same |
| AMB-12 | A `G-data` decision bar is listed alone | IC-57 | Same |
| AMB-14 | Expiry when an extended search meets a `G-data` minute | IC-53 | Same. The `lifetime_rule` shown there **changed** |
| AMB-16 | Fill class of an order that was not extended | IC-50 | Same |
| AMB-17 | An `SG-nextbar` order in B that finds no bar | IC-54 | Same |
| AMB-18 | An unknown input while an order is working | IC-59 | Same |
| AMB-20 | Sign of `max_drawdown` | IC-67 | Same |
| AMB-21 | Figures with nothing to describe | IC-67 | **Changed** for a cell with no evaluated session: it has no class |
| AMB-22 | First row of a notebook; direction on a short day | INTERFACE §3.1 | Same. The last part was settled in version 0.4 |
| AMB-23 | Flag of a tie in a notebook | IC-46 | **Changed** for the session, which now carries it too |
| AMB-24 | A price that is not a number inside a code file's VWAP | IC-69 | Same; not compared |
| AMB-27 | Known halt before zero size in B | IC-56 | Same |
| AMB-29 | Both halves of a reversal are recorded | IC-55 | Same |
| AMB-30 | `pc_carried` in a settled session | IC-51 | Same |
| AMB-31 | A day the calendar does not list | IC-70 | Same |
| AMB-32 | Flags of an unresolved decision | IC-58 | **Changed**: they are empty |
| AMB-33 | `lambda_stop` of 60 s or more | IC-74 | Same |

IC-45 (a negative notebook share count is not tested) and IC-69 (a price that is not a number after an early close) also **changed** the code in version 0.2.
