# Supporting files of the S1 audit, version 0.6.2, in one document

The three reviewers' reports, word for word, except that local folder paths are shortened. The lead's report, `S1_AUDIT_REPORT.md`, corrects some of their conclusions (its section B3) and takes precedence.


---

# FILE: REVIEWER_A_STRATEGY_A.md

# Reviewer A: Strategy A (ORB), source-to-specification audit

Specification version 0.6.2, commit 8c2f53c719df332ccd57b8bbf9f4133a437b57fb. Read-only audit, 30 December 2026.

Short names: "Paper" = SSRN 4416622 (page = PDF page). "NB25" = `notebook_2025_polygon.txt`, "NB26" = `notebook_2026_alpaca.txt` (cells counted from 0). SPEC = `06_final_reconciliation/supporting/FINAL_STRATEGY_SPEC_REGISTER.md`, VAL = `FINAL_VALIDATION_PROTOCOL.md`, DEC = `FINAL_USER_DECISIONS.md` in the same folder. Rule modules (`R-…`, `V-…`, `IC`) are in `07_synthetic_prototype/specs/rules/`.

## 1. Verdict

1. The eight Strategy A files state the paper's trading rules correctly, and the two notebook files reproduce their own notebook without mixing the two. I found no wrong trading rule, and no performance figure given to the wrong variant.
2. Almost every rule the paper does not state is labelled as a fill-in. The material exception is price adjustment (A-01): the paper files say "as-traded prices" as if it were settled, while the paper is silent and its Figure 6 points to split-adjusted TQQQ prices.
3. The bar-open price for a gap through the stop or target is correctly labelled as notebook-derived. The paper's own Figures 3 and 6 were not used as evidence, and they lean the other way (A-02).
4. The executable files add assumptions that can change results. They are stated, but the short-sale default is not tagged as this project's own choice (A-04), and a March 2020 halt probably makes the headline `E1` cell `incomplete` (A-03).
5. Nothing found changes a rule or a computed number. The text corrections are one small batch, after which S1 can be acknowledged from the Strategy A side.

## 2. Source-to-specification evidence table

"Label" is what the specification calls the rule. "Agree" means the specification matches the source, or honestly says the source is silent.

### 2a. Paper files `A1-paper.touch/.through` (QQQ), `A2-paper.touch/.through` (TQQQ)

| Rule | Source | Specification | Label | My class | Agree |
|---|---|---|---|---|---|
| Direction = first 5-minute candle, close against open | Paper p.5 | R-1.1 lines 8-19 | Source | SOURCE-CORRECT | Yes |
| Candle built from one-minute bars 09:30 to 09:34 by clock | Paper p.6 names IB "aggregated data", no bar size | R-0.0 line 15; F-A1 | Fill-in, silence stated | PROVISIONAL FILL-IN | Yes |
| Open = close: no trade | Paper p.5 | R-1.1 | Source | SOURCE-CORRECT | Yes |
| Entry at the open of the second candle = `O[09:35]` | Paper p.5, Fig. 1 | R-1.1; `entry_bar` 09:35 | Source | SOURCE-CORRECT | Yes |
| Stop at the first candle's low (long) or high (short) | Paper p.5 | R-1.1 | Source | SOURCE-CORRECT | Yes |
| Risk per share as a positive distance for shorts | Paper p.5 formula gives a negative number for a short | F-A2 | Fill-in | PROVISIONAL FILL-IN (only workable reading) | Yes |
| Entry at or beyond the stop: no trade | Silent. Notebooks mirror the stop | F-A3 | Fill-in | PROVISIONAL FILL-IN | Yes |
| Target 10 x risk per share, otherwise end of day | Paper p.5, Table 1 | R-1.1; `target_R` 10 | Source | SOURCE-CORRECT | Yes |
| Shares = int[min(0.01A/risk, 4A/P)] | Paper p.5 | R-1.1 | Source; floor stated as a reading (line 50) | SOURCE-CORRECT | Yes |
| $25,000 start, 1% risk, 4x cap, $0.0005 per share traded, no slippage | Paper p.5, Table 1 p.6 | `fixed` block; R-1.1 | Source | SOURCE-CORRECT | Yes |
| Stop tested by touch | Silent. NB25 c4 L293, L314; NB26 c12 | F-A4 | Fill-in | PROVISIONAL FILL-IN | Yes |
| Bar opens beyond the stop: fill at bar open | Text p.8 says capped near -1R; both notebooks use min(stop, open) | F-A5; R-1.1 line 49 | Fill-in | PROVISIONAL FILL-IN | Yes, evidence incomplete (A-02) |
| Target by touch or by trade-through | Silent. NB25 strict, NB26 touch | F-A6, two files | Fill-in | PROVISIONAL FILL-IN | Yes |
| Bar opens beyond the target: fill at bar open | Text p.8 says capped at 10R; both notebooks use max(target, open) | F-A7 | Fill-in | PROVISIONAL FILL-IN | Yes, evidence incomplete (A-02) |
| Stop first when both are in one bar | Silent. Both notebooks | F-A8 | Fill-in | PROVISIONAL FILL-IN | Yes |
| End-of-day price = last regular one-minute close | Paper p.5 "market closure"; both notebooks use the last row | F-A9 | Fill-in | PROVISIONAL FILL-IN | Yes |
| Early closes by calendar | Silent | F-A10 | Fill-in | PROVISIONAL FILL-IN | Yes |
| No minimum stop distance | Silent; none in either notebook | F-A11 | Fill-in | PROVISIONAL FILL-IN | Yes |
| First session traded; scan includes the entry bar | Silent | R-1.1 line 50 | Fill-in | PROVISIONAL FILL-IN | Yes |
| Prices as-traded (unadjusted) | Paper silent; Fig. 6 suggests split-adjusted | R-0.0 line 10; R-1.2 line 7 | **None** | SPECIFICATION DEFECT | **No (A-01)** |
| TQQQ signal from TQQQ's own bars, 4x cap kept | Paper p.10-11; Table 1 lists both instruments | R-1.2 | Source | SOURCE-CORRECT | Yes |
| Sample 1 Jan 2016 to 17 Feb 2023 | Paper p.4 | SPEC line 154 only | Source | SOURCE-CORRECT | Yes, not in the files (A-07) |
| Halts and missing bars | Silent | R-2.5 to R-2.7 | Fill-in, H-11 to H-18 open | USER DECISION REQUIRED | Yes |
| Targets for comparison | Table 2 p.13; text pp.6-11 | SPEC §1.4 | Author's figures | SOURCE-CORRECT | Yes |
| Stop as a share of the 14-day ATR (paper §4, pp.13-15, Figs. 7-8) | Paper's optimised variant | SPEC §0.2 line 84: outside every baseline | Excluded, stated | SOURCE-CORRECT | Yes |

### 2b. Notebook files

| Rule | NB25 | NB26 | Specification | Agree |
|---|---|---|---|---|
| Instrument TQQQ | c2 L25 | c2 L23 | `instrument` | Yes |
| Raw (unadjusted) minute bars | c4 L145 | Alpaca raw | R-0.0 line 10 | Yes (code fact here) |
| Rows 09:30 to 15:59; first five rows, not clock minutes | c4 L101, L242, L258-262 | c12 L19, L40-41 | R-1.3; Reading | Yes |
| Early close | Not handled, later bars kept | c9 removes them | `bars_after_early_close` kept / removed | Yes |
| 5 rows or fewer: day skipped, equity carried | c4 L253 | c12 | IC-05 | Yes |
| First day not traded | c4 L245 | c12 L26 | R-1.3; IC-43 to IC-45 | Yes |
| Stop as an absolute ratio (mirrored when entry is beyond the range) | c4 L266, L268 | c12 L49-51 | R-1.3 | Yes |
| Levels rebuilt from the ratio in doubles | c4 | c12 | R-1.3 line 21; `arithmetic` | Yes |
| Shares floor(min(...)); zero distance gives 0 | c4 L277-281 | c12 L60 | IC-04; R-1.3 | Yes |
| Target | inf (c6 L5) | 10 (c2 L28) | `target_R` inf / 10 | Yes |
| Target test | strict (c4 L294, L315) | touch (c12 L77, L99) | `target_test` | Yes |
| Stop touch; tie to stop; gap at bar open; last row close | c4 L293-331 | c12 | R-1.3 | Yes |
| $0.0005 per share per side | c4 L333 | c12 | `commission_per_share` | Yes |
| Equity compounds on the literal result | c4 L333 | c12 | R-0.3 line 57 | Yes |
| Sharpe: divisor n, root 252 | c4; rate coded as 0 (L198) | no rate term | R-1.3 line 24; V-8.1 line 10 | Yes, incomplete (A-09) |
| Second mode, 5% ATR stop, no target | n/a | c16 | Not mentioned in `A-nb2026` | Partly (A-11) |

**Run by me.** I wrote my own transcription of both notebooks' day loop from their text and compared it with the project's engine on 160 random synthetic data sets (missing rows, early closes, gaps; 40 of them also with bars outside the session): 4,914 trades, 0 differences in equity or shares. For the 2025 file this includes runs with a finite test target. I also wrote the paper files and `E0`/`E1` of the exec files from the rule text (complete bars, paper cost) and compared 6,400 sessions: 0 differences. The project's own fixtures in my copy: 5,919 expected outputs, 0 differ (138 pass; A-Q1 has no expected output). Scripts: `check/nbcheck.py`, `check/nbcheck_ext.py`, `check/papercheck.py`.

### 2c. Executable files `A1-exec`, `A2-exec`

| Rule | Specification | Label | My class | Agree |
|---|---|---|---|---|
| Decision at 09:35:00 on `C[09:34]`; size from that price | R-2.1, R-2.3 | Fill-in | PROVISIONAL FILL-IN | Yes |
| `E0` / `E1` / `E2` = 09:35 / 09:36 / 09:37 opens, called proxies | R-2.2 | Fill-in | PROVISIONAL FILL-IN | Yes |
| Fill at or beyond the stop: out at the next bar's open, adverse case beside it | R-2.3 | Fill-in, IC-93 open | USER DECISION REQUIRED | Yes |
| Target needs a trade through by one tick, filled at the target | R-2.3 | Fill-in | PROVISIONAL FILL-IN (against the strategy) | Yes |
| Margin caps 1/1, QQQ 4.00/3.33, TQQQ 1.33/1.11 | R-3; `margin_scenarios` | Open, H-05 | USER DECISION REQUIRED | Yes (rule text not checked, offline) |
| Cost scenarios | R-5.x | Open, H-08 | USER DECISION REQUIRED | Yes |
| Short sale restricted: no short entry | R-2.3 line 62 | **No fill-in tag, no H-number** | PROVISIONAL FILL-IN | **No (A-04)** |
| Unpriced sessions make a cell `incomplete` | V-8.5 | Open, H-13, H-17 | USER DECISION REQUIRED | Yes |

## 3. Findings, most severe first

| ID | Sev. | Class | Files | Source | Specification | What is wrong or open | Evidence and effect | When |
|---|---|---|---|---|---|---|---|---|
| **A-01** | Medium | SPECIFICATION DEFECT (unlabelled fill-in) | A2-paper.* (A1-paper.* in wording only) | Paper p.6 Table 1 (data source, no word on adjustment); Fig. 6 p.12 | R-0.0 line 10 = SPEC line 41; R-1.2 line 7 = SPEC line 207; absent from F-A1 to F-A11, SPEC §6 and `EVIDENCE_REGISTER.md` rows A1 to A11 | "As-traded (unadjusted)" is stated as a rule with no label. The paper is silent. In Fig. 6 full-size TQQQ stop-outs run past -1R by about 0.05R on average in 2016, 0.03R in 2017, about 0.015R in 2018-19 and one pixel from 2020. QQQ (Fig. 3) shows no such pattern | INFERENCE. A commission of $0.001 a round trip costs that much only if TQQQ's price was a few dollars in 2016, which is the split-adjusted price; as traded it was far higher (from memory). Rough estimate: an as-traded `A2-paper` run ends about 1.2x higher than the paper's (order of 1,800% against 1,484%), from this alone. Unexplained, that would be read as a data or engine problem. Keep the rule or not is the owner's choice; label it a fill-in, record the paper's silence, and name it as a cause in the metric bridge (VAL §4 step 8) | Correct in the pre-S1 batch (wording only) |
| **A-02** | Medium | PROVISIONAL FILL-IN, labelled correctly; evidence statement incomplete | All four paper files | Paper p.8 text and Fig. 3; p.12 Fig. 6 | F-A5, F-A7; R-1.1 line 49; SPEC §6 item 23 (line 1197); DEC line 380 | The files say the paper does not state how it priced a gap. The figures say something. Of about 650 full-size QQQ stop-outs, one goes past about -1.01R; it reaches the axis limit of -2. TQQQ has one at -1.48R, and otherwise only the commission-like excess of A-01. No gain is above 10R in either | Pixel measurement, resolution about 0.017R. INFERENCE: the paper mostly filled at the level. Bar-open fills on one-minute bars would normally leave a scatter of small overshoots, and there is none. One trade per instrument contradicts a pure level fill and the paper's own sentence; its cause is unknown. Direction: F-A5 makes our losses larger than the paper's, F-A7 makes gains larger. Size unknown until R3 counts them (REPORTING_REQUIREMENTS 2.23) | May stay provisional at S1; add the evidence in the same batch. No rule change |
| **A-03** | Medium | LATER-GATE ITEM / USER DECISION REQUIRED (H-11, H-13, H-17) | A1-exec, A2-exec at `E1` | Outside the paper | V-8.5 line 64; SPEC §6 item 25 (line 1199); VAL §10; DEC H-13 | The files say a March 2020 halt might leave `E1` unobservable. It is likely. From memory the 12 March 2020 halt began about 09:35:44: after the decision, before the 09:36 fill bar | NOT VERIFIED (offline). Run by me on synthetic bars of that shape: `E1` gives `execution_unobservable`, the session has no return, and the later session is unpriced through unknown equity. So under the defaults the `E1` cell of W1 has no headline and cannot support a promotion. The paper files and `E0` price the same morning normally, and halts shaped like 9 and 16 March 2020 leave every level priced, so R3 is not affected | R2 check of the halt record; tell the user before H-11, H-13, H-17 are answered |
| **A-04** | Medium | SPECIFICATION DEFECT (unlabelled fill-in); the rule itself is a LATER-GATE ITEM (R4) | A1-exec, A2-exec | Paper trades both sides, p.4 and p.8; silent on restrictions | R-2.3 line 62; A2-exec line 240; CONFIGURATION_REGISTER §3.2 | "No short entry under a short-sale restriction" removes trades. It carries no FILL-IN tag and no H-number, and it is not among the file's open settings. The entry-taken comparison that VAL §5 requires is not built | PROVISIONAL FILL-IN. The US rule restricts the price of a short sale and does not ban it (general knowledge). It matters mostly for TQQQ, after falls of 10% or more. Direction unknown, since it drops shorts on volatile days | Label in the pre-S1 batch; build the comparison before R4 |
| **A-05** | Low | SPECIFICATION DEFECT | Exec files (power text) | Paper p.8 | VAL §8.3 line 425 against SPEC line 245 | VAL calls the 0.13 "gross"; SPEC says it is net of the paper's commission. SPEC is right | DIRECT SOURCE FACT. Effect small | Same batch |
| **A-06** | Low | SPECIFICATION DEFECT (omission) | A-nb2025 | 2025 article page, results table | SPEC §1.4 | The authors publish results for this notebook (final equity $606,941.49, total return 2,327.77%, Sharpe 1.067, maximum drawdown -37.09%, and yearly returns). They are the only direct target for `A-nb2025`, and §1.4 omits them | DIRECT SOURCE FACT. No effect on rules; needed at R3 | Same batch, or F1 step 1 at the latest |
| **A-07** | Low | SPECIFICATION DEFECT (omission) | All A files | Paper p.4; NB25 c2 L25-27; NB26 c2 L23-25 | SPEC line 154 is not extracted; IC §20 line 348 does not list it as left out | No A file or module gives the sample window, or the notebooks' dates (to 21 Feb 2025 and 20 Apr 2026) and vendors | Someone running from the file alone cannot tell which period reproduces the source | Same batch, or before F1 |
| **A-08** | Low | SPECIFICATION DEFECT (conflict in the text) | A-nb2025, A-nb2026 | NB25 c4 L101, L242 | R-0.0 lines 11 and 15 against R-1.3 and the files' Reading | R-0.0 says out-of-session bars are dropped "before anything is computed" and the opening range is "always" by clock. The notebook files count rows, and the 2025 file keeps bars after an early close. No sentence says which wins | Both intentions are clear from the configuration, and the engine follows the file. Risk only for a new implementer | Same batch |
| **A-09** | Low | SPECIFICATION DEFECT (misleads) | A-nb2025 | NB25 c4 L198 | R-1.3 line 24; V-8.1 line 10 | Says the 2025 notebook subtracts a risk-free term. True in form, but the rate is coded 0, so there is no difference in the number | CODE FACT. Avoids a false explanation at R3 | Same batch |
| **A-10** | Low | SPECIFICATION DEFECT (labelling) | Paper files | n/a | `fixed` / `fixed_state` SETTLED | The block puts source facts and fill-ins (`target_test`, `exit_scan_from`) under one label, "a source fact, or a rule an earlier review accepted", without saying which. The table in R-1.1 does separate them | A reader of the block alone could take the target test for a paper fact | Optional in the same batch |
| **A-11** | Low | SPECIFICATION DEFECT (omission) | A-nb2026 | NB26 c16 | R-1.3 "for this stop type" | The notebook runs two modes. The file covers only the high/low stop with 10R and does not say so | Prevents comparing with the wrong curve | Same batch |
| **A-12** | Low | LATER-GATE ITEM (R3) | Paper files | Paper p.8 | R-1.1 line 51; SPEC §6 item 8 | 1,795 "trades" equals my count of sessions in the sample. With "no trade when open = close" and halt mornings, a rule-following run should show fewer | INFERENCE. A mismatch of a few trades is expected and not an error | R3 |
| **A-13** | Low | LATER-GATE ITEM (R4) | Exec files | Paper p.8 footnote 3 | R-1.5 line 9; S1_REVIEW_PACKAGE §3 | `R_budget` is offered for comparison with 0.13 and 0.18. The warning that this fails under other caps is only in the S1 package. No exec run can use the paper's 4/4 cap | Paper against exec mixes cap, delay, cost, target rule and short rule. Split it in the bridge | R4 |

I looked in `AUDIT_MEMO.md`, the `REVIEW_MEMO_*` files, `TRIAGE_LOG.md` and `AUDIT_DISPOSITION.md` only after forming these points, by searching them for the topics of A-01, A-02, A-04 and A-05. None of the four is raised there. The possibility behind A-03, the text of A-12 and part of A-13 are already disclosed by the project.

## 4. The eight questions

**1. First candle and second-candle entry.** Yes. Direction uses `O[09:30]` and `C[09:34]`, the range uses bars 09:30 to 09:34, and the entry is `O[09:35]` (R-1.1 lines 8-19; Paper p.5, Fig. 1). With complete bars this equals the five-minute candle exactly. The paper does not state its bar size, and the file says so (R-0.0 line 15). VAL §4 step 4 compares with a vendor's native five-minute bar.

**2. Long and short risk.** Yes. Long = entry minus candle low, short = candle high minus entry. The paper's printed formula turns negative for a short; F-A2 uses the positive distance and labels it. No trade when the entry is at or beyond the stop is F-A3, a fill-in. The notebooks mirror the stop there, and only the notebook files do so.

**3. Size, 1% risk, 4x cap.** Yes, all match p.5: integer part of the smaller of 1% of equity over risk per share and four times equity over price, on $25,000. My runs agree with the engine.

**4. 10R target; touch and through.** The target is 10 x risk per share (p.5, Table 1). The paper does not say whether touching the level is enough, and the authors' two notebooks disagree (2025 strict, 2026 touch). Two files without a preferred one is justified, provided both results are always shown. The target is rarely reached: about 6 bars in Fig. 3 (QQQ) and about 40 in Fig. 6 (TQQQ), so the choice affects few trades.

**5. Gap-through fills.** Notebook-derived, not a paper fact, and labelled that way (F-A5, F-A7, R-1.1 line 49, SPEC §6 item 23). The paper's text (p.8) says losses are capped at -1R apart from commission and gains at 10R.

- *No cap binding.* A stop filled at its level costs 1R. If the bar opens g dollars beyond, the loss is 1 + g/risk, in either R unit.
- *4x cap binding* (risk per share under 0.25% of price; about 60% of QQQ trades, p.10). The position is smaller than the 1% rule wants. A level stop costs less than one budget R, and a 10x target earns less than 10.
- *Example:* price $100, risk $0.10, 1,000 shares. A level stop is -0.4 budget R but -1.0 stop R. A $0.30 gap is -1.6 budget R but -4.0 stop R. A $1 gap costs 4.4% of equity.
- So "R" must always name its unit. R-1.5 does this. The paper's R is the budget unit (p.8 footnote 3).

The files separate claim from assumption clearly. What they miss is A-02: the figures suggest that the paper mostly filled at the level.

**6. TQQQ and QQQ.** Separated correctly. The A1 and A2 files differ in instrument, in module R-1.2, and in the exec margin caps. TQQQ uses its own bars for the signal. SPEC §1.4 assigns every published figure to the right instrument, including 60% (QQQ) and 10% (TQQQ) for the cap. The only gap is A-01.

**7. The two notebooks.** Reproduced and not mixed; see 2b and the run above. The three differences that matter (target inf or 10, strict or touch, early-close bars kept or removed) are each in the right file. The gaps are descriptive: A-06, A-07, A-08, A-09, A-11.

**8. Distortion by the executable evaluation.** Some assumptions are material. All are stated; one is not labelled as this project's choice.

| Assumption | Direction | Comment |
|---|---|---|
| Entry one minute later (`E1`) | Unknown, can be large | It is a price proxy; the distance from a real fill is unmeasured (stated) |
| Caps 1x, or 3.33 / 1.33 / 1.11 | Smaller positions, lower return and risk | H-05. Under 1x most trades are at the cap, so results describe a full-size position and not a 1% risk rule |
| Costs | Lower | My estimate for base scenario S1: about 0.02 to 0.05R a trade on QQQ and more on low-priced TQQQ, against a published mean of 0.13 and 0.18R. Assumed, not measured |
| Target through by one tick, filled at the target | Slightly lower | Conservative; few trades |
| Fill beyond the stop closed at the next open | Either way | The adverse case is shown beside it; IC-93 open |
| No short under a restriction | Unknown | A-04 |
| One unpriced session removes the headline | Blocks the result, does not bias it | A-03 |

**Special points.** *Fill-ins shown as facts:* A-01 and A-04; A-10 for the block label. *Conditions omitted from the files:* A-07. Starting capital, leverage, commission, slippage, no-trade days and both directions are present. The ATR section is excluded openly (SPEC line 84). *Figures on the wrong variant:* none. SPEC §1.4 also records the paper's own contradictions (675% against 676%, and 671% from the dollar figure).

## 5. Not verified, and limits

- The paper's MATLAB code and Interactive Brokers data are not available. Bar size, price adjustment and gap pricing in the paper remain unknown; A-01 and A-02 are inferences from two charts.
- Figure readings come from the images embedded in the PDF, about 0.017R per pixel. One bar in Fig. 3 is cut off at the axis. Linking a trade number to a date assumes one trade per session. On that assumption the Fig. 3 outlier falls about 13 to 16 March 2020 and the Fig. 6 one about 24 December 2019.
- Halt times, TQQQ's as-traded prices in 2016, its split dates, and the US short-sale rule are from memory. No network was used.
- FINRA margin text, broker terms and vendor behaviour were not checked.
- The authors' notebooks were not executed. No market data was used, so no effect size here is measured. The 1.2x of A-01 is an estimate.
- The session count of 1,795 uses NYSE holidays from general knowledge.
- I read the engine's notebook module in full and the paper and exec path in part, and tested both. I did not review the independent implementation, or missing-bar cases beyond the three halt mornings.


---

# FILE: REVIEWER_B_STRATEGY_B.md

# Reviewer B — Strategy B (Noise Area, SPY): source to specification

Read-only audit of specification version 0.6.2, commit `8c2f53c`. 30 December 2026.

**Paths.** Sources are in `<audit scratch folder>/sources` (`paper_B/ssrn-4824172.pdf`, `code_B/`). Specification files are in `<audit scratch folder>/agent_B/repo`.
"p." is the PDF page of the SPY paper. "R-x l.n" is line n of the module in `07_synthetic_prototype/specs/rules/`. SPEC, VAL and DEC are `FINAL_STRATEGY_SPEC_REGISTER.md`, `FINAL_VALIDATION_PROTOCOL.md` and `FINAL_USER_DECISIONS.md` in `06_final_reconciliation/supporting/`.

---

## 1. Verdict

1. The Strategy B files are faithful to the paper and to both public listings on the formulas, the decision times, sizing, costs, window lengths and the Python/MATLAB differences.
2. One statement about the source is wrong and matters: the files say the paper is silent when price is above the band but below VWAP, while the paper's own worked example (Figure 5(b), p.13) shows that state at 13:30 and no new position, so `B1-paper` as written cannot reproduce the paper's example day.
3. That sentence, and the same premise in the text of your decision H-06, should be corrected before S1; which rule is evaluated stays your decision at F0.
4. A second point belongs before R3: the paper's "Trades" are almost certainly orders, not round trips, so the planned comparison with 7,668 would be off by a factor of two.
5. The other findings are labels or small omissions; none changes a formula.

---

## 2. Source-to-specification evidence table

"Label" is what the specification calls the rule. Agreement is between specification and source.

### 2.1 Paper files (`B0-paper`, `B1-paper`, `B2-paper`) and shared definitions

| # | Rule | Source | Specification | Label there | My class | Agrees |
|---|---|---|---|---|---|---|
| 1 | Move = absolute value of close at HH:MM over the 09:30 open, less 1 | p.6 step 1 | R-4.1 l.9 | Source | SOURCE-CORRECT | Yes |
| 2 | Average move = mean over days t−1 to t−14, same minute | p.6 step 2 (sum from i=1, factor 1/14) | R-4.1 l.10; `window: 14` | Source | SOURCE-CORRECT | Yes. Today is excluded |
| 3 | Upper band = max(open, previous close) × (1 + σ); lower = min(...) × (1 − σ) | p.7 steps 3–4 and gap text | R-4.1 l.11–12 | Source | SOURCE-CORRECT | Yes |
| 4 | Band multiplier VM = 1 | pp.21–22, 36 | Not named; the formula has no multiplier | — | SOURCE-CORRECT | Yes, same formula |
| 5 | Close "at HH:MM" = close of the bar that ends at HH:MM | p.7 writes the last close as 16:00, so the paper's stamps mark the end of a bar (INFERENCE) | R-4.1 l.15 | Source | SOURCE-CORRECT | Yes |
| 6 | VWAP from market hours only | p.13 footnote 2 | R-4.1 l.21 | Source | SOURCE-CORRECT | Yes |
| 7 | VWAP on typical price (H+L+C)/3 | Not in the paper (it points to its ref. [5]); both listings | R-4.1 l.13, 21; F-B8 | Fill-in | PROVISIONAL FILL-IN | Yes, honestly labelled |
| 8 | Twelve decisions, 10:00 to 15:30 | p.9 (HH:00 and HH:30), p.21 (first at 10:00) | R-4.1 l.14, 23 | Source | SOURCE-CORRECT | Yes |
| 9 | `B0` entry: long above, short below | p.9 | R-4.2 l.7–11 | Source | SOURCE-CORRECT | Yes |
| 10 | `B0` leaves only by crossing the opposite band, then reverses; else to the close | p.9 | R-4.2 l.9–11 | Source | SOURCE-CORRECT | Yes |
| 11 | `B1`/`B2` stop = max(UB, VWAP) for a long, min(LB, VWAP) for a short | p.13 formulas | R-4.2 l.22 | Source | SOURCE-CORRECT | Yes |
| 12 | Stops tested only at half hours | p.9 last sentence of the exit paragraph; pp.12–13 exits at 14:00 and 13:00 | R-4.1 l.24 | Source, with the p.13 wording named | SOURCE-CORRECT | Yes. See B-06 |
| 13 | `B1`/`B2` entry on the band alone, also when price is below VWAP | Text pp.9 and 36: band only. **Figure 5(b), p.13: no entry in that state at 13:30** | R-4.2 l.20–28; `position_rule` SETTLED | Source; "the paper does not say" | SPECIFICATION DEFECT, USER DECISION REQUIRED (H-06) | **No.** B-01 |
| 14 | Exit first; no same-direction re-entry at that decision | Not in the text. Figure 5(b) at 13:00 agrees | R-4.2 l.24–28; F-B4 | Fill-in | PROVISIONAL FILL-IN | Yes, supported by the figure |
| 15 | Equality gives no signal; an open position is kept in the paper files | Text: "above", "below", "crosses". Listings: strict | R-4.1 l.22; F-B3 | Fill-in | PROVISIONAL FILL-IN | Yes |
| 16 | A reversal is two orders | p.9 says one closes and one opens; order count from the listings | R-4.4 F-B6 | Fill-in | SOURCE-CORRECT | Yes |
| 17 | Fill at the close of the decision bar | Not stated in the paper. Both listings do it. p.25 measures against the open of minute HH:MM | `fixed.fill` SETTLED (B0/B1/B2-paper l.28); R-4.4 l.17 | Settled | CODE-CORRECT, wrong label | **Label no.** B-03 |
| 18 | Final exit at the close | p.9, Figure 2 caption | R-4.1 l.16 | Source | SOURCE-CORRECT | Yes |
| 19 | Shares `floor(A / open)`, 100% of equity | p.10, floor brackets seen on the page image | R-4.3 l.9 | Source | SOURCE-CORRECT | Yes |
| 20 | `B2` shares with min(4, 2%/σd) | p.15 | R-4.3 l.11 | Source | SOURCE-CORRECT | Yes |
| 21 | σd: 14 returns t−1 to t−14, divisor 13 | p.15 | R-4.3 l.11; R-4.9 l.13 | Source | SOURCE-CORRECT | Yes |
| 22 | Daily return = close over previous close | `ret` is not defined on p.15 | R-4.9 l.21 | Disclosed as undefined | PROVISIONAL FILL-IN | Yes |
| 23 | Starting capital $100,000; commission $0.0035; slippage $0.001 a share | p.10 | `fixed`, l.25–27 | Source | SOURCE-CORRECT | Yes |
| 24 | Lower commission tier on about 20% of days | p.24 | SPEC l.579 and §6 item 23 only; not in any B file or module | Missing from the files | SPECIFICATION DEFECT (Low) | **Omitted.** B-05 |
| 25 | Previous close without a dividend step | The paper never mentions dividends | R-4.1 l.19, R-4.8 l.13; `previous_close: raw` SETTLED | "Paper: raw" | PROVISIONAL FILL-IN | **Label no.** B-04 |
| 26 | Which bar is the previous close, and gaps in it | p.7 writes 16:00 | R-4.8; F-B9 | Fill-in, H-16 | PROVISIONAL FILL-IN | Yes |
| 27 | Missing value in the 14-day window | Paper silent | R-4.5; F-B2, F-B11 | Fill-in, H-07 | USER DECISION REQUIRED | Yes, honest |
| 28 | Missing close in the volatility window | Paper silent | R-4.9; F-B10, F-B5 | Fill-in, H-07(b) | USER DECISION REQUIRED | Yes, honest |
| 29 | Missing 09:30 bar; bar missing later in the day | Paper silent | F-B1, F-BX2, F-BX4 | Fill-in, H-15, H-18 | USER DECISION REQUIRED | Yes, honest |
| 30 | Early close: exchange calendar | Paper silent | R-4.4 l.18; F-B7 | Fill-in | PROVISIONAL FILL-IN | Yes, honest |
| 31 | Equity after an unpriced session | Paper silent | R-0.3; F-X1 | Fill-in, H-17 | USER DECISION REQUIRED | Yes, honest |
| 32 | Sample May 2007 to April 2024, IQFeed | p.6 | SPEC l.577 | Source | SOURCE-CORRECT | Yes |

### 2.2 Code files

| # | Rule | Source | Specification | Label there | My class | Agrees |
|---|---|---|---|---|---|---|
| 33 | Signal: beyond band **and** VWAP, else flat, strict | Both listings | R-4.2 l.13–16 | Code | CODE-CORRECT | Yes |
| 34 | Decision rows: minute count divisible by 30 (bars 09:59 to 15:59); 15:59 has no effect | Both | R-4.10 l.57, 67 | Code | CODE-CORRECT | Yes |
| 35 | One-row lag, so the fill is the decision bar's own close | Both | R-4.10 l.59–65 | Code | CODE-CORRECT | Yes |
| 36 | Orders = sum of absolute position changes; a reversal is 2 | Both | R-4.10 l.61, 68 | Code | CODE-CORRECT | Yes |
| 37 | Commission max($0.35, $0.0035 × shares) an order; no slippage; no tier | Both | R-4.4 l.14–15; SPEC l.579 | Code | CODE-CORRECT | Yes |
| 38 | Previous close less the dividend on the ex-date | Both | R-4.8 l.13 | Code | CODE-CORRECT | Yes |
| 39 | 14 rows, 13 accepted on the first tradable day | Python `min_periods=13`; MATLAB `movmean`, first 13 blanked | R-4.4 l.9; R-4.10 l.15, 34 | Code | CODE-CORRECT | Yes |
| 40 | Python volatility: 14 returns t−2 to t−15, divisor 13 | Python | R-4.3 l.13; R-4.9 l.15 | Code | CODE-CORRECT | Yes |
| 41 | MATLAB volatility: 15 returns t−1 to t−15, divisor 14 | MATLAB | R-4.3 l.12; R-4.9 l.14 | Code | CODE-CORRECT | Yes |
| 42 | Undefined volatility gives 4×; on a complete file only on days 15 and 16 | Both | R-4.10 l.17, 32–36 | Code | CODE-CORRECT | Yes. I recomputed the 17-day table |
| 43 | Shares by `round`, not `floor` | Both | R-4.3 l.10, 12, 13 | Code | CODE-CORRECT | Yes |
| 44 | Day skipped: Python if all rows lack σ, MATLAB if the first row does | Both | R-4.10 l.18, 81–94 | Code | CODE-CORRECT | Yes |
| 45 | Bars after 13:00 on a half day are kept | Both filter by clock only | R-4.4 l.18; R-4.10 l.135 | Code | CODE-CORRECT | Yes |
| 46 | `B1-code` = the listing with `full_notional` | Both listings hold the branch; MATLAB comment calls it the paper's initial version | R-4.2 l.18 | Code | CODE-CORRECT | Yes |

### 2.3 Executable files

| # | Rule | Source | Specification | Label there | My class | Agrees |
|---|---|---|---|---|---|---|
| 47 | `.text` = `B1-paper` entry and raw close; `.code` = band-and-VWAP entry and dividend step | As rows 13, 25, 33, 38 | R-4.6 l.8–9; both follow `signal_reading` | Open, H-06 | USER DECISION REQUIRED | Yes, but the premise needs B-01 |
| 48 | Fill at the open one minute after the decision | Not from the paper | R-4.6 l.29–32 | "proxy, not a fill" | PROVISIONAL FILL-IN | Yes, honest |
| 49 | Cost grid, broker margin cap | Not from the paper | SPEC §3, §5 | H-05, H-08 | USER DECISION REQUIRED | Yes, honest |

---

## 3. Findings, most severe first

### B-01 — The paper does show what happens above the band and below VWAP, and it is not what `B1-paper` does

| Field | |
|---|---|
| Files | `B1-paper`, `B2-paper`, `B1-exec.text`, `B2-exec.text` |
| Source | Figure 5(b), p.13, 20 January 2022, with the p.13 text on that example (exit at 13:00, break-even) |
| Specification | R-4.2 l.28 (= SPEC l.625): "The paper does not say what happens". R-4.4 F-B4 row (= SPEC l.663). DEC H-06, l.165 and l.168. `schemas/EVIDENCE_REGISTER.md` l.40 |
| Severity | **High** for what the file claims to be. The effect on results is probably small |
| Class | SPECIFICATION DEFECT (the statement about the source). USER DECISION REQUIRED (which rule, H-06) |
| When | Correct the statement **before S1**. The choice of rule may stay provisional until F0 |

**What the figure shows.** My readings, from the figure enlarged six times (error about $0.05 to $0.10):

| Time | SPY | Upper band | VWAP | State | Chart |
|---|---|---|---|---|---|
| 13:00 | 456.6 | 455.35 | 456.74 | Above band, below VWAP | Long closed |
| 13:30 | 455.55 | 455.23 | 456.65 | **Above band, below VWAP** | **No order** |
| 14:00 | 455.3 | 455.3 | 456.57 | On the band, below VWAP | No order |

The chart has one buy marker (10:00), one sell marker (13:00) and a day return of 0%.

**What `B1-paper` would do.** Flat at 13:30 and above the band: it buys at about 455.55. At 14:00 the stop test fails and it sells at about 455.3. The day would show four orders and about −0.06%, not two orders and 0%. The project's own fixture B-5 confirms this behaviour: six trades on such a day, against none under the code rule. I ran it: 141 expected outputs in five B fixtures, 0 differ.

**What it proves, and what it does not.**
- DIRECT SOURCE FACT: at 13:30 on that day the paper's chart has no entry in this state.
- It supports the half of F-B4 that forbids re-entry at the same decision (13:00).
- It contradicts the consequence that the file states next, that the position "alternates between long and flat every half hour".
- It does not prove the code's rule. Two rules fit the chart: entry only beyond band **and** VWAP, as in both listings, or no new entry until price has been back inside the area. One day cannot separate them.
- Against it: the text describes entry by the band alone (p.9 for the base version, p.36 in general terms). So text and figure do not agree, and that is what the file should say.

**Why it matters for H-06.** DEC tells you that choosing one reading "requires choosing without evidence". There is evidence, and you should have it when you answer. I do not say which answer to give.

**Effect.** More orders than the paper made, so more cost; the sign of the gross result is unknown. In my own random-walk test (no market data, 5,900 days) the state occurred at about one decision in 90, and the band-only rule made 2% to 3% more orders than the code rule. Real markets can differ.

**Correction needed.** Replace "the paper does not say" in the places above with the evidence from p.9, p.36 and Figure 5(b), and say in H-06 that the figure is evidence against the band-only reading. No rule, fixture or program has to change for S1.

### B-02 — The replication target "7,668 trades" is probably a count of orders, not of round trips

| Field | |
|---|---|
| Files | All B paper and code files, through SPEC §4.7 |
| Source | Table 4, p.16 (5,494 and 7,668 trades; 1.3 and 1.8 a day). Tables 5 and 6, pp.19–21: 2,620 "traded days" (p.20). Both listings: `trades_count` adds position changes |
| Specification | SPEC l.788–797 (§4.7); `reports/REPORTING_REQUIREMENTS.md` row 2.7 |
| Severity | Medium |
| Class | SPECIFICATION DEFECT in a replication target; LATER-GATE ITEM |
| When | May wait. Needed before R3 (at F1 step 1, with the report outputs) |
| Evidence | INFERENCE, strong |

The register names one uncertainty: how a reversal was counted. The larger one is missing: whether a "trade" is an order or a round trip.
- `B0` can leave a position only by reversing or at the close. 5,494 over 2,620 traded days is 2.10 a day. As orders, that is one entry and one exit, with a reversal on about 1 day in 20. As round trips, it would need more than one full crossing of the whole area on an average day.
- My random-walk test gives 2.10 to 2.14 orders a traded day for `B0`, and trading on 62% to 70% of days (paper: about 61%).
- The average profit per share in Table 4 ($0.10 and $0.09) fits the paper's total returns if there were about half as many round trips as "trades". This is a rough check.

**Effect.** The rows of the program's `trades` output are round trips. Beside 7,668 a correct replication would show about half and look wrong. Also, the two entry rules differ by only 2% to 3% in orders in my test, less than a change of data vendor may cause. So the count is a weak test of "what the authors ran". Figure 5(b) is a stronger one.

**Correction needed.** Name both units in §4.7 and in row 2.7, and report orders beside round trips.

### B-03 — The fill price in the paper files is labelled as settled, and the paper does not state it

| Field | |
|---|---|
| Files | `B0-paper`, `B1-paper`, `B2-paper` |
| Source | The paper gives no fill price for the backtest. p.25 measures real orders, sent just before minute HH:MM, against the **open** of that minute. Both listings fill at the decision bar's own close |
| Specification | `fixed.fill`, l.28 of each file, `fixed_state: SETTLED`. R-4.4 l.17. Not among the F-B fill-ins and not in the evidence register |
| Severity | Low |
| Class | SPECIFICATION DEFECT (label) |
| When | Before S1, together with B-01: one row in the fill-in list |
| Evidence | CODE FACT, presented as a paper rule |

Effect: usually a cent or less an order, in no fixed direction. It is a fair choice; it needs the label "from the code".

### B-04 — "SETTLED" is defined as a source fact or an accepted rule, and three entries are neither

| Field | |
|---|---|
| Files | `B0-paper`, `B1-paper`, `B2-paper` |
| Specification | Definition: `CONFIGURATION_REGISTER.md` §2, and the closing sentence of "Open settings" in each file. Entries: `fill` (B-03), `position_rule` in `B1-paper` and `B2-paper`, `previous_close: raw` |
| Source | p.7 uses the 16:00 close and the paper never mentions dividends. Both listings subtract them. For `position_rule` see B-01 |
| Severity | Low |
| Class | SPECIFICATION DEFECT (label) |
| When | Before S1, in the same batch |

- DEC, "Not decisions", is the list the definition points to. It holds none of the three.
- In the `-exec.text` files the same `position_rule` and `previous_close` are marked as following the open setting `signal_reading` (H-06). In the paper files they are marked as closed. One rule should not have two labels.
- Effect of the raw close: bands on about four ex-dividend days a year. Small.

### B-05 — The paper's lower commission tier is missing from the file that it affects

| Field | |
|---|---|
| Files | `B2-paper` |
| Source | p.24: on about 20% of days the backtest paid less, because the trailing month passed 300,000 shares ($0.0020 is the example given) |
| Specification | `commission_per_share: 0.0035`, SETTLED; R-4.4 l.14. The tier is named only in SPEC l.579 and §6 item 23, which no rule module carries |
| Severity | Low |
| Class | SPECIFICATION DEFECT (omission in the file). The rule itself cannot be rebuilt from the paper |
| When | One sentence before S1, or at R3 as a replication note |

INFERENCE: the tier can matter only for `B2`. A `B1` account below $0.5 million does not reach 300,000 shares a month. With a flat rate, `B2-paper` pays slightly too much. My estimate is about 1% to 2% of final equity: some 20 to 40 points on a total return of 1,985%.

### B-06 — The half-hour stop is stated as fact; the evidence for it is not listed

Low. SOURCE-CORRECT. May stay as it is at S1. R-4.1 l.24 is right and names the contrary wording. It would be stronger with Figure 5(b): price falls through VWAP about four minutes before 13:00 and the sale is at 13:00. See question 12.

### Not findings

- MATLAB's explanatory fragment uses the unlagged signal: disclosed (R-4.10 l.70).
- Ties exactly on VWAP (IC-71): disclosed as a conflict for you.
- The multiplier VM: equal to 1 in the paper, so nothing is lost.
- The Python notebook and the printed Python listing have the same trading cells. They differ in comments and in the statistics cell, where the notebook's exponent leaves out days without a return. R-4.10 l.75 already names that difference for the printed fragment. It touches no trade.

---

## 4. The twelve questions

**1. Noise Area and the previous 14 sessions.** Right. R-4.1 l.9–10 is p.6, steps 1 and 2. The sum runs from yesterday back to 14 days ago; today is not in it. "Sessions" for the paper's "days" is the natural reading. What to do when one of the 14 lacks a value is not in the paper and is labelled as a fill-in (F-B2, H-07).

**2. Bands, gap adjustment, VWAP.** Right. R-4.1 l.11–12 is p.7, steps 3 and 4. After a gap down the upper band starts from yesterday's close; after a gap up the lower one does. VWAP is not defined in the paper beyond "market hours only" (p.13, footnote 2). The typical price comes from the code and is labelled so (F-B8). The raw previous close is a reading of silence (B-04).

**3. Schedule.** Right. p.9 limits trading to HH:00 and HH:30; p.21 gives 10:00 as the first position. The last useful decision is 15:30, because all positions close at 16:00. The code also reads a signal at 15:59, with no effect; R-4.10 l.67 says so.

**4. `B0`, `B1`, `B2`.**

| | Stop | Size | Paper |
|---|---|---|---|
| `B0` | Opposite band, then reverse | 100% | pp.9–11, Table 1 |
| `B1` | Current band or VWAP, whichever is tighter | 100% | pp.12–14, Table 2 |
| `B2` | As `B1` | 2% target, at most 4× | pp.14–15, Table 3 |

All three are separated correctly. Neither public listing contains `B0`; the files do not claim one.

**5. Paper rules against code.** R-4.4 is right row by row: entry condition, 13 observations on the first day, rounding, commission minimum, no slippage, dividend step, volatility window, handling of undefined volatility. The one weak row is the entry condition: "paper: band only" rests on the text and leaves out Figure 5(b) (B-01).

**6. Equality.** The paper says "above", "below" and "crosses" and does not discuss ties. Strict tests are a fill-in (F-B3) that follows the code. The different effects on an open position are stated correctly (R-4.1 l.22; R-4.4 l.19): code closes, `B0-paper` and `B1-paper` hold. The remaining conflict, IC-71, is disclosed. Exact ties with VWAP should be very rare.

**7. Reversals, exits, re-entry.**

| Point | Origin |
|---|---|
| `B0` reverses at the opposite band | Paper, p.9 |
| `B1` closes at max(UB, VWAP) or min(LB, VWAP) | Paper, p.13 |
| Stop test before entry test | Fill-in F-B4 |
| No same-direction re-entry at the same decision | Fill-in F-B4; Figure 5(b) at 13:00 agrees |
| Re-entry at the **next** decision while still beyond VWAP | Fill-in F-B4; **Figure 5(b) at 13:30 disagrees** |
| `B1` can close a long and open a short at one decision | Follows from the two rules; the code does the same |
| Strict tests, typical price, reversal as two commissions | Fill-ins F-B3, F-B8, F-B6 |
| Fill at the decision bar's close | From the code; **not labelled** (B-03) |

The no-re-entry clause can matter only in the state "beyond the band, not beyond VWAP". In every other case a closed long is already below the band. So the whole of F-B4 comes down to the question that Figure 5(b) shows.

**8. Volatility sizing.** Right. 2% target, cap 4, 14 returns t−1 to t−14, their mean, divisor 13, `floor` (p.15). The paper does not define the daily return; R-4.9 l.21 says so.

**9. Python against MATLAB.** I compared the listings line by line with R-4.10.

| Point | Python | MATLAB | In the specification |
|---|---|---|---|
| Volatility returns | 14, t−2 to t−15 | 15, t−1 to t−15 | Yes |
| Divisor | 13 | 14 | Yes |
| First volatility | Day 17 | Day 17 | Yes |
| Undefined volatility | Explicit test, 4× | `min` ignores it, 4× | Yes |
| Day skipped | All rows lack σ | First row lacks σ | Yes |
| Band window | At least 13 values | First 13 blanked, gaps ignored | Yes |
| Rounding at an exact half | To even | Away from zero | Yes, marked not verified |
| Two dividends on one date | Duplicates the bars | The last one wins | No; needs a data error |
| Missing benchmark day | Would stop with an error | Guarded | Named as untraced (l.71); no effect on trades |

Signal, lag, fills, order count and commission are the same in both.

**10. Dividends, gaps, early closes, warm-up.** Represented correctly.
- Dividends: code files subtract them, paper files do not; label issue in B-04.
- Missing bars and closes: the paper is silent, the code takes the next older row without a record; both are stated.
- Early closes: calendar rule in paper files; code files keep the bars after 13:00.
- Warm-up: 14 sessions for the band, 15 closes for `B2-paper`, 16 sessions for the code. My count agrees with the 17-day table. The paper does not say whether its first trade came in May 2007 or after a warm-up; SPEC §6 item 17 says so.
- One consequence to know: under the provisional settings one unrecovered gap can leave many later sessions without a return. It is disclosed (H-07, H-13, H-17) and is your decision.

**11. Performance figures.** All figures in SPEC §4.7 are attributed to the right version (Tables 1 to 4, pp.11–16). The figures for longer samples in the question section (p.31: 1.35; p.40: 7,964 trades) are correctly kept out. The Python page's figures (79.0%, 2.42) are correctly tied to `B2-code-py` and its short sample. The open point is the unit of "Trades" (B-02).

**12. The half-hour stop.**

| Page | Passage (paraphrase) | Points to |
|---|---|---|
| 2 | Dynamic trailing stops | Neutral |
| 9 | Trading only at HH:00 and HH:30 | Half hour |
| 9 | Stops, too, can be triggered only at half hours | **Half hour, explicit** |
| 9, Fig. 2 | Entry at 10:30 although price had left the area minutes before | Half hour |
| 12 | Upper-band stop closes at 14:00 | Half hour |
| 13 | Closed "as soon as" price crosses the band or VWAP | Continuous |
| 13 | Stop formulas indexed by HH:MM | Neutral |
| 13, Fig. 5(b) | VWAP is crossed about four minutes before 13:00; sale at 13:00 | **Half hour** |
| 34 | The authors' live, modified version updates at high frequency | Another strategy |
| Code | Position changes only on 30-minute rows, in both listings | Half hour |

*Conclusion.* The half-hour reading is well supported. The explicit sentence stands in the section on the base version (p.9), so its use for `B1` rests on that sentence, the example and the code together. The specification states it plainly and names the "as soon as" wording. That is honest, and I would not call it a mere assumption. Continuous stops are listed as a different strategy that needs its own registration (SPEC l.84), which is right.

*The other reading.* More and earlier exits, more orders and cost, a lower share of winning days, smaller worst losses, and more false exits. The direction of the net result cannot be told without data.

---

## 5. Not verified, and limits

- **Nothing was run on market data.** Whether the paper's tables can be reproduced under any reading is unknown.
- **Figure 5(b) was read by measuring pixels** of the embedded image. The 13:30 state is clear: about $0.30 above the band and $1.10 below VWAP. The 14:00 position against the band is too close to call. It is one day.
- **B-02 is an inference.** The random-walk test (`<audit scratch folder>/agent_B/work/sim.py`) has simple assumptions: no drift, five volatility levels, invented volume. Its counts are not estimates for SPY. The number of sessions in the sample, about 4,280, is my approximation.
- The effect sizes in B-03 to B-05 are estimates by hand.
- The authors' code was read, not run. The behaviour of MATLAB and pandas on missing values is from the text of the listings and general knowledge.
- I read the printed listings as saved in the source folder and did not check them against the live pages. The authors' third Python version and their earlier paper on VWAP (ref. [5]) were not in the folder.
- Pages 17–23, 26, 31–41 and 43 were viewed as small images and read in the text layer; the formula and example pages 6–16 were viewed at full size.
- Of the synthetic tests I ran five B fixtures in my own copy. I did not repeat the full test programme.
- One command of mine wrote an empty scratch file to `/tmp`, outside my folder. I deleted it at once. Nothing in the repository copy's specification files, the sources or `<home folder>` was changed.


---

# FILE: REVIEWER_C_EXECUTION_AND_VALIDATION.md

# Reviewer C: execution, assumptions and validation audit

Specification version 0.6.2, 19 files, baseline 8c2f53c. Read-only. Synthetic data only. Short names: SPEC, VAL, DEC, DATA = `06_final_reconciliation/supporting/FINAL_STRATEGY_SPEC_REGISTER.md`, `FINAL_VALIDATION_PROTOCOL.md`, `FINAL_USER_DECISIONS.md`, `FINAL_DATA_AND_LICENCE_DECISION.md`; REP = `07_synthetic_prototype/reports/REPORTING_REQUIREMENTS.md`; IC = `07_synthetic_prototype/specs/rules/IC_IMPLEMENTATION_CONVENTIONS.md`; "l." = line number.

## 1. Verdict

I found no Critical defect and no trading rule that contradicts its source. `E1` and `E2` use no future information, and they are called proxies, not fills, wherever I looked. The documented counts I could rerun reproduce exactly; my own third program and my ports of the authors' loops gave 0 differences on gap-free or verified-gap data. Nothing I found must be corrected before S1; the defects are in gate order, reporting gates, labels, one missed piece of source evidence and one engine check, and fit one correction batch before F0/F1. The largest risk to later results is that the default completeness rules probably leave the Strategy A `E1` sample without any headline figure.

## 2. Source-to-specification evidence table

Class codes: SC source-correct, CC code-correct, PF provisional fill-in, UD user decision open. "Agree" means that the specification states what the source states, or labels honestly that the source is silent. Papers: A = ORB paper, B = SPY paper. nb25/nb26 = the two Strategy A notebooks; Py/Mat = the two Strategy B listings.

### Strategy A

| Rule | Source | Specification | Its label | Class | Agree |
|---|---|---|---|---|---|
| Opening range: first 5 minutes; direction = sign(close - open); flat candle, no trade | A p.4-5 | SPEC §1.1 | source fact | SC | yes |
| Range built from five one-minute bars by clock; any missing, no trade | silent; nb25 L242, L258-262 count rows | F-A1 | fill-in | PF | yes |
| Entry at the open of the second 5-minute candle | A p.5, Table 1 p.6 | SPEC §1.1 `P = O[09:35]`, `idealised` | source fact | SC | yes |
| Stop at the range low (long), high (short) | A p.5, Table 1 | SPEC §1.1 | source fact | SC | yes |
| Short-side risk is an absolute distance | A p.5 formula is signed | F-A2 | fill-in | PF | yes |
| Entry at or beyond the stop: no trade | undefined on p.5; notebooks mirror the stop | F-A3 | fill-in | PF | yes |
| Target 10 x risk, else close of day | A p.5, Table 1 | SPEC §1.1 | source fact | SC | yes |
| Stop test is a touch | silent; both notebooks | F-A4 | fill-in | PF | yes |
| Bar opening beyond the stop: priced at its open | text p.8 says losses capped at -1R; Figure 3 shows one loss of 2R or more | F-A5, SPEC l.200 | fill-in, "SOURCE LIMITATION" | PF | partly, C-05 |
| Target test: touch and through, two files | silent; nb26 L77, L99 touch; nb25 L294, L315 strict | F-A6 | fill-in | PF | yes |
| Bar opening beyond the target: priced at its open | silent; both notebooks | F-A7 | fill-in | PF | yes |
| Both levels in one bar: stop first | silent; both notebooks | F-A8 | fill-in | PF | yes |
| Close of day = last regular one-minute close | "market closure" p.5 | F-A9 | fill-in | PF | yes |
| Early closes by calendar | silent | F-A10, "it traded all 1,795 sessions" | fill-in, basis stated as fact | PF | partly, C-05 |
| Size = int(min(1% A / risk, 4A / P)) | A p.5, checked on the page image | SPEC §1.1 | source fact | SC | yes |
| Commission $0.0005 a share; no slippage; $25,000; 4x; 1 Jan 2016 to 17 Feb 2023 | A p.5-6 | SPEC §1.1 | source fact | SC | yes |
| First session traded; one-minute exit scan from the entry bar | silent; notebooks skip the first day | SPEC l.201 | fill-in | PF | yes |
| Bar missing after the entry, paper file | silent | F-AX6, H-18 | open | UD | yes |
| TQQQ variant: same rules on TQQQ's own bars | A p.10-11 | SPEC §1.2 | source fact | SC | yes |
| Notebook rules: five rows, ratio-rebuilt levels, mirrored stop, zero-distance rule, first day skipped, target off (25) or 10 (26), calendar (26 only) | nb25 L242-330, cell 6; nb26 cells 2, 9, 12 | SPEC §1.3, IC-04, 05, 43, 44 | as coded | CC | yes, ported, 0 differences |
| Published targets: end value, 676%, 1.13, 24%, 0.13, 0.18, 51%, 60%, 10% | A p.6, 8, 10, 11, 13 | SPEC §1.4 | author | SC | yes |
| Unit `R_budget` = 1% of equity | A p.8, Figure 3 | SPEC §1.5 | inference | SC | yes |
| `-exec`: decision on `C[09:34]`, size from it, `E0/E1/E2` | not in the paper | SPEC §2.1-2.3 | own rule set | PF | yes |
| No order at zero planned risk; pre-submission check | not in the paper | F-AX1, F-AX2 | fill-in | PF | yes |
| Order lifetime, gaps, unpriced sessions | not in the paper | F-AX3 to AX5, H-11 to H-15 | open | UD | yes |
| Fill beyond the stop: `SX-next`, `SX-adv` | not in the paper | SPEC §2.3, IC-93 | open | UD | yes |
| Target needs one tick through; no price improvement | not in the paper | SPEC §2.3 | own rule set | PF | yes |

### Strategy B

| Rule | Source | Specification | Its label | Class | Agree |
|---|---|---|---|---|---|
| Move = abs(close / open - 1); 14-day mean by minute | B p.6 | SPEC §4.1 | source fact | SC | yes |
| Bands from max/min(open, previous close) | B p.7 | SPEC §4.1 | source fact | SC | yes |
| Decisions only at HH:00 and HH:30, first 10:00 | B p.9, p.21 | SPEC §4.1 | source fact | SC | yes |
| B0: reverse at the opposite band, flat at the close | B p.9 | SPEC §4.2 | source fact | SC | yes |
| B1 stop = max(upper band, VWAP), mirrored | B p.13, checked on the page image | SPEC §4.2 | source fact | SC | yes |
| "As soon as" on p.13 not implemented; tested at decisions | p.9 against p.13; code | SPEC §4.1 | stated | SC | yes |
| Order of steps, no re-entry at the same decision | silent | F-B4 | fill-in | PF | yes |
| Paper B1 entry reads the band only | B p.9, p.13 | SPEC §4.2; conflict with §4.1 at equality | IC-71 open | UD | yes |
| Strict comparison | silent; code | F-B3 | fill-in | PF | yes |
| VWAP from regular hours; typical price | B p.13 note 2; code | F-B8 | fact and fill-in | SC/PF | yes |
| Fill at the decision bar's own close | silent; code; p.25 tests against the open of minute HH:MM | SPEC §4.4 "Fill"; `fixed.fill` in the `B*-paper` files | SETTLED, no fill-in number | PF | label, C-09 |
| Size floor(A / open) | B p.10, checked on the page image | SPEC §4.3 | source fact | SC | yes |
| B2: min(4, 2% / sd), 14 returns, divisor 13, floor | B p.15, checked on the page image | SPEC §4.3, §4.9 | source fact | SC | yes |
| Commission $0.0035, slippage $0.001, $100,000 | B p.10, p.24-25 | SPEC §4.4 | source fact | SC | yes |
| Reversal = two orders and two commissions | silent; code | F-B6 | fill-in | PF | yes |
| Early closes; missing 09:30; window gaps; previous close; volatility gaps | silent | F-B1, B2, B5, B7, B9, B10, B11, BX1, BX2, BX4 | fill-in, H-07, H-14 to H-18 | UD | yes |
| Code entry needs band and VWAP, else flat | Py cell 9 L55-57, L73-87; Mat same | SPEC §4.2, §4.10 | as coded | CC | yes, ported |
| Code: 13 or 14 observations, row-based windows, `iloc[d-15:d-1]` against 15 returns, `round`, $0.35 minimum, dividend off the previous close, no slippage | Py cells 7, 9; Mat listing | SPEC §4.4, §4.9, §4.10 | as coded, AGENT | CC | yes, ported |
| Half-share rounding differs by language | language behaviour | SPEC l.1009 | NOT VERIFIED | CC | yes |
| Code-file sessions with unresolved inputs | outside the source | F-BX3, F-B12 | open | UD | yes |
| `.text` / `.code` executable files, `E0/E1` | not in the paper | SPEC §4.6 | own rule set | PF | yes |

## 3. Findings

None must be corrected before S1. All may stay as they are at S1. Exact locations are in the text below the table.

| ID | Files | Evidence type | Effect: direction, size | Severity | Class | When |
|---|---|---|---|---|---|---|
| C-01 | `A1-exec`, `A2-exec` | INFERENCE | No headline `E1` figure; about 41% of sessions without a result | High | USER DECISION REQUIRED, LATER-GATE ITEM | F0, checked at R2 |
| C-02 | all, through VAL §8.5 | INFERENCE | One lost minute makes a cell incomplete | Medium | LATER-GATE ITEM, USER DECISION REQUIRED | R0/R2, known at F0 |
| C-03 | `B0/B1/B2-paper`; VAL §1; DEC | CODE FACT | Either direction, near zero on SPY; gate order wrong | Medium | SPECIFICATION DEFECT | before F0 |
| C-04 | VAL §1, REP §5, IC §20 | text against text | None on figures; F1 cannot close as VAL reads | Medium | SPECIFICATION DEFECT | before F0 |
| C-05 | `A1-paper.*`, `A2-paper.*`; SPEC §1.1; DEC l.380 | DIRECT SOURCE FACT, INFERENCE | Trade count target too high; our figure 2% of equity or more better on one day | Low | SPECIFICATION DEFECT | before R3 |
| C-06 | REP §4-5 | text against text | Avoidable delay | Low | SPECIFICATION DEFECT | before F1 step 2 |
| C-07 | `-exec` files, engine | CODE FACT | None now; wrong label if a file is edited | Low | SPECIFICATION DEFECT (code) | before F1 step 1 |
| C-08 | VAL §8.3 | DIRECT SOURCE FACT | Wording | Low | SPECIFICATION DEFECT | same batch |
| C-09 | `B0/B1/B2-paper`, SPEC §4.4 | CODE FACT, PROVISIONAL FILL-IN | About a tick an order, sign unknown | Low | SPECIFICATION DEFECT (label) | before F1 step 1 |
| C-10 | `B1-exec.*`, `B2-exec.*`; IC-35 | PROVISIONAL FILL-IN | Flatters B on a few volatile days, if at all | Low | PROVISIONAL FILL-IN | F1 step 2 |
| C-11 | VAL §1, SPEC §2.5 | text | R2 can be read as passed or failed | Low | LATER-GATE ITEM | R2 |
| C-12 | all; IC-80 | CODE FACT | Loader stops; no wrong figure | Low | LATER-GATE ITEM | R2 |
| C-13 | VAL §1 F0 | text | Delay for a run of A alone | Low | LATER-GATE ITEM | F0 |

### High

**C-01. The Strategy A `E1` sample is probably incomplete under the defaults, for a reason no data can repair.**
- Files: `A1-exec`, `A2-exec`; H-13, H-17.
- Source: none in the papers. Disclosed as NOT VERIFIED at VAL l.504, SPEC §6 item 25 (l.1199), DEC H-13 ("Added in revision 9").
- What is open: from general knowledge, not checked against an official record here, the market-wide halt of 12 March 2020 began at about 09:35:44. That is after the decision and before any 09:36 print. The `E1` order would be `execution_unobservable`, the cell `incomplete`, and the 740 sessions after it (41% of 1,795) would have unknown equity. A synthetic copy of that halt gives exactly this in both programs: `E1` incomplete, every later session unpriced; `E0`, `E2` and the paper file complete.
- Strategy B: as I remember the times, three of the four halts ended before 10:00. The fourth (18 March, about 12:56 to 13:11) covers the 13:00 decision, but as a known halt, which B's default rules price.
- Effect: no headline `E1` figure for A and no promotion proposal (VAL §10), whatever the data quality.
- Evidence: INFERENCE. Severity High. Class: USER DECISION REQUIRED (H-13, H-17, at F0) and LATER-GATE ITEM (R2). The user should know this before answering H-13 and H-17. I recommend no answer.

### Medium

**C-02. The free second source covers none of the published samples.**
- DATA §2 (l.44) plans "at least the most recent two years"; DATA §3.2 (l.101): the free plan is a rolling two years from the request. W1 ends 17 Feb 2023 (A) and Apr 2024 (B) (VAL l.514). The overlap is zero.
- DEC H-13 (l.267) and H-15 speak of recovery "for an overlap period". They do not say that this overlap holds no W1 session. DEC H-14 (l.283) comes nearest.
- Effect: one relevant `G-data` minute in W1 cannot be recovered, and it makes the cell incomplete from that session on.
- Evidence: INFERENCE from two project texts. Severity Medium. Class: LATER-GATE ITEM (R0/R2) and USER DECISION REQUIRED (H-01, H-02, H-13).

**C-03. H-11 and H-12 are asked too late for the Strategy B paper files.**
- `B0-paper.md` l.103-120, 224, 237-238 (same in `B1-paper`, `B2-paper`): these files carry `lifetime_rule` (H-11) and `notrade_record` (H-12) as open settings, and a missing decision bar sends their order to SPEC §2.5. In A paper files the two settings have no effect (`A1-paper.touch.md` l.164).
- VAL §1 (l.57, 60, 82) and DEC (l.92, l.242) need H-11 and H-12 only before R4, "the first `-exec` run", while the paper files are frozen at F1 step 1 and run at R3. VAL §1 also says that no file can be frozen with a point open.
- DEC row "IC-83, cases 7b and 7c" (l.362) defers 7c, a B paper file case, to the second step and says it changes sensitivity runs only. That is false if H-12 is answered `nextbar_fill`. IC-75 has the same problem.
- Checked by running: on 32 synthetic data sets the figure of record of `B0/B1/B2-paper` changes in 4, 4 and 1 runs with another H-11 or H-12 setting; `A1-paper` never changes.
- Effect on SPY: near zero (SPY rarely has an empty minute). It is a gate error, not a result error.
- Evidence: CODE FACT and the texts. Severity Medium. Class: SPECIFICATION DEFECT. Correct before F0: ask H-11, H-12, IC-75 and IC-83 7b/7c at F0 for the B paper files, or state that these files keep the defaults.

**C-04. Two documents give different conditions for closing F1.**
- REP §5 (l.103) and IC §20 block the first step of F1 on 2.1-2.8, 2.10, 2.19, 2.23, 2.24, 3.1-3.3 and 3.7. The F0 and F1 rows of VAL §1 (l.81-82) list no report output. VAL §8.1 (l.412) asks for each definition only before the first run that reports it.
- Outputs 3.1-3.7 have no definition and need choices "not a matter of form", but no F0 list asks the user for them.
- Effect: a reader of VAL alone would think that F1 can close when it cannot. Schedule risk, no wrong number.
- Evidence: the texts. Severity Medium. Class: SPECIFICATION DEFECT. Correct before F0: one list, in VAL §1.

### Low

**C-05. Evidence in Figure 3 of the ORB paper was missed, and 1,795 is a count of sessions.**
- Source: A p.8, Figure 3, read from the vector figure. The horizontal axis runs to 1,795. Six bars reach 10R, at positions 530, 562, 699, 709, 1597 and 1708. Read as session numbers they are 8 Feb 2018, 27 Mar 2018, 10 Oct 2018, 24 Oct 2018, 5 May 2022 and 13 Oct 2022, all well-known one-way days. One loss, at position 1057 (16 March 2020, the day of the halt at the open), reaches the bottom of the axis, so it is 2R or more. Figure 6 (p.12, TQQQ) has one loss of about 1.5R near position 1,002.
- SPEC l.200 and DEC l.380 say that the paper's pricing beyond the stop is not stated and leave the "-1R" sentence unresolved. The figure shows that the authors' own backtest did not cap every loss at 1R. That supports F-A5 as built.
- SPEC F-A10 (l.196) says that the paper "traded all 1,795 sessions". The numbering fits a list of all sessions. The paper takes no trade on a flat candle (p.5), so 1,795 is probably not the number of trades.
- Effect: (a) an exact `A1-paper` run will have fewer than 1,795 trades by the number of flat first candles. (b) If the halt record covers 09:31-09:34 on 16 March 2020, `A1-paper` records zero that day (SPEC §2.7) where the paper lost 2% of equity or more. (c) Only six QQQ trades reach the target, so touch against through can matter in very few trades. The six dates and the outlier are dated checks for R3 (VAL §4).
- Evidence: DIRECT SOURCE FACT for the figure, INFERENCE for the dates. Class: SPECIFICATION DEFECT (basis of F-A10, and the "SOURCE LIMITATION" sentence). Before R3, in the same batch.

**C-06. REP makes optional runs a block.** REP §5 (l.105) blocks the second step of F1 and R4 on "the runs of section 4", which include `CM-quote` with `EQ` and larger accounts. REP §4 (l.94) says only "if the grid is to be complete". VAL §5 (l.326 ff.) has `EQ` only if quote data is licensed, and DEC (l.93) says H-04 blocks only a quote-based estimate. Effect: an avoidable delay. SPECIFICATION DEFECT. Before the second step of F1.

**C-07. The engine can run `E1` prices under the name `EQ`.** IC-94 says that a program never runs a value it does not implement. `engine/config.py` l.35 takes `entry_levels` from the file unchecked, and `strategy_b.py` l.268 ff. prices every level other than `E0` as `E1`. With `EQ` added to a copy of `B1-exec.text`, the schema, the checker and the engine accept the file and return `E1` figures named `EQ`. The independent program refuses. No present file has this, the defect is older than 0.6.2, and no test covers it. Related: the validators do not compare the ID with the content, so `B1-exec.text` holding the whole `.code` reading passes them; only `build_specs.py --check` and the hashes catch that. SPECIFICATION DEFECT (engine against IC-94, not the trading text). Before F1 step 1.

**C-08. "Gross" against "net".** VAL §8.3 (l.425) calls the paper's 0.13 "gross and in-sample". SPEC §1.4 (l.245) says net of the paper's commission. The paper supports net: p.8 on losses, and TQQQ target exits just below 10R in the early years of Figure 6. Effect: wording of a power illustration only. SPECIFICATION DEFECT.

**C-09. The Strategy B paper fill price is marked SETTLED without being a source fact.** SPEC §4.4 row "Fill" and `fixed.fill` in `B0/B1/B2-paper`. The paper gives no fill price. The rule comes from the code, and p.25 measures slippage against the open of the minute, one print later. It has no fill-in number and is in no list. More generally, the single label SETTLED on `fixed` mixes source facts, accepted fill-ins (`target_test`) and one item that SPEC l.1009 marks NOT VERIFIED (`rounding`). Effect: about a tick an order. SPECIFICATION DEFECT (label).

**C-10. Strategy B shorts under a short-sale restriction are allowed, and the user is not asked.** Only IC-35 (l.116) and TRIAGE_LOG §4 say so. It is not in IC §19, DEC or the S1 package, and VAL §5 row "Short side" is not limited to A. No output counts such sessions. Effect: a few of the most volatile days, favourable to B if a short could not have been filled. PROVISIONAL FILL-IN. May stay at S1; put it to the user by F1 step 2.

**C-11. The pass condition of R2 can be read in two ways.** VAL l.90: "no unexplained gaps" and "every gap has a class". SPEC §2.5 starts every gap in `G-data`, which is a class without a cause. SPEC l.450 calls a gap explained when its cause is confirmed. It is not said whether an unexplained `G-data` gap fails R2, nor whether a recovery "attempt" counts when no licensed source covers the date (C-02). The artefact list also omits the calendar, split and dividend records that SPEC §6 needs. LATER-GATE ITEM (R2).

**C-12. Fractional volumes stop the loader.** IC-80 (l.274) refuses a volume with a fraction or a decimal point. Some vendor files may have them. The data contract needs a conversion rule. LATER-GATE ITEM (R2).

**C-13. F0 is not split by strategy.** A baseline run of Strategy A alone still waits for answers that only B uses (H-07, H-16, F-B12, IC-71), and for H-06 and the H-08 structure, which a baseline replication does not use. This is a choice, not a contradiction. LATER-GATE ITEM (F0).

## 4. The sixteen questions

**1. Look-ahead.** None found. `E1` reads nothing from bar 09:35 (A, SPEC §2.2) or from the bar that starts at the decision (B, SPEC §4.6). My own test randomised those bars in 96 runs of both programs: no order moved. The project's causality test at 15% scale: 211,633 checks, 0 failed. `E0` and the paper files use a zero-delay price and are labelled `idealised`.

**2. Information at each decision.** Right for bars, windows, previous close, dividends, equity, halt notices and restriction flags (VAL §3, assertions 1-8). One disclosed exception: the end of a halt is used without a notice delay (IC-17, DEC). An archived 09:34 bar may hold late prints (SPEC §2.2; §6 item 7), also disclosed.

**3. Fills or proxies.** Proxies. SPEC §2.1, §2.2, §4.6, VAL §5, DEC "Not decisions", the S1 package and the files agree. No text I read presents `E1`, `E2`, `SX-next` or `SX-adv` as a fill or as a reliable estimate. The suffix `-exec` could mislead, but SPEC §2.2 explains it.

**4. Entry and exit levels.** Consistent in SPEC, VAL, the files, IC and both programs. `E0` = `O[09:35]` / `O[tau]`; `E1` = `O[09:36]` / `O[tau+1]`, delay between 0 and 60 s; `E2` = A only, `O[09:37]`, sensitivity; `EQ` not built (exception C-07); `SX-next` = `O[b+1]`, of record; `SX-adv` = the worse of the bar's extreme and `O[b+1]`. Open: no upper limit on the stop-exit delay (IC-74).

**5. Same-bar conflicts, IC-83.** Recorded as open in SPEC §2.5, §2.6, §4.6, VAL §3 assertion 7, IC l.245, DEC l.361-362 and by reference in GATE_STATUS (F0/F1 row) and the S1 package. Fixtures S-10, S-14, S-15, S-19 and S-21 hold the provisional price. The causality test lets the three cases through only under exact conditions and says so. One inconsistency: the gate and the reach of 7c (C-03). I do not resolve the point.

**6. IC-93.** Recorded as open in SPEC §2.3 (l.360), VAL §3 (l.280), IC l.258, DEC l.364 and "Not decisions", with fixture S-16. The row VAL A-16 still says without a condition that the two prints differ, and its fixture holds no counter-example; SPEC names that conflict. Only the adverse figure shown beside the result is affected. I do not resolve the point.

**7. Gaps, halts, recovery.** The logic is sound: every gap starts as `G-data`, needs outside evidence to change class, and an unknown is not entered as zero (one stated exception, H-12). Weak points: C-01, C-02, C-11.

**8. Corporate actions.** Sizing uses as-traded prices. The paper reading uses the raw previous close; the code reading subtracts the dividend; volatility uses unadjusted returns (SPEC §4.8, §4.9). The labels are right. TQQQ split dates are relayed and need confirmation (SPEC §1.2). The records are missing from the R2 list (C-11).

**9. Costs, margin, size.** Papers and listings are reproduced. `S1` and `S2` are called provisional stress points. Market impact is zero unless declared; participation is reported, not fed back. Under `M-1x`, `B2` equals `B1` whenever daily volatility is 2% or less, and most A trades are full-size trades; both are disclosed. A broker's minimum commission is absent until a broker is named (stated).

**10. Rounding and annualisation.** Shares: `floor` in paper and `-exec` files, `round` in B code files, as in the sources. Half-share behaviour is marked NOT VERIFIED. "Exact" means within 1e-9 (IC-02). The estimators are in VAL §8.1 and differ from the authors' on purpose; the authors' divisor is stated.

**11. Separation.** Correct: 7 paper, 2 notebook, 4 code and 6 `-exec` files. I found no notebook rule in a paper file without a fill-in label, except C-09.

**12. Conventions against facts.** Clear for all settings (103 provisional, 79 alternatives, 21 settled). Exceptions C-09 and C-10. IC-01 to IC-94 are called provisional and unapproved.

**13. Test evidence.**

| Rerun | Result | As documented |
|---|---|---|
| `build_specs.py --check` | 48 files, 0 differ | yes |
| `check_states.py` | 203 labels; 619/619, 2,456/2,456, 720/720, 171/171, 19/19, 6/6 | yes |
| `tests/validators.py` | 3,366 cases, all agree | yes |
| `check_fixtures.py` | 139 files, 704 cases, 5,919 outputs, 20 withheld | yes |
| `run_fixtures`, both programs | 5,919 outputs, 0 differ, twice | yes |
| `frozen_values`, both programs | 8,724 cases, 0 ignored, twice | yes |
| Folder hashes | all seven equal RUN_LOG | yes |
| Causality, engine, 15% scale | 211,633 checks, 0 failed | reduced run |
| My third program, from SPEC and papers | 456 runs, 16,328 trades, 0 differences | mine |
| My ports of the authors' four loops (nb25, nb26, Py, Mat), all in Python | 336 runs, 14,504 daily equities, 0 differences | mine |

The expected values of the fixtures are hand-written literals. The build scripts import neither program. I found no circular test: the causality tests change inputs and compare, or re-read the input. What agreement cannot show: that the text reads the paper rightly; that the 94 conventions, written by the engine's author and partly after differences were seen, are sensible; how vendor data behaves. Both programs, the fixtures, all earlier reviewers and I are the same kind of model. The project says this itself (S1 package §3, TRIAGE_LOG §5).

**14. Missing outputs, untested assumptions.** 34 outputs are missing (27 defined and unbuilt, 7 undefined), honestly listed in REP. Untested assumptions that could invalidate later results: the bar-stamp convention of the vendor; that a vendor's 09:34 bar equals what was known at 09:35; halt records; second-source cover (C-02); a constant cost in cents at 09:35-09:36, the most volatile minutes; short availability (C-10).

**15. Version 0.6.2.** It does what it says: `null`, `{}`, `[]`, `""`, `0`, `false`, lists and texts in `manifest_fields`, white space including the no-break space, case and comma tails all give one verdict in the four validators. I found no new problem from this correction. My attacks found older gaps: C-07; also the engine accepts `"-25000"` for the start equity, `"0"` for the risk fraction and for the tick, and the checker breaks off with an unrelated error on `not_built: null`. No present file is affected, and `build_specs.py --check` catches each.

**16. Gates.**

| Gate | Needs | From | Blocked by |
|---|---|---|---|
| S0 | G-1, G-2, register | user | passed |
| S1 | review of 19 files; no H answer | user | the review only |
| S2-S5 | fixtures, two programs, causality report | project | S1; the evidence is ready |
| S6 | H-09; runner that refuses | user, project | H-09 |
| F0 | H-06, H-07 (a, b, c), H-08 structure, H-13, H-15, H-16, H-17 (a, b), H-18, F-B12 given or withheld; IC-71, 72, 73, 83-7a and 91 for paper files | user | answers; should also hold H-11, H-12, IC-75, 83-7b/7c for B paper files (C-03) and the choices of REP 3.1-3.3, 3.7 (C-04) |
| F1 step 1 | paper, notebook and code files re-issued and hashed; S3-S5 rerun; per REP 2.1-2.8, 2.10, 2.19, 2.23, 2.24, 3.1-3.3, 3.7 | project | F0 |
| F1 step 2 | H-11, H-12, H-14, IC-17, 74, 75, 93, 83, 91; REP 2.13-2.18, 2.26, 2.27, 3.4, 3.5, part of 3.6 | user, project | before R4 only |
| R0 | vendor rights in writing; H-01, H-10, with H-02 to H-04 | user, vendor | the vendor's answer |
| R1 | run zone; H-09 | project, user | S6 |
| R2 | data contract, audit, bar-stamp proof, halt records, gap table, second-source attempt; REP 2.25 | project, user | R0, R1; C-02, C-11 |
| R3 | first run on real bars, W1, paper, notebook and code files; F1 step 1; REP 2.9, 2.11, 2.12 | project | F1 step 1, R0-R2 |
| R4 | F1 step 2; H-05; written list of cells | user, project | first `-exec` run |
| R5-R8 | neighbourhood, breakdown, statistics (H-08 numbers before R7), audit | user, project | the previous gate |
| R9-R11 | W3 once; freeze; W4 with separate approval | user | R8 |

Before the first run on real bars the text therefore needs: S1-S6, F0, F1 step 1, R0, R1, R2, and the REP outputs named for F1 step 1 and R3. It does not need H-04, H-05, H-14, the H-08 numbers, broker terms or quote data. Contradictions: C-03, C-04, C-06. More than needed for a valid first baseline run: C-06, C-13. Less than needed: C-03, C-11.

## 5. Not verified, and limits

- Halt times, exchange and FINRA rules, vendor terms and the size of the 2018 and 2022 moves are from general knowledge or project text; no network was used.
- Page images viewed: A p.5, 8, 12; B p.10, 13, 15. All other pages from the text layer only.
- Not rerun for time: the independent program's own 282 tests, the three program comparisons, the full causality runs, the planted faults (119 of 120 caught, by RUN_LOG).
- The authors' code was not executed. My ports follow my reading of it. They cover complete data and verified gaps only, not `G-data` gaps, not MATLAB's or pandas' real behaviour.
- My copy has no Git data, so I did not confirm the commit. The folder hashes equal RUN_LOG.
- ARCH was read only in §6 and §7. The engine was read in part. VAL B-59 to B-64 were skimmed.
- `check_fixtures.py` prints 61 open questions by fixture authors. I did not trace each to its answer.
- I am the same kind of model as the authors of the package and may share their blind spots.

My scripts, for checking: `third.py`, `ports.py`, `attack.py`, `idswap.py`, `eq.py`, `gate.py`, `halt.py`, `peek.py`, `scan.swift`, in `<audit scratch folder>/agent_C`.
