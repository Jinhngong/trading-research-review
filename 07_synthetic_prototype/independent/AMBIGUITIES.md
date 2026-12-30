# Points where the text leaves a choice

Prototype, provisional configuration. Blind independent implementation (gate S4). Written from `specs/` and `schemas/` only. In line with version 0.6.2 of the conventions (IC-01 to IC-94) and of the interface, 30 December 2026, revision 10.1.1 of the register.

Point numbers do not change. An open point carries the same number in the code, on a line marked `# AMBIGUOUS:`. A settled point has no such line; the code cites the convention instead. None of these readings is approved, and none was chosen by a result.

## 1. Open

It does not change a figure of an ordinary run on well-formed data with the delivered files.

| No. | Point | Passages | Readings | Built |
|---|---|---|---|---|
| AMB-61 | An extra key inside `delays` | IC-87 names `cost` and `margin` only; `run.schema.json` allows no other key and gives no consequence | Refused; ignored | Ignored |

### Recorded conflicts, built as before

IC-17 (the end of a halt counts from the recorded time), both halves of IC-91 and IC-93 (`SX-adv` can be the entry's own print) were checked against SPEC §2.3, §2.5 and §2.6 with their new paragraphs. The program already did what the text calls "built". No rule was changed. Tests: `OpenPointsOfSection15`.

SPEC §4.6 now says that a scheduled exit can be priced in the bar of its own entry in cases 7a and 7b, that no signal exit can in an executable file, and that the open and the close of one bar can be one print or two. The program already did this. No rule was changed.

IC-83 with its additions (Strategy A in 7a and 7b, "reached" by the file's own test, and a fill at or beyond the stop with no later bar): the program already did this. Tests: `LevelsBeforeAnExitInTheEntrysBar`.

The two items that version 0.6.1 added to IC-83 change nothing either. *A level that a bar reached comes first*: `strategy_a._hold` tests the stop and the target of every bar from the entry's bar on, and the scheduled exit is reached only when no bar was hit. *What a bar cannot show*: no rule asks whether the open and the close of a bar are one print or two, no comment or test claims it, and a bar with four equal prices has no branch of its own. Tests: `EntryBarWithFourEqualPrices`. All cases of IC-83 stay provisional and unapproved.

### Provenance

Correction by the coordinator: when the `gap_class` passage of INTERFACE §3.4 was changed, the coordinator had already seen a difference between the two programs, and the statement that it came from "a question about the text" and from no program's result was false; no figure and no value beyond the text was given to me.

Some of the changes in section 5 also follow from differences between the two programs, found by a reviewer. I was not told which.

Version 0.6.1 (section 3): the review of the published version used points AMB-59 and AMB-65 of this list. The coordinator told me that the texts of IC-63 and IC-94 were written after the author had seen that the two programs differ on AMB-59 and on some edits of a specification file. I was given the text and no figure, and not which program did what.

AMB-66 to AMB-69 (section 3): the sentences of IC-94 that settle them were written from my report on these points, and all four say what this program already did. That the program agrees with the text on them is therefore agreement with my own reading. It confirms nothing independently, and neither does an agreement between the two programs on these four points.

Version 0.6.2 (section 2): the sentences on the name of a label and on the block `manifest_fields` come from a review that compared programs. Agreement on them, of this program with the text or of the two programs with each other, confirms nothing independently.

AMB-70 and AMB-71 (section 2): the sentences of IC-94 that settle them were written from my report and say what this program already did. Agreement on them is agreement with my own reading and confirms nothing independently.

One remark on IC-83, with no effect on what is built: the three cases are complete for sessions that end at 16:00 or 13:00. A calendar with a close one minute after an ordinary fill reference would give an ordinary scheduled exit in the entry's bar. No such early close exists.

Not checked, because the texts are not in this folder: VAL §3 (assertion 7 and its case 7a), VAL §5, VAL §7 and DEC. IC-83, IC-86, IC-90 and IC-91 are the only source used for what they say.

### Does the program do what IC-83 says?

Yes, and no rule was changed for version 0.6. The sentences that decide:

| Case | Decided by | Where |
|---|---|---|
| 7a | SPEC §2.6, scheduled exit, row `G-notrade`; IC-28; IC-91 for a halt that begins inside the last minute | `orders.scheduled_exit` |
| 7b | SPEC §2.5, "Proxy price"; IC-21; SPEC §2.6 for a last bar that exists | `orders.price_opening`, then `scheduled_exit` |
| 7c | SPEC §4.2 at `p[τ]`; IC-26 (a fill bar before `τ` is no longer working) | `strategy_b._Day` |
| Stop or target in the entry's bar | SPEC §1.1 and §2.3, the scan starts at the fill bar | `strategy_a._hold` |
| Fill at or beyond the stop | SPEC §2.3 and §2.5: bar `b + 1` or later, else `G-data` | `strategy_a._exit_through_stop` |

## 2. Version 0.6.2 (30 December 2026)

Only IC-94 changed. No trading rule is concerned. Tests: `tests/test_version062.py`.

| No. | Point | Settled by | Effect on the code |
|---|---|---|---|
| none | The name of a label | IC-94, "One label, one state": the text before the first comma, without the white space around it, compared without regard to case | **Changed**: white space around the name is cut off. It counted before, so `" grid "` under `not_built` was let through |
| none | What `manifest_fields` may be | IC-94, "The block `manifest_fields`": its two fields in an `-exec` file, `null` in every other, and no block may be missing | Same |
| AMB-70 | Which characters are white space around a name, and what case means beyond A to Z | IC-94, "One label, one state": those of Unicode, as `str.strip` and `str.casefold` apply them | Same |
| AMB-71 | Whether the ID of the run or the key `spec_id` inside the file decides that a file is an `-exec` file | IC-94, "The block `manifest_fields`": the ID under which the run names the file; the key is not read for this | Same |

## 3. Version 0.6.1 (30 December 2026)

| No. | Point | Settled by | Effect on the code |
|---|---|---|---|
| AMB-59 | An invalid volume in a second source that cannot be used | IC-63 and IC-80: such a source is not read, so nothing in it stops a run | Same. The two fields are now compared with exactly `false` and `true` |
| none | What an invalid volume is | IC-80, kind by kind, in every row of the primary and of a usable second source | Same |
| AMB-65 | A file whose blocks contradict each other | IC-94, items 2 and 3 | **Changed** for item 2: a label in two of the places in use, `defined_alternatives` and `not_built` stops the program, compared by the name before the first comma and without regard to capitals. Same for item 3, a setting that `fixed` follows |
| AMB-63 | The keys of a file beside its three blocks | IC-94, "Outside the three blocks" | **Changed**: the program compared `spec_id` with the file name and took `strategy` and `family` from the file. It now takes all three from the spec ID and reads no key beside the blocks |
| AMB-64 | How deep "a missing or unknown key" goes | IC-94, "Keys" | Same: every level, and only `note` may be absent |
| AMB-66 | An implemented scenario in the other list of its field | IC-94, "A scenario in the other list": it may stand in either, a run can ask for it in both, and the cap table names the margin scenarios of both lists and no other | Same |
| AMB-67 | How far "two labels are the same when their names are" reaches | IC-94, "One label, one state": names serve the test for contradictions only; everywhere else a label counts as it is written | Same |
| AMB-68 | A label that stands twice in the same list | IC-94, the same item: no contradiction | Same |
| AMB-69 | Whether `note` must be there | IC-94, "Keys": only `note` may be left out, and no program compares what it says. The sentence that contradicted this is gone | Same |
| AMB-58 | An unfit specification file and a run that would be refused | IC-94, "Order" | Same: the error first, except for `unknown_spec` |
| none | The rows of a source that cannot be used have another form | IC-87, second item | Same: not looked at |

A consequence of AMB-63, not a gap in the text: `A1-paper.touch` and `A2-paper.touch` hold the same three blocks, and so do the two `.through` files. When the block of one stands in the file of the other, the program does not notice. The text leaves that to `tools/build_specs.py --check`, which is not in this folder.

## 4. The last text of version 0.6 (29 December 2026, 02:46)

| No. | Point | Settled by | Effect on the code |
|---|---|---|---|
| none | A second-source bar that fails its test, in a `G-notrade` minute | IC-92, as reworded | **Changed**: the minute is now `G-data` and stays missing. It kept its class before. Not inside a halt record (IC-64), and not from a source that cannot be used (IC-63) |
| AMB-57 | A value in `settings` or in the manifest fields that the program does not know | IC-94, first item | **Changed**: `frozen.py` now tests the three blocks. Each value and each alternative or scenario must be one that is built. The caps and `target_R` are taken from the file |
| none | A cost scenario that the file does not list | IC-94, first item | **Changed**: refused with `cost_not_defined`. The program had its own list. A margin scenario or an alternative that the file does not list was refused already |
| none | Missing and unknown keys | IC-94, second item | **Changed** for `settings` and the manifest fields; same for `fixed` |
| none | `vol_returns`, `vol_divisor`, and `position_rule` and `previous_close` in `-exec` files | IC-94 with SPEC §4.6 and §4.9 | **Changed**: compared with what the setting's name stands for. They were taken from the file, whatever the setting said. Confirmed by version 0.6.1 (AMB-65) |
| AMB-53 | A price that is no string | IC-87, second item: a fault of the input, and what a program does is not defined. Agreed | Same: an error |
| AMB-54 | A dividend `amount` that is neither `null` nor a decimal string | The same item. Agreed | Same: an error |
| AMB-56 | Two rows for one minute, or two calendar entries for one date | The same item: for the audit at R2 to find. Agreed | Same: the last one counts |
| AMB-60 | The 1% in `R_budget` | IC-94: it is `risk_fraction`. Agreed | Same |
| AMB-62 | A second-source bar for a minute after an early close | IC-92: "any minute of a regular session". Agreed | Same: not used |

## 5. The texts before it, 29 December 2026, 01:17 to 01:31: IC-92, IC-94 and four items of IC-87

The item numbers of IC-87 in this table are those of that text. The item on the form of the data came later and stands second now.

| No. | Point | Settled by | Effect on the code |
|---|---|---|---|
| none | What a second-source bar must pass | IC-92 | **Changed**: one test for every file and minute. Before, a bar with valid prices filled a missing minute also when its open or close lay outside its range; for an invalid delivered bar only the IC-07 test of the strategy was made |
| none | A passing bar and the class `G-notrade` | IC-92, last sentences | Same: every minute, every file, and no recovery inside a halt record |
| none | A decimal string | IC-87, first item | **Changed**: `1e3`, `.5`, `+1`, `5.` and strings with a space were read as numbers, in prices, delays, `lambda_stop`, `Grid` and test inputs |
| AMB-51 | A JSON number in the run | IC-87: not defined | **Changed**: refused with the field's reason, as a test input is. It was read as the decimal it shows |
| none | Two dividend records for one date | IC-87, second item | **Changed**: an error. They were added up |
| none | A field that should hold an object | IC-87, third item | **Changed** for `overrides` and `delays`, where an empty list, `""`, `0` and `false` counted as nothing. Same for `margin`, `cost` and `test_inputs` |
| AMB-55 | `delays` that is no object, at `E0` or in a file without delays | IC-87, fourth item, added while this was being built | Not looked at. Same as before this round; a stricter reading was built for a short time and removed |
| none | The `fixed` block | IC-94 | **Changed**: `frozen.py` lists every key of every file. A key that is missing or unknown, a text the program was not written for, or a number of the wrong form stops it with `SpecError`. Passed over before: `entry_bar`, `exit_scan_from`, `level_of_record`, `stop_exit_of_record`, `fill`, `sizing`, `arithmetic`, `skip_test`, `rounding`, `volatility`, `target_test` in `-exec` files, `position_rule` in code files, and `target_vol` and `max_leverage` in `B1` code files. An unknown text in `target_test`, `previous_close`, `listing`, `sizing_type` or `bars_after_early_close` ran as the other branch. Lengths of the windows had a default in the code |

How each key of `fixed` is treated now. *Taken from the file*: `A_0`, `risk_fraction`, `cap`, `target_R`, `tick`, `commission_per_share`, `slippage_per_share`, `min_commission_per_order`, `window`, `vol_target`, and `target_vol` and `max_leverage` in `B2` code files. *Taken, among the texts the program knows*: `target_test` (paper and notebook), `bars_after_early_close`, `position_rule` and `previous_close` (paper files), `listing`, `sizing_type`. *Compared*: everything else. `sizing` must repeat the cap and the volatility target of the same file, and `skip_test`, `rounding` and `volatility` must be those of its `listing`.

## 6. Settled by version 0.6, first text

| No. | Point | Settled by | Effect on the code |
|---|---|---|---|
| AMB-41 | `first` of a notebook or code file run | IC-87 | Same |
| AMB-42 | A refusal, or an error of the data or dates | IC-87 | Same: the refusal comes first |
| none | A skipped day with a flag and no class | IC-42, last sentence | Same |
| AMB-45 | `target_R` inside `overrides` at the file's own value, first read as refused | IC-89, last bullet, as reworded on 29 December 2026 | **Changed**: accepted, and it changes nothing |
| AMB-43 | `test_inputs = {}` | IC-89: the same as none | Same, except that the output now shows `null` (AMB-52) |
| AMB-44 | A test input given as a JSON number | IC-89: refused | **Changed**: accepted before |
| AMB-46 | `ann_return` too large for a double | IC-90: `null` | Same |
| AMB-47 | A last minute listed `G-notrade` with a halt in force at the close | IC-91 and IC-83: the class of the minute decides. IC-91 is a recorded conflict and waits for a decision | Same |
| AMB-48 | Strategy B, a `G-data` minute after the last decision | IC-28: no effect while the last regular bar exists, or when a later bar exists; unpriced when it lies after the latest bar | Same |
| AMB-49 | A notebook day of exactly six rows | IC-83, scope sentence | Same |
| AMB-50 | The `settings` of a refused run | INTERFACE §2: the file's own values, before any override | **Changed** for a run refused after its overrides were accepted, which showed the changed settings |
| none | A recovered bar read by a warm-up session | IC-76, last item: no flag | Same |
| AMB-51 | A JSON number in the run's own `delays`, `lambda_stop` or `Grid` cost | IC-87, last two sentences: it breaks the form of a run, and what a program does with it is not defined | Same at that time: read as the decimal it shows. See section 5 |
| AMB-52 | What the output shows for `test_inputs = {}` | INTERFACE §3: `null` | Same |

**Changed** in version 0.6: a target multiple and `A_0` in `overrides`, and the scenarios called `fixture`, are refused and have become test inputs (IC-89). A starting capital below zero is refused. `A_0` is no longer listed among the `settings` of an output, because it is in `fixed` and not a setting. The figures of IC-90 are new. A fill-reference minute at or after the close has the `gap_class` `none`, also when the data set lists a class for it (INTERFACE §3.4); the class listed there was shown before.

## 7. Settled by version 0.4

"Same" means that the reading already built is the one the text now states.

| No. | Point | Settled by | Effect on the code |
|---|---|---|---|
| AMB-15 | `SG-nextbar` finds no bar under `notrade_record = unpriced` | IC-24 | Same |
| AMB-22 | A notebook share count that is not a finite number | IC-69 | Same |
| AMB-25 | A price of zero or less that a listing does not use | IC-41 | Same inside the regular session. **Changed** after an early close: such a price, or a close outside its range, now makes the day `unresolved` too |
| AMB-40 | Flags at an undefined band while an order is working | IC-78 | Same |
| AMB-01 | `Grid` values off the listed levels, settled in version 0.2 as accepted | IC-86 | **Changed**: refused. The scenario `fixture`, which took any four values, became a test input in version 0.6 |

Other changes of version 0.4 that were on no list: `equity_status` on every order row (IC-85); an extra key in `cost` or `margin` is refused, and dates that are not calendar sessions in order are an error (IC-87); a code file is `incomplete` through its processed days only (IC-88). IC-83 and IC-84 were already built that way.

## 8. Settled by version 0.3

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

## 9. Settled by version 0.2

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
