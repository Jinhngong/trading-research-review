# HIGH_STRATEGY_SPEC_CORRECTIONS.md

**High second pass — corrections to `STRATEGY_SPEC_AUDIT.md`.** Prepared 26 December 2026.
This file changes specifications on paper only. Nothing was run. No reading was chosen because of how it performs; where two readings exist, both are kept as separate spec files.

Evidence for every code and page statement is in `HIGH_SOURCE_AND_CODE_VERIFICATION.md` (cited as V§n). Medium's file is unchanged; where this file is silent, Medium's text stands.

---

## 1. Spec register

Each row is its own versioned file with its own hash. A change to any rule creates a new version. Nothing is shared by reference between rows except the definitions each file restates.

| Spec ID | Instrument | Source of rules | Purpose | Eligible for evaluation? |
|---|---|---|---|---|
| `A1-paper` | QQQ | ORB paper text; silences filled by declared defaults (§2.1) | Reproduce the published QQQ result | No. Idealised fills |
| `A1-exec` | QQQ | Same signal; executable timing and costs (§2.2) | Evaluation | Yes |
| `A2-paper` | TQQQ | ORB paper text, 4× cap as published | Reproduce the published TQQQ result | No |
| `A2-exec` | TQQQ | Own file. Does **not** inherit `A1-exec` (§2.4) | Evaluation under a stated margin scenario | Yes, one result per scenario |
| `A-nb2025`, `A-nb2026` | TQQQ | Authors' two notebooks, described rule by rule (V§4) | Reconciliation aid only | No |
| `B0-paper` | SPY | SPY paper text. No public code exists | Reproduce Table 1 | No |
| `B1-paper` | SPY | Paper text: band-only entry | Reproduce Table 2 as written | No |
| `B1-code` | SPY | Authors' public code: band-and-VWAP entry | Reproduce the authors' implementation | No |
| `B2-paper` | SPY | `B1-paper` signal plus the p.15 sizing formula | Reproduce Table 3 as written | No |
| `B2-code-py` | SPY | Python notebook exactly, including its t−2 volatility window | Reconciliation | No |
| `B2-code-matlab` | SPY | MATLAB code exactly, including its 15-return window | Reconciliation | No |
| `B1-exec`, `B2-exec` | SPY | Executable timing and costs on a signal reading named in the file | Evaluation | Yes |

Outside every baseline, each needing its own hypothesis ID before any run: the ATR-stop family; any futures version; the overnight-gap reversal trade in the authors' third SPY implementation; continuous (non-sampled) stops; any minimum-stop-distance filter; the "slightly modified version" the SPY authors say they trade.

Which signal reading the `B*-exec` files use is an open decision (`HIGH_OPEN_DECISIONS.md`, H-05). My default is to evaluate both and report both, with no winner chosen.

---

## 2. Strategy A corrections

### 2.1 `A1-paper` — changes from Medium

| # | Medium | Correction | Basis |
|---|---|---|---|
| A-1 | "If `R < R_min` → no trade", `R_min` undecided; recommended 0.02% of price | **Delete `R_min`.** Reject a trade only when: direction is zero; any of the five opening bars is missing; `R ≤ 0` (the 09:35 open is at or through the stop); or the share count is zero. Each rejection is logged with its reason | The paper states no minimum (p.5). Neither notebook has one (V§4). A minimum-distance filter is a new rule and becomes a registered variant if wanted |
| A-2 | Not noticed | Record that the authors' notebooks do something else when `R ≤ 0`: the `abs()` in the stop calculation mirrors the stop to the far side of the entry. `A1-paper` does **not** copy this. It is described in `A-nb2025/2026` and the number of affected days is reported | V§4. The paper says the stop is the first candle's low or high |
| A-3 | Target touch = fill "per the authors' 2026 notebook" | The authors' two notebooks disagree: 2025 requires price strictly through the target, 2026 fills on a touch. The paper does not say. Keep two files, `A1-paper` (touch) and `A1-paper-strict` (through), both in the replication family; report the difference in trades. Neither is chosen by result | V§4 |
| A-4 | Target: "$192,806 … Sharpe 1.12–1.13" | Name the dollar figure as the target and note Table 2's 676% implies about $194,000. Sharpe convention is unknown (population or sample deviation; risk-free rate) | V§1 |
| A-5 | "mean 0.13R" as a target | State the unit: R in the paper's results is the 1% risk budget. Report both that and stop-distance R, under different names (§2.3) | V§1.1 |
| A-6 | Early close: exit at the early close | Keep, and state it is a fill-in. The paper is silent; it traded all 1,795 sessions, half-days included. The session end comes from an exchange calendar, never from the last bar a vendor happens to supply | V§4, V§5 chart F |
| A-7 | First session | The paper trades the first session; both notebooks start on the second. Note for trade-level matching | V§4 |
| A-8 | Leverage cap 4× | Unchanged in the paper file. See §2.5 for what a broker may actually allow | — |

Other fill-ins in Medium's table (same-bar stop before target; gap through the stop fills at the bar open; stop can trigger in the entry bar; end-of-day price is the last regular one-minute close) are confirmed against both notebooks and stay as declared defaults.

### 2.2 `A1-exec` — rewritten

Medium's version contained a look-ahead rule and several definitions that could not be implemented as written. Replace it with the following.

**Information available at the decision (09:35:00).** Bars 09:30–09:34 are complete. `C[09:34]` is known. `O[09:35]` is **not** known.

**Sizing reference price.**
- Medium sized on `O[09:35]`, calling it the intended entry. That price does not exist when the order is sent. This is a second, smaller look-ahead in Medium's draft, in addition to the volume one.
- Correction: `P_ref = C[09:34]` when only bars are available, or the quote midpoint at the decision when quotes are available. `R_plan = d × (P_ref − S)`. Because the first candle closes strictly inside its own range on the side of the trade, `R_plan > 0` always.
- `N = floor(min(0.01 × A / R_plan, cap × A / P_ref))`, with `cap` from the margin scenario (§2.5).

**Entry fill.** Two discrete levels. No "seconds of latency" parameter exists when only one-minute bars are available.

| Level | Fill reference | What it represents |
|---|---|---|
| `E0` | Open of the 09:35 bar | A market order that arrives with no delay. The baseline for `A1-exec` |
| `E1` | Open of the 09:36 bar | A coarse bound for a delay of up to one minute. A stress case, not a model of any particular delay |
| Finer | First quote or trade at or after `order_submit_ts` | Only if quote or trade data is approved; then delays of seconds become meaningful |

If, at the `E1` fill, the price is already through the stop, the trade is rejected and logged.

**Cost components. Each is charged once.**

| Component | Bar-only cost model (`CM-bar`) | Quote cost model (`CM-quote`) |
|---|---|---|
| Reference price | Open of the fill bar | Quote midpoint at the fill time |
| Half-spread | Inside `s` | The fill is at the ask (buy) or bid (sell); **no further spread charge** |
| Sub-minute drift after the decision | Inside `s` for `E0`; captured by the bar choice for `E1` | Captured by the quote time |
| Market impact | Inside `s`; zero by assumption at $25,000 | Separate term, default zero, used in the account-size stress |
| Commission | Separate, per share, per side | Same |
| Stop-order slippage | Separate parameter `s_stop` | Separate |

`s` is therefore "all-in one-way cost in dollars per share measured against the fill bar's open". This is the same yardstick the SPY paper used for its own slippage estimate (p.24–25), which keeps the two families comparable. The two cost models are alternatives and are never added together.

**Stop.** Stop-market order resting from the fill. Triggered when a bar's low (long) or high (short) reaches `S`. Fill at the worse of `S` and that bar's open, then worsened by `s_stop`. The scan starts at the fill bar.

**Target.** Resting limit at `T = P_fill + 10 × d × R_real`, so the target is ten times the risk actually taken (a declared choice; the paper has no separate fill price). Filled at `T` only if the bar trades through `T` by at least one tick. If the bar opens beyond `T`, fill at `T` (a limit order does not get price improvement in this model; the notebooks give it the better open, which is recorded as a difference).

**Same bar reaches stop and target.** Stop first, flagged `ambiguous_bar`.

**End of day.** Last regular bar's close per the exchange calendar, worsened by `s`.

**Risk fields recorded on every trade.** `P_ref`, `R_plan`, `N`, `P_fill`, `R_real = d × (P_fill − S)`, realised account risk at the stop `N × R_real / A`, realised exit price, and result in both R units (§2.3).

**Participation.** Medium's `N ≤ κ × V[09:35]` is **deleted**: the 09:35 bar's volume is not known until 09:36. Replacement:
- No volume-based sizing rule in the $25,000 baseline.
- Realised participation `N / V[fill bar]` is reported after the fact for every trade and never feeds back into size.
- In the account-size stress only, an order may be capped by a figure known beforehand: the median volume of the same minute over the previous 20 sessions. The window and the fraction are fixed in the manifest before the run.

The same correction applies to every other volume-based cap in Medium (`VALIDATION_PROTOCOL.md` §4 and §10; `B*-exec`). VWAP in Strategy B uses volume only up to the completed decision bar and is causal.

**Short side.** Short-sale-restriction days and locate availability are flagged, with the handling rule fixed before the run. Unchanged from Medium.

### 2.3 Two R units, two names

| Name | Definition | Use |
|---|---|---|
| `R_budget` | Daily result ÷ (1% × prior equity) | Comparison with the paper's 0.13R and 0.18R |
| `R_stop` | Trade result per share ÷ planned stop distance | Trade-level diagnostics; a stopped full trade is about −1 |

They coincide only when the leverage cap does not bind. The paper reports that the cap set the size on about 60% of QQQ trades (AUTHOR, p.10 as cited by Medium), so they usually differ.

### 2.4 `A2-paper` and `A2-exec` — TQQQ stands alone

- `A2-exec` is written out in full. It does not say "as `A1-exec`". Direction, range, stop and entry come from TQQQ's own bars.
- **Splits.** Five forward splits fall in or after the sample: 12 Jan 2017 (2:1), 24 May 2018 (3:1), 21 Jan 2021 (2:1), 13 Jan 2022 (2:1), 20 Nov 2025 (2:1). RELAYED; confirm from ProShares before the corporate-action table is frozen. Sizing and cents-based costs use as-traded prices.
- **Cost scale.** A fixed cost in cents is a larger fraction of the stop distance than on QQQ. The slippage grid is the primary outcome for A2, as Medium said.
- **Vendor sensitivity is higher.** The authors report a direction flip from a two-cent difference in the first bar's open, and one extra high print accounting for more than half of a ten-year gap between two vendors (AUTHOR, V§4.1).
- **Shorting.** Availability and cost of borrowing a 3× fund intraday are NOT VERIFIED.

### 2.5 Margin — what replaces Medium's "≈1.33×"

Medium's number is right for a long position. Its stated mechanism is repealed, it missed the short side, and it presented a broker-specific question as a rule.

| Fact | Status |
|---|---|
| FINRA's old day-trading buying-power formula, the pattern-day-trader designation and the $25,000 minimum were removed with effect from 4 June 2026 | DIRECT, V§7 |
| Firms may stay on the old regime, by account, until 20 Oct 2027 | AGENT (SEC order) |
| Maintenance margin is unchanged; for a 3× fund it is 75% long and 90% short | DIRECT (RN 09-53) and AGENT (current interpretation) |
| Under the new rule a position larger than equity ÷ maintenance rate creates an intraday deficit | INFERENCE from the rule text |
| Whether a broker blocks such a trade or issues a call, and what house rate it applies | NOT VERIFIED; broker-specific |

Margin scenarios, as a named parameter of every `-exec` file:

| Scenario | Long cap | Short cap | Applies to | Status |
|---|---|---|---|---|
| `M-paper` | 4.00 | 4.00 | `A1`, `A2`, `B2` paper files only | As published |
| `M-rule-min` QQQ / SPY | 4.00 | **3.33** | `A1-exec`, `B2-exec` | INFERENCE |
| `M-rule-min` TQQQ | **1.33** | **1.11** | `A2-exec` | INFERENCE |
| `M-broker` | From the broker's written schedule | Same | All `-exec` | **Unresolved until a broker is named** |
| `M-cash` | 1.00 | No shorting | Sensitivity | — |

Notes:
- The 3.33× short cap on QQQ and SPY is new in this pass. It touches `A1-exec` on short days and `B2-exec` whenever volatility is low enough for the 4× cap to bind on a short.
- With TQQQ capped near 1.33×, the cap rather than the 1% risk rule will set the size on most days (INFERENCE). In that case A2 no longer tests "1% risk per trade"; it tests a roughly fixed-notional day trade. The report must say which rule set the size on each trade.
- Do not state 1.33× as a universal current cap, and do not assume 4× is available.

---

## 3. Strategy B corrections

### 3.1 Three sources, three definitions

| Rule | Paper | MATLAB code | Python notebook | Goes into |
|---|---|---|---|---|
| Entry | Beyond the band | Beyond the band **and** VWAP | Same as MATLAB | `B1-paper` vs `B1-code` |
| Average-move window | 14 prior days | 14, but 13 on the first tradable day | Same as MATLAB | Paper: strict 14. Code: as coded |
| Daily-volatility window | 14 returns to t−1, divisor 13 | **15 returns to t−1**, divisor 14 | **14 returns to t−2**, divisor 13 | `B2-paper`, `B2-code-matlab`, `B2-code-py` |
| Size when volatility is undefined | Silent | 4× | 4× | Paper file: no trade (a declared fill-in). Code files: 4× |
| Share rounding | Floor | Round | Round | Paper: floor. Code: round |
| Prior close on ex-dividend days | Raw | Less the dividend | Less the dividend | Paper: raw. Code: adjusted |
| Slippage | $0.001 a share | None | None | Paper: charged. Code: none |
| Commission minimum | None stated | $0.35 an order | $0.35 an order | As each source |
| Stops | p.9 sampled; p.13 "as soon as" | Sampled | Sampled | Sampled in every baseline |
| Early closes | Silent | No handling | No handling | §3.3 |

Medium's B2 block said the Python code "appears to end at t−2". That is now confirmed, and the MATLAB count of 15 is confirmed. Medium's B1 recommendation was conditional on re-reading the notebook; that condition is met and the VWAP gate is confirmed in all three public implementations.

**Using trade counts to identify the authors' reading.** Which of `B1-paper` and `B1-code` lands nearer the published 7,668 trades and 43% hit ratio is a legitimate replication finding, declared here in advance. It identifies what the authors ran. It does not select the evaluation candidate.

### 3.2 Decision clock — confirmed

Twelve decisions a day at 10:00, 10:30 … 15:30, each using the close of the bar stamped one minute earlier (09:59 … 15:29). In the paper and code forms the position starts earning from that same close. In the `-exec` form the fill is the open of the next bar (stamped 10:00 … 15:30) worsened by `s`. Medium's description was right.

Strict inequalities: a close exactly on the band or on VWAP gives no signal.

### 3.3 Missing minutes and early closes — Medium's rule withdrawn as a silent default

Medium wrote that, for minutes after 13:00, "the window reaches back to the 14 most recent sessions that have that minute", and called it its own proposal that neither paper nor code addresses.

- That is in fact what both public code versions do, implicitly: they average over rows that exist for that minute, so a session without that minute is skipped and an older date is used. Nothing records that it happened.
- The paper says "previous 14 days" and nothing more.
- Scale: three scheduled half-days a year each sit inside the following 14 sessions' windows, so roughly one session in six has an afternoon window affected.

Replacement. The handling is an explicit, pre-registered parameter with three allowed values, and every affected decision is flagged in the trade ledger with the dates actually used.

| Value | Rule | Used in |
|---|---|---|
| `W-substitute` | 14 most recent sessions that contain the minute. Flag `sigma_window_substituted` and list the dates | `B*-code` files (it is what the code does). Proposed default for `B*-paper` and `B*-exec`, declared in the spec |
| `W-strict` | The 14 immediately preceding sessions. If any lacks the minute, the band is undefined, no position is held at that decision, and the event is logged | Pre-registered sensitivity for every B file |
| `W-partial` | The 14 immediately preceding sessions, averaging those that contain the minute, minimum 13 | Not proposed; listed so it is not introduced later without registration |

Separate from the window rule:
- **Session bounds come from an exchange calendar.** Bars a vendor reports after an early close are excluded before anything is computed. The authors' own chart shows one vendor reporting about three hours of bars after a 13:00 close (V§5 chart F), and the SPY code has no protection against it.
- **A missing regular-session minute in SPY is a data-quality event**, logged and counted, not quietly bridged.
- On an early-close day the last decision is the last half-hour mark at least one bar before the close; the final exit is the last regular bar's close.

### 3.4 Other B points

| # | Point | Correction |
|---|---|---|
| B-1 | `B*-exec` participation cap "as in A1-exec" | Deleted with the A1 cap; same replacement (§2.2) |
| B-2 | `B*-exec` margin check at "4× equity" | Uses the margin scenario (§2.5); shorts at rule minimum are 3.33× |
| B-3 | B0 trade count | The code counts a reversal as two trades. How the paper counted its 5,494 and 7,668 is unknown. Report both conventions |
| B-4 | The day's open | Code uses the first bar that survives the session filter. If the 09:30 bar is missing, the "open" is a later bar's open. Flag any session whose first bar is not 09:30 |
| B-5 | Daily return for volatility | Unadjusted close-to-close in the code, so ex-dividend days carry the dividend. Paper silent. Paper file: as written, unadjusted; note the bias. Medium's total-return proposal becomes a registered alternative, not a default |
| B-6 | `B2-paper` warm-up | "No trade until 14 returns exist" is a fill-in; the code trades at 4×. Affects two sessions at the start of a run and matters only for trade-level matching |
| B-7 | Costs in `B*-paper` | Commission $0.0035 and slippage $0.001 per share as the paper states, without the code's $0.35 minimum. Medium mixed the two sources |

---

## 4. Fixture corrections

Medium's fixtures mixed conventions. Each fixture now stores one expected trade list **per spec file**.

| Fixture | Medium | Correction |
|---|---|---|
| ORB 3 (entry at or through the stop) | Rejected | `A1-paper`: rejected and logged. `A-nb2025/2026`: mirrored stop, trade taken. `A1-exec`: cannot occur at sizing; tested at the `E1` fill |
| ORB 4 (tiny R) | Checks the cap | Unchanged. Add: no minimum-distance rejection |
| ORB 5 (stop inside a bar) | "Stop price minus slippage" for all | `A1-paper`: at the stop, no slippage. `A1-exec`: stop less `s_stop` |
| ORB 8 (high equals target) | Proposed "touch is not a fill" with a touch sensitivity | `A1-paper`: fill. `A1-paper-strict`: no fill. `A-nb2025`: no fill. `A-nb2026`: fill. `A1-exec`: no fill unless through by a tick |
| ORB new 13 | — | Bar opens beyond the target: paper and notebooks fill at the open; `A1-exec` fills at the limit price |
| ORB new 14 | — | Sizing causality: change `O[09:35]` only; `A1-exec` share count must not change |
| ORB new 15 | — | Change the 09:35 bar's volume only; no order size changes in any spec |
| ORB 9 (early close) | Exit at 13:00 | Add a version with vendor bars after 13:00 present; they must be ignored |
| Noise 7 (fewer than 14 sessions) | No trading | Paper files: no trading. Code files: trading starts with 13 observations |
| Noise 8 (half-day in the window) | "Define and test the denominator" | Three expected outputs, one per window rule in §3.3, with the substitution flag checked |
| Noise 9 (sizing) | One expected share count | Three: paper (t−1, 14 returns, floor), MATLAB (15 returns, round), Python (t−2, round) |
| Noise new 11 | — | Volatility undefined: paper file no trade; code files 4× |
| Noise new 12 | — | Close exactly on the band: no signal |
| Noise new 13 | — | Close above the band but below VWAP: `B1-paper` enters, `B1-code` does not |
| Noise new 14 | — | Ex-dividend day: band anchor differs between paper and code files |

---

## 5. What stays unresolved in the specs

1. The broker margin scenario (`M-broker`).
2. Which B signal reading the `-exec` files use, or both.
3. The values of `s`, `s_stop` and the commission tier.
4. Whether quote or trade data will exist; without it only `E0` and `E1` are available.
5. Short-sale handling on restriction days and locate assumptions for TQQQ.
6. The paper's original Sharpe and trade-count conventions.
