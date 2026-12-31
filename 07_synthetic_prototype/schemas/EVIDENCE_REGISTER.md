# Evidence register

**Prototype, provisional configuration.** Version 0.6.3, 31 December 2026. Checklist item 3.2.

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
| A4 | Stop on touch; bar open when it opens beyond the level; stop first on a tie; last one-minute close | FILL-IN F-A4, F-A5, F-A7 to F-A9, following both notebooks | — | The paper says losses were capped near 1 R. Its Figures 3 and 6 each show one loss well beyond that, and neither shows how its own backtest priced a gap (SPEC §1.1) |
| A5 | Target by touch and by trade-through, in two files | FILL-IN F-A6 | — | The two notebooks disagree |
| A6 | Early closes | FILL-IN F-A10 | — | The paper is silent. That it traded on every session is an inference |
| A7 | Notebook stop ratio, levels rebuilt in doubles, first day skipped | DIRECT, both notebooks | — | Nothing was run against the authors' output |
| A8 | Notebook share count and the five-row test | DIRECT. Missing from the register until this step (IC-04, IC-05, IC-43 to IC-45) | — | Belongs in the register at its next revision |
| A9 | `E1` and `E2` as next-bar-open proxies; strict timing condition | FILL-IN, reviewed in revisions 2 to 4 | H-11 for the lifetime | The proxy's distance from a real fill is unmeasured |
| A10 | A fill at or beyond the stop leaves on the next bar | FILL-IN, `SX-next` | — | — |
| A11 | A missing bar while a position is open | FILL-IN F-AX4, F-AX6 | H-14, H-18 | — |
| A12 | As-traded prices in the paper files | FILL-IN F-A12, following both notebooks | — | The paper is silent. Its Figure 6 suggests split-adjusted TQQQ prices (INFERENCE). A possible cause of a difference at R3 |
| A13 | No short entry in an `-exec` file while a restriction is known | FILL-IN F-AX7, this project's choice | Question `SSR` | Strategy B has the opposite rule |

## Strategy B

| # | Rule | Ground | Pending | Still to check |
|---|---|---|---|---|
| B1 | Move, average move, bands, VWAP, half-hour decisions | DIRECT, SPY paper pp.6–9, 13 | — | — |
| B2 | Typical price in VWAP | FILL-IN F-B8, from the code | — | — |
| B3 | Strict comparisons | FILL-IN F-B3; the code is strict | — | — |
| B4 | Exit check before entry, no re-entry in the same direction at that decision; so entry above the band also when the price is below VWAP | FILL-IN F-B4 | H-06 for text against code | The paper points both ways. Its words (pp.9, 36) enter on the band alone. Its Figure 5(b) (p.13) shows such a price at 13:30 and no new order. SPEC §4.2 lists three readings |
| B5 | Trailing stop read as `max(UB, VWAP)` | DIRECT, p.13 | H-06 for text against code | — |
| B5a | The stop is checked only at decisions | The best-supported reading, not a settled fact: p.9 (of the base version), the examples on pp.12 and 13, Figure 5(b) and both listings | — | p.13 also says "as soon as". No file implements that |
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
| B16 | The fill price of the paper files: the decision bar's own close | FILL-IN F-B13, from both listings | — | The paper states no fill price for its backtest |
| B17 | As-traded prices in the paper files | FILL-IN F-B14, following both listings | — | The paper is silent |
| B18 | Short orders in the `-exec` files also under a restriction | FILL-IN F-BX5, IC-35, this project's choice | Question `SSR` | Strategy A has the opposite rule |
| B19 | One commission rate, $0.0035 a share | DIRECT, p.10 | — | The paper paid less on about 20% of the days (p.24), and no file here does. `B2-paper` says so |

## Common

| # | Rule | Ground | Pending |
|---|---|---|---|
| C1 | Equity after a session with no recorded return | FILL-IN F-X1 | H-17 |
| C2 | Completeness class and what may be shown | FILL-IN, VAL §8.5 | H-13 |
| C3 | `cap_d` figures | Computed from published margin minima, SPEC §3. No broker named | H-05 |
| C4 | Cost labels S1 and S2 | Labels, not estimates | H-08 |
| C5 | 80 points on which the register is silent | CONVENTION, IC-01 to IC-94 except the five source facts (IC-04, IC-05, IC-43 to IC-45) and the nine of C6 | Your review at S1 |
| C6 | The ten open points of DEC: conflicts inside the register, or readings of it | CONVENTION, built one way, under nine numbers: IC-17, IC-71 to IC-75, IC-83 (case 7a; cases 7b and 7c), IC-91 and IC-93 | Your decision |
