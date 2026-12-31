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
