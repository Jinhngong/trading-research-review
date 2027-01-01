# Adversarial audit of commit fe6fd63: all supporting files in one document

*1 January 2027. Companion to `ADVERSARIAL_AUDIT_REPORT.md`, which is not repeated here. Synthetic data only. The two large tables of per-trade readings (`f3_trades.tsv`, `f6_trades.tsv`) are left out: they are kept in the local folder only. The folder `traces_of_the_final_check` was added after the audit, when its first group of corrections was applied.*

## Contents

1. `supporting/BLIND_READER_A_22_CORRECTIONS.md`
2. `supporting/BLIND_READER_B_FIGURES.md`
3. `supporting/b_halts.py`
4. `supporting/b_halts_output.txt`
5. `supporting/order_count.py`
6. `supporting/order_count_output.txt`
7. `supporting/ink_count_figure3.py`
8. `supporting/ink_count_figure3_output.txt`
9. `supporting/traces_of_the_final_check/compare_ordinary_seeds_9000_9003_output.txt`
10. `supporting/traces_of_the_final_check/compare_rare_seeds_9200_9204_output.txt`
11. `supporting/traces_of_the_final_check/entry_level_nobody_built.py`
12. `supporting/traces_of_the_final_check/entry_level_nobody_built_output.txt`
13. `supporting/traces_of_the_final_check/order_counts_strategy_b.py`
14. `supporting/traces_of_the_final_check/order_counts_strategy_b_output.txt`
15. `supporting/traces_of_the_final_check/order_counts_trades_without_exit.py`
16. `supporting/traces_of_the_final_check/order_counts_trades_without_exit_output.txt`
17. `supporting/figure_measurement/axes.py`
18. `supporting/figure_measurement/checks_output.txt`
19. `supporting/figure_measurement/colprof.py`
20. `supporting/figure_measurement/crop.swift`
21. `supporting/figure_measurement/decode.py`
22. `supporting/figure_measurement/extract_img.py`
23. `supporting/figure_measurement/figlib.py`
24. `supporting/figure_measurement/floor.py`
25. `supporting/figure_measurement/floor_output_f3.txt`
26. `supporting/figure_measurement/floor_output_f6.txt`
27. `supporting/figure_measurement/geom.py`
28. `supporting/figure_measurement/geom2.py`
29. `supporting/figure_measurement/grid.py`
30. `supporting/figure_measurement/inkcount.py`
31. `supporting/figure_measurement/pagecontent.py`
32. `supporting/figure_measurement/pdfobj.py`
33. `supporting/figure_measurement/pdfpng.swift`
34. `supporting/figure_measurement/rawcrop.py`
35. `supporting/figure_measurement/rowprof.py`
36. `supporting/figure_measurement/runs.py`
37. `supporting/figure_measurement/sens.sh`
38. `supporting/figure_measurement/summarize.py`
39. `supporting/figure_measurement/summary_output.txt`
40. `supporting/figure_measurement/text.swift`
41. `supporting/figure_measurement/tickraw.py`
42. `supporting/figure_measurement/ticks.py`
43. `supporting/figure_measurement/tops.py`
44. `supporting/figure_measurement/yscale.py`

---

## 1. `supporting/BLIND_READER_A_22_CORRECTIONS.md`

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

---

## 2. `supporting/BLIND_READER_B_FIGURES.md`

# Blind reader B: Figures 3 and 6 of the ORB paper, measured

*Supporting file of the audit of 1 January 2027. This reader was a separate context of a Claude model. It was given the paper only, and was not told any earlier count or conclusion. Not an independent third party. Local folder names are replaced by SOURCE, WORK and TOOLS. The images extracted from the paper are not kept here. Before publication the reader's word-for-word quotations from the paper were put into reported speech, with the page kept; no finding or number changed.*

---

# Figure 3 (QQQ) and Figure 6 (TQQQ) of "Can Day Trading Really Be Profitable?" — independent measurement (agent B)

Source: `SOURCE/Can-Day-Trading-Really-Be-Profitable.pdf` (18 pages; "This Version: September 22, 2025").
Everything below was produced in `WORK/`. No network, no other folder read.
Labels: **MEASURED** (script + numbers), **TEXT** (page), **INFERRED** (my reasoning; may be wrong).

Coordinates: pixel column k covers [k,k+1), row y covers [y,y+1) ("edge coordinates"); "row-centre" = edge − 0.5.

## 0. What a bar means (TEXT)

- p.5: enter at the open of the second 5-minute candle in the direction of the first; no trade if the first candle is a doji; stop at the first candle's low (long) / high (short); `$R = P − StopPrice`; target 10R, else exit at the close; start $25,000, max leverage 4x, commission $0.0005/share; size `Shares = int[min(A×0.01/$R, 4×A/P)]`.
- p.6 Table 1, note to the Entry row: the authors say that they assumed fills without slippage. p.14 says again that the model assumed none. p.16 lists slippage, which it explains as stops that are not executed properly, as an operational risk outside the model.
- p.8: the text counts 1,795 trades; Win Rate 24%; average PnL 0.13R; it says that the largest daily loss was capped at −1R and was slightly larger because of commissions; profits capped at 10R. Footnote 3 (p.8): trades were often not full size because of the leverage cap, so that losses were usually a fraction of 1R, and the footnote points to Figure 3.
- p.10: about 60% of QQQ trades had exposure 40% below the unconstrained size. p.11: for TQQQ average PnL 0.18R; only 10% of days capped, reduction about 30%.
- Captions: Fig. 3 (p.8) is described as the daily PnL in units of risk for QQQ, with the conditions of Table 2; Fig. 6 (p.12) the same for TQQQ, without the reference to a table. Both x-axes are labelled "trade #", both y-axes "R", and the title speaks of the history of PnL in R.
- INFERRED from the sizing formula: PnL is normalised by 1% of the account, so a stop-out shows −1R only when the trade was full size, i.e. when `$R ≥ P/400` (0.25% of price). A leverage-capped stop-out shows `−400·$R/P`, anywhere between 0 and −1R.

## 1. Raster or vector; size; days per column

MEASURED (`pdfobj.py`, `pagecontent.py`, `extract_img.py`, `ticks.py`, `geom2.py`):

| | Figure 3 (QQQ) | Figure 6 (TQQQ) |
|---|---|---|
| PDF object | image XObject 160 (page obj 168, `/Im5`) | image XObject 195 (page obj 209, `/Im8`) |
| Encoding | 8-bit RGB, Flate + PNG predictor (lossless) | same |
| Native size | 2127 × 975 px | 2125 × 978 px |
| Vector content on the page | none for the figure (page has 1 path op = footnote rule) | none (0 path ops) |
| Axes frame (line centres) | cols 142..2123, rows 58..831 | cols 142..2121, rows 58..833 |
| Plot area | 1981 × 773 px | 1979 × 775 px |
| x ticks 0,200,...,1600 | cols 142,362,583,804,1025,1246,1466,1687,1908 | cols 142,362,583,803,1024,1244,1465,1686,1906 |
| px per trade (fitted) | 1.10387 | 1.10276 |
| right frame in trade units | 1794.9 (so x-limit = 1795) | 1795.0 |
| bar width | 0.80 of pitch = 0.883 px | 0.882 px |

- The figures are lossless rasters (they look like MATLAB exports at 300 px/inch: 510.48 pt × 234 pt image matrix for 2127 × 975 px). The rendering is anti-aliased with 8 coverage levels per pixel: bar colour is exactly (0,114,189) blended over white in steps of 1/8 (`rowprof.py`).
- The x-axis is "trade #", not a date axis. It runs 0..1795 in both figures and there are bars right up to the frame in both. TEXT p.8 gives 1,795 trades for QQQ; no count is given for TQQQ. INFERRED: the NYSE had 1,795 sessions from 4 Jan 2016 to 17 Feb 2023 (my own holiday list in `floor.py`, typed from memory), so every session appears to have a slot, including days with no trade.
- One day therefore occupies 1.104 pixel columns (0.906 days per column). A bar is 0.88 px wide with a 0.22 px gap. From the fitted geometry 1356 of 1795 bars straddle two pixel columns and about 1170 of the ~1980 columns receive ink from two different days (`runs.py`). Bar 1795 lies under the right frame line and is not visible.

## 2. Vertical scale

MEASURED (`ticks.py`, `tickraw.py`, `yscale.py`). Tick rows (line centres) for R = 11,10,...,−2:

- Fig. 3: 58,117,177,236,296,355,415,474,534,593,653,712,772,831
- Fig. 6: 58,117,177,237,296,356,416,475,535,595,654,714,774,833

Ticks are snapped to whole pixels, so each is only good to ±0.5 px. Requiring one straight line to round to all 14 rows gives:

| | Fig. 3 | Fig. 6 |
|---|---|---|
| px per 1R | 59.46..59.54 (59.50 ± 0.04) | 59.64..59.69 (59.66 ± 0.03) |
| 0R, row-centre | 712.00..712.50 | 713.83..714.17 |
| −1R, row-centre | 771.50..772.00 | 773.50..773.83 |
| 1 px in R | 0.0168 | 0.0168 |

Resolution:
- By eye or by whole pixels: 1 px = 0.017R.
- Using the anti-aliasing, the end of an individual bar can be placed to about 1/8 px = 0.002R relative to other bars (spread of the QQQ floor is 0.13 px rms, see 4).
- Absolute position relative to the −1R level is limited by tick snapping: ±0.25 px = ±0.004R (Fig. 3), ±0.17 px = ±0.003R (Fig. 6), plus an unknown rasteriser convention that could add up to about half a pixel. I would not claim better than ±0.01R absolute.

## 3. How many days end at about −1R

### Method (MEASURED; `decode.py`, `summarize.py`, `inkcount.py`, `runs.py`, `sens.sh`)

1. Bar coverage of every pixel in eighths from the colour, `(B−G)·8/75`, corrected for the semi-transparent red "Average Loss" line (alpha 0.35/0.70/0.35 on three rows).
2. Geometry fit: bar i centred at `142.5 − 0.281 + i·pitch`, width 0.8·pitch, 8 sub-samples per pixel. This reproduces the row of "all bars present" with 0.1–0.4% of samples unexplained; moving the offset by 1/16 px quadruples the misfit, so the fit is sharp.
3. Per row, a Viterbi pass along the chain of 1,795 bars assigns the observed coverage to individual bars; each bar's depth is the number of covered rows plus the fraction in its last row. Output: `f3_trades.tsv`, `f6_trades.tsv`.
4. Checks that do not depend on step 3:
   - "ink count" = total coverage in a row ÷ 7.06 samples per bar = number of bars reaching that row.
   - Share of winners among visible bars: 24.2% (Fig. 3), 24.5% (Fig. 6); TEXT p.8 says 24% for QQQ.
   - Mean decoded loss −0.724R vs the drawn Average Loss line at −0.735R (Fig. 3); −0.974R vs −0.972R (Fig. 6).
   - Decode residual about 1% of the ink per row.

### Results

| | Fig. 3 (QQQ) | Fig. 6 (TQQQ) |
|---|---|---|
| bars visible below zero (losers) | 1343 | 1343 |
| bars visible above zero | 429 | 434 |
| no visible bar (abs PnL below about 0.03R) | 24 | 21 |
| bars ending at the −1R floor or beyond | **491** (490 in the floor cluster + 1 outlier) | **1178–1186** (includes 3 bars beyond −1.10R) |
| bars ending just above the floor | 16 between −0.98R and −1.00R | 20 hidden under the red line, somewhere between −0.95R and −1.00R |
| loss ≤ −0.97R / ≤ −0.95R / ≤ −0.90R | 512 / 525 / 562 | 1197 / 1202 / 1218 |
| ink count at −0.97R (Fig. 3) / −0.94R (Fig. 6) | 515 | 1204 |
| bar-width sensitivity (0.79..0.81) | 489..494 | 1179..1187 |

Best estimate and honest range for "ends at about −1R":
- **Figure 3: about 490, range 480–500** for the cluster at −1.00R; about 510–525 if "about" is stretched to −0.97R or −0.95R.
- **Figure 6: about 1180, range 1160–1200.**

### What can and cannot be defended

- No exact count of days can be defended from either figure. The numbers above rest on an inferred rendering model (bar width, sample pattern, offset) that reproduces the image to about 1%, on a threshold for "about −1R", and on pixels hidden by the red line (Fig. 6: it sits on top of the floor), the tick marks and the frame. A count good to roughly ±2% is the most the figures support.
- A count of pixel columns that reach −1R is not a count of days. At the row just above the floor (`runs.py`, row 770):
  - Fig. 3: 750 columns show any bar colour, 546 are at least half covered, the per-trade decode gives 507 bars, the ink count 515.
  - Fig. 6: 1590 columns, 1304 at least half covered, 1206 bars decoded, ink count 1204.
  - So column counts overstate the number of days by 6–8% (half-coverage threshold) to 32–46% (any colour), and the answer depends on the threshold chosen.
- Adjacent bars do not overlap, but the 0.22 px gap is smaller than a pixel, so neighbouring stop-outs merge into solid blocks. Counting visible "spikes" is hopeless: at that row there are only 215 (Fig. 3) and 248 (Fig. 6) connected runs. Only the coverage level (6/8 or 7/8 rather than 8/8) shows that a block consists of separate days.
- In Fig. 3 a bar at −1R is a full-size stop-out only. Leverage-capped stop-outs end above −1R and cannot be told apart from end-of-day exits at a loss (TEXT footnote 3, p.8). The figure therefore cannot give the number of stop-outs, only the number of full-size ones. The same applies to the roughly 10% of capped days in Fig. 6.

## 4. Do the bars stop exactly at −1R?

### The figure shows (MEASURED; `floor.py`, `floor_output_f3.txt`, `floor_output_f6.txt`)

**Figure 3 (QQQ).** The 490 floor bars end at edge rows 772.25..773.00: mean 772.51, sd 0.13 px (0.002R). The −1R level is at edge 772.00..772.50. The floor is therefore at −1.000R to −1.009R (centre −1.004R), i.e. between 0 and 0.5 px beyond −1R, and flat. No bar other than the outlier is more than 1.0 px (0.017R) beyond −1R. The floor is 0.2 px deeper in Jan–May 2016 (mean 772.70) than in 2020–2022 (772.45–772.49); this is at the limit of what the anti-aliasing gives and I treat it as suggestive only.

**Figure 6 (TQQQ).** The floor is not flat. Median excess beyond −1R by trade number:

| trades | 1–200 | 201–300 | 301–400 | 401–500 | 501–1000 | 1001–1200 | 1201–1600 | 1601–1700 | 1701–1795 |
|---|---|---|---|---|---|---|---|---|---|
| median excess (R) | 0.048–0.050 | 0.041 | 0.031 | 0.025 | 0.014–0.016 | 0.006–0.008 | 0.004–0.006 | 0.006 | 0.008 |

(±0.003R common calibration uncertainty.) In the first 300 trades individual bars reach −1.03R to −1.12R. Counts beyond the upper bound of the −1R level: 589 bars by more than 0.5 px, 328 by more than 1 px, 148 by more than 2 px, 64 by more than 3 px (0.05R), 25 by more than 4 px (0.067R).
The 10R winners fall short of 10R by a similar amount in the same early period (tops at rows 120–124 = 9.88–9.95R for trades near 18–22, 51, 95, 122, 208; `tops.py`), while later ones reach row 117–118.

### Resolution converted to price

TEXT gives no typical stop distance for the base strategy. What I used:
- INFERRED from the p.5 formula: a −1R bar requires `$R ≥ 0.25%` of price.
- TEXT p.14: TQQQ about $25 in February 2023.
- Assumed from memory, not in the paper: QQQ about $105 in early 2016 and about $300 in early 2023.
- INFERRED from Fig. 6: if the excess is the round-trip commission ($0.001/share ÷ $R), the February 2023 median excess of 0.008R implies a typical TQQQ stop of about $0.13 (0.5% of $25).

| | 1 px (0.0168R) in price | 1 cent in R / px | round-trip commission in R / px |
|---|---|---|---|
| QQQ 2016, full-size trade, $R ≥ $0.26 | ≥ 0.44 cent | ≤ 0.038R / ≤ 2.3 px | ≤ 0.004R / ≤ 0.23 px |
| QQQ 2023, full-size trade, $R ≥ $0.75 | ≥ 1.3 cent | ≤ 0.013R / ≤ 0.8 px | ≤ 0.0013R / ≤ 0.08 px |
| TQQQ Feb 2023, $R about $0.13 | 0.22 cent | 0.077R / 4.6 px | 0.008R / 0.5 px |

- Commission: not visible in Fig. 3 at pixel level (at most a quarter of a pixel). In Fig. 6 it is visible and is the natural reading of the excess that shrinks as the price rises, matched by the shortfall of the 10R winners. INFERRED: the size of the early excess (0.05R) needs stop distances of about 2 cents, i.e. split-adjusted TQQQ prices of a few dollars in 2016; the paper does not say which prices were used.
- One or two cents beyond the stop price:
  - Fig. 6: would be 5–9 px in 2023 and far more earlier. Nothing like that is present apart from trade 1002. A uniform overshoot of a cent is excluded for TQQQ, within the assumption about stop distance.
  - Fig. 3: two cents would be 1.6–4.6 px for trades with the smallest qualifying stops and would make the floor ragged, because the same cents are a different fraction of R on each day. The floor is smooth to 0.13 px, so a uniform two-cent overshoot is not compatible with it. One cent on days with wide stops (under 1 px) cannot be excluded.

### What the flat floor is evidence of

- The figure shows that the backtest books full-size stop-outs at −1R to within about 0.01R (Fig. 3), or −1R plus an amount that behaves like commission (Fig. 6).
- TEXT says why: the model assumes no slippage (p.6, p.14).
- So the floor is evidence about the simulation's assumption (exits booked at the stop price), and it agrees with the text. It is not evidence that real orders would be filled at the stop price, and it is not evidence against it either: the figure contains no fills. On the question of real execution it is not decisive.

## 5. Losses visibly beyond −1R

MEASURED (`floor.py`; crops `f3_outlier_trade1057.png`, `f6_outlier_trade1002.png`, `f6_zoom_left.png`):

| Figure | trade # | size | confidence | date if trade # = session number from 4 Jan 2016 (INFERRED) |
|---|---|---|---|---|
| 3 (QQQ) | 1057 (cols 1308–1309, a single 7/8-px bar) | runs into the bottom frame at −2R: loss ≥ 1.97R, true size unknown because the axis clips it | existence and position: high; size: lower bound only | 16 March 2020 |
| 6 (TQQQ) | 1002 (cols 1246–1247) | −1.48R (±0.01) | high | 24 December 2019 |
| 6 (TQQQ) | 115 | −1.12R | high that it is beyond −1.1R | 16 June 2016 |
| 6 (TQQQ) | 15 | −1.10R | same | 25 January 2016 |
| 6 (TQQQ) | 211 bars more than 1.5 px (0.025R) beyond −1R, all but 9 of them in trades 1–500; 64 of these beyond 0.05R | −1.03R to −1.10R | high as a population, ±0.01R per bar | January 2016 to December 2017 |

- Fig. 3 has no population of small overshoots: apart from trade 1057 every floor bar is within 1 px of −1R.
- Fig. 6 has many small overshoots (see section 4).
- The trade number is good to the bar (fit error well under one bar). The date mapping is an inference: it needs the series to be one slot per NYSE session starting 4 Jan 2016. Support: 1,795 slots = 1,795 sessions, and 5 slots (190, 509, 679, 898, 1023) have no visible bar in both figures, against 0.3 expected by chance.
- On slot 1057 Fig. 6 shows a gain of about +6.9R (`colprof.py`, `f6_trade1057_gain.png`) while Fig. 3 shows the ≥2R loss. On slot 1002 Fig. 3 shows −0.87R.
- TEXT: the only explanation offered for losses beyond −1R is commissions (p.8, the sentence on the cap at −1R). Nothing in the paper explains a loss of 1.5R or of 2R and more; the two outliers are not mentioned.

## 6. Figure or caption against the text

1. p.8 says the maximum daily loss is capped at −1R, slightly larger through commissions. Fig. 3 has one loss of at least 2R (clipped by the axis) and Fig. 6 one of −1.48R. A commission of $0.0005/share cannot produce either.
2. The y-axis lower limit of −2 cuts off the largest loss in Fig. 3, so the figure cannot show the maximum loss it is cited for.
3. Fig. 3's caption (and p.5) point to "Table 2" for the conditions; Table 2 (p.13) is performance statistics, the conditions are in Table 1 (p.6).
4. Axis says "trade #", caption says "daily PnL", text says 1,795 trades. The axis has 1,795 slots, equal to my count of sessions, and 21–24 slots per figure show no bar. INFERRED: the "1,795 trades" is a count of days, including days with no trade or near-zero PnL. The text says doji days are skipped but gives no number.
5. The slightly larger loss that p.8 puts down to commissions is not visible in Fig. 3 at pixel level, and in Fig. 6 the excess reaches 0.05–0.12R in 2016, which is more than slight.
6. Consistent with the text: 10R cap (no bar above 10R in either figure), Win Rate 24%, AveragePnL lines at 0.12R and 0.18R (text 0.13 and 0.18), losses that are usually a fraction of 1R in Fig. 3 (849 of 1343 losers are above −0.99R).

## Could not be determined

- The exact number of −1R days (only to about ±2%), and the number of stop-outs of any size.
- The true size of the Fig. 3 outlier (axis clipped at −2R).
- Calendar dates: the paper gives no date axis; the mapping above is inferred.
- Whether the Fig. 6 excess is commission: inferred from its pattern; the paper does not state the prices (adjusted or not) or the stop distances.
- Absolute position of the QQQ floor to better than about ±0.01R; hence whether the QQQ floor includes the commission.
- What caused the two outliers.
- Anything about real fills.

## Files

Scripts: `pdfobj.py`, `pagecontent.py`, `extract_img.py`, `text.swift`, `pdfpng.swift`, `crop.swift`, `rawcrop.py`, `axes.py`, `ticks.py`, `tickraw.py`, `rowprof.py`, `grid.py`, `geom.py`, `geom2.py`, `yscale.py`, `figlib.py`, `decode.py`, `summarize.py`, `inkcount.py`, `runs.py`, `floor.py`, `tops.py` (args: prefix, max row, min row), `colprof.py`, `sens.sh`.
Outputs: `paper_text.txt`, `img160.png/.rgb` (Fig. 3 native), `img195.png/.rgb` (Fig. 6 native), `f3_trades.tsv`, `f6_trades.tsv`, `summary_output.txt`, `floor_output_f3.txt`, `floor_output_f6.txt`, `checks_output.txt`.
Crops: `page_p8.png`, `page_p12.png`, `f3_zoom_left.png`, `f6_zoom_left.png`, `f6_zoom_right.png`, `f3_floor_mid.png`, `f6_floor_mid.png`, `f3_outlier_trade1057.png`, `f6_outlier_trade1002.png`, `f6_trade1057_gain.png`.

---

## 3. `supporting/b_halts.py`

````text
"""Auditor's own check, synthetic bars only: Strategy B on the four halt days, each partly halted
minute missing in turn without evidence. Same construction as the Strategy B block of
09_final_verification_v0.6.3/supporting/march_2020_halts.py, extended to 9 and 12 March."""
import copy, json, os, sys
ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "07_synthetic_prototype")
sys.path[:0] = [ROOT, os.path.join(ROOT, "tools")]; os.chdir(ROOT); sys.dont_write_bytecode = True
import fixture_format as ff
from engine import run as engine
from independent import run as second
D = {"feed": "1", "wait": "0", "proc": "1", "tx": "1"}
HALT = {"9 March": ("09:34:13", "09:49:13"), "12 March": ("09:35:44", "09:50:44"), "16 March": ("09:30:01", "09:45:01"), "18 March": ("12:56:17", "13:11:17")}
FULL = {"9 March": "09:35-09:48", "12 March": "09:36-09:49", "16 March": "09:31-09:44", "18 March": "12:57-13:10"}
PART = {"9 March": ["09:34", "09:49"], "12 March": ["09:35", "09:50"], "16 March": ["09:30", "09:45"], "18 March": ["12:56", "13:11"]}
c0 = json.load(open("fixtures/B/B-5.json"))["cases"][0]; b0 = ff.expand(c0["input"])
t = [d for d, _ in b0["calendar"]][16] if len(b0["calendar"]) > 16 else b0["calendar"][-1][0]
n = 0
for day in HALT:
    for more in ([], [PART[day][0]], [PART[day][1]]):
        d = copy.deepcopy(b0); whole = ff.span(FULL[day])
        d["primary"] = [r for r in d["primary"] if not (r[0] == t and r[1] in whole + more)]
        d["gaps"] = list(d["gaps"]) + [[t, x, "G-halt"] for x in whole] + [[t, x, "G-data"] for x in more]
        d["halts"] = [{"date": t, "start": HALT[day][0], "end": HALT[day][1]}]
        row = []
        for sid in ("B0-paper", "B1-paper", "B2-paper", "B1-exec.text", "B2-exec.code"):
            q = {"spec_id": sid}
            if "exec" in sid: q.update(entry_level="E1", delays=D, cost={"scenario": "S1"}, margin={"scenario": "M-maint-ref"})
            s, out = ff.full_run(c0, q), []
            for program in (engine, second):
                o = program(copy.deepcopy(d), copy.deepcopy(s)); x = o["sessions"]
                x = x if isinstance(x, list) else [dict(v, date=k) for k, v in x.items()]
                v = [v for v in x if v["date"] == t][0]
                out.append(("NO RETURN" if v["ret"] is None else ("zero" if float(v["ret"]) == 0 else "priced"), tuple(v["flags"])))
            assert out[0] == out[1], (day, sid, out); n += 1
            row.append("%s=%s%s" % (sid, out[0][0], (" [" + ",".join(out[0][1]) + "]") if out[0][1] else ""))
        print("%-9s missing %-6s | %s" % (day, more[0] if more else "none", " | ".join(row)))
print(n, "runs with each program; the two agree on return class and flags")
````

---

## 4. `supporting/b_halts_output.txt`

````text
9 March   missing none   | B0-paper=priced | B1-paper=priced | B2-paper=priced | B1-exec.text=priced | B2-exec.code=zero
9 March   missing 09:34  | B0-paper=priced | B1-paper=NO RETURN [data_quality_unresolved] | B2-paper=NO RETURN [data_quality_unresolved] | B1-exec.text=NO RETURN [data_quality_unresolved] | B2-exec.code=NO RETURN [data_quality_unresolved]
9 March   missing 09:49  | B0-paper=priced | B1-paper=NO RETURN [data_quality_unresolved] | B2-paper=NO RETURN [data_quality_unresolved] | B1-exec.text=NO RETURN [data_quality_unresolved] | B2-exec.code=NO RETURN [data_quality_unresolved]
12 March  missing none   | B0-paper=priced | B1-paper=priced | B2-paper=priced | B1-exec.text=priced | B2-exec.code=zero
12 March  missing 09:35  | B0-paper=priced | B1-paper=NO RETURN [data_quality_unresolved] | B2-paper=NO RETURN [data_quality_unresolved] | B1-exec.text=NO RETURN [data_quality_unresolved] | B2-exec.code=NO RETURN [data_quality_unresolved]
12 March  missing 09:50  | B0-paper=priced | B1-paper=NO RETURN [data_quality_unresolved] | B2-paper=NO RETURN [data_quality_unresolved] | B1-exec.text=NO RETURN [data_quality_unresolved] | B2-exec.code=NO RETURN [data_quality_unresolved]
16 March  missing none   | B0-paper=priced | B1-paper=priced | B2-paper=priced | B1-exec.text=priced | B2-exec.code=zero
16 March  missing 09:30  | B0-paper=NO RETURN [data_quality_unresolved] | B1-paper=NO RETURN [data_quality_unresolved] | B2-paper=NO RETURN [data_quality_unresolved] | B1-exec.text=NO RETURN [data_quality_unresolved] | B2-exec.code=NO RETURN [data_quality_unresolved]
16 March  missing 09:45  | B0-paper=priced | B1-paper=NO RETURN [data_quality_unresolved] | B2-paper=NO RETURN [data_quality_unresolved] | B1-exec.text=NO RETURN [data_quality_unresolved] | B2-exec.code=NO RETURN [data_quality_unresolved]
18 March  missing none   | B0-paper=priced [decision_price_carried] | B1-paper=priced [decision_price_carried,no_order_halt] | B2-paper=priced [decision_price_carried,no_order_halt] | B1-exec.text=priced [decision_price_carried,no_order_halt,scheduled_exit_approx] | B2-exec.code=zero [decision_price_carried]
18 March  missing 12:56  | B0-paper=NO RETURN [data_quality_unresolved] | B1-paper=NO RETURN [data_quality_unresolved] | B2-paper=NO RETURN [data_quality_unresolved] | B1-exec.text=NO RETURN [data_quality_unresolved] | B2-exec.code=NO RETURN [data_quality_unresolved]
18 March  missing 13:11  | B0-paper=priced [decision_price_carried] | B1-paper=NO RETURN [data_quality_unresolved,decision_price_carried,no_order_halt] | B2-paper=NO RETURN [data_quality_unresolved,decision_price_carried,no_order_halt] | B1-exec.text=NO RETURN [data_quality_unresolved,decision_price_carried,no_order_halt] | B2-exec.code=NO RETURN [data_quality_unresolved,decision_price_carried]
60 runs with each program; the two agree on return class and flags
````

---

## 5. `supporting/order_count.py`

````text
"""Auditor's check of REPORTING_REQUIREMENTS row 2.7 as corrected on 1 Jan 2027 (T-76), synthetic
fixture inputs only: is 'filled orders + one per scheduled exit' equal to two per trade in an -exec file?"""
import copy, glob, json, os, sys, collections
ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "07_synthetic_prototype")
sys.path[:0] = [ROOT, os.path.join(ROOT, "tools")]; os.chdir(ROOT); sys.dont_write_bytecode = True
import fixture_format as ff
from engine import run as engine
D = {"feed": "1", "wait": "0", "proc": "1", "tx": "1"}
def tally(strategy, sids):
    tot = collections.Counter(); outcomes = collections.Counter(); exits = collections.Counter()
    for f in sorted(glob.glob("fixtures/%s/*.json" % strategy)):
        for c in json.load(open(f))["cases"]:
            for sid in sids:
                q = {"spec_id": sid, "entry_level": "E1", "delays": D, "cost": {"scenario": "S1"}, "margin": {"scenario": "M-maint-ref"}}
                if strategy == "A": q["lambda_stop"] = "1"
                try:
                    o = engine(ff.expand(copy.deepcopy(c["input"])), ff.full_run(c, q))
                except Exception as e:
                    tot["error"] += 1; continue
                if o.get("status") != "completed": tot["not completed"] += 1; continue
                tot["runs"] += 1; tot["trades"] += len(o["trades"])
                for r in o["orders"]: outcomes[r["outcome"]] += 1
                for t in o["trades"]: exits[str(t.get("exit_type"))] += 1
    return tot, outcomes, exits
for strategy, sids in (("B", ["B1-exec.text", "B2-exec.code"]), ("A", ["A1-exec", "A2-exec"])):
    tot, outcomes, exits = tally(strategy, sids)
    print(strategy, dict(tot)); print("  order outcomes:", dict(outcomes)); print("  trade exit types:", dict(exits))
````

---

## 6. `supporting/order_count_output.txt`

````text
B {'runs': 426, 'trades': 526}
  order outcomes: {'filled': 582, 'unobservable': 8, 'expired': 6, 'data_quality_unresolved': 16}
  trade exit types: {'scheduled': 403, 'signal': 56, 'None': 67}
A {'runs': 276, 'trades': 270}
  order outcomes: {'filled': 298, 'expired': 8, 'data_quality_unresolved': 18, 'unobservable': 6}
  trade exit types: {'scheduled': 116, 'through_stop': 28, 'target': 50, 'stop': 26, 'None': 50}
````

---

## 7. `supporting/ink_count_figure3.py`

````text
"""Auditor's own cross-check on the native image of Figure 3 (2127 x 975 RGB, extracted losslessly
from the PDF by the figure reader): how many bars reach each row near -1R? Coverage of a pixel by
the bar colour (0,114,189) over white is 1 - R/255. Sum over a row / bar width (0.883 px) = bars."""
import sys
W, H = 2127, 975
d = open(sys.argv[1], 'rb').read(); assert len(d) == W * H * 3
def row(y):
    cov = cols = half = 0.0
    for x in range(146, 2120):                       # inside the frame
        r, g, b = d[(y * W + x) * 3:(y * W + x) * 3 + 3]
        if b > r + 40 and g < 250:                    # bluish pixel: bar ink (skips grey grid, red line)
            c = 1 - r / 255.0; cov += c; cols += 1; half += c >= 0.5
    return cov, int(cols), int(half)
print("row   R      bars=ink/0.883  coloured_cols  half_covered_cols")
for y in (742, 748, 760, 764, 766, 768, 770, 771, 772, 773, 774, 776, 780):
    cov, cols, half = row(y)
    print("%3d  %+.3f  %7.0f         %5d          %5d" % (y, -(y + 0.5 - 712.25) / 59.5, cov / 0.883, cols, half))
````

---

## 8. `supporting/ink_count_figure3_output.txt`

````text
row   R      bars=ink/0.883  coloured_cols  half_covered_cols
742  -0.508      965          1243           1040
748  -0.609      850          1101            919
760  -0.811      644           854            690
764  -0.878      583           774            626
766  -0.912      552           736            592
768  -0.945      531           709            572
770  -0.979      504           671            544
771  -0.996      502           656            533
772  -1.013      261           563            100
773  -1.029        1             2              1
774  -1.046        1             2              1
776  -1.080        1             2              1
780  -1.147        1             2              1
````

---

## 9. `supporting/traces_of_the_final_check/compare_ordinary_seeds_9000_9003_output.txt`

````text
3 data sets, 378 runs, 14280 sessions, 55332 decisions, 6391 orders, 10697 trades: 0 runs differ
````

---

## 10. `supporting/traces_of_the_final_check/compare_rare_seeds_9200_9204_output.txt`

````text
4 data sets, 380 runs, 14038 sessions, 54797 decisions, 2902 orders, 8487 trades: 0 runs differ
````

---

## 11. `supporting/traces_of_the_final_check/entry_level_nobody_built.py`

````text
"""Entry level that nobody built (correction 22): the 48 tries of the final verification report
(script of 1 January 2027; only the default folder was added). Six -exec files x two ways of
putting EQ into entry_levels x two programs x two requested levels. Works on temporary copies of
the specification files; the real ones are not touched. Synthetic data."""
import os,sys,re,json,shutil,importlib,random,tempfile
sys.dont_write_bytecode=True
ROOT=os.path.abspath(sys.argv[1] if len(sys.argv)>1 else os.path.join(os.path.dirname(os.path.abspath(__file__)),"..","..","..","07_synthetic_prototype")); sys.path[:0]=[ROOT,os.path.join(ROOT,"tools")]
import runs, synthetic
BLOCK=re.compile(r"(```json\n)(.*?)(\n```)",re.S)
data=synthetic.dataset(3)
def job(sid,level=None):
    for r,t in runs.run_list(data,random.Random(3),every_setting=False):
        if r["spec_id"]==sid and (level is None or r["entry_level"]==level or level=="EQ"):
            r=dict(r)
            if level: r["entry_level"]=level
            return r,t
def go(impl,folder,r,t):
    os.environ["SPECS_DIR"]=folder
    for m in [m for m in sys.modules if m==impl or m.startswith(impl+".")]: del sys.modules[m]
    try: o=importlib.import_module(impl).run(data,r,test_inputs=t)
    except Exception as e: return "stopped %s: %s"%(type(e).__name__,str(e)[:110])
    if o["status"]=="refused": return "refused: %s"%o["refusal"]
    return "ran, %d trades, cell=%s"%(len(o["trades"]),str(o["cell"])[:0])
specs=os.path.join(ROOT,"specs")
print("== unmodified"); 
for impl in ("engine","independent"):
    res={}
    for sid in runs.ids():
        r,t=job(sid); res[sid]=go(impl,specs,r,t)
    print(impl,len(res),"files;", sum(v.startswith("ran") for v in res.values()),"ran;", {k:v for k,v in res.items() if not v.startswith("ran")})
print("== EQ in entry_levels")
for sid in ("B1-exec.text","B1-exec.code","B2-exec.text","B2-exec.code","A1-exec","A2-exec"):
  for how in ("append","replace last"):
    tmp=tempfile.mkdtemp(); f=os.path.join(tmp,"specs"); shutil.copytree(specs,f)
    p=os.path.join(f,sid+".md"); tx=open(p,encoding="utf-8").read(); s=json.loads(BLOCK.search(tx).group(2))
    L=s["fixed"]["entry_levels"]; s["fixed"]["entry_levels"]=L+["EQ"] if how=="append" else L[:-1]+["EQ"]
    n=json.dumps(s,indent=1,ensure_ascii=False)
    open(p,"w",encoding="utf-8").write(BLOCK.sub(lambda m:m.group(1)+n+m.group(3),tx,1))
    for impl in ("engine","independent"):
        for lev in ("E0","EQ"):
            r,t=job(sid,lev); print(sid,how,impl,"run at",lev,"->",go(impl,f,r,t))
    shutil.rmtree(tmp)
````

---

## 12. `supporting/traces_of_the_final_check/entry_level_nobody_built_output.txt`

````text
== unmodified
engine 19 files; 19 ran; {}
independent 19 files; 19 ran; {}
== EQ in entry_levels
B1-exec.text append engine run at E0 -> stopped NotBuiltFor: B1-exec.text: entry_levels = ['E0', 'E1', 'EQ']
B1-exec.text append engine run at EQ -> stopped NotBuiltFor: B1-exec.text: entry_levels = ['E0', 'E1', 'EQ']
B1-exec.text append independent run at E0 -> stopped SpecError: B1-exec.text: fixed.entry_levels is ['E0', 'E1', 'EQ']; this program implements [['E0', 'E1']]
B1-exec.text append independent run at EQ -> stopped SpecError: B1-exec.text: fixed.entry_levels is ['E0', 'E1', 'EQ']; this program implements [['E0', 'E1']]
B1-exec.text replace last engine run at E0 -> stopped NotBuiltFor: B1-exec.text: entry_levels = ['E0', 'EQ']
B1-exec.text replace last engine run at EQ -> stopped NotBuiltFor: B1-exec.text: entry_levels = ['E0', 'EQ']
B1-exec.text replace last independent run at E0 -> stopped SpecError: B1-exec.text: fixed.entry_levels is ['E0', 'EQ']; this program implements [['E0', 'E1']]
B1-exec.text replace last independent run at EQ -> stopped SpecError: B1-exec.text: fixed.entry_levels is ['E0', 'EQ']; this program implements [['E0', 'E1']]
B1-exec.code append engine run at E0 -> stopped NotBuiltFor: B1-exec.code: entry_levels = ['E0', 'E1', 'EQ']
B1-exec.code append engine run at EQ -> stopped NotBuiltFor: B1-exec.code: entry_levels = ['E0', 'E1', 'EQ']
B1-exec.code append independent run at E0 -> stopped SpecError: B1-exec.code: fixed.entry_levels is ['E0', 'E1', 'EQ']; this program implements [['E0', 'E1']]
B1-exec.code append independent run at EQ -> stopped SpecError: B1-exec.code: fixed.entry_levels is ['E0', 'E1', 'EQ']; this program implements [['E0', 'E1']]
B1-exec.code replace last engine run at E0 -> stopped NotBuiltFor: B1-exec.code: entry_levels = ['E0', 'EQ']
B1-exec.code replace last engine run at EQ -> stopped NotBuiltFor: B1-exec.code: entry_levels = ['E0', 'EQ']
B1-exec.code replace last independent run at E0 -> stopped SpecError: B1-exec.code: fixed.entry_levels is ['E0', 'EQ']; this program implements [['E0', 'E1']]
B1-exec.code replace last independent run at EQ -> stopped SpecError: B1-exec.code: fixed.entry_levels is ['E0', 'EQ']; this program implements [['E0', 'E1']]
B2-exec.text append engine run at E0 -> stopped NotBuiltFor: B2-exec.text: entry_levels = ['E0', 'E1', 'EQ']
B2-exec.text append engine run at EQ -> stopped NotBuiltFor: B2-exec.text: entry_levels = ['E0', 'E1', 'EQ']
B2-exec.text append independent run at E0 -> stopped SpecError: B2-exec.text: fixed.entry_levels is ['E0', 'E1', 'EQ']; this program implements [['E0', 'E1']]
B2-exec.text append independent run at EQ -> stopped SpecError: B2-exec.text: fixed.entry_levels is ['E0', 'E1', 'EQ']; this program implements [['E0', 'E1']]
B2-exec.text replace last engine run at E0 -> stopped NotBuiltFor: B2-exec.text: entry_levels = ['E0', 'EQ']
B2-exec.text replace last engine run at EQ -> stopped NotBuiltFor: B2-exec.text: entry_levels = ['E0', 'EQ']
B2-exec.text replace last independent run at E0 -> stopped SpecError: B2-exec.text: fixed.entry_levels is ['E0', 'EQ']; this program implements [['E0', 'E1']]
B2-exec.text replace last independent run at EQ -> stopped SpecError: B2-exec.text: fixed.entry_levels is ['E0', 'EQ']; this program implements [['E0', 'E1']]
B2-exec.code append engine run at E0 -> stopped NotBuiltFor: B2-exec.code: entry_levels = ['E0', 'E1', 'EQ']
B2-exec.code append engine run at EQ -> stopped NotBuiltFor: B2-exec.code: entry_levels = ['E0', 'E1', 'EQ']
B2-exec.code append independent run at E0 -> stopped SpecError: B2-exec.code: fixed.entry_levels is ['E0', 'E1', 'EQ']; this program implements [['E0', 'E1']]
B2-exec.code append independent run at EQ -> stopped SpecError: B2-exec.code: fixed.entry_levels is ['E0', 'E1', 'EQ']; this program implements [['E0', 'E1']]
B2-exec.code replace last engine run at E0 -> stopped NotBuiltFor: B2-exec.code: entry_levels = ['E0', 'EQ']
B2-exec.code replace last engine run at EQ -> stopped NotBuiltFor: B2-exec.code: entry_levels = ['E0', 'EQ']
B2-exec.code replace last independent run at E0 -> stopped SpecError: B2-exec.code: fixed.entry_levels is ['E0', 'EQ']; this program implements [['E0', 'E1']]
B2-exec.code replace last independent run at EQ -> stopped SpecError: B2-exec.code: fixed.entry_levels is ['E0', 'EQ']; this program implements [['E0', 'E1']]
A1-exec append engine run at E0 -> stopped NotBuiltFor: A1-exec: entry_levels = ['E0', 'E1', 'E2', 'EQ']
A1-exec append engine run at EQ -> stopped NotBuiltFor: A1-exec: entry_levels = ['E0', 'E1', 'E2', 'EQ']
A1-exec append independent run at E0 -> stopped SpecError: A1-exec: fixed.entry_levels is ['E0', 'E1', 'E2', 'EQ']; this program implements [['E0', 'E1', 'E2']]
A1-exec append independent run at EQ -> stopped SpecError: A1-exec: fixed.entry_levels is ['E0', 'E1', 'E2', 'EQ']; this program implements [['E0', 'E1', 'E2']]
A1-exec replace last engine run at E0 -> stopped NotBuiltFor: A1-exec: entry_levels = ['E0', 'E1', 'EQ']
A1-exec replace last engine run at EQ -> stopped NotBuiltFor: A1-exec: entry_levels = ['E0', 'E1', 'EQ']
A1-exec replace last independent run at E0 -> stopped SpecError: A1-exec: fixed.entry_levels is ['E0', 'E1', 'EQ']; this program implements [['E0', 'E1', 'E2']]
A1-exec replace last independent run at EQ -> stopped SpecError: A1-exec: fixed.entry_levels is ['E0', 'E1', 'EQ']; this program implements [['E0', 'E1', 'E2']]
A2-exec append engine run at E0 -> stopped NotBuiltFor: A2-exec: entry_levels = ['E0', 'E1', 'E2', 'EQ']
A2-exec append engine run at EQ -> stopped NotBuiltFor: A2-exec: entry_levels = ['E0', 'E1', 'E2', 'EQ']
A2-exec append independent run at E0 -> stopped SpecError: A2-exec: fixed.entry_levels is ['E0', 'E1', 'E2', 'EQ']; this program implements [['E0', 'E1', 'E2']]
A2-exec append independent run at EQ -> stopped SpecError: A2-exec: fixed.entry_levels is ['E0', 'E1', 'E2', 'EQ']; this program implements [['E0', 'E1', 'E2']]
A2-exec replace last engine run at E0 -> stopped NotBuiltFor: A2-exec: entry_levels = ['E0', 'E1', 'EQ']
A2-exec replace last engine run at EQ -> stopped NotBuiltFor: A2-exec: entry_levels = ['E0', 'E1', 'EQ']
A2-exec replace last independent run at E0 -> stopped SpecError: A2-exec: fixed.entry_levels is ['E0', 'E1', 'EQ']; this program implements [['E0', 'E1', 'E2']]
A2-exec replace last independent run at EQ -> stopped SpecError: A2-exec: fixed.entry_levels is ['E0', 'E1', 'EQ']; this program implements [['E0', 'E1', 'E2']]
````

---

## 13. `supporting/traces_of_the_final_check/order_counts_strategy_b.py`

````text
"""Order counts behind row 2 of the final verification report and T-76 (script of 1 January 2027,
published later; only the folder path was made relative). Strategy B files only: see the line
`if s[0]!="B": continue`. Synthetic data, both programs."""
import os, sys
sys.dont_write_bytecode = True
P = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "07_synthetic_prototype"))
import random, collections
sys.path[:0]=[P,P+"/tools"]; os.chdir(P)
import runs,synthetic
from engine import run as r1
from independent import run as r2
T=collections.Counter(); bad=collections.Counter()
for seed in (3,5,7,11):
    data=synthetic.dataset(seed)
    for r,t in runs.run_list(data,random.Random(3),every_setting=False):
        s=r["spec_id"]
        if s[0]!="B": continue
        for name,prog in (("engine",r1),("second",r2)):
            o=prog(data,r,test_inputs=t); tr=o["trades"]
            if "exec" in s:
                filled=sum(1 for x in o["orders"] if x["outcome"]=="filled")
                sched=sum(1 for x in tr if "sched" in str(x.get("exit_type","")))
                T[name,"exec","trades"]+=len(tr); T[name,"exec","2 x trades"]+=2*len(tr); T[name,"exec","filled"]+=filled; T[name,"exec","scheduled exits"]+=sched
                if filled+sched!=2*len(tr): bad[name,s]+=1
            elif "code" in s:
                T[name,"code","sess.orders"]+=sum((x.get("orders") or 0) for x in o["sessions"]); T[name,"code","decisions with action"]+=sum(1 for d in o["decisions"] if "action" in d)
                T[name,"code","decisions"]+=len(o["decisions"]); T[name,"code","trades"]+=len(tr or [])
                bd=collections.defaultdict(list)
                for x in tr or []: bd[x["date"]].append(x)
                pos=0; rs=0
                for x in tr or []: pass
                T[name,"code","reversals from trades"]+=sum(1 for L in bd.values() for a,b in zip(L,L[1:]) if a["exit_bar"]==b["entry_bar"] and a["side"]!=b["side"])
            else:
                T[name,"paper","trades"]+=len(tr); bd=collections.defaultdict(list)
                for x in tr: bd[x["date"]].append(x)
                T[name,"paper","reversals from trades"]+=sum(1 for L in bd.values() for a,b in zip(L,L[1:]) if a["exit_bar"]==b["entry_bar"] and a["side"]!=b["side"])
                T[name,"paper","reverse actions"]+=sum(1 for d in o["decisions"] if "reverse" in d["action"])
print({x["exit_type"] for x in tr or []})
for k,v in sorted(T.items()): print(k,v)
print("runs where filled + scheduled exits is not 2 x trades:",dict(bad))
````

---

## 14. `supporting/traces_of_the_final_check/order_counts_strategy_b_output.txt`

````text
{'signal', 'scheduled'}
('engine', 'code', 'decisions') 5648
('engine', 'code', 'decisions with action') 0
('engine', 'code', 'reversals from trades') 0
('engine', 'code', 'sess.orders') 960
('engine', 'code', 'trades') 480
('engine', 'exec', '2 x trades') 1548
('engine', 'exec', 'filled') 1304
('engine', 'exec', 'scheduled exits') 236
('engine', 'exec', 'trades') 774
('engine', 'paper', 'reversals from trades') 5
('engine', 'paper', 'reverse actions') 5
('engine', 'paper', 'trades') 269
('second', 'code', 'decisions') 5648
('second', 'code', 'decisions with action') 0
('second', 'code', 'reversals from trades') 0
('second', 'code', 'sess.orders') 960
('second', 'code', 'trades') 480
('second', 'exec', '2 x trades') 1548
('second', 'exec', 'filled') 1304
('second', 'exec', 'scheduled exits') 236
('second', 'exec', 'trades') 774
('second', 'paper', 'reversals from trades') 5
('second', 'paper', 'reverse actions') 5
('second', 'paper', 'trades') 269
runs where filled + scheduled exits is not 2 x trades: {('engine', 'B1-exec.text'): 2, ('second', 'B1-exec.text'): 2, ('engine', 'B1-exec.code'): 2, ('second', 'B1-exec.code'): 2, ('engine', 'B2-exec.text'): 2, ('second', 'B2-exec.text'): 2, ('engine', 'B2-exec.code'): 2, ('second', 'B2-exec.code'): 2}
````

---

## 15. `supporting/traces_of_the_final_check/order_counts_trades_without_exit.py`

````text
"""Companion of order_counts_strategy_b.py: which Strategy B -exec trades have no exit (script of
1 January 2027; only the folder path was made relative). Synthetic data, engine only."""
import os, sys
sys.dont_write_bytecode = True
P = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "07_synthetic_prototype"))
import random, collections
sys.path[:0]=[P,P+"/tools"]; os.chdir(P)
import runs,synthetic
from engine import run as r1
n=0; T=collections.Counter()
for seed in (3,5,7,11):
    data=synthetic.dataset(seed)
    for r,t in runs.run_list(data,random.Random(3),every_setting=False):
        if not(r["spec_id"][0]=="B" and "exec" in r["spec_id"]): continue
        o=r1(data,r,test_inputs=t)
        fo={(x["date"],x["kind"],x["fill_ref_bar_start_ts"][-8:-3] if x["fill_ref_bar_start_ts"] else None) for x in o["orders"] if x["outcome"]=="filled"}
        for x in o["trades"]: T[x["exit_type"],x["exit_price"] is None]+=1
        f=sum(1 for x in o["orders"] if x["outcome"]=="filled"); s=sum("sched" in str(x["exit_type"]) for x in o["trades"])
        if f+s!=2*len(o["trades"]) and n<2:
            n+=1; print(r["spec_id"],r["entry_level"],f,s,2*len(o["trades"]))
            print([ (x["date"],x["exit_type"],x["exit_price"],x["flags"]) for x in o["trades"] if "sched" not in str(x["exit_type"])][:6]); print(collections.Counter(x["outcome"] for x in o["orders"]))
            print([(x["date"],x["kind"],x["outcome"],x["gap_class"]) for x in o["orders"] if x["outcome"]!="filled"])
print(T)
````

---

## 16. `supporting/traces_of_the_final_check/order_counts_trades_without_exit_output.txt`

````text
B1-exec.text E0 37 8 46
[('2099-01-29', 'signal', 112.59, []), ('2099-01-30', 'signal', 113.6, []), ('2099-02-03', 'signal', 114.35, []), ('2099-02-06', 'signal', 109.35, []), ('2099-02-06', 'signal', 110.19, []), ('2099-02-12', 'signal', 103.45, [])]
Counter({'filled': 37})
[]
B1-exec.text E1 32 7 40
[('2099-02-03', 'signal', 114.33, []), ('2099-02-06', 'signal', 109.66, []), ('2099-02-06', 'signal', 110.34, []), ('2099-02-12', 'signal', 103.38, []), ('2099-02-12', 'signal', 103.99, []), ('2099-02-12', 'signal', 105.13, [])]
Counter({'filled': 32})
[]
Counter({('signal', False): 530, ('scheduled', False): 236, (None, True): 8})
````

---

## 17. `supporting/figure_measurement/axes.py`

````text
# Locate the axes frame, y ticks and x ticks in native pixels.
import sys
pre=sys.argv[1]
W,H=map(int,open(pre+'.dim').read().split()); d=open(pre+'.rgb','rb').read()
def px(x,y): 
    i=(y*W+x)*3; return d[i],d[i+1],d[i+2]
def dark(x,y):
    r,g,b=px(x,y); return r<110 and g<110 and b<110
# rows with many dark pixels -> horizontal frame lines
rowc=[sum(1 for x in range(W) if dark(x,y)) for y in range(H)]
colc=[sum(1 for y in range(H) if dark(x,y)) for x in range(W)]
print('rows with >60% dark:',[(y,rowc[y]) for y in range(H) if rowc[y]>0.6*W])
print('cols with >60% dark:',[(x,colc[x]) for x in range(W) if colc[x]>0.6*H])
# print exact colours along frame
````

---

## 18. `supporting/figure_measurement/checks_output.txt`

````text
Figure 3 (QQQ) mean samples per bar 7.064
 row  R(row centre)  ink_bars  cols>=1/8  cols>=4/8  masked_cols
 714  -0.0294   1332.4   1711   1451     2
 715  -0.0462   1328.9   1708   1447     2
 716  -0.0630   1327.6   1706   1446     2
 759  -0.7858    673.7    975    712     0
 760  -0.8026    655.4    943    692     0
 761  -0.8194    638.9    927    673     0
 762  -0.8362    621.8    901    657     0
 763  -0.8530    608.5    878    644     0
 764  -0.8698    595.6    866    628     0
 765  -0.8866    576.6    844    608     0
 766  -0.9034    562.4    819    594     0
 767  -0.9202    548.9    800    581     0
 768  -0.9370    542.0    789    574     0
 769  -0.9538    526.2    768    559     0
 770  -0.9706    514.6    750    546     0
 771  -0.9874    491.5    720    520    17
 772  -1.0043    254.6    700    100    37
 773  -1.0211      1.0      2      1     2
 774  -1.0379      1.0      2      1     0
 775  -1.0547      1.0      2      1     0
 776  -1.0715      1.0      2      1     0
 777  -1.0883      1.0      2      1     0
Figure 6 (TQQQ) mean samples per bar 7.056
 row  R(row centre)  ink_bars  cols>=1/8  cols>=4/8  masked_cols
 716  -0.0335   1331.1   1705   1441     2
 717  -0.0503   1329.7   1704   1439     2
 718  -0.0670   1329.2   1704   1439     2
 761  -0.7877   1239.5   1626   1343     1
 762  -0.8045   1233.1   1620   1337     1
 763  -0.8213   1226.4   1613   1329     1
 764  -0.8380   1223.6   1611   1326     1
 765  -0.8548   1221.4   1608   1323     1
 766  -0.8715   1220.0   1606   1322     1
 767  -0.8883   1216.0   1603   1318     1
 768  -0.9051   1212.7   1599   1314     1
 769  -0.9218   1207.7   1596   1307     1
 770  -0.9386   1203.5   1590   1304     1
 771  -0.9553   1193.3   1584   1295     3  (red line row)
 772  -0.9721   1188.1   1580   1290     0  (red line row)
 773  -0.9889   1164.7   1477   1248     2  (red line row)
 774  -1.0056    863.9   1527    824    37
 775  -1.0224    284.8    557    269    13
 776  -1.0392    134.0    263    123     0
 777  -1.0559     59.4    126     54     0
 778  -1.0727     22.1     55     16     0
 779  -1.0894      7.5     18      6     0
Figure 3 (QQQ) row 770 : columns with any bar colour 750 ; columns >= half covered 546 ; connected runs of coloured columns 215 ; ink/7.064 = 514.6 bars ; per-trade decode (bars passing fully through this row): 507
   geometry: 1356 of 1795 bars span two pixel columns; 1170 of 1980 plot columns receive samples from two different bars
Figure 6 (TQQQ) row 770 : columns with any bar colour 1590 ; columns >= half covered 1304 ; connected runs of coloured columns 248 ; ink/7.056 = 1203.5 bars ; per-trade decode (bars passing fully through this row): 1206
   geometry: 1356 of 1795 bars span two pixel columns; 1172 of 1978 plot columns receive samples from two different bars
img160 n feasible 20171
  px per R: 59.455 .. 59.538 (mid 59.497)
  row-centre of 0R : 712.00 .. 712.50 (mid 712.25)
  row-centre of -1R: 771.50 .. 772.00 (mid 771.75)
  row-centre of 10R: 117.00 .. 117.50 (mid 117.25)
  naive frame interpolation: s=59.462  y(-1R)=771.54
img195 n feasible 8974
  px per R: 59.637 .. 59.692 (mid 59.664)
  row-centre of 0R : 713.83 .. 714.17 (mid 714.00)
  row-centre of -1R: 773.50 .. 773.83 (mid 773.67)
  row-centre of 10R: 117.17 .. 117.50 (mid 117.33)
  naive frame interpolation: s=59.615  y(-1R)=773.38
img160 rows 714 829 total residual (eighths) loss side: 28096 over 116 rows;  | shift=-0.0625 wfrac=0.79 floor_or_beyond=456 within1.2px_above=19 losers=1416 winners=428
img160 rows 714 829 total residual (eighths) loss side: 28150 over 116 rows;  | shift=-0.0625 wfrac=0.80 floor_or_beyond=448 within1.2px_above=20 losers=1417 winners=428
img160 rows 714 829 total residual (eighths) loss side: 27650 over 116 rows;  | shift=-0.0625 wfrac=0.81 floor_or_beyond=445 within1.2px_above=20 losers=1413 winners=428
img160 rows 714 829 total residual (eighths) loss side: 8639 over 116 rows;  | shift=0 wfrac=0.79 floor_or_beyond=494 within1.2px_above=17 losers=1349 winners=428
img160 rows 714 829 total residual (eighths) loss side: 7392 over 116 rows;  | shift=0 wfrac=0.80 floor_or_beyond=491 within1.2px_above=16 losers=1343 winners=428
img160 rows 714 829 total residual (eighths) loss side: 7551 over 116 rows;  | shift=0 wfrac=0.81 floor_or_beyond=489 within1.2px_above=15 losers=1343 winners=428
img160 rows 714 829 total residual (eighths) loss side: 26746 over 116 rows;  | shift=0.0625 wfrac=0.79 floor_or_beyond=466 within1.2px_above=15 losers=1414 winners=428
img160 rows 714 829 total residual (eighths) loss side: 26457 over 116 rows;  | shift=0.0625 wfrac=0.80 floor_or_beyond=454 within1.2px_above=15 losers=1408 winners=428
img160 rows 714 829 total residual (eighths) loss side: 25986 over 116 rows;  | shift=0.0625 wfrac=0.81 floor_or_beyond=448 within1.2px_above=15 losers=1406 winners=428
img195 rows 716 831 total residual (eighths) loss side: 35089 over 116 rows;  | shift=-0.0625 wfrac=0.79 floor_or_beyond=1133 within1.2px_above=9 losers=1412 winners=433
img195 rows 716 831 total residual (eighths) loss side: 35207 over 116 rows;  | shift=-0.0625 wfrac=0.80 floor_or_beyond=1119 within1.2px_above=9 losers=1411 winners=433
img195 rows 716 831 total residual (eighths) loss side: 34754 over 116 rows;  | shift=-0.0625 wfrac=0.81 floor_or_beyond=1106 within1.2px_above=8 losers=1413 winners=433
img195 rows 716 831 total residual (eighths) loss side: 11870 over 116 rows;  | shift=0 wfrac=0.79 floor_or_beyond=1187 within1.2px_above=11 losers=1349 winners=433
img195 rows 716 831 total residual (eighths) loss side: 6487 over 116 rows;  | shift=0 wfrac=0.80 floor_or_beyond=1186 within1.2px_above=11 losers=1343 winners=433
img195 rows 716 831 total residual (eighths) loss side: 9027 over 116 rows;  | shift=0 wfrac=0.81 floor_or_beyond=1179 within1.2px_above=11 losers=1340 winners=433
img195 rows 716 831 total residual (eighths) loss side: 34035 over 116 rows;  | shift=0.0625 wfrac=0.79 floor_or_beyond=1126 within1.2px_above=11 losers=1419 winners=433
img195 rows 716 831 total residual (eighths) loss side: 34353 over 116 rows;  | shift=0.0625 wfrac=0.80 floor_or_beyond=1109 within1.2px_above=10 losers=1421 winners=433
img195 rows 716 831 total residual (eighths) loss side: 33937 over 116 rows;  | shift=0.0625 wfrac=0.81 floor_or_beyond=1105 within1.2px_above=10 losers=1417 winners=433
````

---

## 19. `supporting/figure_measurement/colprof.py`

````text
# Top of a gain bar in a given column: first row (going up from the zero line) where bar coverage vanishes.
import sys
sys.path.insert(0,'.')
from figlib import Fig
pre=sys.argv[1]; f=Fig(pre); YC={'img160':(712.25,59.497),'img195':(714.00,59.664)}[pre]
for x in map(int,sys.argv[2:]):
    prev=None; segs=[]
    for y in range(f.zero-2,f.T+1,-1):
        r,g,b=f.px(x,y); c=round((b-g)*8.0/75.0) if abs(r-g)>2 or (r,g,b)==(255,255,255) else -1
        if c!=prev: segs.append((y,c)); prev=c
    print(pre,'col',x,'coverage segments going up (row, eighths; -1 = line/grid pixel):',segs[:14])
    tops=[y for y,c in segs if c==0]
    if tops: print('   first empty row',tops[0],'-> top edge about %.2fR'%((YC[0]+0.5-(tops[0]+1))/YC[1]))
````

---

## 20. `supporting/figure_measurement/crop.swift`

````text
import Foundation
import PDFKit
import AppKit
let a = CommandLine.arguments
let doc = PDFDocument(url: URL(fileURLWithPath: a[1]))!
let page = doc.page(at: Int(a[2])!-1)!
let s = CGFloat(Double(a[3])!)
let b = page.bounds(for: .mediaBox)
let x0 = CGFloat(Double(a[4])!), y0 = CGFloat(Double(a[5])!), w = CGFloat(Double(a[6])!), h = CGFloat(Double(a[7])!)
let rep = NSBitmapImageRep(bitmapDataPlanes: nil, pixelsWide: Int(w*s), pixelsHigh: Int(h*s), bitsPerSample: 8, samplesPerPixel: 4, hasAlpha: true, isPlanar: false, colorSpaceName: .deviceRGB, bytesPerRow: 0, bitsPerPixel: 0)!
let ctx = NSGraphicsContext(bitmapImageRep: rep)!
let c = ctx.cgContext
c.setFillColor(NSColor.white.cgColor); c.fill(CGRect(x:0,y:0,width:w*s,height:h*s))
c.scaleBy(x: s, y: s); c.translateBy(x: -x0, y: -(b.height - y0 - h))
page.draw(with: .mediaBox, to: c)
try! rep.representation(using: .png, properties: [:])!.write(to: URL(fileURLWithPath: a[8]))
print(b)
````

---

## 21. `supporting/figure_measurement/decode.py`

````text
# Per-trade reconstruction of the loss side of the bar chart from the anti-aliased raster.
# Model: bar i (i=1..N) is a rectangle centred at X_i = xt0+0.5+delta+i*pitch, width 0.8*pitch, from the zero baseline down
# to its PnL.  Each pixel has 8 sub-samples at x=k+(j+0.5)/8; observed bar coverage (eighths) of pixel (k,y) =
# sum over bars of n_i(k)*v_i(y), v_i(y) in {0,1/8..1} = vertical coverage of row y (1 inside, fraction in the end row).
# Rows are decoded top-down with a Viterbi pass along the chain of bars; a bar can only continue where it was full above.
# usage: python3 -I decode.py prefix out.tsv
import sys
sys.path.insert(0,'.')
from figlib import Fig
GEOM={'img160':(-0.28125,1.10387,0.80),'img195':(-0.28125,1.10276,0.80)}
# vertical calibration mid-points from yscale.py (row-centre coords): (row of 0R, px per R)
YCAL={'img160':(712.25,59.497),'img195':(714.00,59.664)}
pre=sys.argv[1]; f=Fig(pre); delta,pitch,wfrac=GEOM[pre]; N=1795
y0c,s=YCAL[pre]
if len(sys.argv)>3: delta+=float(sys.argv[3]); wfrac=float(sys.argv[4])
RHO={f.red[0]:90/255.0,f.red[0]+1:179/255.0,f.red[1]:90/255.0}
def cov(x,y):
    r,g,b=f.px(x,y)
    rho=RHO.get(y,0.0)
    if rho==0.0 and r>b+12: return None            # red text label
    if r<100 and b<140 and (rho==0.0 or x<f.L+24 or x>f.R-24): return None                 # dark tick / frame / baseline
    return (b-g)*8.0/(75.0*(1-rho))
# geometry: samples per (bar, column)
bars=[None]*(N+2)
colbars={}
for i in range(1,N+1):
    c=f.xt0+0.5+delta+i*pitch; a=c-wfrac*pitch/2; b=c+wfrac*pitch/2
    lst=[]
    for k in (int(a),int(a)+1):
        n=sum(1 for j in range(8) if a<=k+(j+0.5)/8<b)
        if n and f.L<k<f.R: lst.append((k,n)); colbars.setdefault(k,[]).append((i,n))
    bars[i]=lst
def decode_rows(rows, alive0=None, binary=False, chain=False):
    """returns v[y][i] list (eighths 0..8)"""
    alive=[True]*(N+2) if alive0 is None else alive0[:]
    out={}; resid={}
    for y in rows:
        obs={}
        for k in range(f.L+1,f.R):
            obs[k]=cov(k,y)
        # unary columns (only bar i) and pair columns (bars i,i+1)
        INF=1e9
        prev_states=[0]; prev_cost=[0.0]; back=[]
        states_list=[]
        for i in range(1,N+1):
            st=([8,0] if (binary or y in RHO) else [8,7,6,5,4,3,2,1,0]) if alive[i] else [0]
            un=[0.0]*len(st)
            pair=None
            for (k,n) in bars[i]:
                o=obs.get(k)
                if o is None: continue
                cb=colbars[k]
                if len(cb)==1:
                    for a_,sv in enumerate(st): un[a_]+=abs(o-n*sv/8.0)
                else:
                    (i1,n1),(i2,n2)=cb
                    if i2==i:   # shared with previous bar: pair cost
                        pair=(o,n1,n2)
            cost=[]; bk=[]
            for a_,sv in enumerate(st):
                best=INF; bi=0
                for p_,pv in enumerate(prev_states):
                    c=prev_cost[p_]
                    if pair is not None:
                        o,n1,n2=pair; c+=abs(o-(n1*pv+n2*sv)/8.0)
                    if c<best-1e-9: best=c; bi=p_
                cost.append(best+un[a_]); bk.append(bi)
            back.append(bk); states_list.append(st)
            prev_states=st; prev_cost=cost
        # backtrack (ties resolve to the first-listed state = 'full')
        j=min(range(len(prev_cost)),key=lambda q:(prev_cost[q],q))
        resid[y]=prev_cost[j]
        v=[0]*(N+2)
        for i in range(N,0,-1):
            v[i]=states_list[i-1][j]; j=back[i-1][j]
        out[y]=v
        if chain:
            for i in range(1,N+1): alive[i]=(v[i]==8)
    return out,resid
ystart=f.zero+2
rows=list(range(ystart,f.B-1))
V,res=decode_rows(rows)
# winners: presence at a row above the zero line (binary)
VW,resw=decode_rows([f.zero-2],binary=True)
win=VW[f.zero-2]
tot=sum(sum(n for k,n in bars[i]) for i in range(1,N+1))
print(pre,'rows',rows[0],rows[-1],'total residual (eighths) loss side: %.0f over %d rows; worst rows:'%(sum(res.values()),len(rows)),sorted(((round(r,1),y) for y,r in res.items()),reverse=True)[:6])
print(' residual at winners row: %.1f ; residual at first loss row %.1f (total possible ink per row ~%d eighths)'%(resw[f.zero-2],res[ystart],tot))
y0e=y0c+0.5
with open(sys.argv[2],'w') as o:
    o.write('trade\tcols\twin\tdepth_px\tbottom_edge\tR\tend_row\tend_frac8\tmasked_near_end\tincons\n')
    for i in range(1,N+1):
        depth=0.0; endrow=ystart-1; ef=8; incons=0; underred=0
        for y in rows:
            v=V[y][i]
            if y in RHO:
                # under the semi-transparent red line the decode is noisy: look ahead to the first row below the line
                ya=f.red[1]+1
                if V[ya][i]>=1 or v>=4: depth+=1.0; endrow=y; continue
                underred=1; endrow=y; ef=v; break
            if v>=7: depth+=1.0; endrow=y; continue
            depth+=v/8.0; endrow=y; ef=v
            if y+1 in V and V[y+1][i]>v: incons=1
            break
        if underred: incons=2
        bottom=ystart+depth
        # masked pixels in the end row or the row after?
        m=0
        for (k,n) in bars[i]:
            for yy in (endrow,endrow+1):
                if yy<f.B-1 and cov(k,yy) is None: m=1
        Rv=-(bottom-y0e)/s if depth>0 else 0.0
        if not bars[i]: depth=0.0; bottom=ystart; Rv=0.0; incons=9
        o.write('%d\t%s\t%d\t%.3f\t%.3f\t%.4f\t%d\t%d\t%d\t%d\n'%(i,','.join('%d:%d'%kn for kn in bars[i]),1 if win[i] else 0,depth,bottom,Rv,endrow,ef,m,incons))
````

---

## 22. `supporting/figure_measurement/extract_img.py`

````text
# Extract a FlateDecode+PNG-predictor RGB image XObject from the PDF, losslessly.
# usage: python3 -I extract_img.py PDF objnum outprefix
import sys,re,zlib,struct
pdf,objn,out=sys.argv[1],sys.argv[2],sys.argv[3]
d=open(pdf,'rb').read()
m=re.search((r'(?<!\d)%s 0 obj'%objn).encode(), d)
s=d.index(b'stream',m.end()); hdr=d[m.end():s]
W=int(re.search(rb'/Width (\d+)',hdr).group(1)); H=int(re.search(rb'/Height (\d+)',hdr).group(1))
L=int(re.search(rb'/Length (\d+)',hdr).group(1))
p=s+6
if d[p:p+2]==b'\r\n': p+=2
elif d[p:p+1]==b'\n': p+=1
raw=zlib.decompress(d[p:p+L])
pred=re.search(rb'/Predictor (\d+)',hdr)
bpp=3; stride=W*bpp
if pred and int(pred.group(1))>=10:
    assert len(raw)==H*(stride+1),(len(raw),H*(stride+1))
    outb=bytearray(H*stride); prev=bytearray(stride)
    for y in range(H):
        ft=raw[y*(stride+1)]; row=bytearray(raw[y*(stride+1)+1:(y+1)*(stride+1)])
        if ft==0: pass
        elif ft==1:
            for i in range(bpp,stride): row[i]=(row[i]+row[i-bpp])&255
        elif ft==2:
            for i in range(stride): row[i]=(row[i]+prev[i])&255
        elif ft==3:
            for i in range(stride):
                a=row[i-bpp] if i>=bpp else 0
                row[i]=(row[i]+((a+prev[i])>>1))&255
        elif ft==4:
            for i in range(stride):
                a=row[i-bpp] if i>=bpp else 0; b=prev[i]; c=prev[i-bpp] if i>=bpp else 0
                pp=a+b-c; pa=abs(pp-a); pb=abs(pp-b); pc=abs(pp-c)
                pr=a if (pa<=pb and pa<=pc) else (b if pb<=pc else c)
                row[i]=(row[i]+pr)&255
        else: raise SystemExit('bad filter %d'%ft)
        outb[y*stride:(y+1)*stride]=row; prev=row
else:
    assert len(raw)==H*stride; outb=bytearray(raw)
open(out+'.rgb','wb').write(outb)
open(out+'.dim','w').write('%d %d\n'%(W,H))
def chunk(t,b): 
    c=struct.pack('>I',len(b))+t+b; return c+struct.pack('>I',zlib.crc32(t+b)&0xffffffff)
rows=b''.join(b'\x00'+bytes(outb[y*stride:(y+1)*stride]) for y in range(H))
png=b'\x89PNG\r\n\x1a\n'+chunk(b'IHDR',struct.pack('>IIBBBBB',W,H,8,2,0,0,0))+chunk(b'IDAT',zlib.compress(rows,6))+chunk(b'IEND',b'')
open(out+'.png','wb').write(png)
print(objn,W,H,hdr.decode('latin1').strip())
````

---

## 23. `supporting/figure_measurement/figlib.py`

````text
# Shared helpers. Pixel column k covers [k,k+1); pixel row y covers [y,y+1).
import sys
CFG={
 'img160':dict(name='Figure 3 (QQQ)',L=142,R=2123,T=58,B=831,zero=712,xt0=142,xt1600=1908,red=(755,757)),
 'img195':dict(name='Figure 6 (TQQQ)',L=142,R=2121,T=58,B=833,zero=714,xt0=142,xt1600=1906,red=(771,773)),
}
class Fig:
    def __init__(s,pre):
        s.pre=pre; s.__dict__.update(CFG[pre])
        s.W,s.H=map(int,open(pre+'.dim').read().split()); s.d=open(pre+'.rgb','rb').read()
        s.pxR=(s.B-s.T)/13.0          # frame 11 .. -2
        s.pitch=(s.xt1600-s.xt0)/1600.0
    def px(s,x,y):
        i=(y*s.W+x)*3; return s.d[i],s.d[i+1],s.d[i+2]
    def a8(s,x,y):
        """bar coverage in eighths from (b-r)/189*8; robust to a gray background. None if reddish."""
        r,g,b=s.px(x,y)
        if r>b+12: return None
        return (b-r)*8.0/189.0
    def yR(s,Rv):
        """row-centre coordinate of a value in R by linear interpolation between frame lines"""
        return s.T+(11-Rv)*s.pxR
````

---

## 24. `supporting/figure_measurement/floor.py`

````text
# Floor statistics by trade-number bucket, outliers beyond -1R, and a session-number -> date map
# (NYSE sessions from 4 Jan 2016; holiday list typed from memory, not taken from the paper).
import sys,datetime as D
pre,tsv=sys.argv[1],sys.argv[2]
YCAL={'img160':(712.25,59.497,771.50,772.00,772.2),'img195':(714.00,59.664,773.50,773.83,774.1)}
y0c,s,m1lo,m1hi,floor_lo=YCAL[pre]
hol='''2016-01-01 2016-01-18 2016-02-15 2016-03-25 2016-05-30 2016-07-04 2016-09-05 2016-11-24 2016-12-26
2017-01-02 2017-01-16 2017-02-20 2017-04-14 2017-05-29 2017-07-04 2017-09-04 2017-11-23 2017-12-25
2018-01-01 2018-01-15 2018-02-19 2018-03-30 2018-05-28 2018-07-04 2018-09-03 2018-11-22 2018-12-05 2018-12-25
2019-01-01 2019-01-21 2019-02-18 2019-04-19 2019-05-27 2019-07-04 2019-09-02 2019-11-28 2019-12-25
2020-01-01 2020-01-20 2020-02-17 2020-04-10 2020-05-25 2020-07-03 2020-09-07 2020-11-26 2020-12-25
2021-01-01 2021-01-18 2021-02-15 2021-04-02 2021-05-31 2021-07-05 2021-09-06 2021-11-25 2021-12-24
2022-01-17 2022-02-21 2022-04-15 2022-05-30 2022-06-20 2022-07-04 2022-09-05 2022-11-24 2022-12-26
2023-01-02 2023-01-16'''.split()
hol=set(hol); days=[]; d=D.date(2016,1,1)
while d<=D.date(2023,2,17):
    if d.weekday()<5 and d.isoformat() not in hol: days.append(d)
    d+=D.timedelta(1)
print(pre,'sessions 2016-01-04..2023-02-17 by this calendar:',len(days))
def date(i): return days[i-1].isoformat() if 1<=i<=len(days) else '?'
rows=[l.rstrip('\n').split('\t') for l in open(tsv)][1:]
T=[dict(i=int(r[0]),cols=r[1],win=int(r[2]),depth=float(r[3]),bot=float(r[4]),R=float(r[5]),endrow=int(r[6]),ef=int(r[7]),mask=int(r[8]),inc=int(r[9])) for r in rows]
fl=[t for t in T if t['bot']>=floor_lo and t['inc']!=9]
print(' floor-or-beyond bars:',len(fl),' -1R level edge coords feasible %.2f..%.2f'%(m1lo+0.5,m1hi+0.5))
print(' bucket(trade#)  dates                      n   median_bot  mean_bot  p90_bot  max_bot | excess beyond -1R (R) using mid cal: median mean p90 max')
mid=(m1lo+m1hi)/2+0.5
for a in range(1,1796,100):
    g=sorted(t['bot'] for t in fl if a<=t['i']<a+100 and t['R']>-1.3)
    if not g: continue
    med=g[len(g)//2]; mean=sum(g)/len(g); p90=g[int(len(g)*0.9)]; mx=g[-1]
    ex=lambda v:(v-mid)/s
    print('  %4d-%4d  %s..%s  %3d  %8.3f  %8.3f  %8.3f  %8.3f | %.4f %.4f %.4f %.4f'%(a,a+99,date(a),date(min(a+99,1795)),len(g),med,mean,p90,mx,ex(med),ex(mean),ex(p90),ex(mx)))
print(' bars more than 1.5 px (%.3fR) below the feasible -1R level:'%(1.5/s))
for t in T:
    if t['bot']>m1hi+0.5+1.5 and t['inc']!=9:
        print('   trade %d (%s) cols %s bottom %.3f -> %.3fR (range %.3f..%.3f) mask=%d inc=%d'%(t['i'],date(t['i']),t['cols'],t['bot'],-(t['bot']-(y0c+0.5))/s,-(t['bot']-(m1hi+0.5))/s-1,-(t['bot']-(m1lo+0.5))/s-1,t['mask'],t['inc']))
for thr in (0.5,1.0,1.5,2.0,3.0,4.0):
    print(' bars with bottom > feasible -1R upper bound + %.1f px (%.4fR): %d'%(thr,thr/s,sum(1 for t in T if t['bot']>m1hi+0.5+thr and t['inc']!=9)))
nn=[t['i'] for t in T if t['depth']==0 and not t['win'] and t['inc']!=9]
print(' no visible bar (|PnL|<~0.03R):',[(i,date(i)) for i in nn])
````

---

## 25. `supporting/figure_measurement/floor_output_f3.txt`

````text
img160 sessions 2016-01-04..2023-02-17 by this calendar: 1795
 floor-or-beyond bars: 491  -1R level edge coords feasible 772.00..772.50
 bucket(trade#)  dates                      n   median_bot  mean_bot  p90_bot  max_bot | excess beyond -1R (R) using mid cal: median mean p90 max
     1- 100  2016-01-04..2016-05-25   18   772.625   772.701   773.000   773.000 | 0.0063 0.0076 0.0126 0.0126
   101- 200  2016-05-26..2016-10-17    6   772.625   772.583   772.750   772.750 | 0.0063 0.0056 0.0084 0.0084
   201- 300  2016-10-18..2017-03-13    7   772.500   772.554   772.750   772.750 | 0.0042 0.0051 0.0084 0.0084
   301- 400  2017-03-14..2017-08-03    4   772.625   772.594   772.625   772.625 | 0.0063 0.0058 0.0063 0.0063
   401- 500  2017-08-04..2017-12-26    3   772.500   772.500   772.625   772.625 | 0.0042 0.0042 0.0063 0.0063
   501- 600  2017-12-27..2018-05-21   26   772.625   772.577   772.625   772.750 | 0.0063 0.0055 0.0063 0.0084
   601- 700  2018-05-22..2018-10-11   16   772.625   772.586   772.625   772.750 | 0.0063 0.0056 0.0063 0.0084
   701- 800  2018-10-12..2019-03-08   40   772.500   772.519   772.750   773.000 | 0.0042 0.0045 0.0084 0.0126
   801- 900  2019-03-11..2019-07-31   11   772.500   772.523   772.625   772.625 | 0.0042 0.0046 0.0063 0.0063
   901-1000  2019-08-01..2019-12-20   20   772.500   772.525   772.750   772.750 | 0.0042 0.0046 0.0084 0.0084
  1001-1100  2019-12-23..2020-05-15   43   772.500   772.494   772.625   772.750 | 0.0042 0.0041 0.0063 0.0084
  1101-1200  2020-05-18..2020-10-07   39   772.500   772.474   772.625   772.625 | 0.0042 0.0038 0.0063 0.0063
  1201-1300  2020-10-08..2021-03-03   34   772.375   772.452   772.625   772.625 | 0.0021 0.0034 0.0063 0.0063
  1301-1400  2021-03-04..2021-07-26   31   772.500   772.484   772.625   772.625 | 0.0042 0.0039 0.0063 0.0063
  1401-1500  2021-07-27..2021-12-15   27   772.500   772.463   772.625   772.750 | 0.0042 0.0036 0.0063 0.0084
  1501-1600  2021-12-16..2022-05-10   57   772.500   772.474   772.625   772.750 | 0.0042 0.0038 0.0063 0.0084
  1601-1700  2022-05-11..2022-10-03   58   772.500   772.489   772.625   772.750 | 0.0042 0.0040 0.0063 0.0084
  1701-1800  2022-10-04..2023-02-17   50   772.500   772.513   773.000   773.000 | 0.0042 0.0044 0.0126 0.0126
 bars more than 1.5 px (0.025R) below the feasible -1R level:
   trade 1057 (2020-03-16) cols 1308:3,1309:4 bottom 830.000 -> -1.971R (range -1.966..-1.975) mask=0 inc=0
 bars with bottom > feasible -1R upper bound + 0.5 px (0.0084R): 1
 bars with bottom > feasible -1R upper bound + 1.0 px (0.0168R): 1
 bars with bottom > feasible -1R upper bound + 1.5 px (0.0252R): 1
 bars with bottom > feasible -1R upper bound + 2.0 px (0.0336R): 1
 bars with bottom > feasible -1R upper bound + 3.0 px (0.0504R): 1
 bars with bottom > feasible -1R upper bound + 4.0 px (0.0672R): 1
 no visible bar (|PnL|<~0.03R): [(14, '2016-01-22'), (59, '2016-03-29'), (90, '2016-05-11'), (135, '2016-07-15'), (190, '2016-10-03'), (202, '2016-10-19'), (303, '2017-03-16'), (313, '2017-03-30'), (375, '2017-06-28'), (384, '2017-07-12'), (432, '2017-09-19'), (460, '2017-10-27'), (481, '2017-11-28'), (509, '2018-01-09'), (613, '2018-06-08'), (679, '2018-09-12'), (717, '2018-11-05'), (829, '2019-04-18'), (898, '2019-07-29'), (997, '2019-12-17'), (1023, '2020-01-27'), (1122, '2020-06-17'), (1125, '2020-06-22'), (1217, '2020-10-30')]
````

---

## 26. `supporting/figure_measurement/floor_output_f6.txt`

````text
img195 sessions 2016-01-04..2023-02-17 by this calendar: 1795
 floor-or-beyond bars: 1186  -1R level edge coords feasible 774.00..774.33
 bucket(trade#)  dates                      n   median_bot  mean_bot  p90_bot  max_bot | excess beyond -1R (R) using mid cal: median mean p90 max
     1- 100  2016-01-04..2016-05-25   64   777.000   777.115   779.000   780.375 | 0.0475 0.0494 0.0810 0.1041
   101- 200  2016-05-26..2016-10-17   54   777.125   777.171   778.750   781.250 | 0.0496 0.0504 0.0768 0.1187
   201- 300  2016-10-18..2017-03-13   55   776.625   776.805   778.250   778.625 | 0.0412 0.0442 0.0685 0.0748
   301- 400  2017-03-14..2017-08-03   56   776.000   776.071   777.000   777.375 | 0.0308 0.0320 0.0475 0.0538
   401- 500  2017-08-04..2017-12-26   55   775.625   775.727   776.375   777.000 | 0.0245 0.0262 0.0370 0.0475
   501- 600  2017-12-27..2018-05-21   72   775.000   775.120   775.625   776.000 | 0.0140 0.0160 0.0245 0.0308
   601- 700  2018-05-22..2018-10-11   60   775.000   775.065   775.625   775.750 | 0.0140 0.0151 0.0245 0.0266
   701- 800  2018-10-12..2019-03-08   75   775.000   775.058   775.625   776.000 | 0.0140 0.0150 0.0245 0.0308
   801- 900  2019-03-11..2019-07-31   62   775.125   775.192   775.750   776.000 | 0.0161 0.0172 0.0266 0.0308
   901-1000  2019-08-01..2019-12-20   66   775.000   775.017   775.375   775.750 | 0.0140 0.0143 0.0203 0.0266
  1001-1100  2019-12-23..2020-05-15   65   774.625   774.696   775.000   775.250 | 0.0077 0.0089 0.0140 0.0182
  1101-1200  2020-05-18..2020-10-07   69   774.500   774.591   775.000   775.250 | 0.0056 0.0071 0.0140 0.0182
  1201-1300  2020-10-08..2021-03-03   78   774.500   774.519   774.750   775.000 | 0.0056 0.0059 0.0098 0.0140
  1301-1400  2021-03-04..2021-07-26   70   774.500   774.477   774.625   775.000 | 0.0056 0.0052 0.0077 0.0140
  1401-1500  2021-07-27..2021-12-15   69   774.375   774.422   774.625   774.750 | 0.0035 0.0043 0.0077 0.0098
  1501-1600  2021-12-16..2022-05-10   79   774.375   774.421   774.625   774.750 | 0.0035 0.0043 0.0077 0.0098
  1601-1700  2022-05-11..2022-10-03   69   774.500   774.500   774.750   775.000 | 0.0056 0.0056 0.0098 0.0140
  1701-1800  2022-10-04..2023-02-17   67   774.625   774.690   775.000   776.000 | 0.0077 0.0088 0.0140 0.0308
 bars more than 1.5 px (0.025R) below the feasible -1R level:
   trade 6 (2016-01-11) cols 148:5,149:2 bottom 777.750 -> -1.060R (range -1.057..-1.063) mask=0 inc=0
   trade 7 (2016-01-12) cols 149:4,150:3 bottom 776.000 -> -1.031R (range -1.028..-1.034) mask=0 inc=0
   trade 8 (2016-01-13) cols 150:3,151:4 bottom 778.500 -> -1.073R (range -1.070..-1.075) mask=0 inc=0
   trade 9 (2016-01-14) cols 151:2,152:5 bottom 776.250 -> -1.035R (range -1.032..-1.038) mask=0 inc=0
   trade 13 (2016-01-21) cols 156:7 bottom 776.750 -> -1.043R (range -1.041..-1.046) mask=0 inc=0
   trade 14 (2016-01-22) cols 157:6,158:1 bottom 779.625 -> -1.092R (range -1.089..-1.094) mask=0 inc=0
   trade 15 (2016-01-25) cols 158:5,159:2 bottom 780.375 -> -1.104R (range -1.101..-1.107) mask=0 inc=0
   trade 16 (2016-01-26) cols 159:5,160:2 bottom 776.125 -> -1.033R (range -1.030..-1.036) mask=0 inc=0
   trade 20 (2016-02-01) cols 163:1,164:6 bottom 776.500 -> -1.039R (range -1.036..-1.042) mask=0 inc=0
   trade 23 (2016-02-04) cols 167:7 bottom 776.000 -> -1.031R (range -1.028..-1.034) mask=0 inc=0
   trade 25 (2016-02-08) cols 169:5,170:2 bottom 777.000 -> -1.048R (range -1.045..-1.050) mask=0 inc=0
   trade 28 (2016-02-11) cols 172:3,173:4 bottom 776.000 -> -1.031R (range -1.028..-1.034) mask=0 inc=0
   trade 29 (2016-02-12) cols 173:2,174:5 bottom 777.000 -> -1.048R (range -1.045..-1.050) mask=0 inc=1
   trade 30 (2016-02-16) cols 174:1,175:6 bottom 778.625 -> -1.075R (range -1.072..-1.078) mask=0 inc=0
   trade 31 (2016-02-17) cols 176:7 bottom 777.625 -> -1.058R (range -1.055..-1.061) mask=0 inc=0
   trade 33 (2016-02-19) cols 178:7 bottom 776.375 -> -1.037R (range -1.034..-1.040) mask=0 inc=0
   trade 35 (2016-02-23) cols 180:5,181:2 bottom 778.250 -> -1.068R (range -1.066..-1.071) mask=0 inc=0
   trade 36 (2016-02-24) cols 181:4,182:3 bottom 776.250 -> -1.035R (range -1.032..-1.038) mask=0 inc=0
   trade 37 (2016-02-25) cols 182:3,183:4 bottom 778.750 -> -1.077R (range -1.074..-1.080) mask=0 inc=0
   trade 38 (2016-02-26) cols 183:3,184:5 bottom 780.000 -> -1.098R (range -1.095..-1.101) mask=0 inc=0
   trade 39 (2016-02-29) cols 184:2,185:5 bottom 777.625 -> -1.058R (range -1.055..-1.061) mask=0 inc=0
   trade 45 (2016-03-08) cols 191:5,192:2 bottom 777.000 -> -1.048R (range -1.045..-1.050) mask=0 inc=0
   trade 46 (2016-03-09) cols 192:4,193:3 bottom 777.500 -> -1.056R (range -1.053..-1.059) mask=0 inc=0
   trade 48 (2016-03-11) cols 194:2,195:5 bottom 777.500 -> -1.056R (range -1.053..-1.059) mask=0 inc=0
   trade 50 (2016-03-15) cols 196:1,197:6 bottom 777.250 -> -1.052R (range -1.049..-1.054) mask=0 inc=0
   trade 52 (2016-03-17) cols 199:7 bottom 776.375 -> -1.037R (range -1.034..-1.040) mask=0 inc=0
   trade 53 (2016-03-18) cols 200:6,201:1 bottom 777.000 -> -1.048R (range -1.045..-1.050) mask=0 inc=0
   trade 54 (2016-03-21) cols 201:5,202:2 bottom 777.250 -> -1.052R (range -1.049..-1.054) mask=0 inc=0
   trade 56 (2016-03-23) cols 203:4,204:3 bottom 778.375 -> -1.071R (range -1.068..-1.073) mask=0 inc=0
   trade 59 (2016-03-29) cols 206:1,207:6 bottom 780.000 -> -1.098R (range -1.095..-1.101) mask=0 inc=0
   trade 61 (2016-03-31) cols 209:7 bottom 778.125 -> -1.066R (range -1.064..-1.069) mask=0 inc=0
   trade 62 (2016-04-01) cols 210:7 bottom 777.250 -> -1.052R (range -1.049..-1.054) mask=0 inc=0
   trade 66 (2016-04-07) cols 214:4,215:4 bottom 777.750 -> -1.060R (range -1.057..-1.063) mask=0 inc=0
   trade 67 (2016-04-08) cols 215:3,216:4 bottom 777.750 -> -1.060R (range -1.057..-1.063) mask=0 inc=0
   trade 68 (2016-04-11) cols 216:2,217:5 bottom 776.250 -> -1.035R (range -1.032..-1.038) mask=0 inc=0
   trade 69 (2016-04-12) cols 217:1,218:6 bottom 776.000 -> -1.031R (range -1.028..-1.034) mask=0 inc=0
   trade 70 (2016-04-13) cols 219:7 bottom 778.000 -> -1.064R (range -1.062..-1.067) mask=0 inc=0
   trade 75 (2016-04-20) cols 224:4,225:3 bottom 776.375 -> -1.037R (range -1.034..-1.040) mask=0 inc=0
   trade 78 (2016-04-25) cols 227:2,228:5 bottom 776.625 -> -1.041R (range -1.038..-1.044) mask=0 inc=0
   trade 79 (2016-04-26) cols 228:1,229:6 bottom 777.000 -> -1.048R (range -1.045..-1.050) mask=0 inc=0
   trade 81 (2016-04-28) cols 231:7 bottom 777.250 -> -1.052R (range -1.049..-1.054) mask=0 inc=0
   trade 82 (2016-04-29) cols 232:6,233:1 bottom 777.000 -> -1.048R (range -1.045..-1.050) mask=0 inc=0
   trade 83 (2016-05-02) cols 233:6,234:2 bottom 776.250 -> -1.035R (range -1.032..-1.038) mask=0 inc=0
   trade 84 (2016-05-03) cols 234:5,235:2 bottom 776.500 -> -1.039R (range -1.036..-1.042) mask=0 inc=0
   trade 85 (2016-05-04) cols 235:4,236:3 bottom 777.250 -> -1.052R (range -1.049..-1.054) mask=0 inc=0
   trade 86 (2016-05-05) cols 236:3,237:4 bottom 778.000 -> -1.064R (range -1.062..-1.067) mask=0 inc=0
   trade 87 (2016-05-06) cols 237:2,238:5 bottom 777.000 -> -1.048R (range -1.045..-1.050) mask=0 inc=0
   trade 89 (2016-05-10) cols 239:1,240:6 bottom 779.500 -> -1.089R (range -1.087..-1.092) mask=0 inc=0
   trade 91 (2016-05-12) cols 242:7 bottom 778.250 -> -1.068R (range -1.066..-1.071) mask=0 inc=0
   trade 92 (2016-05-13) cols 243:6,244:1 bottom 777.125 -> -1.050R (range -1.047..-1.052) mask=0 inc=0
   trade 94 (2016-05-17) cols 245:5,246:3 bottom 776.375 -> -1.037R (range -1.034..-1.040) mask=0 inc=0
   trade 96 (2016-05-19) cols 247:3,248:4 bottom 779.000 -> -1.081R (range -1.078..-1.084) mask=0 inc=0
   trade 98 (2016-05-23) cols 249:1,250:6 bottom 776.500 -> -1.039R (range -1.036..-1.042) mask=0 inc=0
   trade 100 (2016-05-25) cols 252:7 bottom 779.000 -> -1.081R (range -1.078..-1.084) mask=0 inc=0
   trade 101 (2016-05-26) cols 253:7 bottom 778.125 -> -1.066R (range -1.064..-1.069) mask=0 inc=0
   trade 103 (2016-05-31) cols 255:5,256:2 bottom 777.250 -> -1.052R (range -1.049..-1.054) mask=0 inc=0
   trade 105 (2016-06-02) cols 257:3,258:4 bottom 778.000 -> -1.064R (range -1.062..-1.067) mask=0 inc=0
   trade 111 (2016-06-10) cols 264:7,265:1 bottom 779.250 -> -1.085R (range -1.082..-1.088) mask=0 inc=0
   trade 112 (2016-06-13) cols 265:6,266:1 bottom 777.000 -> -1.048R (range -1.045..-1.050) mask=0 inc=0
   trade 114 (2016-06-15) cols 267:4,268:3 bottom 777.375 -> -1.054R (range -1.051..-1.057) mask=0 inc=0
   trade 115 (2016-06-16) cols 268:3,269:4 bottom 781.250 -> -1.119R (range -1.116..-1.122) mask=0 inc=0
   trade 118 (2016-06-21) cols 271:1,272:6 bottom 777.500 -> -1.056R (range -1.053..-1.059) mask=0 inc=0
   trade 120 (2016-06-23) cols 274:7 bottom 777.000 -> -1.048R (range -1.045..-1.050) mask=0 inc=0
   trade 125 (2016-06-30) cols 279:3,280:4 bottom 778.000 -> -1.064R (range -1.062..-1.067) mask=0 inc=0
   trade 128 (2016-07-06) cols 282:1,283:7 bottom 776.000 -> -1.031R (range -1.028..-1.034) mask=0 inc=0
   trade 129 (2016-07-07) cols 284:7 bottom 777.125 -> -1.050R (range -1.047..-1.052) mask=0 inc=0
   trade 130 (2016-07-08) cols 285:7 bottom 777.000 -> -1.048R (range -1.045..-1.050) mask=0 inc=0
   trade 132 (2016-07-12) cols 287:5,288:2 bottom 778.625 -> -1.075R (range -1.072..-1.078) mask=0 inc=0
   trade 133 (2016-07-13) cols 288:4,289:3 bottom 776.250 -> -1.035R (range -1.032..-1.038) mask=0 inc=0
   trade 136 (2016-07-18) cols 291:2,292:5 bottom 779.625 -> -1.092R (range -1.089..-1.094) mask=0 inc=0
   trade 137 (2016-07-19) cols 292:1,293:6 bottom 777.375 -> -1.054R (range -1.051..-1.057) mask=0 inc=0
   trade 138 (2016-07-20) cols 294:7 bottom 777.750 -> -1.060R (range -1.057..-1.063) mask=0 inc=0
   trade 139 (2016-07-21) cols 295:8 bottom 779.125 -> -1.083R (range -1.080..-1.086) mask=0 inc=0
   trade 140 (2016-07-22) cols 296:7 bottom 776.375 -> -1.037R (range -1.034..-1.040) mask=0 inc=0
   trade 143 (2016-07-27) cols 299:4,300:3 bottom 778.250 -> -1.068R (range -1.066..-1.071) mask=0 inc=0
   trade 145 (2016-07-29) cols 301:3,302:4 bottom 778.750 -> -1.077R (range -1.074..-1.080) mask=0 inc=0
   trade 146 (2016-08-01) cols 302:2,303:5 bottom 778.375 -> -1.071R (range -1.068..-1.073) mask=0 inc=0
   trade 154 (2016-08-11) cols 311:3,312:4 bottom 776.375 -> -1.037R (range -1.034..-1.040) mask=0 inc=0
   trade 158 (2016-08-17) cols 316:7 bottom 776.625 -> -1.041R (range -1.038..-1.044) mask=0 inc=0
   trade 159 (2016-08-18) cols 317:7 bottom 777.000 -> -1.048R (range -1.045..-1.050) mask=0 inc=0
   trade 160 (2016-08-19) cols 318:6,319:1 bottom 777.250 -> -1.052R (range -1.049..-1.054) mask=0 inc=0
   trade 161 (2016-08-22) cols 319:5,320:2 bottom 776.625 -> -1.041R (range -1.038..-1.044) mask=0 inc=0
   trade 163 (2016-08-24) cols 321:4,322:3 bottom 777.500 -> -1.056R (range -1.053..-1.059) mask=0 inc=0
   trade 164 (2016-08-25) cols 322:3,323:4 bottom 777.000 -> -1.048R (range -1.045..-1.050) mask=0 inc=0
   trade 165 (2016-08-26) cols 323:2,324:5 bottom 776.375 -> -1.037R (range -1.034..-1.040) mask=0 inc=0
   trade 168 (2016-08-31) cols 327:7 bottom 777.000 -> -1.048R (range -1.045..-1.050) mask=0 inc=0
   trade 169 (2016-09-01) cols 328:7 bottom 776.625 -> -1.041R (range -1.038..-1.044) mask=0 inc=0
   trade 170 (2016-09-02) cols 329:6,330:1 bottom 779.000 -> -1.081R (range -1.078..-1.084) mask=0 inc=0
   trade 171 (2016-09-06) cols 330:5,331:2 bottom 777.000 -> -1.048R (range -1.045..-1.050) mask=0 inc=0
   trade 174 (2016-09-09) cols 333:3,334:4 bottom 778.000 -> -1.064R (range -1.062..-1.067) mask=0 inc=0
   trade 176 (2016-09-13) cols 335:1,336:6 bottom 777.500 -> -1.056R (range -1.053..-1.059) mask=0 inc=0
   trade 179 (2016-09-16) cols 339:7 bottom 776.125 -> -1.033R (range -1.030..-1.036) mask=0 inc=0
   trade 180 (2016-09-19) cols 340:6,341:1 bottom 776.125 -> -1.033R (range -1.030..-1.036) mask=0 inc=0
   trade 181 (2016-09-20) cols 341:5,342:2 bottom 777.625 -> -1.058R (range -1.055..-1.061) mask=0 inc=0
   trade 185 (2016-09-26) cols 345:2,346:5 bottom 778.000 -> -1.064R (range -1.062..-1.067) mask=0 inc=0
   trade 188 (2016-09-29) cols 349:7 bottom 778.125 -> -1.066R (range -1.064..-1.069) mask=0 inc=0
   trade 189 (2016-09-30) cols 350:6,351:1 bottom 776.125 -> -1.033R (range -1.030..-1.036) mask=0 inc=0
   trade 191 (2016-10-04) cols 352:5,353:2 bottom 777.625 -> -1.058R (range -1.055..-1.061) mask=0 inc=0
   trade 193 (2016-10-06) cols 354:3,355:4 bottom 776.500 -> -1.039R (range -1.036..-1.042) mask=0 inc=0
   trade 199 (2016-10-14) cols 361:6,362:1 bottom 778.250 -> -1.068R (range -1.066..-1.071) mask=0 inc=0
   trade 201 (2016-10-18) cols 363:5,364:3 bottom 777.000 -> -1.048R (range -1.045..-1.050) mask=0 inc=0
   trade 203 (2016-10-20) cols 365:3,366:4 bottom 778.000 -> -1.064R (range -1.062..-1.067) mask=0 inc=0
   trade 204 (2016-10-21) cols 366:2,367:5 bottom 776.625 -> -1.041R (range -1.038..-1.044) mask=0 inc=0
   trade 206 (2016-10-25) cols 369:7 bottom 777.375 -> -1.054R (range -1.051..-1.057) mask=0 inc=0
   trade 207 (2016-10-26) cols 370:7 bottom 778.375 -> -1.071R (range -1.068..-1.073) mask=0 inc=0
   trade 212 (2016-11-02) cols 375:3,376:4 bottom 778.000 -> -1.064R (range -1.062..-1.067) mask=0 inc=0
   trade 215 (2016-11-07) cols 378:1,379:6 bottom 777.250 -> -1.052R (range -1.049..-1.054) mask=0 inc=0
   trade 216 (2016-11-08) cols 380:7 bottom 778.250 -> -1.068R (range -1.066..-1.071) mask=0 inc=0
   trade 218 (2016-11-10) cols 382:7 bottom 776.375 -> -1.037R (range -1.034..-1.040) mask=0 inc=0
   trade 224 (2016-11-18) cols 388:2,389:5 bottom 776.250 -> -1.035R (range -1.032..-1.038) mask=0 inc=0
   trade 226 (2016-11-22) cols 391:7 bottom 777.000 -> -1.048R (range -1.045..-1.050) mask=0 inc=0
   trade 228 (2016-11-25) cols 393:6,394:1 bottom 777.000 -> -1.048R (range -1.045..-1.050) mask=0 inc=0
   trade 230 (2016-11-29) cols 395:5,396:2 bottom 778.375 -> -1.071R (range -1.068..-1.073) mask=0 inc=0
   trade 231 (2016-11-30) cols 396:4,397:3 bottom 776.250 -> -1.035R (range -1.032..-1.038) mask=0 inc=0
   trade 235 (2016-12-06) cols 400:1,401:6 bottom 776.000 -> -1.031R (range -1.028..-1.034) mask=0 inc=0
   trade 236 (2016-12-07) cols 402:7 bottom 776.375 -> -1.037R (range -1.034..-1.040) mask=0 inc=0
   trade 239 (2016-12-12) cols 405:5,406:2 bottom 777.375 -> -1.054R (range -1.051..-1.057) mask=0 inc=0
   trade 241 (2016-12-14) cols 407:4,408:3 bottom 776.000 -> -1.031R (range -1.028..-1.034) mask=0 inc=0
   trade 243 (2016-12-16) cols 409:2,410:5 bottom 776.625 -> -1.041R (range -1.038..-1.044) mask=0 inc=0
   trade 244 (2016-12-19) cols 410:1,411:6 bottom 778.000 -> -1.064R (range -1.062..-1.067) mask=0 inc=0
   trade 245 (2016-12-20) cols 412:7 bottom 777.625 -> -1.058R (range -1.055..-1.061) mask=0 inc=0
   trade 246 (2016-12-21) cols 413:8 bottom 776.375 -> -1.037R (range -1.034..-1.040) mask=0 inc=0
   trade 248 (2016-12-23) cols 415:6,416:1 bottom 777.625 -> -1.058R (range -1.055..-1.061) mask=0 inc=0
   trade 250 (2016-12-28) cols 417:4,418:3 bottom 778.375 -> -1.071R (range -1.068..-1.073) mask=0 inc=0
   trade 251 (2016-12-29) cols 418:3,419:4 bottom 777.250 -> -1.052R (range -1.049..-1.054) mask=0 inc=0
   trade 253 (2017-01-03) cols 420:2,421:5 bottom 776.000 -> -1.031R (range -1.028..-1.034) mask=0 inc=0
   trade 256 (2017-01-06) cols 424:7 bottom 776.000 -> -1.031R (range -1.028..-1.034) mask=0 inc=0
   trade 257 (2017-01-09) cols 425:7,426:1 bottom 777.250 -> -1.052R (range -1.049..-1.054) mask=0 inc=0
   trade 258 (2017-01-10) cols 426:6,427:1 bottom 778.500 -> -1.073R (range -1.070..-1.075) mask=0 inc=0
   trade 259 (2017-01-11) cols 427:5,428:2 bottom 777.125 -> -1.050R (range -1.047..-1.052) mask=0 inc=0
   trade 260 (2017-01-12) cols 428:4,429:3 bottom 776.500 -> -1.039R (range -1.036..-1.042) mask=0 inc=0
   trade 262 (2017-01-17) cols 430:2,431:5 bottom 777.750 -> -1.060R (range -1.057..-1.063) mask=0 inc=0
   trade 263 (2017-01-18) cols 431:2,432:5 bottom 776.375 -> -1.037R (range -1.034..-1.040) mask=0 inc=0
   trade 264 (2017-01-19) cols 432:1,433:6 bottom 777.250 -> -1.052R (range -1.049..-1.054) mask=0 inc=0
   trade 265 (2017-01-20) cols 434:7 bottom 776.000 -> -1.031R (range -1.028..-1.034) mask=0 inc=0
   trade 267 (2017-01-24) cols 436:6,437:1 bottom 777.125 -> -1.050R (range -1.047..-1.052) mask=0 inc=0
   trade 269 (2017-01-26) cols 438:5,439:2 bottom 776.375 -> -1.037R (range -1.034..-1.040) mask=0 inc=0
   trade 272 (2017-01-31) cols 441:2,442:5 bottom 778.625 -> -1.075R (range -1.072..-1.078) mask=0 inc=0
   trade 273 (2017-02-01) cols 442:1,443:6 bottom 776.625 -> -1.041R (range -1.038..-1.044) mask=0 inc=0
   trade 275 (2017-02-03) cols 445:7 bottom 778.000 -> -1.064R (range -1.062..-1.067) mask=0 inc=0
   trade 284 (2017-02-16) cols 455:7 bottom 776.125 -> -1.033R (range -1.030..-1.036) mask=0 inc=0
   trade 290 (2017-02-27) cols 461:3,462:4 bottom 777.000 -> -1.048R (range -1.045..-1.050) mask=0 inc=0
   trade 292 (2017-03-01) cols 463:2,464:5 bottom 776.250 -> -1.035R (range -1.032..-1.038) mask=0 inc=0
   trade 296 (2017-03-07) cols 468:6,469:1 bottom 776.250 -> -1.035R (range -1.032..-1.038) mask=0 inc=0
   trade 298 (2017-03-09) cols 470:5,471:2 bottom 776.000 -> -1.031R (range -1.028..-1.034) mask=0 inc=0
   trade 299 (2017-03-10) cols 471:4,472:3 bottom 776.250 -> -1.035R (range -1.032..-1.038) mask=0 inc=0
   trade 300 (2017-03-13) cols 472:3,473:4 bottom 776.750 -> -1.043R (range -1.041..-1.046) mask=0 inc=0
   trade 302 (2017-03-15) cols 474:2,475:6 bottom 777.000 -> -1.048R (range -1.045..-1.050) mask=0 inc=0
   trade 308 (2017-03-23) cols 481:5,482:2 bottom 777.000 -> -1.048R (range -1.045..-1.050) mask=0 inc=0
   trade 309 (2017-03-24) cols 482:4,483:3 bottom 777.375 -> -1.054R (range -1.051..-1.057) mask=0 inc=0
   trade 311 (2017-03-28) cols 484:2,485:5 bottom 776.000 -> -1.031R (range -1.028..-1.034) mask=0 inc=0
   trade 315 (2017-04-03) cols 489:7 bottom 776.250 -> -1.035R (range -1.032..-1.038) mask=0 inc=0
   trade 316 (2017-04-04) cols 490:6,491:1 bottom 776.500 -> -1.039R (range -1.036..-1.042) mask=0 inc=0
   trade 319 (2017-04-07) cols 493:4,494:4 bottom 776.750 -> -1.043R (range -1.041..-1.046) mask=0 inc=0
   trade 320 (2017-04-10) cols 494:3,495:4 bottom 776.000 -> -1.031R (range -1.028..-1.034) mask=0 inc=0
   trade 322 (2017-04-12) cols 496:1,497:6 bottom 776.500 -> -1.039R (range -1.036..-1.042) mask=0 inc=0
   trade 323 (2017-04-13) cols 498:7 bottom 776.750 -> -1.043R (range -1.041..-1.046) mask=0 inc=0
   trade 326 (2017-04-19) cols 501:6,502:1 bottom 777.000 -> -1.048R (range -1.045..-1.050) mask=0 inc=0
   trade 327 (2017-04-20) cols 502:5,503:2 bottom 776.375 -> -1.037R (range -1.034..-1.040) mask=0 inc=0
   trade 329 (2017-04-24) cols 504:3,505:4 bottom 776.750 -> -1.043R (range -1.041..-1.046) mask=0 inc=0
   trade 339 (2017-05-08) cols 515:3,516:4 bottom 776.625 -> -1.041R (range -1.038..-1.044) mask=0 inc=0
   trade 341 (2017-05-10) cols 517:1,518:6 bottom 776.625 -> -1.041R (range -1.038..-1.044) mask=0 inc=0
   trade 345 (2017-05-16) cols 522:6,523:1 bottom 777.125 -> -1.050R (range -1.047..-1.052) mask=0 inc=0
   trade 346 (2017-05-17) cols 523:5,524:2 bottom 776.125 -> -1.033R (range -1.030..-1.036) mask=0 inc=0
   trade 351 (2017-05-24) cols 528:1,529:6 bottom 777.000 -> -1.048R (range -1.045..-1.050) mask=0 inc=0
   trade 352 (2017-05-25) cols 530:7 bottom 776.000 -> -1.031R (range -1.028..-1.034) mask=0 inc=0
   trade 353 (2017-05-26) cols 531:7 bottom 776.125 -> -1.033R (range -1.030..-1.036) mask=0 inc=0
   trade 358 (2017-06-05) cols 536:3,537:4 bottom 776.000 -> -1.031R (range -1.028..-1.034) mask=0 inc=0
   trade 362 (2017-06-09) cols 541:7 bottom 776.750 -> -1.043R (range -1.041..-1.046) mask=0 inc=0
   trade 364 (2017-06-13) cols 543:7,544:1 bottom 776.000 -> -1.031R (range -1.028..-1.034) mask=0 inc=0
   trade 368 (2017-06-19) cols 547:3,548:4 bottom 776.375 -> -1.037R (range -1.034..-1.040) mask=0 inc=0
   trade 371 (2017-06-22) cols 550:1,551:6 bottom 776.250 -> -1.035R (range -1.032..-1.038) mask=0 inc=0
   trade 372 (2017-06-23) cols 552:7 bottom 776.000 -> -1.031R (range -1.028..-1.034) mask=0 inc=0
   trade 375 (2017-06-28) cols 555:5,556:2 bottom 776.250 -> -1.035R (range -1.032..-1.038) mask=0 inc=0
   trade 384 (2017-07-12) cols 565:6,566:1 bottom 776.125 -> -1.033R (range -1.030..-1.036) mask=0 inc=0
   trade 387 (2017-07-17) cols 568:4,569:3 bottom 776.750 -> -1.043R (range -1.041..-1.046) mask=0 inc=0
   trade 389 (2017-07-19) cols 570:2,571:5 bottom 776.375 -> -1.037R (range -1.034..-1.040) mask=0 inc=0
   trade 392 (2017-07-24) cols 574:8 bottom 776.250 -> -1.035R (range -1.032..-1.038) mask=0 inc=0
   trade 395 (2017-07-27) cols 577:5,578:2 bottom 776.250 -> -1.035R (range -1.032..-1.038) mask=0 inc=0
   trade 397 (2017-07-31) cols 579:3,580:4 bottom 776.250 -> -1.035R (range -1.032..-1.038) mask=0 inc=0
   trade 401 (2017-08-04) cols 584:7 bottom 776.000 -> -1.031R (range -1.028..-1.034) mask=0 inc=0
   trade 403 (2017-08-08) cols 586:6,587:1 bottom 777.000 -> -1.048R (range -1.045..-1.050) mask=0 inc=0
   trade 405 (2017-08-10) cols 588:5,589:2 bottom 776.000 -> -1.031R (range -1.028..-1.034) mask=0 inc=0
   trade 408 (2017-08-15) cols 591:2,592:5 bottom 776.250 -> -1.035R (range -1.032..-1.038) mask=0 inc=0
   trade 410 (2017-08-17) cols 593:1,594:6 bottom 777.000 -> -1.048R (range -1.045..-1.050) mask=0 inc=0
   trade 414 (2017-08-23) cols 598:5,599:2 bottom 776.250 -> -1.035R (range -1.032..-1.038) mask=0 inc=0
   trade 419 (2017-08-30) cols 603:1,604:6 bottom 776.000 -> -1.031R (range -1.028..-1.034) mask=0 inc=0
   trade 421 (2017-09-01) cols 606:7 bottom 776.000 -> -1.031R (range -1.028..-1.034) mask=0 inc=0
   trade 427 (2017-09-12) cols 612:3,613:4 bottom 776.250 -> -1.035R (range -1.032..-1.038) mask=0 inc=0
   trade 432 (2017-09-19) cols 618:7 bottom 776.375 -> -1.037R (range -1.034..-1.040) mask=0 inc=0
   trade 433 (2017-09-20) cols 619:6,620:1 bottom 776.000 -> -1.031R (range -1.028..-1.034) mask=0 inc=0
   trade 438 (2017-09-27) cols 624:2,625:5 bottom 776.000 -> -1.031R (range -1.028..-1.034) mask=0 inc=0
   trade 439 (2017-09-28) cols 625:1,626:6 bottom 776.000 -> -1.031R (range -1.028..-1.034) mask=0 inc=0
   trade 441 (2017-10-02) cols 628:7 bottom 776.375 -> -1.037R (range -1.034..-1.040) mask=0 inc=0
   trade 443 (2017-10-04) cols 630:6,631:1 bottom 777.000 -> -1.048R (range -1.045..-1.050) mask=0 inc=0
   trade 448 (2017-10-11) cols 635:1,636:6 bottom 776.125 -> -1.033R (range -1.030..-1.036) mask=0 inc=0
   trade 449 (2017-10-12) cols 636:1,637:6 bottom 776.375 -> -1.037R (range -1.034..-1.040) mask=0 inc=0
   trade 451 (2017-10-16) cols 639:7 bottom 776.375 -> -1.037R (range -1.034..-1.040) mask=0 inc=0
   trade 469 (2017-11-09) cols 659:7 bottom 776.125 -> -1.033R (range -1.030..-1.036) mask=0 inc=0
   trade 476 (2017-11-20) cols 666:2,667:5 bottom 776.375 -> -1.037R (range -1.034..-1.040) mask=0 inc=0
   trade 494 (2017-12-15) cols 686:4,687:3 bottom 776.000 -> -1.031R (range -1.028..-1.034) mask=0 inc=0
   trade 495 (2017-12-18) cols 687:3,688:4 bottom 776.000 -> -1.031R (range -1.028..-1.034) mask=0 inc=0
   trade 516 (2018-01-19) cols 710:2,711:5 bottom 776.000 -> -1.031R (range -1.028..-1.034) mask=0 inc=0
   trade 576 (2018-04-17) cols 777:7 bottom 776.000 -> -1.031R (range -1.028..-1.034) mask=0 inc=0
   trade 790 (2019-02-22) cols 1013:7 bottom 776.000 -> -1.031R (range -1.028..-1.034) mask=0 inc=0
   trade 796 (2019-03-04) cols 1019:3,1020:4 bottom 776.000 -> -1.031R (range -1.028..-1.034) mask=0 inc=0
   trade 807 (2019-03-19) cols 1031:2,1032:5 bottom 776.000 -> -1.031R (range -1.028..-1.034) mask=0 inc=0
   trade 812 (2019-03-26) cols 1037:6,1038:1 bottom 776.000 -> -1.031R (range -1.028..-1.034) mask=0 inc=0
   trade 837 (2019-05-01) cols 1064:2,1065:5 bottom 776.000 -> -1.031R (range -1.028..-1.034) mask=0 inc=0
   trade 1002 (2019-12-24) cols 1246:2,1247:5 bottom 803.000 -> -1.483R (range -1.481..-1.486) mask=0 inc=0
   trade 1794 (2023-02-16) cols 2120:7 bottom 776.000 -> -1.031R (range -1.028..-1.034) mask=0 inc=0
 bars with bottom > feasible -1R upper bound + 0.5 px (0.0084R): 589
 bars with bottom > feasible -1R upper bound + 1.0 px (0.0168R): 328
 bars with bottom > feasible -1R upper bound + 1.5 px (0.0251R): 211
 bars with bottom > feasible -1R upper bound + 2.0 px (0.0335R): 148
 bars with bottom > feasible -1R upper bound + 3.0 px (0.0503R): 64
 bars with bottom > feasible -1R upper bound + 4.0 px (0.0670R): 25
 no visible bar (|PnL|<~0.03R): [(40, '2016-03-01'), (134, '2016-07-14'), (147, '2016-08-02'), (187, '2016-09-28'), (190, '2016-10-03'), (359, '2017-06-06'), (509, '2018-01-09'), (679, '2018-09-12'), (708, '2018-10-23'), (721, '2018-11-09'), (861, '2019-06-05'), (867, '2019-06-13'), (874, '2019-06-24'), (898, '2019-07-29'), (1000, '2019-12-20'), (1023, '2020-01-27'), (1061, '2020-03-20'), (1104, '2020-05-21'), (1108, '2020-05-28'), (1668, '2022-08-17'), (1723, '2022-11-03')]
````

---

## 27. `supporting/figure_measurement/geom.py`

````text
# Fit bar pitch/offset: compare predicted 'all bars present' coverage with observed coverage
# (row just below zero line + row just above it; every non-zero bar is in exactly one of them).
import sys
sys.path.insert(0,'.')
from figlib import Fig
f=Fig(sys.argv[1])
yb=f.zero+4; ya=f.zero-4
S=[None]*f.W
for x in range(f.L+2,f.R-1):
    a=f.a8(x,yb); b=f.a8(x,ya)
    S[x]=round((a or 0)+(b or 0))
xs=range(f.L+2,f.R-1)
print('sum coverage/8 =',sum(S[x] for x in xs)/8.0,'px;  /0.8/pitch =',sum(S[x] for x in xs)/8.0/(0.8*f.pitch),'bars (non-zero |PnL|>~0.07R)')
from collections import Counter
print('S histogram',sorted(Counter(S[x] for x in xs).items()))
def pred(delta,pitch,wfrac,n=1800):
    P=[0]*(f.W+2)
    for i in range(0,n+1):
        c=f.xt0+0.5+delta+i*pitch; a=c-wfrac*pitch/2; b=c+wfrac*pitch/2
        for k in range(int(a)-1,int(b)+2):
            if k<0 or k>=f.W: continue
            for j in range(8):
                sx=k+(j+0.5)/8
                if a<=sx<b: P[k]+=1
    return P
best=None
res=[]
for wfrac in (0.8,):
  for dp in [i*0.00005 for i in range(-14,15)]:
    for dd in [i*0.0625 for i in range(-12,13)]:
        P=pred(dd,f.pitch+dp,wfrac)
        # mismatch counted only where observed exceeds prediction (missing bars are allowed: zero-PnL or tiny bars)
        over=sum(max(0,S[x]-P[x]) for x in xs); under=sum(max(0,P[x]-S[x]) for x in xs)
        res.append((over,under,dd,dp))
res.sort()
for r in res[:12]: print('over=%d under=%d delta=%.4f dpitch=%.5f pitch=%.5f'%(r[0],r[1],r[2],r[3],f.pitch+r[3]))
res.sort(key=lambda r:r[0]+r[1])
print('by total abs:')
for r in res[:8]: print('over=%d under=%d delta=%.4f dpitch=%.5f pitch=%.5f'%(r[0],r[1],r[2],r[3],f.pitch+r[3]))
````

---

## 28. `supporting/figure_measurement/geom2.py`

````text
# Finer geometry fit (offset, pitch, bar-width fraction); reports residuals along x.
import sys
sys.path.insert(0,'.')
from figlib import Fig
f=Fig(sys.argv[1])
yb=f.zero+4; ya=f.zero-4
S=[0]*f.W
xs=range(f.L+2,f.R-1)
for x in xs:
    a=f.a8(x,yb); b=f.a8(x,ya); S[x]=round((a or 0)+(b or 0))
def pred(delta,pitch,wfrac,n=1800):
    P=[0]*(f.W+2)
    w=wfrac*pitch
    for i in range(0,n+1):
        c=f.xt0+0.5+delta+i*pitch; a=c-w/2; b=c+w/2
        k0=int(a)
        for k in (k0,k0+1):
            if k<0 or k>=f.W: continue
            for j in range(8):
                sx=k+(j+0.5)/8
                if a<=sx<b: P[k]+=1
    return P
res=[]
for wfrac in (0.78,0.79,0.80,0.81,0.82):
  for dp in [i*0.00002 for i in range(-5,16)]:
    for dd in [i/32.0 for i in range(-16,1)]:
        P=pred(dd,f.pitch+dp,wfrac)
        over=sum(max(0,S[x]-P[x]) for x in xs); under=sum(max(0,P[x]-S[x]) for x in xs)
        res.append((over+0.0*under,over,under,dd,dp,wfrac))
res.sort()
for r in res[:10]: print('over=%d under=%d delta=%.4f pitch=%.5f wfrac=%.2f'%(r[1],r[2],r[3],f.pitch+r[4],r[5]))
_,o,u,dd,dp,wf=res[0]
P=pred(dd,f.pitch+dp,wf)
# residual by x-bucket
for x0 in range(f.L,f.R,200):
    seg=range(max(x0,f.L+2),min(x0+200,f.R-1))
    print(x0,'over',sum(max(0,S[x]-P[x]) for x in seg),'under',sum(max(0,P[x]-S[x]) for x in seg))
# right-hand end: last columns
print('last 12 columns S:',[S[x] for x in range(f.R-13,f.R-1)],' P:',[P[x] for x in range(f.R-13,f.R-1)])
print('first 12 columns S:',[S[x] for x in range(f.L+2,f.L+14)],' P:',[P[x] for x in range(f.L+2,f.L+14)])
print('BEST',sys.argv[1],dd,f.pitch+dp,wf)
````

---

## 29. `supporting/figure_measurement/grid.py`

````text
# Print a block of pixels as bar-coverage eighths (0-8) where the pixel is a pure blend of bar blue (0,114,189) over white;
# otherwise print a letter: r=reddish, k=dark/gray, ?=other.  usage: grid.py prefix x0 y0 w h
import sys
pre=sys.argv[1]; x0,y0,w,h=map(int,sys.argv[2:6])
W,H=map(int,open(pre+'.dim').read().split()); d=open(pre+'.rgb','rb').read()
def px(x,y):
    i=(y*W+x)*3; return d[i],d[i+1],d[i+2]
def code(x,y):
    r,g,b=px(x,y)
    n=round((255-r)/31.875)
    er=255-n*31.875; eg=255-n*(141/8); eb=255-n*(66/8)
    if abs(r-er)<=2 and abs(g-eg)<=2 and abs(b-eb)<=2: return '.' if n==0 else str(n)
    if r>g+40 and r>b+40: return 'r'
    if abs(r-g)<6 and abs(g-b)<6: return 'k' if r<200 else 'g'
    return '?'
print('     '+''.join(str((x//10)%10) if x%10==0 else ' ' for x in range(x0,x0+w)))
for y in range(y0,y0+h):
    print('%4d '%y+''.join(code(x,y) for x in range(x0,x0+w)))
if len(sys.argv)>6:
    for y in range(y0,y0+h):
        print(y,' '.join('%02x%02x%02x'%px(x,y) for x in range(x0,x0+int(sys.argv[6]))))
````

---

## 30. `supporting/figure_measurement/inkcount.py`

````text
# Attribution-free counts: (a) ink = sum of bar coverage in a row / mean samples per bar -> number of bars reaching that row;
# (b) naive number of pixel columns with bar colour in that row.
import sys
sys.path.insert(0,'.')
from figlib import Fig
pre=sys.argv[1]; f=Fig(pre)
RHO={f.red[0]:90/255.0,f.red[0]+1:179/255.0,f.red[1]:90/255.0}
YCAL={'img160':(712.25,59.497),'img195':(714.00,59.664)}; y0c,s=YCAL[pre]
per_bar=0.8*f.pitch*8
def cov(x,y):
    r,g,b=f.px(x,y); rho=RHO.get(y,0.0)
    if rho==0.0 and r>b+12: return None
    if r<100 and b<140 and (rho==0.0 or x<f.L+24 or x>f.R-24): return None
    return (b-g)*8.0/(75.0*(1-rho))
print(f.name,'mean samples per bar %.3f'%per_bar)
print(' row  R(row centre)  ink_bars  cols>=1/8  cols>=4/8  masked_cols')
for y in list(range(f.zero+2,f.zero+5))+list(range(int(y0c+0.80*s),int(y0c+1.12*s))):
    tot=0.0; c1=0; c4=0; m=0
    for k in range(f.L+1,f.R):
        c=cov(k,y)
        if c is None: m+=1; continue
        tot+=c
        if c>=0.5: c1+=1
        if c>=3.5: c4+=1
    print(' %d  %.4f  %7.1f  %5d  %5d  %4d%s'%(y,-(y-y0c)/s,tot/per_bar,c1,c4,m,'  (red line row)' if y in RHO else ''))
````

---

## 31. `supporting/figure_measurement/pagecontent.py`

````text
# Inspect page objects: which XObjects each page uses, and what drawing operators its content stream has.
import sys,re,zlib
d=open(sys.argv[1],'rb').read()
objs={}
for m in re.finditer(rb'(?<!\d)(\d+) 0 obj', d):
    n=int(m.group(1)); e=d.find(b'endobj',m.end()); objs[n]=d[m.end():e]
# object streams
for n,b in list(objs.items()):
    if b'/ObjStm' in b[:300]:
        hdr=b[:b.index(b'stream')]
        N=int(re.search(rb'/N (\d+)',hdr).group(1)); F=int(re.search(rb'/First (\d+)',hdr).group(1))
        L=int(re.search(rb'/Length (\d+)',hdr).group(1))
        p=b.index(b'stream')+6
        p+= 2 if b[p:p+2]==b'\r\n' else 1
        s=zlib.decompress(b[p:p+L])
        nums=s[:F].split()
        for i in range(N):
            on=int(nums[2*i]); off=int(nums[2*i+1]); off2=int(nums[2*i+3]) if i+1<N else len(s)-F
            objs[on]=s[F+off:F+off2]
pages=[(n,b) for n,b in objs.items() if re.search(rb'/Type\s*/Page(?!s)',b)]
print('pages',len(pages))
def stream(n):
    b=objs[n]; hdr=b[:b.index(b'stream')]
    L=re.search(rb'/Length (\d+)( 0 R)?',hdr)
    ln=int(L.group(1))
    if L.group(2): ln=int(objs[ln].strip())
    p=b.index(b'stream')+6
    p+= 2 if b[p:p+2]==b'\r\n' else 1
    s=b[p:p+ln]
    return zlib.decompress(s) if b'FlateDecode' in hdr else s
for n,b in pages:
    c=re.search(rb'/Contents (\d+) 0 R',b)
    cs=stream(int(c.group(1)))
    dos=re.findall(rb'/(\S+) Do',cs)
    if not dos: continue
    res=b
    r=re.search(rb'/Resources (\d+) 0 R',b)
    if r: res=objs[int(r.group(1))]
    xo=re.search(rb'/XObject\s*(<<.*?>>|\d+ 0 R)',res,re.S)
    xos=xo.group(1)
    if xos[:1].isdigit(): xos=objs[int(xos.split()[0])]
    # path ops
    npath=len(re.findall(rb'\s(re|l|c)\s',cs)); nfill=len(re.findall(rb'\s(f|f\*|S|B)\s',cs))
    txt=re.search(rb'Figure',cs)
    print('pageobj',n,'Do',dos,'XObject dict',xos[:200],'len(content)',len(cs),'path ops',npath,'paint ops',nfill)
    for mm in re.finditer(rb'q\s+([-\d. ]+) cm\s+/(\S+) Do',cs):
        print('   cm',mm.group(1),mm.group(2))
````

---

## 32. `supporting/figure_measurement/pdfobj.py`

````text
import sys,re,zlib
d=open(sys.argv[1],'rb').read()
print(len(d))
# find image xobjects
for m in re.finditer(rb'(\d+) (\d+) obj(.{0,1500}?)stream\r?\n', d, re.S):
    hdr=m.group(3)
    if b'/Image' in hdr:
        print(m.group(1).decode(), m.start(), hdr[:600].replace(b'\n',b' ').replace(b'\r',b' '))
print('objstm', len(re.findall(rb'/ObjStm',d)), 'xref streams', len(re.findall(rb'/XRef',d)))
````

---

## 33. `supporting/figure_measurement/pdfpng.swift`

````text
import Foundation
import PDFKit
import AppKit
let a = CommandLine.arguments
let doc = PDFDocument(url: URL(fileURLWithPath: a[1]))!
for s in a[3...] {
    let n = Int(s)!
    let page = doc.page(at: n-1)!
    let b = page.bounds(for: .mediaBox)
    let scale: CGFloat = 2.0
    let img = page.thumbnail(of: NSSize(width: b.width*scale, height: b.height*scale), for: .mediaBox)
    let rep = NSBitmapImageRep(data: img.tiffRepresentation!)!
    try! rep.representation(using: .png, properties: [:])!.write(to: URL(fileURLWithPath: "\(a[2])_p\(n).png"))
}
````

---

## 34. `supporting/figure_measurement/rawcrop.py`

````text
# Crop a region from a raw .rgb dump and write PNG with integer nearest-neighbour upscaling.
# usage: python3 -I rawcrop.py prefix x0 y0 w h scale out.png
import sys,zlib,struct
pre=sys.argv[1]; x0,y0,w,h,sc=map(int,sys.argv[2:7]); out=sys.argv[7]
W,H=map(int,open(pre+'.dim').read().split()); d=open(pre+'.rgb','rb').read()
rows=[]
for y in range(y0,y0+h):
    r=d[(y*W+x0)*3:(y*W+x0+w)*3]
    if sc>1:
        r=b''.join(r[i:i+3]*sc for i in range(0,len(r),3))
    rows.extend([b'\x00'+r]*sc)
def chunk(t,b):
    c=struct.pack('>I',len(b))+t+b; return c+struct.pack('>I',zlib.crc32(t+b)&0xffffffff)
png=b'\x89PNG\r\n\x1a\n'+chunk(b'IHDR',struct.pack('>IIBBBBB',w*sc,h*sc,8,2,0,0,0))+chunk(b'IDAT',zlib.compress(b''.join(rows),6))+chunk(b'IEND',b'')
open(out,'wb').write(png)
````

---

## 35. `supporting/figure_measurement/rowprof.py`

````text
# Print pixel colours along a row segment, and colour histogram of plot-area pixels in the loss band.
import sys
from collections import Counter
pre=sys.argv[1]; y=int(sys.argv[2]); x0=int(sys.argv[3]); n=int(sys.argv[4])
W,H=map(int,open(pre+'.dim').read().split()); d=open(pre+'.rgb','rb').read()
def px(x,y):
    i=(y*W+x)*3; return d[i],d[i+1],d[i+2]
print(' '.join('%d:%02x%02x%02x'%((x,)+px(x,y)) for x in range(x0,x0+n)))
c=Counter()
for yy in range(y-3,y+4):
    for x in range(145,W-10): c[px(x,yy)]+=1
print(c.most_common(25))
````

---

## 36. `supporting/figure_measurement/runs.py`

````text
# Illustration: what naive counts give at a row just above the -1R floor, versus the per-trade decode.
import sys
sys.path.insert(0,'.')
from figlib import Fig
pre,tsv,y=sys.argv[1],sys.argv[2],int(sys.argv[3]); f=Fig(pre)
c=[]
for x in range(f.L+1,f.R):
    r,g,b=f.px(x,y); c.append((b-g)*8.0/75.0 if not (r<100 and b<140) else 0.0)
any_=[v>=0.5 for v in c]; half=[v>=3.5 for v in c]
def runs(m): return sum(1 for i,v in enumerate(m) if v and (i==0 or not m[i-1]))
rows=[l.rstrip('\n').split('\t') for l in open(tsv)][1:]
n=sum(1 for r in rows if float(r[4])>=y+1 and r[9]!='9')
# geometry: bars spanning two columns, columns touched by two bars
two=sum(1 for r in rows if ',' in r[1]); 
from collections import Counter
cc=Counter()
for r in rows:
    for kn in r[1].split(','):
        if kn: cc[kn.split(':')[0]]+=1
print(f.name,'row',y,': columns with any bar colour',sum(any_),'; columns >= half covered',sum(half),'; connected runs of coloured columns',runs(any_),'; ink/%.3f = %.1f bars'%(0.8*f.pitch*8,sum(c)/(0.8*f.pitch*8)),'; per-trade decode (bars passing fully through this row):',n)
print('   geometry: %d of %d bars span two pixel columns; %d of %d plot columns receive samples from two different bars'%(two,len(rows),sum(1 for k,v in cc.items() if v==2),f.R-f.L-1))
````

---

## 37. `supporting/figure_measurement/sens.sh`

````text
#!/bin/sh
# Sensitivity of the per-trade counts to the assumed bar geometry (offset shift in px, bar-width fraction).
for pre in img160 img195; do
 for d in -0.0625 0 0.0625; do for w in 0.79 0.80 0.81; do
  python3 -I decode.py $pre sens_tmp.tsv $d $w | head -1 | sed 's/worst.*//' | tr '\n' ' '
  if [ $pre = img160 ]; then lo=772.2; else lo=774.1; fi
  awk -F'\t' -v lo=$lo -v d=$d -v w=$w 'NR>1 && $10!=9 {if($5>=lo)a++; if($5>=lo-1.2 && $5<lo)b++; if($4>0)l++; if($3==1)wn++} END{printf "| shift=%s wfrac=%s floor_or_beyond=%d within1.2px_above=%d losers=%d winners=%d\n",d,w,a,b,l,wn}' sens_tmp.tsv
 done; done
done
rm -f sens_tmp.tsv
````

---

## 38. `supporting/figure_measurement/summarize.py`

````text
# Summaries of the per-trade decode.
import sys
from collections import Counter
sys.path.insert(0,'.')
from figlib import Fig
pre,tsv=sys.argv[1],sys.argv[2]; f=Fig(pre)
YCAL={'img160':(712.25,59.497,771.50,772.00),'img195':(714.00,59.664,773.50,773.83)}
y0c,s,m1lo,m1hi=YCAL[pre]
rows=[l.rstrip('\n').split('\t') for l in open(tsv)][1:]
T=[dict(i=int(r[0]),win=int(r[2]),depth=float(r[3]),bot=float(r[4]),R=float(r[5]),endrow=int(r[6]),ef=int(r[7]),mask=int(r[8]),inc=int(r[9])) for r in rows]
N=len(T)
los=[t for t in T if t['depth']>0]; win=[t for t in T if t['win']]
both=[t for t in T if t['depth']>0 and t['win']]; none=[t for t in T if t['depth']==0 and not t['win']]
print(f.name,'bars',N,' losers(visible below zero line)',len(los),' winners',len(win),' both(conflict)',len(both),' neither(|PnL|<~0.04R, zero, or hidden)',len(none))
print(' neither trade#:',[t['i'] for t in none])
print(' win share of visible: %.1f%%  of all: %.1f%%'%(100.0*len(win)/(len(win)+len(los)-len(both)),100.0*len(win)/N))
ml=sum(t['R'] for t in los)/len(los)
print(' mean decoded loss %.3f R ; red Average Loss line core row %d -> %.3f R'%(ml,f.red[0]+1,-(f.red[0]+1-y0c)/s))
# histogram of loss in 0.05R bins
h=Counter()
for t in los: h[int(-t['R']/0.05)]+=1
print(' loss histogram (bin lower edge in -R: count):',' '.join('%.2f:%d'%(k*0.05,v) for k,v in sorted(h.items())))
# bottom edge distribution near -1R (edge coords), eighth px
print(' -1R level (edge coords) feasible %.2f..%.2f'%(m1lo+0.5,m1hi+0.5))
hb=Counter()
for t in los:
    if t['bot']>m1lo+0.5-6: hb[round(t['bot']*8)/8.0]+=1
print(' bottom-edge histogram near/below -1R (edge px: count):')
for k,v in sorted(hb.items()): print('   %.3f (%.4fR): %d'%(k,-(k-(y0c+0.5))/s,v))
for thr in (0.90,0.95,0.97,0.98,0.99,1.0):
    print(' losers with R <= -%.2f: %d'%(thr,sum(1 for t in los if t['R']<=-thr+1e-9)))
print(' flagged inconsistent among R<=-0.95:',sum(1 for t in los if t['R']<=-0.95 and t['inc']),' masked near end:',sum(1 for t in los if t['R']<=-0.95 and t['mask']))
````

---

## 39. `supporting/figure_measurement/summary_output.txt`

````text
img160 rows 714 829 total residual (eighths) loss side: 7392 over 116 rows; worst rows: [(407.1, 755), (391.6, 757), (196.3, 756), (146.7, 772), (142.0, 723), (141.8, 722)]
 residual at winners row: 62.7 ; residual at first loss row 139.5 (total possible ink per row ~12675 eighths)
img195 rows 716 831 total residual (eighths) loss side: 6487 over 116 rows; worst rows: [(578.4, 773), (556.3, 771), (232.0, 774), (225.6, 772), (93.4, 775), (88.5, 750)]
 residual at winners row: 37.9 ; residual at first loss row 87.4 (total possible ink per row ~12659 eighths)
Figure 3 (QQQ) bars 1795  losers(visible below zero line) 1343  winners 429  both(conflict) 1  neither(|PnL|<~0.04R, zero, or hidden) 24
 neither trade#: [14, 59, 90, 135, 190, 202, 303, 313, 375, 384, 432, 460, 481, 509, 613, 679, 717, 829, 898, 997, 1023, 1122, 1125, 1217]
 win share of visible: 24.2%  of all: 23.9%
 mean decoded loss -0.724 R ; red Average Loss line core row 756 -> -0.735 R
 loss histogram (bin lower edge in -R: count): 0.00:8 0.05:4 0.10:10 0.15:26 0.20:37 0.25:45 0.30:55 0.35:48 0.40:75 0.45:59 0.50:49 0.55:66 0.60:59 0.65:50 0.70:39 0.75:58 0.80:48 0.85:45 0.90:37 0.95:34 1.00:490 1.95:1
 -1R level (edge coords) feasible 772.00..772.50
 bottom-edge histogram near/below -1R (edge px: count):
   766.125 (-0.8971R): 1
   766.250 (-0.8992R): 2
   766.375 (-0.9013R): 1
   766.500 (-0.9034R): 4
   766.625 (-0.9055R): 1
   766.750 (-0.9076R): 1
   767.000 (-0.9118R): 4
   767.125 (-0.9139R): 1
   767.250 (-0.9160R): 4
   767.500 (-0.9202R): 1
   767.625 (-0.9223R): 1
   768.000 (-0.9286R): 1
   768.125 (-0.9307R): 1
   768.375 (-0.9349R): 1
   768.500 (-0.9370R): 1
   768.625 (-0.9391R): 1
   768.750 (-0.9412R): 5
   769.000 (-0.9454R): 6
   769.125 (-0.9475R): 2
   769.250 (-0.9496R): 1
   769.375 (-0.9517R): 1
   769.625 (-0.9559R): 3
   769.750 (-0.9580R): 2
   770.000 (-0.9622R): 4
   770.375 (-0.9685R): 3
   770.500 (-0.9706R): 1
   770.625 (-0.9727R): 2
   770.750 (-0.9748R): 2
   771.000 (-0.9790R): 2
   771.250 (-0.9832R): 1
   771.375 (-0.9853R): 6
   771.500 (-0.9874R): 2
   771.625 (-0.9895R): 2
   771.750 (-0.9916R): 1
   772.000 (-0.9958R): 2
   772.250 (-1.0001R): 4
   772.375 (-1.0022R): 161
   772.500 (-1.0043R): 178
   772.625 (-1.0064R): 114
   772.750 (-1.0085R): 23
   773.000 (-1.0127R): 10
   830.000 (-1.9707R): 1
 losers with R <= -0.90: 562
 losers with R <= -0.95: 525
 losers with R <= -0.97: 512
 losers with R <= -0.98: 505
 losers with R <= -0.99: 494
 losers with R <= -1.00: 491
 flagged inconsistent among R<=-0.95: 4  masked near end: 4
Figure 6 (TQQQ) bars 1795  losers(visible below zero line) 1343  winners 434  both(conflict) 3  neither(|PnL|<~0.04R, zero, or hidden) 21
 neither trade#: [40, 134, 147, 187, 190, 359, 509, 679, 708, 721, 861, 867, 874, 898, 1000, 1023, 1061, 1104, 1108, 1668, 1723]
 win share of visible: 24.5%  of all: 24.2%
 mean decoded loss -0.974 R ; red Average Loss line core row 772 -> -0.972 R
 loss histogram (bin lower edge in -R: count): 0.00:6 0.05:2 0.10:2 0.15:2 0.20:2 0.25:4 0.30:5 0.35:4 0.40:4 0.45:10 0.50:11 0.55:7 0.60:13 0.65:7 0.70:5 0.75:19 0.80:14 0.85:8 0.90:16 0.95:24 1.00:1103 1.05:72 1.10:2 1.45:1
 -1R level (edge coords) feasible 774.00..774.33
 bottom-edge histogram near/below -1R (edge px: count):
   768.250 (-0.9009R): 1
   768.500 (-0.9051R): 1
   769.000 (-0.9134R): 2
   769.250 (-0.9176R): 1
   769.375 (-0.9197R): 1
   769.500 (-0.9218R): 1
   769.625 (-0.9239R): 1
   769.750 (-0.9260R): 1
   770.125 (-0.9323R): 1
   770.375 (-0.9365R): 1
   770.625 (-0.9407R): 1
   771.000 (-0.9470R): 4
   772.000 (-0.9637R): 5
   773.000 (-0.9805R): 11
   774.125 (-0.9993R): 8
   774.250 (-1.0014R): 52
   774.375 (-1.0035R): 141
   774.500 (-1.0056R): 159
   774.625 (-1.0077R): 144
   774.750 (-1.0098R): 93
   775.000 (-1.0140R): 180
   775.125 (-1.0161R): 31
   775.250 (-1.0182R): 50
   775.375 (-1.0203R): 31
   775.500 (-1.0224R): 22
   775.625 (-1.0245R): 33
   775.750 (-1.0266R): 31
   776.000 (-1.0308R): 34
   776.125 (-1.0329R): 10
   776.250 (-1.0350R): 19
   776.375 (-1.0371R): 20
   776.500 (-1.0392R): 7
   776.625 (-1.0412R): 9
   776.750 (-1.0433R): 7
   777.000 (-1.0475R): 25
   777.125 (-1.0496R): 5
   777.250 (-1.0517R): 11
   777.375 (-1.0538R): 5
   777.500 (-1.0559R): 5
   777.625 (-1.0580R): 6
   777.750 (-1.0601R): 5
   778.000 (-1.0643R): 10
   778.125 (-1.0664R): 3
   778.250 (-1.0685R): 5
   778.375 (-1.0706R): 5
   778.500 (-1.0727R): 2
   778.625 (-1.0748R): 3
   778.750 (-1.0769R): 2
   779.000 (-1.0811R): 3
   779.125 (-1.0831R): 1
   779.250 (-1.0852R): 1
   779.500 (-1.0894R): 1
   779.625 (-1.0915R): 2
   780.000 (-1.0978R): 2
   780.375 (-1.1041R): 1
   781.250 (-1.1188R): 1
   803.000 (-1.4833R): 1
 losers with R <= -0.90: 1218
 losers with R <= -0.95: 1202
 losers with R <= -0.97: 1197
 losers with R <= -0.98: 1197
 losers with R <= -0.99: 1186
 losers with R <= -1.00: 1178
 flagged inconsistent among R<=-0.95: 19  masked near end: 5
````

---

## 40. `supporting/figure_measurement/text.swift`

````text
import Foundation
import PDFKit
let a = CommandLine.arguments
let doc = PDFDocument(url: URL(fileURLWithPath: a[1]))!
print("PAGES", doc.pageCount)
for i in 0..<doc.pageCount {
    let p = doc.page(at: i)!
    print("=====PAGE \(i+1) \(p.bounds(for: .mediaBox))=====")
    print(p.string ?? "")
}
````

---

## 41. `supporting/figure_measurement/tickraw.py`

````text
import sys
sys.path.insert(0,'.')
from figlib import Fig
f=Fig(sys.argv[1]); ys=list(map(int,sys.argv[2].split(','))); xs=list(map(int,sys.argv[3].split(',')))
for yc in ys:
    for y in range(yc-3,yc+4):
        print(y,' '.join('%d:%02x%02x%02x'%((x,)+f.px(x,y)) for x in xs))
    print()
````

---

## 42. `supporting/figure_measurement/ticks.py`

````text
# Tick marks (inward from frame) on the left/right (y ticks) and bottom/top (x ticks); frame line thickness profile.
import sys
pre=sys.argv[1]; L,R,T,B=map(int,sys.argv[2:6])
W,H=map(int,open(pre+'.dim').read().split()); d=open(pre+'.rgb','rb').read()
def px(x,y):
    i=(y*W+x)*3; return d[i],d[i+1],d[i+2]
def lum(x,y):
    r,g,b=px(x,y); return (r+g+b)/3
print('frame row profile (lum at x=L+300) around T,B:')
for y0 in (T,B):
    print(y0,[round(lum(L+301,y)) for y in range(y0-3,y0+4)])
print('frame col profile (lum at y=T+7) around L,R:')
for x0 in (L,R):
    print(x0,[round(lum(x,T+7)) for x in range(x0-3,x0+4)])
# y ticks: scan x in L+3..L+14 on left side
def runs(vals):
    out=[];s=None
    for i,v in vals:
        if v and s is None: s=i
        if not v and s is not None: out.append((s,prev)); s=None
        prev=i
    if s is not None: out.append((s,prev))
    return out
lt=runs([(y,all(lum(x,y)<140 for x in range(L+4,L+14))) for y in range(T-2,B+3)])
rt=runs([(y,all(lum(x,y)<140 for x in range(R-13,R-3))) for y in range(T-2,B+3)])
print('left ticks rows',lt); print('right ticks rows',rt)
bt=runs([(x,all(lum(x,y)<140 for y in range(B-13,B-3))) for x in range(L-2,R+3)])
tt=runs([(x,all(lum(x,y)<140 for y in range(T+4,T+14))) for x in range(L-2,R+3)])
print('bottom ticks cols',bt); print('top ticks cols',tt)
# weighted centres of left ticks using darkness at x=L+8
def centre(a,b,f):
    ws=[(i,255-f(i)) for i in range(a-2,b+3)]
    return sum(i*w for i,w in ws)/sum(w for i,w in ws)
print('left tick centres',[round(centre(a,b,lambda y:lum(L+20,y) if False else lum(L+8,y)),2) for a,b in lt])
print('bottom tick centres',[round(centre(a,b,lambda x:lum(x,B-8)),2) for a,b in bt])
````

---

## 43. `supporting/figure_measurement/tops.py`

````text
# Gain side: top edge of the tallest bars (is the 10R cap respected?), plus runs/column illustration near -1R.
import sys
sys.path.insert(0,'.')
from figlib import Fig
from collections import Counter
pre=sys.argv[1]; f=Fig(pre)
YCAL={'img160':(712.25,59.497,117.00,117.50),'img195':(714.00,59.664,117.17,117.50)}; y0c,s,t10lo,t10hi=YCAL[pre]
def blue(x,y):
    r,g,b=f.px(x,y)
    return (b-g)*8.0/75.0 if not (r>b+12) and not (r<100 and b<140) and not (abs(r-g)<3 and b>r+60 and r>60) else 0.0
tops=Counter(); ex=[]
for x in range(f.L+2,f.R-1):
    # walk up from the zero line while the column has bar colour (skip the AveragePnL / Average Gain line rows)
    y=f.zero-2; top=None
    while y>f.T+1:
        r,g,b=f.px(x,y)
        isbar=(b-g)>=8 and (r<g) and not (r==g)
        line=(abs(r-g)<=2)   # gray/black/blue horizontal lines and white
        if isbar: top=y
        elif not line: pass
        elif (r,g,b)==(255,255,255) or (abs(r-g)<=2 and abs(g-b)<=2 and r>200):
            # white or light grid: stop unless a line row sits just above
            if f.px(x,y-1)==(255,255,255) or y-1<=f.T+1: break
        y-=1
    if top is not None and top<200: tops[top]+=1; ex.append((x,top))
print(f.name,'columns whose bar reaches above row 200 (>%.1fR): top-row histogram'%(-(200-y0c)/s),sorted(tops.items()))
print('  10R tick row 117 (true level row-centre %.2f..%.2f); frame top row %d'%(t10lo,t10hi,f.T))
for x,top in ex:
    if top<=int(sys.argv[2]) and top>=int(sys.argv[3]):
        col=[f.px(x,y) for y in range(top-2,top+2)]
        print('   col %d (trade ~%.1f) top row %d:'%(x,(x+0.5-(f.xt0+0.5-0.28125))/f.pitch,top),' '.join('%02x%02x%02x'%c for c in col))
````

---

## 44. `supporting/figure_measurement/yscale.py`

````text
# Feasible vertical calibration from the pixel-snapped tick rows: y_row(R) = a + s*(11-R); each tick drawn at round(y).
import sys
TICKS={'img160':[58,117,177,236,296,355,415,474,534,593,653,712,772,831],
       'img195':[58,117,177,237,296,356,416,475,535,595,654,714,774,833]}
def feasible(t):
    out=[]
    N=400
    for ia in range(-N,N+1):
        a=t[0]+ia*0.5/N
        for is_ in range(0,1201):
            s=59.0+is_/1200.0
            ok=True
            for k,v in enumerate(t):
                y=a+s*k
                if not (v-0.5<=y<v+0.5): ok=False;break
            if ok: out.append((a,s))
    return out
for k,t in TICKS.items():
    F=feasible(t)
    ss=[s for a,s in F]; y1=[a+12*s for a,s in F]; y0=[a+11*s for a,s in F]; y10=[a+s for a,s in F]
    mid=lambda v:(min(v)+max(v))/2
    print(k,'n feasible',len(F))
    print('  px per R: %.3f .. %.3f (mid %.3f)'%(min(ss),max(ss),mid(ss)))
    print('  row-centre of 0R : %.2f .. %.2f (mid %.2f)'%(min(y0),max(y0),mid(y0)))
    print('  row-centre of -1R: %.2f .. %.2f (mid %.2f)'%(min(y1),max(y1),mid(y1)))
    print('  row-centre of 10R: %.2f .. %.2f (mid %.2f)'%(min(y10),max(y10),mid(y10)))
    d=[12*s for a,s in F]
    print('  naive frame interpolation: s=%.3f  y(-1R)=%.2f'%((t[-1]-t[0])/13.0,t[0]+12*(t[-1]-t[0])/13.0))
````
