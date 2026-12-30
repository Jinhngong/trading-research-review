# Evidence register

**Prototype, provisional configuration.** Version 0.6.2, 30 December 2026. Checklist item 3.2.

What each implemented rule rests on. The rules themselves are in `specs/rules/`; this file only says how good the ground under them is.

| Label | Meaning |
|---|---|
| DIRECT | Read by me in the paper or in the notebook |
| AGENT | Read by a reviewing agent from the authors' page or a vendor's documentation |
| FILL-IN | The source is silent. The rule is this project's |
| INFERENCE | Follows from read lines. Nothing was run to confirm it |
| CONVENTION | Set while building (`IC_IMPLEMENTATION_CONVENTIONS.md`). Provisional and not approved |

No row rests on market data. None says a strategy works.

## Strategy A

| # | Rule | Ground | Pending | Still to check |
|---|---|---|---|---|
| A1 | Direction from the first five-minute candle; entry at the 09:35 open; stop at the candle's far end; target 10 R; 1% risk, 4× cap; $0.0005 a side | DIRECT, ORB paper p.5 | — | — |
| A2 | Opening range by clock; any missing bar gives no trade | FILL-IN F-A1 | H-15 for how it is recorded | — |
| A3 | Entry at or beyond the stop: no trade in the paper file | FILL-IN F-A3 | — | The notebooks mirror the stop instead |
| A4 | Stop on touch; bar open when it opens beyond the level; stop first on a tie; last one-minute close | FILL-IN F-A4, F-A5, F-A7 to F-A9, following both notebooks | — | The paper says losses were capped near 1 R. How its own backtest priced a gap is not stated |
| A5 | Target by touch and by trade-through, in two files | FILL-IN F-A6 | — | The two notebooks disagree |
| A6 | Early closes | FILL-IN F-A10 | — | — |
| A7 | Notebook stop ratio, levels rebuilt in doubles, first day skipped | DIRECT, both notebooks | — | Nothing was run against the authors' output |
| A8 | Notebook share count and the five-row test | DIRECT. Missing from the register until this step (IC-04, IC-05, IC-43 to IC-45) | — | Belongs in the register at its next revision |
| A9 | `E1` and `E2` as next-bar-open proxies; strict timing condition | FILL-IN, reviewed in revisions 2 to 4 | H-11 for the lifetime | The proxy's distance from a real fill is unmeasured |
| A10 | A fill at or beyond the stop leaves on the next bar | FILL-IN, `SX-next` | — | — |
| A11 | A missing bar while a position is open | FILL-IN F-AX4, F-AX6 | H-14, H-18 | — |

## Strategy B

| # | Rule | Ground | Pending | Still to check |
|---|---|---|---|---|
| B1 | Move, average move, bands, VWAP, half-hour decisions | DIRECT, SPY paper pp.6–9, 13 | — | — |
| B2 | Typical price in VWAP | FILL-IN F-B8, from the code | — | — |
| B3 | Strict comparisons | FILL-IN F-B3; the code is strict | — | — |
| B4 | Exit check before entry, no re-entry in the same direction at that decision | FILL-IN F-B4 | — | The paper does not say |
| B5 | Trailing stop read as `max(UB, VWAP)`, checked only at decisions | DIRECT, p.13, with p.9 for the timing | H-06 for text against code | — |
| B6 | Share counts, `floor` | DIRECT, pp.10, 15 | — | — |
| B7 | 14 band observations and what supplies them | FILL-IN F-B2, F-B11 | H-07 (a), (c) | — |
| B8 | `σd`: 14 one-session returns, divisor 13 | DIRECT for the formula, p.15; FILL-IN F-B10 for a missing close | H-07 (b) | The paper does not define `ret` |
| B9 | Previous close, seven cases | FILL-IN F-B9 | H-16 | — |
| B10 | A bar missing inside the session | FILL-IN F-BX1, F-BX4 | H-14, H-18 | — |
| B11 | Python code file, line by line | DIRECT for the notebook; AGENT for the page | — | The pandas version the authors used is not known |
| B12 | MATLAB code file, line by line | AGENT, from the page | — | Behaviour of `movmean`, `min` and `std` read in the documentation, not run |
| B13 | `round` at an exact half | INFERENCE from language behaviour | — | NOT VERIFIED. No fixture or random set relies on it knowingly |
| B14 | A price that is not a number in a row the listing keeps | NOT VERIFIED | — | What the authors' loaders do with it |
| B15 | How a code file's session counts outside its reconciliation table | FILL-IN F-B12 | The separate F-B12 confirmation | Withheld. Not built |

## Common

| # | Rule | Ground | Pending |
|---|---|---|---|
| C1 | Equity after a session with no recorded return | FILL-IN F-X1 | H-17 |
| C2 | Completeness class and what may be shown | FILL-IN, VAL §8.5 | H-13 |
| C3 | `cap_d` figures | Computed from published margin minima, SPEC §3. No broker named | H-05 |
| C4 | Cost labels S1 and S2 | Labels, not estimates | H-08 |
| C5 | 77 points on which the register is silent | CONVENTION, IC-01 to IC-88 except the five source facts and C6 | Your review at S1 |
| C6 | Six conflicts inside the register | CONVENTION, built one way: IC-71 to IC-75 and IC-83 | Your decision |
