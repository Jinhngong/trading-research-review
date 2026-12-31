# S1 audit of the Trading Research specifications, version 0.6.2

30 December 2026. Commit read: `8c2f53c719df332ccd57b8bbf9f4133a437b57fb`. Read-only audit: no project file was changed, nothing was pushed, no market data was used, and no gate is marked as passed.

**Contents.** A. Verdict · B. Audit matrix, the five priority areas, and where the reviewers disagreed · C. Corrections · D. Your decisions · E. S1 recommendation · F. Route to historical simulation · G. Final instruction · H. Limits

**Short names.** SPEC, VAL, DEC, DATA = `FINAL_STRATEGY_SPEC_REGISTER.md`, `FINAL_VALIDATION_PROTOCOL.md`, `FINAL_USER_DECISIONS.md`, `FINAL_DATA_AND_LICENCE_DECISION.md`, all in `06_final_reconciliation/supporting/`. REP = `07_synthetic_prototype/reports/REPORTING_REQUIREMENTS.md`. IC = `IC_IMPLEMENTATION_CONVENTIONS.md`, in `07_synthetic_prototype/specs/rules/`, as are the rule modules `R-…` and `V-…`. "l." is a line number. "ORB" is the Strategy A paper and "SPY" the Strategy B paper; page numbers are PDF pages. "First window" (W1 in the files) is the data used for the first simulation: to 17 February 2023 for A, to April 2024 for B.

---

## A. Executive verdict

| Question | Answer |
|---|---|
| Do the 19 files follow their sources? | **Yes, on every trading rule.** Three reviewers and I found no wrong formula, time, size, cost or window |
| Are they consistent with each other? | **Yes on rules.** Both programs agree with the text and with each other in every check repeated here. Three passages about *gates* contradict each other |
| Are they transparent? | **Almost.** One statement about a source is wrong, and several of our own choices are not labelled as ours |
| Are material issues open? | Yes. The four that matter are below |
| Is S1 acknowledgement appropriate now? | **Not yet. Correct once, then acknowledge.** No further review round is needed in between |

**The four issues that matter, in plain language**

1. **The SPY paper does show something our files say it does not.** The files say the paper is silent about a price that is above the band but below VWAP. The paper's own example day (Figure 5(b), p.13) shows that situation at 13:30, and the strategy stays out. Our `B1-paper` file would buy. The paper's text and its figure disagree, so the choice is yours (H-06), but you should make it with this evidence in front of you.
2. **The paper's "7,668 trades" are almost certainly orders, not completed trades.** Our programs count completed trades. Without a correction, a perfect replication would look wrong by a factor of two.
3. **One day in March 2020 breaks Strategy A's delayed-entry result under the built settings.** Trading halted 44 seconds after the entry decision on 12 March 2020. An official filing now confirms the time. With the built settings, the headline result for that test is "incomplete" with any vendor's data. The first simulation, which uses the paper's own prices, still gets its headline figure.
4. **The free second data source cannot repair the first window at all.** It reaches back two years. The windows end in 2023 and 2024.

None of these says anything about whether the strategies make money.

---

## B. Three-agent audit matrix

**Who did what.** Reviewer A: Strategy A, 8 files. Reviewer B: Strategy B, 11 files. Reviewer C: execution, assumptions and validation, all 19. "Lead" is me. I checked every item below against the source or by running the programs, and the last column of B3 says where I changed a reviewer's conclusion. The three original reports are in `supporting/`.

### B1. Items that need an action

Severity: *High* can change how a result is read. *Medium* can mislead or delay. *Low* is a label or a small omission. No item is Critical. "Before S1" means it goes into the single batch of section C.

| # | Found by | Files affected | Source | Where in the specification | Finding | Severity | Class | Estimated effect | Action | Gate |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | B, Lead (separately) | `B1-paper`, `B2-paper`, `B1-exec.text`, `B2-exec.text` | SPY Figure 5(b) and text p.13; text p.9, p.36 | SPEC §4.2 l.625 (= R-4.2), §4.4 l.663, §4.7 l.797; DEC H-06 l.165, l.168; `EVIDENCE_REGISTER.md` l.40 | The files say the paper does not cover "above the band, below VWAP". Figure 5(b) shows it at 13:30 with no new order. `B1-paper` would buy at 13:30 and sell at 14:00 | High | SPECIFICATION DEFECT (the statement); USER DECISION REQUIRED (the rule) | On random synthetic prices: 2 to 3% more orders. On SPY: unknown | Correct the statement. The rule waits for H-06 | Before S1; F0 |
| 2 | B; checked by Lead | `B0/B1/B2-paper` | SPY Table 4 p.16; traded days in Tables 5 and 6, pp.19–21; both listings count orders | SPEC §4.7 l.788–797; REP row 2.7 l.46 | 5,494 "trades" over 2,620 traded days is 2.1 a day, which fits orders. Both counts planned in REP 2.7 are completed trades | Medium | SPECIFICATION DEFECT | A correct run would show about half the published number | Report orders beside completed trades | Before S1; used at R3 |
| 3 | A and C (from memory), Lead (official source) | `A1-exec`, `A2-exec` | [SEC release 34-92428](https://sec.gov/files/rules/sro/nyse/2021/34-92428.pdf), pp.6–8 | SPEC §6 item 25 l.1199; VAL §8.5 l.504; DEC H-13 l.270 | Marked NOT VERIFIED. The filing gives the 12 March 2020 halt as 09:35:44, for 15 minutes. Both programs, on synthetic prices with that halt: `E1` has no observable fill, and every later session has no result | High | USER DECISION REQUIRED (H-11, H-13, H-17); LATER-GATE ITEM (R2, R4) | About 41% of the sessions, and the headline figure of `E1` (unless that day's first candle was flat) | Record the times and the effect. Decide nothing | Before S1 (text); F0 and R4 |
| 4 | A and C, differing; Lead | 4 paper files of A | ORB p.8 text and Figure 3; Figure 6 p.12 | SPEC §1.1 l.200, §6 item 23 l.1197; DEC l.380 | The gap rule is honestly labelled as taken from the notebooks. The paper's own figures were not used as evidence: each shows one loss well beyond −1R | Medium | PROVISIONAL FILL-IN, correctly labelled; evidence incomplete | See B2, area A | Add the evidence. No rule change | Before S1 (text); counted at R3 |
| 5 | A; measured again by Lead | `A2-paper.*` | ORB Table 1 p.6 (silent); Figure 6 p.12 | SPEC §0 l.41 (= R-0.0), §1.2 l.207 (= R-1.2) | "Prices are as traded" stands as a fact. The paper is silent. Figure 6 suggests split-adjusted prices for TQQQ | Medium | SPECIFICATION DEFECT (unlabelled choice) | `A2-paper` could end about 1.2 times as high as the paper's result from this alone (estimate) | Label it, and list it as a possible cause of a difference | Before S1; used at R3 |
| 6 | C; reproduced by Lead | `B0/B1/B2-paper` | None (our own rules) | VAL §1 l.57, l.60, l.81–82; DEC l.87, l.92, l.242, l.360, l.362 | These three files carry H-11 and H-12 as open settings, yet the files are frozen before the first run and the questions are asked after it | Medium | SPECIFICATION DEFECT (gate order) | Near zero on SPY. In 32 synthetic data sets with rare gaps, other answers changed 4, 4 and 1 runs | Ask both at F0 for these three files | Before S1 (text); F0 |
| 7 | Lead | `B2-paper` | SPY p.31 | SPEC §4.7 l.799 | The file says figures in the paper's answers to readers are for other samples. The monthly table on p.31 covers the paper's own sample | Medium | SPECIFICATION DEFECT | None on results. It is the only published comparison for a start in 2016 | Name it as a target, with its limit (F6) | Before S1; used at R3 |
| 8 | C, Lead (separately) | All 19 | None | DATA §2 l.44, §3.2 l.101; DEC H-13 l.267, H-15 | The files say that gaps outside the overlap cannot be repaired. They never say that the overlap misses the whole first window | Medium | SPECIFICATION DEFECT (text); USER DECISION REQUIRED (H-02, H-03, H-13) | One missing minute that matters leaves that file's result incomplete | Say so next to the questions | Before S1 (text); F0 |
| 9 | C, Lead (separately) | Gate records | None | REP §5 l.103, l.105; IC §20 l.350–351; against VAL §1 l.81–82 and §8.1 l.412 | REP blocks the freeze on 16 report outputs, and R4 on optional runs. VAL, which defines the gates, does not | Medium | SPECIFICATION DEFECT (gate text) | Avoidable delay. No figure changes | One list, in VAL | Before S1; F1 |
| 10 | C; Lead | All | None | VAL §1 l.90; SPEC §2.5 l.450 | R2 needs "no unexplained gaps". Whether a gap whose cause is never found fails the gate, or passes with an unpriced session, can be read both ways. Calendar, split and dividend records are not on R2's list | Medium | USER DECISION REQUIRED; LATER-GATE ITEM (R2) | On the free route, the strict reading could stop the first simulation | Put the question to you. Complete the list | F0; R2 |
| 11 | C; reproduced by Lead | Engine; no present file | None | `engine/config.py` l.35; `strategy_b.py` from l.268; IC-94 | If someone adds the entry level `EQ` to a Strategy B file, the engine runs and gives `E1` prices under the name `EQ`. The second program refuses | Low | SPECIFICATION DEFECT (program against IC-94) | None today. A wrong label after a careless edit | One check and one test | Same batch; needed by F1 |
| 12 | B, C, Lead | `B0/B1/B2-paper` | SPY p.25 | SPEC §4.4 l.651; `fixed.fill` | "Fill at the close of the decision bar" is marked SETTLED. The paper never states a fill price. The rule comes from the code | Low | SPECIFICATION DEFECT (label) | About a cent an order, sign unknown | Label as fill-in | Before S1 |
| 13 | A, B, C, Lead | All 19 | None | `tools/build_specs.py` l.36, l.458; `CONFIGURATION_REGISTER.md` §2 | One label, SETTLED, covers source facts, accepted choices of ours, and one point marked NOT VERIFIED elsewhere | Low | SPECIFICATION DEFECT (label) | None on results | Print the basis of each entry | Before S1 |
| 14 | Lead; B saw no need | `B1-*`, `B2-*` | SPY p.9, pp.12–13 | SPEC §4.1 l.600; `EVIDENCE_REGISTER.md` l.41 | The half-hour stop check is stated as a fact. It is a well-supported reading | Low | SOURCE-CORRECT; label can be more exact | None | See B2, area B | Before S1 |
| 15 | A, C | `A1-exec`, `A2-exec`; `B1-exec.*`, `B2-exec.*` | ORB pp.4, 8 (both sides traded; silent on restrictions) | SPEC §2.3 l.376; IC-35 l.116; `CONFIGURATION_REGISTER.md` l.74 | Under a short-sale restriction, A sends no short order and B does. Neither is labelled as our choice, and B's was never put to you | Low | PROVISIONAL FILL-IN, unlabelled; USER DECISION REQUIRED | A few volatile days. It may flatter B | Label both, add the question | Before S1 (label); F1 step 2 |
| 16 | B | `B2-paper` | SPY p.24 | SPEC §4 l.579, §6 item 23 | On about 20% of days the paper paid a lower commission. `B2-paper` does not mention it | Low | SPECIFICATION DEFECT (omission) | 1 to 2% of final equity (estimate) | One sentence in the file | Before S1 |
| 17 | A, C | Exec files (power text) | ORB p.8 | VAL §8.3 l.425 against SPEC §1.4 l.245 | VAL calls the paper's 0.13 "gross". It is after commission | Low | SPECIFICATION DEFECT | Wording only | Correct the word | Before S1 |
| 18 | A; Lead | `A-nb2025`, `A-nb2026` | Notebook 2025 cells 2 and 4, and its article page; notebook 2026 cell 16 | SPEC §1.3 l.228, §1.4; R-0.0 l.11, l.15; V-8.1 l.10 | Missing: the 2025 notebook's published results and dates, and the 2026 notebook's second mode. Misleading: "subtracts a risk-free term" (coded as 0). R-0.0's clock rules conflict with the notebooks' row rules, and no sentence says which wins | Low | SPECIFICATION DEFECT (omission) | None on results. Prevents a comparison with the wrong curve | Add the facts and one precedence sentence | Before S1 |
| 19 | A, C | 4 paper files of A | ORB p.8, Figure 3; p.4 | SPEC F-A10 l.196, l.202; l.154 | The files do not give the sample dates. F-A10 states as fact that all 1,795 sessions traded; l.202 rightly calls it an inference. Flat first candles mean fewer trades in a rule-following run | Low | SPECIFICATION DEFECT (omission) | A slightly lower trade count at R3 is expected | Add dates, soften F-A10 | Before S1 |
| 20 | Lead | Register only | None | `EVIDENCE_REGISTER.md` l.61–62 | Still says conventions run to IC-88 and lists six conflicts. There are 94 and ten | Low | SPECIFICATION DEFECT (out of date) | None | Update two rows | Before S1 |
| 21 | A | Exec files | ORB p.8 | R-1.5 l.9 | Results in `R_budget` are not comparable with the paper's 0.13 and 0.18 under another margin cap. Only the S1 package says so | Low | LATER-GATE ITEM (R4) | A false comparison | One sentence | Same batch |
| 22 | C | Loader | None | IC-80 l.274 | A volume with a decimal part stops the program | Low | LATER-GATE ITEM (R2) | A stop, not a wrong figure | Decide the conversion once a vendor's format is known | R2 |

### B2. The five priority areas

**Area A. Strategy A: a price that jumps past the stop**

- **What the paper says and shows.** The text says losses were capped at −1R plus commission and gains at 10R (ORB p.8). The figures are not so clean. I measured them. In Figure 3 (QQQ), 673 trades stop out in full, and exactly one is far deeper, at −2R or beyond. In Figure 6 (TQQQ), one is at about −1.5R. By their position they fall about 16 March 2020 and 24 December 2019. No gain exceeds 10R.
- **What we assume.** If a one-minute bar opens beyond the stop, we fill at that open. This comes from both notebooks and is labelled so (F-A5, F-A7).
- **Is the claim kept apart from the assumption?** Yes, in SPEC l.200, SPEC §6 item 23 and DEC l.380. The evidence from the figures is missing (item 4).
- **How large is it?** The extra loss is the jump divided by the planned risk. For a $100 share with a $0.10 stop distance:

| Case | Loss on the trade | In units of the planned risk per share |
|---|---|---|
| Filled at the stop | $0.10 a share | 1 |
| Bar opens $0.30 beyond the stop | $0.40 a share | 4 |

At the 4× cap (1,000 shares on $25,000) that is 1.6% of equity instead of 0.4%.

- **Why it matters.** The paper's average result is only 0.13R a trade with 24% winners. If every losing trade overshot by 0.05R on average, the mean would fall by at most about 0.04R, or 29%. About 0.17R would erase it. This is arithmetic on published averages, not a finding about the market.
- **Conclusion.** Unresolved, correctly provisional, and measured at R3.

**Area B. Strategy B: when the stop is checked**

- **Evidence for half-hour checks.** The paper says trades happen only at the half hours (SPY p.9). Its example days exit at 14:00 and 13:00 (pp.12–13). In Figure 5(b), price crosses VWAP some minutes before 13:00 and the sale is at 13:00. Both public listings do the same.
- **Evidence against.** One phrase on p.13, "as soon as".
- **Honestly labelled?** Mostly. SPEC l.600 names the contrary phrase but states the rule as a fact. It should be called the best-supported reading. A continuous stop is already listed as a separate idea (SPEC l.84), not as this strategy.

**Area C. Strategy B1: positions and VWAP**

| Rule | Basis | Label today |
|---|---|---|
| Band formulas, twelve decision times, stop at the tighter of band and VWAP | SPY pp.6–9, p.13 | Source fact. Right |
| VWAP over regular hours | SPY p.13, note 2 | Source fact. Right |
| VWAP from the typical price (high, low and close averaged) | Both listings; paper silent | F-B8. Right |
| Exact equality does not trigger | Both listings; paper silent | F-B3. Right |
| Exit is checked first; no new entry on the same side at that decision | Our choice; Figure 5(b) at 13:00 agrees | F-B4. Right |
| Entry above the band **and exactly on** VWAP | Our two texts differ | IC-71, open. Right |
| Entry above the band and **below** VWAP | Text p.9 enters; Figure 5(b) does not; both listings do not | **Wrong statement, item 1** |
| A reversal is two orders | Both listings | F-B6. Right |
| Fill at the close of the decision bar | Both listings; paper silent | **Unlabelled, item 12** |

**Area D. Are stand-in prices presented as real fills?**

No. SPEC §2.1, §2.2 and §4.6, VAL §5 and the files all call them proxies.

| Name | Meaning | What it is |
|---|---|---|
| `E0` | Price at the very moment of the decision | Idealised. Nobody can trade it |
| `E1` | Open of the next one-minute bar, up to 60 seconds later | The version of record. Still a stand-in |
| `E2` | One bar later still (Strategy A only) | A sensitivity check |
| `EQ` | From quotes | Not built |

Neither `E1` nor `E2` uses information from after the decision. Reviewer C randomised the bars in between in 96 runs, and no order moved. A one-minute bar cannot show whether the stop or the target came first, or whether an entry and exit in one bar were one trade. The files say so.

**Area E. IC-83 and IC-93**

| | SPEC | VAL | DEC | Conventions | Fixtures | Gate records |
|---|---|---|---|---|---|---|
| IC-83 (exit priced in the entry's own bar) | §2.5, §2.6, §4.6: open | §3, assertion 7: open | l.361–362: open | l.245: open | S-10, S-14, S-15, S-19, S-21 hold the built price | S1 package §4: open |
| IC-93 (adverse price equal to the entry's print) | §2.3 l.360: open | §3 l.280: open | l.364: open | l.258: open | S-16 | S1 package §4: open |

Both are recorded as open everywhere that counts. Three small faults: the evidence register is out of date (item 20); case 7c can affect Strategy B paper files, which are frozen before it is asked (item 6); and VAL row A-16 says without a condition that the two prints differ, while SPEC names that conflict. **I have not approved or resolved either.**

### B3. Where the reviewers disagreed, and how I settled it

| Point | Views | Evidence I went back to | Result |
|---|---|---|---|
| Must anything be corrected before S1? | B: yes, item 1. A: one small batch, then S1. C: nothing has to be | VAL's S1 condition ("You have reviewed them"); the text of H-06 | C is right about the formal condition. But you would be acknowledging a false statement, and the corrected files get new hashes, so S1 would have to be recorded twice. **Correct first** |
| Gap pricing | A: the figures lean towards fills at the level. C: they support our rule | My own measurement of Figures 3 and 6 | **Unresolved.** One outlier in each figure rules out a strict fill at the level on every trade. Overshoots of a cent or two are smaller than one pixel, so the figures cannot confirm our rule either |
| Date of the QQQ outlier | A: about mid-March 2020. C: 16 March 2020 | My session count: position 1,057 is 16 March 2020 | C's date, *if* the axis counts sessions. The paper calls them trades |
| Half-hour stop | B: no change. Lead: label it as a reading | SPY p.9, p.13, Figure 5(b) | The rule stands. A one-line label change |
| Halt times | A and C: from memory | The SEC filing | Confirmed. The six Strategy B files I ran on synthetic copies of the four halt days all keep a result |
| Severity of the halt | A: Medium. C: High | Runs of both programs | High for the delayed-entry test at R4. The first simulation keeps its headline figure; it only differs from the paper on two halt days (F6) |
| Orders or trades | B: "almost certainly" orders | My check against the paper's profit per share | Agreed, as a strong inference. The paper does not say it |

### B4. What was checked and found right

| Subject | Class | Checked by |
|---|---|---|
| Strategy A: opening range, direction, entry, stop, 10R target, 1% risk, 4× cap, commission | SOURCE-CORRECT (ORB pp.4–6) | A, C |
| Strategy B: move, band, gap adjustment, decision times, share formula, 2% target, 4× cap, divisor 13, costs | SOURCE-CORRECT (SPY pp.6–15, 24–25) | B, C |
| Two notebook files and four code files | CODE-CORRECT. Reviewer A rebuilt the notebooks: 4,914 trades, 0 differences. Reviewer C's copies of all four author programs: 336 runs, 0 differences | A, B, C |
| Paper, notebook, code and executable files kept apart; published figures given to the right version | Correct | A, B, C |
| Sizing, warm-up, dividends, rounding, annualisation | Correct, with limits labelled | A, B, C |
| No use of future information | Reviewer C, reduced run: 211,633 checks, 0 failed | C |
| Test counts in the run log | The eight checks Reviewer C repeated all match, including 5,919 expected outputs in both programs | C |
| A third program, written from the text alone | 456 runs, 16,328 trades, 0 differences | C |

**The correction in version 0.6.2 (R10.1.2) introduces no new problem.** Reviewer C attacked it with odd spellings and wrong forms and found none. I read the full change: it touches one convention's text, the checking programs, tests, labels and reports, and no trading rule. Item 11 is an older gap.

---

## C. Confirmed corrections

One batch, as version 0.6.3. **No trading rule, setting, test case or expected figure changes.** Two groups need your attention, because they are more than wording: C3 changes gate text, and C4 changes one line of a program.

### C1. Statements that are wrong or incomplete

| # | File and section | Correction | Item |
|---|---|---|---|
| 1 | SPEC §4.2 (l.625), §4.4 row F-B4 (l.663), §4.7 (l.797); DEC H-06 (l.165, l.168); `schemas/EVIDENCE_REGISTER.md` row B4 | Replace "the paper does not say" with the evidence: text p.9 and p.36 against Figure 5(b). In H-06, drop "without evidence" and list the third reading as an unregistered alternative | 1 |
| 2 | SPEC §4.7 (l.788–797); REP row 2.7 | Name the paper's unit as orders (inference). Report orders and completed trades | 2 |
| 3 | SPEC §6 item 25 (l.1199); VAL §8.5 (l.504); DEC H-13 (l.270) | Enter the four halt times, the source, and the effect under the built settings. Keep the check at R2 | 3 |
| 4 | SPEC §1.1 (l.200), §6 item 23 (l.1197); DEC (l.380) | Add what Figures 3 and 6 show. Keep "unresolved" | 4 |
| 5 | SPEC §4.7 (l.799) | Except the p.31 monthly table from "other samples". Name it as a comparison for `B2-paper`, with its limit | 7 |
| 6 | DATA §2 (l.44), §3.2 (l.101); DEC H-02, H-03, H-13 (l.267), H-15 | State that the free second source covers no session of the first window | 8 |
| 7 | VAL §8.3 (l.425) | "Gross" becomes "after commission" | 17 |
| 8 | SPEC §1.3 (l.228), VAL §8.1 (l.410) | Add that the risk-free rate is coded as 0 | 18 |
| 9 | `schemas/EVIDENCE_REGISTER.md` rows C5 and C6 | IC-01 to IC-94, and ten conflicts | 20 |

### C2. Labels and facts that are missing

| # | File and section | Correction | Item |
|---|---|---|---|
| 10 | SPEC §0 (l.41), §1.2 (l.207), §6; VAL §4 (difference table); evidence register | "As-traded prices" becomes a numbered fill-in for the paper files, and a possible cause of a difference | 5 |
| 11 | SPEC §4.4 row "Fill" (l.651); `B0-paper`, `B1-paper`, `B2-paper` | The fill price becomes a numbered fill-in, from the code | 12 |
| 12 | `tools/build_specs.py` (l.458 text); `CONFIGURATION_REGISTER.md` §2 | Print the basis of each SETTLED entry: source, code, or our choice. No change to the configuration block | 13 |
| 13 | SPEC §4.1 (l.600); evidence register row B5 | Call the half-hour stop the best-supported reading, with its evidence | 14 |
| 14 | SPEC §2.3 (l.376), §4.6; IC-35; DEC (new open point); `CONFIGURATION_REGISTER.md` §3.2 | Label both short-sale rules as ours, and add the question | 15 |
| 15 | `B2-paper` | One sentence on the lower commission tier | 16 |
| 16 | SPEC §1.4; `A-nb2025`, `A-nb2026`; R-0.0 | Published results and dates of the 2025 notebook; second mode of the 2026 notebook; notebook row rules override R-0.0 in these two files | 18 |
| 17 | `A1-paper.*`, `A2-paper.*`; SPEC F-A10 (l.196) | Sample dates; "traded all 1,795 sessions" becomes an inference; fewer trades expected | 19 |
| 18 | R-1.5 (SPEC §1.5) | `R_budget` is not comparable with the paper's figures under another cap | 21 |

### C3. Gate text: please read these before you approve the batch

| # | File and section | Correction | What it changes | Item |
|---|---|---|---|---|
| 19 | VAL §1 (l.57, l.60, l.81–82); DEC (l.87, l.92, l.242, l.360, l.362) | Ask H-11 and H-12 at F0 for the three Strategy B paper files. IC-75 and IC-83 7b and 7c join them only if you choose a longer order life or a next-bar price | Two short questions move forward. No new gate | 6 |
| 20 | REP §5 (l.103, l.105); IC §20 (l.350–351); one sentence in VAL §1 | Follow VAL: definitions are fixed before the first run that reports them, and each report is built before it is issued. Optional runs do not block R4 | **Relaxes a block that I wrote into REP.** If you prefer the stricter version, VAL is changed to match REP instead, and the first run waits for the reports | 9 |
| 21 | VAL §1 row R2 (l.90) | Add calendar, split and dividend records to its list. Mark the gap question as open until you answer it | Completes the list. Decides nothing | 10 |

### C4. One program check

| # | File | Correction | Item |
|---|---|---|---|
| 22 | `engine/config.py`, `tests/` | The engine refuses an entry level that it does not implement. One new test | 11 |

**After the batch.** Rebuild the 19 files, repeat every synthetic test, and update the hashes, the run log and the S1 package. The proof that nothing else moved: every expected output stays identical.

---

## D. User decision register

Nothing here is decided or recommended. "Built now" is the provisional setting the programs run with. Full wording is in DEC under each number.

**How to use it.** Packet 1 is one sitting and is everything you must answer before the first historical run. Packets 2 and 3 can wait. Where you keep the built setting, no new test case is needed. Choices marked † need a new rule and new test cases first, which adds work before the freeze.

### Packet 1: before the first historical run (R3)

**1a. Arrangements for data (unlock R0, R1, R2)**

| ID | Question | Consequence of each choice |
|---|---|---|
| H-01 | Will you send the prepared questions to vendors and wait for written answers? Do you have university or employer access to a research database? | *Yes:* the only outside wait starts. *Rely on public terms instead:* faster, with the risk of breaching a clause. *No:* no real data at all |
| H-02 | If Alpaca's answer is acceptable, is it the source for QQQ and TQQQ? If not, do you want a paid source, and up to what amount? | *Alpaca only:* free, but see the note below. *Paid archive:* costs money, licence allows keeping the data, upstream source undocumented |
| H-03 | Is SPY from 2016 on enough to start Strategy B, labelled "partial replication"? | *Yes:* about half the paper's sample, without 2008. The totals of its Tables 1 to 4 cannot be matched, but B2 can be compared roughly, month by month, with a table in the paper (p.31, item 7). *No:* a purchase reaching back to April 2007 first |
| H-04 | Bars only for the first pass? | *Yes:* no result may be called executable. *No:* quote data must be licensed first. Blocks no gate either way |
| H-09 | Is the run zone a second account on this Mac or a separate machine? Will you make your everyday account a standard one? | *Second account:* cheapest that can pass. *Separate machine:* stronger, more file carrying. *Same account:* fails R1 |
| H-10 | Which Claude plan, and is model training on? Do you accept that I see totals only until a vendor allows more? | *Totals only:* you inspect individual trades yourself in the run zone. *More:* needs written vendor permission |

**Note for H-02, H-03 and H-13 (new in this audit, item 8 of section B).** The free second source reaches back two years, to about December 2024. The test windows end in February 2023 (A) and April 2024 (B). It therefore overlaps neither window, and cannot repair a single missing bar in them. On the free route, one unexplained gap at a needed minute leaves that file's result incomplete.

**1b. Strategy B rules (unlock F0)**

| ID | Question | Built now | Consequence of each choice |
|---|---|---|---|
| H-06 | Which Strategy B entry is evaluated? **New evidence: Figure 5(b), item 1 of section B** | Both, as separate files | *Both:* one more trial to count; nothing chosen without data. *Code rule only (beyond band and VWAP):* fits the figure and both listings, not the paper's text. *Text rule only (beyond band):* fits the text, not the figure. *Third reading †:* no new entry until price has been back inside the band; fits text and figure, is in no listing |
| H-07 (a) | A past day lacks a value for the 14-day band. Use the next older day when the market itself was shut? | Yes, and never across a data hole. Strict version shown beside it | *Strict as default:* no band from 13:30 on for 14 sessions after each early close. *Pass over data holes too:* a number for every day, with holes hidden |
| H-07 (b) | Must each of B2's 14 volatility returns cover exactly one session? | Yes | *Span the gap †:* keeps trading, mixes one-day and two-day returns |
| H-07 (c) | Strict version only: a position is open and the band cannot be formed. Close or hold? | Close | *Hold:* no stop check until a band returns. *Both:* one more trial |
| H-16 | Yesterday's last bar is missing though nothing traded after it. Carry the last price of that day? | Yes, only with evidence | *Never carry:* no trading the next session |
| IC-71 | Price beyond the band and exactly on VWAP. Enter? | Paper-text files enter | *No entry:* changes only exact ties |

**1c. Missing data and incomplete results (unlock F0; both strategies)**

| ID | Question | Built now | Consequence of each choice |
|---|---|---|---|
| H-13 | Does one session without a recorded return make the whole evaluation incomplete, with no headline figure? | Yes | *Yes:* strict and honest; on the free route it can happen from one bad minute, and it will almost certainly happen to Strategy A at `E1` (12 March 2020, item 3). *Leave the day out and show a count †:* a headline survives, with a possible bias. *A bound on the missing day †:* needs a broker's written terms first |
| H-17 (a) | After such a session, is account equity unknown for the rest of the run? | Yes | *Yes:* no later trade is sized. *Carry or restart †:* a figure exists and rests on an invented balance |
| H-17 (b) | Add a companion run with fixed equity, under its own name? | Listed, not registered | *Yes:* later days still show results; it is not the paper's strategy; one more analysis to count. *No:* nothing after the first gap |
| F-B12 | In a code file, does a session count as unpriced when its inputs are doubtful or the listing skips it? A yes to H-17 is not a yes to this | Withheld | *Yes:* code files can be reported outside their own table. *No:* they stay inside it |
| H-15 | A missing opening bar: a zero if the market was shut, no return if the data has a hole? | By cause | *Always no return:* stricter, more incomplete results |
| H-18 | Do the paper files treat a bar missing after entry by cause too? | By cause | *Read only the bars present †:* always a number, and assumes nothing happened in the hole |
| IC-72 | Strategy A, flat first candle, and bar 09:35 lost to a data hole. No return, or a zero? | No return | *Zero:* fewer incomplete results |
| IC-73 | Does the described range of an incomplete result include the later zeros? | No | *Yes:* two descriptive figures change |
| IC-83, 7a | Nothing trades after the entry bar. Is the exit priced in that same bar? | Yes, flagged | *No:* no return, so the result becomes incomplete. The file cannot show whether entry and exit were one trade |
| IC-91 | A halt runs into the close. Is the exit still priced? | Yes | *No:* such a session has no return |
| H-11, H-12, for `B0/B1/B2-paper` only (item 6) | In these three files, how long does an order wait when its minute has no trade, and what is recorded if it never fills? | One minute; a zero | *Longer wait, next bar's price, or no return:* each is built. Near zero effect on SPY. Choosing a longer wait or the next bar's price also brings IC-75 and IC-83 7b and 7c forward. The executable files are asked in packet 2 |
| R2 (item 10) | A gap whose cause is never found: does it stop the data gate, or does the gate pass with that session unpriced? | Not settled in the text | *Stops:* the first run waits for a better source. *Passes:* the run goes ahead, and the affected result may be incomplete under H-13 |

**1d. Reporting (unlock F0 and the first report)**

| ID | Question | Consequence |
|---|---|---|
| H-08, structure | One hurdle per strategy, one unit, numbers set only after costs have been studied? | *Yes:* numbers wait for packet 3. *Fix numbers now:* simpler, may rest on a wrong cost |
| Four definitions | Hit rate; opening range and overnight gap of an unpriced day; what counts as a suspect price (REPORTING_REQUIREMENTS 3.1, 3.2, 3.3, 3.7) | I propose the wording, you accept or change it. They must be fixed before results are seen, so that nobody picks a definition by its answer |

### Packet 2: before cost and execution stress (second step of F1, then R4)

| ID | Question | Built now | Other choice |
|---|---|---|---|
| H-05 | Broker and account type, or two reference margin scenarios with no claim that they are obtainable? | Two scenarios | Name a broker: written margin questions follow |
| H-11 | Does a modelled opening order lapse after one minute without a trade? | Yes; longer life shown beside it | *Longer life of record:* prices 12 March 2020, long after the signal |
| H-12 | A real minute without a trade: zero, next bar's price, or no return? | Zero | Each is built |
| H-14 | A bar missing while a position is open: by cause? | Yes | *Always no return †*, *always carry †* |
| IC-17 | Does a halt end at its recorded time, or when the notice could arrive? | Recorded time | *With delay:* some orders are not sent |
| IC-74 | Accept an exit delay of 60 seconds or more? | Accepted | *Refuse* |
| IC-75 | An extended order never fills, then an input is unknown. No return, or zero? | No return | *Zero* |
| IC-83, 7a to 7c | Same question as above for executable files, and for extended orders | Priced, flagged | *No fill, or no return* |
| IC-91 | Same question for executable files | Priced | *No return* |
| Short sales (item 15) | While a short-sale restriction is in force, may the strategy open a short? | A: no. B: yes | *Same rule for both*, or show both results. The comparison run is not built |
| IC-93 | May the adverse exit price equal the entry's own print? | Yes | *No †:* needs a new definition. The result of record does not change |
| Definitions | Break-even cost, the adverse result of a whole cell, share of net result (3.4, 3.5, 3.6) | Not built | Needed for the R4 tables |

### Packet 3: before statistics (R7)

H-08, the numbers: smallest net result worth continuing, its cost scenario, and how long you are prepared to wait for prospective evidence.

---

## E. S1 recommendation

**Correct the specifications first. Then acknowledge S1, without another review round.**

| Question | Answer |
|---|---|
| Are the 19 files accurate and transparent enough? | On rules, yes. On transparency, not quite: item 1 is a wrong statement about a source, placed inside a question you still have to answer |
| What truly prevents it? | Formally, nothing: S1 needs only your review. In practice, item 1 and the fact that corrected files get new hashes |
| What may stay provisional at S1? | All of section D, IC-83, IC-93 and the other open points, the 94 conventions, and the missing report outputs |
| What must be done before you record it? | Section C, once |
| Does version 0.6.2 add a new problem? | No |

You may also acknowledge 0.6.2 as it stands. The cost is a second acknowledgement after the corrections.

I give no acknowledgement wording now, because the files do not yet meet the standard you set for it. It will come with the corrected files, and will name their version and hashes. **S1 is not passed.**

---

## F. Fastest route to historical simulation

### F1. Five kinds of test, so that none is mistaken for another

| Kind | What it can show | Where it stands |
|---|---|---|
| Synthetic testing | The programs do what the text says | Done for version 0.6.2; repeated after the corrections |
| **Historical simulation, paper price rules (R3)** | Whether the published results can be reproduced | **The next milestone** |
| Historical simulation with a one-minute delay, costs and margin caps (R4) | How fragile the result is. Prices are still stand-ins | After packet 2 |
| Quote-based simulation (`EQ`) | A better estimate of a fill, still not a fill | Not built. Needs quote data (H-04) |
| Paper or live trading | Real behaviour of orders | Outside this plan. Not authorised |

### F2. Minimum sequence

| Step | What | Who | Can start when | Result | On the critical path? |
|---|---|---|---|---|---|
| 1 | Correction batch of section C, in one version (0.6.3), then the full synthetic run | Me, on your go-ahead | Now | New hashes, run log, list of changed lines | Yes, short |
| 2 | S1 acknowledgement, in your words | You | Step 1 | S1 on record | Yes |
| 3 | Decision packet 1, in one sitting; can be the same day as step 2 | You | Now for 1a; step 1 for H-06 | Dated decisions file; F0 | Yes |
| 4 | Written questions to vendors (DATA §6, ready to paste) | **You send them** | H-01, H-02, H-03, H-10 | Written permission; R0 | **Yes. The only wait nobody here controls, so start it first** |
| 5 | Record S2 to S5 on the new run | Me, you confirm | Step 2 | Gate record | Parallel |
| 6 | Freeze the 13 baseline files with your answers, run S3 to S5 again (first step of F1) | Me | Step 3 | Frozen hashes | Parallel with 4 |
| 7 | Reports needed for the first run (F3 below) | Me | Step 3, for the four definitions | Tested report program | Parallel with 4 |
| 8 | Run zone: you create the account; I prepare the runner, its refusal tests and the log on synthetic data; you do the eight access checks | Both | H-09 | S6, then R1 | Parallel with 4 |
| 9 | Data: calendar, splits, dividends, halt records, bars, quality audit (F4 below) | You download, in the run zone | R0 and R1 passed, and your separate approval of the download | R2 | Yes |
| 10 | **First historical simulation:** Strategy A, 2016 to 17 February 2023 | You start it in the run zone | Steps 6, 7, 9 | Reconciliation report | **Milestone** |
| 11 | Strategy B, 2016 to April 2024, partial | Same | Same | Same | Same run session |

Steps 5 to 8 can all finish while the vendor letters are out. If they do, the first run waits only for step 4 and then step 9.

### F3. Reports: what is needed first, and what can wait

**Finding (item 9 of section B).** REPORTING_REQUIREMENTS §5 says 16 missing outputs must be defined, built and tested before the first freeze. The protocol that defines the gates does not say that: the pass condition of F1 (VAL §1) names fixtures and assertions only, and VAL §8.1 asks for each figure before the first run *that reports it*. Following the protocol's own wording saves work without skipping a gate. The outputs that already have a definition are formed from records the programs write today (IC §20 l.351).

| When | Outputs (numbers of REPORTING_REQUIREMENTS) |
|---|---|
| Built before any real-data run | Run log and trial ledger, output screening (2.11, 2.12: part of the run zone). Second-source comparison (2.25: part of R2). Suspect prices (3.7). Unpriced sessions by cause with dates, and the label that blocks a headline on an incomplete result (2.3, 2.5) |
| **Defined** before the run, built before the R3 report is issued | Hit rate, range and gap of unpriced days (3.1 to 3.3). Reconciliation report (2.9). Trade counts as orders and as round trips (2.7, corrected). Cap share and mean R (2.19, 2.24). Gap exits counted (2.23). Lists and source's own figures (2.1, 2.2, 2.4, 2.6, 2.8, 2.10) |
| Before R4 | 2.13 to 2.18, 2.26, 2.27, 3.4, 3.5, part of 3.6, and the unbuilt runs of §4 |
| Before R6 and R7 | 2.20 to 2.22, rest of 3.6 |

### F4. Data the first run needs

| Need | Strategy A | Strategy B | State |
|---|---|---|---|
| One-minute bars, all US exchanges combined, unadjusted, regular hours | QQQ and TQQQ, 1 January 2016 to 17 February 2023 | SPY, 16 sessions before the first tested day, to April 2024. Full sample: from 9 April 2007 | No source confirmed |
| Written rights: storage, second account, what an AI may read, deletion | Yes | Yes | Questions drafted, not sent |
| Bar convention: is the stamp the start or end of the minute, which trades count, what happens in an empty minute | Yes | Yes | To be proved on the vendor's data at R2 |
| Exchange calendar with early closes | Yes | Yes | No official source read yet |
| Splits (TQQQ) and cash dividends (SPY code files) | TQQQ | SPY | Dates to be confirmed from the fund sponsor |
| Trading halts with start and end times | Yes | Yes | **March 2020 now found in an official filing** (item 3). Other halts: source open |
| Second source for repairs | Yes, an attempt is required | Yes | The free one does not reach either window |
| Quotes or trades | **Not needed** | **Not needed** | Only for `EQ` |

A single-exchange feed is not enough: opening ranges built from about 2.5% of volume would not be the strategy (DATA §2).

### F5. What bars can test, and what they cannot

| Testable with one-minute bars | Needs quotes or trades |
|---|---|
| Direction, range, stop and target levels, bands, VWAP from bars, sizing, compounding | The price a market order would really get |
| Whether a level was reached in a minute | The order of events inside a minute: stop or target first |
| Sensitivity to a one-minute later entry (`E0` against `E1`) | Delays shorter than a minute; spread; displayed size; partial fills |
| How often a bar opens beyond a stop, and by how much | The fill of a triggered stop inside a fast minute |
| Sensitivity to *assumed* costs | The actual cost |
| Results on days with halts, by a stated rule | Reopening auction fills; borrow availability for shorts |

### F6. The minimum defensible first simulation

| | Strategy A | Strategy B |
|---|---|---|
| Files | 4 paper files (`touch` and `through`, QQQ and TQQQ) and 2 notebook files | `B0-paper`, `B1-paper`, `B2-paper` and 4 code files |
| Window | 1 January 2016 to 17 February 2023, all of the paper's sample | 2016 to April 2024, labelled partial |
| Costs and prices | The paper's own | The paper's own |
| Checks | Both programs give identical trades. Every difference from the paper gets a named cause, or is listed as unexplained | The same |
| May be claimed | "The published result was, or was not, reproduced under these rules on this data" | The same, for the partial period |
| May not be claimed | That it makes money, that the prices were obtainable, or that one reading is right because it did better | The same |

**A target that fits the free route (item 7 of section B).** The SPY paper prints monthly returns of its final version, B2, from May 2007 to April 2024 (p.31). The 100 months from January 2016 to April 2024 compound to about 359% (my calculation from rounded figures). A run from 2016 can therefore be compared month by month. The limit: over all 204 months the table compounds to about 2,010%, against the 1,985% of Table 3. That is more than rounding explains, so it may come from a slightly different run. B0 and B1 have no such table.

**Differences from the papers that are already expected,** so that nobody "fixes" them later:

- Strategy A: fewer trades than 1,795, because flat first candles do not trade.
- Strategy A: a zero on 9 and 16 March 2020, when halts covered the opening minutes. The paper's chart probably has its largest QQQ loss on 16 March.
- Strategy A on TQQQ: a gap that comes from as-traded prices (item 5).
- Strategy B: about half the published trade count, until orders are counted (item 2).
- `B1-paper` and `B2-paper`: extra trades on days like Figure 5(b), depending on H-06 (item 1).

One limit on the notebook files: the 2025 notebook's published total (2,327.77%) runs to 21 February 2025, which is outside the first window. Its yearly returns for 2016 to 2022 are inside it and can be compared; together they imply about 1,219% to the end of 2022 (my multiplication of rounded figures).

### F7. Approvals that must exist before any real data

1. S1 in your words, after the corrections. 2. Packet 1 in writing. 3. Written vendor permission that covers the output level you want. 4. The run zone built and its eight checks passed. 5. A separate yes to download, naming the source, symbols, dates and any price. None of these exists today.

**Not needed for the first run,** and so not a reason to wait: a broker, margin terms, quote data, cost assumptions, the economic hurdle in numbers, or any answer of packet 2.

---

## G. Final implementation instruction

**CONSOLIDATED CORRECTIONS REQUIRED: List every necessary correction together in one batch, not as a series of piecemeal revisions.**

The list is corrections 1 to 22 of section C, in one version, 0.6.3:

- 1 to 9: wrong or incomplete statements
- 10 to 18: missing labels and facts
- 19 to 21: gate text
- 22: one program check

Then the full synthetic run, then your S1 acknowledgement. Item 22 of section B needs no correction now; it waits for a vendor's file format. Nothing has been implemented.

---

## H. Limits of this audit

- **It is not an independent verification.** The three reviewers and I are the same kind of model as the author of the files, in separate contexts. We can share a blind spot. No reviewer has read this final report.
- **Sources.** I used the copies of the papers, notebooks and listings saved on 26 and 27 December 2026, and did not download them again. The authors' own programs were not run; ours were rebuilt from reading them.
- **No market data.** Every run used synthetic prices. Effects marked "estimate" are not measurements of QQQ, TQQQ or SPY.
- **Figures.** Values from Figures 3, 5(b) and 6 are read from the images. Dates of single trades assume that one position on the axis is one session.
- **Not repeated:** the full causality runs, the three large comparisons of the two programs, the planted-fault test, and the second program's own 282 tests. For these I rely on the run log.
- **Not verified:** vendor terms and prices, which come from earlier passes; exchange and short-sale rules; halts other than those of March 2020.
- **This folder is new and is not published.** The project's root README was left alone, as you asked for no changes.
