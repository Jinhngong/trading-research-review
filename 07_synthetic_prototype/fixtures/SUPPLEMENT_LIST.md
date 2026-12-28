# Supplementary fixtures

**Prototype, provisional configuration.** These rows are not in VAL §2. They were added on 28 December 2026, after planted faults and the read-only audit showed what the 118 listed fixtures do not test. They change no listed row. They are proposed for the list at its next revision.

| # | Case | What the text decides |
|---|---|---|
| S-1 | Strategy A, every file. A bar's low (long) or high (short) exactly at the stop; the same bar one cent short of it | Touch stops, one cent short does not (F-A4; SPEC §1.3 for the notebooks, whose stop is a double) |
| S-2 | `-exec` files, cost scenario `fixture` with four different figures, for example `s_in` 0.03, `s_out` 0.005, `s_stop` 0.05, `c` 0.001. Strategy A: a stop, a target, a scheduled exit and a fill at or beyond the stop, long and short. Strategy B: a signal exit, a reversal and a scheduled exit, long and short | Which cost each leg pays (SPEC §2.3, §4.6, §5.1, §5.2) |
| S-3 | A missing fill-reference bar of an opening order. `SG-nextbar` with class `G-halt`; `SG-reopen` with class `G-notrade`. Strategy A and B | Each sensitivity applies to its own class only; the outcome is that of `F-AX3` (SPEC §2.5, IC-22) |
| S-4 | A second-source bar for a minute inside a halt record. The table gives the minute as `G-halt`, as `G-data`, as `G-notrade` and not at all | The record governs, nothing is recovered (SPEC §4.8, IC-64) |
| S-5 | A close below its own bar's low: in the decision bar, in a window bar and in the last bar of the previous session (Strategy B); in a Strategy A bar | Invalid in Strategy B, used as delivered in Strategy A (SPEC §4.5, §4.8, IC-07) |
| S-6 | An opening order whose `decision_ts` equals the recorded resumption; whose `decision_ts` equals the halt's start plus the feed delay; and one thousandth of a second before each. Strategy A and B | IC-17 |
| S-7 | A cell of several priced sessions whose equity rises, falls and rises again, so that the peak is not the starting value. Compounding, and `fre` | Maximum drawdown as a positive fraction of the running peak, with the other four figures (VAL §8.1, IC-67, INTERFACE §3.5) |
| S-8 | Strategy A, a planned risk at which the risk term and the cap term are equal | `size_rule` and no `cap_bound` (IC-30) |
| S-9 | Code files. The only unresolved day is one the listing skips. Separately, the only unresolved day is one it processes | The class is `null` in the first case and `incomplete` in the second (IC-88) |
| S-10 | Bars missing from the entry's own next minute to the close, class `G-notrade`. Strategy A and B | The conflict IC-83, as built |
| S-11 | An order sent while equity is known, and one sent while it is unknown | `equity_status` on the order row (IC-85) |
| S-12 | Refusals: a `Grid` level that VAL §5 does not have; `s_in` unlike `s_out` in `Grid`; a `fixture` cost below zero; a `fixture` margin that is not a number, and one of zero; an extra key in `cost`. One `Grid` set that is allowed | IC-86, IC-87 |
