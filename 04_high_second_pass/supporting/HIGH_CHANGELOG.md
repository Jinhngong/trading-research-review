# HIGH_CHANGELOG.md

**High second pass — every substantive change from the Medium package.** Prepared 26 December 2026.

- Medium files are unchanged. Each row names the Medium location, what the High pass says instead, why, and the source.
- Labels: DIRECT (I read the primary text, code or rendered page this pass), AGENT (a research sub-agent read the primary document and returned pinpoints), RELAYED (search snippet or summary), INFERENCE (my reasoning from verified facts).
- V§n refers to `HIGH_SOURCE_AND_CODE_VERIFICATION.md`. Other references: SPEC = `HIGH_STRATEGY_SPEC_CORRECTIONS.md`; ARCH = `HIGH_ARCHITECTURE_AND_VALIDATION_REVISIONS.md`; DATA = `HIGH_DATA_AND_LICENCE_REVIEW.csv`; DEC = `HIGH_OPEN_DECISIONS.md`. Medium files are abbreviated: Report = `DECISION_REVIEW_REPORT.md`; SPEC_AUDIT = `STRATEGY_SPEC_AUDIT.md`; VALIDATION = `VALIDATION_PROTOCOL.md`; ARCH_PROPOSAL = `ARCHITECTURE_PROPOSAL.md`; matrix = `DATA_FEASIBILITY_MATRIX.csv`; D-nn = `OPEN_DECISIONS.md`.
- Type: **Error** (Medium was wrong), **Gap** (Medium missed it or left it unverified), **Refine** (Medium was right in substance; wording or scope tightened).

## A. Margin and TQQQ

| # | Medium location | Change | Type | Why | Source |
|---|---|---|---|---|---|
| A-1 | Report §1, §4; SPEC_AUDIT "A2-regT"; VALIDATION §4; D-06 | "TQQQ day-trade leverage ≈1.33× under FINRA RN 09-53" becomes: long TQQQ 1.33× is an inference from the 75% maintenance rate under the rule in force since 4 June 2026. The buying-power formula Medium cited is repealed | Error (mechanism), Refine (number) | FINRA replaced the day-trading provisions | RN 26-10, published 20 Apr 2026 — DIRECT. V§7 |
| A-2 | Same | Added short-side caps: TQQQ 1.11×, QQQ and SPY 3.33× | Gap | Short maintenance is 30% for ordinary stock and 90% for a 3× fund. Affects A1 and B2 shorts, which Medium left at 4× | RN 09-53 — DIRECT; FINRA interpretations — AGENT; arithmetic — INFERENCE |
| A-3 | Same | Old regime may still apply at some firms until 20 Oct 2027; broker left unresolved; no universal cap stated | Gap | Phase-in is by firm and account | SEC order via Federal Register copy — AGENT |
| A-4 | SPEC_AUDIT A2 | "A2-regT" renamed to margin scenarios; A2 gets a standalone spec | Refine | Regulation T was not the rule relied on and was not read | SPEC §2.4–2.5 |
| A-5 | — | Noted that with a 1.33× cap, the cap and not the 1% risk rule sets TQQQ size on most days | Gap | Changes what A2 tests | INFERENCE |

## B. Power calculation

| # | Medium location | Change | Type | Why | Source |
|---|---|---|---|---|---|
| B-1 | VALIDATION §8.3; Report §1, §7 | The 1.84R daily dispersion is kept but its basis is stated: R in the paper's results is the 1% risk budget, and the figure follows from Table 2 volatility (≈1.83R) | Refine | The ChatGPT audit said the mapping needs equal risk on every trade; under the paper's own unit it does not. Medium never said which unit it used | ORB paper p.5, p.8, p.13 rendered — DIRECT. V§1.1 |
| B-2 | Same | Table relabelled an illustration under independent, normal returns; rounding range of roughly 1,100–1,370 trades shown; simulation-based power on our own returns replaces it later | Refine | Skewed payoff; gross in-sample effect size | ARCH §2.6 |
| B-3 | SPEC_AUDIT | Two R units named separately (`R_budget`, `R_stop`) | Gap | Medium used R for both | SPEC §2.3 |

## C. ORB execution

| # | Medium location | Change | Type | Why | Source |
|---|---|---|---|---|---|
| C-1 | SPEC_AUDIT A1-exec; VALIDATION §4, §10; D-05 | Participation cap `N ≤ κ × V[09:35]` deleted. Realised participation reported after the fact; a prior-sessions median cap only in the account-size stress | Error | The fill bar's volume is unknown when the order is sized | ChatGPT audit 2.3, confirmed by reading Medium's spec |
| C-2 | SPEC_AUDIT A1-exec | Order size no longer computed from `O[09:35]`; uses the 09:34 close or a decision-time quote | Error | The fill price is also unknown at the decision. Not raised by the ChatGPT audit | Own review of Medium's spec |
| C-3 | VALIDATION §4 | "+1 s, +5 s" latency removed for bar data; two levels (09:35 open, 09:36 open) | Error | One-minute bars cannot resolve seconds | ChatGPT audit 2.3 |
| C-4 | VALIDATION §4; SPEC_AUDIT | Spread charged once: two exclusive cost models | Error | Medium could charge the spread in the fill and again as "extra" | ChatGPT audit 2.3 |
| C-5 | SPEC_AUDIT; D-09 | `R_min` removed from every baseline | Error | Not in the paper or either notebook | ORB paper p.5 — DIRECT; notebooks — DIRECT. V§4 |
| C-6 | — | Recorded that both author notebooks mirror the stop to the other side when the entry gaps through the range | Gap | Changes behaviour on gap days; not in the paper | Both notebooks — DIRECT. V§4 |
| C-7 | VALIDATION fixture 8; SPEC_AUDIT | Target-touch rule: the authors' 2025 notebook needs price through the target, the 2026 notebook fills on a touch. Two replication specs kept | Error | Medium cited "the authors' notebook" for touch and separately proposed "touch is not a fill" | Both notebooks — DIRECT. V§4 |
| C-8 | VALIDATION fixtures 3, 5, 8, 9 | One expected output per spec; four fixtures added | Error | Fixtures mixed paper and executable conventions | SPEC §4 |
| C-9 | — | Intended and realised risk recorded per trade | Gap | Fill differs from the sizing price | SPEC §2.2 |
| C-10 | Report §4 | Published dollar figure and Table 2 percentage for QQQ differ slightly ($192,806 is +671%; table says 676%) | Gap | Minor; affects what "match" means | ORB paper p.13 — DIRECT |

## D. Causality ledger

| # | Medium location | Change | Type | Why | Source |
|---|---|---|---|---|---|
| D-1 | VALIDATION §3; ARCH_PROPOSAL §7 | `last_input_ts < decision_ts ≤ fill_ts` replaced by an eight-field event ledger with five assertions | Error | The strict inequality fails a correct run: the 09:34 bar completes at 09:35:00 | ChatGPT audit 2.4; ARCH §2.2 |
| D-2 | SPEC_AUDIT B*-paper | Same-print fills labelled as a separate class and barred from evaluation results | Refine | Paper mode for B fills at the decision's own close | SPY notebook cell 9 — DIRECT |

## E. Time windows

| # | Medium location | Change | Type | Why | Source |
|---|---|---|---|---|---|
| E-1 | Report §7; VALIDATION §9; D-15 | "Sealed window from 2026-01-01" withdrawn. Four labels: published sample; public post-publication; historical implementation check; prospective from the first session after a signed freeze | Error | Medium itself said nothing before the review date is clean | Authors' update with data to 24 Nov 2026 — DIRECT. V§4.1 |
| E-2 | Same | Freeze defined as spec, code, protocol and data contract together; scheduled looks | Gap | Medium's sealed window ran to a "spec-freeze date" only | ARCH §2.4 |

## F. Replication

| # | Medium location | Change | Type | Why | Source |
|---|---|---|---|---|---|
| F-1 | VALIDATION G4; D-12 | Numeric tolerances withdrawn; seven-step reconciliation tree | Error | No basis for the numbers; authors' own vendor runs span about $130k–$620k on the same rules | Data-quality article charts — DIRECT. V§5 |
| F-2 | Report §4 | The article's text range "$226k to $726k" does not match its own chart (about $130k–$620k) | Gap | Medium quoted the text only | Chart images — DIRECT |
| F-3 | Same | Most of the high-low stop vendor spread comes from one vendor's re-download; under the ATR stop a different vendor is the outlier | Gap | Sharpens what "vendor risk" means | Charts — DIRECT |
| F-4 | SOURCE_REGISTER S06, S07 | Neither public ORB notebook is the paper's code; both are TQQQ only; they differ from each other (target default, target test, early closes) | Gap | Medium treated them as one reference | Both notebooks — DIRECT. V§4 |
| F-5 | — | Authors' own update: last year negative for the high-low stop; ten-year Sharpe about 0.7; commission now $0.0035; slippage still not modelled | Gap | Published after Medium's sources; shifts expectations | Substack, 29 Nov 2026 — DIRECT. V§4.1 |

## G. Data and licences

| # | Medium location | Change | Type | Why | Source |
|---|---|---|---|---|---|
| G-1 | D-01 option (b); matrix | Massive Developer removed as a primary source for A. Window is rolling; about 26 Dec 2016 on the review date | Error | Medium's matrix said "from about Dec 2016" yet D-01 offered it for 2016 onward | Massive knowledge-base article — AGENT, spot-checked |
| G-2 | D-13 option (b); matrix | Databento `EQUS.SIP` removed for historical quote checks. Catalogue start 30 June 2025; pre-June-2026 data has known gaps | Error | Medium left the start "not stated" and still proposed it | Databento docs and catalogue — AGENT, spot-checked |
| G-3 | Matrix; unresolved item 4 | Kibot licence read: AI-assisted processing permitted, delivered data kept permanently, aggregate results shareable. Prices updated ($145 for three tickers). Provenance still unknown | Gap | Changes the option set | Kibot licence and order pages — AGENT, spot-checked |
| G-4 | Matrix | FirstRate licence and price read | Gap | — | FirstRate pages — AGENT |
| G-5 | Report §5; ARCH_PROPOSAL §5; D-07 | "Scripts read data, the assistant reads reports" is not treated as compliant by itself. Output tiers O1–O3; trade lists with prices probably remain market data under Alpaca's agreement | Error | The agreement's definition of market data includes derived data | Alpaca Master Agreement, 19 Oct 2026, §1, §9(i), §20(d) — DIRECT. V§10.1 |
| G-6 | Unresolved item 2 | Governing-agreement fork shown from the text (§2(b)); the older Terms and Conditions read in full; paper-only status still open | Gap | — | Both documents — DIRECT |
| G-7 | — | Backtesting by script is "Non-Display Use" and must be within the declared use | Gap | — | Alpaca Master Agreement §1, §6(b) — DIRECT |
| G-8 | — | Alpaca publishes its own MCP server; recommended not to connect it | Gap | In tension with §9(i); also exposes trading | Alpaca docs — AGENT |
| G-9 | Report §5 | "No open 2007–2015 SPY one-minute dataset exists" reworded to "none found in the sources reviewed" | Refine | Cannot prove a negative | ChatGPT audit §4; searches — AGENT |
| G-10 | — | Written vendor clarification added as a gate before any download | Gap | — | ARCH §2.1 |
| G-11 | Report §4 | TQQQ splits listed (five in or after the sample) | Gap | Medium left them unverified | Search results — RELAYED |

## H. Architecture

| # | Medium location | Change | Type | Why | Source |
|---|---|---|---|---|---|
| H-1 | ARCH_PROPOSAL §2 | "Separate OS user … strongest option the docs describe" withdrawn. The docs name a VM; a second OS user is my proposal with conditions | Error | Misattributed | Claude Code docs — AGENT. V§8 |
| H-2 | ARCH_PROPOSAL §5, §6; D-20 | All licensed data, the vendor key and the runner move to a run zone the assistant cannot reach; runner deployed from a reviewed signed tag; allowed dates and candidates enforced there | Error | Same-user storage is a convention; the Bash sandbox does not cover the Keychain or environment by default | Claude Code docs — AGENT |
| H-3 | ARCH_PROPOSAL §6 | `chmod a-w` and JSONL no longer described as immutable; hash chain, signed tags and an external anchor | Error | The owner can undo both | ChatGPT audit §5; ARCH §1.4 |
| H-4 | ARCH_PROPOSAL §3, §4 | Auditor split into a read-only auditor and a separate independent implementer | Error | A role without Bash or write access cannot build or run a second implementation | ChatGPT audit §5 |
| H-5 | ARCH_PROPOSAL §4 | Line-count estimates withdrawn | Error | No basis | ChatGPT audit §5 |
| H-6 | ARCH_PROPOSAL §2 | Hook, subagent, sandbox and data-transmission rows corrected; rows added for managed settings and audit | Refine | Medium understated hooks and overstated subagent scoping | Claude Code docs — AGENT |
| H-7 | — | Threat model added before controls | Gap | Controls had no stated purpose | ARCH §1.1 |

## I. Reddit and the Google summary

| # | Medium location | Change | Type | Why | Source |
|---|---|---|---|---|---|
| I-1 | Report §6; D-17 | Manual-only kept as a temporary default, no longer worded as an established rule. Manual browsing distinguished from systematic collection | Refine | No live policy page could be read | Seven threads and all policy pages refused — AGENT |
| I-2 | Unresolved item 1 | Reddit User Agreement (effective 1 Jul 2026) read through a copy Reddit filed with a state regulator: personal licence; no collection by any means without permission; API needs developer terms. Developer terms not read | Gap | — | New York Attorney General filing — AGENT |
| I-3 | Report §3 | "133 / 68 / 11 / 0" and the "50–60 trades" attribution remain unverified after a second attempt; the LinkedIn and Facebook items are discarded as evidence | Refine | Only a URL slug corroborates the first | AGENT |

## J. Strategy B specifications

| # | Medium location | Change | Type | Why | Source |
|---|---|---|---|---|---|
| J-1 | SPEC_AUDIT B2 | Three volatility windows confirmed: paper 14 returns to t−1; MATLAB 15 to t−1; Python 14 to t−2. Each gets its own spec | Gap | Medium wrote "appears to" | Paper p.15 rendered; notebook cell 7; MATLAB page — DIRECT. V§3 |
| J-2 | SPEC_AUDIT B1; D-10 | VWAP gate confirmed in three public implementations; paper and code versions stay separate; executable specs evaluate both by default | Refine | Medium's condition (re-read the notebook) met | DIRECT |
| J-3 | SPEC_AUDIT shared definitions | Medium's missing-minute rule withdrawn as a silent default; three named options, substitution flagged, strict as registered sensitivity | Error | The brief forbids silent substitution; the code does it implicitly | Notebook cell 7 — DIRECT. SPEC §3.3 |
| J-4 | SPEC_AUDIT | Code behaviours recorded: 13-observation warm-up; 4× size when volatility is undefined; rounding not flooring; $0.35 minimum commission; no slippage; no early-close handling | Gap | Needed for trade-level reconciliation | DIRECT. V§3 |
| J-5 | SPEC_AUDIT B*-paper | Costs follow the paper (commission plus $0.001 slippage, no minimum), not the code | Error | Medium mixed sources | SPY paper p.10 — as cited by Medium; code — DIRECT |
| J-6 | SOURCE_REGISTER S12 | The authors' third SPY implementation adds an overnight-gap trade; outside B0–B2 | Gap | A different strategy | Article page text — DIRECT. V§3.3 |

## K. What did not change

Custom engine; paper and executable specs kept apart; videos are not replications; free is not open; every run is a trial; no universal 50–60 trade rule; CPCV not used; deflated Sharpe as a diagnostic; prompts and hooks are not a security boundary; no broker code; no scraping; no hard-coded model names; the ORB paper's internal inconsistency on TQQQ totals; the absolute-value form of the noise-band formula; Medium's transcript line references.
