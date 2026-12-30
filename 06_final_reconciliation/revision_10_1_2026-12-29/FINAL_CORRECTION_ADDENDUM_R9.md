# FINAL_CORRECTION_ADDENDUM_R9.md

**Revision 9 of the final reconciliation package.** Prepared 28 December 2026.

Revisions 1 to 8 each answered one review. This pass is different. It is one audit of the whole active package, one consolidated set of corrections, and one decision about implementation readiness. It was documentation and specification work only: no engine code, no fixture files, no fixture runs, no tests, no backtests, no market data, no vendor or broker contact, no purchase. Nothing is approved on your behalf.

How to read this file:
- Sections 1 to 10 are the ten parts of the report you asked for, in your order.
- The corrections have tags `Z1` to `Z7`. The same tag marks every changed passage inside the final files.
- Appendix A gives every changed passage, before and after, cut from the files by script. "Before" is revision 8 as published. "After" is the file as it now stands.
- Classes: **P0** prevents even a parameterised synthetic prototype. **P1** must be settled before specification freeze. **P2** must be settled before real-data research. **P3** is editorial or traceability. **USER DECISION** needs your choice. **SOURCE LIMITATION** cannot be resolved from the evidence held.
- Evidence labels are those of the package: DIRECT, AGENT, AUTHOR, INFERENCE, FILL-IN, NOT VERIFIED.
- This file adds to the eight earlier addenda. Where they differ, this one governs.
- Revision 8 is kept in `revision_8_2026-12-27/`. No archive folder was modified.
- File short names: SPEC, VAL, CHECK, DEC, ARCH, DATA, REPORT, CL, as in `FINAL_CHANGELOG.md`.

---

## 1. Repository revision audited

| Item | Result |
|---|---|
| Fetch of the published repository, 28 December 2026 | `main` is at commit `df18174403bafe8528fb1a1d09e5d4304f37cbd0`. That is revision 8. No newer commit exists |
| Local package against that commit | No differences in any file of `06_final_reconciliation/` |
| Working revision | Revision 8, as published |
| Snapshot | `revision_8_2026-12-27/` was created before any edit: 17 files, each identical to the published copy |
| Files read | The revision 8 addendum; REPORT; the combined file; SPEC, VAL, ARCH, DEC, DATA, CHECK, CL; the root README |
| Sources read against | The ORB paper and the SPY paper (text of every page); both ORB notebooks (every cell); the Python and MATLAB Strategy B listings as printed on the authors' pages (REPORT §6, sources 1 to 6) |
| Archives | `as_issued_2026-12-26/` and `revision_1` to `revision_8` were read for history only. None was changed |

The latest addendum and the combined file were not taken as correct because they are the latest. The combined file was compared part by part with the seven supporting files, and the revision 8 addendum was checked against the files it describes.

---

## 2. Executive verdict

1. **No P0 finding.** Nothing in the package prevents a parameterised synthetic prototype.
2. **The package is not ready for specification freeze**, as revision 8 already said. That has not changed, and it cannot change until you answer the decisions in section 7.
3. **The two known revision 8 issues are real and reach further than stated.** The F-B12 confirmation was named in one row of one file. Everywhere else the text said "pending H-17", so a yes to H-17 (a) or (b) read as approving it. And three more fixtures wait on H-17 than the gate text listed. Both are corrected (`Z1`).
4. **The audit found 60 findings in all: none P0, 21 P1, 12 P2, 24 P3, and 3 that are source limitations only. 4 of them also need a decision from you, and 3 carry a point that is not verified.** Most are rules that were implied and not written, or statements that had drifted apart between files. Each is in the register of section 4.
5. **Three findings are worth your attention before the rest:**
   - No rule said what a *paper* file does when a bar is missing after its entry. The existing rule (SPEC §2.6, decision H-14) was written for the `-exec` files only. This is a real gap, it needs your decision, and it is the new **H-18**.
   - `B1-code` was one spec ID for two public listings that differ. It is now two files, as `B2-code` already was. Nothing is chosen between the listings.
   - Neither paper is fully reproducible from its own text and public code. The ORB paper's sentence that losses were capped at −1R does not match how both notebooks price a bar that opens beyond the stop. The SPY paper mentions a slippage assumption and a commission tier that neither public listing contains. These are source limitations, recorded and not resolved.
6. **Gate S0 is stricter than a prototype needs.** None of H-06, H-07, H-17 or the structure of H-08 has to be answered before parameterised synthetic code is written, because every default, and every alternative the package defines, is either already a separate file or already has a fixture output. The alternatives it only describes are not built without your approval. They all have to be answered before freeze. Section 8 proposes a division of S0. It is a proposal: the gate table in VAL §1 is unchanged.
7. **Recommendation: begin the parameterised synthetic prototype**, with every open decision carried as a labelled provisional setting, once you give two things: your go-ahead to write code, which has never been given, and your acceptance of the gate division. Section 9 gives the trade-offs and the full sequence.
8. **No profitability claim is made or supported.** Nothing in this pass is evidence about either strategy's returns.

---

## 3. Independent technical findings

**Method.** Four read-only audits worked side by side, each given the source material and the active files and not my conclusions: Strategy A against the ORB paper and both notebooks; Strategy B against the SPY paper and both listings; the statistics and evaluation protocol; and the consistency of the files with each other. I then checked every finding acted on here against the live files, the saved page text of both papers, and the saved copies of the notebooks and listings. A finding I could not confirm is either left out or labelled NOT VERIFIED. What the audits could not read is in section 6.

After the corrections were made, a fifth, independent read compared the new passages with the unchanged text around them and with this file. It raised 21 points. Each was checked against the files. Those that held are corrected in this revision: four are new register rows (R9-57 to R9-60), and the rest were faults in my own new wording, fixed before this file was issued.

### 3.1 Strategy A

Checked against the paper and found correct: the opening range, direction, entry at the 09:35 open, stop at the range extreme, the 10× target, the size formula with its 1% and 4× terms, the commission, the $25,000 start and the published targets of Table 2 (ORB paper pp.5 to 13, DIRECT). The notebook table of SPEC §1.3 matches both notebooks line for line.

| Point | Source fact | What the package said | Status after revision 9 |
|---|---|---|---|
| Entry timing | Paper: enter at the open of the second five-minute candle (p.5). A bar's open can print before an order that depends on the previous close exists | `E0` idealised, `E1` the next-bar-open proxy, both labelled as reference prices and not fills | Unchanged, and correct |
| Fill price name | — | `P_fill` was used in three formulas and never defined | Defined: the fill reference before costs (`Z2`) |
| Stop and target rule | Paper p.5 gives levels only. Paper p.8 says losses were capped at −1R and gains at 10R. Both notebooks fill a bar that opens beyond the level at its open | F-A5 and F-A7 follow the notebooks; the p.8 sentence was not recorded | Recorded as a SOURCE LIMITATION. F-A5 and F-A7 kept. The alternative, a fill at the level, is stated and not registered |
| `-exec` stop test | A stop order triggers at or through its level | The price was in SPEC §5.2; the test was not written | Written (`Z2`) |
| Exit at the close | Both notebooks use the last bar's close | F-A9, and the scheduled-exit rule | Unchanged |
| Sizing and equity | Paper: `int` of the smaller of the risk term and the 4× term (p.5). Both notebooks: `floor`, first row set to the starting capital, loop from the second day, previous equity copied forward on every no-trade branch | The size rule was right. SPEC §0.3 said the notebooks' equity loop "was not read again" | The loop is recorded as read (`Z2`). A share count of zero or less with known equity now has a stated result |
| Missing bars | Paper silent. Notebooks count rows | Opening bars: by cause (H-15), paper and `-exec`. After the entry: `-exec` only (H-14). **Paper files: no rule** | Provisional by-cause rule for paper files, pending the new H-18 |
| Session boundaries | 2025 notebook keeps 09:30 to 15:59 every day. 2026 notebook removes post-close bars with a calendar | Recorded | A-10 now states the 2026 output as well |
| Paper against notebooks | Neither notebook is the paper's code. The 2025 one says it replicates the original MATLAB code (AUTHOR) | Kept as separate files | The self-description, the 2026 text-against-code difference on the target, and the notebooks' double-precision levels are recorded (`Z2`) |
| Short-sale restriction | Not in the paper or the notebooks | A flag "from a rule fixed before the run", with no condition on when it is known | It counts only if known at the decision (`Z2`). The restriction rule text itself is still unread (SPEC §6 item 5) |
| Bar-proxy limits | — | Stated at length in SPEC §2.1 and §2.2 | Unchanged, and correct. One addition: a market-wide halt after the decision can leave `E1` unpriced in every vendor's bars (section 3.3) |

### 3.2 Strategy B

Checked and found correct: the band, VWAP and decision definitions against the paper (pp.6, 7, 9, 13); the window logic of SPEC §4.5; the seven previous-close cases of §4.8; the algebra of §4.9; the 17-day table of §4.10; the three-case equity text and rule 7 of §4.10; fixtures B-32 to B-63 except one clause of B-30. Every code line quoted in §4.9 and §4.10 was found again, character for character, in the saved copies of both pages.

| Point | Source fact | What the package said | Status after revision 9 |
|---|---|---|---|
| Signal rules | Paper text: band only. Both listings: band and VWAP (`signal(ohlc(:,4)>UB & ohlc(:,4)>vwap) = 1;`) | Two readings, both written out (H-06) | Unchanged, and correct |
| VWAP | Typical price times volume, regular hours | F-B8 | Unchanged |
| Transitions | A position is held until a decision changes it | Stated | Unchanged |
| A price exactly on a band, position held | Listings: signal 0, position closed. `B1-paper`: strict stop test, position held | Not recorded by file | Recorded (`Z3`); B-7 extended |
| Reversal | Listings count two orders | F-B6. Fixture B-6 said "one-step reversal" for `B0` | B-6 reworded (`Z3`) |
| Band window and missing data | Listings take the rows present | By cause for paper and `-exec` files (H-07 a); code files literal | Unchanged. **Paper files had no rule for a bar missing inside the session itself**: provisional rule, pending H-18 |
| Daily volatility | Paper: 14 daily returns. MATLAB: 15. Python: 14 ending one day earlier | Three files; `V-consecutive` recommended | Unchanged. Not moved to log returns |
| Warm-up and index alignment | Both loops start at the second day; first processed day is day 15 of a complete file | The 17-day table | Confirmed |
| Python against MATLAB | Different skip tests; `sigma_open` formed differently; `round` treats an exact half differently | Skip tests and `sigma_open` recorded for the `B2-code` files. **`B1-code` was a single ID** | `B1-code` is now two files (`Z3`). The rounding difference is recorded as NOT VERIFIED from documentation |
| Position, lag, order count, commission | Quoted in SPEC §4.10 from both listings | Not in the register | Added, with what follows from them (`Z3`) |
| Processed, skipped, absent sessions | Verified in revision 8 | Rule 7 of §4.10 | Confirmed. No change |
| Literal equity against research-quality equity | The listings restart from the starting capital after a skipped day | Literal figures kept for the reconciliation table; §0.3 for everything else | Confirmed. The research rule is not put in place of the source behaviour |
| Missing dividend amount | Both listings treat it as zero and trade | SPEC §4.8 said `PC` was undefined for code files, against rule 1 of §4.10 | Corrected: code files keep the zero, and the session is `unresolved` (`Z3`) |
| Whether the listings are the paper's code | Paper p.30 mentions a slippage assumption in the shared code; p.24 a commission tier on about 20% of days. Neither listing has either | Not stated | SOURCE LIMITATION, recorded (`Z3`) |
| The Python page's own results | Prints 79.0% total return and a Sharpe ratio of 2.42 for 9 May 2022 to 22 April 2024 | Not recorded | Recorded as a reference for `B2-code-py`, not a pass mark (`Z3`) |

### 3.3 Statistics and evaluation

Checked and found correct: the power arithmetic of VAL §8.3 (about 1,225 sessions; 1,100 to 1,370 under rounding; about 6.2 ÷ Sharpe² years); the variance identity of SPEC §4.9 for simple returns, which is exact; the margin ratios of SPEC §3; the signs in the cost model; the statements in SPEC §0.3 about what does and does not depend on equity; and the completeness classes of VAL §8.5.

| Point | Finding | Class | Status after revision 9 |
|---|---|---|---|
| Returns and volatility | No file defined the annualised return, volatility or Sharpe ratio it reports. The papers do not state theirs. The ORB notebooks divide by n, and one subtracts a risk-free term | P2 | Defined in VAL §8.1 as a declared reporting convention, with the source's own figure shown beside it (`Z4`) |
| Compounding and share sizing | `cap_d` was described as a leverage cap. It limits the planned notional at the sizing price; the notional at the fill can be higher | P2 | Stated; the notional at each fill over equity is recorded (`Z4`). No buffer is added |
| Missing-return treatment | "An unknown return is never replaced by zero" stands beside the default of H-12, which enters a zero for a verified no-trade minute | P3 | The exception is named where the rule is stated (`Z7`) |
| Incomplete evaluations | A market-wide halt that begins after the 09:35:00 decision and before any print in the fill-reference minute leaves the `E1` order unobservable in every vendor's bars. Such halts fall inside the sample, in March 2020. Their exact times were not read from an official record | P2, NOT VERIFIED | Recorded in VAL §8.5, DEC H-13 and SPEC §6 item 25. Checked at R2 |
| Sample construction, warm-up, look-ahead | The causality assertions named prices and volume. A restriction flag, a halt notice and a dividend amount are inputs too | P2 | Assertion 6 and the perturbation test extended (`Z4`) |
| Windows | No file said which window R4 to R6 read, or that W2 must not be run before the W3 slice is set aside | P2 | Stated in VAL §9 (`Z4`) |
| Cost and margin | The grid's dimensions are listed and not enumerated; a full factorial is not intended | P2 | The cells to be run are written as a list before R4 (`Z4`) |
| Sensitivity registration and multiple testing | The test for the prospective window is not defined anywhere: no statistic, null, sidedness or level, and no statement of how many candidates are tested together. The cell of record is not fully named either | P2, USER DECISION | Not decided here. VAL §8.2 and DEC H-08 now say the later H-08 record must name them, before R7 |
| Trial accounting | Whether a synthetic run is a trial was not said. The trial ledger had two field lists | P3, P1 | A synthetic run is not a trial. ARCH §7 holds the one list (`Z4`, `Z6`) |
| Evidence before any claim | A replication claim needs gate R3: steps 1 and 2 exact and every other difference attributed. No profitability claim is possible before a complete cell meets your H-08 hurdle on W1, the W3 run is done, and prospective data exists. None of that exists | — | Unchanged. The package makes no such claim and this pass adds none |

---

## 4. Defect and consistency register

Every finding, with its class and what revision 9 did. "Corrected" means the files now say the right thing and Appendix A shows the passage. "Recorded" means the limitation or open point is now written where it applies. "Left" means not changed, with the reason.

| ID | Class | Where | Finding | Action |
|---|---|---|---|---|
| R9-01 | P1 | VAL §1 | The list of fixtures that wait on H-17 left out B-57, one clause of B-33, the second output of B-63 and one clause of assertion 21 | Corrected `Z1` |
| R9-02 | P1; USER DECISION | DEC H-17; SPEC §0.3, §4.4, §4.10, §6; VAL §1; CHECK; REPORT | The F-B12 confirmation existed in one DEC row only. Elsewhere "pending H-17" let a yes to (a) or (b) read as approving it. No file said what it blocks | Corrected `Z1`. The confirmation itself is in section 7 |
| R9-03 | P1; P3 | CHECK | No item for the F-B12 confirmation; no revision 8 note | Corrected `Z1`, `Z7` |
| R9-04 | P1 | VAL §1; SPEC §6 | "Each of H-11 to H-14 is a declared parameter with a fixture output under each setting" held for H-11 only. H-12 had outputs and no parameter name. H-13 and H-14 have a default only | Corrected `Z5`. H-12's three results are named `notrade_record` |
| R9-05 | P1 | ARCH §5.2, §5.3; SPEC §2.5, §4.5 | The manifest's field list had no delay parts, though SPEC declares them there and the runner refuses unknown fields. The refusal list omitted the delay boundary. Where `window_rule` and `lifetime_rule` are written was not said | Corrected `Z6` |
| R9-06 | P2 | VAL §1; DEC; SPEC §6; CHECK | H-13 was placed before R4. Paper files have been able to hold unpriced sessions since revision 5, and R3 reports figures that need the rule | Corrected `Z5`: needed before R3. The decision's status is unchanged |
| R9-07 | P1 | VAL §8.4; ARCH §7 | Two different lists of trial-ledger fields | Corrected `Z6` |
| R9-08 | P2 | CHECK 5.4 | R4 did not list the margin scenario (4.6) or the short-sale rule (4.7) among what it waits on | Corrected `Z5` |
| R9-09 | P2 | CHECK Stage 2, 5.2 | No item for the exchange calendar, the dividend record or the market-wide halt record | Corrected `Z5`: items 2.9 and 2.10 |
| R9-10 | P1; P3 | ARCH §6 | `fill_class` had no value for a fill at an order's own level or at a bar's close; `stop_exit_ref` had none for `SX-adv` or a priced closing-order row. Two flags and five `gap_context` values were declared and never used by name | Corrected `Z6`. The flags are now used and explained |
| R9-11 | P1 | SPEC §4.5; VAL B-49, B-50 | `hold` had fixture outputs while described as not registered | Corrected `Z5`: implemented for its fixtures, used in no market-data run unless registered |
| R9-12 | P2 | DEC | The needed-before table and the rows of H-02 and H-03 disagreed. Seven decisions had no row saying what they block | Corrected `Z5` |
| R9-13 | P3 | CHECK 3.4, 3.5, 5.6 | "Blocked by" cells did not match VAL §1 | Corrected `Z5` |
| R9-14 | P3 | REPORT §1, issues 4 and 5 | Stale cells: decisions listed, the file-table row for DEC | Corrected `Z7` |
| R9-15 | P3 | CL rows L2, N4, O3, Q2, Q3, U3, Y1 | "Where" cells do not list every section that carries the tag | Y1 corrected, because Z1 qualifies it. The others are left: they are the record of earlier revisions and the mismatch is in one column |
| R9-16 | P3 | Headers; DEC | ARCH's revision 6 note said only §6 changed. H-06 had no status label. Nine provisional assumptions lacked "Not approved" | Corrected `Z7`. No status changed |
| R9-17 | P3 | SPEC §4.4; DEC H-07 | The fill-in table's title did not match its contents; H-07 cited no fill-in IDs | Corrected `Z7`, `Z5` |
| R9-18 | P3 | README; CHECK 0.1 | Tree and file count out of date | Corrected `Z7` |
| R9-19 | P1 | SPEC §2.3 | `P_fill` undefined. The risk-at-stop field left out `s_in`, `I`, commission and fees | Corrected `Z2` |
| R9-20 | P1; USER DECISION | SPEC §1.1, §2.6 | Strategy A paper files: no rule for a bar missing during the exit scan or at the last regular bar | Provisional rule F-AX6 written `Z2`. Decision H-18 |
| R9-21 | P1 | SPEC §1.3; VAL A-8 | Both notebooks rebuild the stop and target from a ratio in double precision. A high exactly at the decimal target can miss the 2026 notebook's touch test, and A-8 said it fills | Corrected `Z2` |
| R9-22 | SOURCE LIMITATION | SPEC §1.1 | Paper p.8 says losses were capped at −1R and gains at 10R. F-A5 and F-A7 fill beyond the level at the bar's open, on the basis of both notebooks | Recorded `Z2`. Rule kept. Listed in section 7 as settled unless you object |
| R9-23 | P1 | SPEC §2.3; VAL A-17 | The short-sale restriction flag had no condition on when it is known, which allowed look-ahead, and no stated record | Corrected `Z2` |
| R9-24 | P1 | SPEC §2.5; VAL A-11, A-42 | A halt known at the decision had a result only where the fill-reference bar is missing; two fixtures said `E1` is "unaffected" | Corrected `Z2`; new fixture A-53 |
| R9-25 | P1 | SPEC §0.3, §2.3 | A zero share count with known equity had no stated result; equity of zero or less had no rule; the `-exec` stop test and the first bar of the target scan were unwritten | Corrected `Z2`; new fixture A-52 |
| R9-26 | P3 | VAL A-3 | For notebook files, "at the stop" gives zero shares, not a mirrored stop | Corrected `Z2` |
| R9-27 | P3 | SPEC §0.3 | "How each notebook carries equity … was not read again" | Replaced by what the notebooks do `Z2` |
| R9-28 | P3 | SPEC §1.1 | Three fill-ins inside the formula block were unlabelled; 1,795 is the paper's trade count | Labelled `Z2` |
| R9-29 | P3 | SPEC §1.5 | The `R_budget` unit is an inference; "coincide only when" needed a qualifier | Corrected `Z7` |
| R9-30 | P3 | SPEC §1.4 | The paper's text and Table 2 differ (675% and 676%; 1.12 and 1.13; 31% and 33%); secondary targets unrecorded | Recorded `Z7` |
| R9-31 | P3 | SPEC §0; REPORT issue 4 | The paper's data source was called unknown. It names Interactive Brokers; only the bar size is missing | Corrected `Z7` |
| R9-32 | P3 | SPEC §1.3 | 2026 notebook text says "no profit target", code sets 10; the 2025 notebook's self-description; the notebooks' Sharpe formula | Recorded `Z2` |
| R9-33 | P3; NOT VERIFIED | SPEC §2.4 | The two-cent direction-flip claim was relayed from an earlier pass. The page was not read again | Labelled `Z7` |
| R9-34 | P3 | SPEC §2.2, §3; VAL A-10 | "More than 60 seconds"; the $16.67 floor belongs to the 30% rate only; A-10 had no 2026 output | Corrected `Z7` |
| R9-35 | P1 | SPEC §0.2, §4.2, §4.3, §4.10 | `B1-code` was one ID for two listings that differ in the skip test, in how `sigma_open` is formed and in rounding | Corrected `Z3`: two files. Listed in section 7 as settled unless you object |
| R9-36 | P1; USER DECISION | SPEC §2.6, §4.4 | Strategy B paper files: no rule for a bar missing inside the session | Provisional rule F-BX4 written `Z3`. Decision H-18 |
| R9-37 | P1 | SPEC §4.1, §4.4; VAL B-7 | A price exactly on a band with a position held: the listings close, `B1-paper` holds; not recorded | Corrected `Z3` |
| R9-38 | P3 | VAL B-6 | "One-step reversal" read as one order, against F-B6 | Corrected `Z3` |
| R9-39 | P1 | SPEC §4.8, §4.10; VAL B-30 | A missing dividend amount: §4.8 said the close is undefined for code files; both listings use zero and trade | Corrected `Z3` |
| R9-40 | P2 | SPEC §4.7 | The Python page's printed results were not recorded | Recorded `Z3` |
| R9-41 | P3; part NOT VERIFIED | SPEC §4.10 | The listings' position, lag, order-count and commission lines; the rounding of an exact half; the MATLAB fragment's unlagged result line | Recorded `Z3`. The rounding point is labelled NOT VERIFIED |
| R9-42 | P3 | SPEC §4.6, §4.7 | "Strict 14-session window"; the slippage sentence; "identifies what the authors ran" | Corrected `Z7` |
| R9-43 | SOURCE LIMITATION | SPEC §4, §6 item 23 | Neither listing is shown to be the code behind the paper's tables | Recorded `Z3` |
| R9-44 | P3 | SPEC §4.2 to §4.4 | Cell-and-line citations ("Python cell 9 L70") come from the High pass's reading of the notebook | Left. Revision 9 quotes the lines themselves where it adds text, and did not re-derive the older line numbers |
| R9-45 | P2; USER DECISION | VAL §8.2, §10; DEC H-08 | The prospective test and the family of comparisons are not defined. For the cell of record, VAL §10 fixes the window and the entry level; the margin scenario, the `window_rule` setting and the account size are not named | Recorded `Z4`. Part of the H-08 numbers, section 7 |
| R9-46 | P2 | VAL §8.1 | No estimator defined for any reported metric | Corrected `Z4` |
| R9-47 | P2; NOT VERIFIED | VAL §8.5; DEC H-13 | A market-wide halt after the decision can make the `E1` cell incomplete whatever the data | Recorded `Z4` |
| R9-48 | P2 | SPEC §3, §4.6; ARCH §6 | `cap_d` limits the planned notional only | Corrected `Z4` |
| R9-49 | P2 | VAL §5 | The grid is not enumerable as written | Recorded `Z4`: a list before R4 |
| R9-50 | P2 | VAL §3 | Causality assertions did not cover inputs that are not prices | Corrected `Z4` |
| R9-51 | P3 | VAL §8.5 | "Never replaced by zero" against the H-12 default | Corrected `Z7` |
| R9-52 | P2 | VAL §9 | Which window R3 to R7 read; protecting the W3 slice | Corrected `Z4` |
| R9-53 | P3 | VAL §8.4; ARCH §7 | Whether a synthetic run is a trial | Corrected `Z4` |
| R9-54 | P3 | VAL §8.3 | "The paper's published volatility (about 1.83 `R_budget` a day)" is derived, not published | Corrected `Z7` |
| R9-55 | P3 | VAL §8.1, References | No reference is given for the Newey–West errors, the adjusted Sharpe standard error or the choice of block length | Left. A reference has to be read before it is cited, and none was read in this pass |
| R9-56 | SOURCE LIMITATION | SPEC §4.3, §4.9 | Daily returns from unadjusted closes include the ex-dividend drop. What the paper's own series did is not stated | Left, and listed in section 6 |
| R9-57 | P1 | VAL §1, B-55, §8.5 | F-B12 also underlies one clause of fixture B-55 and two sentences of §8.5. The second sits under "pending H-13", so a yes to H-13 could read as approving it | Corrected `Z1` |
| R9-58 | P1 | SPEC §2.5; VAL A-53 | Whether a halt is known at the decision depends on the declared delays, so a declaration can change whether an order is sent. No file said so, and SPEC §2.1 could be read as saying the opposite | Corrected `Z2`. The new fixture A-53 states both cases |
| R9-59 | P1 | SPEC §2.5 | Under alternative (a) of H-12 the order of record carries the `SG-nextbar` lifetime, against the sentence that the specification of record always carries `F-AX3` | Corrected `Z5` |
| R9-60 | P3 | SPEC §4.4; REPORT issues 4 and 5 | "Strict 14" predates the setting `W-strict` and now reads like it. Issue 4's approval cell said "No", although H-15 and H-18 govern a paper file's missing bars | Corrected `Z7` |

---

## 5. Corrections made in revision 9 and files changed

### 5.1 By tag

| Tag | What it covers | Main places |
|---|---|---|
| `Z1` | The separate F-B12 confirmation under H-17, and the complete list of what waits on H-17 and on F-B12 | SPEC §0.3, §4.4, §4.10 rule 7, §6 item 18; VAL §1, B-55, assertion 21, §8.5; DEC H-17; CHECK 1.7 to 1.9, Stage 3; REPORT §1 |
| `Z2` | Strategy A: rules that were implied and are now written; the paper-file gap rule; what the notebooks do | SPEC §0.3, §1.1, §1.3, §2.3, §2.5, §2.6; VAL A-3, A-8, A-11, A-17, A-42, A-44, A-51 to A-53; ARCH §6; DEC H-18 |
| `Z3` | Strategy B: `B1-code` as two files; the missing dividend amount; equality with a position held; the listings' mechanics; the paper-file gap rule; the source limitation | SPEC §0.2, §4, §4.1 to §4.4, §4.7, §4.8, §4.10; VAL B-6, B-7, B-10, B-30, B-64; DEC H-18 |
| `Z4` | Statistics and evaluation conventions | SPEC §3, §4.6, §6 items 8, 24, 25; VAL §3, §5, §8.1, §8.2, §8.4, §8.5, §9, §10; ARCH §6, §7; DEC H-08, H-13; CHECK 5.5 |
| `Z5` | Gates, decisions and when each is needed | SPEC §2.5, §4.5, §6; VAL §1; DEC; CHECK |
| `Z6` | Manifest, event ledger and trial ledger | SPEC §2.5, §4.5; VAL §8.4; ARCH §5.2, §5.3, §6, §7 |
| `Z7` | Traceability and wording | All files |

### 5.2 What is new by name

| Kind | New in revision 9 |
|---|---|
| Decision | H-18. The package now has eighteen decisions. The F-B12 confirmation stays under H-17 and is separate from its two questions |
| Fill-ins | F-AX6 and F-BX4, the provisional paper-file gap rule, pending H-18 |
| Spec IDs | `B1-code-py` and `B1-code-matlab` replace the single `B1-code`, which remains the name for the pair. Nineteen spec IDs |
| Parameters | `notrade_record` (names the three results H-12 chooses between, which fixture A-31 already stated); `paper_gap_rule` (one defined setting, `as_exec`) |
| Flag | `no_order_zero_size` |
| Ledger fields | `notional_at_fill`, `observation_status`; two values added to `fill_class` and three to `stop_exit_ref` |
| Fixtures | A-51, A-52, A-53 and B-64. The set is now 118: A-1 to A-53 and A-Q1, B-1 to B-64. These are fixture specifications. No fixture file was written and none was run |
| Open items | SPEC §6 items 22 to 25 |
| Checklist items | 1.8, 1.9, 2.9, 2.10 |

No new strategy hypothesis and no new sensitivity was registered. `paper_gap_rule` has one defined setting. `notrade_record` names three settings that already existed.

### 5.3 Files changed

| File | Passages changed | Lines changed | New tags | What changed |
|---|---|---|---|---|
| `FINAL_STRATEGY_SPEC_REGISTER.md` | 50 | 143 | `Z1`, `Z2`, `Z3`, `Z4`, `Z5`, `Z6`, `Z7` | Rules written down for Strategy A and Strategy B; `B1-code` as two files; the paper-file gap rule; the listings' mechanics; four new open items |
| `FINAL_VALIDATION_PROTOCOL.md` | 37 | 75 | `Z1`, `Z2`, `Z3`, `Z4`, `Z5`, `Z6`, `Z7` | Gate text on H-17 and F-B12; H-11 to H-14 described as they are; four new fixtures and twelve amended rows; estimator definitions; windows; grid |
| `FINAL_ARCHITECTURE_AND_THREAT_MODEL.md` | 10 | 22 | `Z2`, `Z4`, `Z6`, `Z7` | Manifest fields and refusals; ledger enumerations and two new fields; the one list of trial-ledger fields |
| `FINAL_USER_DECISIONS.md` | 38 | 86 | `Z1`, `Z2`, `Z3`, `Z4`, `Z5`, `Z7` | H-18; the separate F-B12 confirmation; a blocks row for every decision from H-04; the needed-before table; the settled list |
| `FINAL_PREIMPLEMENTATION_CHECKLIST.md` | 16 | 36 | `Z1`, `Z4`, `Z5`, `Z7` | Items 1.8, 1.9, 2.9, 2.10; blocked-by cells aligned with the gate table; revision notes |
| `FINAL_RECONCILIATION_REPORT.md` | 7 | 15 | `Z1`, `Z2`, `Z5`, `Z7` | A revision 9 paragraph under the verdict; the addendum row; three stale cells |
| `FINAL_CHANGELOG.md` | 3 | 21 | `Z1`, `Z2`, `Z3`, `Z4`, `Z5`, `Z6`, `Z7` | The revision 9 bullet, section Z, and one "Where" cell |
| `FINAL_SUPPORTING_FILES_COMBINED.md` | rebuilt | — | — | Recompiled from the seven supporting files as they now stand |
| `README.md` (project root) | 6 | — | — | Revision 9 in the tree, the send list and the reading order; the revision 8 snapshot; "eighteen decisions" |
| `FINAL_CORRECTION_ADDENDUM_R9.md` | new | — | — | This file |
| `revision_8_2026-12-27/` | new folder | — | — | The package as it stood at revision 8, copied before any edit |

`FINAL_DATA_AND_LICENCE_DECISION.md` was not changed. The eight earlier addenda were not changed. The exact before-and-after passages are in Appendix A.

---

## 6. Remaining source limitations

None of these can be settled from the documents held. Each is recorded where it applies, and none is filled with a guess.

| # | Limitation | Where it matters | When it can be reduced |
|---|---|---|---|
| 1 | How the ORB paper's own backtest priced a bar that opens beyond the stop or the target. Its text says losses were capped at −1R; both notebooks fill at the bar's open | `A1-paper`, `A2-paper` (F-A5, F-A7) | Only by the authors. The R3 reconciliation counts the affected exits |
| 2 | The bar size of the ORB paper's Interactive Brokers data; the data itself is not available | Every Strategy A replication figure | Not recoverable. Cross-vendor reconciliation at R3 |
| 3 | The ORB paper's text and its Table 2 differ on total return, Sharpe ratio and yearly return | Replication targets | Not resolvable; both recorded |
| 4 | Neither paper states its Sharpe or return estimator, or how it counts a reversal | Every comparison with a published figure | Both conventions are reported |
| 5 | Whether either public SPY listing is the code behind the paper's tables. The paper mentions a slippage assumption and a commission tier that neither listing has | `B1-code`, `B2-code` files; Tables 1 to 4 | Only by the authors |
| 6 | The first session the SPY paper trades, its bar-stamp convention, and the exchange's record of early closes for each year | Warm-up dates; the full-sample replication | Calendar source at R2 |
| 7 | The software releases the authors used for the listings; how each loader treats a value that is not a number; how the two languages round an exact half (not re-read from documentation in this pass) | Code files, in edge cases only | Confirmed at R3 |
| 8 | The times of the market-wide halts of March 2020 | Whether the `E1` cell of W1 can be complete | Official halt record at R2 |
| 9 | The authors' claim of a direction flip from a two-cent difference between vendors. The page was not read again | `A2-exec` commentary only | Read the page again |
| 10 | The official exchange calendar, the halt-record source and the SPY dividend record have not been identified or read | Gate R2 | CHECK items 2.8 to 2.10 |
| 11 | Each vendor's conventions for bar stamps, no-trade minutes and corrected prints | Gap classes; bar-convention proof | Written vendor answers (H-01) |
| 12 | Whether the $5-a-share maintenance floor is scaled for a leveraged fund; any broker's actual schedule | `M-maint-ref`, `M-broker-written` | H-05 and a broker's written schedule |
| 13 | What the papers' own daily-return series do on an ex-dividend date | `B2` volatility, slightly | Not stated; not resolvable |
| 14 | The cell-and-line citations to the Python notebook date from the High pass and were not re-derived | Traceability only | A future pass |

---

## 7. Consolidated decision sheet

One sheet, all decisions. **Nothing here is approved, and a recommended default is my recommendation, not your decision.** Questions are worded as in `FINAL_USER_DECISIONS.md`, shortened where the full text is long.

Columns: **P** = blocks the parameterised synthetic prototype under the proposal of section 8; **F** = must be recorded before specification freeze; **R** = must be recorded before real-data research. Under the gates in force today, group 1 also blocks all synthetic work, through S0. The F-B12 row is the exception: it is not a condition of S0.

### 7.0 Two approvals that are not H-numbered

| ID | Question | Recommended | Alternative and its consequence | P | F | R | Configurable |
|---|---|---|---|---|---|---|---|
| G-1 | **Do you give the go-ahead to write synthetic-only project code: specification files, fixture files, the engine and the independent implementation?** | Yes, when you are ready. It has never been given, and I have written no project code | Not yet: the project stays in documents. Nothing is lost except time | Yes | Yes | Yes | No |
| G-2 | **Do you accept the division of gate S0 proposed in section 8, so that the prototype can start before the decisions of group 1 are answered?** | Yes | Keep S0 as it is and answer group 1 first. That is equally sound, and it removes the need for provisional labels. It costs nothing if you are ready to answer group 1 now | Yes, unless group 1 is answered | No | No | No |

### 7.1 Group 1: the present S0 set, and the F-B12 confirmation beside it

| ID | Question | Recommended default | Alternatives and the main consequence of each | P | F | R | Configurable in the prototype |
|---|---|---|---|---|---|---|---|
| H-06 | Evaluate both readings of the Strategy B signal as two registered candidates? | Both. Neither is chosen by result | One only: saves a trial and means choosing without evidence | No | Yes | Yes | Yes. Both readings are already separate files |
| H-07 (a) | Accept `W-substitute`, limited to verified market facts, as the default band window, with `W-strict` beside it; no recorded return when an unrecovered data gap sits in a window a decision depends on; and a code file's literal figure not counting toward a complete evaluation in that case? | Yes | (1) `W-strict` as the default: after every early close there is no band at five decisions for 14 sessions, and the trade list moves away from the code. (2) Pass over data gaps in every file: a figure for every session, the gap hidden, against the defaults of H-13 and H-15. (3) A carried price for a halt or no-trade minute in the window: matches neither the code nor a literal reading | No | Yes | Yes | Yes for `window_rule`: both settings have fixture outputs. Alternatives (2) and (3) have none and are not built unless you approve them for testing |
| H-07 (b) | Should every return in the `B2` volatility window cover exactly one session, or do you want returns that span a missing session, unadjusted or scaled? | `V-consecutive` | `V-span`: keeps the file trading and puts a two-session return among one-session returns. `V-scaled`: needs an assumption the paper does not make. Either as a registered sensitivity: one more trial each | No | Yes | Yes | Partly. `V-consecutive` has fixture outputs. `V-span` has a read table only and `V-scaled` nothing, so neither is built unless you approve it for testing. If you choose one later: one window function and fixtures B-38 and B-46 to B-48 are redone |
| H-07 (c) | Under `W-strict`, when a position is open at a decision whose band cannot be formed: close it, hold it without a stop check, or run both? | `exit` | `hold`: keeps exposure through decisions at which the paper's stop would have been checked. Both: one more trial for each B file. Close only when beyond VWAP: defined for `B1-paper` only | No | Yes | Yes | Yes. `exit` and `hold` both have fixture outputs (B-49, B-50) |
| H-08, structure | Do you agree to set the hurdle and cost range after the cost feasibility review: one hurdle per candidate, in one unit, recorded before any confirmatory run? And what is the longest prospective horizon you would commit to? | Structure now, numbers later | Fix numbers now: simpler, and risks anchoring on a cost that later proves wrong | No. It changes no fixture | Yes | Yes | Yes. Cost and margin scenarios are parameters, and no number is needed for synthetic work |
| H-17 (a) | After a session with no recorded return, should account equity be treated as unknown for the rest of that run, with no later share count, dollar result or return formed from a carried or reset figure? | Yes (SPEC §0.3) | (1) Carry the last known equity: sizes later sessions as if the unpriced one returned zero. (2) Restart from the starting capital: a different simulation with an arbitrary restart date, and what the public code does after a skipped day. (3) Stop the file at the first unpriced session: simpler, and discards signals and per-share results that are known | No | Yes | Yes | The default is built as the provisional rule. Alternatives (1) to (3) have no fixture outputs and are not built unless you approve them for testing. If you choose one later: the equity state rule and fixtures A-44 to A-50, B-52 to B-57, one clause of B-33 and the second output of B-63 are redone. This is the largest rework on the sheet |
| H-17 (b) | Do you want a fixed-reference-equity companion analysis registered beside each file, under its own name and never as the original strategy's result? | Yes, as a pre-declared sensitivity | No companion: nothing after the first unrecovered gap can then be described in return terms | No | Yes | Yes | Yes. `equity_rule = fre` has fixture outputs (A-47, B-56) and stays labelled unregistered until you answer |
| F-B12, under H-17 and separate from (a) and (b) | Outside the reconciliation table, should a code file's session count as unpriced when its inputs are unresolved, when the listing skips it after its first processed day, or when it is absent from the file other than by a verified market fact, with every later session of that code file a zero or unpriced under rules 3 and 4 of SPEC §0.3? | Yes | Withhold it: the code files then produce the reconciliation table and nothing else, and the outputs that rest on it (VAL §1) are never written or checked. Count the literal figures as priced: gives code files headline figures built on passed-over gaps, against H-07 (a) and H-13 | No | Yes, for any code-file output outside the reconciliation table | Yes, likewise | Yes. The reconciliation table never depends on it. The other output is switched off until you confirm |

**A yes to H-17 (a) or (b) is not a yes to F-B12. Nor is a yes to H-13.** It has its own row in DEC and its own item in CHECK.

### 7.2 Group 2: rules of the paper files, needed before the first real-data run (R3)

| ID | Question | Recommended default | Alternatives and the main consequence of each | P | F | R | Configurable in the prototype |
|---|---|---|---|---|---|---|---|
| H-13 | Do you accept that any unpriced session makes the evaluation incomplete, with no headline metric? | Yes (VAL §8.5) | Leave unpriced sessions out and show the count: hides a possible bias behind a number. An ex-ante bound on a missing return: not available; it needs H-05 and sources not yet read | No | Yes | Yes | Default only. The alternatives have no fixture output |
| H-15 | Should a day whose opening bar is missing by data gap be unpriced, with zero kept only for a verified halt or no-trade minute? | `by_cause` | `unpriced_any`: simpler, and discards days on which the evidence shows the market did not trade | No | Yes | Yes | Yes. Both settings have fixture outputs |
| H-16 | Do you accept the SPEC §4.8 rule for a missing or invalid previous-session close, including carrying the close from the same session under verified evidence? | `carry_verified` | `strict`: never carry; with `V-consecutive` a `B2` file then does not trade for the next 15 sessions. The official daily close: a different number that needs its own licensed source | No | Yes | Yes | Yes. `carry_verified` and `strict` both have fixture outputs |
| **H-18, new** | Should a paper file treat a bar missing after its entry by cause, as the `-exec` files do: the position or the decision price carried through a verified halt or no-trade minute, and no recorded return across a data gap? | `paper_gap_rule = as_exec`. It is the text of the SPEC §2.6 tables as they stand today, and it does not wait for H-14, which is needed later | Read the rows present, as the notebooks and listings do: a figure for every session, on the inference that nothing was reached in the missing minute. Any missing bar leaves the session unpriced: simpler, and discards sessions on which nothing traded | No | Yes | Yes | One defined setting. The alternatives have no fixture output and are not built unless you approve them for testing |

### 7.3 Group 3: rules of the `-exec` files and the grid, needed before R4

| ID | Question | Recommended default | Alternatives and the main consequence of each | P | F | R | Configurable in the prototype |
|---|---|---|---|---|---|---|---|
| H-11 | Should a modelled opening order lapse at the end of the fill-reference minute, with longer lifetimes shown only as sensitivities? | F-AX3 as written | Working to the end of the session: the later fills become the result of record, priced long after the signal. Working for a stated number of minutes: needs a number nobody has a basis for | No | Yes, before the `-exec` files are frozen | Yes | Yes. `lifetime_rule` has fixture outputs under `F-AX3`, `SG-reopen` and `SG-nextbar` |
| H-12 | For a verified no-trade minute, should the result of record be "no fill, zero return", the next-bar fill, or "no return recorded"? | `zero_no_fill`, with the `SG-nextbar` figure beside it | `nextbar_fill`: prices an order after its lifetime. `unpriced`: the strictest reading; the session then falls under H-13 | No | Yes, likewise | Yes | Yes. `notrade_record` has all three outputs in fixture A-31 |
| H-14 | Do you accept the SPEC §2.6 treatment of a missing bar while a position is open? | Yes | Stricter: no return for any session with a missing bar while a position is open. Looser: carry across a data gap, which infers that no stop or target was reached | No | Yes, likewise | Yes | Default only |
| H-05 | Do you have a broker and account type in mind? If not, do you accept the two reference margin scenarios side by side with no feasibility claim? | `M-1x` and `M-maint-ref` side by side; no broker named | Name a broker and obtain its schedule: the only route to a figure that can be called feasible. `M-1x` only: removes leverage from the question | No | No | Yes, before the R4 grid is fixed and before anything is called achievable | Yes. `cap_d` is a parameter |

### 7.4 Group 4: real data and the run zone

| ID | Question | Recommended default | Alternatives and the main consequence of each | P | F | R | Configurable |
|---|---|---|---|---|---|---|---|
| H-01 | Will you send the prepared written questions to Alpaca and one archive vendor and wait for answers before any download? Do you have access to a research database through a university or employer? | No download until rights are confirmed in writing | Rely on my reading of public terms: faster, and risks breaching a clause read wrongly. A source whose licence already permits the use: no waiting, costs money | No | No | Yes: blocks R0 | No |
| H-02 | If Alpaca's written answer is acceptable, is it the primary source for Strategy A? If not, would you consider a paid source, and up to what amount? | The free route only if its written answer permits the use | An archive purchase or a subscription: each with a cost and its own limits | No | No | Yes: R2 for Strategy A | No |
| H-03 | Is a 2016-onward partial replication of Strategy B acceptable as the starting point? | Yes, labelled partial | Buy the 2007 to 2015 history now: the full sample, resting on one vendor | No | No | Only the full-sample replication | No |
| H-04 | Do you accept bars only for the first pass, knowing no result will be called executable? | Bars only | Licensed quotes: allows the quote-based estimate; costs money | No | No | Only a quote-based estimate | No |
| H-09 | Will the run zone be a second account on this machine or a separate machine? Is your everyday account an administrator account you are willing to change to standard? | A second standard account | A separate machine: stronger, more carrying of files | No | No | Yes: S6 and R1 | No |
| H-10 | Which Claude plan are you on, and is the training setting on or off? Do you accept aggregates only until a vendor says otherwise in writing? | Tier O1 only | O2 or O3 where a vendor permits in writing | No | No | Yes: R0 for any tier above O1 | No |

### 7.5 Group 5: numbers, needed before R7

| ID | Question | Recommended default | Note | P | F | R |
|---|---|---|---|---|---|---|
| H-08, numbers | After the cost review: the hurdle and its unit; the cost scenario it applies to; the margin scenario, `window_rule` setting and account size of the cell of record (its window and entry level are already fixed: W1 and `E1`); what counts as one candidate; the test for the prospective window (statistic, null value, one- or two-sided, level); how the scheduled looks share that level; how many candidates are tested together; the horizon | None. These are your preferences and I recommend no figure | The one thing I ask you to accept now is that the list is this long. Until every item on it is recorded, gate R7 cannot publish a power statement for a defined test | No | No | Yes: before R7 |

### 7.6 Settled unless you object, new in revision 9

These follow from the sources or from rules already in the package. I have written them into the files. Each is listed in DEC under "Not decisions". Tell me if you disagree with any of them.

1. A share count of zero or less sends no order: zero return, flagged. That includes an equity of zero or less. No margin call or added capital is modelled.
2. A short-sale restriction counts for a session only if it could be known at the decision.
3. Paper files keep a fill at the bar's open when a bar opens beyond the stop or the target, on the basis of both notebooks. The paper's capped-loss sentence is recorded beside them as unresolved.
4. `B1-code` is two files, one for each public listing.
5. A code file treats a missing dividend amount as zero, as both listings do, and the session's inputs are then unresolved. How that session counts outside the reconciliation table is not settled by this: it is part of H-07 (a).
6. The reported Sharpe ratio is the mean daily net return over its sample standard deviation, times √252, with a zero risk-free rate; a source's own figure is shown beside it.
7. A run on synthetic fixtures is not a trial.
8. H-13 is needed before R3, not R4.

---

## 8. Revised gate recommendation

**Status: a proposal for your review. It is not in force. The gate table of VAL §1 is unchanged, and no gate has been passed.**

### 8.1 Are the gates in force stricter than they need to be?

For freeze, no. For a prototype, yes. Gate S0 holds S1 to S5 behind four answers. I looked at what each answer would change in code that does not yet exist.

| Decision | What the answer changes | Does a prototype need the answer first? |
|---|---|---|
| H-06 | Which of two files are run. Both are already written out as `.text` and `.code` | No. Both are built either way |
| H-07 (a) | Which setting of `window_rule` is the default. Both settings have fixture outputs | No. Both are built; the default is a label |
| H-07 (b) | Whether `V-consecutive` stays the only registered setting | No, if only `V-consecutive` is built. A different answer later redoes one function and four fixtures |
| H-07 (c) | `exit` or `hold` under `W-strict`. Both have fixture outputs | No |
| H-08, structure | The labels of cost scenarios. VAL §1 itself says it changes no fixture | No |
| H-17 (a) | What `A` is after an unpriced session, in every file | No, if SPEC §0.3 is built as the provisional rule. A different answer later is the largest rework: the equity state rule and about thirteen fixtures |
| H-17 (b) | Whether the `fre` companion is registered. It has fixture outputs | No |
| F-B12 | How code-file sessions count outside the reconciliation table | No. That output is switched off until confirmed |

The reason S0 was drawn this strictly is sound: an engine should not be reported as matching a specification whose meaning is still open. The proposal keeps that. It separates writing and testing parameterised code, which needs no answer, from reporting a frozen specification as matched, which needs all of them.

### 8.2 Three states, and what each needs

| State | What it is | What must be recorded first |
|---|---|---|
| **A. Parameterised synthetic prototype** | Specification drafts, fixture files, a primary engine and an independent implementation, run on synthetic bars only. Every open decision is a named setting with a status label | G-1 and G-2 of section 7, and the configuration register of 8.4. No H-numbered decision |
| **B. Frozen research specification** | One hashed file per spec ID with every setting fixed to a recorded answer; both implementations re-run and matching on that frozen configuration | H-06; H-07 (a), (b), (c); the structure of H-08; H-13; H-15; H-16; H-17 (a), (b); the F-B12 confirmation; H-18. Also H-11, H-12 and H-14 before the `-exec` files are frozen, which the gates in force allow to wait until just before R4 |
| **C. Real-data research** | Any run on licensed market data | Everything in B, and: H-01 and H-10 with the vendors' written answers (R0); H-09 and the run zone (R1); H-02, with H-03 and H-04 as far as they apply; the calendar, the halt records, the dividend record and each vendor's bar-convention proof (R2); H-05 before the R4 grid; the H-08 numbers before R7 |

### 8.3 Proposed structure

| Gate | Today | Proposed |
|---|---|---|
| S0 | "Specification decisions recorded": answers to H-06, H-07, H-17 and the H-08 structure | **S0, "Prototype configuration recorded"**: your go-ahead to write code, and the configuration register of 8.4 written down and reviewed by you |
| S1 to S5 | Spec drafts, fixtures, engine, independent implementation, causality tests | Unchanged in content. Every artefact is labelled *prototype, provisional configuration*. A pass at S3, S4 or S5 is a pass on that configuration and is not reported as a match to a frozen specification |
| S6 | Run-zone prototype, needs H-09 | Unchanged |
| **F0, new** | — | **"Decisions recorded"**: the answers listed under state B, in a dated decisions file. This is what S0 is today, with H-13, H-15, H-16, H-18 and F-B12 added |
| **F1, new** | — | **"Research specification frozen"**: the spec files re-issued with the recorded answers and hashed; any fixture whose expected output changed is rewritten; S3, S4 and S5 are re-run on the frozen configuration and pass. The paper, notebook and code files are frozen here, before R3. The `-exec` files are frozen the same way in a second step before R4, once H-11, H-12 and H-14 are recorded |
| R0 to R2 | Rights, run zone, data contract | Unchanged |
| R3 | First strategy run on real data | Unchanged, and it now requires F1 |
| R4 to R11 | — | R4 requires the second step of F1, for the `-exec` files. Otherwise unchanged. R10 remains the freeze record that starts the prospective window |

### 8.4 The controls that stay, and the configuration register

Controls:
1. No market data, no vendor, no key, no broker, at any point before R0 to R2. A prototype reads hand-built synthetic bars only.
2. Every output of the prototype carries the words *prototype, provisional configuration* and the full list of settings it ran with. None is a research result, none is cited, and none enters the trial ledger.
3. A setting is in one of four states, and the label travels with every output: **provisional default** (my recommendation, awaiting your answer); **defined alternative** (has a fixture output; built so the fixture can be checked; unregistered); **not built** (no fixture output; built only if you approve it for testing); **settled** (a source fact or an accepted rule).
4. No hypothesis and no sensitivity is registered by being built. Registration happens only at F0, by your recorded answer.
5. The independent implementer still sees specification text only, and still does not see the primary engine or its outputs.
6. A later gate never repairs an earlier one. F1 re-runs S3 to S5; it does not inherit their passes.

Configuration register for the prototype:

| Setting | Decision | Provisional default | Defined alternative, built and labelled unregistered | Not built without your approval for testing |
|---|---|---|---|---|
| Strategy B signal reading | H-06 | Both files | — | — |
| `window_rule` | H-07 (a) | `W-substitute` | `W-strict` | Passing over data gaps; a carried price in the window |
| `vol_window_rule` | H-07 (b) | `V-consecutive` | — | `V-span`, `V-scaled` |
| `strict_undefined_action` | H-07 (c) | `exit` | `hold` | Close only when beyond VWAP |
| `equity_rule` | H-17 | `compound`, with SPEC §0.3 | `fre` | Carry; restart; stop at the first unpriced session |
| Code-file output outside the reconciliation table | F-B12 | Off: a code file produces its reconciliation table only | — | SPEC §4.10 rule 7 outside the reconciliation table, until you confirm F-B12 or approve it for testing |
| `opening_gap_record` | H-15 | `by_cause` | `unpriced_any` | — |
| `pc_rule` | H-16 | `carry_verified` | `strict` | The official daily close |
| `paper_gap_rule` | H-18 | `as_exec` | — | Rows present; any missing bar unpriced |
| `lifetime_rule` | H-11 | `F-AX3` | `SG-reopen`, `SG-nextbar` | A lifetime in minutes |
| `notrade_record` | H-12 | `zero_no_fill` | `nextbar_fill`, `unpriced` | — |
| Missing bar in an open position | H-14 | SPEC §2.6 | — | Stricter; looser |
| Completeness rule | H-13 | VAL §8.5 | — | Leave out; an ex-ante bound |
| `cap_d`, margin scenario | H-05 | `M-1x` and `M-maint-ref` | `M-paper` for paper files | `M-broker-written` (needs a broker's schedule) |
| Cost model and scenario | H-08 | `CM-bar`; Gross, Paper cost, `S1`, `S2` as labels | The grid levels | `CM-quote`, `EQ` (need quote data) |

### 8.5 What rework to expect if your answers differ from the defaults

| If you answer differently on | Rework |
|---|---|
| H-06, H-07 (a), H-07 (c), H-17 (b), H-15, H-16, H-11, H-12 | None in the engines if the answer is the default or a defined alternative. A label changes, and the frozen files name a different default. An alternative that is only described needs its rule and its fixtures written first |
| H-08 structure, H-05 | None |
| H-07 (b) | One window function in each implementation; fixtures B-38 and B-46 to B-48 |
| H-18, H-14, H-13 | One rule in each implementation and the fixtures that state it: A-38 to A-40, A-51, B-22 to B-24, B-64; or the reporting step only, for H-13 |
| F-B12 | The counting of code-file sessions outside the reconciliation table; the second output of B-63 and one clause of B-55 |
| H-17 (a) | The equity state rule in each implementation; fixtures A-44 to A-50, B-52 to B-57, one clause of B-33, the second output of B-63; assertions 19 and 20 |

---

## 9. Implementation-readiness recommendation

**Recommendation: option 1. Begin the parameterised synthetic prototype now, with the open decisions provisional, once you give G-1 and G-2.**

| | Option 1: prototype now | Option 2: freeze first |
|---|---|---|
| What you must do first | G-1 and G-2 | G-1, and every decision under state B |
| What starts | Specification files, fixture files, both implementations, on synthetic bars | The same, after the answers |
| Rework risk | Small, and bounded by the table in 8.5. The one large item is H-17 (a) | None from decisions |
| What it buys | The specifications are tested by being written as files and fixtures. Ambiguities that eight document reviews did not find surface there. This audit found three rule gaps by reading alone, which suggests more will appear when the rules are executed | A single pass, with no provisional labels |
| Main cost | Discipline: every output has to carry its label, and nothing may be read as a result | Time, and the risk that further document revisions are requested before anything is exercised |
| Dependencies | None on data, vendors or a broker | The same |

Why not option 2: the documents have now been through nine revisions, and the findings of this one were mostly of a kind that reading does not reliably catch — a rule missing for one class of file, a parameter described and never named, an edge that two listings handle differently. Writing fixtures forces each of those into the open. And nothing in a synthetic prototype can leak into a research conclusion, because it never sees market data.

A third course is also sound, and cheaper still: answer group 1 of section 7 now and give G-1. Then the gates in force already allow Phase S, no gate needs to change, and fewer labels are needed. If you are ready to answer those eight questions, do that. I recommend not waiting for group 1 only if answering it is what holds you up.

### 9.1 Implementation sequence under option 1

Nothing in this list was done in this task.

| Step | Gate | What is done | By whom | Done when |
|---|---|---|---|---|
| 0 | S0 as proposed | Record G-1, G-2 and any decision answers already given, in a dated decisions file. Write the configuration register of 8.4 as a file | You answer; assistant records | The file exists and you have read it |
| 1 | S1 | Split SPEC into one versioned file per spec ID (nineteen), each with its configuration block, and hash each. Write the configuration schema, the evidence register and the trial-ledger schema (ARCH §7) | Assistant drafts; you review | You have reviewed the files. Not a freeze |
| 2 | S2 | Author the 118 fixtures: synthetic one-minute bars, gap-class tables, halt records, and one expected trade list per spec per fixture per defined setting. An ambiguity found here is fixed in the specification text, never in the fixture | A session that will not write the engine | Every fixture has an expected output, or says why a spec's rule does not apply. The outputs that rest on F-B12 (VAL §1) wait for it and are listed as withheld |
| 3 | S3 | Build the primary engine: calendar and session layer; the canonical bar layer with missing-bar table and gap classes; Strategy A signal; Strategy B bands, VWAP and windows; sizing and the equity state; order and fill models for `E0` and `E1`, and `E2` for Strategy A; `CM-bar`; the event ledger; the literal code-file paths. `CM-quote` and `EQ` are not built | Main session | Exact match on every fixture, for every spec and every defined setting |
| 4 | S4 | Build the independent implementation from the specification text only | An implementer who has seen neither the engine nor its outputs | Exact match on every fixture; trade lists identical to the engine's on a larger synthetic set |
| 5 | S3, S4 | Triage every mismatch to one cause: specification ambiguity, fixture error, or implementation error. A specification ambiguity goes back to step 1 and is re-issued; it is never settled by making the two implementations agree | Main session; you see the list | No open mismatch |
| 6 | S5 | Causality and perturbation tests: assertions 1 to 21 on the event ledger; future perturbation at 200 or more cut times; truncation; fill-bar and intervening-bar perturbation; gap-class and equity-state tests; the same for inputs that are not prices | Main session | All assertions hold. The other-output clause of assertion 21 waits for F-B12 |
| 7 | — | Read-only audit of specifications, fixtures and both implementations | A separate auditor session with no write access | A findings memo with no open blocking finding |
| 8 | S6 | In parallel, once H-09 is answered: create the run zone, pass the eight reachability checks, and build the runner with manifest validation and refusals, exercised on synthetic data | You, with instructions; main session writes the runner | Refusals demonstrated |
| 9 | F0, F1 | Record your answers to every decision under state B. Re-issue and hash the spec files. Rewrite any fixture whose output changed. Re-run steps 3 to 7 on the frozen configuration. The `-exec` files are frozen in a second step before R4 | You answer; then as steps 1 to 7 | Both implementations match the frozen fixtures; the audit is repeated |
| 10 | R0 to R2 | Only then, and only with: vendors' written answers on rights (H-01, H-10); the run zone verified (H-09); a named source (H-02, H-03, H-04 as they apply); the exchange calendar, halt records, dividend record and bar-convention proof; a recovery attempt for every data gap | You and the vendors; ingestion inside the run zone only | Gate R2 passes. The first strategy run on real data is R3 |

Conditions for moving to licensed real data, in one line: F1 passed, R0 and R1 passed, and the data contract of R2 complete. Until then no real bar is read by any code.

---

## 10. What was and was not executed

Executed in this task:
- A read-only `git fetch` of the published repository, and a file comparison.
- Reading of the active files, the archives and the source documents.
- Five read-only helpers: four audits, and one cold read of the finished revision. To read the sources the audits fetched the four public pages and two public notebooks already listed in the source register (REPORT §6, sources 3 to 6) and saved copies in the session's scratch directory. They ran text-extraction scripts on those copies and on the two paper PDFs held locally.
- Short arithmetic scripts that check figures in the documents: the power numbers, the variance identity, one floating-point expression, and a count of rows on made-up presence patterns. They use no market data and implement no trading rule.
- Text-processing scripts: the editor that applied the corrections from the revision 8 snapshot, the script that cut Appendix A from the files, the rebuild of the combined file, and the consistency check of section 11.

Not executed:
- No project code was written. No engine, no fixture file, no independent implementation.
- No fixture, test or backtest was run. No notebook and no listing was run. Every statement here about what code does comes from reading it.
- No market data was downloaded, read or used. No vendor or broker was contacted. Nothing was purchased. No account was opened and no terms were accepted.
- No broker connection, no paper order, no live order.
- No decision was approved and no decision's status was changed. No gate was passed. The gate table is unchanged.
- No archive folder was modified.
- Revision 9 has not been published. The public repository is still at revision 8.

---

## 11. Cross-document consistency check

A script, `r9_check.py`, read the live files after the edits. A scripted check shows that the files agree with each other on the points tested. It is not proof that a rule is right.

| # | Check | Result | Detail |
|---|---|---|---|
| 1 | The published repository is at revision 8 and has no local change. Every archive folder (26 December, revisions 1 to 7), the eight earlier addenda and folders 02 to 05 match the published copy byte for byte, apart from the one line that the published copy redacts by design. The revision 8 snapshot matches the published live files byte for byte | Pass | commit df18174; 140 files compared, none differ (1 file differs only by the published redaction line); snapshot holds 17 files |
| 2 | Seven files changed and each carries the revision 9 note; the data file did not change. The only new tags are Z1 to Z7. The changelog gained section Z and one cell of row Y1 and nothing else. The combined file is its header plus the seven supporting files, byte for byte | Pass | 8 statements agree |
| 3 | There are eighteen decisions, H-01 to H-18, and every one is still marked USER DECISION or NOT APPROVED. The question and the recommended default of each of H-01 to H-17 are word for word as in revision 8. Every provisional assumption says Not approved. No file says a decision is approved or a gate passed | Pass | 11 statements agree; 18 PA rows |
| 4 | The F-B12 confirmation is separate from H-17 (a) and (b) in every file that mentions it: the specification, the gate text, the decisions file, the checklist, the report and the decision sheet. Each says a yes to (a) or (b) does not give it, and each says what waits on it: the second output of B-63, one clause of B-55 and one clause of assertion 21 | Pass | 16 statements agree; 2 pending lines read |
| 5 | The fixture set is A-1 to A-53 with A-Q1 and B-1 to B-64, 118 rows with no gap and no duplicate. Twelve earlier rows were amended (A-3, A-8, A-10, A-11, A-17, A-42, A-44, B-6, B-7, B-10, B-30, B-55) and every other earlier row is word for word as in revision 8. Assertions 1 to 21 are all present. Every fixture number cited in any file or in this addendum exists | Pass | 54 A rows, 64 B rows; 117 distinct references resolve |
| 6 | The names introduced in revision 9 are used the same way wherever they appear: the two `B1-code` files (nineteen spec IDs), `notrade_record` with its three values, `paper_gap_rule`, the flag `no_order_zero_size`, the fill-ins F-AX6 and F-BX4, and the two new ledger fields. The missing dividend amount reads the same in all three places. The trial ledger has one list of fields | Pass | 11 statements agree; 19 spec IDs |
| 7 | When each decision is needed reads the same in the gate text, the decisions file, the specification's open-items list, the checklist and the decision sheet: H-13, H-15, H-16 and H-18 before R3; H-11, H-12 and H-14 before R4. Every decision from H-04 on has a row saying what it blocks | Pass | 12 statements agree |
| 8 | The gate table is unchanged: S1 to S6 and R0 to R11 are word for word as in revision 8, and the S0 row keeps its name and its requirements and gained one sentence about F-B12. The division of S0 appears only as a proposal, and every file that mentions it says it is not in force. The report's verdict sentence is unchanged | Pass | 8 statements agree; 19 gate rows |
| 9 | The accepted rules did not move. The volatility-window section, with simple returns and the recommendation `V-consecutive`, is word for word as in revision 8. So are the numbered rules of the equity section, the opening-bar section, the tables of the open-position section, and the fill-ins F-A5 and F-A7. In the code-file section only rules 2 and 7 changed, as described | Pass | 8 statements agree; code-file rules changed: [2, 7] |
| 10 | Every cross-reference resolves: each section cited in a named file exists there, in the live files and in this addendum; each open item, checklist item and addendum section cited exists | Pass | 627 section references, 10 open-item references and 17 checklist references resolve |
| 11 | This addendum agrees with the files it describes. The counts in the verdict equal the register's rows. Every line quoted in Appendix A is found, word for word, in the file it is quoted from: revision 8 for a Before, the live file for an After or a New. The decision sheet has a row for every decision, for F-B12 and for the two approvals | Pass | 60 register rows; 335 quoted lines verified; 25 sheet rows |
| 12 | The arithmetic stated in the new text was recomputed: the double-precision target of the notebook expression, the two price floors of the margin note, the session count behind 1,795 (weekdays less a hand-entered list of exchange holidays, which is an inference and not an official calendar), and the 1.83 figure. No market data and no strategy code is involved | Pass | 4 figures agree; session count 1795 |
| 13 | No line added in revision 9, and no line of this addendum outside this table and the appendix, says that an engine, a fixture file, a test or a backtest exists or was run, or that either strategy is profitable. The addendum states what was and was not executed. No file of the package holds an e-mail address, a local path or a token | Pass | 632 lines scanned; 0 such claims; 0 privacy hits |

| File | Lines added or changed since revision 8 | Sections touched |
|---|---|---|
| SPEC | 82 | head; 0; 0.2; 0.3; 1.1; 1.3; 1.4; 1.5; 2.2; 2.3; 2.4; 2.5; 2.6; 3; 4; 4.1; 4.2; 4.3; 4.4; 4.5; 4.6; 4.7; 4.8; 4.10; 6 |
| VAL | 46 | head; 1; 2; 3; 5; 8.1; 8.2; 8.3; 8.4; 8.5; 9; 10 |
| ARCH | 12 | head; 5.2; 5.3; 6; 7 |
| DEC | 57 | head; Order of consequence; H-01; H-02; H-03; H-04; H-05; H-06; H-07; H-08; H-09; H-10; H-11; H-12; H-13; H-14; H-15; H-16; H-17; H-18; Not decisions |
| CHECK | 20 | head; Stage 0; Stage 1; Stage 2; Stage 3; Stage 4; Stage 5 |
| REPORT | 8 | head; 1; Issue 4; Issue 5 |
| CL | 13 | head; Y; Z |
| DATA | 0 | none |

---

## 12. What was not changed

- Every rule that an earlier review accepted. The recommendation `V-consecutive`. Simple returns in the volatility window.
- The rule of SPEC §0.3 and the three-case equity text of §4.10. The research-quality equity rule is not put in place of the listings' behaviour, and the listings' behaviour is not changed to make two implementations agree.
- The gate table of VAL §1: S1 to S6 and R0 to R11 word for word; the S0 row gained one sentence about F-B12 and lost nothing.
- Every decision's status. Seventeen were unapproved; eighteen are.
- Every fixture row before A-51 and B-64, apart from the twelve rows named in check 5 of section 11.
- `FINAL_DATA_AND_LICENCE_DECISION.md`, the eight earlier addenda, and every archive folder.
- The Medium and High packages.

---

## Appendix A. Every changed passage, before and after

Cut by script. "Before" is the text in `revision_8_2026-12-27/`; "After" is the live file. Where only part of a long line changed, the unchanged start or end is replaced by "…" and the words shown are exact. A passage marked "new" had no earlier text. The one-line revision notes at the head of each file are not repeated here.

### A.1 `FINAL_STRATEGY_SPEC_REGISTER.md` (SPEC)

#### SPEC — 0. Conventions

**row Opening range** · `Z7`

Before:

> | Opening range | Always built from the five one-minute bars 09:30 to 09:34 by clock time. Both author notebooks build it from one-minute bars (DIRECT); the paper's own bar source is not stated |

After:

> | Opening range | Always built from the five one-minute bars 09:30 to 09:34 by clock time. Both author notebooks build it from one-minute bars (DIRECT). The paper names its data source, "aggregated data" from Interactive Brokers (p.6, DIRECT), and does not state the bar size `[Z7]` |

#### SPEC — 0.2 Register

**row `B1-code-py`, `B1-code-matlab` (together `B1-code`)** · `Z3`

Before:

> | `B1-code` | source_reconciliation | SPY | Public code: band-and-VWAP entry | idealised |

After:

> | `B1-code-py`, `B1-code-matlab` (together `B1-code`) | source_reconciliation | SPY | Public code, one file for each listing, with the listing's switch `sizing_type` set to `full_notional`: band-and-VWAP entry (§4.2) `[Z3]` | idealised |

#### SPEC — 0.3 Account equity after a session with no recorded return `[U3]`

**A share count of zero or less `[Z2]`.** · `Z2`

New:

> **A share count of zero or less `[Z2]`.** While `A` is known, a share count that comes out as zero or less sends no order. The session is a zero-return day, recorded, with flag `no_order_zero_size`, and `equity_status` stays `known`. That covers a size too small for one share, and an equity of zero or less, for which neither paper gives a rule. No margin call, liquidation or added capital is modelled. The notebooks give a zero share count the same result (§1.3). It is listed with the points that are settled unless you object (DEC). When `A` is unknown the case is rule 4 below, not this one.

**Passage** · `Z1`

Before:

> - Outside the reconciliation table the cases are handled by rule 7 of §4.10. A session with `literal_input_status = unresolved`, a day skipped after the first processed …

After:

> - Outside the reconciliation table the cases are handled by rule 7 of §4.10. That part is F-B12. It waits on its own confirmation under H-17, which an answer to question (a) or (b) does not give `[Z1]`. A session with `literal_input_status = unresolved`, a day skipped after the first processed …

**Passage** · `Z2`

Before:

> … their own (§2.7), so this section changes nothing in them. How each notebook carries equity from day to day was not read again in this pass.

After:

> … their own (§2.7), so this section changes nothing in them. How each notebook carries equity was read for revision 9 (DIRECT; static reading, nothing was run) `[Z2]`. Each sets the first row's equity to the starting capital and loops from the second day of the file. A day with a trade writes the previous row's equity plus the day's net result. Every no-trade branch copies the previous row's equity forward. Neither notebook restarts from the starting capital. A calendar session absent from the file has no row, so the next day reads the last row present.

#### SPEC — 1.1 `A1-paper` (both target variants)

**Passage** · `Z2`

New:

> Points the table left unstated, added in revision 9 `[Z2]`:
> - *Losses and gains beyond the level.* The paper says of its daily results that the largest loss was capped at −1R, a little more with commissions, and that gains were capped at 10R (p.8, DIRECT). Read literally, that is an exit at the stop or the target level. F-A5 and F-A7 price a bar that opens beyond the level at that bar's open, so a loss can exceed 1R and a gain can exceed 10R. Their basis is the two notebooks, and neither is the paper's code (§1.3). How the paper's own backtest priced such a bar is not stated: SOURCE LIMITATION. F-A5 and F-A7 are kept. A fill at the level is the alternative. It is not registered. The R3 reconciliation counts the exits that F-A5 and F-A7 price away from the level, so the size of the difference is known.
> - *Three readings in the block above are fill-ins.* The share count is rounded down: the paper's formula takes the integer part (`int`, p.5), which is the same thing for a positive number. The first session of the sample is traded; both notebooks skip theirs. The exit scan reads one-minute bars and includes the entry bar. None of the three is stated on p.5.
> - *1,795.* The paper gives 1,795 as its number of trades (p.8). A calendar count of the sample's sessions gives the same number (INFERENCE). That is why F-A10 reads it as a trade on every session.
> - *A bar missing after the entry.* §2.6 was written for the `-exec` files. Until revision 9 no rule said what a paper file does when a bar is missing during the exit scan or at the last regular bar. The provisional rule is in §2.6 (FILL-IN F-AX6), pending your decision H-18.

#### SPEC — 1.3 `A-nb2025` and `A-nb2026` — as coded (DIRECT)

**Passage** · `Z2` `Z4`

New:

> Read again for revision 9 `[Z2]` (DIRECT; static reading, nothing was run):
> - *Levels are rebuilt from a ratio.* Both notebooks compute `stop = abs(low / entry − 1)` for a long and then `stop_price = entry * (1 − stop)` and `target_price = entry * (1 + target_R * stop)`, in double-precision arithmetic. The rebuilt level can differ from the decimal level in the last binary digit: with an entry of 100 and a low of 99 the coded target is 110.00000000000001 (arithmetic checked for this revision; no strategy code was run). A notebook file reproduces these expressions in doubles, in the coded order. A high exactly at the decimal target can therefore fail the 2026 notebook's touch test. Fixtures for notebook files state each level as the coded expression gives it (VAL A-8).
> - *Text against code in the 2026 notebook.* Its description says there is no profit target. Its code sets `target_R_HL = 10`. The code governs for `A-nb2026`.
> - *What the 2025 notebook says of itself.* It says it was written to replicate the original MATLAB code (AUTHOR). This package has not verified that.
> - *Their Sharpe ratio.* Both compute the mean daily return over the population standard deviation (`ddof=0`), times √252. The 2025 notebook subtracts a risk-free term first; the 2026 notebook does not. VAL §8.1 says how this package reports beside it `[Z4]`.

#### SPEC — 1.4 Replication targets (AUTHOR)

**Passage** · `Z7`

New:

> Further points read from the paper for revision 9 `[Z7]` (DIRECT):
> - The text and Table 2 do not agree everywhere. The text gives a total return of 675% (pp.6, 14), a Sharpe ratio of 1.12 and a yearly return of 31% for QQQ (p.8) and 46% for TQQQ (p.11). Table 2 (p.13) gives 676%, 1.13, and a yearly return of 33% and 48%, which are the figures the text gives for the annualised alpha. The table figures stay the targets. The text figures are recorded so that a match to either is recognised.
> - Secondary targets: 51% of the 1,795 trades were long (p.8); the leverage cap held the exposure below the 1% size on about 60% of QQQ trades (p.10) and on about 10% of TQQQ days (p.11).
> - 0.13 and 0.18 are net of the paper's commission, which is its only cost.

#### SPEC — 1.5 Two R units

**row `R_budget`** · `Z7`

Before:

> | `R_budget` | `(A_today − A) / (0.01 · A)` | The paper's unit (p.8). Used for comparison with 0.13 and 0.18 and for power calculations |

After:

> | `R_budget` | `(A_today − A) / (0.01 · A)` | The paper's unit (p.8, where daily results are normalised by `$R`; that this is 1% of the equity at the previous close follows from the sizing rule and is INFERENCE `[Z7]`). Used for comparison with 0.13 and 0.18 and for power calculations |

**Passage** · `Z7`

Before:

> They coincide only when the leverage cap does not bind. No document in this package uses a bare "R".

After:

> They coincide, up to the rounding of the share count, only when the leverage cap does not bind `[Z7]`. No document in this package uses a bare "R".

#### SPEC — 2.2 Entry levels

**Passage** · `Z7`

Before:

> - The 60-second bound belongs to the model; it is not a measurement. A feed that delivers the 09:34 bar more than 60 seconds late cannot run `E1`, and a 15-minute-delayed feed cannot run any of these levels live.

After:

> - The 60-second bound belongs to the model; it is not a measurement. A feed that delivers the 09:34 bar 60 seconds late or more cannot run `E1` `[Z7]`, and a 15-minute-delayed feed cannot run any of these levels live.

#### SPEC — 2.3 Sizing and order rules (`A1-exec`; `A2-exec` repeats them on TQQQ)

**Passage** · `Z2`

Before:

> - The trade stands and is kept in the trade ledger. `R_real = d · (P_fill − S)` is recorded and is zero or negative.

After:

> - The trade stands and is kept in the trade ledger. `R_real = d · (P_fill − S)` is recorded and is zero or negative. `P_fill` is the fill reference price of the entry level, `O_e` of §5.2, before `s_in` and `I` are added. It is the same in every use below `[Z2]`.

**Risk fields on every trade.** · `Z2`

Before:

> **Risk fields on every trade.** `P_ref`, `R_plan`, `N`, entry level, `P_fill`, `R_real`, realised account risk at the stop `N · (R_real + s_stop) / A`, which rule set the size (risk or cap), exit type, `stop_exit_ref`, `R_budget`, `R_stop`.

After:

> **Risk fields on every trade.** `P_ref`, `R_plan`, `N`, entry level, `P_fill`, `R_real`, realised account risk at the stop `N · (R_real + s_in + I + s_stop + 2c + f) / A`, which is the modelled net loss of a stop exit at `S` over `A` under §5.2, with `f` charged once, on the sale `[Z2]`, which rule set the size (risk or cap), exit type, `stop_exit_ref`, `R_budget`, `R_stop`.

**Target.** · `Z2`

Before:

> **Target.** Resting limit at `T = P_fill + 10 · d · R_real` when `R_real > 0`. Filled at `T` only if a bar trades through `T` by at least one tick. A bar opening beyond `T` still fills at `T`.

After:

> **Target.** Resting limit at `T = P_fill + 10 · d · R_real` when `R_real > 0`. Filled at `T` only if a bar trades through `T` by at least one tick. A bar opening beyond `T` still fills at `T`. The scan starts at the fill bar, as for the stop `[Z2]`.

**Stop.** · `Z2`

Before:

> **Stop.** Stop-market order at `S`, resting from the fill. Scan starts at the fill bar. When the fill itself is at or beyond `S`, the paragraph above applies instead `[C2]`.

After:

> **Stop.** Stop-market order at `S`, resting from the fill. Scan starts at the fill bar. It triggers in the first bar that trades at or through `S`: long `L[b] ≤ S`, short `H[b] ≥ S`. That is the test of §1.1 and of the order type; §2.3 had left it unwritten. The price is in §5.2 `[Z2]`. When the fill itself is at or beyond `S`, the paragraph above applies instead `[C2]`.

**Short side.** · `Z2`

Before:

> … rule fixed before the run (default: no short entry that session; sensitivity: entry taken). Locate availability is assumed and flagged as unverified.

After:

> … rule fixed before the run (default: no short entry that session; sensitivity: entry taken). The flag counts for a session only if it could be known at the decision: the restriction was carried over from the previous session, or it was triggered in the current session at a time that, with `δ_feed` added, is not later than `decision_ts`. A restriction triggered after the decision does not remove an entry already decided. A session in which the default sends no short order is a zero-return day with flag `short_restriction` `[Z2]`. Locate availability is assumed and flagged as unverified.

#### SPEC — 2.4 `A2-exec` differences that matter

**Passage** · `Z7`

Before:

> - The authors report a direction flip from a two-cent difference in the first bar's open between vendors (AUTHOR).

After:

> - The authors report a direction flip from a two-cent difference in the first bar's open between vendors (AUTHOR, relayed from an earlier pass; the page was not read again for revision 9, so NOT VERIFIED here `[Z7]`).

#### SPEC — 2.5 A missing bar at a fill reference `[D3]`

**Passage** · `Z2`

Before:

> … changes, and the exit after a fill at or beyond the stop. Paper and notebook files are unchanged.

After:

> … changes, and the exit after a fill at or beyond the stop. Paper and notebook files are unchanged. The one exception is a paper file under `paper_gap_rule` (§2.6): where §2.6 sends a decision or an exit of a paper file to this section, it is handled as this section says `[Z2]`.

**Passage** · `Z2` `Z6`

New:

> - That holds whether or not the fill-reference bar exists. A halt known at the decision that ends before the fill-reference minute still sends no opening order, with the result of the first row of the opening-order table below (VAL A-53) `[Z2]`. "Known at the decision" is tested at `decision_ts`, which depends on the declared `δ_feed` and `δ_wait`. A declaration can therefore change whether an order is sent. It never changes a proxy price (§2.1) `[Z2]`.
> - `lifetime_rule` is written in the specification file, so the spec hash in the trial ledger covers it `[Z6]`.

**Passage** · `Z5`

New:

> Parameter `notrade_record` `[Z5]`. The three results of record that H-12 chooses between now have names: `zero_no_fill`, the default in the table above; `nextbar_fill`, the `SG-nextbar` fill as the result of record; and `unpriced`, no return recorded. Under `nextbar_fill` the order of record for that session carries `lifetime_rule = SG-nextbar` and its extended `entry_expiry_ts`. The statement above, that the specification of record always carries `F-AX3`, describes the other two settings. Fixture A-31 already states the expected output of each. The setting is written in the specification file.

#### SPEC — 2.6 A missing bar while a position is open, or at a decision `[K3]`

**Passage**

Before:

> Pending your decision H-14. Not approved. FILL-IN F-AX4 for Strategy A and F-BX1 for Strategy B. It applies to every `-exec` file. Paper and notebook files are unchanged.

After:

> Pending your decision H-14. Not approved. FILL-IN F-AX4 for Strategy A and F-BX1 for Strategy B. It applies to every `-exec` file. Notebook and code files are unchanged: they read the rows present.

**Paper files `[Z2]` `[Z3]`.** · `Z2` `Z3`

New:

> **Paper files `[Z2]` `[Z3]`.** Pending your decision H-18. Not approved. FILL-IN F-AX6 for Strategy A and F-BX4 for Strategy B. Until revision 9 no rule said what a paper file does when a bar is missing after its entry: during the exit scan of Strategy A, at a decision or inside the VWAP sum of Strategy B, or at the last regular bar. §2.7 covers a paper file's opening bars only. The papers are silent. The notebooks and the listings read the rows that exist, which treats a missing bar as a minute in which nothing was reached. Provisional rule: the tables of this section apply to a paper file as they do to an `-exec` file. A price taken from a bar that exists is the paper file's own (the stop, target and last close of §1.1; `p[τ]` of §4.1) and stays `idealised`. A price or an order outcome that this section or §2.5 supplies in place of a missing bar is used as those sections give it, with their flag and fill class, and is not `idealised`. A row applies to a file only if the file reads what is missing: `B0-paper` reads no VWAP, so a bar that is only a VWAP input does not affect it and is logged. The rule is the text of these tables as they stand in revision 9. It does not wait for H-14, which is needed later, and a later answer to H-14 changes the paper files only if you say so. Parameter `paper_gap_rule`, with one defined setting, `as_exec`, written in the specification file. The alternatives are in DEC H-18. None is registered and none has a fixture output.

#### SPEC — 3. Margin scenarios

**Passage** · `Z7`

Before:

> - The short figures assume the 30% rate exceeds the $5-per-share floor, which holds above about $16.67 a share. Whether that floor is scaled for leveraged funds was not found in any text read.

After:

> - The short figures assume the 30% rate exceeds the $5-per-share floor, which holds above about $16.67 a share at the 30% rate, and above about $5.56 at the 90% rate used for a 3× fund `[Z7]`. Whether that floor is scaled for leveraged funds was not found in any text read.

**Passage** · `Z4`

New:

> - `cap_d` limits the planned notional at the sizing price: `P_ref` in §2.3, `Oday` in §4.3. The notional at the fill reference can be higher, so the realised leverage can exceed `cap_d` by the move between the two prices. Every entry records its notional at the fill reference over `A` (ARCH §6, `notional_at_fill`). No buffer is applied. A buffer would be a new parameter and is not registered `[Z4]`.

#### SPEC — 4. Strategy B — specifications

**What the public listings are `[Z3]`.** · `Z3`

New:

> **What the public listings are `[Z3]`.** The paper says the authors shared the MATLAB and Python code used to backtest the strategy, and that users can change, among other things, its slippage assumption (p.30, AUTHOR). Neither listing read for this register has a slippage term, the two listings differ from each other (§4.10), and each differs from the paper's text (§4.4). The paper also says that on about 20% of days its backtest paid a lower commission because of a volume tier (p.24, AUTHOR); neither listing has a tier. So neither listing is shown to be the code behind the paper's tables: SOURCE LIMITATION. Matching a listing reconciles this package with that listing, not with the paper.

#### SPEC — 4.1 Shared definitions

**Passage** · `Z3`

Before:

> … exactly on a band or on VWAP gives no signal (FILL-IN F-B3; the code uses strict comparisons).

After:

> … exactly on a band or on VWAP gives no signal (FILL-IN F-B3; the code uses strict comparisons). For a position already held, that has a different effect in each file `[Z3]`. In the code files and in `.code` the signal at that decision is 0, so the position is closed. In `B0-paper` the position is unchanged. In `B1-paper` and `.text` the stop test `p[τ] < long stop` is not met at equality, so the position is held.

#### SPEC — 4.2 Position rules

**Passage** · `Z3`

New:

> `B1-code` is two files, `B1-code-py` and `B1-code-matlab` `[Z3]`. Both listings are printed with `sizing_type = "vol_target"`. Each `B1-code` file is its listing with that switch set to `full_notional`, the branch the MATLAB comment calls the initial version in the paper (AGENT; lines checked against the saved page copies). The position rule above is the same in both. The two files differ where the listings differ (§4.10): the test that skips a day, how `sigma_open` is formed, and how a share count exactly halfway between two integers is rounded. Until revision 9 the register held one `B1-code` ID and did not say which listing it reproduced. Each file now reproduces its own listing, as the two `B2-code` files already do. Nothing is chosen between them. Elsewhere in this package `B1-code` means both files.

#### SPEC — 4.3 Sizing

**row `B1-code-py`, `B1-code-matlab`** · `Z3`

Before:

> | `B1-code` | `round( A / Oday )` | Python cell 9 L70 |

After:

> | `B1-code-py`, `B1-code-matlab` | `round( A / Oday )` | The `full_notional` branch of each listing: `shares = round(previous_aum / open_price)`; `shares = round(strat.AUM(d-1)/open,0);` `[Z3]` |

#### SPEC — 4.4 Paper against code, point by point

**row Window length** · `Z7`

Before:

> | Window length | Strict 14 | 14, but 13 on the first tradable day (Python cell 7 L59–60) |

After:

> | Window length | Exactly 14 observations; which sessions supply them is `window_rule`, §4.5 `[Z7]` | 14, but 13 on the first tradable day (Python cell 7 L59–60) |

**Passage** · `Z3`

New:

> | Price exactly on a band or on VWAP, with a position held `[Z3]` | `B0-paper`: unchanged. `B1-paper`: held, because its stop test is strict | The signal is 0, so the position is closed |
> | A bar missing inside session `t`, after the 09:30 bar `[Z3]` | No rule before revision 9. Provisional: by cause, as §2.6 (FILL-IN F-BX4, pending H-18) | The row does not exist. At a decision minute no decision is taken and the position stands. Elsewhere the one-row lag and the price difference run across the gap. The session's inputs are audited under §4.10 |

**Passage** · `Z7`

Before:

> Fill-ins used by the Strategy B paper and executable files, in one place:

After:

> Strategy B fill-ins, in one place `[Z7]`. F-BX1 and F-BX2 are written in §2.6 and §2.7 and are listed here by reference:

**row F-B12** · `Z1`

Before:

> | F-B12 | Code files only. How a session counts outside the reconciliation table: a processed day with unresolved inputs, a day the listing skips, a session absent from the file | Literal figures unchanged. A day skipped after the first processed day has no recorded return; rules 3 and 4 of §0.3 decide the later sessions, §4.10 rule 7 `[Y1]` |

After:

> | F-B12 | Code files only. How a session counts outside the reconciliation table: a processed day with unresolved inputs, a day the listing skips, a session absent from the file | Literal figures unchanged. A day skipped after the first processed day has no recorded return; rules 3 and 4 of §0.3 decide the later sessions, §4.10 rule 7 `[Y1]`. Pending the separate F-B12 confirmation under H-17 `[Z1]` |

**row F-BX1** · `Z3`

New:

> | F-BX1 | `-exec` files: a bar missing at a decision, in the VWAP sum or at the scheduled exit | By cause, §2.6. Pending H-14 `[K3]` |
> | F-BX2 | Paper and `-exec` files: how a session with a missing 09:30 bar is recorded | By cause, §2.7. Pending H-15 `[P2]` |
> | F-BX4 | Paper files: a bar missing inside the session, after the 09:30 bar | By cause, as §2.6. Pending H-18 `[Z3]` |

#### SPEC — 4.5 The 14-session window when a value is missing `[Q1]`

**The two settings.** · `Z6`

Before:

> **The two settings.** Parameter `window_rule`. The default is `W-substitute`. `W-strict` is the pre-declared `sensitivity` for every paper and `-exec` B file, as before. The parameter governs the band window only. The daily-volatility window of `B2` has its own rule (§4.9) `[U1]`.

After:

> **The two settings.** Parameter `window_rule`, written in the specification file `[Z6]`. The default is `W-substitute`. `W-strict` is the pre-declared `sensitivity` for every paper and `-exec` B file, as before. The parameter governs the band window only. The daily-volatility window of `B2` has its own rule (§4.9) `[U1]`.

**Passage** · `Z5`

Before:

> | `hold`. The alternative. Not registered | No order. Flag `band_undefined_market_fact` | No order. No stop check and no entry check …

After:

> | `hold`. The alternative. Not registered: the engine implements it so that fixtures B-49 and B-50 can state its output, and no run on market data uses it unless H-07 part (c) registers it `[Z5]` | No order. Flag `band_undefined_market_fact` | No order. No stop check and no entry check …

#### SPEC — 4.6 Executable B specifications

**Passage** · `Z7`

Before:

> - Everything else is common to both: strict 14-session window, the missing-minute parameter, `floor`, the paper's daily-volatility window for B2, no trade when volatility is undefined by rule (§4.9) `[Q2]`, calendar session bounds.

After:

> - Everything else is common to both: a band window of 14 observations and never 13, with `window_rule` (§4.5) deciding which sessions supply them `[Z7]`, `floor`, the paper's daily-volatility window for B2, no trade when volatility is undefined by rule (§4.9) `[Q2]`, calendar session bounds.

**Passage** · `Z7`

Before:

> The paper's own slippage figure was measured against the open of the minute in which scheduled test orders were sent (p.25, AUTHOR: about 1,000 orders, April 2024). That is evidence about SPY fills at the top of a minute at the authors' size; it is not independent and says nothing about QQQ or TQQQ at 09:35.

After:

> The paper's own slippage figure compares the executed price with the open of minute HH:MM, for test orders sent a few milliseconds before that minute began (p.25, AUTHOR: about 1,000 orders, April 2024) `[Z7]`. That is evidence about SPY fills at the top of a minute at the authors' size; it is not independent and says nothing about QQQ or TQQQ at 09:35.

**Passage** · `Z4`

Before:

> … decision; the leverage cap in B2 is `cap_d` from §3, so long and short share counts can differ.

After:

> … decision; the leverage cap in B2 is `cap_d` from §3, so long and short share counts can differ. `cap_d` is applied at `Oday`; the notional at each fill reference over `A` is recorded (§3) `[Z4]`.

#### SPEC — 4.7 Replication targets (AUTHOR; Tables 1–4)

**Passage** · `Z7`

Before:

> How the paper counted a reversal is unknown; both conventions are reported. Which of `B1-paper` and `B1-code` lands nearer 7,668 trades identifies what the authors ran. It does not select the evaluation candidate.

After:

> How the paper counted a reversal is unknown; both conventions are reported. Which of `B1-paper` and `B1-code` lands nearer 7,668 trades is evidence about what the authors ran, and no more than that `[Z7]`. It does not select the evaluation candidate.

**What the Python page prints `[Z3]`.** · `Z3`

New:

> **What the Python page prints `[Z3]`.** The Python page prints results for its own run: 9 May 2022 to 22 April 2024, unadjusted Polygon bars, `vol_target` sizing. Total return 79.0%, annualised return 35.8%, annualised volatility 13.0%, Sharpe ratio 2.42, hit rate 50.0%, maximum drawdown 6.0%, alpha 30.66%, beta 0.07 (AUTHOR; read from the saved copy of the page for revision 9). They are a reference for `B2-code-py` on that sample and vendor. They are not a pass mark: the data behind them cannot be assumed identical to any data held later. Figures the paper gives in its answers to readers' questions are for other samples and are not targets.

#### SPEC — 4.8 The previous-session close `PC` `[P1]`

**Passage** · `Z3`

Before:

> … record. If an ex-dividend date has no dividend amount in that record, `PC` is undefined for code files and `.code` only, as case 3.

After:

> … record. If an ex-dividend date has no dividend amount in that record, `PC` is undefined for `.code` only, as case 3. A code file does what the listings do: both treat a missing amount as zero and trade (`df['dividend'].fillna(0)`; a vector of zeros filled from the record). Its literal figure is kept, and the session has `literal_input_status = unresolved` under rule 2 of §4.10. Revision 8 said `PC` was undefined for code files as well, which contradicted rule 1 of §4.10 `[Z3]`.

#### SPEC — 4.10 Code files: the literal result and the status of its inputs `[Q3]`

**Passage** · `Z3`

Before:

> Pending your decision H-07, part (a). Not approved. FILL-IN F-BX3. It applies to `B1-code`, `B2-code-py` and `B2-code-matlab`.

After:

> Pending your decision H-07, part (a). Not approved. FILL-IN F-BX3. It applies to the four code files: `B1-code-py`, `B1-code-matlab`, `B2-code-py` and `B2-code-matlab` `[Z3]`.

**From signal to position and result `[Z3]`.** · `Z3`

New:

> **From signal to position and result `[Z3]`.** Read from the saved copies of both pages for revision 9 (AGENT; static reading, nothing was run). Whitespace inside a quoted line is normalised.
>
> | Step | Python | MATLAB |
> |---|---|---|
> | Decision rows | `trade_indices = np.where(current_day_data["min_from_open"] % trade_freq == 0)[0]` | `idx_trade = find(mod(min_from_open,trade_freq)==0);` |
> | Position between decisions | A loop carries the last decision's value forward and stops carrying at a zero | `exposure = fillmissing(exposure, 'previous');` |
> | Lag | `.shift(1).fillna(0)` | `exposure = lag_TS(exposure,1);` then `exposure(isnan(exposure)) = 0;` |
> | Result | `gross_pnl = np.sum(exposure * change_1m) * shares`, with `change_1m = current_close_prices.diff()` | `gross_pnl = sum(exposure.*change_1m,'omitmissing')*shares;`, with `change_1m = [NaN; diff(ohlc(:,4))];` |
> | Orders counted | `trades_count = np.sum(np.abs(np.diff(np.append(exposure, 0))))` | `trades_count = sum(abs(diff([exposure; 0])),'omitmissing');` |
> | Commission | `commission_paid = trades_count * max(min_comm_per_order, commission * shares)` | `commission_paid = trades_count*max(min_comm_per_order,commission*shares);` |
>
> What follows from those lines (INFERENCE; nothing was run):
> - A signal read on a row whose minute count is a multiple of 30 takes effect one row later and earns the close-to-close change from there. That is a fill at the decision row's own close, the entry in the table of §4.4.
> - The rows are the rows present. Where a decision row is absent no decision is taken and the position stands. Where another row is absent, the lag and the price difference run across it.
> - The last row of a full day, bar 15:59, is a decision row. A signal read there has no later row and earns nothing.
> - The appended zero in the order count closes whatever position the last row holds. A reversal changes the position by two and counts as two orders. The minimum commission applies to each order.
> - A share count exactly halfway between two integers is rounded to the even integer by Python's `round` and away from zero by MATLAB's `round(x, 0)`. That is language behaviour and was not read from the documentation for this revision: NOT VERIFIED here, and confirmed with item 21 of §6. Fixtures avoid an exact half (VAL B-10).
> - Each page prints its code twice (below). In the MATLAB fragment the result line multiplies by the unlagged signal (`gross_pnl = sum(signal .* change_1m, 'omitmissing') * shares;`), where the whole listing uses the lagged `exposure`. The whole listing is the printing this register reads as the code.
> - Other differences between the two listings were noticed and not traced: how the minute count is rounded, the benchmark and regression lines, and what each loader drops. As far as was read they do not enter a share count, a position or a daily result. NOT VERIFIED; listed so that the reconciliation at R3 looks for them.

**Passage** · `Z3`

Before:

> … used or passed over in that session: the band window, the day open, the previous close, the volatility window, and every bar of session `t` itself that the calculation read or passed …

After:

> … used or passed over in that session: the band window, the day open, the previous close, the dividend amount when `t` is an ex-dividend date `[Z3]`, the volatility window, and every bar of session `t` itself that the calculation read or passed …

**row `unresolved`** · `Z3`

Before:

> | `unresolved` | At least one is `unknown`: a bar missing with class `G-data` or no class, an invalid price, or a calendar session that is absent from the file with no verified cause |

After:

> | `unresolved` | At least one is `unknown`: a bar missing with class `G-data` or no class, an invalid price, a calendar session that is absent from the file with no verified cause, or a dividend amount missing from the record for an ex-dividend date `[Z3]` |

**Passage** · `Z1`

Before:

> … `[U3]` `[Y1]`. FILL-IN F-B12 for everything outside the reconciliation table. Pending your decision H-17. Not approved. A code file keeps the listing's equity arithmetic as it is, in all three cases …

After:

> … `[U3]` `[Y1]`. FILL-IN F-B12 for everything outside the reconciliation table. Pending your separate confirmation of F-B12 under H-17. An answer to question (a) or (b) of H-17 does not give it `[Z1]`. Not approved. A code file keeps the listing's equity arithmetic as it is, in all three cases …

#### SPEC — 6. Unresolved before any spec can be frozen

**Passage** · `Z2` `Z4` `Z5`

Before:

> … because fixtures supply their own gap classes and halt records. Item 12 is needed before R4 and does not block Phase S, because each of its three choices is a declared parameter `[J4]`. Item 13 likewise `[K3]`. Items 14 and 15 are needed before R3 and do not block Phase S, for the same reason `[P1]` `[P2]`. Item 16 is written in §4.5, §4.9 and §4.10 and waits on item 3 `[Q1]`. Item 17 is needed at gate R2 and does not block Phase S `[Q4]`. Item 18 is written in §0.3 and waits on H-17. It blocks gate S0, and through it S1 to S5. Revision 6 said it blocked only some fixtures at S2, which understated it `[U3]`. Items 19 and 20 wait on H-07 and block S0 with item 3 `[U1]` `[U2]`. Item 21 blocks no gate `[U4]`. The rest block a Phase R gate or the freeze, not Phase S `[D3]`.

After:

> … because fixtures supply their own gap classes and halt records. Item 12 is needed before R4, and its third choice (H-13) before R3, because a paper file can hold an unpriced session since revision 5 `[Z5]`. It does not block Phase S: H-11 and H-12 are declared parameters with a fixture output under each setting, and H-13 is specified at its default `[J4]` `[Z5]`. Item 13 (H-14) is needed before R4 and does not block Phase S; it is specified at its default `[K3]` `[Z5]`. Items 14 and 15 are needed before R3 and do not block Phase S, for the same reason `[P1]` `[P2]`. Item 16 is written in §4.5, §4.9 and §4.10 and waits on item 3 `[Q1]`. Item 17 is needed at gate R2 and does not block Phase S `[Q4]`. Item 18 is written in §0.3 and waits on H-17. It blocks gate S0, and through it S1 to S5. Revision 6 said it blocked only some fixtures at S2, which understated it `[U3]`. Items 19 and 20 wait on H-07 and block S0 with item 3 `[U1]` `[U2]`. Item 21 blocks no gate `[U4]`. The rest block a Phase R gate or the freeze, not Phase S `[D3]`. Item 22 is needed before R3 and is a declared parameter in Phase S. Items 23 to 25 do not block Phase S `[Z2]` `[Z4]`.

**row 8** · `Z4`

Before:

> | 8 | Sharpe and trade-count conventions in both papers | Unknown; both conventions reported |

After:

> | 8 | Sharpe and trade-count conventions in both papers | Unknown; both conventions reported. What the ORB notebooks compute is in §1.3. The estimator this package reports is defined in VAL §8.1 `[Z4]` |

**row 18** · `Z1`

Before:

> … sessions count outside the reconciliation table is F-B12, §4.10 rule 7 `[Y1]` | Your decision H-17. Not approved. It blocks gate S0: `A` is part of every spec file, and no engine is complete without the rule |

After:

> … sessions count outside the reconciliation table is F-B12, §4.10 rule 7 `[Y1]` | Your decision H-17, questions (a) and (b); and, for F-B12, your separate confirmation under H-17, which a yes to (a) or (b) does not give `[Z1]`. Not approved. Questions (a) and (b) block gate S0: `A` is part of every spec file, and no engine is complete without the rule. The F-B12 confirmation holds up only what VAL §1 lists: the second output of fixture B-63, one clause of B-55, the other-output clause of assertion 21 and two sentences of VAL §8.5 |

**row 22** · `Z2` `Z3` `Z4`

New:

> | 22 | A bar missing after the entry in a paper file (F-AX6, F-BX4), §2.6 `[Z2]` `[Z3]` | Your decision H-18. Not approved. Needed before R3 |
> | 23 | How the papers' own backtests priced a bar that opens beyond the stop or the target (§1.1); whether the public SPY listings are the code behind the paper's tables, and the commission tier the SPY paper mentions (§4) `[Z2]` `[Z3]` | SOURCE LIMITATION. Not resolvable from the documents held. Reported as replication findings at R3 |
> | 24 | The test for the prospective window, the family of comparisons it belongs to, and what the cell of record still leaves open: the margin scenario, the `window_rule` setting and the account size. The window (W1) and the entry level (`E1`) are fixed in VAL §10, and the cost scenario comes with the hurdle `[Z4]` | Part of the H-08 numbers. Needed before R7 (VAL §8.2) |
> | 25 | Whether a market-wide halt in the sample, such as those of March 2020, leaves a Strategy A session without a print in the `E1` fill-reference minute `[Z4]` | Dates and times not read from an official record: NOT VERIFIED. Checked at R2 against the halt source of item 9. If one does, the `E1` cell of W1 is `incomplete` under the default of H-13, whatever the data quality (VAL §8.5) |

### A.2 `FINAL_VALIDATION_PROTOCOL.md` (VAL)

#### VAL — 1. Gates

**row S0** · `Z1`

Before:

> | S0 | Specification decisions recorded `[C4]` | Your answers to H-06, H-07 (all three parts), H-17 and the H-08 structure, written down `[U3]` | Exists |

After:

> | S0 | Specification decisions recorded `[C4]` | Your answers to H-06, H-07 (all three parts), H-17 (questions (a) and (b)) and the H-08 structure, written down `[U3]`. The separate F-B12 confirmation under H-17 is recorded beside them when you give it; it is not a condition of S0 `[Z1]` | Exists |

**S0 to S5 (specifications, fixtures, engines, causality tests)** · `Z1`

Before:

> - **S0 to S5 (specifications, fixtures, engines, causality tests)** need H-06, H-07, H-17 and the H-08 structure, and nothing else `[U3]`. The H-08 structure changes no fixture; it is taken here because the cost-scenario labels in every `-exec` file are reviewed at S1.

After:

> - **S0 to S5 (specifications, fixtures, engines, causality tests)** need H-06, H-07, H-17 and the H-08 structure, and nothing else `[U3]`. The separate F-B12 confirmation is not among them: S2 and S5 can pass without it, with the outputs that rest on it listed as withheld `[Z1]`. The H-08 structure changes no fixture; it is taken here because the cost-scenario labels in every `-exec` file are reviewed at S1.

**H-11, H-12, H-13 and H-14 are not needed for any Phase S gate** · `Z5`

Before:

> - **H-11, H-12, H-13 and H-14 are not needed for any Phase S gate** `[J4]` `[K3]`. Each is a declared parameter, and the fixtures state the expected output under each setting. They are needed before R4, the first `-exec` run on real data. None is approved.

After:

> - **H-11, H-12, H-13 and H-14 are not needed for any Phase S gate** `[J4]` `[K3]`. H-11 is the declared parameter `lifetime_rule` and H-12 the declared parameter `notrade_record` (SPEC §2.5); the fixtures state the expected output under each setting of both (A-29 to A-34). H-13 and H-14 are specified at their default only: the alternatives in DEC have no named setting and no fixture output, so choosing one of them means new fixtures first `[Z5]`. H-11, H-12 and H-14 are needed before R4, the first `-exec` run on real data. H-13 is needed before R3: since revision 5 a paper file can hold an unpriced session, and R3 reports figures that need the completeness rule of §8.5. Earlier revisions said R4 for all four `[Z5]`. None is approved.

**H-18 is not needed for any Phase S gate** · `Z2` `Z3`

New:

> - **H-18 is not needed for any Phase S gate** `[Z2]` `[Z3]`. It is the declared parameter `paper_gap_rule` (SPEC §2.6), with one defined setting, `as_exec`, and fixtures A-51 and B-64. It is needed before R3, because it governs the paper files. Not approved.

**H-17 is needed for S0** · `Z1`

Before:

> … settled meaning for `A`; S2 cannot write the state-transition fixtures (A-44 to A-50, B-52 to B-56); S3 and S4 cannot report an engine as matching; and S5 cannot check assertions 19 and 20. …

After:

> … settled meaning for `A`; S2 cannot write the state-transition fixtures (A-44 to A-50, B-52 to B-57, and the clause of B-33 that refers to SPEC §0.3) `[Z1]`; S3 and S4 cannot report an engine as matching; and S5 cannot check assertions 19 and 20. …

**The code-file fixtures B-58 to B-63 divide in two `[Z1]`.** · `Z1`

New:

> - **The code-file fixtures B-58 to B-63 divide in two `[Z1]`.** Their reconciliation-table outputs, which are B-58 to B-62 and the first output of B-63, are the listings' own arithmetic. They are read from the source. They do not wait on H-17 or on F-B12. Four things rest on F-B12, because each says how a code-file session counts outside the reconciliation table: the second output of B-63, which is every other output of a code file; the clause of B-55 that begins "for every other purpose"; the other-output clause of assertion 21, which says that no figure of the reconciliation table appears in another output for a session rule 7 leaves unpriced; and the two sentences of §8.5 about `literal_skipped_row`. They need two things: an answer to H-17 question (a), and your separate confirmation of F-B12 (DEC H-17). A yes to question (a) or (b) is not that confirmation. Neither is a yes to H-13. Until it is given, those outputs are not written, that clause is not checked, and no code file is reported as matching outside its reconciliation table. S2 and S5 can pass without them, with each listed as withheld. Nothing else in S1 to S5 waits for it.

**Passage** · `Z5`

New:

> - **A proposal to divide S0 is in `FINAL_CORRECTION_ADDENDUM_R9.md` §8 `[Z5]`.** It would let a parameterised synthetic prototype start before these answers, with every open decision carried as a labelled setting and no result citable. It is a proposal for your review. It is not in force, and the table above is unchanged.

#### VAL — 2. Synthetic fixtures

**row A-3** · `Z2`

Before:

> | A-3 | 09:35 open at or beyond the stop | Paper files: no trade, logged. Notebook files: mirrored stop, trade taken. `-exec` at `E0`: fill stands; flag `filled_through_stop`; exit priced at `O[09:36]` less `s_stop`, never at `O[09:35]` `[C2]` |

After:

> | A-3 | 09:35 open at or beyond the stop | Paper files: no trade, logged. Notebook files: beyond the stop, mirrored stop and trade taken; exactly at the stop, the distance is zero, the share count is zero and the day is flat `[Z2]`. `-exec` at `E0`: fill stands; flag `filled_through_stop`; exit priced at `O[09:36]` less `s_stop`, never at `O[09:35]` `[C2]` |

**row A-8** · `Z2`

Before:

> | A-8 | High exactly equals the target | `.touch` and `A-nb2026`: fill. `.through` and `A-nb2025` (with a target set): no fill. `-exec`: no fill |

After:

> | A-8 | High exactly equals the target | `.touch`: fill. `A-nb2026`: its level is the coded expression in doubles (SPEC §1.3). The fixture states the high against that figure: a high equal to it fills, and a high at the decimal target that falls below it does not `[Z2]`. `.through` and `A-nb2025` (with a target set): no fill. `-exec`: no fill |

**row A-10** · `Z7`

Before:

> | A-10 | Early-close session, with vendor bars after 13:00 present | Paper and `-exec`: exit at the calendar close, later bars ignored. `A-nb2025`: uses them |

After:

> | A-10 | Early-close session, with vendor bars after 13:00 present | Paper and `-exec`: exit at the calendar close, later bars ignored. `A-nb2025`: uses them. `A-nb2026`: removes them with its own calendar step (SPEC §1.3) `[Z7]` |

**row A-11** · `Z2`

Before:

> … trade; notebooks use the next rows. Bar 09:35 missing: paper files no trade; `E1` unaffected, because it does not read that bar; `E2` sends no order; at `E0` it is the fill reference and follows SPEC §2.5. A missing 09:36 …

After:

> … trade; notebooks use the next rows. Bar 09:35 missing: paper files no trade; `E1` unaffected by the absence itself, because it does not read that bar (a halt known at the decision is A-53) `[Z2]`; `E2` sends no order; at `E0` it is the fill reference and follows SPEC §2.5. A missing 09:36 …

**row A-17** · `Z2`

Before:

> | A-17 | Short entry on a flagged short-sale-restriction session | Default rule: no entry |

After:

> | A-17 | Short entry on a flagged short-sale-restriction session | Default rule: no entry; zero return; `short_restriction`. The flag counts only if the restriction was carried over from the previous session, or was triggered at a time that, with `δ_feed` added, is not later than `decision_ts`. A restriction triggered after the decision leaves the entry in place `[Z2]` |

**row A-42** · `Z2`

Before:

> | A-42 | Bar 09:35 is missing, by class. Paper file (its entry bar) and `E2` (its decision bar) | As A-41 for each. `E1` is unaffected, because it does not read that bar `[P2]` |

After:

> | A-42 | Bar 09:35 is missing, by class. Paper file (its entry bar) and `E2` (its decision bar) | As A-41 for each. `E1` is unaffected by the absence itself, because it does not read that bar `[P2]`. If the cause is a halt known at the decision, A-53 applies `[Z2]` |

**row A-44** · `Z2`

Before:

> … return: in `A1-exec`, the `G-data` case of A-38; in `A1-paper`, a `G-data` opening bar (A-41), because SPEC §2.6 does not apply to a paper file. Session 3 has complete data and a signal | Session 2 reads `equity_status = known`. In `A1-exec` …

After:

> … return: in `A1-exec`, the `G-data` case of A-38; in `A1-paper`, a `G-data` opening bar (A-41), which leaves a paper file unpriced under SPEC §2.7 whatever H-18 decides `[Z2]`. Session 3 has complete data and a signal | Session 2 reads `equity_status = known`. In `A1-exec` …

**row A-51** · `Z2`

New:

> | A-51 | `A1-paper`, both target variants. A-38 and A-40 again, on the paper file `[Z2]` | Under `paper_gap_rule = as_exec`, the provisional default of H-18: the outputs of A-38 and A-40, with the paper file's own stop, target and last close. A price that SPEC §2.6 supplies for a missing bar keeps the flag and fill class given there. No other setting has an expected output |
> | A-52 | `A` is known. (a) The risk term and the cap term both give less than one share. (b) `A` is zero or negative at the start of the session `[Z2]` | No order; zero return, recorded; `no_order_zero_size`; `equity_status` stays `known`. Contrast A-49 (d), where `A` is unknown |
> | A-53 | `A1-exec` at `E1`. A halt begins at 09:34:58 and ends at 09:35:40. Bar 09:36 exists. Two declarations of the delays: (i) `decision_ts` = 09:35:10, with the halt in force and known; (ii) `decision_ts` = 09:35:45, after the halt has ended `[Z2]` | (i) No order; `no_order_halt`; zero return, as A-29. The fill-reference bar that exists is not used. (ii) The order is sent and priced at `O[09:36]` in the ordinary way. The declared delays change whether an order is sent and never the proxy price (SPEC §2.5) |

**row B-6** · `Z3`

Before:

> | B-6 | Above the upper band at 11:00, below the lower at 11:30 | `B0`: one-step reversal. `B1`: close then open; two orders |

After:

> | B-6 | Above the upper band at 11:00, below the lower at 11:30 | `B0`: long to short at one decision, as two orders (F-B6) `[Z3]`. `B1`: close then open; two orders |

**row B-7** · `Z3`

Before:

> | B-7 | Close exactly on the band; exactly on VWAP | No signal |

After:

> | B-7 | Close exactly on the band; exactly on VWAP | No entry in any file. A position already held: code files and `.code` close it, because the signal is 0; `B0-paper` keeps it; `B1-paper` and `.text` keep it, because the stop test is strict (SPEC §4.1) `[Z3]` |

**row B-10** · `Z3`

Before:

> | B-10 | Known daily returns | Three share counts: paper (14 to `t−1`, floor), MATLAB (15, round), Python (14 to `t−2`, round) |

After:

> | B-10 | Known daily returns | Three share counts: paper (14 to `t−1`, floor), MATLAB (15, round), Python (14 to `t−2`, round). The fixture avoids a share count exactly halfway between two integers, where the two languages round differently (SPEC §4.10) `[Z3]` |

**row B-30** · `Z3`

Before:

> … less the dividend, subtracted once. No dividend amount in the record for that date: `.code` and code files have no recorded return for `t`; `.text` is unaffected `[P1]` |

After:

> … less the dividend, subtracted once. No dividend amount in the record for that date: `.code` has no recorded return for `t`. A code file keeps its literal figure, computed with a dividend of zero as the listings do, with `literal_input_status = unresolved`; outside the reconciliation table the session is unpriced under rule 4 of SPEC §4.10, which is pending H-07 part (a). `.text` is unaffected `[P1]` `[Z3]` |

**row B-55** · `Z1`

Before:

> … two `B2` code files days 15 and 16 size at 4× and day 17 from `σd` (SPEC §4.10) `[U3]` `[U4]` |

After:

> … two `B2` code files days 15 and 16 size at 4× and day 17 from `σd` (SPEC §4.10) `[U3]` `[U4]`. The clause "for every other purpose" rests on F-B12 and is written only once that confirmation is given (§1) `[Z1]` |

**row B-64** · `Z3`

New:

> | B-64 | `B0-paper`, `B1-paper` and `B2-paper`. B-22 to B-24 again, on the paper files. B-22 to B-24 themselves are `-exec` fixtures (SPEC §2.6) `[Z3]` | Under `paper_gap_rule = as_exec`, the provisional default of H-18: the outputs of B-22 to B-24. A fill at a bar that exists is at `p[τ]` and `idealised`. A price or an order outcome that SPEC §2.5 or §2.6 supplies for a missing bar keeps the flag and fill class given there. `B0-paper` reads no VWAP, so the `G-data` case of B-23 has no effect on it and is logged. No other setting has an expected output |

#### VAL — 3. Causality tests and the event ledger

**Passage** · `Z2`

Before:

> … are reported as idealised references or replications and never as executable results `[J1]`.

After:

> … are reported as idealised references or replications and never as executable results `[J1]`. The one exception is a price or an order outcome that SPEC §2.5 or §2.6 supplies in place of a missing bar in a paper file under `paper_gap_rule`: it keeps the fill class given there `[Z2]`.

**Passage** · `Z4`

Before:

> 6. Order size depends on nothing with `data_available_ts > decision_ts`.

After:

> 6. Order size depends on nothing with `data_available_ts > decision_ts`. The same holds for whether an order is sent, and for inputs that are not prices: a short-sale restriction flag, a halt notice, a dividend amount and the calendar each carry a `data_available_ts` and are read only if it is at or before `decision_ts` `[Z4]`.

**Passage** · `Z1`

Before:

> … about `A`, and the restart after a skipped row exists in the reconciliation table only `[Y1]`.

After:

> … about `A`, and the restart after a skipped row exists in the reconciliation table only `[Y1]`. The clause above about another output ("no figure of the reconciliation table appears in another output") rests on F-B12. That clause is checked only once the confirmation is given (§1) `[Z1]`.

**Future perturbation.** · `Z4`

Before:

> - **Future perturbation.** Randomise every price and volume after a time `T`; everything stamped at or before `T` must be identical. At least 200 values of `T`, including mid-session.

After:

> - **Future perturbation.** Randomise every price and volume after a time `T`; everything stamped at or before `T` must be identical. At least 200 values of `T`, including mid-session. The same test is run on the inputs that are not prices: a restriction flag, a halt record or a dividend amount dated after `T` changes nothing at or before `T` `[Z4]`.

#### VAL — 5. Cost and execution stress

**Passage** · `Z4`

New:

> - The dimensions above are not run as a full factorial. Before R4 the cells to be run are written as a list, each with its run class. Until that list exists the grid cannot be enumerated and the trial count is not known `[Z4]`.

#### VAL — 8.1 Unit and estimators

**Definitions used in every table `[Z4]`.** · `Z4`

New:

> **Definitions used in every table `[Z4]`.** No file defined these before revision 9. They are reporting conventions, declared before any run. They are not findings.
> - Daily net return: the session's net profit or loss over `A`, the equity at the previous session's close.
> - Annualised return: the growth of equity over the window, raised to the power of 252 over the number of sessions, less one. The mean daily return times 252 is shown beside it.
> - Annualised volatility: the sample standard deviation of the daily net returns (divisor n − 1), times √252.
> - Annualised Sharpe ratio: the mean daily net return over that standard deviation, times √252, with a risk-free rate of zero. Zero-return no-trade days are in the series. Warm-up sessions are not.
> - The papers do not state their estimators (SPEC §6 item 8). The ORB notebooks divide by n, and the 2025 one subtracts a risk-free term (SPEC §1.3). The Strategy B listings print their own statistics. A reconciliation run reports the source's own figure beside this one. A difference that comes from the estimator is attributed to it in the metric bridge of §4 and is not a replication failure.
> - A different estimator is a change to this section, registered before the run that uses it.

#### VAL — 8.2 Minimum effect, chosen before confirmatory evaluation

**Passage** · `Z4`

New:

> 6. The record of step 1 also names what the figure applies to `[Z4]`. §10 already fixes the window (W1) and the entry level (`E1`), and step 1 gives the cost scenario. Still to be named: the margin scenario, the `window_rule` setting and the account size of the cell of record, and what counts as one candidate. For the prospective window it names the test as well: the statistic, the null value, whether it is one- or two-sided, the level, how the scheduled looks share that level, and how many candidates are tested together. None of the items still to be named is fixed in this document. Until they are recorded, R7 cannot publish a power statement for a defined test.

#### VAL — 8.3 Power

**Passage** · `Z7`

Before:

> The illustration from the High pass is kept as an illustration: with the paper's published volatility (about 1.83 `R_budget` a day) and independent, normal daily results, detecting 0.13 `R_budget` at one-sided 5% and 80% power …

After:

> The illustration from the High pass is kept as an illustration: with a daily dispersion of about 1.83 `R_budget`, which is the paper's published 29% annual volatility over √252 at 1% of equity for one `R_budget` (derived here; the paper does not publish it) `[Z7]`, and independent, normal daily results, detecting 0.13 `R_budget` at one-sided 5% and 80% power …

#### VAL — 8.4 Trial accounting

**Passage** · `Z4`

Before:

> - A trial is any run whose results someone could look at: every spec, vendor, cost cell and sensitivity cell, and every failed or abandoned run.

After:

> - A trial is any run whose results someone could look at: every spec, vendor, cost cell and sensitivity cell, and every failed or abandoned run. A run on synthetic fixtures in Phase S is not a trial: it holds no market data and says nothing about a strategy. It is recorded in the test report of its gate `[Z4]`.

**Passage** · `Z6`

Before:

> - Each ledger row has: trial ID, run class, spec hash, data hash, code commit, window, who or what launched it, whether results were viewed, the order-lifetime rule (`lifetime_rule`), the count of unpriced sessions and the completeness class of §8.5 `[J2]` `[J3]`.

After:

> - Each ledger row has: trial ID, run class, spec hash, data hash, code commit, window, who or what launched it, whether results were viewed, the order-lifetime rule (`lifetime_rule`), the count of unpriced sessions and the completeness class of §8.5 `[J2]` `[J3]`. The full list of fields is in ARCH §7, the one list both files use `[Z6]`.

#### VAL — 8.5 Sessions with no recorded return `[J3]` `[K1]`

**Passage** · `Z1`

Before:

> … either. It is counted the same way, flagged `literal_skipped_row` (SPEC §4.10 rule 7) `[Y1]`. A session that would open a position and cannot be sized, because an earlier session is unpriced, …

After:

> … either. It is counted the same way, flagged `literal_skipped_row` (SPEC §4.10 rule 7) `[Y1]`. That counting is F-B12. It waits on its own confirmation under H-17, and a yes to H-13 does not give it `[Z1]`. A session that would open a position and cannot be sized, because an earlier session is unpriced, …

**Passage** · `Z7`

Before:

> - Entering zero is not a remedy. It invents an outcome and understates dispersion. An unknown return is never replaced by zero.

After:

> - Entering zero is not a remedy. It invents an outcome and understates dispersion. An unknown return is never replaced by zero. One convention in this package does enter a zero for an outcome that is not known: the default of H-12 for a verified no-trade minute (SPEC §2.5). It is flagged, listed and pending your decision, and it is the one stated exception `[Z7]`.

**Passage** · `Z1`

Before:

> … starting capital is reproduced in the reconciliation table only (SPEC §4.10 rule 7) `[Y1]`.

After:

> … starting capital is reproduced in the reconciliation table only (SPEC §4.10 rule 7) `[Y1]`. The `literal_skipped_row` counting is F-B12, as said above `[Z1]`.

**Passage** · `Z4`

New:

> - A cell can be `incomplete` for a reason that no data source repairs `[Z4]`. If a market-wide halt begins after the Strategy A decision at 09:35:00 and before any print in the fill-reference minute, the `E1` order is `execution_unobservable` and the session is unpriced in every vendor's bars. Market-wide halts fall inside W1, in March 2020. Their times were not read from an official record, and whether any of them meets this condition is NOT VERIFIED. It is checked at R2 (SPEC §6 item 25). If one does, the `E1` cell of W1 is `incomplete` under this default, and under the default of H-17 the sessions after it are unpriced as well.

#### VAL — 9. Time windows

**Passage** · `Z4`

New:

> - Gates R3 to R7 read W1 only. No run reads any part of W2 until the W3 slice has its own date range in the allow-list and the permitted range of W2 there leaves it out (ARCH §5.3). The runner's refusal of a date range that exceeds its window then keeps a W2 run out of the slice `[Z4]`.

#### VAL — 10. Promotion and prohibited shortcuts

**Passage** · `Z4`

Before:

> - your H-08 record exists: the minimum effect, its unit, and the cost scenario it applies to (§8.2);

After:

> - your H-08 record exists: the minimum effect, its unit, and the cost scenario it applies to, with the items of §8.2 step 6 `[Z4]` (§8.2);

### A.3 `FINAL_ARCHITECTURE_AND_THREAT_MODEL.md` (ARCH)

#### ARCH — FINAL_ARCHITECTURE_AND_THREAT_MODEL.md

**Revision 6, 27 December 2026.** · `Z7`

Before:

> **Revision 6, 27 December 2026.** Corrected by `FINAL_CORRECTION_ADDENDUM_R6.md`; tags `[Q1]` to `[Q5]`. Revision 5 is kept in `revision_5_2026-12-27/`. Only §6 changed.

After:

> **Revision 6, 27 December 2026.** Corrected by `FINAL_CORRECTION_ADDENDUM_R6.md`; tags `[Q1]` to `[Q5]`. Revision 5 is kept in `revision_5_2026-12-27/`. §5.2 and §6 changed `[Z7]`.

#### ARCH — 5.2 How a manifest enters

**Passage** · `Z6`

Before:

> … file: candidate (spec ID and hash), run class, window label, date range, data snapshot hash, for Strategy B the start of the history (`history_start`, SPEC §4.5) `[Q1]`, cost model and scenario, entry level, margin scenario, output tier. It contains no code.

After:

> … file: candidate (spec ID and hash), run class, window label, date range, data snapshot hash, the start of the history (`history_start`, SPEC §4.5: Strategy B files need it for their windows, and SPEC §0.3 reads it in every run) `[Q1]`, cost model and scenario, entry level, the four declared delay parts and `λ_stop` (SPEC §2.1, SPEC §2.3), margin scenario, output tier `[Z6]`. It contains no code.

**Passage** · `Z6`

New:

> A setting that changes a rule is written in the specification file and not in the manifest, so the spec hash covers it: `window_rule`, `vol_window_rule`, `strict_undefined_action`, `lifetime_rule`, `notrade_record`, `opening_gap_record`, `pc_rule`, `paper_gap_rule`, `equity_rule` and `A_0` `[Z6]`.

#### ARCH — 5.3 The allow-list

**Passage** · `Z6`

Before:

> The runner refuses, and logs the refusal, when: the spec hash is not listed; the date range exceeds the window; a single-use window is spent; a W4 run is requested off schedule; the output tier exceeds the permitted one; the manifest has unknown fields.

After:

> The runner refuses, and logs the refusal, when: the spec hash is not listed; the date range exceeds the window; a single-use window is spent; a W4 run is requested off schedule; the output tier exceeds the permitted one; the declared delays do not satisfy the timing condition of SPEC §2.1 for the entry level `[Z6]`; the manifest has unknown fields.

#### ARCH — 6. Event ledger

**row `stop_exit_ref`** · `Z6`

Before:

> | `stop_exit_ref` | For stop exits: `resting_level`, `gap_open`, `next_bar_open_scenario` (entry fill at or beyond the stop, bars), `quote` `[C2]` `[D2]` |

After:

> | `stop_exit_ref` | For stop exits: `resting_level`, `gap_open`, `next_bar_open_scenario` (entry fill at or beyond the stop, bars), `quote` `[C2]` `[D2]`; `adverse_scenario` for `SX-adv`; `after_halt` and `delayed` for the two priced closing-order rows of SPEC §2.5 `[Z6]` |

**row `fill_class`** · `Z6`

Before:

> … priced by `SX-next` or `SX-adv`, or by a priced closing-order row of SPEC §2.5 `[D2]` `[D3]` |

After:

> … priced by `SX-next` or `SX-adv`, or by a priced closing-order row of SPEC §2.5 `[D2]` `[D3]`; `resting_order_level` for a stop or target exit priced at the order's own level, or at the bar's open when the bar opens beyond the stop; and `scheduled_close` for the scheduled exit at the last regular close. A Strategy B position change priced at the open of its entry-level bar is a proxy at a bar's open and carries `next_bar_open_proxy`. These two complete the four kinds of bar-based modelled price in SPEC §5.2 `[Z6]` |

**row `notional_at_fill`** · `Z4` `Z6`

New:

> | `notional_at_fill` | Every entry: `N` times the fill reference price, over `A`. `cap_d` limits the planned notional at the sizing price, so this figure can exceed `cap_d` (SPEC §3) `[Z4]` |
> | `observation_status` | Strategy B, for every observation a window reads or passes over: the status SPEC §4.5, §4.8 and §4.9 give it, with the cause of an absence and the source of a recovered value. The values are those named there; this row adds none `[Z6]` |

**row `flags`** · `Z2`

Before:

> … `equity_unknown`, `recovered_second_source`, `scheduled_exit_approx`, `short_restriction`, `cap_bound` `[C1]` `[C2]` `[C3]` `[D3]` `[J3]` `[K3]` `[P1]` `[P2]` `[Q1]` `[Q2]` `[Q3]` `[U2]` `[U3]` …

After:

> … `equity_unknown`, `recovered_second_source`, `scheduled_exit_approx`, `short_restriction`, `cap_bound`, `no_order_zero_size` `[Z2]` `[C1]` `[C2]` `[C3]` `[D3]` `[J3]` `[K3]` `[P1]` `[P2]` `[Q1]` `[Q2]` `[Q3]` `[U2]` `[U3]` …

**Passage** · `Z6`

New:

> `cap_bound` marks a trade whose size was set by the cap term and not by the risk term (SPEC §2.3, SPEC §2.4). `short_restriction` marks a session in which the default rule sent no short order (SPEC §2.3). `no_order_zero_size` marks a session in which a known `A` gave a share count of zero or less (SPEC §0.3). `gap_context` is recorded on every row that carries `gap_class`; a fixture asserts it only where it names it. The `idealised` sub-labels are in VAL §3, assertion 5 `[Z6]`.

#### ARCH — 7. Trial ledger and run log

**Trial ledger** · `Z4` `Z6`

Before:

> … results left the run zone, and for assistant-authored artefacts the model and session identifier.

After:

> … results left the run zone, and for assistant-authored artefacts the model and session identifier. It also holds who or what launched the run, whether its results were viewed, `lifetime_rule`, `equity_rule`, the count of unpriced sessions and the completeness class of VAL §8.5. This is the one list of fields; VAL §8.4 refers to it `[Z6]`. A run on synthetic fixtures in Phase S is not a trial and has no row (VAL §8.4) `[Z4]`.

### A.4 `FINAL_USER_DECISIONS.md` (DEC)

#### DEC — FINAL_USER_DECISIONS.md

**Final reconciliation — the eighteen decisions that are yours.** · `Z1` `Z2` `Z3` `Z4` `Z5`

Before:

> **Final reconciliation — the seventeen decisions that are yours.** Prepared 26 December 2026. Ten were issued then; H-11 to H-13 were added in revision 3 `[J4]`, H-14 in revision 4 `[K3]`, and H-15 and H-16 in revision 5 `[P1]` `[P2]`. Revision 6 rewrote H-07 and added one row each to H-03 and H-16 `[Q1]` `[Q4]` `[Q5]`. Revision 7 divided H-07 into three parts, added H-17, and added one row each to H-13 and H-16 `[U1]` `[U2]` `[U3]`. Revision 8 corrected one sentence of H-17 and added one row to it `[Y1]`.

After:

> **Final reconciliation — the eighteen decisions that are yours.** Prepared 26 December 2026. Ten were issued then; H-11 to H-13 were added in revision 3 `[J4]`, H-14 in revision 4 `[K3]`, and H-15 and H-16 in revision 5 `[P1]` `[P2]`. Revision 6 rewrote H-07 and added one row each to H-03 and H-16 `[Q1]` `[Q4]` `[Q5]`. Revision 7 divided H-07 into three parts, added H-17, and added one row each to H-13 and H-16 `[U1]` `[U2]` `[U3]`. Revision 8 corrected one sentence of H-17 and added one row to it `[Y1]`. Revision 9 added H-18, set the F-B12 confirmation under H-17 apart as its own row, and wrote into H-04, H-06 to H-08 and H-10 to H-17 what each one blocks `[Z1]` `[Z2]` `[Z3]` `[Z4]` `[Z5]`.

#### DEC — Order of consequence

**row 17** · `Z1`

Before:

> | 17 | H-17 Account equity after an unpriced session | Decides what every later session of a run is sized from, in both strategies. With H-13 it decides how much of an incomplete evaluation can be described at all. Ranked last only because it was added last; it is needed at S0 `[U3]` |

After:

> | 17 | H-17 Account equity after an unpriced session | Decides what every later session of a run is sized from, in both strategies. With H-13 it decides how much of an incomplete evaluation can be described at all. Ranked last only because it was added last; it is needed at S0 `[U3]`. The separate F-B12 confirmation sits under it and is not given by an answer to (a) or (b) `[Z1]` |

**row 18** · `Z2` `Z3`

New:

> | 18 | H-18 A missing bar after the entry in a paper file | The same consequence as H-14, for the paper files. Numbered last because it was found last; needed before R3 `[Z2]` `[Z3]` |

**row Specifications are finalised and fixtures written (gate S0)**

Before:

> | Specifications are finalised and fixtures written (gate S0) | H-06, H-07 (three parts), H-17, the structure of H-08 `[U1]` `[U2]` `[U3]` |

After:

> | Specifications are finalised and fixtures written (gate S0) | H-06, H-07 (three parts), H-17 (questions (a) and (b)), the structure of H-08 `[U1]` `[U2]` `[U3]` |

**Passage** · `Z1`

New:

> | A code-file output outside the reconciliation table is written or checked: the second output of fixture B-63 and one clause of B-55 (inside S2), the other-output clause of assertion 21 (inside S5) | The separate F-B12 confirmation under H-17, together with an answer to H-17 (a). Nothing else in S1 to S5 waits for it `[Z1]` |

**row The first run of any file on real data (gate R3)** · `Z5`

Before:

> | The first run of any file on real data (gate R3) | H-15, H-16. In Phase S each is a declared parameter and the fixtures cover every setting `[P1]` `[P2]` |

After:

> | The first run of any file on real data (gate R3) | H-13, H-15, H-16, H-18. In Phase S, H-15, H-16 and H-18 are declared parameters and the fixtures cover every defined setting; H-13 is specified at its default `[P1]` `[P2]` `[Z5]` |

**row The first `-exec` run on real data (gate R4)** · `Z5`

Before:

> | The first `-exec` run on real data (gate R4) | H-11, H-12, H-13, H-14. In Phase S each is a declared parameter and the fixtures cover every setting `[J4]` `[K3]` |

After:

> | The first `-exec` run on real data (gate R4) | H-11, H-12, H-14. In Phase S, H-11 and H-12 are declared parameters and the fixtures cover every setting; H-14 is specified at its default. H-13 moved to the R3 row `[J4]` `[K3]` `[Z5]` |

**row Any real data (gates R0 onward)** · `Z5`

Before:

> | Any real data (gates R0 onward) | H-01, H-02, H-03, H-04, H-10 |

After:

> | Any real data (gates R0 onward) | H-01, H-02, H-03, H-04, H-10. H-01 and H-10 block R0 itself. H-02 blocks R2 for Strategy A, H-03 only the full-sample B replication, and H-04 only a quote-based estimate. Each is taken with the rights answers at R0, because it decides which vendor is asked `[Z5]` |

**row Statistics and any confirmatory run (gate R7)** · `Z4`

Before:

> | Statistics and any confirmatory run (gate R7) | The H-08 numbers |

After:

> | Statistics and any confirmatory run (gate R7) | The H-08 numbers, with the test, the family and the cell of record they apply to (H-08, row added in revision 9) `[Z4]` |

#### DEC — H-01 — Data-rights route, before any download · USER DECISION

**row PA-1** · `Z7`

Before:

> | PA-1 | No real data is planned for until written answers exist |

After:

> | PA-1 | No real data is planned for until written answers exist. Not approved `[Z7]` |

#### DEC — H-02 — Primary source for Strategy A (QQQ, TQQQ; 2016 onward) · USER DECISION

**row PA-2** · `Z7`

Before:

> | PA-2 | Design assumes one-minute bars stamped at bar start, regular session, unadjusted, from a source to be named |

After:

> | PA-2 | Design assumes one-minute bars stamped at bar start, regular session, unadjusted, from a source to be named. Not approved `[Z7]` |

#### DEC — H-03 — Strategy B history · USER DECISION

**row PA-3** · `Z7`

Before:

> | PA-3 | B is planned as 2016 onward, partial |

After:

> | PA-3 | B is planned as 2016 onward, partial. Not approved `[Z7]` |

#### DEC — H-04 — Quote or trade data · USER DECISION

**row Depends on / blocks** · `Z5`

Before:

> | Depends on / blocks | H-01. Without quotes, the cost model stays an assumption and every entry price stays a proxy `[J1]` |

After:

> | Depends on / blocks | H-01. Without quotes, the cost model stays an assumption and every entry price stays a proxy `[J1]`. It blocks `EQ` and `CM-quote` only, and no gate `[Z5]` |

**row PA-4** · `Z7`

Before:

> | PA-4 | Bars only |

After:

> | PA-4 | Bars only. Not approved `[Z7]` |

#### DEC — H-05 — Broker and margin · USER DECISION

**row PA-5** · `Z7`

Before:

> | PA-5 | `M-1x` and `M-maint-ref` side by side; `M-broker-written` unset |

After:

> | PA-5 | `M-1x` and `M-maint-ref` side by side; `M-broker-written` unset. Not approved `[Z7]` |

#### DEC — H-06 — Which Strategy B signal is evaluated · NOT APPROVED

**Passage**

Before:

> ## H-06 — Which Strategy B signal is evaluated

After:

> ## H-06 — Which Strategy B signal is evaluated · NOT APPROVED

**row Depends on / blocks** · `Z5`

New:

> | Depends on / blocks | Needed at gate S0 under the gates in force. Both readings are already written as separate files, so the answer changes which files are run and changes no rule `[Z5]` |

**row PA-6** · `Z7`

Before:

> | PA-6 | Both |

After:

> | PA-6 | Both. Not approved `[Z7]` |

#### DEC — H-07 — The window rule for Strategy B when a value is missing (F-B2, F-B10, F-B11, F-BX3) · NOT APPROVED

**Passage**

Before:

> ## H-07 — The window rule for Strategy B when a value is missing · NOT APPROVED

After:

> ## H-07 — The window rule for Strategy B when a value is missing (F-B2, F-B10, F-B11, F-BX3) · NOT APPROVED

**row Depends on / blocks** · `Z5`

New:

> | Depends on / blocks | Needed at gate S0 under the gates in force. Fixture outputs exist for both settings of `window_rule`, for `V-consecutive`, and for `exit` and `hold`. `V-span` has a read table only (B-47). `V-scaled`, alternatives (2) and (3) of part (a) and alternative (3) of part (c) have none, so choosing one of them means new fixtures first `[Z5]` |

#### DEC — H-08 — Economic hurdle, cost range and horizon · USER DECISION

**row Depends on / blocks** · `Z4` `Z5`

New:

> | Depends on / blocks | The structure is needed at gate S0 under the gates in force, and changes no fixture. The numbers are needed before R7 `[Z5]` |
> | Added in revision 9 | The later record of the numbers must also name what they apply to, where no file fixes it. The window (W1) and the entry level (`E1`) are fixed already (`FINAL_VALIDATION_PROTOCOL.md` §10), and the cost scenario comes with the hurdle. Still to be named: the margin scenario, the `window_rule` setting and the account size of the cell of record; what counts as one candidate; the test for the prospective window (statistic, null value, one- or two-sided, level); how the scheduled looks share that level; and how many candidates are tested together. A hurdle stated as a Sharpe ratio uses the estimator of `FINAL_VALIDATION_PROTOCOL.md` §8.1 unless you name another. None of this is needed before R7, and none is decided here `[Z4]` |

**row PA-8** · `Z7`

Before:

> | PA-8 | No hurdle fixed; `S1` and `S2` are stress points only; looks at 1, 2, 3 years |

After:

> | PA-8 | No hurdle fixed; `S1` and `S2` are stress points only; looks at 1, 2, 3 years. Not approved `[Z7]` |

#### DEC — H-09 — Run zone · USER DECISION

**row PA-9** · `Z7`

Before:

> | PA-9 | Second standard account on the same machine |

After:

> | PA-9 | Second standard account on the same machine. Not approved `[Z7]` |

#### DEC — H-10 — Output tier, and your Claude plan · USER DECISION

**row Depends on / blocks** · `Z5`

New:

> | Depends on / blocks | Blocks R0 for any tier above O1. Does not block synthetic work `[Z5]` |

**row PA-10** · `Z7`

Before:

> | PA-10 | O1 only; plan assumed to be the least favourable case for planning |

After:

> | PA-10 | O1 only; plan assumed to be the least favourable case for planning. Not approved `[Z7]` |

#### DEC — H-11 — Order lifetime when a fill-reference bar is missing (F-AX3) · NOT APPROVED

**row Depends on / blocks** · `Z5`

New:

> | Depends on / blocks | Needed before R4. In Phase S it is the declared parameter `lifetime_rule`, with fixture outputs under `F-AX3`, `SG-reopen` and `SG-nextbar` `[Z5]` |

#### DEC — H-12 — Result of record for a verified no-trade minute · NOT APPROVED

**row Depends on / blocks** · `Z5`

New:

> | Depends on / blocks | Needed before R4. In Phase S it is the declared parameter `notrade_record`: `zero_no_fill` (the default), `nextbar_fill` (alternative a) and `unpriced` (alternative b), each with an expected output in fixture A-31 `[Z5]` |

#### DEC — H-13 — Sessions with no recorded return · NOT APPROVED

**row Depends on / blocks** · `Z4` `Z5`

New:

> | Depends on / blocks | Needed before R3, not R4 as earlier revisions said: a paper file can hold an unpriced session since revision 5, and R3 reports figures that need this rule. Specified at its default only; alternatives (b) and (c) have no fixture output `[Z5]` |
> | Added in revision 9 | A cell can be incomplete for a reason no data source repairs. A market-wide halt that begins after the 09:35:00 decision and before any print in the fill-reference minute leaves the `E1` order unobservable in every vendor's bars. Whether a halt in the sample does this is NOT VERIFIED and is checked at R2. If one does, the `E1` cell of W1 is incomplete under this default, and under the default of H-17 so is the rest of that run `[Z4]` |

#### DEC — H-14 — A missing bar while a position is open (F-AX4, F-BX1) · NOT APPROVED

**row Depends on / blocks** · `Z5`

New:

> | Depends on / blocks | Needed before R4. Specified at its default only: "stricter" and "looser" have no named setting and no fixture output. For the paper files the same question is H-18, which is needed earlier, before R3, and stands on its own `[Z5]` |

#### DEC — H-15 — How a day with a missing opening bar is recorded (F-AX5, F-BX2) · NOT APPROVED

**row Depends on / blocks** · `Z5`

New:

> | Depends on / blocks | Needed before R3. In Phase S it is the declared parameter `opening_gap_record`, with fixture outputs under both settings `[Z5]` |

#### DEC — H-16 — Strategy B's previous-session close when the bar is missing (F-B9) · NOT APPROVED

**row Depends on / blocks** · `Z5`

New:

> | Depends on / blocks | Needed before R3. In Phase S it is the declared parameter `pc_rule`, with fixture outputs under `carry_verified` and `strict` `[Z5]` |

#### DEC — H-17 — Account equity after a session with no recorded return (F-X1) · NOT APPROVED

**row Needs you** · `Z1`

Before:

> | Needs you | (a) Whether equity is unknown from the first unpriced session to the end of the run. (b) Whether a fixed-reference-equity companion analysis is registered beside each file |

After:

> | Needs you | (a) Whether equity is unknown from the first unpriced session to the end of the run. (b) Whether a fixed-reference-equity companion analysis is registered beside each file. Separately from (a) and (b): your confirmation of F-B12, which is how a code file's sessions count outside the reconciliation table. An answer to (a) or (b) does not give it `[Z1]` |

**row Depends on / blocks** · `Z1`

Before:

> … complete without it. Related to H-13, which decides how an incomplete evaluation is reported |

After:

> … complete without it. Related to H-13, which decides how an incomplete evaluation is reported. The separate F-B12 confirmation is not a condition of S0. With an answer to (a), it is needed before any code-file output outside the reconciliation table is written or checked: the second output of fixture B-63, one clause of B-55 and the other-output clause of assertion 21 (`FINAL_VALIDATION_PROTOCOL.md` §1). Until then no code file is reported as matching outside its reconciliation table `[Z1]` |

**row PA-17** · `Z1`

Before:

> | PA-17 | §0.3 as written; `fre` listed and not registered until you answer. Not approved |

After:

> | PA-17 | §0.3 as written; `fre` listed and not registered until you answer; F-B12 as written in §4.10 rule 7, used for drafting only and not confirmed `[Z1]`. Not approved |

**row Separate confirmation: F-B12** · `Z1`

New:

> | **Separate confirmation: F-B12** | **Outside the reconciliation table, should a code file's session count as unpriced when its inputs are unresolved, when the listing skips it after its first processed day, or when it is absent from the file other than by a verified market fact, with every later session of that code file a zero or unpriced under rules 3 and 4 of §0.3? A yes to question (a) or (b) is not a yes to this.** `[Z1]` |

#### DEC — H-18 — A missing bar after the entry in a paper file (F-AX6, F-BX4) · NOT APPROVED

**Passage** · `Z2` `Z3`

New:

> Added in revision 9 `[Z2]` `[Z3]`.
>
> | | |
> |---|---|
> | Research resolves | `FINAL_STRATEGY_SPEC_REGISTER.md` §2.6 gives the rule for a bar missing while a position is open, at a decision or at the scheduled exit, for the `-exec` files (H-14). §2.7 covers a paper file's opening bars. Between them, no rule said what a paper file does when a bar is missing after its entry: in the exit scan of Strategy A, at a decision or inside the VWAP sum of Strategy B, or at the last regular bar. Neither paper says. The notebooks and the public listings read the rows present, so a missing bar counts as a minute in which no stop, target or signal was reached |
> | Needs you | Whether a paper file treats such a bar by cause, as the `-exec` files do under H-14 |
> | Recommended default | `paper_gap_rule = as_exec`: the §2.6 tables apply to a paper file. A price from a bar that exists is the paper file's own; a price or an order outcome that §2.5 or §2.6 supplies for a missing bar is used as given there. A row applies only to a file that reads what is missing, so `B0-paper` is unaffected by a bar that is only a VWAP input. A verified halt or a verified no-trade minute carries the position, or the decision price. A data gap leaves the session with no recorded return, after a recovery attempt. The rule is the text of the §2.6 tables as they stand in revision 9. It does not wait for H-14, which is needed later, at R4, and a later answer to H-14 changes the paper files only if you say so |
> | Alternatives | (1) Read the rows present, as the notebooks and listings do. It gives a figure for every session, and it infers that nothing was reached in the missing minute, which is the inference H-14 exists to prevent. The notebook and code files already do this and stay as they are. (2) Any bar missing after the entry leaves the session unpriced, whatever the cause. Simpler, and it discards sessions on which the evidence shows nothing traded. Neither is registered and neither has a fixture output |
> | Consequence of the default | With H-13, one unrecovered data gap after a paper file's entry makes that file's evaluation incomplete, as for the `-exec` files. The paper files are the replication baseline at R3, so a replication figure may be unavailable for a window that holds such a gap |
> | Depends on / blocks | Needed before R3. In Phase S it is the declared parameter `paper_gap_rule`, with one defined setting and fixtures A-51 and B-64. Related to H-13 and H-14 |
> | PA-18 | `as_exec`. Not approved |
> | **Question** | **Should a paper file treat a bar missing after its entry by cause, as the `-exec` files do: the position or the decision price carried through a verified halt or no-trade minute, and no recorded return across a data gap?** |

#### DEC — Not decisions — settled unless you object

**Passage** · `Z2` `Z3`

Before:

> … (H-07) `[Q1]`. Nor is the rule for account equity after an unpriced session (H-17) `[U3]`.

After:

> … (H-07) `[Q1]`. Nor is the rule for account equity after an unpriced session (H-17) `[U3]`. Nor is a bar missing after the entry in a paper file (H-18) `[Z2]` `[Z3]`.

**Passage** · `Z2` `Z3` `Z4` `Z5`

New:

> - A share count of zero or less sends no order: zero return, logged `no_order_zero_size`. That covers an equity of zero or less. No margin call or added capital is modelled `[Z2]`.
> - A short-sale restriction counts for a session only if it could be known at the decision `[Z2]`.
> - Paper files keep a fill at the bar's open when a bar opens beyond the stop or the target (F-A5, F-A7), on the basis of both notebooks. The ORB paper's sentence that losses were capped at −1R is recorded beside them as unresolved, and the R3 reconciliation counts the exits it affects `[Z2]`.
> - `B1-code` is two files, one for each public listing, as `B2-code` already is. Nothing is chosen between the listings `[Z3]`.
> - A code file treats a dividend amount missing from the record as zero, as both listings do, and the session's inputs are then `unresolved`. How such a session counts outside the reconciliation table is not settled here: that is rule 4 of §4.10, pending H-07 part (a) `[Z3]`.
> - H-13 is needed before R3, where earlier revisions said R4. Its status is unchanged `[Z5]`.
> - The reported Sharpe ratio is the mean daily net return over its sample standard deviation, times √252, with a zero risk-free rate. A source's own figure is shown beside it in a reconciliation (`FINAL_VALIDATION_PROTOCOL.md` §8.1) `[Z4]`.
> - A run on synthetic fixtures is not a trial `[Z4]`.

### A.5 `FINAL_PREIMPLEMENTATION_CHECKLIST.md` (CHECK)

#### CHECK — Stage 0 — Review of this package

**row 0.1** · `Z7`

Before:

> | 0.1 | Send the eight `FINAL_` files for external review | You | — |

After:

> | 0.1 | Send the package for external review: `FINAL_RECONCILIATION_REPORT.md`, the latest correction addendum and `FINAL_SUPPORTING_FILES_COMBINED.md`, which holds the seven supporting files `[Z7]` | You | — |

#### CHECK — Stage 1 — Decisions that unblock synthetic work `[C4]`

**row 1.7** · `Z1`

Before:

> | 1.7 | Answer H-17 (account equity after a session with no recorded return; whether the fixed-reference companion is registered) `[U3]` | You | — |

After:

> | 1.7 | Answer H-17, questions (a) and (b): account equity after a session with no recorded return; whether the fixed-reference companion is registered `[U3]`. An answer here does not give the F-B12 confirmation, which is item 1.8 `[Z1]` | You | — |

**row 1.8** · `Z1`

New:

> | 1.8 | Give or withhold the separate F-B12 confirmation under H-17: how a code file's sessions count outside the reconciliation table. A yes to H-17 (a) or (b) does not give it. It is not a condition of S0. It is needed for item 3.3 to write the second output of fixture B-63 and one clause of B-55, and for item 3.6 to check the other-output clause of assertion 21 (VAL §1) `[Z1]` | You | — |
> | 1.9 | Record the F-B12 answer in the same decisions file `[Z1]` | Assistant | 1.8 |

#### CHECK — Stage 2 — Letters you may send in parallel (no data, no purchase)

**row 2.9** · `Z5`

New:

> | 2.9 | Identify the official exchange calendar, with early closes, for every year of the sample, and read its terms (SPEC §6 item 17) `[Z5]` | Assistant, reading public pages | — |
> | 2.10 | Identify the source of the SPY dividend record (SPEC §4.8) and of the official record of market-wide halts (SPEC §6 item 25), and read their terms `[Z5]` | Assistant, reading public pages | — |

#### CHECK — Stage 3 — Possible with no market data at all (Phase S)

**row 3.3** · `Z1`

Before:

> | 3.3 | Author synthetic fixtures and expected outputs from the spec text | S2 | A session that will not write the engine | 3.1 |

After:

> | 3.3 | Author synthetic fixtures and expected outputs from the spec text | S2 | A session that will not write the engine | 3.1; for the second output of B-63 and one clause of B-55 also 1.9 `[Z1]` |

**row 3.4** · `Z5`

Before:

> | 3.4 | Build the engine against the fixtures | S3 | Main session | 3.1, your go-ahead to write code |

After:

> | 3.4 | Build the engine against the fixtures | S3 | Main session | 3.1, your go-ahead to write code; 3.3 before the gate can pass `[Z5]` |

**row 3.5** · `Z5`

Before:

> | 3.5 | Build the independent implementation from spec text only | S4 | Independent implementer, blind | 3.1, your go-ahead |

After:

> | 3.5 | Build the independent implementation from spec text only | S4 | Independent implementer, blind | 3.1, your go-ahead; 3.3 before the gate can pass `[Z5]` |

**row 3.6** · `Z1`

Before:

> | 3.6 | Run the causality tests on synthetic data | S5 | Main session | 3.4 |

After:

> | 3.6 | Run the causality tests on synthetic data | S5 | Main session | 3.4; for the other-output clause of assertion 21 also 1.9 `[Z1]` |

**Passage** · `Z1`

Before:

> … fixture set (3.3), of both engines (3.4, 3.5) and of the causality assertions (3.6) `[U3]`.

After:

> … fixture set (3.3), of both engines (3.4, 3.5) and of the causality assertions (3.6) `[U3]`. H-17 here means questions (a) and (b). The separate F-B12 confirmation (items 1.8 and 1.9) holds up only the code-file outputs outside the reconciliation table: the second output of fixture B-63, one clause of B-55 and the other-output clause of assertion 21 (VAL §1). A yes to (a) or (b) does not release them `[Z1]`.

**Passage** · `Z5`

New:

> A proposal to let a parameterised synthetic prototype begin before item 1.5 is in `FINAL_CORRECTION_ADDENDUM_R9.md` §8. It is not in force, and the tables here are unchanged by it `[Z5]`.

#### CHECK — Stage 4 — Blocked by written answers or by your decisions

**row 4.9** · `Z5`

Before:

> | 4.9 | Answer H-11, H-12, H-13 and H-14: order lifetime, the no-trade minute, sessions with no recorded return, a missing bar in an open position. Until then each is a declared parameter and none is approved `[J4]` `[K3]` | — | You |

After:

> | 4.9 | Answer H-11, H-12 and H-14: order lifetime, the no-trade minute, a missing bar in an open position. Until then H-11 and H-12 are declared parameters, H-14 is specified at its default, and none is approved `[Z5]` `[J4]` `[K3]` | — | You |

**row 4.10** · `Z5`

Before:

> | 4.10 | Answer H-15 and H-16: how a day with a missing opening bar is recorded, and Strategy B's previous-session close. Until then each is a declared parameter and neither is approved `[P1]` `[P2]` | — | You |

After:

> | 4.10 | Answer H-13, H-15, H-16 and H-18: sessions with no recorded return, how a day with a missing opening bar is recorded, Strategy B's previous-session close, and a bar missing after the entry in a paper file. Until then H-15, H-16 and H-18 are declared parameters, H-13 is specified at its default, and none is approved `[Z5]` `[P1]` `[P2]` | — | You |

#### CHECK — Stage 5 — Real data, inside the run zone only (Phase R)

**row 5.2** · `Z5`

Before:

> | 5.2 | Ingest; data contract; bar-convention proof; halt records and gap classes (SPEC §2.5); quality audit; a recovery attempt from the second source for every `G-data` gap in a regular session, the 16 warm-up sessions of Strategy B included `[D3]` `[J3]` `[K3]` `[Q4]` | R2 | 5.1, 2.8 |

After:

> | 5.2 | Ingest; data contract; bar-convention proof; halt records and gap classes (SPEC §2.5); quality audit; a recovery attempt from the second source for every `G-data` gap in a regular session, the 16 warm-up sessions of Strategy B included `[D3]` `[J3]` `[K3]` `[Q4]` | R2 | 5.1, 2.8, 2.9, 2.10 `[Z5]` |

**row 5.4** · `Z5`

Before:

> | 5.4 | Cost and execution stress on W1. Bar-level entry prices are proxies, not fills `[J1]` | R4 | 5.3, 4.9 |

After:

> | 5.4 | Cost and execution stress on W1. Bar-level entry prices are proxies, not fills `[J1]` | R4 | 5.3, 4.6, 4.7, 4.9 `[Z5]` |

**row 5.5** · `Z4`

Before:

> | 5.5 | **Set the H-08 numbers** (hurdle, cost range, horizon). The hurdle is also the promotion bar in VAL §10 `[D4]` | — | 5.4, You |

After:

> | 5.5 | **Set the H-08 numbers** (hurdle, cost range, horizon, and the items of VAL §8.2 step 6 `[Z4]`). The hurdle is also the promotion bar in VAL §10 `[D4]` | — | 5.4, You |

**row 5.6** · `Z5`

Before:

> | 5.6 | Neighbourhood, breakdowns, statistics and the power statement | R5–R7 | 5.5 |

After:

> | 5.6 | Neighbourhood, breakdowns, statistics and the power statement | R5–R7 | 5.4 for R5 and R6; 5.5 for R7 `[Z5]` |

### A.6 `FINAL_RECONCILIATION_REPORT.md` (REPORT)

#### REPORT — 1. Verdict

**Revision 9 `[Z5]`.** · `Z1` `Z5`

New:

> **Revision 9 `[Z5]`.** The verdict above stands under the gates in force. An audit of the whole package (`FINAL_CORRECTION_ADDENDUM_R9.md`) found no defect that prevents a parameterised synthetic prototype. It proposes dividing gate S0 so that such a prototype could begin before those answers, with every open decision carried as a labelled setting and no result citable. That proposal is for your review and is not in force. There are now eighteen decisions: H-18 is new, and the F-B12 confirmation under H-17 is separate from its two questions `[Z1]`.

**row `FINAL_USER_DECISIONS.md`** · `Z1` `Z2`

Before:

> | `FINAL_USER_DECISIONS.md` | H-01 to H-17 with defaults and exact questions `[J4]` `[K3]` `[P1]` `[P2]` `[U3]`. H-07 was rewritten in revision 6 `[Q1]` and divided into three parts in revision 7 `[U1]` `[U2]` |

After:

> | `FINAL_USER_DECISIONS.md` | H-01 to H-18 with defaults and exact questions `[J4]` `[K3]` `[P1]` `[P2]` `[U3]`. H-07 was rewritten in revision 6 `[Q1]` and divided into three parts in revision 7 `[U1]` `[U2]`. Revision 8 added the F-B12 row to H-17 `[Y1]`. Revision 9 set it apart as a separate confirmation and added H-18 `[Z1]` `[Z2]` |

**row `FINAL_CORRECTION_ADDENDUM_R9.md`**

New:

> | `FINAL_CORRECTION_ADDENDUM_R9.md` | Revision 9, 28 December 2026: an audit of the whole package; the corrections it justified, with before and after; one decision sheet; a proposed division of gate S0; and a recommendation on implementation readiness |

#### REPORT — Issue 4 — Strategy A baseline against the authors' notebooks

**row Final determination** · `Z7`

Before:

> … bars by clock time; the notebooks' row-counting is kept only in the notebook specs. The paper's own bar source is unknown, so a comparison against a vendor's native five-minute bar is a reconciliation step, not a …

After:

> … bars by clock time; the notebooks' row-counting is kept only in the notebook specs. The paper names Interactive Brokers as its data source (p.6) and does not state the bar size `[Z7]`, so a comparison against a vendor's native five-minute bar is a reconciliation step, not a …

**row Your approval** · `Z7`

Before:

> | Your approval | No |

After:

> | Your approval | No for the baseline rules. A bar missing in a paper file is H-15 for the opening bars and, since revision 9, H-18 after the entry `[Z7]` |

#### REPORT — Issue 5 — Strategy B, paper against Python and MATLAB

**row Window** · `Z7`

Before:

> | Window | Previous 14 days (p.6) | 14 with a minimum of 13, then shifted one day | 14, ignoring missing values | Strict 14 in paper and executable specs |

After:

> | Window | Previous 14 days (p.6) | 14 with a minimum of 13, then shifted one day | 14, ignoring missing values | Exactly 14 observations in paper and executable specs; which sessions supply them is `window_rule` (spec register §4.5) `[Z7]` |

**row Your approval** · `Z7`

Before:

> | Your approval | H-06, H-07 |

After:

> | Your approval | H-06; H-07 (three parts); H-16; H-17 with its separate F-B12 confirmation; H-18 for the paper files `[Z7]` |

### A.7 `FINAL_CHANGELOG.md` (CL)

#### CL — FINAL_CHANGELOG.md

**Revision 9, 28 December 2026.**

New:

> - **Revision 9, 28 December 2026.** Section Z lists the corrections made after an audit of the whole package; the full text, the decision sheet and the gate proposal are in `FINAL_CORRECTION_ADDENDUM_R9.md`. Row Y1 is qualified by Z1. No rule that an earlier review accepted is reversed.

#### CL — Y. Revision 8 — code-file equity and one statistical statement, after the ninth review

**row Y1 `[Y1]`** · `Z7`

Before:

> … | Error · Review | SPEC §0.3, §4.4, §4.10, §6 item 18; VAL §2, §3, §8.5; ARCH §6; DEC H-17 |

After:

> … | Error · Review | SPEC §0.3, §4.4, §4.10, §6 item 18; VAL §2, §3, §8.5; ARCH §6; DEC H-17; REPORT §1; README `[Z7]` |

#### CL — Z. Revision 9

**section Z**

New:

> (Section Z of `FINAL_CHANGELOG.md` is new: seven rows, Z1 to Z7, and a closing paragraph. It repeats §5.1 above in changelog form and is not quoted again here.)
