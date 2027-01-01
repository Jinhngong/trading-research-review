<!-- Supporting file of the Phase 0 report. Written by a research helper on 1 January 2027. Revision 2 of 2 January 2027 changes the status words, section 4 and the note on Rule 201. -->

# Brokerage trading APIs: Alpaca and Interactive Brokers

Desk research from public pages only. Every fact was seen on 1 January 2027 unless another date is given. No sign-in, account, form, API call or contact was made. Not tax advice and not personal investment advice.

## Revision 2: how this file may be used

- **"CONFIRMED TODAY" means 1 January 2027.** Those pages were read by a reader that identified itself. No browser identity was used for this file.
- **"INDEX ONLY" now counts as NOT YET VERIFIED.** Nobody has read those pages. The main report does not use them. Check each by hand.
- **Section 4 is not a statement of buying power.** See section 11.2 of the report.
- **No broker is chosen or recommended.**

## How to read the labels

| Label | Meaning |
|---|---|
| **CONFIRMED TODAY** | I opened the official page today. Web pages were read through a converter that returns extracted facts, not the raw page. PDFs marked (raw text) were read as plain text. |
| **INDEX ONLY** | The wording comes from an official page as returned by a search index today. The page itself refused automated reading (HTTP 403) and I did not work around that. The page may have changed since it was indexed. Open it by hand before relying on it. |
| **FORUM** | A post on the broker's own forum. Staff posts are named as such. Not a binding document. |
| **INFERENCE** | My arithmetic or reasoning. |
| **NOT VERIFIED** | No official page found or readable. |

**Left out on purpose:** rows on single countries of residence. Your residence is for you to state (H-05), and it decides which entity, agreement and rules apply.

**Main limit of this report:** every `interactivebrokers.com` page returned HTTP 403. IBKR facts are therefore INDEX ONLY, except those from `ibkrguides.com` and `interactivebrokers.github.io`, which opened. The second site is marked deprecated by IBKR.

---

## 1. Comparison table

| Topic | Alpaca (Trading API) | Interactive Brokers (IBKR Pro) |
|---|---|---|
| Entity | Alpaca Securities LLC (FINRA/SIPC) | Depends on country of residence |
| Non-US individuals | Yes, "depending on country". No full country list found. Canada excluded | Yes. Public country list |
| Minimum deposit | From $1 | None for cash. USD 2,000 for margin |
| Age | Legal age where you live | 18 for cash, **21 for margin** |
| Shorting: account | Margin account, equity of at least $2,000 | Margin account, at least USD 2,000 net liquidating equity |
| Shorting: what can be shorted | Easy-to-borrow (ETB): no locate, no fee. Hard-to-borrow (HTB): locate needed | Anything IBKR can locate. Fee rate shown per symbol |
| Borrow fee on a same-day short | ETB: none. HTB: a fee applies if held at any time in the day (docs); see conflict in section 3 | None if opened and closed in the same session, unless pre-borrowed |
| Old $25,000 day-trader rule | Alpaca says lifted from 4 June 2026 | **Account by account until October 2027** |
| Headline intraday leverage | Up to 4x with $2,000 equity | 4x in the buying-power formula |
| 3x ETF maintenance, long / short | 75% / not stated | 25% or 26.25% x 3 long; 30% or 31.5% x 3 short (pages conflict) |
| Above 2x near the close | Forum: end of day is 20:00 ET | **Reg T check from 15:50 ET. Liquidation risk if SMA is negative** |
| Market-on-close | Cut-off 15:50 ET. **Alpaca says it is for the Elite tier ($30,000 net deposits) only** | Supported. 15:50 ET (NYSE), 15:55 ET (Nasdaq) |
| Long to short in one order | Not allowed (forum). Close first, then short | Produces a "cross side" warning. Handling NOT VERIFIED |
| Stops | Triggered by the consolidated tape | Mostly simulated by IBKR, some native to the exchange |
| Duplicate protection | `client_order_id`, up to 128 characters | TWS API order ID (error 103). Web API `cOID`, unique for 24 hours |
| Paper account | Anyone, by email. $100,000. IEX data | After a live account is opened and funded. USD 1,000,000 |
| Real-time full-market data | $99 a month (SIP). Free plan is IEX only | USD 10 + 4.50 a month for non-professionals (INDEX ONLY) |
| Commission on US ETFs | $0. Elite router $0.0040 a share or tiered | $0.005 a share (min $1.00), or from $0.0035 (min $0.35) |
| API limits | 200 calls a minute. 1,000 on Elite | Half the market data lines per second: 50 by default |
| Unattended running | No daily login documented | Gateway restarts daily. **Manual login each Sunday** |
| Read-only key | Not found for Trading API keys | Yes, a Read-Only API setting |
| IP allow-list | Not documented. Forum says the field exists but is disabled | NOT VERIFIED |

---

## 2. Day-trader rule and intraday margin: what is in force today

### FINRA

| Fact | Source | Status |
|---|---|---|
| SEC approved SR-FINRA-2025-017 on 14 April 2026 | <https://www.finra.org/sites/default/files/2026-04/SR-FINRA-2025-017-91-FR-20731.pdf> | NOT YET VERIFIED (index only) |
| Regulatory Notice 26-10, published 20 April 2026. New intraday margin standards are **effective 4 June 2026**. Firms that need time may phase in **until 20 October 2027** | <https://www.finra.org/rules-guidance/notices/26-10> | CONFIRMED TODAY |
| The pattern-day-trader test and the $25,000 minimum are removed. Ordinary maintenance margin is unchanged | same | CONFIRMED TODAY |
| $2,000 minimum equity remains for margin trading | <https://www.finra.org/investors/insights/intraday-margin-requirements> | CONFIRMED TODAY |
| Intraday margin deficit (IMD): broadly, the largest shortfall against maintenance margin after a trade that reduces the margin level. Most purchases and short sales count | Notice 26-10 | CONFIRMED TODAY |
| A firm may block trades in real time, or calculate once at the end of the day, or both | FINRA investor page | CONFIRMED TODAY |
| A deficit must be met "as promptly as possible". A practice of not meeting deficits, plus one unmet after 5 business days, leads to a 90-day limit on new shorts and new borrowing. Small deficits are ignored: the lesser of 5% of equity or $1,000 | Notice 26-10 | CONFIRMED TODAY |
| Firms may set stricter limits | FINRA investor page | CONFIRMED TODAY |
| Interpretation 4210(c)/13, in the version valid from 4 June 2026: **3x funds need 75% long and 90% short** | <https://www.finra.org/rules-guidance/guidance/interps-4210-202606> | CONFIRMED TODAY |
| Minimum maintenance for ordinary stock above $5: 25% long; short, the greater of $5 a share or 30% | <https://www.finra.org/rules-guidance/rulebooks/finra-rules/4210> | CONFIRMED TODAY |
| Notice 26-11 (effective 4 June 2026) rescinds the old day-trading buying-power interpretations | <https://www.finra.org/sites/default/files/2026-05/Regulatory-Notice-26-11.pdf> (raw text) | CONFIRMED TODAY |

### Alpaca

| Fact | Source | Status |
|---|---|---|
| The rule is lifted and the new framework is in production for Trading API users. The equity needed for 4x fell from $25,000 to $2,000. Updated 4 June 2026 | <https://alpaca.markets/blog/finra-retires-the-pdt-rule-introducing-alpacas-new-intraday-margin-framework/> | CONFIRMED TODAY |
| Buying power now moves during the day with equity, positions and profit or loss. Pre-trade checks reject orders that would create a deficit | same | CONFIRMED TODAY |
| A deficit call must be met within two business days | <https://docs.alpaca.markets/us/docs/the-intraday-margin-rule> (24 Nov 2026) | CONFIRMED TODAY |
| `pattern_day_trader` and `pdt_check` deprecated, removal date 6 July 2026 | <https://docs.alpaca.markets/us/changelog/2026-06-03-pdt-f3c04da> | CONFIRMED TODAY |
| `pdt_check` and `dtbp_check` no longer appear in the account configuration schema | <https://docs.alpaca.markets/us/reference/patchaccountconfig-1> | CONFIRMED TODAY |
| **Customer Agreement section 32 (V26.2026.07) lets Alpaca keep applying the old rules, including the day-trader label, to any account during the phase-in, without notice** | <https://files.alpaca.markets/disclosures/library/AcctAppMarginAndCustAgmt.pdf> (raw text) | CONFIRMED TODAY |

Alpaca's own pages are not all up to date. The account reference still describes multiplier 4 as a "PDT account" (<https://docs.alpaca.markets/us/reference/getaccount-1>). The error guide still lists the day-trader rejection, code 40310100. One explainer speaks of a 12-month interim period; FINRA's is 18 months.

### IBKR

| Fact | Source | Status |
|---|---|---|
| The guide says that the $25,000 minimum is being removed and that the $2,000 minimum stays. **An account may still be under the old day-trading rules until FINRA's transition ends in October 2027** | <https://ibkrguides.com/ibkrdesktop/available-for-trading.htm> | CONFIRMED TODAY |
| Accounts not yet moved stay under the old rules and get no IMD calls | <https://www.interactivebrokers.com/support/faq/articles/30120575> | NOT YET VERIFIED (index only) |
| IMDs should be met ideally within 3 business days. Failing 4 or more times in 12 months may bring a 90-day restriction across associated margin accounts | <https://www.ibkrguides.com/orgportal/messagecenter/supportpdtreset.htm> | CONFIRMED TODAY |
| When a given account moves, and where its status is shown | none found | NOT VERIFIED |

---

## 3. Short selling

### Facts

| Topic | Alpaca | IBKR |
|---|---|---|
| Account | Margin account and $2,000 equity. <https://docs.alpaca.markets/us/docs/margin-and-short-selling> CONFIRMED TODAY | Margin account with USD 2,000 net liquidating equity. <https://www.interactivebrokers.com/support/faq/content/account-type-necessary-short-selling-25484924> NOT YET VERIFIED (index only) |
| Legal condition | Allowed only "if my Local Jurisdiction permits short sales" and the account arrangement permits it. Customer Agreement section 11 (raw text) CONFIRMED TODAY | Not read. NOT VERIFIED |
| Seeing today's status | Asset fields `shortable`, `borrow_status` (`easy_to_borrow` or `hard_to_borrow`), `marginable`, `margin_requirement_long`, `margin_requirement_short`. `maintenance_margin_requirement` is deprecated. <https://docs.alpaca.markets/us/reference/get-v2-assets-1> CONFIRMED TODAY | TWS API generic tick 236: difficulty (tick 46) and number of shares (tick 89). Web API fields 7636 (shares), 7637 (fee rate), 7644 (difficulty). SLB availability tool. NOT YET VERIFIED (index only) |
| Easy-to-borrow cost | No locate and no borrow fee. Fee schedule revised 11 Dec 2026 <https://files.alpaca.markets/disclosures/library/BrokFeeSched.pdf> (raw text) CONFIRMED TODAY | No separate free class found. A rate applies per symbol, from settlement |
| Same-day short | ETB: none. HTB: docs say a fee applies if held "at any time during the day" | No borrow fee if opened and closed in the same session without a pre-borrow. Pre-borrow costs $20 per request plus the rate. <https://www.interactivebrokers.com/support/faq/content/risks-short-selling-1179663601> NOT YET VERIFIED (index only) |
| Recall and buy-in | Alpaca may buy in or close a position | May buy in without notice. NOT YET VERIFIED (index only) |
| Rule 201 handling | How Alpaca treats a short order during a restriction: **NOT VERIFIED** | IBKR describes the rule. Whether an ordinary short is held, repriced or rejected: **NOT VERIFIED** |

**QQQ, TQQQ, SPY today:** no public page states their borrow status at either broker. NOT VERIFIED. It is an account-side or API-side check.

**Conflicts on Alpaca hard-to-borrow shorts**
- A November 2025 support page says only ETB shorts are possible (<https://alpaca.markets/support/short-selling-fees>). The current docs and the December 2026 fee schedule describe paid locates in 100-share lots. I treat the newer documents as current.
- The docs say an HTB fee applies to a short held at any time in the day. The fee schedule bases it on end-of-day short quantity. Ask Alpaca which applies.
- The November 2025 page and the older v1.1 docs say an open short order is cancelled before the open if the stock turns hard-to-borrow overnight. The current page is silent.

### Rule 201 (short-sale restriction)

- Triggered by a fall of 10% or more from the previous close. It lasts for the rest of that day and the next trading day. Short sales may then not be shown or executed at or below the national best bid. There is no general ETF exception. <https://www.sec.gov/files/divisions/marketreg/rule201faq.htm> CONFIRMED TODAY (staff view, dated).
- An exchange filing of 29 December 2026 still describes the rule as operative. INDEX ONLY.
- **It is a price test and not a ban.** A short sale above the best bid stays legal while the restriction is active. A plain market short may not fill at once.
- INFERENCE: a 3x fund reaches a 10% fall when its index falls about 3.3%, so TQQQ will meet the test more often than QQQ or SPY. A purchase that closes a short is not a short sale.

---

## 4. Leverage: what the minimum rates show, and what they do not

Equity ÷ maintenance rate (arithmetic, one position, all-cash account). It shows where a maintenance deficit would begin at exactly that rate. **It is not buying power, not a guaranteed amount and not a legal maximum.** A firm may allow less, and a position above it leads to a deficit that must be met, by the firm's rules.

| Position | FINRA minimum | IBKR, newer indexed page | Alpaca published table |
|---|---|---|---|
| Long QQQ or SPY | 25%: **4.00x** | 26.25% initial: 3.81x | 30%: 3.33x |
| Short QQQ or SPY | 30%: **3.33x** | 31.5% initial: 3.17x | 30%: 3.33x |
| Long TQQQ | 75%: **1.33x** | 78.75%: 1.27x | 75%: 1.33x |
| Short TQQQ | 90%: **1.11x** | 94.5%: 1.06x | Not stated |

Notes
- Alpaca's table is headed as an end-of-day requirement, and the same page offers 4x intraday with the example of $50,000 buying $200,000. Which rate its pre-trade check uses is not published. NOT VERIFIED.
- An Alpaca staff post of 1 June 2026 says leveraged ETFs can need up to 100%, and some cannot be leveraged (<https://forum.alpaca.markets/t/margin-requirement-at-eod/18896>). FORUM.
- IBKR's stock margin page appears in two versions: 25% and 30%, or 26.25% and 31.5% as initial margin, each multiplied by the fund's leverage (<https://www.interactivebrokers.com/en/trading/margin-stocks.php>). INDEX ONLY. The one with 26.25% looks newer. IBKR sets margin by country of residence, and that page is for US residents.
- IBKR requires the "Complex and Leveraged Products" permission for leveraged ETFs. INDEX ONLY.

**The close is a second limit at IBKR.** IBKR applies the Regulation T check (50% initial margin, so about 2x) from **15:50 ET**. Its guide says positions are liquidated if SMA is below zero at the end of the trading day. Sources: <https://www.ibkrguides.com/traderworkstation/account-balances.htm> CONFIRMED TODAY for the liquidation wording; the 15:50 time is INDEX ONLY from <https://www.interactivebrokers.com/support/faq/content/figures-should-review-ensure-avoid-34492191>. INFERENCE: a position above 2x held to a 16:00 close risks forced closing in the last ten minutes. It should be cut or closed before 15:50, or 2x should be the cap.

**IBKR does not give time to fix a shortage.** It liquidates in real time when excess liquidity falls below zero, by market order, without a margin call. <https://www.interactivebrokers.com/support/faq/content/interactive-brokers-handle-margin-requirements-696232404> INDEX ONLY. A position opened at the maximum has no room for any loss (INFERENCE).

**Alpaca has one more control.** A position 600% larger than equity limits the account to closing trades until staff review it. <https://docs.alpaca.markets/us/docs/user-protection> CONFIRMED TODAY.

---

## 5. Account eligibility

| Fact | Source | Status |
|---|---|---|
| Alpaca: live accounts for many non-US residents, by country of tax residence and physical residence. Canada not eligible. "Does not support every jurisdiction". Page updated 11 March 2026 | <https://alpaca.markets/learn/live-trading-account-non-us> | CONFIRMED TODAY |
| Alpaca: documents are ID, tax ID, sometimes proof of address, a selfie, and Form W-8BEN. From $1 | same | CONFIRMED TODAY |
| Alpaca: all accounts open as margin accounts. Multiplier 1, 2 or 4. Business accounts need $30,000. No retirement accounts | <https://docs.alpaca.markets/us/docs/account-plans.md> | CONFIRMED TODAY |
| IBKR: 18 to open, 21 for margin. No minimum for cash, USD 2,000 for margin. Portfolio margin USD 110,000 | <https://www.interactivebrokers.com/en/accounts/individual.php> and FAQ | NOT YET VERIFIED (index only) |
| IBKR: retail clients in the EEA and UK cannot buy US-listed ETFs directly (PRIIPs). Would matter only for residents there | <https://www.interactivebrokers.com/support/faq/content/options-eea-uk-retail-clients-691845113> | NOT YET VERIFIED (index only) |

---

## 6. Order types and behaviour

| Topic | Alpaca | IBKR |
|---|---|---|
| Types | Market, limit, stop, stop-limit, trailing stop, bracket, OCO, OTO | All of these, plus OCA groups and MOC, LOC, MOO, LOO |
| Time in force | day, gtc, opg, cls, ioc, fok. The docs mark opg, cls, ioc and fok "contact the sales team" | DAY required for MOC and LOC (error 113) |
| Auction cut-offs | opg rejected after 09:28 ET, cls after **15:50 ET** | MOC 15:50 ET NYSE, 15:55 ET Nasdaq. Older IBKR pages differ. NYSE Arca cut-off (SPY) NOT VERIFIED |
| Who can use MOC | **Elite page: auction and IOC orders are in the "Advanced" tier, not the retail tier** (<https://alpaca.markets/elite>). A learning page agrees for opg and cls. The main docs say only "contact sales" | No tier found |
| Bracket | Exits become active only after the entry fills **completely**. Cancelling one leg cancels the group. No extended hours. Trailing stop not allowed as a leg | Parent with two children. OCA types 1 and 2 protect against overfill, type 3 does not |
| Stop trigger | A trade on the consolidated tape at or through the stop, not outside the NBBO | Default is last price. For simulated stops, regular hours and a valid quote are needed |
| Where stops sit | Not in the docs. Staff posts (old): plain stops go to the execution partner, trailing stops and bracket legs stay at Alpaca until triggered | IBKR holds most stops and sends an order when triggered. Some exchanges hold them natively |
| Long to short | Not in one order. Close, wait for the fill, then short. Shares reserved by an open stop block the close | Warning 2137 for an order that crosses zero. Whether it is split or rejected: NOT VERIFIED |
| Halts | Two listing FAQs say open orders stay pending and are not cancelled, and can fill on resumption. Not stated as a general rule | NOT VERIFIED |
| Replace | Creates a replacement order. Not possible for OTO or dollar-amount orders. Cancel is refused during `pending_replace` | Re-send with the same order ID |
| Fractional | Day orders only | Not researched |
| Extended hours | Limit orders, day or gtc | Not needed for these strategies |
| GTC life | Cancelled after 90 days | Not researched |

Main sources: <https://docs.alpaca.markets/us/docs/orders-at-alpaca> (CONFIRMED TODAY), <https://www.ibkrguides.com/traderworkstation/order-types.htm> (CONFIRMED TODAY), <https://interactivebrokers.github.io/tws-api/oca.html> (CONFIRMED TODAY, deprecated site), <https://www.interactivebrokers.com/en/trading/ordertypes.php> (INDEX ONLY), <https://docs.alpaca.markets/us/docs/spacex-trading-availability-and-faqs> (INDEX ONLY).

**Duplicate-order protection**
- Alpaca: `client_order_id`, up to 128 characters (<https://docs.alpaca.markets/us/reference/postorder.md>). The order page does not say what happens on reuse. The error guide says a duplicate returns HTTP 422 "client_order_id must be unique", but describes this for **active** orders. Do not assume that an ID is protected after its order has closed. CONFIRMED TODAY.
- IBKR TWS API: an order ID at or below an earlier one from the same client gives error 103. IBKR Web API: `cOID`, up to 64 characters, unique for 24 hours; the error on reuse is not documented. INDEX ONLY.

**What this means for the two strategies (INFERENCE)**
- Strategy A: a bracket is not protected while the entry is only partly filled at Alpaca. The stop must be managed in code until the fill is complete.
- Strategy B: a reversal is two orders at Alpaca, with a gap in between and a possible rejection of the second.
- Both: on a free Alpaca account, "flat at the close" is a market order shortly before 16:00 and not the closing auction price.

---

## 7. Paper trading

| | Alpaca <https://docs.alpaca.markets/us/docs/paper-trading> (CONFIRMED TODAY) | IBKR <https://www.ibkrguides.com/clientportal/aboutpapertradingaccounts.htm> (CONFIRMED TODAY) |
|---|---|---|
| Access | Anyone, with an email address | Existing clients with a funded live account |
| Start balance | $100,000, adjustable when created | USD 1,000,000. Can be reset |
| Fill model | Fills at the NBBO when marketable. **Order size is not compared with quoted size.** A random partial fill 10% of the time | Top of the book only. Stops always simulated. Rest of a partly filled exchange-directed market order is rejected |
| Not modelled | Market impact, latency slippage, queue position, price improvement, regulatory fees, dividends | No deep book |
| Borrow fees | Not charged yet ("Coming Soon") | NOT VERIFIED |
| Data | IEX only for paper-only accounts | Shared with the live account. Not usable by both at the same time (INDEX ONLY) |
| Order types | Elite algorithms are accepted but not simulated | VWAP, auction, RFQ and pegged-to-market not supported |
| Close | Not described | The exclusion of "auction" orders puts MOC testing in doubt. NOT VERIFIED |

Paper results therefore cannot confirm the two things these strategies depend on most: fill quality at 09:35 ET and at the close, and short availability. A July 2026 forum post reports a paper account losing the ability to short overnight, with no staff answer shown.

---

## 8. Streaming data, connections and limits

### Alpaca
- Basic plan: free, IEX only, 30 streamed symbols. Algo Trader Plus: $99 a month, all US exchanges. <https://docs.alpaca.markets/us/docs/about-market-data-api> CONFIRMED TODAY.
- IEX is one exchange. In Alpaca's own example AAPL had 12,630 trades on IEX against about 535,000 across all exchanges in one day. <https://docs.alpaca.markets/us/docs/market-data-faq.md> CONFIRMED TODAY. INFERENCE: opening ranges and volumes from IEX will differ from the consolidated tape.
- Usually one connection per data endpoint; a second gets error 406. <https://docs.alpaca.markets/us/docs/streaming-market-data> CONFIRMED TODAY.
- Minute bars arrive just after each minute. A corrected bar can follow about 30 seconds later. This matters at 09:35. <https://docs.alpaca.markets/us/docs/real-time-stock-pricing-data.md> CONFIRMED TODAY.
- LULD bands are a stream channel. The halt-status channel needs contact with sales in production. CONFIRMED TODAY.
- Order updates: `trade_updates` stream. **The page does not say how to recover events missed during a disconnection.** Plan to re-read orders and positions by REST. <https://docs.alpaca.markets/us/docs/websocket-streaming> CONFIRMED TODAY.
- Trading API limit: 200 calls a minute per account, 1,000 on the Elite router. <https://alpaca.markets/elite> CONFIRMED TODAY.
- From 6 December 2026 five exchanges trade overnight and the official trade day runs 20:00 to 20:00 ET. Alpaca plans no API change. <https://docs.alpaca.markets/us/docs/nms-exchanges-235-overnight-dec-6-2026-faq.md> CONFIRMED TODAY. Session filters must not assume that the day starts at 04:00.

### IBKR (INDEX ONLY unless stated)

| Route | For an individual |
|---|---|
| TWS API through TWS or IB Gateway | The practical route. Needs the program running |
| Client Portal Web API | Only through the local Gateway with a manual browser login. OAuth is for organisations. Session up to 24 hours, reset at midnight, must be kept alive |
| FIX | USD 1,500 monthly commission minimum, USD 10,000 funding, certification. Orders only, no data |

- Gateway restarts daily and can do so without login from Monday to Saturday. **After the Saturday night reset a person must log in again on Sunday.** <https://www.interactivebrokers.com/support/faq/content/ib-gateway-41571362>
- Requests per second = market data lines ÷ 2. Default 100 lines, so 50. Web API: 10 a second per user.
- At most 20 active orders per contract, per side, per account. <https://interactivebrokers.github.io/tws-api/order_limitations.html> CONFIRMED TODAY (deprecated site).
- Codes: 1100 connection lost, 1101 restored with data lost (subscribe again), 1102 restored with data kept. Reconnect with the same client ID and rebuild from open orders, positions and executions.
- One brokerage session per username. A phone login can end the program's session. A second username is the documented answer.
- Data: Value Bundle USD 10 a month (waived at USD 30 commission) plus Add-On Streaming Bundle USD 4.50, non-professional. About USD 500 beyond data costs must be in the account. IBKR Pro only. API data must be switched on separately.
- Weekend reset for North America: Saturday 00:00 to 02:00 ET on the status page. Other IBKR pages give other times.

---

## 9. Costs

| Item | Rate | Source | Status |
|---|---|---|---|
| SEC Section 31 fee | $20.60 per $1,000,000 of sales since 4 April 2026. Stays until 60 days after the fiscal 2027 appropriation is enacted. No fiscal 2027 notice listed | <https://www.sec.gov/rules-regulations/fee-rate-advisories/2026-2> | CONFIRMED TODAY |
| FINRA Trading Activity Fee | Zero from 1 October to 31 December 2026. **Back from today: $0.000195 a share sold, maximum $9.79 a trade** | <https://www.finra.org/sites/default/files/2026-09/SR-FINRA-2026-021.pdf> (raw text) | CONFIRMED TODAY |
| Consolidated Audit Trail fee | $0.000003 a share, buys and sells | Alpaca fee schedule (raw text); IBKR shows the same | CONFIRMED TODAY / NOT YET VERIFIED (index only) |
| Alpaca commission | $0 for US stocks and ETFs. May charge if order flow is judged non-retail | Alpaca fee schedule, 11 Dec 2026 | CONFIRMED TODAY |
| Alpaca Elite | $0.0040 a share all-in, or from $0.0025 plus exchange fees | same | CONFIRMED TODAY |
| IBKR Pro Fixed | $0.005 a share, minimum $1.00, maximum 1% of value | <https://www.interactivebrokers.com/en/pricing/commissions-stocks.php> | NOT YET VERIFIED (index only) |
| IBKR Pro Tiered | From $0.0035 a share, minimum $0.35, plus exchange and clearing fees | same | NOT YET VERIFIED (index only) |
| IBKR Lite | US residents (a Singapore programme also appears). No API market data | same | NOT YET VERIFIED (index only) |
| Margin interest, Alpaca | 6.75% a year (5.25% for Elite 100k), on the end-of-day debit balance. INFERENCE: none for positions closed the same day | Alpaca docs and fee schedule | CONFIRMED TODAY |
| Margin interest, IBKR | Benchmark + 1.5% up to USD 100,000. Whether intraday borrowing is charged | <https://www.interactivebrokers.com/en/trading/margin-rates.php> | Rate INDEX ONLY. Intraday NOT VERIFIED |
| Transfers, Alpaca | International wire out $35. Local currency conversion 1.5% | Alpaca fee schedule | CONFIRMED TODAY |

Two warnings
- Alpaca's fee schedule still shows the Trading Activity Fee as $0. FINRA's text ends that on 1 January 2027.
- FINRA's rulebook page shows $0.000166 and $8.30 in the version that opened, with a separate version for 1 January 2027 to 31 December 2028. I relied on the later filing. Confirm when the page is updated.

ADR fees do not apply to QQQ, TQQQ or SPY.


---

## 10. Order routing

- Alpaca receives payment for order flow. Its Rule 606 reports name Citadel, Virtu and Jane Street, and say that price improvement and payment come from the same pool. Newest report found: third quarter 2025. <https://files.alpaca.markets/disclosures/library/SEC+606a1+-+2025Q3.pdf> INDEX ONLY.
- IBKR's report separates Pro from Lite. Venue notes for Pro say there is no payment arrangement with the venue described. Lite orders normally go to market makers that pay IBKR. <https://www.interactivebrokers.com/ibkr606Reports/IBKR_606a_2025_Q2.pdf> INDEX ONLY.
- I did not compare execution quality.

---

## 11. Automation terms, AI tools and outages

| Topic | Alpaca | IBKR |
|---|---|---|
| Automated trading | The product is an API for it. No ban found | Supported through its APIs |
| Market data | No reproduction, distribution or commercial use. The Market Data Master Services Agreement (19 Oct 2026) treats automated trading and AI use as "non-display use", and **bars making data available through an MCP-type interface, or to an AI tool that may retain or train on it**, unless permitted. It also says data obtained with a brokerage account stays under the brokerage agreements | Personal trading use. No redistribution and no distributed derived works. Model training for others is barred (INDEX ONLY) |
| AI agents | Publishes its own MCP server. Paper is the default. `ALPACA_TOOLSETS` can leave out trading. <https://docs.alpaca.markets/us/docs/trading-api-mcp.md> | Two modes (INDEX ONLY): a person approves each order, or "Autonomous Trading" since 21 October 2026. The second runs in a **cash-only partition that cannot short or use margin**, so it does not fit these strategies. An ordinary program on the TWS API is a different route |
| Liability | Service "as is", no uptime promise, system-failure risk is the customer's (raw text) | Not read |
| Status page | <https://status.alpaca.markets/>: all operational, no incidents 18 Dec 2026 to 1 Jan 2027. Forum users report outages that the page did not show | <https://www.interactivebrokers.com/en/software/systemStatus.php> NOT YET VERIFIED (index only) |

---

## 12. Keys, permissions and account controls

**Alpaca**
- Paper and live have different keys and different addresses: `paper-api.alpaca.markets` and `api.alpaca.markets`. One set does not work for the other. <https://docs.alpaca.markets/us/docs/authentication.md> CONFIRMED TODAY.
- Keys are sent as headers. The newer client-credential flow is "not yet available for Trading API".
- Scopes (`account:write`, `trading`, `data`) exist for OAuth apps, with read-only as the default. No scopes found for ordinary keys. <https://docs.alpaca.markets/us/docs/using-oauth2-and-trading-api.md> CONFIRMED TODAY.
- IP allow-list: not in the docs. A forum user says the field exists but is disabled. NOT VERIFIED.
- Account settings today: `no_shorting`, `suspend_trade`, `max_margin_multiplier` (1, 2 or 4), `fractional_trading`, `disable_overnight_trading`, `max_options_trading_level`, `ptp_no_exception_entry`, `trade_confirm_email`. CONFIRMED TODAY.
- No maximum order size, maximum position or daily loss setting was found. These must be built.

**IBKR**
- Read-Only API setting in TWS and Gateway blocks API orders. A campus page says it is on by default. INDEX ONLY.
- The login is a username with two-factor authentication, not an API key. Paper has its own login.
- TWS has order warnings ("precautionary" settings). Limits there: NOT VERIFIED.

---

## 13. The earlier architecture note

`06_final_reconciliation/supporting/FINAL_ARCHITECTURE_AND_THREAT_MODEL.md` **makes no claim about what any broker offers.** It mentions broker credentials as something to protect, and states that no broker is connected. Nothing in it is outdated on that subject.

Claims elsewhere in the repository:

| Claim | Where | Result today |
|---|---|---|
| 4.00x / 3.33x for QQQ and SPY, 1.33x / 1.11x for TQQQ, at FINRA minimums | `07_synthetic_prototype/specs/rules/R-3_margin_scenarios.md` | Still correct |
| Some IBKR accounts still on the old rules | `04_high_second_pass/supporting/HIGH_SOURCE_AND_CODE_VERIFICATION.md`, section 7 | Still correct |
| "No broker's house rate for TQQQ was found" | same | **Update.** Alpaca publishes 75% long for 3x ETFs. IBKR publishes a formula |
| The Alpaca Customer Agreement was not read | same, section 10.2 | **Update.** Sections 11, 29, 30, 31, 32 and 33 read today |
| Alpaca data agreement limits MCP and AI use | same, section 10.1 | Still correct, same date |
| `M-broker-written` unset until a broker puts its schedule in writing | R-3 | Still the right rule. Public pages conflict too much to fill it |

---

## 14. What can only be checked inside an account

**Both brokers**
1. Which legal entity and which agreement apply to the user's country of residence.
2. Whether margin, shorting and leveraged ETFs are allowed for that residence and profile.
3. Whether the account is under the old day-trader rules or the new ones.
4. The actual margin rate for QQQ, TQQQ and SPY, long and short, at 09:35 ET and near the close.
5. Borrow status, shares available and fee for each symbol, every morning.
6. What happens to a short order when Rule 201 is active.
7. What happens to a stop during a halt and at reopening.
8. Professional or non-professional data status.

**Alpaca**
9. Whether the user's country can open a direct account.
10. Whether MOC and IOC work without Elite, and whether Elite is open to non-US residents.
11. Which margin rate the pre-trade check uses for 4x.
12. Whether an IP allow-list can be switched on.
13. Whether the HTB fee applies to a short closed the same day.

**IBKR**
14. Whether positions above 2x are really liquidated at 15:50 ET when an exit order for 16:00 is waiting.
15. Whether one order may cross from long to short.
16. Whether MOC orders work in the paper account.
17. Whether interest is charged on intraday borrowing.
18. The current 25% or 26.25% figure for the user's entity.
