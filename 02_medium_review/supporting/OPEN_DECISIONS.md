# OPEN_DECISIONS.md

**Prepared:** 26 Dec 2026. Each item: options, my recommendation, impact, and whether your approval is required. Nothing below has been acted on.

| ID | Decision | Options | Recommendation | Impact if wrong | Approval |
|----|----------|---------|----------------|-----------------|----------|
| **D-01** | Primary data source for A (QQQ, TQQQ 2016 →) and for SPY 2016 → | (a) Alpaca free plan, SIP, raw; (b) Massive Developer $79/month; (c) one-off purchase | (a), after you read the Alpaca market-data agreement yourself | Wrong vendor → re-pull and re-audit; licence breach risk if terms are misread | **Required** (account creation and terms acceptance are yours to do) |
| **D-02** | Scope of Strategy B given no free SPY data for 2007–2015 | (a) Partial replication 2016 →, labelled partial, compared with the paper's monthly table; (b) check university WRDS access; (c) buy: Kibot $125 one-off / FirstRate (price to confirm, perpetual licence) / Massive Advanced $199 for a month (delete after) / IQFeed ≈ $180 first month; (d) defer B | (a) now, decide (c) after A is done | (a) cannot test 2008–2015, where much of the published return sits | **Required** for any spend |
| **D-03** | Second vendor for cross-checking | (a) Massive Basic free, last 2 years; (b) Massive Developer for one month; (c) none | (a) | Without overlap, vendor error is invisible | Required for (b) |
| **D-04** | Minimum economically meaningful net effect, per candidate | e.g. net Sharpe ≥ 0.5 at 1¢/share slippage; or net expectancy ≥ 0.05R (A); or net annual return ≥ buy-and-hold at lower drawdown | You choose. I suggest net Sharpe ≥ 0.5 at the central cost and > 0 at the pessimistic cost | Sets power statements and the supported/inconclusive/contradicted verdict; chosen after results it is worthless | **Required, before any run** |
| **D-05** | Central and pessimistic cost assumptions | Slippage per share one-way: 0.5¢ / 1¢ / 2¢; commission 0.0035 or 0.005; account size $25k / $100k; participation cap 1% of minute volume | Central: 1¢, $0.0035, $25k, 1%. Pessimistic: 2¢ | Decisive for A2; important for A1 and B | **Required, before any run** |
| **D-06** | A2 leverage cap on TQQQ | (a) 4× as in the paper; (b) broker-true intraday buying power (≈1.33× if FINRA RN 09-53 applies); (c) both, evaluate only (b) | (c). Please confirm the figure with your broker | (a) overstates achievable size by up to 3× | **Required** |
| **D-07** | How the agent may touch licensed data | (a) Scripts only; agent sees hashes, summaries, run outputs; (b) agent may read normalised bars; (c) ask the vendor in writing first | (a), and (c) if results will ever be shared | Possible breach of Alpaca §9(i) (AI-tool clause); data sent to the model provider | **Required** |
| **D-08** | Execution model for `-exec` specs | (a) Next-bar open ± fixed cents (free); (b) quote-based using historical NBBO where obtainable; (c) both | (a) first; (b) only if D-13 is approved | (a) may misstate 09:35 costs in either direction | Required for (b) |
| **D-09** | `R_min` for ORB (reject trades with tiny stop distance) | $0.01; $0.05; 0.02% of price | 0.02% of price | Tiny-R trades are always max-size; a few of them can dominate | Required |
| **D-10** | B1/B2 entry rule | (a) Authors' code: enter only if beyond band **and** VWAP; (b) paper text: band only | (a), after re-reading the notebook directly | Different trade list; replication target may not be reachable with the wrong one | Required |
| **D-11** | Prior close used in B on ex-dividend days | (a) Dividend-adjusted (code); (b) raw (paper formula) | (a) | About four days a year | Advisory |
| **D-12** | Replication tolerance | Proposed: trades ±2%, win rate ±2 pts, Sharpe ±0.15, same-sign years 6 of 7 (A) / 14 of 17 (B) | As proposed, fixed before the run | Too tight → chasing vendor noise; too loose → false comfort | Required |
| **D-13** | Quote-data feasibility check | (a) Test whether Alpaca free historical quotes cover 09:30–09:40 from 2016; (b) Databento free credit; (c) skip | (a) | Without quotes the central question for A2 stays on assumptions | Required |
| **D-14** | Holdout isolation | (a) Separate macOS user for evaluator and vendor key; (b) encrypted volume unmounted during research; (c) convention only | (a) | (c) is not a holdout | **Required** (you create the account) |
| **D-15** | Sealed window start | 2026-01-01; or a later date | 2026-01-01 | Longer sealed window → less validation data, slightly more power | Required |
| **D-16** | Hypotheses outside the five candidates | Register now or defer: H-A3 (ATR-stop ORB), H-B4 (Noise Area on NQ futures), H-B5 (continuous-stop B1) | Defer all until baselines are replicated | Scope creep; more trials to account for | Required |
| **D-17** | Reddit and practitioner input | (a) Manual reading, user-pasted link + excerpt + date; (b) apply for approved API access; (c) none | (a). Read Reddit's four policy pages yourself before considering (b) | Terms and litigation exposure | Required |
| **D-18** | Engine | (a) Small custom loop + blind second implementation; (b) existing framework | (a) | (b) ties results to a framework's bar heuristics | Required |
| **D-19** | Agent roles | (a) Main session + read-only auditor + non-Claude evaluator; (b) seven agents | (a) | — | Required |
| **D-20** | Where raw data lives | (a) Outside the repo (`~/quant-data`), never in git; (b) in-repo `data/raw` | (a) | Licence and accidental-commit risk | Advisory |
| **D-21** | Report-file location | These nine files are in the working folder root. Move to `reports/decisions/` when the repo is created? | Yes | — | Advisory |

## Items I could not resolve and that need a human to look

1. Reddit's current Help article, Data API Terms, Public Content Policy and User Agreement (blocked to automation).
2. Whether Alpaca's Master Market Data agreement or its Brokerage Agreement governs a free-plan account, and the exact first date of free SIP history.
3. Current FINRA Rule 4210 treatment of leveraged ETFs and the status of FINRA's day-trading margin rule changes; your broker's actual TQQQ intraday buying power.
4. Kibot and FirstRate licence terms and prices; IQFeed storage terms.
5. Databento `EQUS.SIP` history start and the cost of a narrow quote pull.
6. The SPY authors' Colab notebook, read line by line (it was relayed by a fetch tool).
7. What changed in the September 2025 revisions of both papers.
8. Upload dates of the two videos; timecoded transcripts.
9. TQQQ's split history, from ProShares.
