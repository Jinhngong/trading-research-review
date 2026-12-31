# FINAL_USER_DECISIONS.md

**Final reconciliation — the eighteen decisions that are yours.** Prepared 26 December 2026. Ten were issued then; H-11 to H-13 were added in revision 3 `[J4]`, H-14 in revision 4 `[K3]`, and H-15 and H-16 in revision 5 `[P1]` `[P2]`. Revision 6 rewrote H-07 and added one row each to H-03 and H-16 `[Q1]` `[Q4]` `[Q5]`. Revision 7 divided H-07 into three parts, added H-17, and added one row each to H-13 and H-16 `[U1]` `[U2]` `[U3]`. Revision 8 corrected one sentence of H-17 and added one row to it `[Y1]`. Revision 9 added H-18, set the F-B12 confirmation under H-17 apart as its own row, and wrote into H-04, H-06 to H-08 and H-10 to H-17 what each one blocks `[Z1]` `[Z2]` `[Z3]` `[Z4]` `[Z5]`. Revision 10 recorded your two approvals G-1 and G-2, which are not H-numbered, and changed no decision `[AA1]`.

No H-numbered decision in this file is approved. The only approvals on record are G-1 and G-2, given on 28 December 2026 and set out under "Approvals on record" below. They answer none of H-01 to H-18 and do not give the F-B12 confirmation `[AA1]`. Each decision has a recommended default and a **provisional planning assumption** (PA) used only so the architecture and specifications can be drafted. A PA is not your approval and is replaced by your answer.

Items marked **USER DECISION** depend on your budget, broker, account, risk tolerance or Claude plan. I have not inferred any of them.

Names used here (`E0`, `E1`, `S1`, `S2`, `M-1x`, `M-maint-ref`, `M-broker-written`, `W-substitute`, `W-strict`, `V-consecutive`, tiers O1–O3) are defined in `FINAL_STRATEGY_SPEC_REGISTER.md` and `FINAL_ARCHITECTURE_AND_THREAT_MODEL.md`.

**Revision 1, 27 December 2026.** Corrected by `FINAL_CORRECTION_ADDENDUM.md`. Changed passages carry a tag from `[C1]` to `[C5]`. The text as issued on 26 December is kept in `as_issued_2026-12-26/`.

**Revision 2, 27 December 2026.** Corrected by `FINAL_CORRECTION_ADDENDUM_R2.md`; tags `[D1]` to `[D4]`. Revision 1 is kept in `revision_1_2026-12-27/`.

**Revision 3, 27 December 2026.** Corrected by `FINAL_CORRECTION_ADDENDUM_R3.md`; tags `[J1]` to `[J4]`. Revision 2 is kept in `revision_2_2026-12-27/`.

**Revision 4, 27 December 2026.** Corrected by `FINAL_CORRECTION_ADDENDUM_R4.md`; tags `[K1]` to `[K4]`. Revision 3 is kept in `revision_3_2026-12-27/`.

**Revision 5, 27 December 2026.** Corrected by `FINAL_CORRECTION_ADDENDUM_R5.md`; tags `[P1]` and `[P2]`. Revision 4 is kept in `revision_4_2026-12-27/`.

**Revision 6, 27 December 2026.** Corrected by `FINAL_CORRECTION_ADDENDUM_R6.md`; tags `[Q1]` to `[Q5]`. Revision 5 is kept in `revision_5_2026-12-27/`.

**Revision 7, 27 December 2026.** Corrected by `FINAL_CORRECTION_ADDENDUM_R7.md`; tags `[U1]` to `[U4]`. Revision 6 is kept in `revision_6_2026-12-27/`.

**Revision 8, 27 December 2026.** Corrected by `FINAL_CORRECTION_ADDENDUM_R8.md`; tags `[Y1]` and `[Y2]`. Revision 7 is kept in `revision_7_2026-12-27/`.

**Revision 9, 28 December 2026.** Corrected by `FINAL_CORRECTION_ADDENDUM_R9.md` after an audit of the whole package; tags `[Z1]` to `[Z5]` and `[Z7]`. Revision 8 is kept in `revision_8_2026-12-27/`.

**Revision 10, 28 December 2026.** Changed by `FINAL_CORRECTION_ADDENDUM_R10.md`, which records your approvals G-1 and G-2 and puts into force the gate structure they accept; tags `[AA1]` and `[AA2]`. No trading rule, fixture output or decision status changed. Revision 9 is kept in `revision_9_2026-12-28/`.

**Revision 10.1, 29 December 2026.** Changed by `FINAL_CORRECTION_ADDENDUM_R10_1.md`, after a review of what the synthetic prototype showed; tags `[AB1]` and `[AB2]`. No trading rule and no decision status changed, and nothing is approved. Revision 10 is kept in `revision_10_2026-12-28/`.

**Revision 10.1.1, 30 December 2026.** Changed by `FINAL_CORRECTION_ADDENDUM_R10_1_1.md`, after your review of the published revision 10.1; tag `[AC1]`. No trading rule and no decision status changed, and nothing is approved. Revision 10.1 is kept in `revision_10_1_2026-12-29/`.

**Revision 10.1.3, 31 December 2026.** Changed by `FINAL_CORRECTION_ADDENDUM_R10_1_3.md`, after the audit of specification version 0.6.2 (`08_independent_audit_v0.6.2/`) and your words "Make the corrections"; tags `[AD1]` to `[AD3]`. No trading rule and no decision status changed, and nothing is approved. Revision 10.1.1 is kept in `revision_10_1_1_2026-12-30/`. Revision 10.1.2 changed the prototype folder only.

---

## Approvals on record `[AA1]`

Two approvals were given on 28 December 2026. They are not H-numbered. They were asked as G-1 and G-2 in `FINAL_CORRECTION_ADDENDUM_R9.md` §7.0.

| ID | Question asked | Your answer, word for word | Status |
|---|---|---|---|
| G-1 | Do you give the go-ahead to write synthetic-only project code: specification files, fixture files, the engine and the independent implementation? | "G-1: YES. I authorise synthetic-only project development, including versioned specification files, synthetic fixture files, the primary engine, the independent implementation and causality tests." | APPROVED, 28 December 2026 |
| G-2 | Do you accept the division of gate S0 proposed in section 8, so that the prototype can start before the decisions of group 1 are answered? | "G-2: YES. I accept the proposed division of gate S0 in R9 §8, allowing parameterised synthetic development to begin with provisional configurations." | APPROVED, 28 December 2026 |

Conditions you attached, word for word:
- "All unresolved decisions must remain explicitly labelled. Unapproved alternatives must not be represented as registered strategies. Synthetic outputs are not research results."
- "No real market data, vendor downloads, broker connections, purchases, paper orders or live orders are authorised by these approvals."

What the approvals cover, and what they do not:
- G-1 authorises synthetic-only project development. It names five kinds of artefact, and they are those of gates S1 to S5 (`FINAL_VALIDATION_PROTOCOL.md` §1): versioned specification files, synthetic fixture files, the primary engine, the independent implementation and the causality tests.
- The run-zone prototype (S6) is not among the five, and it needs H-09, which is unanswered. Nothing is built for it yet.
- G-2 puts the gate structure of `FINAL_CORRECTION_ADDENDUM_R9.md` §8.3 into force `[AA2]`: S0 becomes "Prototype configuration recorded", and gates F0 and F1 stand before R3.
- Neither approval answers any of H-01 to H-18, gives the F-B12 confirmation, registers a hypothesis or a sensitivity, or passes a gate by itself. S0 passes when the configuration register has been written and you have reviewed it. You reviewed it on 28 December 2026, in the words "Reviewed, pass S0". That review passes S0 and approves none of the fifteen settings in the register.
- The dated record is `07_synthetic_prototype/S0_RECORD_2026-12-28.md`. The configuration register is `07_synthetic_prototype/CONFIGURATION_REGISTER.md`.
- G-1 and G-2 here are the two approvals of `FINAL_CORRECTION_ADDENDUM_R9.md` §7.0. They are not the High package's gates "G-1 to G11" named in row F5 of `FINAL_CHANGELOG.md`.

## Order of consequence

| Rank | Decision | Why it ranks here |
|---|---|---|
| 1 | H-01 Data rights | Blocks every real-data step |
| 2 | H-09 Run zone | Blocks the run-zone prototype (S6) and every real-data step; cheap to settle now `[C4]` |
| 3 | H-10 Output tier and your Claude plan | Determines what the assistant may ever see |
| 4 | H-05 Broker and margin | Decides whether any result can be called achievable |
| 5 | H-08 Economic hurdle, costs, horizon | Decides what "worth continuing" means; must precede evaluation |
| 6 | H-03 Strategy B history | Decides whether Table 3 of the SPY paper can be reconciled at all |
| 7 | H-02 Strategy A source | Follows from H-01 |
| 8 | H-04 Quote data | Decides whether any result can rest on a quote-based execution estimate instead of a bar proxy `[K2]` |
| 9 | H-06 Strategy B signal | One extra trial against an unforced choice |
| 10 | H-07 Window rule for Strategy B | With H-13 to H-16 it decides how often a Strategy B evaluation is incomplete. It must be fixed before the first B fixture is written `[Q1]` |
| 11 | H-13 Sessions with no recorded return | Decides when a result may be shown as a headline at all `[J4]` |
| 12 | H-11 Order lifetime | Changes results only on sessions with a missing fill-reference bar `[J4]` |
| 13 | H-12 No-trade minute | Expected to affect very few sessions, possibly none `[J4]` |
| 14 | H-14 Missing bar in an open position | Ranks with H-13 in consequence: together they decide how often an evaluation is incomplete. Numbered late because it was added late `[K3]` |
| 15 | H-15 Missing opening bar | Same consequence as H-14, on the opening bars of every session `[P2]` |
| 16 | H-16 Previous-session close | Strategy B only. Affects the session after a missing or invalid last bar `[P1]` |
| 17 | H-17 Account equity after an unpriced session | Decides what every later session of a run is sized from, in both strategies. With H-13 it decides how much of an incomplete evaluation can be described at all. Ranked last only because it was added last; it is needed at F0, and was needed at S0 until revision 9 `[U3]` `[AA2]`. The separate F-B12 confirmation sits under it and is not given by an answer to (a) or (b) `[Z1]` |
| 18 | H-18 A missing bar after the entry in a paper file | The same consequence as H-14, for the paper files. Numbered last because it was found last; needed before R3 `[Z2]` `[Z3]` |

When each decision is needed `[C4]`:

| Needed before | Decisions |
|---|---|
| The synthetic prototype starts (gate S0) | No H-numbered decision. Your approvals G-1 and G-2, given on 28 December 2026, and the configuration register reviewed by you `[AA1]` `[AA2]` |
| The research specification is frozen (gates F0 and F1, before R3) | H-06, H-07 (three parts), H-17 (questions (a) and (b)), the structure of H-08 `[U1]` `[U2]` `[U3]`. Until revision 9 these four were needed at S0. F0 also needs H-13, H-15, H-16, H-18 and the F-B12 confirmation, which the rows below name as well `[AA2]`, and H-11 and H-12 for `B0-paper`, `B1-paper` and `B2-paper` `[AD3]` |
| The same gates, for the points found while the prototype was built `[AB1]` | F0: IC-71, IC-72, IC-73, and case 7a of IC-83 and IC-91 for the paper files. Second step of F1: IC-17, IC-74, IC-75, IC-93, IC-83 and IC-91 for the `-exec` files, and IC-83 for the extended lifetimes. They are listed after H-18. For `B0-paper`, `B1-paper` and `B2-paper`, IC-75 and cases 7b and 7c of IC-83 move to F0 if you choose a longer order lifetime or a next-bar price there `[AD3]`. Of the two further questions after them, `SSR` is needed at the second step of F1 and `R2-GAP` before gate R2 `[AD2]` `[AD3]` |
| A code-file output outside the reconciliation table is written or checked: the second output of fixture B-63 and one clause of B-55 (inside S2), the other-output clause of assertion 21 (inside S5) | The separate F-B12 confirmation under H-17, together with an answer to H-17 (a). Nothing else in S1 to S5 waits for it `[Z1]` |
| The run zone is built (gate S6, then R1) | H-09 |
| The first run of any file on real data (gate R3) | H-13, H-15, H-16, H-18; and H-11 and H-12 for the three Strategy B paper files `[AD3]`. In Phase S, H-15, H-16 and H-18 are declared parameters and the fixtures cover every defined setting; H-13 is specified at its default `[P1]` `[P2]` `[Z5]` |
| The cost and margin grid is fixed (gate R4), and before any result is called achievable | H-05. Until then the two reference scenarios run side by side with no broker named |
| The first `-exec` run on real data (gate R4) | H-11 and H-12 for the `-exec` files, and H-14 `[AD3]`. In Phase S, H-11 and H-12 are declared parameters and the fixtures cover every setting; H-14 is specified at its default. H-13 moved to the R3 row `[J4]` `[K3]` `[Z5]` |
| Any real data (gates R0 onward) | H-01, H-02, H-03, H-04, H-10. H-01 and H-10 block R0 itself. H-02 blocks R2 for Strategy A, H-03 only the full-sample B replication, and H-04 only a quote-based estimate. Each is taken with the rights answers at R0, because it decides which vendor is asked `[Z5]` |
| Statistics and any confirmatory run (gate R7) | The H-08 numbers, with the test, the family and the cell of record they apply to (H-08, row added in revision 9) `[Z4]` |

---

## H-01 — Data-rights route, before any download · USER DECISION

| | |
|---|---|
| Research resolves | What each vendor's public terms say (see `FINAL_DATA_AND_LICENCE_DECISION.md`). It cannot resolve which Alpaca agreement governs a data-only or paper-only login, or how any vendor treats outputs shown to an AI assistant |
| Needs you | Whether you are willing to write to vendors and wait; whether you have university or employer access to a research database |
| Recommended default | No download from any source until its rights are confirmed in writing for: raw bars, derived features, trade lists with and without prices, daily returns, equity curves, AI-assisted processing, retention, deletion, and use on a second account or machine. You send the questions; I do not contact vendors |
| Alternatives | (b) Rely on my reading of public terms: faster, and risks breaching a clause I read wrongly. (c) Use only a source whose licence text already permits AI tools and permanent retention: avoids waiting, costs money, and leaves provenance open |
| Depends on / blocks | Blocks gates R0 onward. Does not block synthetic work |
| PA-1 | No real data is planned for until written answers exist. Not approved `[Z7]` |
| **Question** | **Will you send the prepared written questions to Alpaca and to one archive vendor and wait for answers before any download? And do you have access to WRDS or a similar research database through a university or employer?** |

## H-02 — Primary source for Strategy A (QQQ, TQQQ; 2016 onward) · USER DECISION

| | |
|---|---|
| Research resolves | Coverage, bar conventions and published terms per vendor |
| Needs you | Budget; tolerance for a deletion duty; H-01 outcome |
| Recommended default | The free Alpaca route **only if** its written answer permits your intended use; cross-checked against a second, independently sourced vendor on an overlapping period. No source is recommended for purchase at this point |
| Alternatives | A one-off archive purchase: most permissive published licence, upstream source not documented, so not acceptable as the only source. A monthly subscription with full history: quotes available, nothing retained after cancelling |
| Depends on / blocks | H-01. Blocks R2 for Strategy A |
| Added in revision 10.1.3 `[AD1]` | The free second source of the data plan (`FINAL_DATA_AND_LICENCE_DECISION.md` §3.2) reaches back two years from the day of the request, so to about December 2024. The first window of Strategy A ends on 17 February 2023. That source therefore covers no session of it and cannot repair a gap there. On the free route, a missing bar that a file needs stays missing |
| PA-2 | Design assumes one-minute bars stamped at bar start, regular session, unadjusted, from a source to be named. Not approved `[Z7]` |
| **Question** | **If Alpaca's written answer is acceptable, do you accept it as the primary source for Strategy A? If it is not, do you want to consider a paid source, and up to what amount?** |

## H-03 — Strategy B history · USER DECISION

| | |
|---|---|
| Research resolves | No free source reaching 2007 was found in the sources reviewed. The paper's sample is May 2007 to April 2024 |
| Needs you | Whether a partial replication is acceptable; budget for the optional 2007–2015 path |
| Recommended default | Start with the cost-free path: SPY from 2016 onward, every result labelled **partial replication**. Defer any purchase for 2007–2015 until provenance, history, adjustment and licence are documented in writing |
| Alternatives | Buy an archive now: gives the full sample, resting on one vendor of undocumented provenance. Institutional access, if you have it: best provenance, governed by the institution's terms |
| Consequences of the default | About half of the paper's sample, including 2008, is untested. Table 3 cannot be reconciled; only the 2016–2024 portion can be compared |
| Depends on / blocks | H-01. Blocks the full-sample B replication only |
| Added in revision 6 | A full-sample run needs SPY bars from Monday 9 April 2007, which is 16 sessions before 1 May 2007, not 14. The calculation is in `FINAL_DATA_AND_LICENCE_DECISION.md` §2 `[Q4]` |
| Added in revision 10.1.3 `[AD1]` | The free second source of the data plan (`FINAL_DATA_AND_LICENCE_DECISION.md` §3.2) reaches back two years from the day of the request, so to about December 2024. The first window of Strategy B ends in April 2024, so that source covers no session of it either. One table of the paper does fit a start in 2016: the monthly returns on its p.31, for `B2` only and with a limit (`FINAL_STRATEGY_SPEC_REGISTER.md` §4.7) |
| PA-3 | B is planned as 2016 onward, partial. Not approved `[Z7]` |
| **Question** | **Is a 2016-onward partial replication of Strategy B acceptable as the starting point, with the 2007–2015 history deferred?** |

## H-04 — Quote or trade data · USER DECISION

| | |
|---|---|
| Research resolves | With bars only, the entry is represented by two reference prices: `E0` (idealised) and `E1` (a next-bar-open proxy). Neither is a fill, and the real fill need not lie between them. No bar-only result is an executable estimate `[J1]` |
| Needs you | Whether that limitation is acceptable for a first pass; budget if not |
| Recommended default | Bars only for the first pass, with the limitation sentence attached to every result. Revisit only for a candidate that survives the cost grid at `E1` |
| Alternatives | Licensed historical quotes for the decision windows: allows the quote-based fill model (`EQ`, `CM-quote`), a simulated execution estimate that is better than a bar proxy and is still not an observed fill `[K2]`; costs money and usually carries a deletion duty |
| Depends on / blocks | H-01. Without quotes, the cost model stays an assumption and every entry price stays a proxy `[J1]`. It blocks `EQ` and `CM-quote` only, and no gate `[Z5]` |
| PA-4 | Bars only. Not approved `[Z7]` |
| **Question** | **Do you accept bars-only for the first pass, knowing no result will be called executable?** |

## H-05 — Broker and margin · USER DECISION

| | |
|---|---|
| Research resolves | What the FINRA rule and Regulation T say; that the 4.00×, 3.33×, 1.33× and 1.11× figures are maintenance-only reference ratios, not buying power and not caps (`FINAL_RECONCILIATION_REPORT.md`, issue 1) |
| Needs you | Which broker, which legal entity of that broker, which account type, and your country of residence as the broker treats it. I have assumed none of these. US rules should not be presumed to apply to an account carried by a non-US entity |
| Recommended default | Report executable results under `M-1x` and `M-maint-ref` side by side. Select no multiplier. Call nothing broker-feasible until `M-broker-written` exists |
| Alternatives | Name a broker now and obtain its schedule: the only route to a feasible figure. `M-1x` only: simplest; removes leverage from the question |
| Depends on / blocks | Blocks any statement that a result is achievable. Needed before the grid is fixed at R4. Does not block replication, and is not needed for any Phase S gate `[C4]` |
| PA-5 | `M-1x` and `M-maint-ref` side by side; `M-broker-written` unset. Not approved `[Z7]` |
| Not part of this decision `[AB2]` | `M-paper`, the cap of 4 in the paper files. It is a figure of the source, fixed in those files, and no executable file can select it (SPEC §3) |
| **Question** | **Do you have a broker and account type in mind? If yes, which broker entity and account type, so the written margin questions can be addressed to it? If no, do you accept the two reference scenarios side by side with no feasibility claim?** |

## H-06 — Which Strategy B signal is evaluated · NOT APPROVED

| | |
|---|---|
| Research resolves | The paper text enters on the band alone; all public code also requires price beyond VWAP. Both are fully specified (`B1-exec.text`, `B1-exec.code`). One figure of the paper bears on the choice `[AD1]`. In Figure 5(b) (p.13; 20 January 2022, 13:30) the price is above the upper band and below VWAP, and no new order is shown. That fits the code and not the paper's words (pp.9, 36). It is one day, and the paper does not explain it (`FINAL_STRATEGY_SPEC_REGISTER.md` §4.2) |
| Needs you | Only whether to spend one extra trial |
| Recommended default | Both, as two registered candidates, both reported. Neither is chosen by result |
| Alternatives | One only: saves a trial. The evidence now on record points both ways: the words of the paper to `.text`, its Figure 5(b) and both listings to `.code` `[AD1]`. A third reading fits the words and the figure and is in neither listing: after a stop-out, no new entry on that side until the price has been back inside the Noise Area. It is unregistered, it is not built, and it has no fixture. Choosing it means a new rule and new fixtures first `[AD1]` |
| Depends on / blocks | Needed at gate F0. Until revision 9 it was needed at S0 `[AA2]`. Both readings are already written as separate files, so the answer changes which files are run and changes no rule `[Z5]` |
| PA-6 | Both. Not approved `[Z7]` |
| **Question** | **Evaluate both readings of the Strategy B signal as two registered candidates?** |

## H-07 — The window rule for Strategy B when a value is missing (F-B2, F-B10, F-B11, F-BX3) · NOT APPROVED

Three parts, each answered on its own `[U1]` `[U2]`. None is approved.

| | |
|---|---|
| Research resolves | The paper says "previous 14 days" and gives no rule for a missing value (p.6). The public code keeps no calendar: it takes the next older row whatever the reason a bar is absent, and records nothing (read again 27 December 2026). `FINAL_STRATEGY_SPEC_REGISTER.md` §4.5, §4.9 and §4.10 give a rule for the band window, for the `B2` daily-volatility window and for the code files `[Q1]` `[Q2]` `[Q3]`. Revision 7 looked again at two points. The paper's volatility formula has one return for each day and gives no rule for a session without a close (p.15); the code forms a return across an absent day only because it keeps no calendar. And no source says what a file does with an open position when its band cannot be formed |
| Needs you | (a) The band window: which setting is the default in the paper and executable files; whether an unrecovered data gap in a window leaves the session with no recorded return; whether a code file's literal result may count toward a complete evaluation when it passed over such a gap. (b) The `B2` volatility window: whether each of its 14 returns must cover exactly one session. (c) Under `W-strict` only: what happens to an open position at a decision whose band cannot be formed |
| Recommended default, part (a) | `W-substitute` for the band window, limited to verified market facts: an early close, a verified halt, a verified no-trade minute. Each is passed over, flagged, with the source dates recorded. `W-strict` is reported beside it as the pre-declared sensitivity. A data gap, an unclassified gap or an invalid price in either window is never passed over. After a recovery attempt the session has no recorded return, except a `B2` session whose volatility alone is unresolved and in which no position is opened. Code files keep the code's literal behaviour; a session whose literal inputs include such a gap counts as unpriced. A session whose window would need data from before the declared start of the history is a warm-up session, outside the evaluated sample |
| Recommended default, part (b) | `V-consecutive`: the 15 calendar sessions immediately before the session, 14 returns, each between two consecutive sessions. A close absent on verified evidence makes the volatility undefined by rule: no `B2` trade that session, zero return. A close missing by data gap makes it unknown, as in part (a). No session is passed over in this window `[U1]` |
| Recommended default, part (c) | `exit`: the open position is closed by an ordinary closing order at that decision and nothing is opened. It applies to the `W-strict` sensitivity only. The result of record is not affected, because `W-substitute` never leaves a band undefined by a market fact `[U2]` |
| Alternatives, part (a) | (1) `W-strict` as the default: closer to a literal reading of "previous 14 days". After every early close it then has no band at the five decisions from 13:30 on, for 14 sessions, and the trade list moves away from what the authors' code does. What the file does at those decisions is part (c). (2) Pass over data gaps in every file, as the code does: gives a figure for every session, hides the gap, and contradicts the defaults of H-13 and H-15. Not recommended. (3) Give a verified halt or no-trade minute in the window a carried price: consistent with §2.6, but it matches neither the code nor a literal reading. Not registered |
| Alternatives, part (b) | (1) `V-span`, the revision 6 text: pass over a session with no close and use the return across it, unadjusted. It keeps the file trading, and it enters a return that covers two sessions among returns that cover one. It is what the code's arithmetic does on a file that lacks a day. (2) `V-scaled`: the same, with that return divided by the square root of the sessions it covers. It needs an assumption the paper does not make and is no longer the paper's formula. (3) Either of these as a registered sensitivity beside the default. Each is one more trial |
| Alternatives, part (c) | (1) `hold`: no order at that decision, no stop check, and the position stays until the next decision that has a band or until the close. It keeps exposure through decisions at which the paper's stop would have been checked. (2) Run `exit` and `hold` as two `W-strict` sensitivities. One more trial for each B file. (3) Close only when price is beyond VWAP, otherwise hold. Defined for `B1-paper` only; not registered |
| Consequence of the defaults | One unrecovered gap at a decision bar leaves 14 sessions unpriced. One in a session's last regular bar leaves up to 15 `B2` sessions unpriced: those in which a position is opened. With H-13, any of these makes the evaluation incomplete, and with H-17 the sessions after the first of them have no recorded return either. On a history held from one vendor only, such as 2007 to 2015 under H-03, no gap can be recovered. Under part (b), a session in which SPY did not print at all would leave a `B2` file without a trade for 15 sessions, each a zero. Under part (c), the `W-strict` sensitivity ends positions at 13:30 on the 14 sessions after every early close |
| Depends on / blocks | Needed at gate F0. Until revision 9 it was needed at S0 `[AA2]`. Fixture outputs exist for both settings of `window_rule`, for `V-consecutive`, and for `exit` and `hold`. `V-span` has a read table only (B-47). `V-scaled`, alternatives (2) and (3) of part (a) and alternative (3) of part (c) have none, so choosing one of them means new fixtures first `[Z5]` |
| PA-7 | (a) `W-substitute` for verified market facts, flagged; `W-strict` as sensitivity; no recorded return for a data gap in either window; code files literal with an input status. (b) `V-consecutive`. (c) `exit`. Not approved |
| **Question (a)** | **Do you accept `W-substitute` limited to verified market facts as the default for the band window, with `W-strict` reported beside it; no recorded return when an unrecovered data gap sits in a window that a decision depends on; and a code file's literal figure not counting toward a complete evaluation in that case?** |
| **Question (b)** | **Should every return in the `B2` volatility window cover exactly one session, so that a session with no close on verified evidence means no `B2` trade for the next 15 sessions; or do you want returns that span the missing session, unadjusted or scaled?** |
| **Question (c)** | **Under the `W-strict` sensitivity, when a position is open at a decision whose band cannot be formed, should the file close it, hold it without a stop check until a decision that has a band, or should both be run?** |

## H-08 — Economic hurdle, cost range and horizon · USER DECISION

| | |
|---|---|
| Research resolves | How the hurdle is used (`FINAL_VALIDATION_PROTOCOL.md` §8.2), the power procedure, and that 1¢ and 2¢ are provisional stress points |
| Needs you | The smallest net result worth your continued time and capital, the cost scenario it applies to, and how long you are prepared to wait for an answer. These are preferences, not research findings |
| Recommended default | Decide the **structure** now: one hurdle per candidate, stated in one unit, recorded before any confirmatory run, and used as the bar a candidate must meet to be proposed for prospective tracking (`FINAL_VALIDATION_PROTOCOL.md` §10) `[D4]`. Decide the **numbers** after the cost feasibility review, not before. Provisional prospective looks at 1, 2 and 3 years, descriptive only |
| Alternatives | Fix numbers now (earlier drafts suggested net Sharpe 0.5 at 1¢): simpler, and risks anchoring on a cost that later proves wrong |
| Consequence to accept | A three-year prospective window will most likely end inconclusive unless the true effect is close to the published one |
| Depends on / blocks | The structure is needed at gate F0, and changes no fixture. Until revision 9 it was needed at S0 `[AA2]`. The numbers are needed before R7 `[Z5]` |
| Added in revision 9 | The later record of the numbers must also name what they apply to, where no file fixes it. The window (W1) and the entry level (`E1`) are fixed already (`FINAL_VALIDATION_PROTOCOL.md` §10), and the cost scenario comes with the hurdle. Still to be named: the margin scenario, the `window_rule` setting and the account size of the cell of record; what counts as one candidate; the test for the prospective window (statistic, null value, one- or two-sided, level); how the scheduled looks share that level; and how many candidates are tested together. A hurdle stated as a Sharpe ratio uses the estimator of `FINAL_VALIDATION_PROTOCOL.md` §8.1 unless you name another. None of this is needed before R7, and none is decided here `[Z4]` |
| PA-8 | No hurdle fixed; `S1` and `S2` are stress points only; looks at 1, 2, 3 years. Not approved `[Z7]` |
| **Question** | **Do you agree to set the hurdle and cost range after the cost feasibility review, in the structure described? And what is the longest prospective horizon you are prepared to commit to?** |

## H-09 — Run zone · USER DECISION

| | |
|---|---|
| Research resolves | Which mechanisms are boundaries and which are guard-rails (`FINAL_ARCHITECTURE_AND_THREAT_MODEL.md` §2). A container or virtual machine controlled by the same account as the assistant is not a boundary |
| Needs you | What hardware you have; whether you will demote your everyday account to a standard account; how much friction you accept |
| Recommended default | A second standard macOS account as the run zone, with the eight reachability checks passed and recorded. A separate machine if you have one |
| Alternatives | Separate machine: strongest; more carrying of files. Same account with rules and hooks only: gives no licence protection and no credible prospective window |
| Depends on / blocks | Blocks S6 and R1. Does not block specifications, fixtures or the engines (S0 to S5). Once answered, the zone can be built and tested with synthetic data `[C4]` |
| PA-9 | Second standard account on the same machine. Not approved `[Z7]` |
| **Question** | **Will the run zone be a second account on this machine, or a separate machine? And is your everyday account an administrator account that you are willing to change to standard?** |

## H-10 — Output tier, and your Claude plan · USER DECISION

| | |
|---|---|
| Research resolves | Anything the assistant reads is sent to the model provider; a training opt-out is not a vendor licence |
| Needs you | Which Claude plan you use and whether model training is enabled. I have not inspected this and will not infer it |
| Recommended default | Tier O1 only (aggregates) until a vendor's written answer allows more. Daily returns and equity curves are treated as O2 until then |
| Alternatives | O2 or O3 where a vendor permits in writing: makes trade-level reconciliation by the assistant possible |
| Consequence of the default | Trade-level reconciliation is done inside the run zone by you and deterministic tooling; the assistant sees counts and attributions |
| Depends on / blocks | Blocks R0 for any tier above O1. Does not block synthetic work `[Z5]` |
| PA-10 | O1 only; plan assumed to be the least favourable case for planning. Not approved `[Z7]` |
| **Question** | **Which Claude plan are you on, and is the model-training setting on or off? And do you accept aggregates-only until a vendor says otherwise in writing?** |

## H-11 — Order lifetime when a fill-reference bar is missing (F-AX3) · NOT APPROVED

| | |
|---|---|
| Research resolves | With bars, an opening order can be priced only at a print. If the fill-reference minute has none, the model needs a rule for how long the order stays eligible. The papers and the public code are silent (FILL-IN F-AX3, `FINAL_STRATEGY_SPEC_REGISTER.md` §2.5) |
| Needs you | Whether a modelled opening order lapses at the end of the fill-reference minute, and whether an opening order is withheld during a halt the strategy knows of |
| Recommended default | F-AX3 as written: the modelled order lapses at the end of the fill-reference minute; no opening order during a known halt; closing orders never lapse. Longer lifetimes are run as the sensitivities `SG-reopen` and `SG-nextbar` |
| Alternatives | An order left working to the end of the session: makes the `SG` fills the result of record, and prices orders long after the signal that produced them. An order left working for a stated number of minutes: needs a number nobody has a basis for |
| Consequence of the default | On an affected session the result of record is "no fill" or "no return recorded", and the later-fill figures appear only as sensitivities |
| Depends on / blocks | Needed before R4 for the `-exec` files, and at F0 for `B0-paper`, `B1-paper` and `B2-paper`, which carry the setting too and are frozen and run before R4 `[AD3]`. In Phase S it is the declared parameter `lifetime_rule`, with fixture outputs under `F-AX3`, `SG-reopen` and `SG-nextbar` `[Z5]` |
| PA-11 | F-AX3 as written. Not approved |
| **Question** | **Should a modelled opening order lapse at the end of the fill-reference minute, with longer lifetimes shown only as sensitivities?** |

## H-12 — Result of record for a verified no-trade minute · NOT APPROVED

| | |
|---|---|
| Research resolves | A real market order in an open market would execute against the quote even in a minute with no trade, and bars show no price for it. The true outcome of such a session is therefore unknown, and any result of record is a convention (`FINAL_STRATEGY_SPEC_REGISTER.md` §2.5). For SPY, QQQ and TQQQ near the open the case should be rare; that is expected, not verified |
| Needs you | Which convention is the result of record |
| Recommended default | No modelled fill and a zero return for the session, flagged `entry_expired_no_print`, listed, with the `SG-nextbar` figure beside it. This is the revision 2 rule, unchanged |
| Alternatives | (a) The reverse: next-bar fill of record, no-fill as the sensitivity. (b) No return recorded: the session is treated as unpriced and handled under H-13. Option (b) is the strictest reading, because the default enters a zero for an outcome that is in fact unknown |
| Consequence of the default | A zero is entered for a session whose real outcome is unknown. If the R2 audit finds this class is not close to empty, revisit this before R4 |
| Depends on / blocks | Needed before R4 for the `-exec` files, and at F0 for `B0-paper`, `B1-paper` and `B2-paper`, which carry the setting too and are frozen and run before R4 `[AD3]`. In Phase S it is the declared parameter `notrade_record`: `zero_no_fill` (the default), `nextbar_fill` (alternative a) and `unpriced` (alternative b), each with an expected output in fixture A-31 `[Z5]` |
| PA-12 | No fill, zero return, `SG-nextbar` shown. Not approved |
| **Question** | **For a verified no-trade minute, should the result of record be "no fill, zero return", the next-bar fill, or "no return recorded"?** |

## H-13 — Sessions with no recorded return · NOT APPROVED

| | |
|---|---|
| Research resolves | Such sessions are not missing at random, so leaving them out can bias the mean and the Sharpe ratio, and entering zero invents an outcome (`FINAL_VALIDATION_PROTOCOL.md` §8.5). No bound on a missing return can be justified from the evidence held, so no test can show that the missing outcomes could not change a conclusion `[K1]` |
| Needs you | Whether any unpriced session makes an evaluation incomplete |
| Recommended default | `FINAL_VALIDATION_PROTOCOL.md` §8.5: recover from an independent licensed source where one covers the date; never enter zero; if any session is still unpriced, class the evaluation `incomplete`, with no headline metric of any kind and no promotion proposal. Priced-session metrics, the dates and two observed-range scenarios are still shown, labelled descriptive `[K1]` |
| Alternatives | (a) Let an evaluation keep a headline when it survives the two observed-range scenarios. This was the revision 3 text. It is withdrawn: the scenarios are not bounds, so surviving them proves nothing. (b) Leave unpriced sessions out and show the count only. That hides a possible bias behind a count. (c) An ex-ante bound on a missing return, built from a named broker's written margin terms and the exchange price-limit rules. Not available now: it needs H-05 and sources that have not been read |
| Consequence of the default | One unrecovered session leaves the whole evaluation without a headline and unable to support promotion. Recovery depends on a second source, which the data plan has only for an overlap period (`FINAL_DATA_AND_LICENCE_DECISION.md` §2). The free one covers no session of the first window of either strategy (H-02, H-03) `[AD1]` |
| Added in revision 7 | Under the default of H-17 the sessions after an unpriced one are sized from an unknown equity, and are themselves unpriced unless the file would not have traded. The priced-session description of an incomplete evaluation can therefore end at the first unpriced session `[U3]` |
| Depends on / blocks | Needed before R3, not R4 as earlier revisions said: a paper file can hold an unpriced session since revision 5, and R3 reports figures that need this rule. Specified at its default only; alternatives (b) and (c) have no fixture output `[Z5]` |
| Added in revision 9 | A cell can be incomplete for a reason no data source repairs. A market-wide halt that begins after the 09:35:00 decision and before any print in the fill-reference minute leaves the `E1` order unobservable in every vendor's bars. One halt in the sample does this, unless that day's first candle was flat: the one of 12 March 2020, from 09:35:44 for 15 minutes, by an official record (`FINAL_STRATEGY_SPEC_REGISTER.md` §6 item 25) `[AD1]`. The `E1` cell of W1 is then incomplete under this default. Under the default of H-17 every later session of that run that would trade is unpriced too: up to 740 of the 1,795 sessions, about 41%. `E0`, `E2` and the paper files keep a result for that day. The times are checked again at R2 `[Z4]` |
| PA-13 | `FINAL_VALIDATION_PROTOCOL.md` §8.5 as written. Not approved |
| **Question** | **Do you accept that any unpriced session makes the evaluation incomplete, or do you want one of the alternatives?** |

## H-14 — A missing bar while a position is open (F-AX4, F-BX1) · NOT APPROVED

| | |
|---|---|
| Research resolves | Gate R2 requires gaps to be explained, not absent, so a missing minute can fall inside a holding period and can conceal a stop or a target (`FINAL_STRATEGY_SPEC_REGISTER.md` §2.6). Research cannot reconstruct what happened in a minute with no data `[K3]` |
| Needs you | Whether the §2.6 treatment is the rule: carry the position through a verified halt or a verified no-trade minute, and record no return across a data gap |
| Recommended default | §2.6 as written. For Strategy B, the close of the latest existing bar stands in for a decision price lost to a verified halt or no-trade minute |
| Alternatives | Stricter: record no return for any session with a missing bar while a position is open, whatever the class. Simpler, and discards sessions where the evidence shows nothing traded. Looser: carry the position across a data gap and test the next bar. That infers no stop or target was reached, which is the inference this rule exists to prevent; not recommended |
| Moved | The question about F-A1 and F-B1 days, raised here in revision 4, is now its own decision, H-15 `[P2]` |
| Consequence of the default | Together with H-13, one unrecovered data gap during an open position makes the whole evaluation incomplete. On a long one-minute sample that may be the usual result until a second source is licensed. That is a statement about the data, not about the strategy |
| Depends on / blocks | Needed before R4. Specified at its default only: "stricter" and "looser" have no named setting and no fixture output. For the paper files the same question is H-18, which is needed earlier, before R3, and stands on its own `[Z5]` |
| PA-14 | §2.6 as written. Not approved |
| **Question** | **Do you accept the §2.6 treatment of a missing bar while a position is open?** |

## H-15 — How a day with a missing opening bar is recorded (F-AX5, F-BX2) · NOT APPROVED

| | |
|---|---|
| Research resolves | F-A1 and F-B1 send no order when an opening-range bar or the 09:30 bar is missing. Recorded as zero, that covers two different things: a market that did not trade, and a data file with a hole. In the second case a system with complete data would have formed its signal and may have traded, so the outcome is unknown (`FINAL_STRATEGY_SPEC_REGISTER.md` §2.7) `[P2]` |
| Needs you | Whether a day whose opening bar is missing by data gap is unpriced instead of zero |
| Recommended default | Record by cause (`by_cause`). Verified halt or verified no-trade minute: no trade, zero return, flagged and listed. Data gap or no evidence: no return recorded, after a recovery attempt from a second licensed source. The trading rule itself is unchanged |
| Alternatives | Stricter (`unpriced_any`): any missing opening bar leaves the session unpriced, whatever the cause. Simpler, and it discards days on which the evidence shows the market did not trade. The revision 4 behaviour, zero whatever the cause, is withdrawn and is not offered |
| Consequence of the default | With H-13, one unrecovered data gap in an opening bar makes the whole evaluation incomplete. Opening bars exist in every session, so more minutes now matter: five or six a session for Strategy A and one for Strategy B. Recovery needs a second source, which the data plan has for an overlap period only. The free one covers no session of the first window of either strategy (H-02, H-03) `[AD1]` |
| Depends on / blocks | Needed before R3. In Phase S it is the declared parameter `opening_gap_record`, with fixture outputs under both settings `[Z5]` |
| PA-15 | By cause. Not approved |
| **Question** | **Should a day whose opening bar is missing by data gap be recorded as unpriced, with zero kept only for a verified halt or a verified no-trade minute?** |

## H-16 — Strategy B's previous-session close when the bar is missing (F-B9) · NOT APPROVED

| | |
|---|---|
| Research resolves | The bands of session `t` need the previous session's close. The papers and the code review give no rule for a missing or invalid last bar. `FINAL_STRATEGY_SPEC_REGISTER.md` §4.8 now gives one: seven cases, tested in order, each with one outcome `[P1]` |
| Needs you | Whether the close may be carried from the latest existing bar of the same session when the evidence shows nothing traded after it |
| Recommended default | `carry_verified`. A valid last regular bar is used. If it is missing and every minute to the close is a verified halt or a verified no-trade minute, the latest existing regular bar of the same session gives the close, flagged. If any of those minutes is a data gap, or the close is invalid, nothing is substituted and the next session has no recorded return, after a recovery attempt. An older close, a forward-filled value, a bar after the calendar close and an adjusted series are never used |
| Alternatives | (a) `strict`: never carry. A missing last bar with verified evidence means no trading the next session, at zero. (b) The official daily close as the definition. It is a different number from the last one-minute close, needs a licensed daily source, and would be a separate registered reading, not a fallback. Not recommended as a substitute |
| Source implications | The exchange calendar with early closes decides which bar is the close. Halt records decide whether carrying is allowed. Only an unadjusted second source can recover a close, and only on dates it covers. The dividend record is needed for the code reading. None of these sources has been licensed or read |
| Consequence of the default | One data gap in the last regular minute of a session leaves the next session unpriced and, with H-13, the evaluation incomplete |
| Depends on / blocks | Needed before R3. In Phase S it is the declared parameter `pc_rule`, with fixture outputs under `carry_verified` and `strict` `[Z5]` |
| Added in revision 6 | Case 5 now covers a previous session in which no trade printed for any verified reason: a halt for the whole session, a whole session of verified no-trade minutes, or a mixture. Revision 5 named the halt only and sent the others to the data-gap case. One data-gap or unclassified minute still gives no recorded return. The register also now states what the public code does when the last bar or the whole day is absent, which revision 5 marked as not verified `[Q3]` `[Q5]` |
| Added in revision 7 | Under the alternative `strict`, a last bar missing with a verified cause leaves that session with no close. With `V-consecutive` (H-07 part b) a `B2` file then does not trade for the next 15 sessions. Under `carry_verified` the carried close is a value and the volatility window is not affected `[U1]` |
| PA-16 | `carry_verified`, §4.8 as written. Not approved |
| **Question** | **Do you accept the §4.8 rule for a missing or invalid previous-session close, including carrying the close from the same session under verified evidence?** |

## H-17 — Account equity after a session with no recorded return (F-X1) · NOT APPROVED

| | |
|---|---|
| Research resolves | Every share count is computed from the equity at the previous session's close, in both papers and in every file (`FINAL_STRATEGY_SPEC_REGISTER.md` §2.3, §4.3). After a session with no recorded return that equity is unknown, and no paper gives a rule. Both public Strategy B listings give every row the starting capital before their loop, and a day the loop skips keeps it. The day after a skipped day is therefore sized from the starting capital, whatever the equity before it. In a complete file that happens only before the first trade; a later skip would restart the equity column (read 27 December 2026; sentence corrected in revision 8 `[Y1]`). The result per share, the `B2` leverage term and the term that sets the Strategy A size do not depend on equity. The share count, the dollar result and the return do `[U3]` |
| Needs you | (a) Whether equity is unknown from the first unpriced session to the end of the run. (b) Whether a fixed-reference-equity companion analysis is registered beside each file. Separately from (a) and (b): your confirmation of F-B12, which is how a code file's sessions count outside the reconciliation table. An answer to (a) or (b) does not give it `[Z1]` |
| Recommended default | (a) `FINAL_STRATEGY_SPEC_REGISTER.md` §0.3 as written. After the first session with no recorded return, `equity_status` is `unknown` for the rest of that run. Later sessions record everything that does not depend on equity and form no share count. A later session is a zero only if no position would be opened whatever the equity; otherwise it has no recorded return, flagged `equity_unknown`. Nothing is carried, reset or estimated. (b) Register the companion `fre` as a pre-declared sensitivity for each paper and executable file: every session sized from the starting capital, no compounding, reported under its own name and never as the original strategy |
| Alternatives | (1) Carry the last known equity forward. It sizes the later sessions as if the unpriced one had returned zero, which contradicts H-13. Not recommended. (2) Restart from the starting capital after the gap and compound again. A different simulation with an arbitrary restart date, and what the public code does after a day it skips. Not registered. (3) Stop the file at the first unpriced session and record nothing after it. Simpler, and it discards the signals, prices and per-share results that are known. (4) Part (a) without the companion: nothing after the first unrecovered gap can then be described in return terms |
| Consequence of the default | One unrecovered gap leaves the compounding file with no recorded return from that session to the end of the run, apart from days on which it would not have traded. On a 17-year history held from one vendor, a gap in the first year would leave the remaining years without a headline and without a priced-session description. The companion analysis would then be the only return series that covers them, and it is not the papers' strategy. By the sizing formulas, a session's return under the companion differs from the compounding file's only through share rounding (INFERENCE; nothing was run): it describes the daily returns closely and follows a different dollar path |
| Depends on / blocks | Needed at gate F0. Until revision 9 it was needed at S0 `[AA2]`. It fixes what `A` means in every spec file, and no engine is complete without it. In Phase S the rule of §0.3 is built as the provisional default and labelled as such; no engine is reported as matching a frozen specification until the answer is recorded and F1 has re-run it. Related to H-13, which decides how an incomplete evaluation is reported. The separate F-B12 confirmation is recorded at F0 beside it and is not given by it. With an answer to (a), it is needed before any code-file output outside the reconciliation table is written or checked: the second output of fixture B-63, one clause of B-55 and the other-output clause of assertion 21 (`FINAL_VALIDATION_PROTOCOL.md` §1). Until then no code file is reported as matching outside its reconciliation table `[Z1]` |
| Added in revision 8 | Code files keep the listings' equity arithmetic in the reconciliation table in every case: a processed day writes its row, a skipped day leaves the starting capital in its row, and a session absent from the file has no row (`FINAL_STRATEGY_SPEC_REGISTER.md` §4.10, rule 7). That is a reading of the code and needs no decision. How those sessions count outside that table is a fill-in, F-B12: a session with unresolved inputs, a day the listing skips after its first processed day, and a session absent other than by a verified market fact have no recorded return, and every later session of that code file is a zero under rule 3 of §0.3 or unpriced under rule 4. F-B12 is not part of question (a), and a yes to (a) does not approve it. It needs your own confirmation: **do the code files count this way outside the reconciliation table?** Not approved `[Y1]` |
| PA-17 | §0.3 as written; `fre` listed and not registered until you answer; F-B12 as written in §4.10 rule 7, used for drafting only and not confirmed `[Z1]`. Not approved |
| **Question (a)** | **After a session with no recorded return, should account equity be treated as unknown for the rest of that run, with no later share count, dollar result or return formed from a carried or reset figure?** |
| **Question (b)** | **Do you want a fixed-reference-equity companion analysis registered beside each file, reported under its own name and never as the original strategy's result?** |
| **Separate confirmation: F-B12** | **Outside the reconciliation table, should a code file's session count as unpriced when its inputs are unresolved, when the listing skips it after its first processed day, or when it is absent from the file other than by a verified market fact, with every later session of that code file a zero or unpriced under rules 3 and 4 of §0.3? A yes to question (a) or (b) is not a yes to this.** `[Z1]` |

## H-18 — A missing bar after the entry in a paper file (F-AX6, F-BX4) · NOT APPROVED

Added in revision 9 `[Z2]` `[Z3]`.

| | |
|---|---|
| Research resolves | `FINAL_STRATEGY_SPEC_REGISTER.md` §2.6 gives the rule for a bar missing while a position is open, at a decision or at the scheduled exit, for the `-exec` files (H-14). §2.7 covers a paper file's opening bars. Between them, no rule said what a paper file does when a bar is missing after its entry: in the exit scan of Strategy A, at a decision or inside the VWAP sum of Strategy B, or at the last regular bar. Neither paper says. The notebooks and the public listings read the rows present, so a missing bar counts as a minute in which no stop, target or signal was reached |
| Needs you | Whether a paper file treats such a bar by cause, as the `-exec` files do under H-14 |
| Recommended default | `paper_gap_rule = as_exec`: the §2.6 tables apply to a paper file. A price from a bar that exists is the paper file's own; a price or an order outcome that §2.5 or §2.6 supplies for a missing bar is used as given there. A row applies only to a file that reads what is missing, so `B0-paper` is unaffected by a bar that is only a VWAP input. A verified halt or a verified no-trade minute carries the position, or the decision price. A data gap leaves the session with no recorded return, after a recovery attempt. The rule is the text of the §2.6 tables as they stand in revision 9. It does not wait for H-14, which is needed later, at R4, and a later answer to H-14 changes the paper files only if you say so |
| Alternatives | (1) Read the rows present, as the notebooks and listings do. It gives a figure for every session, and it infers that nothing was reached in the missing minute, which is the inference H-14 exists to prevent. The notebook and code files already do this and stay as they are. (2) Any bar missing after the entry leaves the session unpriced, whatever the cause. Simpler, and it discards sessions on which the evidence shows nothing traded. Neither is registered and neither has a fixture output |
| Consequence of the default | With H-13, one unrecovered data gap after a paper file's entry makes that file's evaluation incomplete, as for the `-exec` files. The paper files are the replication baseline at R3, so a replication figure may be unavailable for a window that holds such a gap |
| Depends on / blocks | Needed before R3. In Phase S it is the declared parameter `paper_gap_rule`, with one defined setting and fixtures A-51 and B-64. Related to H-13 and H-14 |
| PA-18 | `as_exec`. Not approved |
| **Question** | **Should a paper file treat a bar missing after its entry by cause, as the `-exec` files do: the position or the decision price carried through a verified halt or no-trade minute, and no recorded return across a data gap?** |

---

## Points found while the prototype was built · NOT APPROVED `[AB1]`

Building and testing the prototype showed ten points where two passages of this package disagree, or where a rule leads somewhere its own principle does not. They are not H-numbered. One reading of each is built, so that the programs can run. **That reading is provisional and no choice has been made for you.** The full text is in `07_synthetic_prototype/specs/rules/IC_IMPLEMENTATION_CONVENTIONS.md`, section 15.

| Point | The conflict | Built, provisionally | The other reading, and what it changes | Needed |
|---|---|---|---|---|
| IC-71 | Strategy B, no position, price above the upper band and exactly on VWAP (or the mirror). SPEC §4.1 and VAL B-7: no entry in any file. SPEC §4.2: `B0-paper` and `B1-paper` test the band only | SPEC §4.2. `B0-paper`, `B1-paper`, `B2-paper` and both `.text` files enter | SPEC §4.1: they do not enter. Changes trades in those five files, only at an exact tie | F0 |
| IC-72 | Strategy A paper files and `E2`. A flat first candle on a day whose 09:35 bar is lost to a data gap. The table of SPEC §2.7: unpriced. The principle above that table: a zero, because the strategy would not have traded | The table: unpriced | The principle: a zero. Fewer incomplete evaluations | F0 |
| IC-73 | The observed range of an incomplete cell. VAL §8.5: "the priced sessions of the same cell". The same section keeps the zeros after equity became unknown out of every descriptive figure | The sessions before the first unpriced one | All priced sessions, later zeros included. Two descriptive figures change | F0, with H-13 |
| IC-74 | SPEC §2.3 gives `λ_stop` no upper limit. At 60 seconds or more the closing order goes live after the open that `SX-next` prices it at | Accepted, as the text stands | Refuse 60 seconds or more | Second step of F1 |
| IC-75 | Strategy B, `SG-nextbar` or `nextbar_fill`. An extended order never fills, so the day's result is a certain zero, and a later input is unknown | Unpriced | A zero, by the principle of SPEC §2.7 | Second step of F1, with H-11 and H-12. For `B0-paper`, `B1-paper` and `B2-paper`: at F0, if you choose `SG-nextbar` or `nextbar_fill` there `[AD3]` |
| IC-83, case 7a | No bar exists after the entry's own. SPEC §2.6 prices the scheduled exit at the close of the latest bar, which is the entry's. VAL §3, assertion 7, forbids an exit there. In a Strategy B paper file that entered at the close of its decision bar, the entry and the exit are then one print. After an entry at an open, in any file, they are the open and the close of one bar, which can be one print or two `[AC1]` | SPEC §2.6, flagged `scheduled_exit_carried`; assertion 7 lets it through under exact conditions. In Strategy A one of them is that the entry was inside the stop and the bar reached neither the stop nor the target `[AC1]` | (1) No recorded return for such a session. Assertion 7 then stands without this case, and the evaluation becomes incomplete (H-13). (2) Keep the price and drop the prohibition for this case: that would settle what is built | F0 for the paper files, with H-18; second step of F1 for `-exec`, with H-14 |
| IC-83, cases 7b and 7c | An extended opening order fills at the open of a bar whose close then prices the exit: the scheduled exit at the last regular bar (7b), or a signal exit of a Strategy B paper file (7c). 7c was found in the review of revision 10.1 and was not recorded before. A one-minute bar does not say how many trades it held, so the entry and the exit can be one print or two, and bars cannot tell which `[AC1]` | The prices as SPEC gives them; assertion 7 lets them through under exact conditions, in Strategy A the condition of 7a on the stop and the target among them | No fill for an extended order that leaves no later bar for its exit, or no recorded return. It changes sensitivity runs, and the result of record where `notrade_record` is `nextbar_fill` `[AD3]` | Second step of F1, with H-11 and H-12. For `B0-paper`, `B1-paper` and `B2-paper`: at F0, if you choose a longer order lifetime than `F-AX3` or `nextbar_fill` there `[AD3]` |
| IC-91 | A halt begins inside the last regular minute, and nothing printed in the rest of that minute. SPEC §2.6 records no return when a halt is in force at the close, because the position cannot be closed. Its table goes by the class of the last minute, and a minute covered only in part is `G-notrade`. The same question arises when something did print in that minute before the halt: its bar exists, and the exit is priced at its close as an ordinary scheduled exit | The class or the bar: the exit is priced in both cases, flagged `scheduled_exit_carried` in the first and only `scheduled_exit_approx` in the second | The halt record: no recorded return in either case. A session of a market-wide halt at the close would become unpriced | F0 for the paper files, with H-18; second step of F1 for `-exec`, with H-14 |
| IC-93 | Strategy A `-exec`, a fill at or beyond the stop. SPEC §2.3 gives the adverse scenario `SX-adv` as the worse of the fill bar's low and the next open (its high, for a short). The same section says the entry print is never the exit price, and VAL A-16 says the two prints differ. When the fill bar opens at its low and the next open is not worse, `SX-adv` is the entry print | The formula. Only the adverse figures shown beside the result can be affected | Leave the entry print out. Bars do not show the low of the prints after it, so the figure needs a new definition or an upper limit | Second step of F1 |
| IC-17 | The end of a halt, for an opening order. SPEC §2.5 and VAL §3, assertion 6, give the notice of a halt its own arrival time. Neither says whether the resumption is such a notice. VAL A-53 tests a case in which the order is sent after the recorded end | The recorded end, with no delay. An order can be sent before the strategy could have heard that trading resumed | The recorded end plus the declared `δ_feed`. Some orders are then not sent. No price changes | Second step of F1, with H-11 |

### Two further questions · NOT APPROVED `[AD2]` `[AD3]`

The audit of specification version 0.6.2 found two choices that no earlier file had put to you. Neither is a conflict between two passages, so they stand apart from the ten points above. Neither is H-numbered. **Nothing is decided here.**

| Question | What stands now | The choices, and what each changes | Needed |
|---|---|---|---|
| `SSR`. While a short-sale restriction is in force, may a strategy open a short? | Strategy A, `-exec` files: no short entry that session, a zero (F-AX7, SPEC §2.3). Strategy B, `-exec` files: short orders are sent, and the restriction has no effect (F-BX5, SPEC §4.6; IC-35). Both are choices of this project. The papers trade both sides and do not mention restrictions, and the paper, notebook and code files follow them | (a) Keep the two rules, and report them as two different rules. (b) One rule for both strategies. (c) Show both results. For (b) and (c) a part is not built: the short entry taken under a restriction in Strategy A, and the short left out in Strategy B. The US rule limits the price of a short sale and does not forbid it (17 CFR 242.201). Restrictions fall on days of large moves. Which way the choice moves a result is not known | Second step of F1 |
| `R2-GAP`. A gap in a regular session whose cause is never found: does it stop gate R2, or does the gate pass with that session unpriced? | Not settled. VAL §1, row R2, asks for no unexplained gap. SPEC §2.5 treats a bar whose absence nobody can explain as a data gap, which is never priced | (a) It stops the gate, and the first run waits for a better source. (b) The gate passes, the gap is listed, and every file that reads the missing bar has no recorded return for that session. Under the default of H-13 its evaluation is then incomplete | Before gate R2 is judged. It can be answered with the F0 decisions |

---

## Not decisions — settled unless you object

- `E0` is an idealised reference and never the promotion result; `E1` is the bar-only result of record. Both are reference prices, not fills `[J1]`.
- `E1` reads nothing from bar 09:35 (A) or from the bar that starts at the decision time (B). It is causally admissible for a total delay under 60 seconds, counted from the end of the decision bar to the order being live `[C1]` `[D1]`. It is a next-bar-open proxy: a market order live in the intervening minute would execute earlier, at a price bars do not show `[J1]`.
- `E2` (Strategy A only: check on the 09:35 close, fill at the 09:37 open) is a sensitivity, accepted in review on 27 December. It is reported apart from the `E1` headline and counted in the trial ledger `[C1]` `[D1]`.
- A fill at or beyond the stop stands and is not rejected after the fact. It is closed at a later price, never at the entry print. This is about the result of record. Whether the adverse scenario may equal the entry print is open and not settled: point IC-93 above `[AB1]`. With bars the exit is priced by two conditional scenarios, the next bar's open (the result of record) and an adverse one; neither is called a fill or a bound `[C2]` `[D2]`.
- A missing bar at a fill reference is classed as a verified halt, a verified no-trade minute, or a data gap. A data gap is never priced at the next observed bar `[D3]`. Three choices inside that rule are **not** settled and are not on this list: they are H-11, H-12 and H-13 `[J4]`. The handling of a missing bar while a position is open is H-14, also not settled `[K3]`. Nor are the record for a day with a missing opening bar (H-15) or the previous-close rule (H-16) `[P1]` `[P2]`. Nor is the window rule for Strategy B (H-07) `[Q1]`. Nor is the rule for account equity after an unpriced session (H-17) `[U3]`. Nor is a bar missing after the entry in a paper file (H-18) `[Z2]` `[Z3]`.
- To be proposed for prospective tracking a candidate must meet your H-08 minimum effect on the published sample. A merely positive result is not enough `[D4]`.
- Planned risk of zero or less sends no order, logged `[C3]`.
- A share count of zero or less sends no order: zero return, logged `no_order_zero_size`. That covers an equity of zero or less. No margin call or added capital is modelled `[Z2]`.
- A short-sale restriction counts for a session only if it could be known at the decision `[Z2]`.
- Paper files keep a fill at the bar's open when a bar opens beyond the stop or the target (F-A5, F-A7), on the basis of both notebooks. The ORB paper's sentence that losses were capped at −1R is recorded beside them as unresolved, and the R3 reconciliation counts the exits it affects `[Z2]`. Figures 3 and 6 of that paper each show one loss well beyond −1R, and neither confirms the rule (SPEC §1.1) `[AD1]`.
- `B1-code` is two files, one for each public listing, as `B2-code` already is. Nothing is chosen between the listings `[Z3]`.
- A code file treats a dividend amount missing from the record as zero, as both listings do, and the session's inputs are then `unresolved`. How such a session counts outside the reconciliation table is not settled here: that is rule 4 of §4.10, pending H-07 part (a) `[Z3]`.
- H-13 is needed before R3, where earlier revisions said R4. Its status is unchanged `[Z5]`.
- The reported Sharpe ratio is the mean daily net return over its sample standard deviation, times √252, with a zero risk-free rate. A source's own figure is shown beside it in a reconciliation (`FINAL_VALIDATION_PROTOCOL.md` §8.1) `[Z4]`.
- A run on synthetic fixtures is not a trial `[Z4]`.
- No minimum number of days, sessions or trades is a promotion condition `[C5]`.
- Target rule kept as two paper specs (touch, through); executable spec requires trade-through.
- No mirrored stop, no minimum stop distance, no fill-bar volume in sizing.
- No numeric replication tolerance; no fixed trade-count threshold.
- DSR as a diagnostic; PBO only if selecting among variants; CPCV not used.
- The independent implementer sees spec text only.
- No broker connection, no live or paper order code, no Reddit collection in this phase.
