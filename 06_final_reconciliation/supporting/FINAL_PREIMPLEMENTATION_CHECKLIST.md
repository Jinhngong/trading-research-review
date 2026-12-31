# FINAL_PREIMPLEMENTATION_CHECKLIST.md

**Final reconciliation — prerequisites in dependency order.** Prepared 26 December 2026.

Until 28 December 2026 nothing on this list had been started. On that day you gave G-1 and G-2 (`FINAL_USER_DECISIONS.md`, "Approvals on record"). They authorise synthetic-only development, which is items 3.1 to 3.6, and nothing that touches real data, a vendor or a broker `[AA1]`. Items 1.10 to 1.12 were done the same day, so gate S0 is passed. When revision 10 was issued no project code had been written; the status of each later item is kept in `07_synthetic_prototype/GATE_STATUS.md`. Completing this list is not approval to implement; every other stage needs your go-ahead.

Legend for the "Blocked by" column: **—** nothing; **You** a decision in `FINAL_USER_DECISIONS.md`; **Vendor** a written vendor answer; **Broker** a written broker answer.

Gate names (S0–S6, F0, F1, R0–R11 `[AA2]`) are those in `FINAL_VALIDATION_PROTOCOL.md` §1.

**Revision 1, 27 December 2026.** Corrected by `FINAL_CORRECTION_ADDENDUM.md`. Changed passages carry a tag from `[C1]` to `[C5]`. The text as issued on 26 December is kept in `as_issued_2026-12-26/`.

**Revision 2, 27 December 2026.** Corrected by `FINAL_CORRECTION_ADDENDUM_R2.md`; tags `[D1]` to `[D4]`. Revision 1 is kept in `revision_1_2026-12-27/`.

**Revision 3, 27 December 2026.** Corrected by `FINAL_CORRECTION_ADDENDUM_R3.md`; tags `[J1]` to `[J4]`. Revision 2 is kept in `revision_2_2026-12-27/`.

**Revision 4, 27 December 2026.** Corrected by `FINAL_CORRECTION_ADDENDUM_R4.md`; tags `[K1]` to `[K4]`. Revision 3 is kept in `revision_3_2026-12-27/`.

**Revision 5, 27 December 2026.** Corrected by `FINAL_CORRECTION_ADDENDUM_R5.md`; tags `[P1]` and `[P2]`. Revision 4 is kept in `revision_4_2026-12-27/`.

**Revision 6, 27 December 2026.** Corrected by `FINAL_CORRECTION_ADDENDUM_R6.md`; tags `[Q1]` to `[Q5]`. Revision 5 is kept in `revision_5_2026-12-27/`.

**Revision 7, 27 December 2026.** Corrected by `FINAL_CORRECTION_ADDENDUM_R7.md`; tags `[U1]` to `[U4]`. Revision 6 is kept in `revision_6_2026-12-27/`.

**Revision 8, 27 December 2026.** This file was not changed in revision 8.

**Revision 9, 28 December 2026.** Corrected by `FINAL_CORRECTION_ADDENDUM_R9.md` after an audit of the whole package; tags `[Z1]`, `[Z4]`, `[Z5]` and `[Z7]`. Revision 8 is kept in `revision_8_2026-12-27/`.

**Revision 10, 28 December 2026.** Changed by `FINAL_CORRECTION_ADDENDUM_R10.md`, which records your approvals G-1 and G-2 and puts into force the gate structure they accept; tags `[AA1]` and `[AA2]`. No trading rule, fixture output or decision status changed. Revision 9 is kept in `revision_9_2026-12-28/`.

**Revision 10.1, 29 December 2026.** Changed by `FINAL_CORRECTION_ADDENDUM_R10_1.md`, after a review of what the synthetic prototype showed; tags `[AB1]`. No trading rule and no decision status changed, and nothing is approved. Revision 10 is kept in `revision_10_2026-12-28/`.

**Revision 10.1.3, 31 December 2026.** Changed by `FINAL_CORRECTION_ADDENDUM_R10_1_3.md`, after the audit of specification version 0.6.2 (`08_independent_audit_v0.6.2/`) and your words "Make the corrections"; tags `[AD1]` to `[AD3]`. No trading rule and no decision status changed, and nothing is approved. Revision 10.1.1 is kept in `revision_10_1_1_2026-12-30/`. Revision 10.1.2 changed the prototype folder only.

---

## Stage 0 — Review of this package

| # | Item | Who | Blocked by |
|---|---|---|---|
| 0.1 | Send the package for external review: `FINAL_RECONCILIATION_REPORT.md`, the latest correction addendum and `FINAL_SUPPORTING_FILES_COMBINED.md`, which holds the seven supporting files `[Z7]` | You | — |
| 0.2 | Record corrections from that review in a dated addendum that gives every revised passage. Then update the affected passages in place, each tagged, and keep the as-issued copies `[C4]` | Assistant | 0.1 |

## Stage 1 — Decisions that unblock synthetic work `[C4]`

**1.0. Needed to start the synthetic prototype (gate S0) `[AA1]` `[AA2]`.**

| # | Item | Who | Blocked by |
|---|---|---|---|
| 1.10 | Give G-1 (go-ahead for synthetic-only project code) and G-2 (the gate structure of `FINAL_CORRECTION_ADDENDUM_R9.md` §8.3). Given on 28 December 2026 | You | — |
| 1.11 | Record G-1 and G-2 word for word in a dated record, and write the configuration register (`07_synthetic_prototype/`). Done on 28 December 2026 | Assistant | 1.10 |
| 1.12 | Review the configuration register. Gate S0 passes when you have. Done on 28 December 2026, in the words "Reviewed, pass S0" | You | 1.11 |

**1A. Needed to freeze the research specification (gate F0). Until revision 9 these stood at gate S0 and held up items 3.1–3.6. They no longer do `[AA2]`.**

| # | Item | Who | Blocked by |
|---|---|---|---|
| 1.1 | Answer H-06 (both B signals?) | You | — |
| 1.2 | Answer H-07, all three parts: the band window and what a data gap in either window does; the `B2` volatility window; an open position at a `W-strict` decision with no band `[Q1]` `[U1]` `[U2]` | You | — |
| 1.3 | Agree the structure of H-08 (numbers come later) | You | — |
| 1.7 | Answer H-17, questions (a) and (b): account equity after a session with no recorded return; whether the fixed-reference companion is registered `[U3]`. An answer here does not give the F-B12 confirmation, which is item 1.8 `[Z1]` | You | — |
| 1.5 | Record the answers to 1.1–1.3, 1.7 and 1.14 `[AD3]`, and to item 4.10, in a dated decisions file (gate F0, with item 1.9; until revision 9 this was gate S0, without 4.10) `[AA2]` | Assistant | 1.1–1.3, 1.7, 1.14, 4.10 |
| 1.8 | Give or withhold the separate F-B12 confirmation under H-17: how a code file's sessions count outside the reconciliation table. A yes to H-17 (a) or (b) does not give it. It is not a condition of S0; your answer is recorded at F0 `[AA2]`. It is needed for item 3.3 to write the second output of fixture B-63 and one clause of B-55, and for item 3.6 to check the other-output clause of assertion 21 (VAL §1) `[Z1]` | You | — |
| 1.9 | Record the F-B12 answer in the same decisions file `[Z1]` | Assistant | 1.8 |
| 1.13 | Answer the ten points found while the prototype was built (DEC, after H-18). Five are needed at F0 and the others before the second step of F1. No Phase S gate waits for them `[AB1]`. The two further questions after them: `SSR` before the second step of F1, `R2-GAP` before item 5.2 is judged `[AD2]` `[AD3]` | You | — |
| 1.14 | Answer H-11 and H-12 for `B0-paper`, `B1-paper` and `B2-paper`, which carry both settings and are frozen before R3 `[AD3]` | You | — |

**1B. Needed only before the run zone is built (gate S6, then R1). Does not hold up 1A or items 3.1–3.6.**

| # | Item | Who | Blocked by |
|---|---|---|---|
| 1.4 | Answer H-09 (second account or separate machine) | You | — |
| 1.6 | Record the H-09 answer in the same decisions file | Assistant | 1.4 |

H-05 is not in Stage 1. The two reference margin scenarios run in parallel with no broker named; H-05 is item 4.6.

## Stage 2 — Letters you may send in parallel (no data, no purchase)

Drafts are in `FINAL_DATA_AND_LICENCE_DECISION.md` §6 and `FINAL_RECONCILIATION_REPORT.md` §4. I do not send them.

| # | Item | Who | Blocked by |
|---|---|---|---|
| 2.1 | Answer H-01 (will you write and wait?) | You | — |
| 2.2 | Send the Alpaca questions | You | 2.1 |
| 2.3 | Send the archive-vendor questions (provenance, bar construction, licence date) | You | 2.1 |
| 2.4 | Check whether you have institutional access to a research database | You | — |
| 2.5 | Tell me your Claude plan and training setting (H-10) | You | — |
| 2.6 | If you have a broker in mind (H-05), send the margin questions to it | You | H-05 |
| 2.7 | Confirm the TQQQ split dates from the fund sponsor's own page | Assistant, reading a public page | — |
| 2.8 | Identify an official source of trading-halt records and read its terms (SPEC §2.5) `[D3]` | Assistant, reading public pages | — |
| 2.9 | Identify the official exchange calendar, with early closes, for every year of the sample, and read its terms (SPEC §6 item 17) `[Z5]` | Assistant, reading public pages | — |
| 2.10 | Identify the source of the SPY dividend record (SPEC §4.8) and of the official record of market-wide halts (SPEC §6 item 25), and read their terms `[Z5]`. For the four halts of March 2020 the record is read `[AD1]` | Assistant, reading public pages | — |

## Stage 3 — Possible with no market data at all (Phase S)

| # | Item | Gate | Who | Blocked by |
|---|---|---|---|---|
| 3.1 | Split the spec register into one versioned file per spec ID, each with its configuration block; hash each | S1 | Assistant drafts, you review | 1.12 `[AA2]` |
| 3.2 | Write the evidence register and the trial-ledger schema with the five run classes | — | Assistant | — |
| 3.3 | Author synthetic fixtures and expected outputs from the spec text | S2 | A session that will not write the engine | 3.1; for the second output of B-63 and one clause of B-55 also 1.9 `[Z1]` |
| 3.4 | Build the engine against the fixtures | S3 | Main session | 3.1; your go-ahead to write code, given as G-1 `[AA1]`; 3.3 before the gate can pass `[Z5]` |
| 3.5 | Build the independent implementation from spec text only | S4 | Independent implementer, blind | 3.1; your go-ahead, given as G-1 `[AA1]`; 3.3 before the gate can pass `[Z5]` |
| 3.6 | Run the causality tests on synthetic data | S5 | Main session | 3.4; for the other-output clause of assertion 21 also 1.9 `[Z1]` |
| 3.7 | Create the run zone and pass the eight reachability checks | part of R1 | You, with instructions from me | 1.6 `[C4]` |
| 3.8 | Build the runner with manifest validation and refusals; exercise it on synthetic data only | S6 | Main session writes; you install in the run zone | 3.4, 3.7 |
| 3.9 | Set up release signing with a key that needs your presence | — | You | 3.7 |
| 3.10 | Set up the run log, hash chain and an external anchor location | — | You | 3.7 |
| 3.11 | Read-only audit of specs, engine and fixtures | — | Auditor session | 3.4, 3.5 |
| 3.12 | Freeze. Re-issue and hash the spec files with the recorded answers; rewrite any fixture whose expected output changed; re-run 3.4 to 3.6 and 3.11 on the frozen configuration. The paper, notebook and code files first; the `-exec` files in a second step once item 4.9 is answered `[AA2]` | F1 | As for 3.1 to 3.6 and 3.11 | 1.5, 1.9, 3.4 to 3.6; for the second step also 4.9 |

Until revision 9, items 3.1 to 3.6 all stood behind item 1.5, and so behind H-17 as well as H-06, H-07 and the H-08 structure. From revision 10 they stand behind item 1.12 only, and are built on the provisional configuration of the register `[AA2]`. The equity rule is still part of every spec file (3.1), of the fixture set (3.3), of both engines (3.4, 3.5) and of the causality assertions (3.6) `[U3]`. Each of those is therefore provisional until H-17 is recorded at F0 and item 3.12 has re-run them. H-17 here means questions (a) and (b). The separate F-B12 confirmation (items 1.8 and 1.9) holds up only the code-file outputs outside the reconciliation table: the second output of fixture B-63, one clause of B-55 and the other-output clause of assertion 21 (VAL §1). A yes to (a) or (b) does not release them `[Z1]`.

Stage 3 writes code. This document does not authorise it. Your approval G-1 of 28 December 2026 does, for synthetic-only work: items 3.1 to 3.6 `[AA1]`. It authorises no real market data, vendor download, broker connection, purchase, paper order or live order. Items 3.7 to 3.10 concern the run zone and wait for H-09.

The division of gate S0 proposed in `FINAL_CORRECTION_ADDENDUM_R9.md` §8 is in force from revision 10: you accepted it as G-2 on 28 December 2026 `[AA2]`. A parameterised synthetic prototype may begin once item 1.12 is done, before item 1.5. At revision 9 this was a proposal `[Z5]`.

## Stage 4 — Blocked by written answers or by your decisions

| # | Item | Gate | Blocked by |
|---|---|---|---|
| 4.1 | Choose the Strategy A source (H-02) | — | Vendor (2.2 or 2.3), You |
| 4.2 | Decide Strategy B history: partial from 2016, or the optional paid 2007–2015 path (H-03) | — | You; Vendor for the paid path |
| 4.3 | Decide on quote data (H-04) | — | You; Vendor |
| 4.4 | Fix the permitted output tier per source (H-10) | — | Vendor (2.2, 2.3), You (2.5) |
| 4.5 | Record the rights answers | R0 | 4.1–4.4 |
| 4.6 | Fix the margin scenario before the R4 grid is fixed; obtain `M-broker-written` if any result is to be called achievable (H-05). Until then `M-1x` and `M-maint-ref` run side by side `[C4]` | — | You; Broker (2.6) |
| 4.7 | Fix the short-sale restriction rule and locate assumption. The rule is question `SSR` in DEC `[AD2]` | — | You for the rule; Broker for the locate part |
| 4.8 | Any purchase | — | You. Not recommended until 2.3 is answered |
| 4.9 | Answer H-11 and H-12 for the `-exec` files, and H-14 `[AD3]`: order lifetime, the no-trade minute, a missing bar in an open position. Until then H-11 and H-12 are declared parameters, H-14 is specified at its default, and none is approved `[Z5]` `[J4]` `[K3]` | — | You |
| 4.10 | Answer H-13, H-15, H-16 and H-18: sessions with no recorded return, how a day with a missing opening bar is recorded, Strategy B's previous-session close, and a bar missing after the entry in a paper file. Until then H-15, H-16 and H-18 are declared parameters, H-13 is specified at its default, and none is approved `[Z5]` `[P1]` `[P2]` | — | You |

## Stage 5 — Real data, inside the run zone only (Phase R)

| # | Item | Gate | Blocked by |
|---|---|---|---|
| 5.1 | Finish and re-verify the run zone with the data vendor's network route as the only outbound path | R1 | 3.7, 4.5 |
| 5.2 | Ingest; data contract; bar-convention proof; halt records and gap classes (SPEC §2.5); quality audit; a recovery attempt from the second source for every `G-data` gap in a regular session, the 16 warm-up sessions of Strategy B included `[D3]` `[J3]` `[K3]` `[Q4]` | R2 | 5.1, 2.7 to 2.10 `[Z5]` `[AD3]`; the answer to `R2-GAP` before the gate is judged `[AD3]` |
| 5.3 | Source reconciliation and baseline replication on W1 | R3 | 5.2, 4.10 `[P1]` `[P2]`, 3.12 `[AA2]` |
| 5.4 | Cost and execution stress on W1. Bar-level entry prices are proxies, not fills `[J1]` | R4 | 5.3, 4.6, 4.7, 4.9 `[Z5]`, the second step of 3.12 `[AA2]` |
| 5.5 | **Set the H-08 numbers** (hurdle, cost range, horizon, and the items of VAL §8.2 step 6 `[Z4]`). The hurdle is also the promotion bar in VAL §10 `[D4]` | — | 5.4, You |
| 5.6 | Neighbourhood, breakdowns, statistics and the power statement | R5–R7 | 5.4 for R5 and R6; 5.5 for R7 `[Z5]` |
| 5.7 | Read-only audit | R8 | 5.6 |
| 5.8 | Single W3 run from a pre-registered manifest | R9 | 5.7 |
| 5.9 | Freeze record; anchor the log head | R10 | 5.8, You |
| 5.10 | Prospective tracking | R11 | Separate approval; later phase |

## Not on this list

Broker connection, order code of any kind (paper or live), position sizing for real money, Reddit collection, futures versions of either strategy, and any strategy variant beyond the registered specs.
