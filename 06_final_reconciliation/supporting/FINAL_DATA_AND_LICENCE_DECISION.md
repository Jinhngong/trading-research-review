# FINAL_DATA_AND_LICENCE_DECISION.md

**Final reconciliation — data sources and licences.** Prepared 26 December 2026.

Public pages only were read. No account was opened, no key was created, no API call was made, no data or sample file was downloaded, no terms were accepted, no vendor was contacted and nothing was bought. This is a research summary of published terms, not legal advice. Where a contract controls and I have only a help or marketing page, the item is marked as needing a written answer.

Evidence labels: **DIRECT** (I read the passage), **AGENT** (a research helper read the page and saved its text; I spot-checked the key passages), **NOT FOUND**, **NOT VERIFIED**. Source kinds: **Contract**, **Docs**, **Price page**, **Help/marketing**.

**Revision 2, 27 December 2026.** Corrected by `FINAL_CORRECTION_ADDENDUM_R2.md`; tags `[D1]` to `[D4]`. Revision 1 is kept in `revision_1_2026-12-27/`. Two changes only: one row added in §2 and one question extended in §6. No finding about any vendor changed.

**Revision 3, 27 December 2026.** Corrected by `FINAL_CORRECTION_ADDENDUM_R3.md`; tags `[J1]` to `[J4]`. Revision 2 is kept in `revision_2_2026-12-27/`. Two rows in §2 reworded. No finding about any vendor changed.

**Revision 4, 27 December 2026.** Corrected by `FINAL_CORRECTION_ADDENDUM_R4.md`; tags `[K1]` to `[K4]`. Revision 3 is kept in `revision_3_2026-12-27/`. Three rows in §2 reworded. No finding about any vendor changed.

**Revision 5, 27 December 2026.** Corrected by `FINAL_CORRECTION_ADDENDUM_R5.md`; tags `[P1]` and `[P2]`. Revision 4 is kept in `revision_4_2026-12-27/`.

**Revision 6, 27 December 2026.** Corrected by `FINAL_CORRECTION_ADDENDUM_R6.md`; tags `[Q1]` to `[Q5]`. Revision 5 is kept in `revision_5_2026-12-27/`. One row added to §2 and two reworded. No finding about any vendor changed.

**Revision 7, 27 December 2026.** Corrected by `FINAL_CORRECTION_ADDENDUM_R7.md`; tags `[U1]` to `[U4]`. Revision 6 is kept in `revision_6_2026-12-27/`. One bullet under the §2 table and one row of it reworded. No finding about any vendor changed.

**Revision 10.1.3, 31 December 2026.** Changed by `FINAL_CORRECTION_ADDENDUM_R10_1_3.md`, after the audit of specification version 0.6.2 (`08_independent_audit_v0.6.2/`) and your words "Make the corrections"; tag `[AD1]`. No trading rule and no decision status changed, and nothing is approved. Revision 10.1.1 is kept in `revision_10_1_1_2026-12-30/`. Revision 10.1.2 changed the prototype folder only.

---

## 1. Decision summary

1. **No source is cleared for use.** Every route has at least one open point that only the vendor can settle.
2. **Cost-free path:** Alpaca's free plan from 2016, **conditional on a written answer** to four points (§3). It would cover Strategy A's full published sample and Strategy B from 2016 as a partial replication.
3. **Optional paid path, kept separate:** the SPY history for 2007–2015. **No purchase is recommended now.** Provenance and bar-construction rules are undocumented for both archive vendors (§4).
4. The High package's recommendation to buy an archive "if you are willing" is withdrawn.
5. Until a vendor says otherwise in writing, only aggregate outputs (tier O1) leave the run zone.

All of the above are recommendations pending your decisions H-01 to H-04 and H-10.

---

## 2. What the project needs from a source

| Need | For | Minimum |
|---|---|---|
| One-minute bars, regular session, unadjusted, consolidated across exchanges | A and B | QQQ and TQQQ from 1 Jan 2016. SPY for the full B sample: from Monday 9 April 2007, which is 16 sessions before 1 May 2007. SPY for the partial sample: 16 sessions before its first evaluated session. The calculation is below the table `[Q4]` |
| A documented bar convention | Causality | Stamp at bar start or end; which trades form the open, high, low and close; what happens in a minute with no trade |
| Corporate actions | TQQQ splits; SPY dividends for the code specs | Dates and ratios from the fund sponsor or a documented table |
| Exchange calendar with early closes | Session bounds, and which bar is the last regular bar of a session. That bar gives Strategy B's previous close (SPEC §4.8) `[P1]`. The calendar also decides which days take a slot in Strategy B's two windows (SPEC §4.5, SPEC §4.9) `[Q1]` | An official exchange source for every year of the sample. Not yet identified or read |
| Trading-halt records | Classing a missing bar at a fill reference, while a position is open, among the opening bars, at the previous close, or in a Strategy B window (SPEC §2.5, SPEC §2.6, SPEC §2.7, SPEC §4.5, SPEC §4.8, SPEC §4.9) `[K3]` `[P1]` `[P2]` `[Q1]` | An official source giving start and resumption times. For the four market-wide halts of March 2020 one is read: SEC release 34-92428 (SPEC §6 item 25) `[AD1]`. For every other halt: not yet identified or read `[D3]` |
| A second, independently sourced vendor on an overlap | Reconciliation; and the only way to price a `G-data` gap, at a fill reference, while a position is open, among the opening bars, or at the previous close (VAL §8.5) `[J3]` `[K3]` `[P2]`. It must be unadjusted to recover a previous close (SPEC §4.8) `[P1]` | At least the most recent two years. A gap on a date outside the overlap cannot be recovered. **The free source of §3.2 covers no session of the first window W1 `[AD1]`:** it reaches back to about December 2024, and W1 ends on 17 February 2023 for Strategy A and in April 2024 for Strategy B. It cannot recover any gap in either. That includes a gap in a Strategy B window, which then leaves 14 or 15 sessions unpriced (SPEC §4.5, SPEC §4.9) `[Q1]` and, through account equity, every later session of that run that would open a position (SPEC §0.3) `[U3]` |
| Quotes or trades around decision times | The quote-based fill model (`EQ`, `CM-quote`): a simulated execution estimate, better than a bar proxy and not an observed fill (SPEC §5.3). Every bar-based entry price is a proxy (SPEC §2.1) `[J1]` `[K2]` | Optional (H-04) |
| Rights, in writing | Everything | Storage, a second account or machine, AI-assisted processing of each output tier, retention after cancellation |

**Strategy B warm-up `[Q4]`.** Revision 5 gave this need as 14 sessions. That covers the band window of the paper files and nothing else. The full requirement is 16 sessions, counted below (SPEC §4.9).

| Input | Returns | Closes or sessions | Earliest session for `t0` = Tuesday 1 May 2007 | Beyond the band window |
|---|---|---|---|---|
| Band window, paper and `-exec` files | — | 14 sessions | Wednesday 11 April 2007 | — |
| `σd`, `B2-paper` and `B2-exec`: 14 returns ending at `t0 − 1` | 14 | 15 closes | Tuesday 10 April 2007 | 1 session |
| `σd`, `B2-code-matlab`: 15 returns ending at `t0 − 1` | 15 | 16 closes | Monday 9 April 2007 | 2 sessions |
| `σd`, `B2-code-py`: 14 returns ending at `t0 − 2` | 14 | 15 closes, the earliest at `t0 − 16` | Monday 9 April 2007 | 2 sessions |
| Band window, code files with 14 observations | — | 15 earlier days in the file | Tuesday 10 April 2007 | 1 session |

- The count. The 14 sessions before 1 May 2007 are 30, 27, 26, 25, 24, 23, 20, 19, 18, 17, 16, 13, 12 and 11 April. The 15th is 10 April and the 16th is 9 April. Friday 6 April 2007 was Good Friday and the exchanges were closed, so the 17th is Thursday 5 April.
- Source for the closures: NASD Notice to Members 06-73, "2007 Trade Date — Settlement Date Schedule", published 29 December 2006, <https://www.finra.org/rules-guidance/notices/06-73>. Regulator notice; AGENT, read 27 December 2026. It lists Good Friday, 6 April 2007, and no other closure before Memorial Day, 28 May 2007. The weekdays were counted by me.
- NOT VERIFIED: early closes. The notice does not cover them. None is expected in April 2007. The exchange's own calendar has not been read.
- NOT VERIFIED: the first session the paper trades. It gives the data period as May 2007 to April 2024 (p.6) and a return for May 2007 (p.31). It does not say whether 1 May is the first session traded or the first session of data. The dates above take the stricter reading, in which every file is fully formed on 1 May.
- The minimum for a full-sample replication is therefore SPY from Monday 9 April 2007. That date is conditional on three things `[U4]`. (1) The first evaluated session is 1 May 2007, which the paper does not state to the day. (2) The session calendar used above is right: 6 April 2007 is the only closure between 5 April and 1 May, read from a settlement-date notice and not from the exchange's own record. (3) None of those 16 sessions has a verified absence or an unrecovered gap at a bar the windows read. If (3) fails: under `W-substitute` each verified absence at a minute moves the band window's start for that minute one session earlier (SPEC §4.5). The band needs 14 of the 16 sessions, so the date itself moves only at the third. In a paper or `-exec` file a close absent on verified evidence does not move the start: it leaves the `B2` volatility undefined by rule for the 15 sessions after it (SPEC §4.9) `[U1]`. A code file counts the days present in its file, so a session with no bars at all moves the start for the two `B2` code files one session earlier, to 5 April 2007 (SPEC §4.10). Beyond that, an earlier start is margin, not a requirement.
- The partial sample needs the same 16 sessions before its first evaluated session. If bars are held from the first session of 2016 only, the first session on which every file is fully formed is the 17th session held.
- The warm-up sessions are in scope for the gap classes and for recovery (VAL §8.5).

A single-exchange feed is not adequate: Alpaca's documentation describes its IEX feed as about 2.5% of market volume (Docs, DIRECT). Opening-range highs, lows and direction built from it would not be the strategy the papers describe.

---

## 3. The cost-free path

### 3.1 Alpaca free plan (Basic)

What is published:

| Point | Finding | Kind | Status |
|---|---|---|---|
| History | Plan table: historical data "since 2016" for the free and paid plans. No exact first date is given anywhere | Docs | DIRECT |
| Consolidated history on the free plan | The FAQ says a historical query ending at least 15 minutes ago can use the consolidated feed without a subscription. The historical-data page says the single-exchange feed is the only one usable without a subscription. The paper-trading page says a paper-only account holder is entitled only to the single-exchange feed. **These three pages do not agree** | Docs | DIRECT |
| Bar convention | Minute bars built from trades, stamped at the left edge; odd-lot trades update volume only; no bar when there is no qualifying trade | Docs | AGENT |
| Which agreement governs | The market-data agreement (last updated 19 Oct 2026) defines a market-data account separate from a brokerage account. If a brokerage account exists, data received through it stays under the brokerage agreements. No text says which applies to a paper-only login | Contract §1, §2(a), §2(b) | DIRECT (High pass); re-read AGENT |
| AI tools | Use by any AI tool is "non-display use". Market data may not be exposed through an MCP-type interface, or to an AI tool that may retain or train on it, unless product terms or an order form allow. "Market data" is defined to include derived data | Contract §1, §9(i) | DIRECT |
| Declared use | Use is limited to what the customer declares; individuals: personal, non-commercial, no redistribution | Contract §6(b), §9(c) | DIRECT / AGENT |
| Outputs | Outputs that do not contain market data may be used freely | Contract §6(c) | AGENT |
| Deletion | On termination, delete all market data including historical copies within five business days | Contract §20(d) | DIRECT |
| Product terms, use declaration form, fee schedule | Referred to in the agreement; not found as public documents | — | NOT FOUND |
| Authors' use | The authors' April 2026 notebook requests one-minute bars with the consolidated feed and describes the data as free | Author | DIRECT. This shows the request is possible, not that any particular use is licensed |

What would make this path usable — all four in writing:
1. Which agreement governs your login.
2. That historical consolidated one-minute bars older than 15 minutes are permitted on that login.
3. Which outputs an AI assistant may read (none, aggregates, trade lists, prices).
4. What must be deleted and when, and whether a free account can "terminate".

If any answer is unfavourable, there is **no confirmed cost-free source** adequate for these strategies, and the choice becomes a paid source or not proceeding with real data.

### 3.2 A free second source for the overlap

| Source | Coverage | Terms | Status |
|---|---|---|---|
| Massive free plan | Bars for a rolling two years, counted back from the day of each request; no trades or quotes | Earlier pass: a tool acting on your behalf is permitted, model training is not, deletion within 30 days of termination. Not re-read in this pass | Help page DIRECT for the window; Contract AGENT (High pass) |

It can serve only as a recent-period cross-check, and only if its terms are re-read before use. Two years back from December 2026 is December 2024, after the end of the first window of both strategies. It cannot repair a missing bar there `[AD1]`.

### 3.3 What the cost-free path delivers, if confirmed

| Candidate | Coverage | Label |
|---|---|---|
| A1, A2 | Full published sample, 2016 to Feb 2023, and after | Replication possible |
| B0, B1, B2 | 2016 to Apr 2024: about half the published sample, without 2008 | **Partial replication**; Table 3 of the paper cannot be reconciled |

---

## 4. The optional paid path — SPY 2007 to 2015

Kept separate from §3. Nothing here is a recommendation to buy.

| | Kibot | FirstRate Data | Massive (Advanced) | IQFeed (DTN) | Institutional TAQ via WRDS |
|---|---|---|---|---|---|
| One-minute SPY from | 2 Jan 1998 | 3 Jan 2000 | 10 Sep 2003 (archive floor) | "May 2007" on one page; other pages say nine or eleven-plus years | Tick data: daily product from 10 Sep 2003; bars would be built by you |
| Upstream source | **Not stated** on any page read | "Directly from exchanges where possible", otherwise unnamed upstream vendors | Not re-checked | The papers' own source for B | The exchange operator's product |
| Bar rules published | Stamp at bar start; no-trade minutes omitted; standard tick file is round lots only; trade-condition rules not published | Stamp at bar start; no-trade minutes omitted; trade-condition rules not stated | Not re-checked | Not checked | You define them |
| Unadjusted series | Yes, alongside adjusted | Yes, alongside two adjusted versions | — | — | Raw |
| Sessions in file | Pre-market, regular, after-hours; an overnight session added in Dec 2026 | 04:00–20:00; a 23-hour day from 6 Dec 2026 | — | — | — |
| AI-assisted processing | **Permitted in the licence text**, including cloud assistants, as internal use | Stated in the FAQ; the licence itself speaks only of service providers acting for you | Earlier pass: tool on your behalf yes, training no | Subscriber agreement not public | Academic, non-commercial research only |
| Retention | **Permanent**, stated in the licence | Perpetual, stated in the licence | Delete within 30 days of termination (earlier pass) | Unknown; general DTN terms end all licences on termination | Per the institution's agreement |
| Licence date | None on the page | None; effective on download | 3 Nov 2026 (earlier pass) | DTN terms 14 Apr 2026; the only IQFeed-named contract found is dated 2011 | Terms of use 25 Aug 2026 |
| Published price | SPY and QQQ full one-minute history $125 before tax (example dated 25 Dec 2026). The High pass recorded $145 for SPY, QQQ and TQQQ together from the vendor's price calculator; that figure was not re-checked in this pass | $213.95 shown per ticker; the page says the figure is in local currency including tax, so the US pre-tax price is not shown | $199 a month; quotes included at this tier only | $50 start-up, $108.15 a month, exchange fees extra (prices as of 1 Dec 2025) | No individual subscription exists |
| Kind of evidence | Contract (licence), Docs, Help | Contract, Help | Help, Price page | Help/marketing, Price page, Contract (general) | Contract (terms of use), Docs |
| Status | DIRECT for licence, stamps, sessions, dates; rest AGENT | DIRECT for stamps, dates, FAQ source statement; rest AGENT | AGENT | DIRECT for depth and fees; rest AGENT | AGENT |

Reading of this table:
- The two archive vendors have the most suitable published licences and the least documented provenance. A result for 2007–2015 that rests on one of them alone must be labelled as single-source, provenance undocumented.
- A monthly subscription gives documented consolidated data and quotes and leaves nothing to keep.
- Institutional access has the best provenance, but the published terms restrict it to academic, non-commercial research. Whether personal trading research qualifies is for the institution to say.
- Not usable for history: Databento. Its consolidated dataset starts 30 Jun 2025 for every schema, and no US-equity dataset it lists starts before 1 May 2018 (Docs, AGENT). Massive's $79 tier: its ten-year window is rolling and today reaches back only to about late December 2016.

**Recommendation:** do not purchase until the vendor has answered the provenance and bar-construction questions in §6 in writing, and the answers have been reviewed. If the answers are adequate, an archive purchase plus a second source on the overlap is the lower-commitment route; that remains your decision (H-03).

---

## 5. Known, unknown, needs written permission

| Source | Known from published text | Unknown | Needs a written answer before use |
|---|---|---|---|
| Alpaca | AI and MCP restriction; derived data counted as market data; declared-use limit; five-day deletion; "since 2016" | Exact first date; which agreement governs a paper-only or data-only login; product terms; whether the free plan may use consolidated history | **Yes — all four points in §3.1** |
| Kibot | AI tools and permanent retention allowed by licence; two-computer limit; no price data may be passed on; aggregate results may be shared; bar stamp and sessions | Upstream source; trade-condition and odd-lot rules for bars; licence date | Yes — provenance and bar rules. Also whether a second user account on the same computer, and trade lists with prices shown to an assistant, fall within the licence |
| FirstRate | Perpetual licence; derivative works allowed; bar stamp; three adjustment versions | Named upstream vendors by period; bar rules; US pre-tax price; whether a third-party AI assistant is a "service provider" | Yes |
| Massive | Rolling windows; quotes only at the top non-professional tier; archive floor | Whether downloaded files may be kept after cancelling; whether the window applies to flat files | Yes, if used |
| IQFeed | Fees; rough depth | The subscriber agreement itself; true depth for these symbols | Yes, if used |
| Databento | Start dates; termination ends the right to use | — | Not needed; out of scope for history |
| WRDS/TAQ | Institution-only; academic non-commercial | Whether your institution subscribes to TAQ; whether this use qualifies; retention after affiliation ends | Yes, from the institution |

Opting out of model training in a Claude plan is not a vendor licence and does not change any row above.

---

## 6. Questions for you to send

I do not send these. Wording is ready to paste. Send only to vendors you are actually considering.

### 6.1 Alpaca

1. I have a login created by email with paper trading only and no funded brokerage account. Which agreement governs my use of market data: the Master Market Data Services User Agreement, the website Terms and Conditions, or the brokerage Customer Agreement?
2. Under that login and the free Basic plan, may I request historical one-minute bars from the consolidated (SIP) feed for SPY, QQQ and TQQQ when the request ends more than 15 minutes in the past? Your FAQ, historical-data page and paper-trading page appear to differ on this.
3. What is the earliest date for which one-minute consolidated bars exist for SPY, QQQ and TQQQ?
4. Are historical quotes or trades for those symbols available on the free plan?
5. I intend personal, non-commercial research: storing bars locally, computing indicators and simulated trades with my own scripts. Is that within the permitted use, and is a Use Declaration required? Where can I read the Product Terms and Conditions referred to in the agreement?
6. I use an AI coding assistant. The assistant would not receive the bars. May it read (a) summary statistics computed from the data, (b) daily simulated returns and an equity curve, (c) a list of simulated trades without prices, (d) a list of simulated trades with prices and timestamps? Which of these count as "Market Data" or "derived data" under section 1, and does section 9(i) apply to any of them?
7. May the data be stored under a second user account, or on a second computer, that I alone use?
8. For a free account, what counts as termination under section 20(d), and what must be deleted and when? May results that contain no prices be kept?

### 6.2 Kibot and FirstRate Data (send to either or both)

1. What is the upstream source of your one-minute history for SPY, QQQ and TQQQ, and did it change between 2007 and today? Is it the consolidated tape?
2. How are one-minute bars built: which trade conditions set the open, high, low, close and volume; are odd lots, late, out-of-sequence, corrected or cancelled trades included; are off-exchange prints included?
3. Are bars stamped with the start of the minute in US Eastern time, and is a minute with no trades simply absent?
4. How are early-close days and exchange halts represented? How can a minute with no trades be told apart from a gap in your own data?
5. Is an unadjusted series supplied, and where can I see the split and dividend table used for the adjusted one? (FirstRate only: your FAQ and dataset card differ on how volume is adjusted; which is correct?)
6. What is the effective date or version of the licence that would apply to a purchase today?
7. I use an AI coding assistant running on my computer that sends what it reads to a cloud service. Does the licence permit that assistant to read (a) aggregate results, (b) trade lists with prices, (c) rows of the bar data itself? (FirstRate only: is such an assistant a "service provider" under the licence?)
8. May I keep the data on a second user account on the same computer?
9. What is the exact pre-tax price for the full unadjusted and adjusted one-minute history of SPY, QQQ and TQQQ together?
10. Can you provide a sample covering SPY for one early-close day and one ordinary day in 2008?

### 6.3 Your institution, if you have one

1. Does our subscription include the NYSE Trade and Quote data?
2. Is personal, non-commercial research into published trading strategies a permitted use? May results be shared outside the institution?
3. May extracts be kept after my affiliation ends?

### 6.4 Massive or DTN, only if you decide to consider them

1. After I cancel, may I keep and continue to use files I downloaded while subscribed?
2. Does the plan's history window apply to flat-file downloads in the same way as to the API?
3. (DTN) Where can I read the IQFeed subscriber agreement, and what does it say about storing history after cancellation and about automated or AI-assisted processing? How far back does one-minute history go for SPY?

---

## 7. Output tier per source — provisional

| Source | Tier permitted today | Basis |
|---|---|---|
| Alpaca | O1 at most, and only after its written answer | Derived data is defined as market data; AI clause |
| Kibot | O1 on the published licence; O2 and O3 after its written answer to question 7 | Licence allows AI tools and sharing of aggregate results; says no price data may be passed on |
| FirstRate | O1; more after its written answer | AI wording is in the FAQ, not the contract |
| Any other | None until terms are read and confirmed | — |

These are planning assumptions, not approvals (H-10).

---

## 8. Source register

All pages read on 26 Dec 2026. "Undated" means no date on the page.

| Source | URL | Date | Kind | Status |
|---|---|---|---|---|
| Alpaca market-data agreement | <https://files.alpaca.markets/disclosures/library/Alpaca+-+Market+Data+-+Master+Services+Agreement.pdf> | Last updated 19 Oct 2026 | Contract | DIRECT (High pass); AGENT re-read |
| Alpaca Terms and Conditions | <https://files.alpaca.markets/disclosures/library/TermsAndConditions.pdf> | Undated | Contract | AGENT |
| Alpaca market-data docs (plans, FAQ, historical data, paper trading) | <https://docs.alpaca.markets/docs/about-market-data-api>, <https://docs.alpaca.markets/docs/market-data-faq>, <https://docs.alpaca.markets/docs/historical-stock-data>, <https://docs.alpaca.markets/docs/paper-trading> | Undated (pages show relative update times) | Docs | DIRECT for the quoted points |
| Kibot licence | <https://www.kibot.com/license.html> | Undated | Contract | DIRECT (termination and AI passages); AGENT in full |
| Kibot format, sessions, FAQ, roster, prices | <https://www.kibot.com/file-format/data-format-reference.html>, <https://www.kibot.com/quality/extended-hours-coverage.html>, <https://www.kibot.com/faq.html>, <https://www.kibot.com/buy.html> | Undated; price examples dated 25 Dec 2026 | Docs, Help, Price page | DIRECT for stamps, sessions, first dates, $125 example |
| FirstRate licence and FAQ | <https://firstratedata.com/about/license>, <https://firstratedata.com/about/FAQ> | Undated | Contract; Help | DIRECT for stamps, source statement, pricing note; AGENT otherwise |
| FirstRate product page | <https://firstratedata.com/i/etf/SPY> | Undated | Help/marketing | DIRECT |
| Massive history and pricing | <https://massive.com/knowledge-base/article/how-much-historical-stock-data-does-massive-have>, <https://massive.com/pricing?product=stocks> | Undated | Help; Price page | DIRECT for the rolling-window passage; AGENT otherwise |
| Massive terms | <https://massive.com/legal/market-data-terms-of-service> | 3 Nov 2026 | Contract | AGENT (High pass); not re-read |
| IQFeed services and fees | <https://www.iqfeed.net/index.cfm?displayaction=data&section=services>, <https://www.iqfeed.net/index.cfm?displayaction=data&section=fees> | Undated; prices as of 1 Dec 2025 | Help/marketing; Price page | DIRECT |
| DTN terms of service | <https://www.dtn.com/subscription-agreement-standard-terms-conditions/> | Last updated 14 Apr 2026 | Contract (general; does not name IQFeed) | AGENT |
| Databento catalogue and dataset page | <https://databento.com/catalog/us-equities>, <https://databento.com/docs/datasets/equs-sip> | Undated | Docs | AGENT |
| Databento user agreement | <https://databento.com/legal/user-agreement> | Effective 31 Jan 2024 | Contract | DIRECT for the termination clause; AGENT otherwise |
| WRDS terms and TAQ page | <https://wrds-www.wharton.upenn.edu/users/tou/>, <https://wrds-www.wharton.upenn.edu/pages/about/data-vendors/nyse-trade-and-quote-taq/> | Terms last updated 25 Aug 2026 | Contract; Docs | DIRECT for the non-commercial passage; AGENT otherwise |

---

## 9. Limitations

- Several vendor pages are JavaScript-rendered; prices on those were read from the rendered page by a helper and are transcriptions.
- Help pages and FAQs are not contracts. Where the two differ, the contract controls, and I have flagged each case I saw.
- "Not found" means not found on the public pages read on this date.
- No sample file was examined, so nothing here says anything about actual data quality.
- I did not look up any particular university or employer.
