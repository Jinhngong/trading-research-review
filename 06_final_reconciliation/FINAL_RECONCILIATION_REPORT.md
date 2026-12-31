# FINAL_RECONCILIATION_REPORT.md

**Final research reconciliation before implementation — executive report and issue register.** Prepared 26 December 2026.

Research and design only. In this pass no project code was written, no backtest was run, no market data was downloaded, no account was opened, no vendor or broker was contacted, no terms were accepted and nothing was bought. The Medium and High files are unchanged.

**Revision 1, 27 December 2026.** Corrected by `FINAL_CORRECTION_ADDENDUM.md`. Changed passages carry a tag from `[C1]` to `[C5]`. The text as issued on 26 December is kept in `as_issued_2026-12-26/`.

**Revision 2, 27 December 2026.** Corrected by `FINAL_CORRECTION_ADDENDUM_R2.md`; tags `[D1]` to `[D4]`. Revision 1 is kept in `revision_1_2026-12-27/`.

**Revision 3, 27 December 2026.** Corrected by `FINAL_CORRECTION_ADDENDUM_R3.md`; tags `[J1]` to `[J4]`. Revision 2 is kept in `revision_2_2026-12-27/`.

**Revision 4, 27 December 2026.** Corrected by `FINAL_CORRECTION_ADDENDUM_R4.md`; tags `[K1]` to `[K4]`. Revision 3 is kept in `revision_3_2026-12-27/`.

**Revision 5, 27 December 2026.** Corrected by `FINAL_CORRECTION_ADDENDUM_R5.md`; tags `[P1]` and `[P2]`. Revision 4 is kept in `revision_4_2026-12-27/`.

**Revision 6, 27 December 2026.** Corrected by `FINAL_CORRECTION_ADDENDUM_R6.md`; tags `[Q1]` to `[Q5]`. Revision 5 is kept in `revision_5_2026-12-27/`.

**Revision 7, 27 December 2026.** Corrected by `FINAL_CORRECTION_ADDENDUM_R7.md`; tags `[U1]` to `[U4]`. Revision 6 is kept in `revision_6_2026-12-27/`.

**Revision 8, 27 December 2026.** Corrected by `FINAL_CORRECTION_ADDENDUM_R8.md`; tags `[Y1]` and `[Y2]`. Revision 7 is kept in `revision_7_2026-12-27/`.

**Revision 9, 28 December 2026.** Corrected by `FINAL_CORRECTION_ADDENDUM_R9.md` after an audit of the whole package; tags `[Z1]`, `[Z2]`, `[Z5]` and `[Z7]`. Revision 8 is kept in `revision_8_2026-12-27/`.

**Revision 10, 28 December 2026.** Changed by `FINAL_CORRECTION_ADDENDUM_R10.md`, which records your approvals G-1 and G-2 and puts into force the gate structure they accept; tags `[AA1]` and `[AA2]`. No trading rule, fixture output or decision status changed. Revision 9 is kept in `revision_9_2026-12-28/`.

**Revision 10.1, 29 December 2026.** Changed by `FINAL_CORRECTION_ADDENDUM_R10_1.md`, after a review of what the synthetic prototype showed; tags `[AB1]`, `[AB2]` and `[AB3]`. No trading rule and no decision status changed, and nothing is approved. Revision 10 is kept in `revision_10_2026-12-28/`.

**Revision 10.1.1, 30 December 2026.** Changed by `FINAL_CORRECTION_ADDENDUM_R10_1_1.md`, after your review of the published revision 10.1; tags `[AC1]` and `[AC2]`. No trading rule and no decision status changed, and nothing is approved. Revision 10.1 is kept in `revision_10_1_2026-12-29/`.

**Revision 10.1.3, 31 December 2026.** Changed by `FINAL_CORRECTION_ADDENDUM_R10_1_3.md`, after the audit of specification version 0.6.2 (`08_independent_audit_v0.6.2/`) and your words "Make the corrections"; tags `[AD1]` to `[AD4]`. No trading rule and no decision status changed, and nothing is approved. Revision 10.1.1 is kept in `revision_10_1_1_2026-12-30/`. Revision 10.1.2 changed the prototype folder only.

---

## 1. Verdict

**The design is not ready for specification freeze. It is ready for synthetic-specification and fixture work only, once you have answered H-06, H-07, H-17 and the structure of H-08. H-09 is needed before the run zone is built, not before specifications or fixtures. Everything that touches real market data remains blocked** by written vendor answers and by your decisions. `[C4]` `[U3]`

**Revision 9 `[Z5]`.** The verdict above stands under the gates in force. An audit of the whole package (`FINAL_CORRECTION_ADDENDUM_R9.md`) found no defect that prevents a parameterised synthetic prototype. It proposes dividing gate S0 so that such a prototype could begin before those answers, with every open decision carried as a labelled setting and no result citable. At revision 9 that proposal was for your review and was not in force; the revision 10 paragraph below records what changed `[AA2]`. There are now eighteen decisions: H-18 is new, and the F-B12 confirmation under H-17 is separate from its two questions `[Z1]`.

**Revision 10 `[AA1]` `[AA2]`.** On 28 December 2026 you gave two approvals, G-1 and G-2 (`FINAL_USER_DECISIONS.md`, "Approvals on record"). G-1 authorises synthetic-only project development. G-2 accepts the division of gate S0, which is therefore in force (`FINAL_VALIDATION_PROTOCOL.md` §1). The second sentence of the verdict is superseded to this extent: a parameterised synthetic prototype may begin once you have reviewed the configuration register (gate S0), without waiting for H-06, H-07, H-17 or the structure of H-08. Those answers, with H-13, H-15, H-16, H-18 and the F-B12 confirmation, are now needed at gate F0, before the specification is frozen. The first sentence stands: the design is not ready for specification freeze, and no H-numbered decision is approved. Everything that touches real market data remains blocked. You reviewed the register the same day and S0 is passed. When revision 10 was issued no project code had been written. A synthetic output, when one exists, is not a research result. From here on the status of each gate is kept in `07_synthetic_prototype/GATE_STATUS.md`.

What this pass settled:
1. The four leverage figures in the High package (4.00×, 3.33×, 1.33×, 1.11×) are arithmetic from maintenance rates. They are not buying power and not legal caps. The scenario is renamed `M-maint-ref` and no result may be called broker-feasible without a broker's written schedule.
2. The 09:35 open is an idealised fill. With bars only, the causally admissible entry price is the 09:36 open, provided the order reads nothing from bar 09:35 `[C1]`. It is a next-bar-open proxy, not the fill a market order would receive `[J1]`. The same applies to Strategy B's half-hour fills, which the High package and the reconciliation review both missed.
3. A fill that lands beyond the stop cannot be "rejected": that would use the fill price to decide whether to trade. It stands, and is closed at a later price, never at the entry print `[C2]`. This departs from both the High package and the review.
4. Costs have one formula per order type, with spread charged once.
5. A container or virtual machine controlled by the same account as the assistant is not an isolation boundary. The minimum is a second standard account that passes eight reachability checks; a separate machine is stronger.
6. No sample-size threshold, no economic hurdle and no cost figure is fixed. Those are yours to set, after a cost feasibility review. Once set, the hurdle is the bar a candidate must meet to be proposed for prospective tracking `[D4]`.

The companion files:

| File | Contents |
|---|---|
| `FINAL_STRATEGY_SPEC_REGISTER.md` | Every paper, author-code and executable spec; equations; timing; fills; costs; fill-ins |
| `FINAL_DATA_AND_LICENCE_DECISION.md` | Free path, optional paid path, vendor comparison, questions to send |
| `FINAL_ARCHITECTURE_AND_THREAT_MODEL.md` | Zones, roles, runner contract, ledgers, audit trail |
| `FINAL_VALIDATION_PROTOCOL.md` | Gates, fixtures, causality tests, reconciliation, statistics, windows |
| `FINAL_USER_DECISIONS.md` | H-01 to H-18 with defaults and exact questions `[J4]` `[K3]` `[P1]` `[P2]` `[U3]`. H-07 was rewritten in revision 6 `[Q1]` and divided into three parts in revision 7 `[U1]` `[U2]`. Revision 8 added the F-B12 row to H-17 `[Y1]`. Revision 9 set it apart as a separate confirmation and added H-18 `[Z1]` `[Z2]` |
| `FINAL_PREIMPLEMENTATION_CHECKLIST.md` | Prerequisites in dependency order |
| `FINAL_CORRECTION_ADDENDUM.md` | Revision 1, 27 December 2026: five corrections, with every revised passage |
| `FINAL_CORRECTION_ADDENDUM_R2.md` | Revision 2, 27 December 2026: four further corrections, a consistency check, and what is still open |
| `FINAL_CORRECTION_ADDENDUM_R3.md` | Revision 3, 27 December 2026: four final corrections, a consistency check, and the decisions still pending |
| `FINAL_CORRECTION_ADDENDUM_R4.md` | Revision 4, 27 December 2026: four narrow corrections, a consistency check, and what still awaits your approval |
| `FINAL_CORRECTION_ADDENDUM_R5.md` | Revision 5, 27 December 2026: the previous-session close rule and the record for a missing opening bar, with fixtures, a consistency check, and the remaining decisions |
| `FINAL_CORRECTION_ADDENDUM_R6.md` | Revision 6, 27 December 2026: the rule for Strategy B's two historical windows when a value is missing, the code files' literal results, the warm-up dates, and one correction to the previous-close rule, with fixtures, a consistency check, and the remaining decisions |
| `FINAL_CORRECTION_ADDENDUM_R7.md` | Revision 7, 27 December 2026: the `B2` volatility window on consecutive sessions, an open position under `W-strict`, account equity after an unpriced session, and the verified index table for the code's first days, with fixtures, a consistency check, and the remaining decisions |
| `FINAL_CORRECTION_ADDENDUM_R8.md` | Revision 8, 27 December 2026: equity in the code files for processed, skipped and absent sessions, with the Python and MATLAB skip tests set apart; and the variance statement for simple returns, with fixtures, a consistency check, and the remaining decisions |
| `FINAL_CORRECTION_ADDENDUM_R9.md` | Revision 9, 28 December 2026: an audit of the whole package; the corrections it justified, with before and after; one decision sheet; a proposed division of gate S0; and a recommendation on implementation readiness |
| `FINAL_CORRECTION_ADDENDUM_R10.md` | Revision 10, 28 December 2026: your approvals G-1 and G-2, word for word; the gate structure they put into force, with before and after; and what gate S0 still needs |
| `FINAL_CORRECTION_ADDENDUM_R10_1.md` | Revision 10.1, 29 December 2026: what the prototype showed. The conflict between SPEC §2.6 and assertion 7, stated and left open; the state of `M-paper`; five reported figures that have no definition; with before and after |
| `FINAL_CORRECTION_ADDENDUM_R10_1_1.md` | Revision 10.1.1, 30 December 2026: what a one-minute bar cannot show in cases 7a to 7c, the exact conditions in every file, and the publication record of revision 10.1; with before and after |
| `FINAL_CORRECTION_ADDENDUM_R10_1_3.md` | Revision 10.1.3, 31 December 2026: the corrections of the audit of specification version 0.6.2. Statements about both papers and the March 2020 halts, labels of this project's own choices, and the text of the gates; two further questions for you; with before and after |
| `FINAL_CHANGELOG.md` | Every substantive change from the High package |

---

## 2. What was read in this pass, and what was not

Evidence labels used throughout the package:

| Label | Meaning |
|---|---|
| DIRECT | I read the page, code cell or rule passage myself in this or an earlier pass |
| AGENT | A research helper read the primary document and returned pinpoints; I spot-checked key passages against the text it saved |
| AUTHOR | A claim made by the strategy's authors |
| INFERENCE | My reasoning from the sources |
| NOT VERIFIED / NOT FOUND | Stated as such |

Inputs: all present. The two papers, both transcripts, the design brief, the nine Medium files, the seven High files, the earlier audit and summary inputs, the reconciliation review and the final prompt.

Re-read directly in this pass:
- Both ORB notebooks' trade logic and the SPY Python notebook's signal and sizing cells, line by line.
- SPY paper pp.6–10, 13, 15, 25 and the FAQ; p.10 rendered as an image to confirm the floor brackets.
- FINRA Rule 4210 paragraphs (a)(17)–(19), (b), (c), (d)(1), (d)(2) and (f)(8).
- Claude Code documentation on sandboxing, sandbox environments, credentials, permissions and security.
- Saved Kibot and FirstRate pages on bar stamps, sessions, adjustment and licence.

Read by a helper and spot-checked by me: Regulation T (12 CFR 220.4 and 220.12), Regulation SHO Rules 201 and 203, the current FINRA interpretations, Regulatory Notices 26-10, 26-11, 09-53 and 09-65, the SEC approval order (Federal Register copy), and broker pages from Schwab, Interactive Brokers and Alpaca.

Not read, and stated as such:
- The SEC order on sec.gov itself (automated access refused); the Federal Register copy was used.
- SEC Rule 15c6-1, so the length of the Regulation T payment period in days is unverified.
- Any broker's margin disclosure statement or customer agreement.
- The ORB paper's private code and the original Interactive Brokers data. The notebooks are later educational implementations on other data.
- Anything on Reddit. The video transcripts have no timecodes and are practitioner claims; the second video concerns futures.
- The statistical-method papers listed in the validation protocol were not re-read.

Correction to an earlier file: the High verification file gives the ORB paper as 23 pages. It has 18. The page pinpoints (p.5, p.8, p.13) were correct.

---

## 3. Issue register

Each issue is given as: what Medium said, what High changed, what the reconciliation review challenged, the primary evidence, the final determination, confidence, impact, and whether your approval is needed.

### Issue 1 — Margin, Regulation T and leverage

| | |
|---|---|
| Medium | Flagged that 4× on TQQQ was probably unobtainable; cited a 2009 notice without re-reading it; left it as your decision |
| High | Read the June 2026 rule change. Introduced `M-rule-min` with 4.00×/3.33× (QQQ, SPY) and 1.33×/1.11× (TQQQ) and recommended it as the headline |
| Review | The name and use overstate what the figures are. They are maintenance-only reference ratios, not caps or buying power. Broker, entity, account type and jurisdiction are unknown |
| Final determination | **The review is right.** Renamed `M-maint-ref`. Detail below |
| Confidence | High on what the texts say. Low on what any particular broker allows, because none has been named or asked |
| Impact | Large for A2; moderate for B2 and for short trades generally |
| Your approval | Yes — H-05 |

The layers, kept separate:

| Layer | What the text says | Evidence | Status of any number |
|---|---|---|---|
| Regulation T, initial margin | 50% for a long margin equity security; 150% for a short sale. All of a day's transactions are combined; additional margin is required only when the day's transactions create or increase a deficiency. There is no intraday or per-trade requirement. Nothing mentions leveraged funds | 12 CFR 220.12(a), (c)(1); 220.4(c)(1). DIRECT passages; rest AGENT | Legal minimum for positions held at the close. A position opened and closed the same day leaves none (INFERENCE) |
| FINRA initial margin | The greater of Regulation T, the maintenance amount, any higher FINRA figure, or $2,000 equity | Rule 4210(b). DIRECT | Legal minimum |
| FINRA maintenance margin | 25% of long market value. Short stock at $5 or more: the greater of $5 a share or 30% | Rule 4210(c)(1), (c)(3). DIRECT | Legal minimum, stated as a percentage |
| Leveraged funds | Requirement scaled by leverage, long capped at 100%, short uncapped: a 3× fund is 75% long and 90% short | FINRA interpretation 4210(c)/13 (page dated 26 Oct 2026). DIRECT passage; table AGENT | Regulator's interpretation, not rule text. Whether the $5 floor also scales: NOT FOUND |
| New intraday regime (effective 4 Jun 2026) | The firm determines an intraday margin deficit: the largest shortfall against maintenance margin after any trade that reduces the margin level that day. The trade is not prohibited. The deficit must be satisfied as promptly as possible, by deposits or an increase in the margin level measured from the end of that day; it stays outstanding up to 15 business days. A customer who makes a practice of not satisfying, with one unmet by the fifth business day, is restricted for 90 days. Deficits up to the lesser of 5% of equity or $1,000 do not count toward that practice | Rule 4210(a)(17)–(19), (d)(2)(A)–(D). DIRECT | No multiple and no "buying power" appears anywhere in the rule text or interpretations (AGENT keyword search) |
| Closing the position the same day | Does not cancel the deficit. The treat-as-start-of-day provision covers only positions open at the start of the day | Rule 4210(d)(2)(B)(iv)b., DIRECT; interpretation, AGENT | — |
| Real-time blocking | Optional. A firm may block trades that would create a deficit, or compute at end of day and call for margin, or both | Regulatory Notice 26-10, p.3; SEC order 91 FR 20733. AGENT | — |
| Old regime, still usable by a firm, by account, until 20 Oct 2027 | Pattern-day-trader designation; $25,000 minimum equity; day-trading buying power of four times the **previous day's** maintenance excess for equities, with no long/short distinction. For a 3× long fund the 2009 notice gives 1.333 times excess. No short example exists | SEC order 91 FR 20732, 20735 ("by account" passage DIRECT); Regulatory Notice 09-53 (1.333 passage DIRECT); deleted rule text, AGENT | Under this regime 4× was a legal limit, on prior-day excess, not on current equity |
| House rules | Firms must set their own requirements and may always ask for more | Rule 4210(d)(1). DIRECT | Unknown until a broker is named |
| Short sales | A broker may not accept a short sale without a borrow or reasonable grounds to believe one is available. After a 10% fall from the prior close, short sales at or below the best bid are barred for the rest of that day and the next. Every short sale needs $2,000 equity | 17 CFR 242.203(b)(1), 242.201(b). DIRECT passages; rest AGENT | Rule facts. Borrow cost and availability: broker-specific, NOT VERIFIED |
| Customers outside the US | No text was found that applies the rule by residence or carves out non-residents. The duty attaches to the member firm carrying the account (INFERENCE). One broker states that its non-US residents are or are not subject depending on which of its entities carries the account | Rule 4210(a)(3), (d)(2)(A), AGENT; Interactive Brokers FAQ, undated, BROKER-SPECIFIC, DIRECT passage | Do not presume US figures for an account carried by a non-US entity |

What the four ratios are:

| Ratio | Derivation | Appears as a multiple in any regulator text? | Class |
|---|---|---|---|
| 4.00× long, ordinary fund | 1 ÷ 25% | Only in the old regime, on prior-day excess | Arithmetic reference under the new regime |
| 3.33× short, ordinary fund | 1 ÷ 30% | No, under either regime | Arithmetic reference; valid only above about $16.67 a share |
| 1.33× long, 3× fund | 1 ÷ 75% | Yes, as 1.333 in the 2009 notice, old regime | Arithmetic reference under the new regime |
| 1.11× short, 3× fund | 1 ÷ 90% | No | Arithmetic reference; an inference by analogy |

None is a legal maximum. None is achievable buying power without a broker's confirmation. Each is the point at which, in an otherwise empty all-cash account at the regulatory minimum rates, a single opening trade would begin to create a deficit.

Broker examples, for illustration only (BROKER-SPECIFIC, AGENT): Schwab displays intraday buying power as maintenance excess ÷ 0.25 and tells customers to recompute for securities with higher requirements (pages dated 6 Jul and 2 Nov 2026). Interactive Brokers migrates accounts individually and issues deficit calls the next business day (undated). Alpaca's documentation states up to 4× intraday and 2× overnight and a two-business-day house term for deficit calls (pages updated Nov–Dec 2026); its table has no row for short leveraged funds. None of these was confirmed with the broker and none is assumed to be yours.

Paper-replication leverage (`M-paper`, 4×) is kept only in the paper specs.

### Issue 2 — ORB execution timing (`E0`, `E1`)

| | |
|---|---|
| Medium | Executable entry at the 09:35 open plus slippage and a latency parameter; sizing from the intended entry price |
| High | Sizing moved to the 09:34 close. `E0` (09:35 open) made the baseline of `A1-exec`; `E1` (09:36 open) a stress case. The event ledger, in the same package, classed the 09:35 open as idealised and barred idealised fills from evaluation |
| Review | Those two statements conflict. Keep `E0` as an optimistic bound; make `E1` a coarse delay stress; reject any trade whose fill is through the stop |
| Evidence | Timing logic; both notebooks take the sixth one-minute bar's open as entry (DIRECT). The paper states entry at the open of the second five-minute candle (p.5, DIRECT) |
| Final determination | `E0` is idealised: the 09:35 open can print before an order based on the 09:34 close exists. It is reported as an idealised reference and never as the promotion result. `E1` is causally admissible and is a next-bar-open proxy: not a latency model and not an estimate of a market order's fill `[J1]`. With bars only, no result is called executable; the pair (`E0`, `E1`) is published with that limitation. Sub-minute modelling needs time-stamped quotes and trades with feed timestamps and a declared delay (`EQ`). `EQ` is a quote-based simulated execution estimate, not an observed fill `[K2]`. Sizing uses the 09:34 close or a decision-time quote and nothing from the fill bar. Planned risk and realised risk are separate fields |
| Fill through the stop | **I do not adopt rejection**, which both the High package and the review proposed. Whether a fill is beyond the stop is known only after the fill; cancelling the trade on that basis removes exactly the worst fills. Instead, as corrected in revision 1 `[C1]` `[C2]` `[C3]`: no order when planned risk is zero or less; no check on the 09:35 close at `E1`, because that close is not available in time (a checked level, `E2`, fills at the 09:37 open); and if a fill lands at or beyond the stop the trade stands and is closed at a later price, never at the entry print. With bars the exit is priced by two conditional scenarios, the next bar's open and an adverse one; neither is called a fill or a bound `[D2]`. The trade is flagged and counted |
| Extension | The same defect exists in Strategy B's executable specs, where the High package filled at the open of the bar stamped at the decision time. B now has `E0` and `E1` too. Neither earlier document raised this |
| Confidence | High |
| Impact | Large for A2, where one minute of drift is a material share of the stop distance |
| Your approval | No for the classification. H-04 decides whether quote data is obtained |

### Issue 3 — Cost accounting

| | |
|---|---|
| Medium | A per-share slippage grid, a latency parameter and a participation cap on fill-bar volume |
| High | Two cost models, `CM-bar` and `CM-quote`; an all-in `s`; a separate stop term; 1¢ central and 2¢ pessimistic |
| Review | 1¢ and 2¢ are stress points, not estimates. Report gross, paper-cost, central and pessimistic side by side. Anchor to quotes or limit the conclusion |
| Evidence | The SPY paper reports about $0.001 average slippage on its own test orders (p.25, AUTHOR, SPY only). The ORB paper assumes none. No independent measurement exists in the material |
| Final determination | One formula per order type (spec register §5). Each order pays exactly one of: entry term, exit term, stop term, or nothing for a limit fill. Spread sits inside those terms and is charged once. With quote fills no spread term is added. Drift between the reference print and the fill is inside the entry term; the minute-scale delay is the entry level, not a cost. Stop slippage replaces, and is never added to, the generic exit term. Commission once per order. Impact is an explicit term, zero at baseline size as a labelled assumption. 1¢ and 2¢ are `S1` and `S2`, provisional. Every table also shows the break-even cost per share |
| Confidence | High on the accounting; none on the level of real costs |
| Impact | Decides whether A2 has anything left |
| Your approval | H-08 for the range; H-04 for anchoring |

### Issue 4 — Strategy A baseline against the authors' notebooks

| | |
|---|---|
| Medium | One paper spec with a minimum stop distance (`R_min`) left undecided and a cap on fill-bar volume in the executable spec |
| High | Read both notebooks. Removed `R_min` and the volume cap. Split the target rule into two paper specs. Showed that the notebooks mirror the stop when the entry is beyond the range |
| Review | Accepts. Asks whether the opening range is built from one-minute or native five-minute bars, and that the notebooks be treated as reconciliation targets, not as the paper's code |
| Evidence (DIRECT, both notebooks) | Opening range from the first five one-minute rows; direction from the fifth row's close against the first row's open; entry at the sixth row's open; stop distance taken as an absolute value, which mirrors the stop; no minimum distance beyond zero; stop on touch; target strictly through in 2025 and on touch in 2026; stop wins a tie; gaps fill at the bar open; exit at the last bar's close; early closes unhandled in 2025 and cleaned in 2026 |
| Final determination | Named specs preserved (spec register §1). Opening range from five one-minute bars by clock time; the notebooks' row-counting is kept only in the notebook specs. The paper names Interactive Brokers as its data source (p.6) and does not state the bar size `[Z7]`, so a comparison against a vendor's native five-minute bar is a reconciliation step, not a spec choice. No mirrored stop outside the notebook specs. No `R_min`. No fill-bar volume in sizing. `R_budget` and `R_stop` are defined once and no document uses a bare "R" |
| Confidence | High on what the notebooks do; the paper's private implementation remains unknown |
| Impact | Moderate; mainly affects replication |
| Your approval | No for the baseline rules. A bar missing in a paper file is H-15 for the opening bars and, since revision 9, H-18 after the entry `[Z7]` |

### Issue 5 — Strategy B, paper against Python and MATLAB

| | |
|---|---|
| Medium | Identified the band-only text against the band-and-VWAP code; proposed separate specs |
| High | Read the notebook cell by cell; separated paper, Python and MATLAB; found three different volatility windows; introduced the missing-minute parameter with substitution as default |
| Review | Accepts. Substitution is what the code does, not what the paper says; for the paper spec it is an implementation assumption. Record the 14 source dates. No silent fallback in the data layer. Define how the executable spec treats the two signal readings |
| Evidence | Paper pp.6, 7, 9, 10, 13, 15 (DIRECT). Python cells 7 and 9 (DIRECT). MATLAB page text (DIRECT, earlier pass) |

Point by point:

| Point | Paper | Python | MATLAB | Final |
|---|---|---|---|---|
| Move | Absolute move from the 09:30 open (p.6) | Same, from the first bar present | Same | Paper form; missing 09:30 bar means no trading (fill-in) |
| Window | Previous 14 days (p.6) | 14 with a minimum of 13, then shifted one day | 14, ignoring missing values | Exactly 14 observations in paper and executable specs; which sessions supply them is `window_rule` (spec register §4.5) `[Z7]` |
| Band anchors | Higher or lower of today's open and yesterday's close (p.7) | Same, with the close reduced by the dividend | Same as Python | Raw close in paper specs; adjusted in code specs |
| Decision clock | HH:00 and HH:30; first position at 10:00 (pp.9, 21) | Minutes from open divisible by 30 | Same | Twelve decisions, 10:00 to 15:30 |
| Stops | Semi-hourly only (p.9), although p.13 says "as soon as" | Sampled | Sampled | Sampled; continuous stops are a new hypothesis |
| VWAP gate on entry | Not stated; VWAP appears only in the trailing stop (p.13) | Required | Required | Two readings, two specs |
| Missing minute | Silent | Older session used, unrecorded | Missing values skipped | Declared parameter; a fill-in for paper specs |
| Daily volatility | 14 returns to `t−1`, divisor 13 (p.15) | 14 returns to `t−2` | 15 returns to `t−1` | Three specs |
| Share rounding | Floor (pp.10, 15) | Round | Round | As each source |
| Undefined volatility | Silent | 4× | 4×, read from the public listing in revision 6 `[U4]` | No trade in paper and executable specs (fill-in) |
| Commission | $0.0035 a share (p.10) | Same with a $0.35 minimum | Same as Python | As each source |
| Slippage | $0.001 a share (p.10) | None | None | As each source |
| Early close | Silent | Not handled | Not handled | Calendar bounds (fill-in) |

Every fill-in is labelled as such in the spec register. The executable specs carry both signal readings as `.text` and `.code` unless you decide otherwise (H-06).

| | |
|---|---|
| Confidence | High on what each source does. The order of operations inside `B1-paper` is my fill-in and is flagged |
| Impact | Moderate |
| Your approval | H-06; H-07 (three parts); H-16; H-17 with its separate F-B12 confirmation; H-18 for the paper files `[Z7]` |

### Issue 6 — Data source and licensing

| | |
|---|---|
| Medium | Alpaca free plan as primary, as your decision; noted its AI clause and deletion duty; no free source for SPY before 2016 |
| High | Read Alpaca's market-data agreement directly; found two possible governing agreements; found one vendor's ten-year window is rolling; found the proposed consolidated quote dataset starts in mid-2025; recommended a one-off archive purchase if you were willing |
| Review | No download yet. Ask Alpaca and the archive vendors in writing. Check institutional access first. Do not treat a training opt-out as a licence |
| Evidence | Alpaca market-data agreement, last updated 19 Oct 2026 (contract, DIRECT); Alpaca documentation pages (DIRECT for the quoted points); Kibot and FirstRate licence and format pages (DIRECT for stamps, sessions, retention; rest AGENT); Massive, Databento, DTN and WRDS pages (AGENT, key passages DIRECT) |
| New in this pass | Alpaca's documentation pages disagree on whether a free or paper-only login may use consolidated history: the FAQ says yes for requests older than 15 minutes; two other pages say only the single-exchange feed, about 2.5% of volume, is available without a subscription. Neither archive vendor names its upstream source or publishes its trade-condition rules. One vendor's AI permission is in its FAQ, not its licence. No dataset at the previously proposed quote vendor starts before May 2018. Institutional TAQ access is restricted by its published terms to academic, non-commercial research |
| Final determination | Full detail in `FINAL_DATA_AND_LICENCE_DECISION.md`. In summary: (1) no source is cleared for use; (2) the cost-free path is Alpaca from 2016, conditional on a written answer to four points, giving Strategy A in full and Strategy B as a partial replication; if the answer is unfavourable, no adequate cost-free source is confirmed; (3) the 2007–2015 SPY history is a separate, optional paid path and **no purchase is recommended** until provenance, bar construction, adjustment and licence are documented in writing; (4) the High recommendation to buy an archive if willing is withdrawn |
| Confidence | Medium. Contract text controls and several points rest on help pages |
| Impact | Blocks all real-data work |
| Your approval | H-01, H-02, H-03, H-04 |

### Issue 7 — Run-zone threat model

| | |
|---|---|
| Medium | A separate operating-system account and key control |
| High | Recommended a virtual machine or container holding the key, data and runner; a second account as the lighter option |
| Review | Accepts isolation; default "dedicated VM/container"; asks for a vendor-approved output tier before results reach the assistant |
| Evidence | Claude Code documentation (DIRECT): the Bash sandbox is not a security boundary; file tools, MCP servers and hooks run outside it; environment variables and the Keychain are not hidden; a session that can reach the network can leak what it can read; container runners execute their arguments |
| Final determination | **Neither a container nor a local virtual machine is a boundary when the account the assistant runs under controls its runtime, image or mounts.** The minimum acceptable run zone is a second standard account passing eight reachability checks; a separate machine is stronger. Releases enter by a signature that needs your presence; manifests are carried by you and validated against an allow-list held in the run zone; outputs leave through a fixed schema at tier O1 by default. Hash chains make tampering evident back to an external anchor and nothing more. The owner can always override; the design makes that deliberate and recorded. Detail in `FINAL_ARCHITECTURE_AND_THREAT_MODEL.md` |
| Roles | The auditor reads; the independent implementer sees spec text only and never the engine, its outputs or its reasoning |
| Confidence | High on the documentation; operating-system statements are untested on your machine |
| Impact | Blocks real-data work; can be built now on synthetic data |
| Your approval | H-09, H-10 |

### Issue 8 — Statistical power and trial accounting

| | |
|---|---|
| Medium | Rejected a 50–60 trade minimum; about 1,240 trades for the ORB effect |
| High | Recomputed as about 1,225 sessions and separated `R_budget` from `R_stop` |
| Review | Illustration only; not a threshold. Classify runs and count them all |
| Final determination | The figure is kept as a labelled illustration with a range of about 1,100 to 1,370. No sample size is required. The minimum effect is your choice, made after the cost feasibility review and before any confirmatory run. Power is then simulated from our own return series with dependence-aware resampling. Roles and limits of each method are tabulated in the validation protocol §8.1; CPCV is not used. Five run classes; every run is counted, with separate counts per class |
| Confidence | High |
| Impact | Sets expectations: a one-to-three-year prospective window is likely to end inconclusive |
| Your approval | H-08 |

### Issue 9 — Historical periods

| | |
|---|---|
| Medium | Stated that no clean holdout exists |
| High | Four windows, W1 to W4, with a signed freeze |
| Review | Accepts |
| Final determination | Unchanged in substance: published-sample replication; publicly reported post-publication period; a single historical implementation check; prospective evaluation from the first session after the freeze record. Interim looks are scheduled, logged and descriptive only. The final horizon is declared in the freeze record. A result may remain inconclusive |
| Confidence | High |
| Your approval | H-08 for the horizon |

### Additional items

| # | Item | Determination |
|---|---|---|
| 10 | Independent implementation | A cross-check, not proof. Blind to the engine; fixtures authored separately; a different tool or a person preferred for the critical execution rules |
| 11 | Output tier O1 | Narrowed to aggregates. Daily returns and equity curves move to O2 until a vendor permits them in writing, because one agreement defines market data to include derived data |
| 12 | Share of Strategy B untested on a 2016 start | About half. The High decisions file said three quarters; that was wrong |
| 13 | TQQQ split dates | Still relayed, not read from the sponsor. To be confirmed before any A2 spec is frozen |
| 14 | "None found" statements | Each means none found in the sources reviewed on the date stated, not that none exists |
| 15 | Videos | Practitioner claims without timecodes. The second concerns futures and supports nothing about the ETF strategies |

---

## 4. Questions for a broker, for you to send if and when you name one

I do not contact brokers. These are drafted for you.

1. Which legal entity will carry my account, and which regulator's margin rules apply to it?
2. Is my account under the FINRA intraday margin standards effective 4 June 2026, or still under the earlier day-trading rules? If the latter, when will it move?
3. For QQQ, SPY and TQQQ, what are your initial and maintenance margin rates, long and short, including any house add-on and any concentration rule?
4. Do you block orders in real time that would create an intraday margin deficit, or compute at end of day and issue a call? If you publish an intraday buying-power figure, how is it calculated for a 3× leveraged fund, long and short?
5. If a deficit arises, by when must it be met, and what restrictions follow if it is not?
6. Is a minimum equity required to trade intraday on margin or to sell short?
7. For short sales of QQQ, SPY and TQQQ: are they normally available to borrow, is a locate needed per order, what are the borrow fees, and how are orders handled when a short-sale price restriction is in force?
8. What are the commissions and regulatory fees per share and per order, including any minimum?

---

## 5. Where this report departs from the reconciliation review

| Point | Review | This report | Why |
|---|---|---|---|
| Fill through the stop | Reject the trade | Trade stands and is closed at a later price, never at the entry print `[C2]` | Rejection uses information from the fill |
| Scope of `E0`/`E1` | Strategy A | Strategy A and B | Same timing defect in B |
| Run zone | VM or container by default | Second standard account at minimum; same-account VM or container is not a boundary | Control of the runtime sits with the assistant's account |
| Institutional data access | Check a named university's library | Left as a question to you, unnamed | I did not look up any institution |
| Everything else in the review | — | Adopted | — |

---

## 6. Source register

Type: O official, A author, B broker or vendor, S secondary. Status as in §2.

| # | Source | URL | Document date | Type | Status |
|---|---|---|---|---|---|
| 1 | ORB paper | <https://papers.ssrn.com/sol3/papers.cfm?abstract_id=4416622> | Version 22 Sep 2025; sample 1 Jan 2016–17 Feb 2023 | A | DIRECT |
| 2 | SPY paper | <https://papers.ssrn.com/sol3/papers.cfm?abstract_id=4824172> | Version 22 Sep 2025; sample May 2007–Apr 2024 | A | DIRECT |
| 3 | ORB notebook, 2025 | <https://concretumgroup.com/backtesting-the-opening-range-breakout-orb-strategy-using-polygon-io/> | Article March 2025 | A | DIRECT (notebook cells) |
| 4 | ORB notebook, 2026 | <https://concretumgroup.com/orb-strategy-backtest-in-python-using-alpaca-10-years-of-free-data/> | 23 Apr 2026, modified 11 May 2026 | A | DIRECT |
| 5 | SPY Python notebook | <https://concretumgroup.com/python-backtesting-beat-the-market-an-effective-intraday-momentum-strategy-for-the-sp500-etf-spy/> | 23 May 2024, modified 29 Oct 2024 | A | DIRECT |
| 6 | SPY MATLAB code | <https://concretumgroup.com/backtesting-riding-intraday-trends-in-us-markets-using-matlab/> | 13 May 2024 | A | DIRECT (page text) |
| 7 | Authors' data-quality article | <https://concretumgroup.com/backtesting-data-quality-can-your-data-provider-be-trusted/> | 12 Apr 2026, modified 24 Apr 2026 | A | DIRECT (earlier pass) |
| 8 | Authors' ORB update | <https://concretumgroup.substack.com/p/opening-range-breakout-on-tqqq-the> | 29 Nov 2026 | A | AGENT |
| 9 | FINRA Rule 4210 | <https://www.finra.org/rules-guidance/rulebooks/finra-rules/4210> | Amendments effective 4 Jun 2026 and 22 Oct 2026 | O | DIRECT for the paragraphs listed in §2 |
| 10 | FINRA interpretations of Rule 4210 | <https://www.finra.org/rules-guidance/guidance/interps-4210> | 26 Oct 2026 | O | AGENT; 4210(c)/13 passage DIRECT |
| 11 | Regulatory Notice 26-10 | <https://www.finra.org/rules-guidance/notices/26-10> | 20 Apr 2026 | O | AGENT |
| 12 | Regulatory Notice 26-11 | <https://www.finra.org/rules-guidance/notices/26-11> | 19 May 2026 | O | AGENT |
| 13 | Regulatory Notice 09-53 | <https://www.finra.org/rules-guidance/notices/09-53> | 31 Aug 2009 | O | AGENT; 1.333 passage DIRECT |
| 14 | SEC approval order, Release 34-105226, 91 FR 20731 | <https://www.finra.org/sites/default/files/2026-04/SR-FINRA-2025-017-91-FR-20731.pdf> | 14 Apr 2026; published 17 Apr 2026 | O | AGENT; "by account" passage DIRECT. The sec.gov copy was not read |
| 15 | FINRA investor page on intraday margin | <https://www.finra.org/investors/insights/intraday-margin-requirements> | 20 Apr 2026 | O | AGENT |
| 16 | Regulation T | <https://www.ecfr.gov/current/title-12/chapter-II/subchapter-A/part-220> | eCFR current to 22 Dec 2026 | O | AGENT; §220.4(c)(1) and §220.12 DIRECT |
| 17 | Regulation SHO Rules 201, 203 | <https://www.ecfr.gov/current/title-17/chapter-II/part-242> | eCFR current to 22 Dec 2026 | O | AGENT; quoted passages DIRECT |
| 18 | Schwab pages on day-trading and intraday buying power | <https://www.schwab.com/learn/story/schwab-changes-rules-around-day-trading>, <https://www.schwab.com/learn/story/understanding-intraday-margin-buying-power> | 6 Jul 2026; 2 Nov 2026 | B | AGENT |
| 19 | Interactive Brokers FAQ pages | <https://www.interactivebrokers.com/support/faq/> (individual articles listed in the helper's register) | Undated; retrieved 26 Dec 2026 | B | AGENT; non-US passage DIRECT |
| 20 | Alpaca margin documentation | <https://docs.alpaca.markets/us/docs/margin-and-short-selling>, <https://docs.alpaca.markets/us/docs/the-intraday-margin-rule> | Updated 9 Dec and 24 Nov 2026 | B | AGENT |
| 21 | Claude Code documentation | See the architecture file §10 | Saved 26 Dec 2026 | O (vendor documentation) | DIRECT |
| 22 | Data vendors | See the data file | — | B | See there |

---

## 7. Limitations

- I am not a lawyer or a licensed adviser. Readings of rules and contracts are research summaries, not legal or investment advice.
- Rule and contract text was read as published on 26 December 2026. Firms are mid-transition between two margin regimes until October 2027.
- No broker and no vendor has confirmed anything in writing.
- Statements about operating-system isolation were not tested on your machine.
- Nothing here estimates whether either strategy is profitable. No data has been examined.
