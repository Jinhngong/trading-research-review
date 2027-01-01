# Historical market-data sources: what was read

**Revision 2, 2 January 2027.** It replaces the file of revision 1, whose pages had been fetched with a browser's identity. Every row below was read on 1 or 2 January 2027 by a reader that identified itself. No sign-in, account, accepted terms, contact, download of data or purchase.

**No vendor is approved, and no purchase is recommended.** Wording is paraphrased. This is not legal advice.

**Labels.** *Stated*: I read it on the vendor's own page. *Summary*: the page was too long to return whole, and the last part came as a reader's summary. *Not stated*: I did not find it. *Inference*: mine.

## 1. Massive (formerly Polygon.io)

| Point | Content | Kind | Page |
|---|---|---|---|
| Basic | $0. Bars 2 years. No trades, no quotes, no flat files. 5 calls a minute | Stated | [plans](https://massive.com/stocks) |
| Starter | $29. Bars 5 years. No trades, no quotes. Flat files | Stated | plans |
| Developer | $79. Bars and trades 10 years. **No quotes**. Flat files | Stated | plans |
| Advanced | $199. Bars, trades and quotes from 10 September 2003. For individuals who are not professionals | Stated | [price page](https://massive.com/pricing?product=stocks), [history](https://massive.com/knowledge-base/article/how-much-historical-stock-data-does-massive-have) |
| Business | $2,499 | Stated | plans |
| Window | Counted back from the moment of each request, so it moves every day | Stated | history |
| Bars | From eligible trades only. Minute bars leave out the closing auction. A late trade can change a published bar | Stated | [bars](https://massive.com/knowledge-base/article/how-does-massive-create-aggregate-bars) |
| Minutes without a trade | No bar and no placeholder. A halt is named as one cause of a gap | Stated | [missing bars](https://massive.com/knowledge-base/article/why-are-there-missing-aggregates-in-massives-data) |
| Adjustment | Bars are split-adjusted by default. Raw ones on request | Stated | history |
| Trade conditions | Published table. Cancelled trades are kept and marked. Marks arrive days later | Stated | [conditions](https://massive.com/knowledge-base/article/stock-trade-conditions), [cancelled trades](https://massive.com/knowledge-base/article/how-much-does-massives-feeds-handle-canceled-trades) |
| Corporate actions | On every plan. "Back to 2008" | Stated | plans |
| Halt records, price bands | Not stated on any page read | | |
| Completeness | The marketing page speaks of full coverage. The terms give **no** warranty that data is accurate, timely or complete | Stated | [terms](https://massive.com/legal/market-data-terms-of-service), section 2 |
| Use | Personal, non-business, non-commercial | Stated | terms; [individual terms](https://massive.com/legal/individuals-terms-of-service) |
| Retention | Delete within 30 days after the licence ends, caches included. Own results may stay if the data cannot be rebuilt from them | Stated | terms, section 8 |
| After a move to the free plan | Whether older downloads may stay is unclear | Stated text, unclear | terms, section 8 |
| AI | No training. A tool may process the data only for you and within your rights | Stated | terms, 5(g); individual terms, section 7 |
| Limits of this reading | The last part of the terms came as a summary. The linked business and site terms were not read | | |

## 2. Alpaca

| Point | Content | Kind | Page |
|---|---|---|---|
| Plans | Basic $0. Algo Trader Plus $99 | Stated | [data plans](https://docs.alpaca.markets/docs/about-market-data-api) |
| History | "Since 2016" for both. First day not stated | Stated | data plans |
| Consolidated history on the free plan | **Pages disagree.** One says that queries ending at least 15 minutes ago can use the consolidated feed without a subscription. Another says that IEX is the only feed without one | Stated, in conflict | [FAQ](https://docs.alpaca.markets/docs/market-data-faq), [history](https://docs.alpaca.markets/docs/historical-stock-data-1) |
| API limits | 200 or 10,000 historical calls a minute | Stated | data plans |
| IEX share | About 2.5% of market volume | Stated | history |
| Bars | By condition, from a published table. No bar if a field is zero | Stated | FAQ |
| Halts | No history. The FAQ points to Nasdaq's pages | Stated | FAQ |
| Use | Individuals: personal and non-commercial | Stated | [data agreement](https://files.alpaca.markets/disclosures/library/Alpaca+-+Market+Data+-+Master+Services+Agreement.pdf), 19 October 2026 |
| Results | Analyses and signals from which the data cannot be identified or rebuilt may be used for any lawful purpose, subject to product terms, and kept | Stated | data agreement |
| Retention | Delete market data within 5 business days after the agreement ends | Stated | data agreement, 20(d) |
| AI | Not available to a tool that may keep or train on it, or through an interface of the MCP kind, unless product terms allow it | Stated | data agreement, 9(i) |
| Warranty | None on accuracy or completeness | Stated | data agreement |
| Simulator | Section 11.4 of the report | Stated | [paper trading](https://docs.alpaca.markets/docs/paper-trading) |

## 3. Kibot

| Point | Content | Kind | Page |
|---|---|---|---|
| History | One-minute data generally from 2 January 1998. **No date shown for SPY, QQQ or TQQQ** | Stated | [FAQ](https://www.kibot.com/faq.html) |
| Where the data comes from | Not stated. Volume is the sum of trades in its own data and not the official figure | Stated | [odd lots](https://www.kibot.com/quality/round-lots-and-odd-lots.html) |
| Adjustment | Unadjusted, split only, or both. Event list through the API | Stated | FAQ |
| Conditions | Odd lots and special trades leave price and volume untouched | Stated | odd lots |
| Gaps | No bar without a trade. Halts and outages are named as other causes, so a file alone cannot tell them apart (inference) | Stated | FAQ |
| Quotes | Best bid and ask beside each trade, no sizes | Stated | FAQ |
| Licence | Kept for good. Cloud AI assistants that work only for you are allowed. Two computers. Results may be shared, prices not | Stated | [licence](https://www.kibot.com/license.html) |
| Price | By order. The price for the three funds is not shown | Partly a summary | FAQ |

## 4. FirstRate Data

| Point | Content | Kind | Page |
|---|---|---|---|
| History | SPY intraday from 3 January 2000. The pages for QQQ and TQQQ were not read again: **NOT YET VERIFIED** | Stated | [SPY](https://firstratedata.com/i/etf/SPY) |
| Where the data comes from | 25 exchanges, dark pools included. Partly from suppliers that are not named | Stated | SPY; [FAQ](https://firstratedata.com/about/FAQ) |
| Gaps | A missing minute is said to mean no trading. Halts are not mentioned | Stated | FAQ |
| Adjustment | Three versions, and separate split and dividend files | Stated | FAQ |
| Trades, quotes, conditions | None found; not stated | | |
| Licence | Perpetual. The licence page says private use, the FAQ allows commercial use and AI training | Stated, in conflict | [licence](https://firstratedata.com/about/license), FAQ |
| Price | No purchase price shown as text. Updates $99.95 a year | Stated | SPY |

## 5. Databento

| Point | Content | Kind | Page |
|---|---|---|---|
| History | "8 years" for the catalogue. Start of the consolidated feed not stated | Stated | [catalogue](https://databento.com/catalog/us-equities) |
| Consolidated feed | Trades, quotes and off-exchange reports | Summary | [feed notes](https://databento.com/docs/datasets/equs-sip) |
| Halts | Status records for halts, pauses, price bands and short-sale restrictions | Summary | feed notes |
| Bars | Corrections and cancellations are not applied | Summary | feed notes |
| Price | Standard $199 a month, or by volume. The catalogue and the price page differ on the higher plans | Stated | [prices](https://databento.com/pricing) |
| Use | Internal. Use ends with the agreement | Partly a summary | [agreement](https://databento.com/legal/user-agreement) |

The 2020 halts lie outside the recent range that its halt records are likely to cover (inference).

## 6. IQFeed

| Point | Content | Kind | Page |
|---|---|---|---|
| History | One-minute data "back to May 2007" and "11+ years". Ticks 180 days | Stated | [services](https://www.iqfeed.net/index.cfm?displayaction=data&section=services) |
| Consolidated, adjusted, conditions, halts, retention | Not stated | | |
| Price | $50 once, then $108.15 a month, plus exchange fees from $7.35 | Stated, prices of 1 December 2025 | [fees](https://www.iqfeed.net/index.cfm?displayaction=data&section=fees) |

May 2007 is too late for Strategy B's 14-day window, which needs April 2007 (arithmetic).

## 7. Halt records

| Source | What it holds | Page |
|---|---|---|
| Nasdaq Trader, halt search | Halts by symbol, about one year back | [search](https://www.nasdaqtrader.com/Trader.aspx?id=TradingHaltSearch), [history](https://www.nasdaqtrader.com/trader.aspx?id=TradingHaltHistory) |
| Nasdaq Trader, circuit-breaker questions | How a market-wide halt works, and that resting orders stay | [PDF](https://www.nasdaqtrader.com/content/marketregulation/mwcb_faq.pdf) |
| NYSE | Current and past halts on its own page | [history](https://www.nyse.com/trade-halt-historical) |
| SEC release 34-92428 | The seconds of the four market-wide halts of March 2020 | [PDF](https://sec.gov/files/rules/sro/nyse/2021/34-92428.pdf) |

None of them gave the second at which QQQ, TQQQ or SPY stopped or restarted in March 2020.

## 8. Removed or not used

| Source | Reason | State |
|---|---|---|
| WRDS, Interactive Brokers' main site, Theta Data, AlgoSeek | Terms or refusals against automated reading. See the [incident note](INCIDENT_NOTE_2027-01-02.md) | Excluded |
| QuantConnect, Tiingo, EODHD, Norgate, Tick Data, NYSE data products, Cboe, Nasdaq Data Link | Read only with a browser's identity | **NOT YET VERIFIED**. Not used |
