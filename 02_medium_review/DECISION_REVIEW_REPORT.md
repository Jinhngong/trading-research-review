# DECISION_REVIEW_REPORT.md

**Independent decision review — quantitative trading research project**
**Prepared:** 26 December 2026 · **Status:** review package for reconciliation. No code was written, no backtest was run, no account or service was set up, nothing was purchased.

Companion files: `SOURCE_RECONCILIATION.md`, `STRATEGY_SPEC_AUDIT.md`, `DATA_FEASIBILITY_MATRIX.csv`, `DATA_RECONCILIATION_PLAN.md`, `ARCHITECTURE_PROPOSAL.md`, `VALIDATION_PROTOCOL.md`, `OPEN_DECISIONS.md`, `SOURCE_REGISTER.csv`.

Evidence labels: **[FACT]** checked in a supplied file or an official page · **[AUTHOR]** reported by the strategy authors, unaudited · **[INDEP]** third-party replication, unaudited · **[ANECDOTE]** presenter/practitioner statement · **[ASSUMPTION]** · **[REC]** my recommendation.

How sources were checked: I read both PDFs, both transcripts and the brief in full. Web sources were fetched on 26 Dec 2026 by research sub-agents through a summarising fetch tool, so short web quotes are as relayed and should be re-checked before formal citation. Several sites refused automated access and are marked **not verified** (all Reddit policy pages, SSRN abstract pages, current Interactive Brokers docs, Stack Exchange legal pages).

---

## 1. Executive decision summary

**The project is worth doing as a replication-and-stress exercise. It should not be framed as confirming two profitable strategies.** The evidence available today already points to a narrower question: does anything survive realistic costs, on current data, after publication?

1. **The workflow in the brief is broadly sound and I accept most of it.** Deterministic runner, frozen specs, trial log, public-data-first, no universal trade-count rule, no mandatory CPCV: all ACCEPT.

2. **Three things in the brief are wrong or out of date.**
   - The SPY formula is **not** signed. The supplied PDF shows absolute-value bars on page 6, and the authors' code uses `abs()`. Text extraction drops the bars. Close this item.
   - Databento now lists a consolidated SIP dataset (`EQUS.SIP`); IQFeed's minute history starts May 2007, not January.
   - The brief treats the holdout as something that can be sealed after the fact. It mostly cannot (point 6).

3. **Free data covers Strategy A and does not cover Strategy B.** Alpaca's free plan serves consolidated (SIP) history from 2016 for queries at least 15 minutes old. That spans the whole ORB sample. **No free source for SPY one-minute bars in 2007–2015 was found**, which is about half of the SPY paper's sample and includes 2008, its best year. Cost-free options: replicate B on 2016 onward and label it partial; ask whether you have university WRDS access. Paid options start around $125 one-off.

4. **Data licences constrain the Claude Code design.** Alpaca's market-data agreement (updated 19 Oct 2026) restricts making its data available to AI tools; Alpaca and Massive both require deleting stored data after the licence ends. So scripts read raw data and the agent reads reports, and "download once, keep forever" is not available on the cheap routes.

5. **The published baselines are idealised in ways that matter.** Both fill at the print that triggers the decision. The ORB paper assumes zero slippage and a $0.0005 commission; the authors themselves moved to $0.0035 in November 2026. The TQQQ variant assumes 4× leverage on a 3× ETF, which FINRA margin rules probably do not allow (about 1.33×). The 9,350% headline contradicts its own dollar figure. Details in `SOURCE_RECONCILIATION.md`.

6. **Post-publication evidence is weak to negative, and no clean holdout exists.**
   - ORB [AUTHOR, 29 Nov 2026]: plain TQQQ version −11% to −19% over the last 12 months; ten-year Sharpe 0.71–0.74 against the paper's 1.19; max drawdown about −40% against 28%.
   - ORB [INDEP, Sep 2026]: gross edge matches the paper (+0.13R), net of spread and slippage ≈ zero.
   - SPY [AUTHOR, paper FAQ]: +1.0% for Jan–Aug 2025 with four straight losing months. [INDEP]: Sharpe 0.39 for May 2024–Mar 2026 against 1.34 in sample.
   - SPY [ANECDOTE, Video 2]: on S&P futures 2020–2026 the strategy is "pretty much dead"; the surviving result is on Nasdaq futures, a different instrument from B0/B1/B2.
   - These two strategies were chosen because a presenter said they survived. That is selection on the outcome. Any 2023–2026 window has been publicly summarised. Only data after the spec freeze is clean.

7. **A one-to-two-year holdout cannot confirm these strategies.** With the paper's own figures, detecting the claimed ORB edge needs about 1,240 trades (~5 years); a true Sharpe of 1.0 seen for 18 months clears conventional significance about one time in three. A holdout can catch gross failure. "Inconclusive" is the likely honest verdict and the protocol should allow it.

8. **Architecture: three roles and one small custom engine.** Seven agents: REJECT. Multiple frameworks: REJECT. The holdout is protected by a separate OS account and by keeping the vendor API key away from the agent, not by prompts, hooks or permission rules, which Claude Code's own docs say are not security boundaries.

9. **Reddit: no programmatic access.** Reddit's policy pages could not be read by automation today. Secondary reporting says API access has needed approval since November 2025 and that Reddit is litigating against AI-related scraping. Use manual reading and user-pasted excerpts.

**Recommended order of work** (differs from the brief in step 1 and step 6): (1) you settle the decisions in §9; (2) freeze A1-paper and A2-paper specs and build fixtures; (3) pull Alpaca data under the agreed handling rule and audit it; (4) replicate A1/A2 on 2016–Feb 2023; (5) cost and execution stress, which is the real question for A; (6) decide whether B justifies buying 2007–2015 data, after a free 2016+ partial replication; (7) sealed window once; (8) forward tracking decision.

---

## 2. Decision matrix

| # | Proposed decision | Status | Reason | Trade-off |
|---|-------------------|--------|--------|-----------|
| 1 | Claude assists; a deterministic runner executes | **ACCEPT** | Removes the LLM from fills and metrics | None material |
| 2 | Freeze versioned specs before running | **ACCEPT** | Prevents choosing interpretations by result | Slower start |
| 3 | Separate `-paper` and `-exec` forms of each candidate | **ACCEPT** (my addition) | Replication and evaluation answer different questions | Doubles spec files |
| 4 | Seven agents | **REJECT** | Hand-off loss; boundaries are not enforced anyway | — |
| 5 | Three roles: main session, read-only auditor, non-Claude evaluator | **ACCEPT** | Context separation where it pays | Auditor has no Bash, so it cannot run tests |
| 6 | Custom event-driven engine | **ACCEPT** | Fill rules are the whole problem and must be ours | We own the bugs; mitigated by fixtures and an independent re-implementation |
| 7 | Add VectorBT / Backtrader / Nautilus alongside | **REJECT** | Three conventions, no arbiter. Backtrader has had no release since April 2023 | Lose a ready-made cross-check; replaced by a blind second implementation |
| 8 | Public/free data first | **ACCEPT** | Covers A fully | B incomplete |
| 9 | Alpaca free SIP as primary for A | **USER DECISION** | Best free coverage; AI-tool clause and delete-on-termination need your acceptance | See D-01, D-07 |
| 10 | Buy SPY 2007–2015 data | **USER DECISION** | No free source found | $125–$199+; licence terms vary |
| 11 | Treat a 2016+ SPY run as replication of the paper | **REJECT** | Different sample; must be labelled partial | — |
| 12 | Cross-vendor reconciliation without averaging or deleting | **ACCEPT** | — | Results reported as ranges |
| 13 | Authors' data-quality conclusion ("data confirm the paper") | **MODIFY** | Accept the warning, test the conclusion; their cleaner is internal | — |
| 14 | "50–60 trades minimum" | **REJECT** | Power calculation shows it is off by a factor of ~20 here | — |
| 15 | Power-based adequacy with a pre-set minimum effect | **ACCEPT** | — | You must choose the minimum effect |
| 16 | CPCV mandatory | **REJECT** | Nothing is fitted; no question it answers here | — |
| 17 | DSR as a diagnostic under several trial-count assumptions | **ACCEPT** | — | Cannot count the authors' trials |
| 18 | PBO/CSCV | **MODIFY** | Only if we select among variants | — |
| 19 | One calendar split for both strategies | **REJECT** | Different samples and contamination dates | — |
| 20 | Sealed holdout "inaccessible to agents" | **MODIFY** | Achievable only with OS-level separation and key control; and it is not pristine | Extra setup |
| 21 | Hooks / CLAUDE.md / permission rules as holdout protection | **REJECT** | Official docs say these are not security boundaries | — |
| 22 | Reddit scraper or API collector | **REJECT** | Policy unverified and trending restrictive | Less practitioner input |
| 23 | Reddit via manual reading and pasted excerpts | **ACCEPT** | Lowest-risk route | Slower; small sample |
| 24 | A2 with a 4× cap on TQQQ | **USER DECISION** | Probably not obtainable under FINRA margin rules | Changes A2 materially |
| 25 | ATR-stop "9,350%" variant in baseline | **REJECT** | Selected after results; internally inconsistent figures; slippage-dominated | Can be a separate hypothesis later |
| 26 | Futures (NQ) version in baseline | **REJECT** | Different instrument, data and costs; only presenter evidence | Separate hypothesis later |
| 27 | Hard-coded model names | **REJECT** | Docs: aliases move over time | Record resolved model in audit memos |
| 28 | No broker code, accounts or paper trading in this phase | **ACCEPT** | — | — |
| 29 | Brief's validation order (unit → fixtures → data → look-ahead → …) | **ACCEPT** with one change | Put the cost/execution stress before parameter work; it is decisive for A | — |
| 30 | `experiments/registry.json` | **MODIFY** | Use append-only JSONL | — |

---

## 3. Audit of the design brief and the Google summary

The Google summary was not attached. I can only assess what the brief reports of it.

### Accept
- Claude as research engineer, not trade caller; separated responsibilities; deterministic runner; hashes for data, code, config; preserved failures and full trial counts; timestamp, bar-completion, gap, cost and sizing audits; human approval before changing a spec.
- Evidence hierarchy and source-conflict table.
- Rejecting a universal 50–60 trade rule; rejecting mandatory CPCV; treating DSR/PBO as diagnostics.
- Treating the Reddit "133 hypotheses → 0 promotions" story as an anecdote. I could not locate or verify it.
- Data contract fields (§4.4) and the no-averaging rule.

### Modify
| Brief item | Change | Why |
|------------|--------|-----|
| §3.2 "displayed formula appears signed" | Delete | Wrong for the supplied PDF (p.6 has absolute-value bars); code agrees |
| §3.1 "paper's stated commission is $0.0005" | Add: authors now use $0.0035 | Author update of 29 Nov 2026 |
| §3.1 A2 "leverage constraints" | Make the cap itself a decision | FINRA RN 09-53 leveraged-ETF margin |
| §4.2 Databento "for targeted execution checks" | Note `EQUS.SIP` exists; history start unverified; pre-June-2026 data from third-party captures | Vendor docs |
| §4 public/free first | Add licence facts: delete-on-termination (Alpaca, Massive); Alpaca AI-tool clause | Vendor terms read 26 Dec 2026 |
| §6.2 "Make the independent auditor read-only" | Read-only means no Bash tool; state that | Docs: subagent "can still change files through Bash" |
| §6.2 holdout "inaccessible to ordinary agents" | Add: files Claude reads go to the model provider; protect the vendor API key | Docs; vendors serve sealed dates to any key holder |
| §6.3 layout | Raw data outside the repo; JSONL registry; fewer empty packages | Simpler, safer |
| §7.1 order | Cost/execution stress before parameter neighbourhood | It decides A |
| §8 holdout | State plainly there is no pristine holdout | §7 below |
| §10 "STOP … wait for ChatGPT reconciliation" | Fine as process; note a second LLM review is not independent verification of facts | Both reviewers depend on the same sources |

### Reject
- The implied possibility of a "faithful replication" of either paper's exact numbers. The original datasets are unavailable and, per the authors, not stable.
- Any reading in which the two videos are replications of the papers. V1 used a different period and a single-venue feed; V2 used futures.

### Cannot verify
- The Google summary itself (not attached).
- The Reddit funnel anecdote (no source).
- Reddit's current Help and Data API Terms text (blocked to automation today). The brief's description matches secondary reporting but I did not read the primary pages.
- "IQFeed … high-quality datasets" as an established fact; it is the authors' description.

### Where I disagree with the brief's framing
The brief is careful about method and nearly silent about priors. Before any engine exists, the public record already says: authors with commercial interests; working papers, not peer-reviewed; in-sample design iterations (B0→B1→B2; ATR heatmap); cost assumptions later revised upward by the authors; a threefold vendor spread; and soft post-publication results from the authors' own updates. A sensible prior is that A1 has a small gross edge that costs largely consume, A2's headline depends on leverage that may not be available and fills that are not achievable, and B's SPY edge has faded since 2024. The project's job is to measure how wrong that prior is. Writing the prior down now protects against motivated reading later.

---

## 4. Source findings that change the plan

Full table in `SOURCE_RECONCILIATION.md`. The ones that matter most:

| Finding | Evidence | Consequence |
|---------|----------|-------------|
| No original ORB code exists publicly; the 2026 notebook says it is "not the original code" and runs TQQQ only | [AUTHOR] concretumgroup.com, 23 Apr 2026 | Paper text controls A; notebook fills silences only |
| ORB traded every session in the sample (1,795 trades ≈ 1,795 sessions by my count) | [FACT] ORB PDF p.8; session count is mine | Doji rule never fired in the authors' data: a data-difference diagnostic |
| 9,350% and $6.4M cannot both be right (9,350% of $25k is $2.36M) | [FACT] ORB PDF p.13 | Do not target either |
| TQQQ at 4× | [FACT] ORB PDF p.10; FINRA RN 09-53 [not re-fetched today] | A2 premise in doubt |
| SPY code gates entry on VWAP and fills at the decision bar's close; no slippage term | [AUTHOR code, relayed] | B1 spec fork; `-paper` vs `-exec` |
| SPY paper contradicts itself on stop timing (p.9 sampled vs p.13 "as soon as") | [FACT] | Sampled is baseline |
| SPY headline numbers change within the PDF (1,985% / 2,108% / 2,382%) | [FACT] pp.15, 31, 40 | Name the end date in the target |
| Authors "trade a slightly modified version" and withhold rules | [FACT] SPY PDF pp.30, 34 | Author track-record claims do not validate the published rules |
| Both transcripts lack timestamps and each is truncated once | [FACT] | Cited by line number; re-export if timecodes are needed |

---

## 5. Data feasibility in one table

Details, prices, terms and URLs are in `DATA_FEASIBILITY_MATRIX.csv`.

| Need | Free route | What is missing | Cheapest paid route (your decision) |
|------|-----------|-----------------|--------------------------------------|
| QQQ, TQQQ 1-min, 2016–Feb 2023 (A sample) | Alpaca free, SIP, raw | Exact 2016 start date unverified; licence caveats | — |
| QQQ, TQQQ 1-min, Feb 2023 → now | Alpaca free | — | — |
| SPY 1-min, 2016 → now | Alpaca free | — | — |
| **SPY 1-min, May 2007–2015** | **None found** | Roughly half of B's sample | Kibot one-off $125 (SPY+QQQ, licence unverified) · FirstRate (perpetual licence, price unverified) · Massive Advanced $199/month (SIP from Sep 2003, delete within 30 days of cancelling) · IQFeed ≈ $180 first month (the paper's source, from May 2007) |
| Second vendor for overlap | Massive Basic, last 2 years | Only 2 years | Massive Developer $79/month (10 years + trades) |
| Quotes at 09:35 and half-hours | Possibly Alpaca free historical quotes (depth unverified) | Verification | Databento within $125 free credit (start date unverified); Massive Advanced |
| Free, legally open, complete 1-min history | None found | — | — |

Cost-free scope alternatives for B, in order of preference: (a) partial replication on 2016 → present, labelled as such, compared against the paper's own monthly table for 2016–2024 (SPY PDF p.31, p.42), which is a usable year-by-year target; (b) check for university WRDS/TAQ access; (c) defer B until A is finished and decide then whether it merits spending.

Things **not** to assume: that Yahoo, Stooq, Kaggle or GitHub mirrors supply this history (Yahoo: last 30 days of one-minute data only); that a paid one-month subscription lets you keep the files (Massive and Alpaca terms say delete).

---

## 6. Reddit and practitioner research

**What could be verified today: nothing first-hand.** Reddit's Help article, Data API Terms, Public Content Policy and User Agreement all refused automated access. One research agent then tried an archive copy; that was also refused and it stopped. Everything below is secondary.

- [SECONDARY, TechCrunch 9 May 2024] Reddit's Public Content Policy requires a contract for commercial use of public data and says good-faith non-commercial researchers keep access.
- [SECONDARY, developer guides, late 2026] API access has required an approved request stating a use case since November 2025 ("Responsible Builder Policy"); free tier about 100 requests/minute; Data API Terms bar training models on user content without permission.
- [SECONDARY, single commercial source, unverified] new public API requests stopped 31 Oct 2026 and public access closes in 2027.
- [SECONDARY] Reddit for Researchers is framed for academic researchers with a review board; an unaffiliated individual should assume they do not qualify.
- [SECONDARY, legal press] Reddit v. Anthropic (filed June 2025, remanded to state court 30 Mar 2026) and Reddit v. Perplexity/SerpApi (S.D.N.Y., ruling reported 31 Jul 2026 letting most claims proceed) both concern automated collection for AI use, the second via search-engine results.

**Position [REC].** No scraper, no API client, no third-party Reddit data service, no search-engine workaround. You read threads yourself and paste a link plus a short excerpt and date into `research/practitioner_notes/`. The assistant analyses what you paste. Before any programmatic route is reconsidered, you read the four primary pages yourself (URLs in `SOURCE_REGISTER.csv`).

**Alternatives.**
| Community | Automated reading | Basis |
|-----------|-------------------|-------|
| arXiv q-fin | Yes, via API (1 request per 3 seconds; metadata CC0) | Official API terms |
| Hacker News | Yes, via the official API | Official API repo; YC terms forbid scraping other than by provided means |
| QuantConnect forum | No (terms §3.3 forbid robots); manual only | Official terms v1.5, 8 Oct 2026 |
| Quantitative Finance Stack Exchange | Manual reading and attributed quoting (CC BY-SA); automated access restricted, legal pages not verified | Secondary |
| Elite Trader, Wilmott | Manual only; no stated permission | Site pages |

Practitioner material is for hypotheses and failure modes only. In today's search no Reddit thread on either strategy surfaced, so there is nothing from Reddit in the evidence ledger.

---

## 7. Time splits and holdout

| | A1 / A2 | B0 / B1 / B2 |
|---|---|---|
| Paper sample | 1 Jan 2016 – 17 Feb 2023 | May 2007 – Apr 2024 |
| Later author analysis | Polygon notebook to Feb 2025; Alpaca notebook to 20 Apr 2026; Substack update to 24 Nov 2026 | FAQ tables to Dec 2024; monthly returns to Aug 2025 |
| Public third-party analysis | Video 1 to Oct 2026; MQL5 blog to Jun 2026; GitHub repos to Sep 2026 | GitHub repos to Mar and Sep 2026; QuantConnect thread; Video 2 (futures) to Oct 2026 |
| Replication window | 2016-01-01 → 2023-02-17 | 2007-05 → 2024-04 if data is bought; else 2016-01 → 2024-04 (partial) |
| Validation window (pre-registered tests only) | 2023-02-18 → 2025-12-31 | 2024-05-01 → 2025-12-31 |
| Sealed window | 2026-01-01 → spec-freeze date | same |
| Forward | after freeze | after freeze |

Plain statements:
- **Nothing before today is uncontaminated.** Aggregate results through late 2026 are public and are the reason these strategies were selected.
- The sealed window is still worth having. It tests whether *our* engine and cost model, frozen without seeing 2026, produce what they should. It guards against our own tuning. It does not supply independent evidence of an edge, and at about a year it has little power.
- Strong out-of-sample claims will not be made from any window in this table.
- The clean route is forward: freeze, then accumulate. That is a later phase needing separate approval, and at one trade a day it takes years to be decisive for A.

---

## 8. Architecture and validation in brief

See `ARCHITECTURE_PROPOSAL.md` and `VALIDATION_PROTOCOL.md`.

- **What gives context separation:** subagents (fresh context per role). **What gives convenience:** CLAUDE.md, skills, hooks, worktrees, permission prompts. **What can actually enforce access:** a separate OS user or a container/VM that does not mount the files, and not giving the agent the vendor key. Permission deny rules and the Bash sandbox help but the official docs state neither is a security boundary.
- **Engine:** a small custom event loop with fill rules written in the spec; a blind second implementation as the cross-check.
- **Validation highlights:** synthetic fixtures for every fill edge case; future-perturbation and truncation tests; a pre-registered slippage/latency grid with a participation cap; vendor-by-vendor runs reported as ranges; daily-return bootstrap; power statement and a three-way verdict (supported / inconclusive / contradicted); trial log counting every run.

---

## 9. Decisions needed from you

Full options and impacts in `OPEN_DECISIONS.md`.

1. **Scope of Strategy B.** Free partial replication from 2016, or buy 2007–2015 data (which vendor, given licence terms)?
2. **Alpaca as primary source**, accepting personal-use, delete-on-termination and the AI-tool clause, with the "scripts read data, agent reads reports" rule?
3. **A2 leverage cap.** Confirm with your broker what intraday buying power applies to TQQQ; evaluate at that cap?
4. **Minimum economically meaningful effect** per candidate, after costs (this sets the power statement and the verdict).
5. **Central and pessimistic cost assumptions** (per-share slippage, commission tier, account size, participation cap).
6. **B1 entry rule:** follow the authors' code (VWAP gates entry) or the paper's text?
7. **Holdout mechanics:** separate macOS user account for the evaluator and key storage, and the sealed window's start date.
8. **Reddit:** confirm manual-only.
9. **Out-of-scope hypotheses:** defer the ATR-stop variant and the Nasdaq-futures variant until the baselines are done?
10. **Quote data:** permit a small feasibility check of free historical quotes for 09:35 spreads, or leave execution modelling on a fixed-cents grid?

---

## 10. Key external sources

All 55 sources, with dates, type and how each was checked, are in `SOURCE_REGISTER.csv`. The ones the conclusions above lean on:

| Claim | Source | Date | Type |
|-------|--------|------|------|
| ORB 2026 notebook: not original code, TQQQ only, fill rules | [Concretum, ORB backtest with Alpaca](https://concretumgroup.com/orb-strategy-backtest-in-python-using-alpaca-10-years-of-free-data/) | 23 Apr 2026 | Author (official) |
| Vendor spread $226k–$726k; stale IBKR bars | [Concretum, Backtesting Data Quality](https://concretumgroup.com/backtesting-data-quality-can-your-data-provider-be-trusted/) | 12 Apr 2026 | Author (official) |
| ORB last 12 months −11%/−19%; commission now $0.0035 | [Concretum Substack, ORB on TQQQ: The Last 2 Years](https://concretumgroup.substack.com/p/opening-range-breakout-on-tqqq-the) | 29 Nov 2026 | Author (official) |
| ORB gross edge matches, net ≈ 0 | [MQL5 blog, Krueger](https://www.mql5.com/en/blogs/post/776235) | 25 Sep 2026 | Independent, secondary |
| SPY code behaviour | [Concretum, Python backtest of Beat the Market](https://concretumgroup.com/python-backtesting-beat-the-market-an-effective-intraday-momentum-strategy-for-the-sp500-etf-spy/) | ~May 2024 | Author (official) |
| SPY out-of-sample Sharpe 0.39 | [GitHub, PazSheimy](https://github.com/PazSheimy/spy-intraday-momentum-oos) | undated | Independent, secondary |
| SPY Sharpe 1.07 → 0.75 | [GitHub, nikolaosntinas18](https://github.com/nikolaosntinas18/spy-intraday-momentum) | undated | Independent, secondary |
| Alpaca free plan: SIP history since 2016 | [Alpaca docs](https://docs.alpaca.markets/docs/about-market-data-api), [FAQ](https://docs.alpaca.markets/docs/market-data-faq) | ~Nov 2026 | Official |
| Alpaca AI-tool clause; delete on termination | [Alpaca Master Market Data agreement](https://files.alpaca.markets/disclosures/library/Alpaca+-+Market+Data+-+Master+Services+Agreement.pdf) | 19 Oct 2026 | Official |
| Massive tiers, depth, delete within 30 days | [Massive pricing](https://massive.com/stocks), [terms](https://massive.com/legal/market-data-terms-of-service) | 3 Nov 2026 (terms) | Official |
| IQFeed minute history from May 2007 | [IQFeed services](https://www.iqfeed.net/index.cfm?displayaction=data&section=services) | fees as of 1 Dec 2025 | Official |
| Databento consolidated SIP dataset | [Databento EQUS.SIP](https://databento.com/docs/datasets/equs-sip) | undated | Official |
| Kibot SPY+QQQ $125 | [Kibot](https://www.kibot.com/buy.aspx) | undated | Official |
| Claude Code: what is and is not a boundary | [permissions](https://code.claude.com/docs/en/permissions.md), [sandboxing](https://code.claude.com/docs/en/sandboxing.md), [sandbox environments](https://code.claude.com/docs/en/sandbox-environments.md), [sub-agents](https://code.claude.com/docs/en/sub-agents.md), [hooks](https://code.claude.com/docs/en/hooks.md), [memory](https://code.claude.com/docs/en/memory.md) | read 26 Dec 2026 | Official |
| Leveraged-ETF margin | [FINRA Regulatory Notice 09-53](https://www.finra.org/rules-guidance/notices/09-53) | 2009 | Official; not re-fetched today |
| Reddit policy (primary pages not readable) | [Help article](https://support.reddithelp.com/hc/en-us/articles/14945211791892-Developer-Platform-Accessing-Reddit-Data), [Data API Terms](https://redditinc.com/policies/data-api-terms) | not read | Official; **not verified** |
| Reddit policy (secondary) | [TechCrunch](https://techcrunch.com/2024/05/09/reddit-locks-down-its-public-data-in-new-content-policy-says-use-now-requires-a-contract/), [Loeb & Loeb on Reddit v. Anthropic](https://www.loeb.com/en/insights/publications/2026/04/reddit-inc-v-anthropic-pbc) | 9 May 2024; Apr 2026 | Secondary |
| Statistics | [DSR](https://ssrn.com/abstract=2460551), [PBO](https://doi.org/10.21314/JCF.2016.322), [Harvey–Liu–Zhu](https://doi.org/10.1093/rfs/hhv059), [McLean–Pontiff](https://doi.org/10.1111/jofi.12365) | 2014–2017 | Peer-reviewed |

---

## 11. Limits of this review

- Web facts were gathered by sub-agents through a summarising fetch tool on one day. Prices, plan limits and terms change; re-verify before acting. Items marked not verified are exactly that.
- The SPY authors' notebook was relayed, not read line by line. Re-read it directly before freezing B specs.
- FINRA margin treatment of leveraged ETFs is from my knowledge of Regulatory Notice 09-53, not re-fetched today.
- The session count behind "ORB traded every day" is my own arithmetic.
- I ran nothing. Every statement about performance is someone else's.
- I am not a licensed adviser and nothing here is a recommendation to trade either strategy.
