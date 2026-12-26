# HIGH_OPEN_DECISIONS.md

**High second pass — decisions that need you.** Prepared 26 December 2026.
Ten decisions, each with my recommended default and what follows from it. This replaces the 21-row table in `OPEN_DECISIONS.md` for planning purposes; Medium's file is unchanged. The mapping from Medium's IDs is in section 3.

Nothing here is approved until you say so. No purchase, account, download or vendor contact has been made.

---

## 1. Ten decisions

### H-01 — Data-rights route, before any download

| | |
|---|---|
| Question | How do we establish, in writing, what may be done with the data? |
| Why it is open | Alpaca has two possible governing agreements and I could not show which applies to a paper-only login. Its market-data agreement restricts AI tools; its own MCP server points the other way. Kibot and FirstRate licences are permissive but undated |
| Options | (a) Send written questions to Alpaca and to Kibot first, and wait. (b) Rely on my reading of the public terms. (c) Use only a source whose licence already permits AI-assisted processing and permanent retention |
| **Recommended** | **(a)**, with (c) as the fallback if Alpaca does not answer clearly. Draft questions are in `HIGH_DATA_AND_LICENCE_REVIEW.csv`, column `question_to_put_to_vendor_in_writing`. You send them; I do not contact vendors |
| If you choose (b) | Risk of breaching Alpaca's AI clause or its declared-use requirement. My reading is an inference, not legal advice |
| Blocks | Everything that touches real data |

### H-02 — Primary source for Strategy A (QQQ and TQQQ, January 2016 onward)

| | |
|---|---|
| Options | (a) Alpaca free plan, if H-01 comes back clean. (b) Kibot one-off purchase, about $145 before tax for SPY, QQQ and TQQQ on 26 Dec 2026. (c) Massive Advanced at $199 a month, deleted afterwards. Massive Developer is **no longer an option**: its ten-year window is rolling and already misses most of 2016 |
| **Recommended** | **(a) as primary if confirmed; otherwise (b).** Whichever is primary, a second source is needed for cross-checks (H-03) |
| Consequences | (a) costs nothing but carries the tightest AI terms and a deletion duty. (b) has the most suitable licence and no documented provenance, so it cannot be trusted alone. (c) is the only route to quotes but leaves nothing to keep |
| Note | Any purchase is yours to make. I will not buy anything |

### H-03 — Strategy B history and the second source

| | |
|---|---|
| Question | Replicate B on the full 2007–2024 sample, or only from 2016? And which second vendor provides the cross-check? |
| Options | (a) Partial replication from 2016, labelled partial; Massive Basic (free, latest two years) as the only overlap check. (b) Buy the Kibot set, which also covers 2007–2015 and acts as second source for A. (c) University WRDS access, if you have it |
| **Recommended** | **(b) if you are willing to spend about $145; otherwise (a).** With (b), one purchase gives both the long SPY history and a second vendor for A |
| Consequences | Under (a), three quarters of the B sample is untested, including 2008, and the published Table 3 cannot be reconciled. Under (b), the 2007–2015 result rests on a single vendor of unknown provenance and must be labelled so |

### H-04 — Quote or trade data for execution checks

| | |
|---|---|
| Why it changed | Medium proposed Databento's consolidated dataset. Its history starts 30 June 2025, so it cannot cover the sample |
| Options | (a) Bars only: entry tested at the 09:35 open and the 09:36 open; cost as a fixed-cents grid. (b) One month of Massive Advanced for historical quotes, deleted afterwards. (c) Ask Alpaca whether free-plan historical quotes exist for 2016 onward |
| **Recommended** | **(a) now; revisit only if A2 survives the grid.** Add (c) to the written questions in H-01 at no cost |
| Consequences | Under (a) the central question for TQQQ, what the 09:35 entry really costs, stays an assumption. The report must say so beside every A2 figure |

### H-05 — Broker and margin scenario

| | |
|---|---|
| Question | Which leverage caps do the executable specs use? |
| Why it is open | FINRA's day-trading rules changed on 4 June 2026 and firms may run either regime until October 2027. No broker has been named. I found no broker's published rate for TQQQ |
| Options | (a) Name a broker and obtain its written intraday margin schedule for QQQ, SPY and TQQQ, long and short. (b) Use the rule-minimum inference: QQQ and SPY 4.00× long, 3.33× short; TQQQ 1.33× long, 1.11× short. (c) Cash only, 1× |
| **Recommended** | **(b) as the headline, (c) as a sensitivity, and (a) before any result is described as achievable.** The 4× figures stay in the paper-replication specs only |
| Consequences | Under (b), TQQQ sizing is set by the cap on most days, so A2 stops being a test of the 1% risk rule. If your broker is stricter than (b), results overstate size; if it is still on the old regime, they may differ either way |

### H-06 — Which Strategy B signal the executable specs use

| | |
|---|---|
| Question | The paper text enters when price is beyond the band. All three public code versions also require price beyond VWAP. Which is evaluated? |
| Options | (a) Both, as two registered candidates, both reported. (b) Code version only. (c) Paper text only |
| **Recommended** | **(a).** Costs two entries in the trial count instead of one |
| Consequences | (b) or (c) saves a trial but requires choosing without evidence. Choosing after seeing which performs better is ruled out in every option |

### H-07 — Missing-minute rule for the Strategy B bands

| | |
|---|---|
| Question | When one of the previous 14 sessions lacks a minute (every afternoon minute after a half-day), is an older session substituted? |
| Why it needs you | The authors' code substitutes silently. The second-pass brief says this must not happen unless pre-registered |
| Options | (a) Substitute, flagged on every affected decision, with the strict rule run as a pre-registered sensitivity. (b) Strict: no position at that decision. (c) Average what exists, minimum 13 |
| **Recommended** | **(a).** It matches what the authors ran and keeps the strict result visible |
| Consequences | Roughly one session in six has afternoon bands affected. Under (b) those decisions do not trade, which moves the trade list away from the published one |

### H-08 — Minimum effect worth detecting, cost baseline and time horizon

| | |
|---|---|
| Question | What net result would make a candidate worth continuing, at what costs, judged over how long? |
| Options for the threshold | Net Sharpe of at least 0.5 at the central cost and above zero at the pessimistic cost (Medium's suggestion, which I keep); or a figure of your own |
| Options for costs | Central: 1¢ a share one way all-in, $0.0035 commission, 1¢ stop slippage, $25,000. Pessimistic: 2¢. The full grid is reported regardless |
| **Recommended** | **Threshold and costs as above. Prospective looks at 1, 2 and 3 years, fixed in advance, descriptive only.** |
| Consequences you should accept before starting | Under simple assumptions, 80% power needs about 6.2 ÷ Sharpe² years: roughly 25 years at a true Sharpe of 0.5, 6 at 1.0, 5 at the paper's 1.13. A three-year prospective window will most likely end "inconclusive" unless the true edge is at least as large as published. The simulation in the validation revisions replaces this rough rule once our own return series exists |

### H-09 — Threat model and where real-data runs happen

| | |
|---|---|
| Question | What must the separation withstand, and how is the run zone built? |
| Options | (a) Accident and your own second looks only: a second macOS user, with the conditions listed in the architecture revisions. (b) Also an assistant that works around a rule: a virtual machine or container holding the key, the data and the runner, with no route from the assistant's environment. (c) Convention only |
| **Recommended** | **(b).** Claude Code's documentation says its own file rules and Bash sandbox do not stop a script from reading a file, and names a VM as the strongest separation |
| Consequences | (b) means I never debug against real rows and every real-data run goes through you or a queue. (a) is lighter and adequate only if you are confident the second user's files, volumes and Keychain are unreachable. (c) gives no holdout and no licence protection |

### H-10 — What the assistant may read from real-data runs, and your plan settings

| | |
|---|---|
| Question | Which output tier crosses from the run zone to me? |
| Options | (a) Tier O1 only: summary metrics, daily returns, equity curve, flag counts. (b) Add O2: trade ledger without prices. (c) Add O3: trade ledger with prices |
| **Recommended** | **(a) until the vendor answers in writing. (c) is acceptable under the Kibot or FirstRate licences if one of those is the source** |
| Also needed from you | Which Claude plan you use, and whether the model-training setting is on. Under a consumer plan with training enabled, anything I read may be retained for years. That matters for Alpaca's and Massive's AI clauses |
| Consequences | Under (a), trade-level reconciliation is done by you and the read-only tooling in the run zone, and I see only counts and attributions |

---

## 2. Now settled as defaults (no decision needed unless you object)

| Topic | Default | Basis |
|---|---|---|
| ORB minimum stop distance | None. Trades are rejected only when the stop distance is zero or negative | Paper and both notebooks |
| ORB target on an exact touch | Both readings kept as separate replication specs; the executable spec requires a trade through the level | The authors' two notebooks disagree |
| Participation cap on the fill bar's own volume | Removed everywhere | Look-ahead |
| Order sizing in executable specs | From a price known at the decision, not the fill price | Look-ahead |
| Entry latency with bar data | Two levels: 09:35 open, 09:36 open | One-minute bars cannot resolve seconds |
| Spread | Charged once, through one of two exclusive cost models | Double counting |
| Replication verdict | Explained bridge, with exact agreement required only on fixtures and between the two implementations | Authors' own vendors disagree by large factors |
| "Sealed 2026 holdout" | Renamed a historical implementation check. Only data after a signed freeze counts as prospective | Results to 24 Nov 2026 are public |
| TQQQ spec | Standalone file; never inherits QQQ's | Brief; splits; cost scale |
| ATR stops, futures, overnight-gap trade, continuous stops | Outside the baselines; each needs its own registration | Different strategies |
| Strategy B paper and code versions | Separate files; three volatility-window definitions recorded | Paper, MATLAB and Python disagree |
| Session bounds and early closes | From an exchange calendar; vendor bars after the close are dropped | Authors' chart of one vendor's half-day bars |
| Data cleaning | Calendar and documented conventions only; no outcome-driven repairs | Authors' cleaning rules unpublished |
| Reddit and forums | Manual reading only; you paste link, short excerpt and date. No scraping, no API application | No policy page could be read by automation; user agreement bars collection without permission |
| The "133 / 68 / 11 / 0" claim and the "50–60 trades" attribution | Unverified; not used | Source refused automated access; nothing corroborates it |
| Alpaca's MCP server | Not connected | Exposes trading tools; licence position unclear |
| Engine, roles, model names | Small custom engine; main session, read-only auditor, separate independent implementer, non-assistant runner; no hard-coded model names | Medium, with the role conflict fixed |
| Code-size estimates | Withdrawn | No basis |

---

## 3. Mapping from Medium's decisions

| Medium ID | Status after the High pass |
|---|---|
| D-01 | → H-01, H-02. Option (b) Massive Developer withdrawn |
| D-02 | → H-03. Kibot price and licence now read |
| D-03 | → H-03 |
| D-04 | → H-08 |
| D-05 | → H-08. Participation-cap element removed |
| D-06 | → H-05. "≈1.33× if RN 09-53 applies" replaced by scenarios with separate long and short caps |
| D-07 | → H-10, H-01 |
| D-08 | → H-04, with corrected definitions |
| D-09 | **Withdrawn.** No minimum stop distance in any baseline |
| D-10 | → H-06. The condition "after re-reading the notebook" is met |
| D-11 | Settled: paper files raw, code files adjusted |
| D-12 | **Withdrawn.** Replaced by the reconciliation tree |
| D-13 | → H-04. Option (b) Databento withdrawn |
| D-14 | → H-09 |
| D-15 | **Withdrawn.** Replaced by the freeze-record rule |
| D-16 | Settled: all deferred |
| D-17 | Settled: manual only |
| D-18, D-19 | Settled, with the auditor role split in two |
| D-20 | Superseded by H-09: real data lives in the run zone, not under the research user |
| D-21 | Advisory; unchanged |

## 4. Still unverified after two passes

1. Any Reddit thread content and Reddit's live policy pages.
2. Which Alpaca agreement governs a paper-only login; the first date of Alpaca's free history; whether free historical quotes reach 2016.
3. Any broker's intraday margin rate for TQQQ; Regulation T text.
4. Kibot's data source and bar construction; IQFeed's storage terms.
5. The ORB paper's original code and the SPY paper's Table 1 code; neither is public.
6. Sharpe and trade-count conventions used in both papers.
7. What changed in the September 2025 revisions of both papers.
8. Upload dates of the two videos.
9. TQQQ split dates from ProShares directly (relayed only).
10. Your Claude plan and its training and retention settings.
