# HIGH_SECOND_PASS_AUDIT.md

**Independent second-pass audit of the Medium decision package.** Prepared 26 December 2026.

## 1. Verdict

The Medium package got the direction right and several important details wrong. Its core recommendations survive: replicate before evaluating, keep paper and executable specifications apart, use a small custom engine, treat every run as a trial, and do not trust videos, forums or free data labels. But it contained two look-ahead rules in its own executable ORB specification, a margin statement resting on a repealed rule, a "sealed holdout" that was not sealed, replication tolerances with no basis, two data options that cannot deliver the dates they were proposed for, and an isolation design that Claude Code's own documentation says would not hold.

**The design is not ready for implementation.** Five things must happen first; they are in section 8.

The ChatGPT audit was right on eight of its nine issues and partly right on one (the power calculation). This pass confirmed those, corrected one, and found further problems neither earlier review had: see section 4.

## 2. Scope and method

| | |
|---|---|
| Done | Re-read all Medium files and both reference audits. Viewed six PDF pages as rendered images. Read both ORB notebooks and the SPY Python notebook cell by cell, the MATLAB code and a third SPY implementation from page text. Viewed all seven chart images in the authors' data-quality article. Read the authors' November 2026 update. Read FINRA Regulatory Notice 26-10 and two Alpaca agreements directly. Three research sub-agents read FINRA and SEC documents, Claude Code documentation, Reddit policy material and vendor terms; I spot-checked their key findings against the saved page text |
| Not done, by instruction | No code written. No backtest. No market data downloaded. No authenticated API call. No account, subscription, purchase or acceptance of terms. No broker connection. No Reddit scraping, mirrors or caches |
| Attachments | All nine were present and readable. Both transcripts are truncated (video 1 at lines 64–66, video 2 at lines 211–213) and have no timestamps; nothing was reconstructed and no timecodes were invented |
| Evidence labels | DIRECT, AGENT, RELAYED, AUTHOR, INFERENCE, NOT VERIFIED. Defined in `HIGH_SOURCE_AND_CODE_VERIFICATION.md` §0 (cited below as V§n) |
| Medium files | Unchanged. Corrections are in six new `HIGH_` files listed in section 9 |

## 3. Correction matrix — the nine issues raised by the ChatGPT audit

### A. FINRA margin and TQQQ

| | |
|---|---|
| Medium said | TQQQ day-trade leverage is about 1.33× under FINRA Regulatory Notice 09-53; 4× is not obtainable |
| High verification | The number survives for a **long** position. The mechanism does not. FINRA replaced its day-trading margin provisions, including the buying-power formula and the $25,000 minimum, with an intraday margin standard effective 4 June 2026 (DIRECT). Maintenance rates are unchanged: 75% long and 90% short for a 3× fund (DIRECT and AGENT). Firms may stay on the old regime, by account, until 20 October 2027 (AGENT). No broker's TQQQ rate was found |
| Correction | Paper specs keep 4×. Executable specs take a named margin scenario with separate long and short caps: QQQ and SPY 4.00× long and **3.33× short**; TQQQ 1.33× long and **1.11× short**. These are inferences from the rule minimum. The broker's actual limit stays unresolved. No universal cap is stated |
| Evidence | <https://www.finra.org/rules-guidance/notices/26-10> (20 Apr 2026); <https://www.finra.org/rules-guidance/notices/09-53> (31 Aug 2009); <https://www.finra.org/rules-guidance/guidance/interps-4210> (26 Oct 2026). V§7 |
| Impact | High. The short-side caps are new and reach A1 and B2, not only A2. With TQQQ near 1.33×, the cap rather than the 1% risk rule sets the size on most days |
| Both reviewers | Compatible. Medium's figure was a reasonable inference; ChatGPT was right that it was presented as a rule and that the rule had changed |

### B. Power calculation

| | |
|---|---|
| Medium said | Daily dispersion about 1.84R; about 1,240 trades (4.9 years) to detect 0.13R at 80% power |
| ChatGPT said | Not strictly derivable; mapping percent return to R needs equal risk on every trade, which the leverage cap breaks |
| High verification | **Partly disagree with ChatGPT.** The paper measures results in units of the 1% risk budget, not stop distance (p.5 and p.8, DIRECT). Under that unit, daily P&L in R equals daily return ÷ 1% whether or not the cap binds, and Table 2 volatility gives 1.83R directly. Medium's figure is derivable. Medium's fault was not saying which R it meant, and using R for stop distance elsewhere |
| Correction | Keep the table as an illustration with its assumptions stated; show the range from rounding (about 1,100–1,370 trades); name the two R units; replace with simulation on our own daily returns against a pre-declared net effect once those exist |
| Evidence | ORB paper pp.5, 8, 13. V§1.1 |
| Impact | Medium. The conclusion is unchanged: a few months or a few dozen trades cannot establish an edge |

### C. ORB execution

| | |
|---|---|
| Medium said | Cap orders at a fraction of the 09:35 bar's volume; test latency of +1 s and +5 s; model spread and impact; reject trades below a minimum stop distance; a target touch is not a fill |
| High verification | All five ChatGPT points confirmed. The volume cap uses a figure not known until 09:36. One-minute bars cannot represent delays of seconds. Spread could be charged twice. `R_min` is in neither the paper nor either notebook. The touch rule conflicts with the fixture table |
| Correction | Cap deleted; realised participation reported after the fact. Two latency levels only. Two exclusive cost models. `R_min` removed. One fixture expectation per spec |
| Evidence | Medium `STRATEGY_SPEC_AUDIT.md` A1-exec; `VALIDATION_PROTOCOL.md` §4. ORB paper p.5. Both notebooks. V§4 |
| Impact | High. See also section 4, items 1–3, which go beyond the ChatGPT audit |

### D. Event-time causality

| | |
|---|---|
| Medium said | Assert `last_input_ts < decision_ts ≤ fill_ts` |
| High verification | Confirmed insufficient. The 09:34 bar completes at exactly 09:35:00, so a correct run fails the strict inequality; and the assertion cannot tell a paper-idealised fill from an executable one |
| Correction | Eight-field event ledger and five assertions, including one that order size depends on nothing available after the decision |
| Evidence | `HIGH_ARCHITECTURE_AND_VALIDATION_REVISIONS.md` §2.2 |
| Impact | High. This assertion is what would have caught the look-ahead in C |

### E. Holdout dates

| | |
|---|---|
| Medium said | Sealed window from 1 January 2026 to the spec freeze; also that nothing before the review date is clean |
| High verification | Contradiction confirmed. The authors published results through 24 November 2026 (DIRECT) and the videos run to October 2026 |
| Correction | Four windows: published sample; public post-publication period; historical implementation check, run once and labelled as not independent; prospective, from the first session after a signed freeze of spec, code, protocol and data contract. 26 December 2026 is a Saturday, so the earliest possible session would be 28 December; in practice later, since nothing is frozen |
| Evidence | <https://concretumgroup.substack.com/p/opening-range-breakout-on-tqqq-the> (29 Nov 2026; data to 24 Nov 2026). V§4.1 |
| Impact | High. There is no clean historical out-of-sample test available to this project |

### F. Replication tolerances

| | |
|---|---|
| Medium said | Trades ±2%, win rate ±2 points, Sharpe ±0.15, same-sign years |
| High verification | No basis found. The authors' own charts show the same rules ending anywhere from about $130,000 to $620,000 across four vendors over ten years, and one vendor's 2026 re-download of identical dates ending near $68,000 against about $390,000 from its 2023 download (DIRECT, chart images) |
| Correction | Tolerances withdrawn. Seven-step reconciliation tree: exact agreement on fixtures and between two independent implementations; everything else attributed by cause and reported as a range |
| Evidence | <https://concretumgroup.com/backtesting-data-quality-can-your-data-provider-be-trusted/> (12 Apr 2026, modified 24 Apr 2026; data 2016–2026). V§5 |
| Impact | High. Replication becomes a finding about data and rules, not a gate |

### G. Data rights and AI exposure

| | |
|---|---|
| Medium said | Alpaca free plan is the best free source; scripts read data and the assistant reads only reports; Kibot and FirstRate terms unverified |
| High verification | Alpaca's market-data agreement (last updated 19 Oct 2026, DIRECT) defines market data to include derived data that can identify or recalculate it, treats backtesting by script as a use that must be declared, restricts exposure to AI tools and MCP-style interfaces, and requires deletion within five business days of termination. Data reached through a brokerage login may instead fall under older brokerage terms with no AI clause; which applies to a paper-only login is NOT VERIFIED. Alpaca also publishes its own MCP server (AGENT). Kibot's licence expressly permits AI-assisted processing and permanent retention (AGENT, spot-checked); its data source is undocumented |
| Correction | Written vendor clarification becomes a gate before any download. Output tiers define what may reach the assistant; trade lists with prices are treated as market data until a vendor says otherwise. Raw data and keys leave the assistant's environment entirely |
| Evidence | <https://files.alpaca.markets/disclosures/library/Alpaca+-+Market+Data+-+Master+Services+Agreement.pdf>; <https://www.kibot.com/license.html> (undated). V§10. `HIGH_DATA_AND_LICENCE_REVIEW.csv` |
| Impact | High. Changes the data options and the architecture |

### H. Architecture and audit trail

| | |
|---|---|
| Medium said | Raw data outside the repository under the same user; key in the Keychain; run folders made read-only; JSONL trial log; a read-only auditor who might also write a second implementation; a second OS user described as the strongest option in the docs; size estimates for the engine |
| High verification | All ChatGPT points confirmed. Claude Code's documentation says the Bash sandbox does not cover the Keychain or environment variables by default, that file rules do not stop a script, that a dedicated VM is the strongest separation, and that it provides no tamper-evident log (AGENT). The owner of a file can undo `chmod`. A role without Bash or write access cannot produce or run code. The size estimates had no basis |
| Correction | Threat model first. Two zones: the assistant's research zone holds no key and no licensed data; a run zone holds both and executes only a user-reviewed signed tag, enforcing allowed dates and candidates itself. Hash-chained log anchored outside the research zone. Auditor split into a read-only reviewer and a separate independent implementer. Estimates withdrawn |
| Evidence | V§8. `HIGH_ARCHITECTURE_AND_VALIDATION_REVISIONS.md` Part 1 |
| Impact | High. More setup; slower iteration; the assistant never sees real rows |

### I. Reddit policy

| | |
|---|---|
| Medium said | Manual reading only; no scraping; threads unverified |
| High verification | Every Reddit thread and live policy page refused automated access again; none was read and no mirror was used. The User Agreement effective 1 July 2026 was read through a copy Reddit filed with a state regulator (AGENT): personal-use licence, no collection of data by any means without permission, API use requires separate developer terms, which were not read. Secondary reporting describes API access as approval-only (RELAYED) |
| Correction | Manual-only stays as a prudent temporary default, no longer worded as an established universal rule. Manual browsing is distinguished from systematic collection. No programmatic route is recommended |
| Evidence | <https://ag.ny.gov/sites/default/files/social-media-policy-report/2026-q1q2-reddit-inc-policy-1.pdf>. V§9.1 |
| Impact | Low. Reddit was never evidence for anything in the design |

## 4. Findings that neither earlier review made

| # | Finding | Evidence | Impact |
|---|---|---|---|
| 1 | **Second look-ahead in Medium's `A1-exec`:** the order is sized from the 09:35 open, which is the fill price and is unknown when the order is sent | Medium `STRATEGY_SPEC_AUDIT.md`, A1-exec | High. Size must come from a price known at the decision |
| 2 | **The authors' two public ORB notebooks disagree with each other.** The 2025 version has no profit target by default and requires price through the target; the 2026 version uses a 10R target filled on a touch, and removes early-close bars. Neither is the paper's code; both are TQQQ only | Both notebooks, DIRECT. V§4 | High. "The authors' code" cannot settle the touch rule. Two replication specs are kept |
| 3 | **Both notebooks mirror the stop** to the other side of the entry when the entry gaps beyond the opening range, instead of skipping the trade | Both notebooks, DIRECT. V§4 | Medium. Not in the paper; kept out of the baseline and counted |
| 4 | **Short-side margin caps** of 3.33× (QQQ, SPY) and 1.11× (TQQQ) | RN 09-53 DIRECT; INFERENCE | High |
| 5 | **Three different volatility windows** for Strategy B sizing: paper 14 returns ending yesterday; MATLAB 15 ending yesterday; Python 14 ending the day before yesterday | Paper p.15 rendered; code. V§3 | Medium. Three spec files |
| 6 | **The authors' code silently substitutes an older session** when a minute is missing from the 14-day window, and trades at 4× when volatility is undefined | Python notebook cells 7 and 9, DIRECT | Medium. The first is exactly what the brief forbids without pre-registration; it is now a named, flagged parameter |
| 7 | **Massive's plan windows are rolling.** The Developer plan already misses nearly all of 2016 and loses a day every day. Medium offered it as a primary source for 2016 onward | Massive knowledge base, AGENT, spot-checked | High. Option withdrawn |
| 8 | **Databento's consolidated dataset starts 30 June 2025.** Medium proposed it for quote checks across the sample | Databento catalogue, AGENT | High. Option withdrawn; no affordable source of 2016–2024 quotes other than a top-tier Massive month |
| 9 | **The data-quality article's text and chart disagree** on the ten-year range, and most of the spread is one vendor's re-download | Chart images, DIRECT. V§5 | Medium. Changes how "vendor risk" should be described |
| 10 | **The authors' own latest figures are weaker than the paper:** last twelve months negative for the paper's stop rule, ten-year Sharpe about 0.7 with drawdown near 40%, slippage still not modelled, and a suggestion to trade futures instead | Substack, 29 Nov 2026, DIRECT. V§4.1 | Medium. AUTHOR claims, not verified by us, but they lower the prior |
| 11 | **Under Alpaca's agreement a trade list with prices is probably still market data** | Agreement §1, DIRECT; INFERENCE | High for what the assistant may read |
| 12 | The ORB paper's QQQ dollar total and its Table 2 percentage differ slightly | p.13, DIRECT | Low |

## 5. Google research summary — audit

| Claim | Status |
|---|---|
| A practitioner lab ran "133 hypotheses, 68 backtested variants, 11 paper-traded strategies, 0 live promotions" | **NOT VERIFIED.** The thread could not be opened. Only its URL slug contains "133". Not used |
| A Reddit consensus that 50–60 trades suffice | **NOT VERIFIED** as attributed, and wrong on the arithmetic: 60 trades at this dispersion detect only about 0.59R |
| Claude Code feature claims | Checked against the documentation (AGENT). Hooks are stronger than Medium said; subagent path-scoping does not exist; no claim was found that a higher effort setting improves factual accuracy |
| LinkedIn model guide; Facebook "answers" page; vendor finance guide | General or promotional. Discarded as evidence |
| Vendor facts (Massive, Databento, Alpaca) | Re-checked at source; see section 3G and section 4, items 7–8. Alpaca's first available date remains unverified because checking it needs an authenticated request, which was not made |

Details in V§9.2.

## 6. What Medium got right

1. The noise-band formula uses absolute moves; the paper's sizing formula is separate from the signal.
2. The two videos are demonstrations, not replications, and tune on the full sample.
3. Paper and executable specifications must be separate, and the paper's fills are idealised.
4. "Free" and "open" are different, and no open 2007–2015 dataset was found.
5. A small custom engine, a deterministic runner, and few roles instead of seven agents.
6. Every run is a trial; no spec reading is chosen by performance.
7. The ORB paper's TQQQ totals are internally inconsistent; the strategy traded every session.
8. No universal 50–60 trade rule; CPCV not needed; deflated Sharpe as a diagnostic only.
9. Prompts, hooks and project instructions are not a security boundary.
10. Reddit content was unverified and was not used as evidence.
11. Transcript line references were accurate.

## 7. Decisions

- **Safe defaults now:** listed in `HIGH_OPEN_DECISIONS.md` §2 (eighteen items).
- **Need your input:** ten decisions, H-01 to H-10, in `HIGH_OPEN_DECISIONS.md` §1. The four that block everything else are the data-rights route (H-01), the data source (H-02, H-03), the run-zone design (H-09) and what the assistant may read (H-10).

## 8. Readiness

**Not ready for implementation.** Before any code or data work:

1. Reconcile this audit with the ChatGPT review, as you plan to.
2. Decide H-01 to H-10.
3. Obtain written answers from the chosen data vendor on permitted use, AI exposure, derived outputs and deletion.
4. Turn the corrections into versioned spec files (the register is in `HIGH_STRATEGY_SPEC_CORRECTIONS.md` §1) and have them reviewed before any engine exists.
5. Build the run zone and the freeze procedure before the first real-data run, not after.

What can start without data or vendors, once you approve: writing the spec files and the synthetic fixtures.

## 9. Files in this pass

| File | Contents |
|---|---|
| `HIGH_SECOND_PASS_AUDIT.md` | This file |
| `HIGH_SOURCE_AND_CODE_VERIFICATION.md` | What was re-read, with page, cell and line references, URLs and dates |
| `HIGH_STRATEGY_SPEC_CORRECTIONS.md` | Spec register and corrections for A1, A2, B0, B1, B2; fixtures |
| `HIGH_DATA_AND_LICENCE_REVIEW.csv` | 17 rows; free access, open licence, history window, retention, redistribution, AI terms and derived-output terms in separate columns |
| `HIGH_ARCHITECTURE_AND_VALIDATION_REVISIONS.md` | Threat model, run zone, audit trail, roles; event ledger, reconciliation tree, windows, cost grid, power |
| `HIGH_OPEN_DECISIONS.md` | Ten decisions with defaults and consequences |
| `HIGH_CHANGELOG.md` | Every substantive change from Medium, with reason and source |

## 10. Limits of this pass

- Vendor terms other than Alpaca's two documents were read by a sub-agent; I checked the key clauses against the saved text but did not read each document end to end.
- Several vendor pages are undated; the date given is the date read, 26 December 2026. Prices and plan windows will drift.
- Margin caps are my inference from rule text, not a broker's statement, and not advice on what to trade.
- Regulation T, Reddit's developer terms, Alpaca's product terms and IQFeed's subscriber terms were not read.
- Framework version facts in Medium's engine table were not re-checked.
- Nothing was run, so every statement about what a correct implementation will show is a prediction from reading code and text.
