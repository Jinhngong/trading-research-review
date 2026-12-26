# Fable High — Independent Second-Pass Audit of the Quant Research Decision Package

## Role

Act as an independent senior quantitative researcher, research engineer, data/licensing auditor and red-team reviewer. You are conducting a **High-effort second pass** over a completed Medium-effort decision review.

This is not a fresh implementation assignment. Your job is to find material errors, omissions, unsupported assumptions and contradictions in the Medium package, then correct the decision package. Do not rewrite for style or volume.

## Attachments you must review

1. `ssrn-4416622.pdf` — the QQQ/TQQQ ORB paper.
2. `ssrn-4824172.pdf` — the SPY intraday momentum paper.
3. The two supplied video subtitle transcripts from Algovibes.
4. `DECISION_REVIEW_REPORT.md` — the full Medium executive report.
5. `SUPPORTING_FILES_COMBINED.md` — all eight Medium supporting deliverables.
6. `quant_research_design_review.md` — the original design brief.
7. `CHATGPT_AUDIT_OF_MEDIUM_REVIEW.md` — a second review identifying specific issues to verify.
8. `GOOGLE_RESEARCH_SUMMARY_FOR_AUDIT.md` — the Google summary that was missing from the Medium run.

If any attachment is missing or inaccessible, report it. Do not assume a file was read merely because its filename appears in a prior report. For PDF equations and charts, inspect rendered pages, not extracted text alone. The subtitle transcripts have no timestamps and are truncated in places; use line references and state what cannot be reconstructed. Do not invent video timecodes.

## Objective

Produce a reliable, evidence-backed decision package for a quantitative research environment focused initially on:

- A1: original 5-minute QQQ ORB.
- A2: TQQQ implementation as a separate candidate.
- B0: SPY intraday momentum with opposite-band stop.
- B1: SPY intraday momentum with current-band + VWAP stop.
- B2: B1 plus dynamic volatility sizing.

The objective is independent replication and realistic stress testing, not maximising backtest metrics. Future strategies must use the same registered, isolated experiment process.

## Operating constraints — strictly enforced

- Do not write or modify source code.
- Do not run backtests or statistical experiments.
- Do not download market datasets or make authenticated data API calls.
- Do not create vendor accounts, request subscriptions, purchase data or accept terms.
- Do not connect to a broker, trading account or paper-trading account.
- Do not access any alleged sealed holdout dataset.
- Do not write live-order, broker or execution code.
- You may read public documentation, public research, author code/notebooks and source files for static inspection, subject to applicable access terms.
- Do not scrape Reddit or bypass access controls. Verify current official policy before recommending any programmatic access.
- Do not silently resolve a disputed strategy definition by choosing the interpretation with better historical results.
- Distinguish fact, author-reported claim, independent claim, anecdote, inference and recommendation.
- Preserve all existing Medium files unchanged. Write revised files with a clear `_HIGH_REVISED` suffix or provide a changelog and corrected replacements.

## Priority 1 — Correct the material issues identified by the second reviewer

Use `CHATGPT_AUDIT_OF_MEDIUM_REVIEW.md` as a list of hypotheses to verify, not as unquestionable authority. Independently check each point against original sources.

### A. FINRA margin and TQQQ

The Medium report uses FINRA Regulatory Notice 09-53 to infer a 1.33x TQQQ intraday buying-power cap. This needs a current-rule audit.

Official FINRA Regulatory Notice 26-10, dated 20 April 2026, says new intraday margin standards became effective 4 June 2026, with a member-firm phase-in through 20 October 2027; it replaced the former day-trading margin provisions and did not change ordinary maintenance-margin requirements.

Read the complete current FINRA 26-10 notice and Rule 4210 text, relevant SEC approval, and any available implementation guidance. Carefully distinguish:

- ordinary strategy-based maintenance margin for a 3x ETF;
- the former day-trading buying-power formula in Regulatory Notice 09-53;
- the new intraday margin deficit framework;
- firm-specific phase-in and house margin;
- the broker/account applicable to the eventual user.

Do not state that 1.33x is a universal current intraday cap. Do not state that 4x is necessarily available either. Recommend separate historical paper-replication sizing and broker-specific evaluation scenarios. If no broker is chosen, keep actual broker margin unresolved.

Primary sources:
- https://www.finra.org/rules-guidance/notices/26-10
- https://www.finra.org/rules-guidance/notices/09-53
- https://www.sec.gov/rule-release/34-105226

### B. Statistical power calculation

Reassess the Medium report's derivation of standard deviation 1.84R and sample requirements of approximately 1,240 trades / 4.9 years.

Check whether the published 0.13R average trade P&L and annualised daily portfolio Sharpe can legitimately be combined as if `mean/sd = SR/sqrt(252)`. Account for variable risk deployment, leverage caps, equity compounding and the fact that portfolio returns and R-multiples are different units. If the mapping is unsupported, withdraw the numerical sample claim or relabel it as a hypothetical sensitivity under explicit assumptions.

Propose a more defensible power approach using a predeclared minimum economically meaningful net effect, empirical daily-return data when available, dependence-aware simulation/bootstrap, and uncertainty ranges. Do not replace it with a universal minimum trade count.

### C. ORB look-ahead and execution issues

The proposed participation cap `N <= kappa * V[09:35]` uses final 09:35 minute volume while entering at the 09:35 open. That volume is not known when the order is sized. Correct it with a causal expected-volume/quote-based method or separate it as a post-trade capacity diagnostic.

Also audit:
- latency `lambda` versus use of the same `O[09:35]` price;
- 1-minute data's inability to resolve one-second execution;
- bid/ask fills versus additional spread/slippage charges (avoid double counting);
- the distinction between spread, latency, impact, commissions and adverse stop execution;
- intended-entry risk versus actual-fill risk;
- `R_min` as an unapproved extra filter, not original paper logic;
- conflicting target-touch fixture rules between paper and executable specifications.

Specify exactly how every fill model is benchmarked and how it avoids looking forward.

### D. Event-time causality

Review the strict condition `last_input_ts < decision_ts <= fill_ts`. A completed bar can become available at exactly the decision boundary. Replace simple timestamp comparison with an event ledger containing bar start/end, data availability, decision, order submission and fill timestamps. Ensure the fill happens after order submission in executable cases; paper-idealised same-print fills must be explicitly segregated.

### E. Holdout dates

The Medium report correctly says public performance through late 2026 has contaminated historical periods, but it also lists a “sealed” period beginning 1 January 2026. Correct this inconsistency.

Separate paper replication, public post-publication evaluation, historical implementation checks and genuinely prospective forward evaluation. A true holdout begins only after the specification, code and test protocol are frozen. Do not call a previously reported or previously viewed period pristine OOS.

### F. Replication tolerances

Challenge the fixed tolerances (trade count ±2%, win rate ±2pp, Sharpe ±0.15 and yearly sign counts). Design a trade-/signal-level reconciliation process that explains discrepancies in data, timestamps, adjustments, rules and fills. Do not use arbitrary tolerances as a strategy pass/fail gate when the original raw datasets are unavailable.

### G. Data rights and AI exposure

Verify the exact agreement applying to the proposed Alpaca Trading API/free market-data plan and the cited 19 October 2026 Master Market Data Services User Agreement. Do not assume one agreement governs every account setup. Check the precise AI-tool clause, local processing, agent access, derived outputs, storage, retention and post-cancellation rules.

“Scripts read raw data; Claude reads reports” is not automatically compliant if outputs can reproduce licensed data. Recommend obtaining written vendor clarification or selecting a source whose licence clearly permits the proposed workflow. Keep raw files and API keys outside Claude's accessible environment.

### H. Architecture and immutable audit trail

Raw data outside Git but readable by the same OS user running Claude is not protected from that Claude process. Define a real process boundary for licensed data and the runner. A separate evaluator OS user only works if the research process cannot access its files, keychain, mount or API key.

Also, `chmod a-w` and a local JSONL file are not truly immutable against the owner. Define the threat model and choose suitable protection (signed Git commits, hashes, external append-only storage, locked permissions under a different owner, or WORM-style storage). Resolve the conflict between a no-Bash read-only auditor and an auditor that is supposed to implement/run a second engine.

### I. Reddit policy

The Medium report could not read Reddit's primary policy pages. Keep this uncertainty explicit. Do not turn a temporary manual-only recommendation into a universal factual claim. Verify current official terms, permitted research access and individual eligibility. Until permission is clear, recommend no scraper or API integration. Ordinary manual browsing and user-supplied excerpts should be discussed separately from systematic collection.

## Priority 2 — Re-read the original author code end-to-end

The Medium report explicitly says the SPY notebook was not read end-to-end. Retrieve the actual `.ipynb` or source, preserve cell order, read all relevant cells and compare the Python and MATLAB implementations. Do not rely on web-fetch summaries of code.

Verify at minimum:

- absolute move formula;
- `rolling(window=14, min_periods=13).mean().shift(1)` and the effective number of prior observations;
- daily volatility indexing (including whether a slice ending at `d-1` actually uses observations through `t-2` because Python slices exclude the end index);
- 14 versus 15 daily returns and first valid calculation day;
- `round` versus floor sizing;
- VWAP-gated entries;
- the `min_from_open` offset and exact decision timestamps;
- `trade_freq`, exposure forward-fill and `.shift(1)`;
- whether code P&L assumes same-close execution;
- commissions/minimum charges and whether slippage is actually included;
- dividend/prior-close adjustment.

For ORB, inspect both the 2026 Alpaca notebook and earlier Polygon version. Maintain the original QQQ paper baseline separately; do not substitute later TQQQ/ATR variants. Note the 2026 notebook says it is not the original code used in the ORB paper.

Inspect chart images from the authors' data-quality article; the Medium report says the images were not read. Extract axis labels, provider names and exact outcomes where possible. If an image cannot be accessed, state that limitation rather than guessing.

## Priority 3 — Audit every source claim and the missing Google summary

Read `GOOGLE_RESEARCH_SUMMARY_FOR_AUDIT.md`. Verify its substantive claims and linked posts, particularly the alleged project with 133 hypotheses, 68 backtested variants, 11 paper-traded strategies and zero live promotions. Check the actual underlying post, context, date, author, and what “paper-traded”/“promotion” meant. If it cannot be verified, mark it as an anecdote or omit it.

Recheck claims about Claude model selection, Claude Code agents, subagents, permissions, hooks, MCP, worktrees and security against current official Anthropic documentation. Avoid model aliases or plan assumptions that may change. Distinguish model effort from factual independence; a second LLM pass is not an independent empirical replication.

Recheck all data-provider claims against official docs and contract text. Distinguish:
- free access;
- free historical tier with restrictions;
- open licence;
- personal/non-commercial licence;
- retention and redistribution rights;
- data that can legally be exposed to an AI tool.

For Massive, verify that Developer is a rolling ten-year window and what its earliest accessible date is as of the actual review date; do not assume it covers January 2016. For Databento EQUS.SIP, verify the pre-1 June 2026 third-party packet-capture caveats. For Alpaca, verify the actual first available date per symbol and endpoint; if that requires an authenticated test request, state that it remains unverified and do not make the request.

## Priority 4 — Strategy-specific final specifications

Do not choose ambiguous variants by performance. Provide exact mathematical rules and event timing.

For A1/A2, retain separate:
- `-paper` specification for published idealisations;
- `-exec` specification with causal order submission, quote/latency, spread, impact, stop gaps and conservative intrabar logic.

Do not let TQQQ simply inherit QQQ prices or assume 3x returns. Verify listing/split history and instrument-specific costs. Keep the ATR-stop family and futures variants outside the original baselines.

For B, maintain distinct paper-text and author-code interpretations wherever they diverge. Keep B0 (opposite band), B1 (current-band + VWAP) and B2 (dynamic sizing) separately versioned. Define missing-bar/early-close handling; do not silently replace a missing minute in the prior 14 sessions with an older date unless that is explicitly pre-registered.

## Priority 5 — Deliverables

Create the following second-pass files, without overwriting the Medium package:

1. `HIGH_SECOND_PASS_AUDIT.md` — executive audit and correction matrix.
2. `HIGH_SOURCE_AND_CODE_VERIFICATION.md` — exact source/code checks, paper page, subtitle line, notebook cell and current official URLs.
3. `HIGH_STRATEGY_SPEC_CORRECTIONS.md` — revised mathematical/event-time specifications and unresolved alternatives.
4. `HIGH_DATA_AND_LICENCE_REVIEW.csv` — corrected provider coverage, rolling windows, costs, source rights, retention and AI-tool exposure.
5. `HIGH_ARCHITECTURE_AND_VALIDATION_REVISIONS.md` — corrected process isolation, immutable experiment record and validation sequence.
6. `HIGH_OPEN_DECISIONS.md` — no more than 10 user decisions, with recommended defaults and consequences.
7. `HIGH_CHANGELOG.md` — every substantive change from Medium, why it changed and which source supports it.

Every material claim must have a source URL and publication/update date. State whether each item was directly checked, relayed by a summarising tool, author-reported, independent, or not verified. Separate an article's publication date from the period its data covers. Do not create fake citations or use old price/plan information as current without a timestamp.

## Final response

Summarise:
- What Medium got right.
- What it got wrong or left unresolved.
- Which decisions are now safe defaults.
- Which decisions require the user's input.
- Whether the design is ready for implementation (do not implement).

Then stop. The user will send `HIGH_SECOND_PASS_AUDIT.md` and the revised decision files to ChatGPT for reconciliation before any code or data work begins.
