# FINAL_USER_DECISIONS.md

**Final reconciliation — the sixteen decisions that are yours.** Prepared 26 December 2026. Ten were issued then; H-11 to H-13 were added in revision 3 `[J4]`, H-14 in revision 4 `[K3]`, and H-15 and H-16 in revision 5 `[P1]` `[P2]`. Revision 6 rewrote H-07 and added one row each to H-03 and H-16 `[Q1]` `[Q4]` `[Q5]`.

Nothing in this file is approved. Each decision has a recommended default and a **provisional planning assumption** (PA) used only so the architecture and specifications can be drafted. A PA is not your approval and is replaced by your answer.

Items marked **USER DECISION** depend on your budget, broker, account, risk tolerance or Claude plan. I have not inferred any of them.

Names used here (`E0`, `E1`, `S1`, `S2`, `M-1x`, `M-maint-ref`, `M-broker-written`, `W-substitute`, `W-strict`, tiers O1–O3) are defined in `FINAL_STRATEGY_SPEC_REGISTER.md` and `FINAL_ARCHITECTURE_AND_THREAT_MODEL.md`.

**Revision 1, 27 December 2026.** Corrected by `FINAL_CORRECTION_ADDENDUM.md`. Changed passages carry a tag from `[C1]` to `[C5]`. The text as issued on 26 December is kept in `as_issued_2026-12-26/`.

**Revision 2, 27 December 2026.** Corrected by `FINAL_CORRECTION_ADDENDUM_R2.md`; tags `[D1]` to `[D4]`. Revision 1 is kept in `revision_1_2026-12-27/`.

**Revision 3, 27 December 2026.** Corrected by `FINAL_CORRECTION_ADDENDUM_R3.md`; tags `[J1]` to `[J4]`. Revision 2 is kept in `revision_2_2026-12-27/`.

**Revision 4, 27 December 2026.** Corrected by `FINAL_CORRECTION_ADDENDUM_R4.md`; tags `[K1]` to `[K4]`. Revision 3 is kept in `revision_3_2026-12-27/`.

**Revision 5, 27 December 2026.** Corrected by `FINAL_CORRECTION_ADDENDUM_R5.md`; tags `[P1]` and `[P2]`. Revision 4 is kept in `revision_4_2026-12-27/`.

**Revision 6, 27 December 2026.** Corrected by `FINAL_CORRECTION_ADDENDUM_R6.md`; tags `[Q1]` to `[Q5]`. Revision 5 is kept in `revision_5_2026-12-27/`.

---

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

When each decision is needed `[C4]`:

| Needed before | Decisions |
|---|---|
| Specifications are finalised and fixtures written (gate S0) | H-06, H-07, the structure of H-08 |
| The run zone is built (gate S6, then R1) | H-09 |
| The first run of any file on real data (gate R3) | H-15, H-16. In Phase S each is a declared parameter and the fixtures cover every setting `[P1]` `[P2]` |
| The cost and margin grid is fixed (gate R4), and before any result is called achievable | H-05. Until then the two reference scenarios run side by side with no broker named |
| The first `-exec` run on real data (gate R4) | H-11, H-12, H-13, H-14. In Phase S each is a declared parameter and the fixtures cover every setting `[J4]` `[K3]` |
| Any real data (gates R0 onward) | H-01, H-02, H-03, H-04, H-10 |
| Statistics and any confirmatory run (gate R7) | The H-08 numbers |

---

## H-01 — Data-rights route, before any download · USER DECISION

| | |
|---|---|
| Research resolves | What each vendor's public terms say (see `FINAL_DATA_AND_LICENCE_DECISION.md`). It cannot resolve which Alpaca agreement governs a data-only or paper-only login, or how any vendor treats outputs shown to an AI assistant |
| Needs you | Whether you are willing to write to vendors and wait; whether you have university or employer access to a research database |
| Recommended default | No download from any source until its rights are confirmed in writing for: raw bars, derived features, trade lists with and without prices, daily returns, equity curves, AI-assisted processing, retention, deletion, and use on a second account or machine. You send the questions; I do not contact vendors |
| Alternatives | (b) Rely on my reading of public terms: faster, and risks breaching a clause I read wrongly. (c) Use only a source whose licence text already permits AI tools and permanent retention: avoids waiting, costs money, and leaves provenance open |
| Depends on / blocks | Blocks gates R0 onward. Does not block synthetic work |
| PA-1 | No real data is planned for until written answers exist |
| **Question** | **Will you send the prepared written questions to Alpaca and to one archive vendor and wait for answers before any download? And do you have access to WRDS or a similar research database through a university or employer?** |

## H-02 — Primary source for Strategy A (QQQ, TQQQ; 2016 onward) · USER DECISION

| | |
|---|---|
| Research resolves | Coverage, bar conventions and published terms per vendor |
| Needs you | Budget; tolerance for a deletion duty; H-01 outcome |
| Recommended default | The free Alpaca route **only if** its written answer permits your intended use; cross-checked against a second, independently sourced vendor on an overlapping period. No source is recommended for purchase at this point |
| Alternatives | A one-off archive purchase: most permissive published licence, upstream source not documented, so not acceptable as the only source. A monthly subscription with full history: quotes available, nothing retained after cancelling |
| Depends on / blocks | H-01. Blocks R2 for Strategy A |
| PA-2 | Design assumes one-minute bars stamped at bar start, regular session, unadjusted, from a source to be named |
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
| PA-3 | B is planned as 2016 onward, partial |
| **Question** | **Is a 2016-onward partial replication of Strategy B acceptable as the starting point, with the 2007–2015 history deferred?** |

## H-04 — Quote or trade data · USER DECISION

| | |
|---|---|
| Research resolves | With bars only, the entry is represented by two reference prices: `E0` (idealised) and `E1` (a next-bar-open proxy). Neither is a fill, and the real fill need not lie between them. No bar-only result is an executable estimate `[J1]` |
| Needs you | Whether that limitation is acceptable for a first pass; budget if not |
| Recommended default | Bars only for the first pass, with the limitation sentence attached to every result. Revisit only for a candidate that survives the cost grid at `E1` |
| Alternatives | Licensed historical quotes for the decision windows: allows the quote-based fill model (`EQ`, `CM-quote`), a simulated execution estimate that is better than a bar proxy and is still not an observed fill `[K2]`; costs money and usually carries a deletion duty |
| Depends on / blocks | H-01. Without quotes, the cost model stays an assumption and every entry price stays a proxy `[J1]` |
| PA-4 | Bars only |
| **Question** | **Do you accept bars-only for the first pass, knowing no result will be called executable?** |

## H-05 — Broker and margin · USER DECISION

| | |
|---|---|
| Research resolves | What the FINRA rule and Regulation T say; that the 4.00×, 3.33×, 1.33× and 1.11× figures are maintenance-only reference ratios, not buying power and not caps (`FINAL_RECONCILIATION_REPORT.md`, issue 1) |
| Needs you | Which broker, which legal entity of that broker, which account type, and your country of residence as the broker treats it. I have assumed none of these. US rules should not be presumed to apply to an account carried by a non-US entity |
| Recommended default | Report executable results under `M-1x` and `M-maint-ref` side by side. Select no multiplier. Call nothing broker-feasible until `M-broker-written` exists |
| Alternatives | Name a broker now and obtain its schedule: the only route to a feasible figure. `M-1x` only: simplest; removes leverage from the question |
| Depends on / blocks | Blocks any statement that a result is achievable. Needed before the grid is fixed at R4. Does not block replication, and is not needed for any Phase S gate `[C4]` |
| PA-5 | `M-1x` and `M-maint-ref` side by side; `M-broker-written` unset |
| **Question** | **Do you have a broker and account type in mind? If yes, which broker entity and account type, so the written margin questions can be addressed to it? If no, do you accept the two reference scenarios side by side with no feasibility claim?** |

## H-06 — Which Strategy B signal is evaluated

| | |
|---|---|
| Research resolves | The paper text enters on the band alone; all public code also requires price beyond VWAP. Both are fully specified (`B1-exec.text`, `B1-exec.code`) |
| Needs you | Only whether to spend one extra trial |
| Recommended default | Both, as two registered candidates, both reported. Neither is chosen by result |
| Alternatives | One only: saves a trial and requires choosing without evidence |
| PA-6 | Both |
| **Question** | **Evaluate both readings of the Strategy B signal as two registered candidates?** |

## H-07 — The window rule for Strategy B when a value is missing · NOT APPROVED

| | |
|---|---|
| Research resolves | The paper says "previous 14 days" and gives no rule for a missing value (p.6). The public code keeps no calendar: it takes the next older row whatever the reason a bar is absent, and records nothing (read again 27 December 2026). `FINAL_STRATEGY_SPEC_REGISTER.md` §4.5, §4.9 and §4.10 now give a rule for the band window, for the `B2` daily-volatility window and for the code files `[Q1]` `[Q2]` `[Q3]` |
| Needs you | Three things. Which setting is the default in the paper and executable files. Whether an unrecovered data gap in either window leaves the session with no recorded return. Whether a code file's literal result may count toward a complete evaluation when it passed over such a gap |
| Recommended default | (a) `W-substitute`, limited to verified market facts: an early close, a verified halt, a verified no-trade minute. Each is passed over, flagged, with the source dates recorded. `W-strict` is reported beside it as the pre-declared sensitivity. (b) The same setting governs the daily-volatility window. (c) A data gap, an unclassified gap or an invalid price in either window is never passed over. After a recovery attempt the session has no recorded return, except a `B2` session whose volatility alone is unresolved and in which no position is opened. (d) Code files keep the code's literal behaviour; a session whose literal inputs include such a gap counts as unpriced. (e) A session whose window would need data from before the declared start of the history is a warm-up session, outside the evaluated sample |
| Alternatives | (1) `W-strict` as the default: closer to a literal reading of "previous 14 days". After every early close it then removes the five decisions from 13:30 on, for 14 sessions, instead of drawing on an older session, and the trade list moves away from what the authors' code does. (2) Pass over data gaps in every file, as the code does: gives a figure for every session, hides the gap, and contradicts the defaults of H-13 and H-15. Not recommended. (3) Give a verified halt or no-trade minute in the window a carried price: consistent with §2.6, but it matches neither the code nor a literal reading. Not registered |
| Consequence of the default | One unrecovered gap at a decision bar leaves 14 sessions unpriced. One in a session's last regular bar leaves up to 15 `B2` sessions unpriced: those in which a position is opened. With H-13, any of these makes the evaluation incomplete. On a history held from one vendor only, such as 2007 to 2015 under H-03, no gap can be recovered |
| PA-7 | `W-substitute` for verified market facts, flagged; `W-strict` as sensitivity; no recorded return for a data gap in either window; code files literal with an input status. Not approved |
| **Question** | **Do you accept `W-substitute` limited to verified market facts as the default for both windows, with `W-strict` reported beside it; no recorded return when an unrecovered data gap sits in a window that a decision depends on; and a code file's literal figure not counting toward a complete evaluation in that case?** |

## H-08 — Economic hurdle, cost range and horizon · USER DECISION

| | |
|---|---|
| Research resolves | How the hurdle is used (`FINAL_VALIDATION_PROTOCOL.md` §8.2), the power procedure, and that 1¢ and 2¢ are provisional stress points |
| Needs you | The smallest net result worth your continued time and capital, the cost scenario it applies to, and how long you are prepared to wait for an answer. These are preferences, not research findings |
| Recommended default | Decide the **structure** now: one hurdle per candidate, stated in one unit, recorded before any confirmatory run, and used as the bar a candidate must meet to be proposed for prospective tracking (`FINAL_VALIDATION_PROTOCOL.md` §10) `[D4]`. Decide the **numbers** after the cost feasibility review, not before. Provisional prospective looks at 1, 2 and 3 years, descriptive only |
| Alternatives | Fix numbers now (earlier drafts suggested net Sharpe 0.5 at 1¢): simpler, and risks anchoring on a cost that later proves wrong |
| Consequence to accept | A three-year prospective window will most likely end inconclusive unless the true effect is close to the published one |
| PA-8 | No hurdle fixed; `S1` and `S2` are stress points only; looks at 1, 2, 3 years |
| **Question** | **Do you agree to set the hurdle and cost range after the cost feasibility review, in the structure described? And what is the longest prospective horizon you are prepared to commit to?** |

## H-09 — Run zone · USER DECISION

| | |
|---|---|
| Research resolves | Which mechanisms are boundaries and which are guard-rails (`FINAL_ARCHITECTURE_AND_THREAT_MODEL.md` §2). A container or virtual machine controlled by the same account as the assistant is not a boundary |
| Needs you | What hardware you have; whether you will demote your everyday account to a standard account; how much friction you accept |
| Recommended default | A second standard macOS account as the run zone, with the eight reachability checks passed and recorded. A separate machine if you have one |
| Alternatives | Separate machine: strongest; more carrying of files. Same account with rules and hooks only: gives no licence protection and no credible prospective window |
| Depends on / blocks | Blocks S6 and R1. Does not block specifications, fixtures or the engines (S0 to S5). Once answered, the zone can be built and tested with synthetic data `[C4]` |
| PA-9 | Second standard account on the same machine |
| **Question** | **Will the run zone be a second account on this machine, or a separate machine? And is your everyday account an administrator account that you are willing to change to standard?** |

## H-10 — Output tier, and your Claude plan · USER DECISION

| | |
|---|---|
| Research resolves | Anything the assistant reads is sent to the model provider; a training opt-out is not a vendor licence |
| Needs you | Which Claude plan you use and whether model training is enabled. I have not inspected this and will not infer it |
| Recommended default | Tier O1 only (aggregates) until a vendor's written answer allows more. Daily returns and equity curves are treated as O2 until then |
| Alternatives | O2 or O3 where a vendor permits in writing: makes trade-level reconciliation by the assistant possible |
| Consequence of the default | Trade-level reconciliation is done inside the run zone by you and deterministic tooling; the assistant sees counts and attributions |
| PA-10 | O1 only; plan assumed to be the least favourable case for planning |
| **Question** | **Which Claude plan are you on, and is the model-training setting on or off? And do you accept aggregates-only until a vendor says otherwise in writing?** |

## H-11 — Order lifetime when a fill-reference bar is missing (F-AX3) · NOT APPROVED

| | |
|---|---|
| Research resolves | With bars, an opening order can be priced only at a print. If the fill-reference minute has none, the model needs a rule for how long the order stays eligible. The papers and the public code are silent (FILL-IN F-AX3, `FINAL_STRATEGY_SPEC_REGISTER.md` §2.5) |
| Needs you | Whether a modelled opening order lapses at the end of the fill-reference minute, and whether an opening order is withheld during a halt the strategy knows of |
| Recommended default | F-AX3 as written: the modelled order lapses at the end of the fill-reference minute; no opening order during a known halt; closing orders never lapse. Longer lifetimes are run as the sensitivities `SG-reopen` and `SG-nextbar` |
| Alternatives | An order left working to the end of the session: makes the `SG` fills the result of record, and prices orders long after the signal that produced them. An order left working for a stated number of minutes: needs a number nobody has a basis for |
| Consequence of the default | On an affected session the result of record is "no fill" or "no return recorded", and the later-fill figures appear only as sensitivities |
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
| PA-12 | No fill, zero return, `SG-nextbar` shown. Not approved |
| **Question** | **For a verified no-trade minute, should the result of record be "no fill, zero return", the next-bar fill, or "no return recorded"?** |

## H-13 — Sessions with no recorded return · NOT APPROVED

| | |
|---|---|
| Research resolves | Such sessions are not missing at random, so leaving them out can bias the mean and the Sharpe ratio, and entering zero invents an outcome (`FINAL_VALIDATION_PROTOCOL.md` §8.5). No bound on a missing return can be justified from the evidence held, so no test can show that the missing outcomes could not change a conclusion `[K1]` |
| Needs you | Whether any unpriced session makes an evaluation incomplete |
| Recommended default | `FINAL_VALIDATION_PROTOCOL.md` §8.5: recover from an independent licensed source where one covers the date; never enter zero; if any session is still unpriced, class the evaluation `incomplete`, with no headline metric of any kind and no promotion proposal. Priced-session metrics, the dates and two observed-range scenarios are still shown, labelled descriptive `[K1]` |
| Alternatives | (a) Let an evaluation keep a headline when it survives the two observed-range scenarios. This was the revision 3 text. It is withdrawn: the scenarios are not bounds, so surviving them proves nothing. (b) Leave unpriced sessions out and show the count only. That hides a possible bias behind a count. (c) An ex-ante bound on a missing return, built from a named broker's written margin terms and the exchange price-limit rules. Not available now: it needs H-05 and sources that have not been read |
| Consequence of the default | One unrecovered session leaves the whole evaluation without a headline and unable to support promotion. Recovery depends on a second source, which the data plan has only for an overlap period (`FINAL_DATA_AND_LICENCE_DECISION.md` §2) |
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
| PA-14 | §2.6 as written. Not approved |
| **Question** | **Do you accept the §2.6 treatment of a missing bar while a position is open?** |

## H-15 — How a day with a missing opening bar is recorded (F-AX5, F-BX2) · NOT APPROVED

| | |
|---|---|
| Research resolves | F-A1 and F-B1 send no order when an opening-range bar or the 09:30 bar is missing. Recorded as zero, that covers two different things: a market that did not trade, and a data file with a hole. In the second case a system with complete data would have formed its signal and may have traded, so the outcome is unknown (`FINAL_STRATEGY_SPEC_REGISTER.md` §2.7) `[P2]` |
| Needs you | Whether a day whose opening bar is missing by data gap is unpriced instead of zero |
| Recommended default | Record by cause (`by_cause`). Verified halt or verified no-trade minute: no trade, zero return, flagged and listed. Data gap or no evidence: no return recorded, after a recovery attempt from a second licensed source. The trading rule itself is unchanged |
| Alternatives | Stricter (`unpriced_any`): any missing opening bar leaves the session unpriced, whatever the cause. Simpler, and it discards days on which the evidence shows the market did not trade. The revision 4 behaviour, zero whatever the cause, is withdrawn and is not offered |
| Consequence of the default | With H-13, one unrecovered data gap in an opening bar makes the whole evaluation incomplete. Opening bars exist in every session, so more minutes now matter: five or six a session for Strategy A and one for Strategy B. Recovery needs a second source, which the data plan has for an overlap period only |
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
| Added in revision 6 | Case 5 now covers a previous session in which no trade printed for any verified reason: a halt for the whole session, a whole session of verified no-trade minutes, or a mixture. Revision 5 named the halt only and sent the others to the data-gap case. One data-gap or unclassified minute still gives no recorded return. The register also now states what the public code does when the last bar or the whole day is absent, which revision 5 marked as not verified `[Q3]` `[Q5]` |
| PA-16 | `carry_verified`, §4.8 as written. Not approved |
| **Question** | **Do you accept the §4.8 rule for a missing or invalid previous-session close, including carrying the close from the same session under verified evidence?** |

---

## Not decisions — settled unless you object

- `E0` is an idealised reference and never the promotion result; `E1` is the bar-only result of record. Both are reference prices, not fills `[J1]`.
- `E1` reads nothing from bar 09:35 (A) or from the bar that starts at the decision time (B). It is causally admissible for a total delay under 60 seconds, counted from the end of the decision bar to the order being live `[C1]` `[D1]`. It is a next-bar-open proxy: a market order live in the intervening minute would execute earlier, at a price bars do not show `[J1]`.
- `E2` (Strategy A only: check on the 09:35 close, fill at the 09:37 open) is a sensitivity, accepted in review on 27 December. It is reported apart from the `E1` headline and counted in the trial ledger `[C1]` `[D1]`.
- A fill at or beyond the stop stands and is not rejected after the fact. It is closed at a later price, never at the entry print. With bars the exit is priced by two conditional scenarios, the next bar's open (the result of record) and an adverse one; neither is called a fill or a bound `[C2]` `[D2]`.
- A missing bar at a fill reference is classed as a verified halt, a verified no-trade minute, or a data gap. A data gap is never priced at the next observed bar `[D3]`. Three choices inside that rule are **not** settled and are not on this list: they are H-11, H-12 and H-13 `[J4]`. The handling of a missing bar while a position is open is H-14, also not settled `[K3]`. Nor are the record for a day with a missing opening bar (H-15) or the previous-close rule (H-16) `[P1]` `[P2]`. Nor is the window rule for Strategy B (H-07) `[Q1]`.
- To be proposed for prospective tracking a candidate must meet your H-08 minimum effect on the published sample. A merely positive result is not enough `[D4]`.
- Planned risk of zero or less sends no order, logged `[C3]`.
- No minimum number of days, sessions or trades is a promotion condition `[C5]`.
- Target rule kept as two paper specs (touch, through); executable spec requires trade-through.
- No mirrored stop, no minimum stop distance, no fill-bar volume in sizing.
- No numeric replication tolerance; no fixed trade-count threshold.
- DSR as a diagnostic; PBO only if selecting among variants; CPCV not used.
- The independent implementer sees spec text only.
- No broker connection, no live or paper order code, no Reddit collection in this phase.
