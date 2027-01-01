# Blind reader A: the 22 corrections, checked at commit aa19644

*Supporting file of the audit of 1 January 2027. This reader was a separate context of a Claude model. It was given the baseline checkout and the sources, and was not told what the final verification report concluded. Not an independent third party. Local folder names are replaced by SOURCE, WORK, CHECKOUT and TOOLS.*

---

# Adversarial check of the 22 corrections of the v0.6.2 audit, as made in v0.6.3 / R10.1.3

Checkout read: `CHECKOUT` (commit aa19644). Nothing in it was changed (`git status --short` empty after every run; no `__pycache__` created).

Labels: **INSPECTED** = read in the file; **TESTED** = a command was run, output given; **INFERRED** = my reasoning from evidence; **CANNOT VERIFY** = the source needed was not available.

Short names: AUDIT = `08_independent_audit_v0.6.2/S1_AUDIT_REPORT.md`; ADD = `06_final_reconciliation/FINAL_CORRECTION_ADDENDUM_R10_1_3.md`; SPEC / VAL / DEC / DATA / CHECK = `06_final_reconciliation/supporting/FINAL_STRATEGY_SPEC_REGISTER.md`, `FINAL_VALIDATION_PROTOCOL.md`, `FINAL_USER_DECISIONS.md`, `FINAL_DATA_AND_LICENCE_DECISION.md`, `FINAL_PREIMPLEMENTATION_CHECKLIST.md`; P7 = `07_synthetic_prototype/`; REP = `P7/reports/REPORTING_REQUIREMENTS.md`; IC = `P7/specs/rules/IC_IMPLEMENTATION_CONVENTIONS.md`.

Mapping of correction number (AUDIT section C, l.163-199) to the finding in AUDIT section B1 (l.42-63): 1→1, 2→2, 3→3, 4→4, 5→7, 6→8, 7→17, 8→18, 9→20, 10→5, 11→12, 12→13, 13→14, 14→15, 15→16, 16→18, 17→19, 18→21, 19→6, 20→9, 21→10, 22→11.

## 0. Commands run

All with `PYTHONDONTWRITEBYTECODE=1`, from `P7/` unless said.

| # | Command | Result |
|---|---|---|
| T1 | `python3 tools/build_specs.py --check` | `48 files checked, 0 differ` (0.03 s) |
| T2 | `python3 tools/check_states.py` | 19 files, 203 labels (79 / 103 / 21); 619 planted contradictions caught; `6 wrong labels planted, 6 caught; 0 problems` |
| T3 | `python3 tests/validators.py` | `lists of entry levels: 6 that IC-94 accepts ... 70 that IC-94 refuses, 70 with that verdict from all`; `3442 cases in 19 files, 0 without agreement` |
| T4 | inline python calling `engine.config.check_fixed` on the JSON block of `A1-exec` and `B1-exec.text` with altered `entry_levels` | own list accepted; `[..., 'EQ']`, `['E0','EQ']`, `['E1','E0']` each refused with `NotBuiltFor` |
| T5 | inline python: every "after"/"new" passage of ADD Appendix A searched in the `supporting/` files | 70 passages, 0 missing |
| T6 | inline python, NYSE holiday calendar 1 Jan 2016 to 17 Feb 2023 | 1,795 sessions; 9 Mar 2020 = #1,052; 12 Mar = #1,055 (740 later, 41.2%); 16 Mar = #1,057; 24 Dec 2019 = #1,002 |
| T7 | `work/ximg2.py`, `work/an*.py`: native images of ORB Figure 3 (PDF object 160, 2127×975) and Figure 6 (object 195, 2125×978), pixel counts | see correction 4 |
| T8 | pixel reading of SPY Figure 5(b) (object 256, 875×656) | see correction 1 |
| T9 | inline python: compound the p.31 monthly table; compound the 2025 notebook's yearly returns | 204 months → 2,009.9%; Jan 2016-Apr 2024 → 359.2%; 2016-2022 → 1,218.5%; ten years → 2,327.6% |
| T10 | `python3 work/halts.py P7` and `work/halts2.py P7` (both programs, synthetic bars adapted from fixture A-30, halts at the four official times) | see correction 3 |
| T11 | `work/g.sh` greps of the live files for leftover wording | see each correction |

Not run: the full fixture, compare and causality suites (not needed for the 22 items).

---

## Correction 1. SPY Figure 5(b): price above the band and below VWAP

- **Finding** AUDIT B1 item 1 (l.42), C1 #1 (l.167): the register said the paper does not cover the state; Figure 5(b) shows it with no order.
- **Where** SPEC §4.2 l.647, §4.4 F-B4 l.693, §4.7 l.832; DEC H-06 l.169 and its alternatives; `P7/specs/rules/R-4.2*` l.30; `schemas/EVIDENCE_REGISTER.md` row B4; readings in `B1-paper.md` l.221, `B2-paper.md` l.245, `B1/B2-exec.text.md`.
- **Checks** INSPECTED the paper text (p.9, p.13, p.36). TESTED T8 on the native figure: at 13:30 price ≈455.6-455.8, upper band ≈455.25, VWAP ≈456.65; at 14:00 price ≈455.4, band ≈455.27, VWAP ≈456.58; the figure shows one buy (10:00) and one sell (13:00) and no later order. At 12:30 price (≈457) is above VWAP (≈456.75), at 13:00 it is below (≈456.5-456.9 range in the minute): consistent with the exit at 13:00.
- **Leftovers** T11: no live sentence still says the paper "does not say" or is "without evidence".
- **Verdict HOLDS.** The text now states a fact; it chooses no reading. The rule is a **deferral to H-06 (F0)**, not a resolution.
- **Touches** strategy rule statement and decision H-06; no rule, fixture or program changed.

## Correction 2. What the paper's "trades" count (orders, not round trips)

- **Finding** AUDIT B1 item 2 (l.43), C1 #2: the planned comparison put round trips beside 5,494 / 7,668.
- **Where** SPEC §4.7 l.830; SPEC §6 item 8 l.1219; REP row 2.7 (l.48); readings built by `tools/build_specs.py` into `B0-paper.md` l.225, `B1-paper.md` l.226, `B2-paper.md` l.252; TRIAGE T-65 (`P7/reports/TRIAGE_LOG.md` l.115).
- **Sentence by sentence (SPEC l.830)**
  1. "Almost certainly orders ... (INFERENCE; the paper does not say it)." Labelled as inference: acceptable. My own cross-check (INFERRED): with Table 4's average PnL per share and an average price near $247, 5,494 *orders* gives roughly the published 178% for B0; 5,494 *round trips* would give several times more. The conclusion is plausible.
  2. "The paper traded on 2,620 days (Tables 5 and 6, pp.19-21), so 5,494 is 2.1 a day." **Unsupported, and it contradicts a number the paper prints.** (a) Table 4 (p.16) has a column "Avg. Trade x Day": **1.3** for the 5,494 row and **1.8** for the 7,668 row (INSPECTED on `paper_B/p_p16.png` and `text.txt`). 5,494 / 1.3 ≈ 4,226, i.e. all days of the sample. The repository never mentions this column. (b) 2,620 is the day count of Tables 5 and 6, which analyse the final variant (hit ratio 43%, Sharpe 1.7 there; B0's daily hit ratio is 54%, Table 3). It is not shown to be B0's count of traded days, so dividing B0's 5,494 by it mixes two variants.
  3. "`B0` can leave a position only by a reversal or at the close, so 2.1 a day fits ..." Rests on sentence 2. The argument survives with the paper's own 1.3 (less than two orders per calendar day is only possible if some days have none), but the sentence as written is not supported.
  4. "As round trips it would need more than one full crossing ... on an average day." Same dependence.
  5. "Both listings count orders: every change of the position, the final exit included." True only of the variable used for commission (`trades_count = np.sum(np.abs(np.diff(np.append(exposure, 0))))`, a reversal counts 2). Neither listing prints a "Trades" statistic, so the listings do not show what Table 4 counts. Overstated.
  6. Omitted contrary evidence: Table 4 is headed as trade-level statistics and carries Hit Ratio, Avg PnL x Share, Max Loss / Max Gain per trade, and the paper speaks of a holding period per trade. Those are round-trip notions. The text should say so and say why orders is still the better reading.
- **Dependent rows** `B0/B1/B2-paper.md`: "They are compared with orders and **never** with the rows of `trades`." That hard-codes an inference in three hashed specification files. REP 2.7 defines three counts (round trips; orders with a reversal as two; orders with a reversal as one) and names fields that exist (`sessions[].orders`, `reverse_to_long/short`: INSPECTED in both programs), but the counts are **not built** (status "Later").
- **Verdict PARTLY.** The direction of the correction is right and REP 2.7 keeps both counts, so no result is lost. The stated evidence is partly wrong (2.1 a day; 2,620 days for B0), one printed source figure is ignored (1.3 / 1.8), and "never" is too strong.
- **Resolution or deferral** The comparison itself is deferred to the R3 report.
- **Touches** reporting and the replication target at R3; three specification files (text only).

## Correction 3. March 2020 halt times and what the built rules do

- **Finding** AUDIT B1 item 3 (l.44), C1 #3: halt times missing; whether a halt leaves the `E1` minute without a print was "unknown".
- **Where** SPEC §6 item 25 l.1236; VAL §8.5 and module `V-8.5`; DEC H-13; DATA l.45; CHECK 2.10; `A2-paper.touch.md` l.168 ("halts covered opening minutes on two days of March 2020").
- **Source check** INSPECTED the Federal Register notice (`dl/sec/2021-15548.htm`): 9 March 9:34:13, 12 March 9:35:44, 16 March 9:30:01, 18 March 12:56:17, each a Level 1 halt of 15 minutes. All four times in the register match.
- **TESTED T10** (both programs gave the same result in every run below; the two notebook files differ by 1e-16, inside the 1e-9 tolerance):

| Synthetic day | Run | Result |
|---|---|---|
| 12 Mar shape (halt 09:35:44-09:50:44, bars 09:36-09:49 absent) | `A1-exec` E0 | priced, `carried_through_halt` |
| | E1, wait 0 or 42 s (feed 1) | **unpriced, `execution_unobservable`** |
| | E1, wait 44 or 50 s (feed 1) | **priced, zero, `no_order_halt`** |
| | E2 | zero, `no_order_halt` |
| | `A1-paper.touch` | priced, carried |
| 9 Mar shape (09:34:13-09:49:13) | E0, E1 | zero, `no_order_halt`; E2 and paper: zero, `no_trade_opening_verified` |
| 16 Mar shape (09:30:01-09:45:01), bar 09:30 present | all | zero, `no_trade_opening_verified` |
| 16 Mar shape, bar 09:30 absent, classed `G-halt` | paper and all exec levels | **unpriced, `data_quality_unresolved`, `opening_input`** (IC-19: the halt record starts at 09:30:01 and does not cover the whole minute, so the class becomes `G-data`) |
| 16 Mar shape, bar 09:30 absent, classed `G-notrade` | all | zero, `no_trade_opening_verified` |

- **Defects**
  1. SPEC l.1236: "**12 March:** the `E1` order of `A1-exec` is live and no bar prints in its minute, so the session is `execution_unobservable`". True only when `decision_ts` falls before the halt notice (09:35:44 + `δ_feed`). The delays are a run parameter (`schemas/INTERFACE.md` l.36) with no value in `A1-exec.md`. With a declared wait of about 44 s or more the same session is a zero and the cell stays complete. The register does not say which delays were tried. The "up to 740 of the 1,795 sessions, about 41%" figure (T6 confirms the arithmetic) and the "`incomplete` ... whatever the data quality" statement in VAL §8.5 and DEC H-13 inherit the condition.
  2. Same line: "**9 and 16 March:** ... `A1-paper` and `A1-exec` at all three levels record a zero." For 16 March this needs either a 09:30 bar or a verified no-trade classification of that minute. With the minute absent and classed as a halt gap, IC-19 makes the paper file and every exec level **unpriced**. Whether QQQ or TQQQ printed between 09:30:00 and 09:30:01 on 16 March 2020 is CANNOT VERIFY (no market data allowed).
  3. "The built rules were tried on synthetic bars with halts at those times." No script, fixture or output in the repository reproduces these runs (the nearest are A-30 and A-53, analogues with other times). The claim is not reproducible from the commit.
  4. Citation: "the exchange's filing SR-NYSE-2021-40 of 16 July 2021". 16 July 2021 is the date of the SEC notice; the notice says the exchange filed on 2 July 2021. "pp.6-8" of the PDF: CANNOT VERIFY (only the Federal Register HTML was available).
  5. The notice gives the time the S&P 500 crossed the threshold and says trading resumed after 15 minutes. It does not give a resumption time per security; the register's "halts of 15 minutes" is fine, but the per-symbol reopening print time is not in the source.
- **Verdict PARTLY.** Times correct. The stated consequences are conditional and are written as unconditional.
- **Resolution or deferral** Partly deferred by the text itself: "The times are checked again at R2". The open choices remain H-11, H-13, H-17 and the IC-17 point.
- **Touches** gate R2 and R4 (completeness of the `E1` cell), decisions H-13 / H-17; no rule changed.

## Correction 4. ORB Figures 3 and 6: losses and gains beyond the level

- **Finding** AUDIT B1 item 4 (l.45), C1 #4; AUDIT B2 l.69 already says "673 trades stop out in full"; B3 l.132 "position 1,057 is 16 March 2020".
- **Where** SPEC §1.1 l.205 and module `R-1.1_A_paper.md` l.50 (referenced by the six Strategy A paper and exec files); SPEC §6 item 23; DEC "Not decisions"; `schemas/EVIDENCE_REGISTER.md` rows A4, A12; REP 2.23.
- **TESTED T7**, native embedded images (not a page render):
  - Figure 3: plot box 1,980 pixel columns for 1,795 trades, **1.1036 columns per trade**; 59.46 px per R (one pixel row = 0.0168 R). Bars occupy 1,948 of the 1,980 columns, so one trade covers more than one column on average. **Columns whose bar reaches −0.97 R or lower: exactly 673.** Sensitivity: −0.90 → 738; −0.93 → 711; −0.95 → 690; −0.97 → 673; −0.98 → 655; −1.00 → 563.
  - One bar at columns 1308-1309 is clipped at the bottom of the axis (−2 R or beyond): trade number ≈1,057 ± 1 (13, 16 or 17 March 2020 if the axis counts sessions).
  - Highest gain 10.0 R; nothing above.
  - All full stop-out bars end at rows 770-772 (−0.974 to −1.007 R).
  - Figure 6: outlier at columns 1246-1247, depth −1.48 R, trade ≈1,002 ± 1 (24 December 2019 = #1,002 by T6); highest gain 9.99 R.
- **Sentence by sentence (SPEC l.205)**
  1. "In Figure 3 (QQQ, p.8) **673 days** end in a full stop-out". **WRONG as a count of days.** 673 is the number of pixel columns at one threshold on a 1,980-column image of 1,795 trades. It is not a count of trades, it moves from 563 to 738 with the threshold, and scaled by the column density it is nearer 610 trades. The figure cannot support a count to the unit. The number was taken over from the audit (AUDIT l.69) without the caveat.
  2. "one day goes to −2R or beyond" HOLDS (clipped bar).
  3. "about the 1,057th; if the axis counts sessions, that is 16 March 2020" HOLDS with ±1 session; "about" and "if" are there.
  4. "Figure 6 ... about −1.5R, about 24 December 2019" HOLDS.
  5. "No gain in either figure is above 10R" HOLDS.
  6. "An overshoot of a cent or two is smaller than one pixel" **depends on the rendering.** On the native image one pixel row is 0.017 R; one cent on a 2016 QQQ trade with a stop distance of $0.26-0.30 is about 0.035 R, two rows. The sentence is true of a 2x page render (≈0.044 R per pixel) and false of the embedded image. The conclusion drawn from it ("the figures do not confirm F-A5 either") still stands, for a different reason: the stop-outs show no spread at all beyond −1 R, which neither confirms nor excludes a bar-open fill given how seldom a one-minute bar opens through the stop.
  7. "(Measured on the rendered pages: INFERENCE.)" Honest label, but it does not cover the false precision of sentence 1.
- **Verdict PARTLY; sentence 1 WRONG in its unit.**
- **Resolution or deferral** Nothing is resolved by design: F-A5 and F-A7 stay, and the size of the effect is a replication finding at R3 (REP 2.23, "Later").
- **Touches** documentation and evidence register; reporting at R3. Changing the sentence changes module `R-1.1` and therefore the hashes of the Strategy A specification files.

## Correction 5. SPY paper p.31 monthly table

- **Finding** AUDIT B1 item 7, C1 #5.
- **Where** SPEC §4.7 l.836.
- **TESTED T9** 204 months compound to 2,009.9%; Jan 2016 to Apr 2024 to 359.2%; the p.31 lookback table gives 2,108% and Sharpe 1.35 at 14 days against Table 3's 1,985% and 1.33.
- **Verdict HOLDS.** Which variant the table shows is an inference from the magnitude, and the text says so.
- **Touches** documentation; replication target at R3.

## Correction 6. A free second source cannot cover March 2020

- **Finding** AUDIT B1 item 8, C1 #6.
- **Where** DATA l.46, l.103-105; DEC H-02, H-03, H-13 (l.271), H-15 (l.300).
- **Checks** INSPECTED. Date arithmetic is right (two years back from any date in 2027 does not reach 2020). T11: no live text still assumes an overlap.
- **Verdict HOLDS.** The vendor's term "rolling two years" is CANNOT VERIFY (no vendor page among the sources; only the 2025 notebook page's remark about free keys points the same way).
- **Touches** decisions H-02 / H-03 / H-13 / H-15; data plan for R2.

## Correction 7. ORB results are after commission

- **Finding** AUDIT B1 item 17, C1 #7. **Where** VAL §8.3.
- **Checks** INSPECTED ORB p.5, p.6 (no slippage), p.8. **Verdict HOLDS.** Touches documentation / reporting.

## Correction 8. Sharpe in the notebooks uses a zero risk-free rate

- **Finding** AUDIT B1 item 18, C1 #8. **Where** SPEC §1.3, VAL §8.1.
- **Checks** INSPECTED `riskFreeRate = 0` (2025 notebook l.269); the 2026 notebook has no risk-free term. **Verdict HOLDS.** Touches reporting.

## Correction 9. Evidence register rows C5 and C6

- **Finding** AUDIT B1 item 20, C1 #9. **Where** `P7/schemas/EVIDENCE_REGISTER.md` C5, C6.
- **TESTED** count of `**IC-nn` headers: 94 distinct; DEC lists ten open points under nine numbers; 94 − 5 − 9 = 80. **Verdict HOLDS.** Documentation only.

## Correction 10. As-traded prices are a fill-in (F-A12, F-B14)

- **Finding** AUDIT B1 item 5, C2 #10. **Where** SPEC §0 l.43, F-A12 l.202, §1.2 l.212-214, F-B14 l.703, §6 item 26 l.1237.
- **Checks** INSPECTED both notebooks and both listings ask for unadjusted minute bars (`adjusted=false`, `"adjustment": "raw"`). TESTED T7 on Figure 6: mean depth of the full stop-outs by block of 200 trades is −1.054, −1.038, −1.019, −1.014, −1.015, −1.010: supports "run past −1R by more in 2016 than in later years".
- **Notes** "could end up to about a fifth higher" is a rough figure with nothing run behind it (the text says so). The 2025 notebook also fetches adjusted *daily* data for its open and ATR; not mentioned, and not relevant to the first mode.
- **Verdict HOLDS.** The cause of a difference stays an inference and a replication finding at R3 (deferred). Touches labels; reporting at R3.

## Correction 11. The fill price of the SPY paper files is a fill-in (F-B13)

- **Finding** AUDIT B1 item 12, C2 #11. **Where** SPEC l.681, F-B13 l.702; `B*-paper.md` fixed-entries table; EVIDENCE B16.
- **Checks** INSPECTED SPY p.25: slippage is measured "relative to the Open price of minute HH:MM" for orders sent just before that minute. The register's sentence matches. **Verdict HOLDS.** Touches label; the choice itself is unchanged and not a numbered decision.

## Correction 12. The basis of every SETTLED entry is printed

- **Finding** AUDIT B1 item 13, C2 #12. **Where** `tools/build_specs.py` (`basis()` and the "Fixed entries" table); all 19 files; `CONFIGURATION_REGISTER.md` v0.3 §2.
- **Checks** TESTED T1 (files equal the build), T2. INSPECTED six tables. Page references spot-checked against the papers: SPY p.10 (capital, commission, slippage), p.6 (14 days), p.13 (position rule), p.15 (sizing, 2%, cap 4), ORB p.5 / Table 1 p.6: all correct.
- **Verdict HOLDS.** Touches documentation of the specification files (S1 text).

## Correction 13. Half-hour stop is the best-supported reading, not a source fact

- **Finding** AUDIT B1 item 14, C2 #13. **Where** SPEC §4.1; EVIDENCE B5, B5a.
- **Checks** INSPECTED p.9 (stops on semi-hourly intervals, said of the base version) and p.13 ("as soon as"). **Verdict HOLDS.** Touches label; the reading is within H-06 / the signal-reading setting.

## Correction 14. Short-sale rules are this project's choice; question SSR

- **Finding** AUDIT B1 item 15, C2 #14. **Where** SPEC §2.3, §4.6, F-AX7, F-BX5 (l.708), §6 item 5; DEC `SSR` (l.377); CHECK 1.13, 4.7; `CONFIGURATION_REGISTER.md` §3.2; IC-35 and IC §19.
- **Checks** INSPECTED; the diff of IC-35 states both opposite rules and that neither comes from a source. Rule 201 wording: CANNOT VERIFY (no regulation text among the sources).
- **Verdict HOLDS as a labelling correction.** The question is **deferred** to the second step of F1; the two strategies still carry opposite behaviour until it is answered.
- **Touches** strategy rule (exec files), gate F1 step 2.

## Correction 15. Lower commission tier of the SPY paper

- **Finding** AUDIT B1 item 16, C2 #15. **Where** `B2-paper.md` l.246; EVIDENCE B19.
- **Checks** INSPECTED SPY p.24: $0.0020 above 300,000 shares a month, "approximately 20% of the days". Matches. "It may end 1% to 2% below the paper" is a rough estimate with no calculation shown.
- **Verdict HOLDS.** Not modelled: a known difference carried to R3. Touches documentation / replication target.

## Correction 16. Notebook results, samples, second mode, precedence

- **Finding** AUDIT B1 item 18, C2 #16. **Where** SPEC §1.3 l.236 and module `R-1.3_A_notebooks.md` l.25.
- **Checks** TESTED T9 (2016-2022 compounds to 1,218.5%; ten years to 2,327.6% against the published 2,327.77%). INSPECTED the dates, `stop_atr = 0.05`, `target_R_ATR = float('inf')`.
- **Small defect** "(cell 16)": the loop that runs both modes is the code cell with index 16 counted from 0, the 17th counted from 1; the parameters are set in the 3rd cell. The reference is ambiguous.
- **Verdict HOLDS** (one ambiguous cell reference). Documentation only.

## Correction 17. Sample dates; 1,795 sessions

- **Finding** AUDIT B1 item 19, C2 #17. **Where** SPEC §1.1; `A*-paper` readings (e.g. `A2-paper.touch.md` l.168).
- **Checks** INSPECTED ORB p.4, p.5 (flat candle rule), p.8 (1,795 trades). TESTED T6: 1,795 sessions.
- **Note** `A2-paper.touch.md` l.168: "halts covered opening minutes on two days of March 2020". See correction 3, defect 2: whether 16 March counts depends on a fact not available.
- **Verdict HOLDS.** Documentation / replication target.

## Correction 18. `R_budget` of an exec file is not comparable with 0.13 / 0.18

- **Finding** AUDIT B1 item 21, C2 #18. **Where** SPEC §1.5 and module `R-1.5_two_R_units.md`; `A1-exec.md` l.242.
- **Checks** INSPECTED. The caps of the exec scenarios (1.00; 4.00 / 3.33; 1.33 / 1.11) differ from 4 in every scenario for at least one side or symbol. **Verdict HOLDS.** Touches reporting.

## Correction 19. H-11 and H-12 asked at F0 for the three B paper files

- **Finding** AUDIT B1 item 6, C3 #19. **Where** VAL §1 l.61, l.64 and the F0 / F1 rows; DEC; CHECK 1.5, 1.14, 4.9; `P7/GATE_STATUS.md` F0 row.
- **Checks** INSPECTED; TESTED listing of the settings blocks: `B0/B1/B2-paper` carry `lifetime_rule` and `notrade_record`.
- **Defects (minor)**
  1. The four Strategy A paper files carry the same two settings as PROVISIONAL DEFAULT tied to H-11 / H-12; `A1-paper.touch.md` l.165 says they "are carried and have no effect". They will be frozen at the first F1 step with labels of two decisions that are asked only "for `B0-paper`, `B1-paper` and `B2-paper`". Either say that the answer covers them, or say that the freeze of those four files does not wait.
  2. VAL states the condition under which IC-75 joins F0 as a longer order lifetime "than F-AX3 or `nextbar_fill`"; DEC's IC-75 row names "`SG-nextbar` or `nextbar_fill`". The two wordings do not match.
- **Verdict HOLDS** (two wording gaps). **Touches gate F0.**

## Correction 20. Reports do not hold up gates

- **Finding** AUDIT B1 item 9, C3 #20. **Where** VAL §1 l.71 ("Six outputs"); REP §5; IC §20 l.353; `GATE_STATUS.md`.
- **Checks** INSPECTED: the six outputs named in VAL (2.11, 2.12, 2.25, 3.7, 2.3, 2.5) are the six of REP §5; REP counts (34 not built, 7 undefined) agree with its rows. T11: no live text still says "before the first freeze" or makes F1 wait for a report.
- **Note** This is a relaxation of an earlier block, by the author's text. It is consistent, but it is the user's gate, and the user should know that F1 now waits for no report.
- **Verdict HOLDS.** **Touches gates F1, R3, R4.**

## Correction 21. R2 artefact list and question R2-GAP

- **Finding** AUDIT B1 item 10, C3 #21. **Where** VAL §1 R2 row; DEC `R2-GAP`; SPEC §2.5 and §6 item 27; CHECK 5.2.
- **Checks** INSPECTED: calendar, splits and dividends are in the list; the gap question is asked, with no answer chosen.
- **Verdict HOLDS.** The question is **deferred** to the user. **Touches gate R2.**

## Correction 22. The engine took any list in `entry_levels`

- **Finding** AUDIT B1 item 11, C4 #22. **Where** `P7/engine/config.py` (`LEVELS`, `check_fixed`), `tests/frozen_values.py`, `tests/mutants.py` (two new planted faults), `tests/validators.py`, `tools/ic94_cases.py`; IC-94 new bullet; TRIAGE T-63.
- **Checks** TESTED T3 (76 cases, one verdict from all validators) and T4 (direct call: `EQ`, a missing level and a reordered list are refused with `NotBuiltFor`).
- **Verdict HOLDS.** A genuine fix. **Touches gate S3-S5 evidence** (program behaviour on a value no file ever had; no fixture output changed).

---

## Defects, in order of weight

1. **Correction 3, SPEC l.1236 (also VAL §8.5, DEC H-13):** the 12 March `E1` result holds only for declared delays that put the decision before the halt notice; with wait ≥ about 44 s both programs give a zero and the cell is complete (T10). The delays used are not stated.
2. **Correction 3, SPEC l.1236; `A2-paper.touch.md` l.168:** the 16 March zero needs a 09:30 bar or a verified no-trade minute; otherwise IC-19 makes the paper file and every exec level unpriced (T10).
3. **Correction 4, SPEC l.205 / `R-1.1_A_paper.md` l.50:** "673 days" is a pixel-column count (1,980 columns, 1,795 trades; 563 to 738 by threshold) (T7).
4. **Correction 2, SPEC l.830:** "2,620 days ... 2.1 a day" conflicts with Table 4's printed 1.3 and 1.8 trades a day and uses another variant's day count; "Both listings count orders" is overstated; `B*-paper.md` "never".
5. **Correction 3:** the runs behind the halt statements are not in the repository.
6. **Correction 4:** "smaller than one pixel" is true only of a coarse render.
7. **Correction 3:** the filing date (16 July is the notice; filed 2 July 2021).
8. **Correction 19:** four A paper files frozen with inert H-11 / H-12 labels; VAL against DEC on the IC-75 condition.
9. **Correction 16:** "(cell 16)".

## Deferred, not resolved (do not read as closed)

H-06 (correction 1); the three trade counts of REP 2.7, not built (2); R2 re-check of the halt times, and H-13 / H-17 (3); the size of the F-A5 / F-A7 effect at R3 (4); split adjustment as a cause of a difference (10); question `SSR` (14); the lower commission tier, not modelled (15); question `R2-GAP` (21).

## Could not verify

- Whether QQQ or TQQQ printed in the first second of 16 March 2020, and any real bar inside a halt: no market data.
- "pp.6-8" of the SEC PDF: only the Federal Register HTML was available.
- The vendor's free-plan window of two years: no vendor page.
- The text of Rule 201 / 17 CFR 242.201: not among the sources.
- Which variant the p.31 monthly table shows, and whether the paper's backtest applied the lower commission tier: the paper does not say.
- The "1% to 2%" and "about a fifth" estimates: no calculation in the repository.
- The true number of full stop-outs in Figure 3: the image resolution does not allow a count of trades.
- B0's number of traded days: the paper does not give it.
