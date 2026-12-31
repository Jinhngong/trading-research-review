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
