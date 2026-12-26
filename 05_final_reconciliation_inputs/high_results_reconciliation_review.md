# Reconciliation Review: Claude Fable High Second Pass

**Review date:** 26 December 2026  
**Inputs reviewed:** `HIGH_SECOND_PASS_AUDIT.md`, `HIGH_SUPPORTING_FILES_COMBINED.md`, and the prior Medium package and ChatGPT audit.  
**Status:** Research/design review only. No code, data download, backtest, subscription, account or broker action is approved by this document.

## Executive verdict

The High pass is materially stronger than the Medium pass. It read the SPY Python notebook cell by cell, read both public ORB notebooks, inspected rendered PDF pages and the authors' data-quality charts, corrected important look-ahead and data-rights problems, and separated published-sample replication from genuine prospective evidence.

**Overall verdict: accept the High package as the current working design, with several amendments below. Do not begin real-data implementation yet.** It is ready to inform a final decision meeting and, after the blocking decisions are settled, a synthetic-specification/fixture phase. It is not ready for vendor data access, purchasing, or a live/paper broker connection.

High's most important improvements are sound:

- Paper text, author-code variants and executable variants are kept distinct.
- The Noise Area uses absolute intraday moves; the earlier signed-formula concern is closed for the supplied PDF.
- The two ORB notebooks disagree with one another; neither is the original paper code.
- The SPY code differs from the paper on entry gating, volatility windows, rounding, missing minutes, slippage and warm-up behaviour.
- The ORB participation cap based on the fill minute's volume and sizing based on the not-yet-known 09:35 open were removed.
- Fixed replication tolerances were withdrawn in favour of an explained reconciliation bridge.
- Historical 2026 data is no longer called a clean sealed holdout; only post-freeze prospective data can provide genuinely forward evidence.
- The raw-data/key/runner boundary is moved outside Claude's research environment.
- Data licensing and AI exposure are treated as hard gates rather than footnotes.

## 1. Decisions I accept

| Area | Decision | My ruling |
|---|---|---|
| Strategy source hierarchy | Keep paper, author notebooks, videos and third-party work as distinct evidence classes | **ACCEPT** |
| ORB target ambiguity | Keep touch and trade-through interpretations as separate reconciliation specifications | **ACCEPT** |
| ORB stop gap | Do not silently copy the notebooks' mirrored-stop behaviour into the paper baseline | **ACCEPT** |
| ORB sizing | Size from information available at the decision, never from 09:35 volume or the 09:35 open if those are not yet known | **ACCEPT** |
| SPY formula | Use absolute move, as shown in the rendered PDF and author code | **ACCEPT; closed** |
| SPY code differences | Preserve paper, Python and MATLAB versions separately where their windows/entry/rounding differ | **ACCEPT** |
| Holdout | Use W1 published replication, W2 public post-publication, W3 historical implementation check, W4 prospective | **ACCEPT** |
| Replication | Remove arbitrary numerical tolerances; explain differences by cause and report ranges | **ACCEPT** |
| Statistics | Reject a universal 50–60-trade pass rule; use a predeclared effect and power analysis | **ACCEPT** |
| Validation methods | DSR as a diagnostic; PBO/CSCV only if choosing among a set of variants; CPCV not mandatory for fixed rules | **ACCEPT** |
| Architecture | Small custom deterministic runner, not seven agents and multiple competing backtest frameworks | **ACCEPT** |
| Isolation | Assistant research zone must not contain licensed raw data, API keys or W4 data | **ACCEPT** |
| Reddit | No scraper or unapproved API route; keep practitioner research as a manual/user-supplied stream until permissions are established | **ACCEPT as temporary default** |
| Scope | No broker connection, order-execution API or paper-trading integration in this phase | **ACCEPT** |

## 2. Important amendments before freezing the design

### 2.1 FINRA margin: rename the ratios and do not treat them as universal caps

High is right that FINRA's new intraday margin framework took effect on 4 June 2026, with an 18-month transition period through 20 October 2027. FINRA says firms may still be transitioning and may impose higher house requirements. The old day-trading buying-power formula and PDT framework are being replaced. See FINRA Regulatory Notice 26-10: <https://www.finra.org/rules-guidance/notices/26-10>.

FINRA Rule 4210 interpretations state ordinary equity maintenance of 25% long / 30% short and, for a 3x leveraged ETP, 75% long / 90% short. See the current interpretation: <https://www.finra.org/rules-guidance/guidance/interps-4210>.

The calculations 1 / maintenance rate therefore give **maintenance-only, no-deficit reference ratios**:

- QQQ/SPY: 4.00x long and approximately 3.33x short.
- TQQQ: approximately 1.33x long and 1.11x short.

Those are not automatically the buying power available at a particular brokerage. They are not guaranteed caps, and a broker may block earlier, impose house requirements, use a different intraday implementation or still be in transition. FINRA also says the new intraday regime supplements existing maintenance requirements; the account's initial-margin, Regulation T, short-sale and broker-specific treatment must be understood together. FINRA Rule 4210's current text: <https://www.finra.org/rules-guidance/rulebooks/finra-rules/4210>. FINRA's investor explanation also notes that firms may set higher requirements: <https://syndication.finra.org/content/understanding-new-intraday-margin-requirements>.

**Change requested:** rename `M-rule-min` to `M-maintenance-only-reference` (or similar). Keep it as a labelled simulation scenario only. Do not describe 4.00x/3.33x/1.33x/1.11x as regulatory caps or as what the user can obtain. Keep `M-paper`, `M-cash` and `M-broker-written` separate. No executable candidate should be called broker-feasible until the actual broker, legal entity, account type and its written long/short requirements are known.

This is especially important because the user's broker and account jurisdiction have not been selected. US FINRA figures should not be presumed to define every non-US customer's account.

### 2.2 A1-exec: E0 is still idealised, not an ordinary executable result

The High package defines E0 as filling at the open of the 09:35 bar with zero delay. But its event-time protocol later classifies Strategy A's 09:35 open as `paper_idealised / zero_latency_next_print`, and says paper-idealised fills must not appear in evaluation results.

Those statements conflict.

**Change requested:**

- Keep E0 as a replication/optimistic-bound scenario, explicitly labelled zero-latency and idealised unless quote/trade sequencing proves the order could arrive before the relevant print.
- Use E1 (09:36 open) only as a coarse delayed-bar stress, not as a claim to model a particular latency.
- If quote/trade data becomes licensed and available, use the first eligible quote/trade after `order_submit_ts` for the executable simulation.
- Keep E0 out of the headline net-of-cost evaluation and promotion decision unless its event ordering is demonstrated.
- For any E0 or E1 fill, reject the trade if the actual fill is already through the stop; do not allow a negative `R_real` to become a trade.

The event ledger's equality rule (`data_available_ts <= decision_ts`) is appropriate for a completed 09:34 bar becoming available at 09:35. But same-timestamp events need an explicit event sequence; timestamp equality alone does not establish that an order could participate in the opening print.

### 2.3 Cost assumptions: 1 cent is a scenario, not a proven central estimate

H-08 proposes 1 cent per share one-way all-in, $0.0035 commission and 1 cent stop slippage as a central case, with 2 cents as a pessimistic case. The report has not established that these are representative for the user's eventual broker, account size, TQQQ liquidity, order type or execution time.

**Change requested:** label them provisional stress points, not the expected live cost. Before promotion, the cost model should be anchored to either:

1. historical NBBO/quotes or suitable trade data for the exact decision and execution windows, with an explicitly documented fill model; or
2. a transparent range of bar-only assumptions, with the conclusion restricted to that range and no claim that it proves achievable fills.

Keep commission separate from spread/slippage. Use per-share commissions and minimums only where the actual broker schedule supports them. Keep stop slippage separate from entry/exit spread so the same spread is never charged twice. Report gross, paper-cost, central-scenario and pessimistic-scenario results side by side.

If quote data is unavailable or not licensed, the executable assessment remains weaker and that limitation must accompany every result.

### 2.4 Strategy B missing-minute rule: code-faithful is not automatically paper-faithful

High proposes `W-substitute` (the most recent 14 sessions that contain that minute) as the code-faithful rule and a strict alternative. That is sensible for reproducing the public code. The paper itself only says previous 14 days and does not specify how missing minutes or half-days are treated.

**Change requested:** label `W-substitute` as the public-code behaviour. For the paper-text specification, explicitly state the missing-minute rule as an implementation assumption, not an unambiguous published rule. Run the strict variant as a predeclared sensitivity. Record the 14 source dates used at every band calculation. Never let a missing bar silently cause a fallback in the canonical data layer.

### 2.5 Independent implementation is a cross-check, not proof of correctness

Exact trade-list agreement between two implementations is a valuable gate. But if both implementations are produced by the same model family, use the same assumptions and consume the same fixtures, they can share the same conceptual error.

**Change requested:** the independent implementation must be blind to the primary engine's code and outputs. Its author should receive only the frozen mathematical specification and independently authored fixtures. Prefer a genuinely separate reviewer/tool or a human review for the critical execution rules. Passing the cross-implementation comparison is necessary, not sufficient: source reconciliation, synthetic edge-case tests and event-time audits remain separate gates.

### 2.6 Power analysis: retain as an illustration, do not make 1,225 trades a pass threshold

High makes a credible correction: the ORB paper's reported R is the 1% risk-budget unit, distinct from per-share stop-distance R. From annualised volatility of about 29%, a daily standard deviation around 1.83 budget-R is a reasonable derivation under the paper's definitions. Under independent, approximately normal daily observations, the familiar calculation gives about 1,225 observations to detect 0.13 budget-R at one-sided 5% significance and 80% power.

However, the strategy has skewed payoffs, possible dependence, changing exposure due to leverage caps and a gross in-sample effect. Therefore this is only a planning illustration. The High plan to run a stationary block-bootstrap power simulation using the project's own daily net returns and a predeclared minimum economically meaningful net effect is the right next method.

Do not interpret five years, 1,225 trades or any other figure as a universal minimum or automatic validation criterion. A one-to-three-year forward period may still be inconclusive.

### 2.7 Replication candidates versus strategy-selection trials

The High package creates paper, code and historical-reconciliation files for good reasons. Those files should not all be treated as independent strategy discoveries or entered into a leaderboard where the best historical result wins.

**Change requested:** classify runs as:

- `source_reconciliation`: reproduce what each source actually specified or coded;
- `baseline_replication`: reproduce a named paper's rules and stated sample;
- `execution_evaluation`: the frozen strategy under executable timing/costs;
- `sensitivity`: predeclared, non-selective robustness scenarios;
- `new_hypothesis`: a genuinely different strategy or rule set.

Count all runs in the multiple-testing ledger, but do not confuse code-reconciliation runs with newly discovered alpha strategies. No interpretation is selected because it has a higher Sharpe or closer P&L.

## 3. Data and licensing conclusions

The High package does not establish a genuinely open, fully licensed, complete one-minute dataset for every candidate and the full original date range. It says no free source was found for SPY 2007–2015, and it distinguishes public/free access from open licensing. That distinction should remain explicit.

My recommended order:

1. **Do not download vendor data yet.** First check whether your university's library or institutional access offers WRDS/TAQ or another suitable licensed source. Institutional access is a possibility to ask about, not an assumption that it exists.
2. Ask Alpaca in writing which agreement governs a standalone Market Data account versus a paper-brokerage login, whether scripted non-display backtesting is permitted, what AI tools may see, what outputs may leave the environment, and what must be deleted.
3. Ask Kibot for source/provenance, trade-condition filters, timestamps, split treatment and sample files before considering its one-off licence. Its permissive AI/retention terms are attractive according to High's review, but unclear provenance is a significant weakness for an ORB strategy sensitive to the first five minutes.
4. FirstRate is another potentially AI-permissive/perpetual option, but price, bar construction and trade-condition methodology still need confirmation. Do not prefer it solely because the licence is convenient.
5. Massive Advanced can be considered only after confirming the rolling history, retention/deletion and AI-tool terms. A one-month subscription is not permission to retain a permanent local archive.
6. If no option meets both data-quality and licence needs, start Strategy B as a clearly labelled 2016+ partial research exercise, not a reproduction of the full 2007–2024 paper.

For any vendor, a written answer should cover raw bars, derived features, trade lists, prices, daily return series, equity curves, AI transmission, retention, deletion and use of a local VM. An AI training opt-out setting alone is not a substitute for a vendor licence that permits the processing and disclosure involved.

## 4. User decisions: my recommended defaults

These are planning defaults, not decisions already made on the user's behalf.

| High decision | My recommended default for now | Why |
|---|---|---|
| H-01 Data rights | No download until written rights are clear; check university access first | Avoid accidental licence breach |
| H-02 Strategy A provider | Keep Alpaca conditional; compare with a small, licensed sample from a provider that permits AI-assisted processing | Free access does not settle data rights or quality |
| H-03 Strategy B history | Start with a 2016+ partial study only if the data rights are clear; defer 2007–2015 purchase until the A work and a B prototype justify it | Avoid paying before the research pipeline is proven; never call partial data full replication |
| H-04 Quotes | Bars-only feasibility first; if A survives realistic bar-cost stress, revisit historical quote access | Cost-conscious and staged |
| H-05 Margin | Keep paper, 1x cash, maintenance-only reference and broker-written scenarios separate; do not select a regulatory multiplier yet | No broker/account is specified and FINRA transition is underway |
| H-06 B1 signal | Keep both band-only and band-plus-VWAP as separately predeclared specifications | Source disagreement; no after-the-fact winner |
| H-07 Missing minutes | Code-faithful substitution and strict 14-calendar-session rule both reported; clearly label paper ambiguity | No silent fallback |
| H-08 Net effect/cost | Do not finalise the 0.5 Sharpe hurdle or 1-cent central cost yet; set the economic hurdle before confirmatory/forward evaluation, after the cost feasibility review | Avoid arbitrary thresholds and anchoring |
| H-09 Isolation | Dedicated VM/container run zone inaccessible to Claude; no vendor keys/raw data in research zone | Strongest practical protection against accidental and assistant-mediated access |
| H-10 Assistant output | O1 summary-only until vendor confirms; expand to O2/O3 only when the licence expressly permits it | Trade prices and derived data may remain licensed data |

## 5. Remaining issues to carry into the final design

1. Resolve the E0 classification and fill-through-stop behaviour.
2. Rename margin scenarios and distinguish maintenance-only references from broker-available intraday buying power.
3. Confirm the exact TQQQ corporate-action/split history directly from ProShares before freezing the data contract.
4. Confirm whether QQQ/ TQQQ 5-minute opening-range OHLC is built from one-minute bars or sourced as native five-minute bars; compare both where possible because bar construction/eligible prints can change the signal.
5. Define how the `-exec` SPY versions handle entry-on-band versus entry-on-band-and-VWAP; keep both if no authoritative source resolves it.
6. Keep the public notebook implementations as source-reconciliation targets, not proof of the exact private code used for the paper's headline results.
7. Treat video statements as practitioner claims. Video 2 is about futures and cannot validate the SPY ETF implementation.
8. Do not state that no open data source exists universally; say none was found in the researched sources and preserve the search scope/date.
9. Confirm the user's actual broker/account jurisdiction only when broker-feasible leverage becomes relevant.
10. Confirm the data vendor's approved output tier before any results reach Claude.

## 6. What is ready now, and what is not

### Ready after user approval

- Versioned mathematical specification drafts.
- Synthetic test fixtures with one expected outcome per specification.
- Source/evidence register and experiment taxonomy.
- A threat model and run-zone prototype using synthetic data only.
- A deterministic runner prototype that has no vendor connection and cannot access real or prospective data.

### Not ready

- Any real-data download or API key setup.
- Any claim that Alpaca, Massive, Kibot, FirstRate, Databento or IQFeed is the final approved source.
- Any fixed leverage cap described as broker-available.
- Any real-data execution result from E0 described as executable.
- Any final central transaction-cost estimate without appropriate quote/fee evidence.
- Any claim of independent OOS validation based on 2023–2026 public results.
- Any paper-trading or live broker integration.

## 7. Overall conclusion

**The High pass should be accepted as the current working design after the amendments in Section 2.** It is not necessary to run another broad Fable High review immediately. The next useful step is to settle the ten user decisions and ask Claude only for a narrow correction addendum to the contradictory or still-open specification points—not to regenerate the entire research package.

The project can progress safely with synthetic specifications and tests before choosing a vendor, provided the run-zone prototype contains no real data, credentials or broker connection. Real-data work begins only after licensing, output permissions, data provenance and the execution model are resolved.

---

## References checked for this reconciliation

- FINRA Regulatory Notice 26-10, effective 4 June 2026; phase-in through 20 October 2027: <https://www.finra.org/rules-guidance/notices/26-10>.
- FINRA Rule 4210 (current): <https://www.finra.org/rules-guidance/rulebooks/finra-rules/4210>.
- FINRA Interpretations of Rule 4210, including 4210(c)/13 for leveraged ETPs: <https://www.finra.org/rules-guidance/guidance/interps-4210>.
- FINRA investor explanation of new intraday margin requirements: <https://syndication.finra.org/content/understanding-new-intraday-margin-requirements>.
- SEC order approving FINRA's rule change, Release 34-105226: <https://www.sec.gov/rule-release/34-105226>.
- Schwab's explanation of its own intraday buying-power implementation (broker-specific, not a universal FINRA entitlement): <https://www.schwab.com/learn/story/schwab-changes-rules-around-day-trading>.
