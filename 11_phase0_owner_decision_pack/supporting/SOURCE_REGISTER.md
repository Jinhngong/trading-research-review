# Source register

**Revision 2, 2 January 2027.** Every source that the report rests on, how it was read, and what it carries. Revision 1 had no such list.

**How it was read.** *Full*: the whole text. *Part*: some sections. *Page*: a web page through a reader that identified itself. *PDF text*: a file saved by such a reader, with its text extracted on this computer. *Index*: a search engine's extract only.

**What it can carry.** *Official*: regulator, exchange or rule text. *Author*: a claim by a paper or a public author. *Vendor*: a company about its own product. *Project*: this project's own rule or record.

## 1. Project files, commit `9c69fae`

| ID | File | Read | Carries | Used in |
|---|---|---|---|---|
| P-1 | `07_synthetic_prototype/F0_DECISION_SHEET.md` | Full | Project | 6, 15, Appendix A |
| P-2 | `06_final_reconciliation/supporting/FINAL_USER_DECISIONS.md` | Full | Project | 6, 15, Appendix A |
| P-3 | `…/FINAL_STRATEGY_SPEC_REGISTER.md` | Full | Project | 3, 4, 6, 9, Appendix A |
| P-4 | `…/FINAL_VALIDATION_PROTOCOL.md` | Full | Project | 2, 6, 9, 13, 14 |
| P-5 | `…/FINAL_ARCHITECTURE_AND_THREAT_MODEL.md` | Full | Project | 10, 12 |
| P-6 | `…/FINAL_DATA_AND_LICENCE_DECISION.md` | Full | Project, with vendor rows | 8 |
| P-7 | `07_synthetic_prototype/`: gate status; `reports/`: reporting list, run log, triage log from T-63 on; programs | Part | Project | 2, 14 |
| P-8 | `10_adversarial_audit_fe6fd63/`: audit report | Part | Project | 7, Appendix A.7 |

## 2. The two papers and the authors' own follow-ups

| ID | Source | Read | Carries |
|---|---|---|---|
| S-1 | ORB paper, SSRN 4416622, 18 pages, 22 September 2025 | Full | Author |
| S-2 | SPY paper, SSRN 4824172, 43 pages, 22 September 2025 | Full | Author |
| S-3 | The Python and MATLAB listings printed in S-2 | Full | Author |
| S-4 | [Polygon notebook](https://concretumgroup.com/backtesting-the-opening-range-breakout-orb-strategy-using-polygon-io/), [Alpaca notebook](https://concretumgroup.com/orb-strategy-backtest-in-python-using-alpaca-10-years-of-free-data/), [article of 29 November 2026](https://concretumgroup.substack.com/p/opening-range-breakout-on-tqqq-the), [MATLAB article](https://concretumgroup.com/backtesting-riding-intraday-trends-in-us-markets-using-matlab/) | Page | Author |

## 3. Public follow-up tests by others

All are unreviewed. I read what they publish and ran none. They carry author claims only: that a test exists, its dates and its own result.

| ID | Source |
|---|---|
| F-1 | [giovannibrusco, ORB](https://github.com/giovannibrusco/zarattini-2023-orb-qqq) and [Noise Area](https://github.com/giovannibrusco/zarattini-2024-momentum-spy) |
| F-2 | [KruegerAlgorithms](https://kruegeralgorithms.com/en/research/opening-range-breakout-paper-replication) |
| F-3 | [mericck](https://github.com/mericck/QQQ-Opening-Range-Breakout) |
| F-4 | [QuantInsti](https://www.quantinsti.com/articles/opening-range-breakout-strategy/) |
| F-5 | [Senntric](https://senntric.com/guides/opening-range-breakout-backtest) |
| F-6 | [PazSheimy](https://github.com/PazSheimy/spy-intraday-momentum-oos) |
| F-7 | [TestedAlpha](https://testedalpha.com/en/research/ssrn-4824172-spy-noise-area-intraday-momentum) |
| F-8 | [svettelnova](https://github.com/svettelnova/intraday-momentum-spy) |
| F-9 | [oleksandr](https://github.com/oleksandr123456787654321/spy_intraday_momentum) |
| F-10 | [nikolaos](https://github.com/nikolaosntinas18/spy-intraday-momentum) |
| F-11 | [Chris-ZZX](https://github.com/Chris-ZZX/spy-intraday-momentum) |

## 4. Official sources

| ID | Source | Read | Used for |
|---|---|---|---|
| O-1 | [SEC release 34-92428](https://sec.gov/files/rules/sro/nyse/2021/34-92428.pdf) | PDF text | Seconds of the four halts of March 2020 |
| O-2 | [Nasdaq, circuit-breaker questions](https://www.nasdaqtrader.com/content/marketregulation/mwcb_faq.pdf) | PDF text | Resting orders, reopening |
| O-3 | [Nasdaq halt codes](https://www.nasdaqtrader.com/Trader.aspx?id=TradeHaltCodes), [halt search](https://www.nasdaqtrader.com/Trader.aspx?id=TradingHaltSearch), [circuit breakers](https://www.nasdaqtrader.com/trader.aspx?id=CircuitBreaker); [NYSE halt history](https://www.nyse.com/trade-halt-historical) | Page. The tables themselves did not load | What a halt record holds; about one year back |
| O-4 | [17 CFR 242.201](https://www.law.cornell.edu/cfr/text/17/242.201) and [242.203](https://www.law.cornell.edu/cfr/text/17/242.203) | Page | Rule 201; locate |
| O-5 | [SEC staff on Rule 201](https://www.sec.gov/divisions/marketreg/rule201faq.htm); [Regulation SHO overview](https://www.sec.gov/investor/pubs/regsho.htm) | Page | Dates, scope |
| O-6 | [SEC release 34-55970](https://www.sec.gov/rules/final/2007/34-55970.pdf) | PDF text, part | End of the older tick test |
| O-7 | [Nasdaq short-sale circuit breaker](https://www.nasdaqtrader.com/trader.aspx?id=ShortSaleCircuitBreaker) | Page | Daily list. Its compliance date conflicts with O-5; O-5 is followed |
| O-8 | [12 CFR 220.12](https://www.law.cornell.edu/cfr/text/12/220.12) and [220.4](https://www.law.cornell.edu/cfr/text/12/220.4) | Page | Initial margin |
| O-9 | [FINRA Rule 4210](https://www.finra.org/rules-guidance/rulebooks/finra-rules/4210), [interpretations](https://www.finra.org/rules-guidance/guidance/interps-4210-202606), [Notice 09-53](https://www.finra.org/rules-guidance/notices/09-53) | Page | Maintenance margin, leveraged funds |
| O-10 | [FINRA Notice 26-10](https://www.finra.org/rules-guidance/notices/26-10), [investor page](https://www.finra.org/investors/insights/intraday-margin-requirements) | Page | Intraday margin and transition |
| O-11 | SEC fee notices: 2007 ([a](https://www.sec.gov/news/press/2007/2007-27.htm), [b](https://www.sec.gov/news/press/2007/2007-232.htm)), [2008](https://www.sec.gov/news/press/2008/2008-25.htm), 2009 ([a](https://www.sec.gov/news/press/2009/2009-41.htm), [b](https://www.sec.gov/news/press/2009/2009-230.htm)), [2010](https://www.sec.gov/news/press/2010/2010-29.htm), [2012](https://www.sec.gov/news/press/2012/2012-35.htm), [2013](https://www.sec.gov/news/press/2013/2013-74.htm), [2014](https://www.sec.gov/News/PressRelease/Detail/PressRelease/1370540783933), [2015](https://www.sec.gov/news/pressrelease/2015-8.html), [2016](https://www.sec.gov/news/pressrelease/2016-2.html), [2017](https://www.sec.gov/news/press-release/2017-111), [2018](https://www.sec.gov/news/press-release/2018-67), [2019](https://www.sec.gov/news/press-release/2019-30), [2020](https://www.sec.gov/news/press-release/2020-7), [2021](https://www.sec.gov/news/press-release/2021-8), [2022](https://www.sec.gov/news/press-release/2022-60), [2023](https://www.sec.gov/news/press-release/2023-15), [2024](https://www.sec.gov/rules-regulations/fee-rate-advisories/2024-2), [2025](https://www.sec.gov/rules-regulations/fee-rate-advisories/2025-2), [2026](https://www.sec.gov/rules-regulations/fee-rate-advisories/2026-2) | Page | Section 31 rates by date |
| O-12 | [FINRA filing 2020-032, exhibit](https://www.sec.gov/files/rules/sro/finra/2020/34-90176-ex5.pdf) | PDF text | Activity fee 2022, 2023, 2024, each from 1 January |
| O-13 | [FINRA schedule 2026 to 2031](https://www.finra.org/rules-guidance/rule-filings/sr-finra-2024-019/fee-adjustment-schedule), [filing 2026-021](https://www.finra.org/sites/default/files/2026-09/SR-FINRA-2026-021.pdf) | Page; PDF text | Activity fee from 2026; the pause of October to December 2026 |
| O-14 | FINRA Notices [11-27](https://www.finra.org/rules-guidance/notices/11-27), [12-06](https://www.finra.org/rules-guidance/notices/12-06), [12-31](https://www.finra.org/rules-guidance/notices/12-31) | Page | Activity fee before 2013 |

## 5. Vendors and brokers

| ID | Source | Read | File |
|---|---|---|---|
| V-1 | Massive, Alpaca, Kibot, FirstRate Data, Databento, IQFeed | Page; Alpaca's agreement as PDF text | [VENDOR_RESEARCH.md](VENDOR_RESEARCH.md) |
| V-2 | Alpaca's trading, margin and paper pages, customer agreement and fee schedule | Page; PDF text | [BROKER_RESEARCH.md](BROKER_RESEARCH.md) |
| V-3 | Interactive Brokers' guide site (`ibkrguides.com`) | Page | BROKER_RESEARCH.md |
| V-4 | Interactive Brokers' main site | **Index.** Counts as NOT YET VERIFIED | BROKER_RESEARCH.md. Not used in the report |

## 6. Excluded

| Source | Why |
|---|---|
| WRDS; Interactive Brokers' main site; Theta Data; AlgoSeek | [Incident note](INCIDENT_NOTE_2027-01-02.md) |
| QuantConnect, Tiingo, EODHD, Norgate, Tick Data, NYSE data products, Cboe, Nasdaq Data Link | Read only with a browser's identity. Not used |
| federalregister.gov | Sends automated readers to an unblock page. Not tried again |

## 7. Conflicts between sources

| Point | Source A | Source B | Followed |
|---|---|---|---|
| Compliance date of Rule 201 | O-5: 28 February 2011 | O-7: 10 November 2010 | O-5, the regulator |
| Price of a jumped stop, Strategy A | S-1, text and Figure 3: the level | S-4, notebooks: the bar's open | Neither. Both proposed for registration, with roles (line 20) |
| Entry of Strategy B | S-2, text: band only | S-2, listings: band and VWAP | Neither. Both built, and proposed for registration (line 1) |
| Free consolidated history at Alpaca | One page: yes, if 15 minutes old | Another page: IEX only | Neither. Written question |
| FirstRate's use | Licence: private | FAQ: commercial allowed | Neither. Written question |
