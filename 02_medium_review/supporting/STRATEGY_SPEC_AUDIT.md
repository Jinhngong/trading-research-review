# STRATEGY_SPEC_AUDIT.md

**Prepared:** 26 Dec 2026. Draft specifications for review. Nothing was run and no interpretation was chosen by performance.

Conventions used throughout:
- Times are US Eastern. A one-minute bar is identified by its **start** time: bar `09:30` covers 09:30:00–09:30:59.999. Each vendor's convention must be proven by test before use (all three main candidates document bar-start stamps; see DATA_FEASIBILITY_MATRIX.csv).
- `O, H, L, C, V` with a time subscript are that bar's values. Prices are **as-traded (unadjusted)** unless stated.
- A *session* is a regular NYSE trading day; `T_close` is 16:00 or the early-close time.
- Each candidate has a **-paper** form (reproduces the published idealisations) and an **-exec** form (adds only executable timing and costs). The signal logic is identical between the two. They are different spec files and are never blended.
- Source IDs such as A-09 refer to rows in SOURCE_RECONCILIATION.md.

---

# Part A — Opening Range Breakout

## A1-paper — QQQ, 5-minute ORB (published baseline)

**Inputs.** QQQ one-minute bars for the session; account equity `A` at the prior session's close.

**Opening range.** Bars 09:30–09:34.
```
O1 = O[09:30]        C1 = C[09:34]
H1 = max(H[09:30..09:34])      L1 = min(L[09:30..09:34])
```
If any of the five bars is missing → no trade (logged).

**Direction.** `d = sign(C1 − O1)`. `d = 0` → no trade. (ORB PDF p.5)

**Entry.** Decision time 09:35:00. `P = O[09:35]`. Zero slippage. (PDF p.6, Table 1; A-09)

**Stop.** `S = L1` if `d = +1`; `S = H1` if `d = −1`. (PDF p.5)

**Risk.** `R = d·(P − S)`, i.e. `P − L1` for longs and `H1 − P` for shorts. The paper's `$R = P − StopPrice` (p.5) is negative for shorts; absolute distance is the evident intent (A-06). If `R < R_min` → no trade (A-10).

**Target.** `T = P + 10·d·R`. (PDF p.5)

**Size.** `N = floor( min( 0.01·A / R , 4·A / P ) )`. If `N = 0` → no trade. (PDF p.5)

**Exit**, scanning bars from 09:35 (the entry bar included) to the last regular bar, first event wins:
1. Stop: long if `L[b] ≤ S`; short if `H[b] ≥ S`. Fill at `S`, or at `O[b]` if the bar opens through the stop.
2. Target: long if `H[b] ≥ T`; short if `L[b] ≤ T`. Fill at `T`.
3. If both occur in the same bar → stop (adverse-first).
4. Otherwise exit at `C` of the last regular bar.

**Costs.** Commission `$0.0005 × N` per side. (PDF p.5)

**Compounding.** `A` updates daily with net P&L. Starting `A = $25,000`.

**Points the paper does not state, and how this draft fills them**

| Point | Fill-in | Basis | Alternative kept on file |
|-------|---------|-------|--------------------------|
| Same-bar stop/target | Stop first | Authors' 2026 notebook; conservative | 1-second or trade data where available |
| Gap through stop | Fill at bar open | Authors' 2026 notebook | Worst price of trigger bar (bound) |
| Target touch | Touch = fill (`≥`) | Authors' 2026 notebook | Require trade-through by one tick |
| Stop in entry bar | Allowed | Authors' 2026 notebook | — |
| End-of-day price | Last regular 1-min close | Authors' 2026 notebook | Official closing auction price |
| `R_min` | **Undecided** | — | $0.01; $0.05; 0.02% of price |
| Equity timestamp | Prior close | Implied | — |

**Replication target.** $25,000 → $192,806 between 1 Jan 2016 and 17 Feb 2023; 1,795 trades; win rate 24%; mean 0.13R; Sharpe 1.12–1.13; max drawdown 22% (PDF pp.6–8, 13). The paper's data came from Interactive Brokers, which we will not have in the same form, and the authors themselves report a threefold spread across vendors for the TQQQ version (A-19). **An exact match is not expected.**

## A1-exec — same signal, executable timing

Changes from A1-paper only:
- **Entry.** Order sent at 09:35:00 + `λ` (latency). Fill at the prevailing ask (long) or bid (short) if quote data exists; otherwise `O[09:35] + d·s` with one-way slippage `s`.
- **Stop.** Stop-market: fill at `min(S, O[b])` for longs (mirror for shorts), then worsened by `s`.
- **Target.** Resting limit: fill at `T` only if the bar trades through `T` by at least one tick.
- **R and N** are computed from the *intended* entry price `O[09:35]`, because the order size must be fixed before the fill is known. The stop stays at `L1/H1`. (V1 notes this choice matters: anchoring the stop to the planned price rather than the fill gave $43k versus a 26% loss at 2¢ in the tight-stop variant, lines 150–156.)
- **Commission.** $0.0035/share (IBKR fixed tier; the authors themselves moved to this in Nov 2026, A-15).
- **Participation cap.** `N ≤ κ × V[09:35]` with `κ` pre-declared (proposed 1%).
- **Shorting.** Borrow fee accrual is zero intraday; Rule 201 short-sale restriction days are flagged and the short entry is modelled at the ask or skipped per a pre-declared rule.

`λ`, `s`, `κ` are parameters of the cost model, fixed in the run manifest. The stress grid is in VALIDATION_PROTOCOL §4.

## A2-paper — TQQQ

Identical to A1-paper with every price taken from **TQQQ's own bars**, including direction. This is not a 3× scaling of QQQ:
- TQQQ's first-candle open/close can disagree in sign with QQQ's on near-flat opens.
- TQQQ's stop distance in cents is roughly `3 × R_QQQ × (P_TQQQ / P_QQQ)`, so with TQQQ trading at a fraction of QQQ's price the stop is fewer cents wide and a fixed cents-per-share cost is a larger share of R. (V1 makes the same point, lines 143–149.)
- TQQQ has split several times; sizing and cents-based costs need as-traded prices and a corporate-action table. Verify the split history from ProShares before freezing.
- Shorting a 3× ETF intraday: check locate availability and fees.

Replication target: +1,484%, Sharpe 1.19, max drawdown 28%, mean 0.18R (PDF pp.10–13).

## A2 leverage — an unresolved premise (A-14)

The paper applies a 4× cap to TQQQ notional (p.10). FINRA Regulatory Notice 09-53 (2009) increased maintenance margin for leveraged ETFs in proportion to their leverage: for a 3× long ETF, 75% rather than 25%. Day-trading buying power is equity excess divided by the maintenance requirement, which gives about **1.33×**, not 4×. If that still holds at your broker, the cap in the size formula for A2 becomes `1.33·A / P` and A2 can no longer "track the unconstrained QQQ version" as the paper describes. I did not re-fetch the current rule text today. FINRA has also been revising its day-trading margin rules in 2025–26; the current status must be checked.

Proposal: two spec files, **A2-paper** (4×, to replicate the paper) and **A2-regT** (the cap your broker actually applies), and only the second is eligible for evaluation. **User decision.**

## Not part of A1/A2 — the ATR-stop family (H-A3)

The paper's §4 (pp.13–15) swaps the stop for a fraction of the 14-day ATR and sweeps targets from 1R to EoD, then highlights the best cell (5% ATR, no target). That is a selected variant. It is also the variant behind the 9,350% headline, whose two stated values contradict each other (A-04). If you want it studied it needs its own hypothesis ID with: an exact ATR definition (three exist, A-17), stop anchored at `P ∓ k·ATR`, and the slippage grid as the primary outcome. It must not be folded into A1/A2.

---

# Part B — Noise Area intraday momentum (SPY)

## Shared definitions (B0, B1, B2)

For session `t` and each minute bar `m` from 09:30 to the last regular bar:

**Move from open.** `move[d, m] = | C[d, m] / O[d, 09:30] − 1 |` (SPY PDF p.6; absolute value confirmed on the rendered page and in author code, B-01).

**Average move.** `σ[t, m] = (1/14) · Σ_{i=1..14} move[t−i, m]`, over the 14 most recent completed sessions that have bar `m`. Fewer than 14 → no trading that day. (PDF p.6; strict 14 rather than the code's `min_periods=13`, B-02.) Early-close days in the window contribute only the minutes they contain; for minutes after 13:00 the window reaches back to the 14 most recent sessions that have that minute. *This rule is my proposal; neither paper nor code addresses it.*

**Reference prices.** `PC[t]` = prior session's last regular one-minute close, minus the cash dividend if `t` is an ex-dividend date (code; the paper's formula on p.7 has no dividend term, B-03).
```
UB[t, m] = max(O[t, 09:30], PC[t]) · (1 + σ[t, m])
LB[t, m] = min(O[t, 09:30], PC[t]) · (1 − σ[t, m])
```
(PDF p.7; volatility multiplier fixed at 1, p.22.)

**VWAP.** `VWAP[t, m] = Σ_{j ≤ m} TP[j]·V[j] / Σ_{j ≤ m} V[j]`, `TP = (H + L + C)/3`, summed from the 09:30 bar, regular hours only. (PDF p.13 fn 2; code. This is a bar approximation of true trade VWAP.)

**Decision clock.** Decisions at `τ ∈ {10:00, 10:30, …, 15:30}`. The price at decision `τ` is `p[τ] = C` of the bar that **ends** at `τ` (bar stamped `τ − 1 min`). Bands and VWAP are taken at that same bar. (Code; consistent with "first position at 10:00", PDF p.21.) No decision at 09:30. A decision at 16:00 cannot be acted on. On early-close days the last decision is 30 minutes before the close.

**Final exit.** Any open position is closed at `C` of the last regular bar.

## B0 — opposite-band stop, 100% sizing

State `pos ∈ {−1, 0, +1}`, starts at 0. At each decision `τ`:
```
if p[τ] > UB:  pos = +1
elif p[τ] < LB: pos = −1
else:           pos unchanged
```
So a long is held until the price is below the *lower* band at a decision time, at which point it reverses to short in one step (PDF p.9). There is no return to flat before the close.

Size: `N = floor( AUM[t−1] / O[t, 09:30] )`, fixed for the day (PDF p.10).

No author code was found for B0 (B-07). Replication target: 178% total, Sharpe 0.61, 5,494 trades, May 2007–Apr 2024 (PDF Table 1, Table 4).

## B1 — current band + VWAP, 100% sizing

Two readings exist. They produce different trade lists under sampled checks (B-06).

**B1-code (proposed baseline).** At each decision `τ`:
```
if p[τ] > UB and p[τ] > VWAP:   pos = +1
elif p[τ] < LB and p[τ] < VWAP: pos = −1
else:                            pos = 0
```
Equivalently, a long is held only while `p > max(UB, VWAP)` at each check, and the same condition gates entry.

**B1-text (alternative).** Entry on the band alone (`p > UB` → long); exit when `p < max(UB, VWAP)` at a later check (PDF p.9, p.13). When `p > UB` but `p < VWAP` this version enters and holds for 30 minutes; B1-code does not enter.

Recommendation: B1-code controls, because the paper's FAQ names the code as the reference (Q1, Q10). **User decision**, since it changes the trade list and the code was relayed to me rather than read line by line.

Stops are evaluated **only at decision times** (PDF p.9; code; B-05). The sentence on p.13, "as soon as the price crosses", is not implemented by the authors. A continuous-stop version is a separate variant (B1-cont), not a setting.

Size as B0. Replication target: 380% total, Sharpe 1.24, 7,668 trades (PDF Table 2, Table 4).

## B2 — B1 signal + volatility-target sizing

Signal identical to B1.
```
ret[d]  = PCraw[d] / PCraw[d−1] − 1          (close-to-close, last regular bar)
μ       = (1/14) · Σ_{i=1..14} ret[t−i]
σ_d[t]  = sqrt( (1/13) · Σ_{i=1..14} (ret[t−i] − μ)² )
lev[t]  = min( 4 , 0.02 / σ_d[t] )
N       = floor( AUM[t−1] · lev[t] / O[t, 09:30] )
```
(PDF p.15.) No trading until 14 returns exist (the code instead uses 4× when volatility is undefined, B-09). The window ends at `t−1` as the paper writes; the MATLAB code uses 15 returns and the Python code appears to end at `t−2` (B-08).

Open question on `ret`: on ex-dividend days an unadjusted close-to-close return is biased by the dividend. Proposed: total-return daily series for `σ_d` only. Minor; flagged.

Replication target: 1,985% total, 19.6% annualised, volatility 14.3%, Sharpe 1.33, max drawdown 25%, to April 2024 (PDF Table 3).

## Execution and costs for B

**B*-paper.** Fill at `p[τ]` (the decision bar's close) for every position change; final exit at the last bar's close. Commission `$0.0035 × N` per order with a `$0.35` minimum (code); slippage `$0.001 × N` per order (PDF p.10; absent from the public code, B-10). A reversal is two orders.

**B*-exec.** Fill at `O` of the next bar (the bar stamped `τ`) worsened by slippage `s`; if quotes exist, at the ask/bid at `τ + λ`. Final exit by a market-on-close-style assumption at the last bar's close worsened by `s`. Margin check: if `N·P` exceeds 4× equity (or the broker's actual intraday limit) the order is reduced. Participation cap as in A1-exec.

The paper's slippage figure was measured against "the Open price of minute HH:MM" (p.25), which matches the B*-exec reference price better than the B*-paper one. That is a reason to expect B*-paper to be slightly optimistic relative to what the authors measured.

## Timing audit (both families)

| Candidate | Last information used | Decision | Fill in -paper form | Causal? | Executable? |
|-----------|----------------------|----------|---------------------|---------|-------------|
| A1/A2 | `C[09:34]`, known at 09:35:00 | 09:35:00 | `O[09:35]`, the first print at/after 09:35:00 | Yes | Only with zero latency and no spread |
| B0–B2 | `C` of bar ending `τ`, bands, VWAP | `τ` | That same close | Yes (no future data) | No: the order cannot be filled at the print that triggered it |

Neither published baseline uses future information. Both assume a fill at the decision print. For A that assumption is about one to two cents; for B it is about a tick, 7,668 times.

## Things neither paper specifies that the specs must

1. Early closes, unscheduled closes, circuit-breaker halts (four in March 2020), and sessions with missing opening minutes.
2. Daylight-saving handling for vendors that deliver UTC.
3. Whether a bar with zero volume exists or is absent (Alpaca and Massive emit no bar; forward-fill rules affect `σ[t, m]` and VWAP).
4. Corporate actions: SPY and QQQ dividends (quarterly), TQQQ splits.
5. Equity compounding conventions when commission minimums bind at small size.
6. For B: whether the 09:30 "open" is the first one-minute bar's open or the official opening auction print. These can differ by cents and every band of the day is anchored to it. Independent replicators report SPY opens differing by "a couple cents" across sources (QuantConnect forum, unaudited).

## Decisions this audit needs from you

| # | Decision | Options | My recommendation |
|---|----------|---------|-------------------|
| S-1 | A: minimum risk distance `R_min` | $0.01; $0.05; 0.02% of price | 0.02% of price (scale-free across QQQ and TQQQ) |
| S-2 | A2: leverage cap | 4× (paper); broker-true (≈1.33× if RN 09-53 applies) | Both specs; evaluate only the broker-true one |
| S-3 | A/B: execution model for -exec | next-bar open + fixed cents; quote-based where data exists | Fixed-cents grid first (free), quote-based if you approve quote data |
| S-4 | B1: entry gated by VWAP? | B1-code; B1-text | B1-code, after re-reading the notebook directly |
| S-5 | B: prior close on ex-dividend days | dividend-adjusted (code); raw (paper formula) | Dividend-adjusted |
| S-6 | Is the ATR-stop family in scope? | Register H-A3 now; defer | Defer until A1/A2 are replicated |
| S-7 | Is the futures (NQ) version in scope? | Register H-B4; defer | Defer; it needs different data and a different cost model |
