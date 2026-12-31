# FINAL_VALIDATION_PROTOCOL.md

**Final reconciliation — validation protocol.** Prepared 26 December 2026.
A proposal for review. Nothing here has been run.

This file supersedes `VALIDATION_PROTOCOL.md` (Medium) and Part 2 of `HIGH_ARCHITECTURE_AND_VALIDATION_REVISIONS.md` (High) as the working draft; those files are unchanged. Spec IDs, entry levels (`E0`, `E1`, `EQ`), cost models (`CM-bar`, `CM-quote`), scenario labels (`S1`, `S2`), margin scenarios and run classes are defined once, in `FINAL_STRATEGY_SPEC_REGISTER.md` (cited as SPEC §n). The run zone and event-ledger fields are defined in `FINAL_ARCHITECTURE_AND_THREAT_MODEL.md` (cited as ARCH §n).

**Revision 1, 27 December 2026.** Corrected by `FINAL_CORRECTION_ADDENDUM.md`. Changed passages carry a tag from `[C1]` to `[C5]`. The text as issued on 26 December is kept in `as_issued_2026-12-26/`.

**Revision 2, 27 December 2026.** Corrected by `FINAL_CORRECTION_ADDENDUM_R2.md`; tags `[D1]` to `[D4]`. Revision 1 is kept in `revision_1_2026-12-27/`.

**Revision 3, 27 December 2026.** Corrected by `FINAL_CORRECTION_ADDENDUM_R3.md`; tags `[J1]` to `[J4]`. Revision 2 is kept in `revision_2_2026-12-27/`.

**Revision 4, 27 December 2026.** Corrected by `FINAL_CORRECTION_ADDENDUM_R4.md`; tags `[K1]` to `[K4]`. Revision 3 is kept in `revision_3_2026-12-27/`.

**Revision 5, 27 December 2026.** Corrected by `FINAL_CORRECTION_ADDENDUM_R5.md`; tags `[P1]` and `[P2]`. Revision 4 is kept in `revision_4_2026-12-27/`.

**Revision 6, 27 December 2026.** Corrected by `FINAL_CORRECTION_ADDENDUM_R6.md`; tags `[Q1]` to `[Q5]`. Revision 5 is kept in `revision_5_2026-12-27/`.

**Revision 7, 27 December 2026.** Corrected by `FINAL_CORRECTION_ADDENDUM_R7.md`; tags `[U1]` to `[U4]`. Revision 6 is kept in `revision_6_2026-12-27/`.

**Revision 8, 27 December 2026.** Corrected by `FINAL_CORRECTION_ADDENDUM_R8.md`; tags `[Y1]` and `[Y2]`. Revision 7 is kept in `revision_7_2026-12-27/`.

**Revision 9, 28 December 2026.** Corrected by `FINAL_CORRECTION_ADDENDUM_R9.md` after an audit of the whole package; tags `[Z1]` to `[Z7]`. Revision 8 is kept in `revision_8_2026-12-27/`.

**Revision 10, 28 December 2026.** Changed by `FINAL_CORRECTION_ADDENDUM_R10.md`, which records your approvals G-1 and G-2 and puts into force the gate structure they accept; tags `[AA1]` and `[AA2]`. No trading rule, fixture output or decision status changed. Revision 9 is kept in `revision_9_2026-12-28/`.

**Revision 10.1, 29 December 2026.** Changed by `FINAL_CORRECTION_ADDENDUM_R10_1.md`, after a review of what the synthetic prototype showed; tags `[AB1]` and `[AB3]`. No trading rule and no decision status changed, and nothing is approved. Revision 10 is kept in `revision_10_2026-12-28/`.

**Revision 10.1.1, 30 December 2026.** Changed by `FINAL_CORRECTION_ADDENDUM_R10_1_1.md`, after your review of the published revision 10.1; tag `[AC1]`. No trading rule and no decision status changed, and nothing is approved. Revision 10.1 is kept in `revision_10_1_2026-12-29/`.

**Revision 10.1.3, 31 December 2026.** Changed by `FINAL_CORRECTION_ADDENDUM_R10_1_3.md`, after the audit of specification version 0.6.2 (`08_independent_audit_v0.6.2/`) and your words "Make the corrections"; tags `[AD1]` to `[AD3]`. No trading rule and no decision status changed, and nothing is approved. Revision 10.1.1 is kept in `revision_10_1_1_2026-12-30/`. Revision 10.1.2 changed the prototype folder only.

---

## 1. Gates

A gate is passed only when its artefact exists. A later gate never repairs an earlier one.

**Phase S — synthetic only. No market data, no vendor, no key.**

| # | Gate | Artefact | Pass condition |
|---|---|---|---|
| S0 | Prototype configuration recorded `[AA2]` | Your go-ahead to write synthetic-only project code (G-1) and your acceptance of this gate structure (G-2), in a dated record; and the configuration register, written down. Both are in `07_synthetic_prototype/` `[AA1]`. Until revision 9 this gate was "Specification decisions recorded" `[C4]` `[U3]`; that content is now gate F0 | The record and the register exist, and you have reviewed the register |
| S1 | Spec drafts reviewed | One file per spec ID, hashed | You have reviewed them. Not yet a freeze |
| S2 | Fixtures written | Synthetic bar files and one expected trade list per spec per fixture | Written from the spec text by someone who has not seen the engine |
| S3 | Engine matches fixtures | Test report | Exact match |
| S4 | Independent implementation matches fixtures | Test report | Exact match, and trade lists identical to the engine's on a larger synthetic set |
| S5 | Causality tests on synthetic data | Perturbation and ledger report | All assertions in §3 hold |
| S6 | Run-zone prototype `[C4]` | Your answer to H-09, written down. A runner with no vendor connection that refuses out-of-range manifests | H-09 is on record before the zone is created; refusals demonstrated |

Every artefact of S1 to S5 is labelled *prototype, provisional configuration*. A pass at S3, S4 or S5 is a pass on that configuration. It is not reported as a match to a frozen specification `[AA2]`.

Which decisions each gate needs `[C4]`:
- **S0** needs your approvals G-1 and G-2 and the configuration register, and no H-numbered answer `[AA2]`. **S1 to S5 (specifications, fixtures, engines, causality tests)** need no H-numbered answer either. Every open decision is a named setting in the configuration register: it is built at its provisional default and at each defined alternative, and it is labelled. Until revision 9 these gates stood behind H-06, H-07, H-17 and the H-08 structure `[U3]`. Those answers are now needed at F0. The separate F-B12 confirmation is needed at F0 as well and not before: S2 and S5 can pass without it, with the outputs that rest on it listed as withheld `[Z1]`. The H-08 structure changes no fixture; the cost-scenario labels in every `-exec` file are reviewed at S1 as provisional labels.
- **S6 and R1 (the run zone)** need H-09. H-09 is not needed for S0 to S5.
- **H-05 is not needed for any Phase S gate.** `cap_d` is a parameter that the fixtures set directly, and `M-1x` and `M-maint-ref` run side by side with no broker named. H-05 is needed when the margin dimension of the grid is fixed, before R4, and before any result is called achievable.
- H-01 to H-04 and H-10 belong to Phase R.
- **H-11, H-12, H-13 and H-14 are not needed for any Phase S gate** `[J4]` `[K3]`. H-11 is the declared parameter `lifetime_rule` and H-12 the declared parameter `notrade_record` (SPEC §2.5); the fixtures state the expected output under each setting of both (A-29 to A-34). H-13 and H-14 are specified at their default only: the alternatives in DEC have no named setting and no fixture output, so choosing one of them means new fixtures first `[Z5]`. H-14 is needed before R4, the first `-exec` run on real data. So are H-11 and H-12 for the `-exec` files. For `B0-paper`, `B1-paper` and `B2-paper` those two are needed at F0 `[AD3]`: the three files carry `lifetime_rule` and `notrade_record` as open settings, an order of theirs can meet a missing decision bar, and they are frozen and run before R4. Your answers there may be the same as for the `-exec` files or not. H-13 is needed before R3: since revision 5 a paper file can hold an unpriced session, and R3 reports figures that need the completeness rule of §8.5. Earlier revisions said R4 for all four `[Z5]`. None is approved.
- **H-15 and H-16 are not needed for any Phase S gate** `[P1]` `[P2]`. Each is a declared parameter with a default, and the fixtures state the expected output under each setting. They are needed before R3, the first run of any file on real data, because paper files use both rules. Neither is approved.
- **H-18 is not needed for any Phase S gate** `[Z2]` `[Z3]`. It is the declared parameter `paper_gap_rule` (SPEC §2.6), with one defined setting, `as_exec`, and fixtures A-51 and B-64. It is needed before R3, because it governs the paper files. Not approved.
- **F0 collects every answer needed before R3 `[AA2]`:** H-06, H-07, the H-08 structure, H-13, H-15, H-16, H-17, H-18, the F-B12 confirmation, and H-11 and H-12 for the three Strategy B paper files `[AD3]`. Where a bullet above says a decision is needed before R3, it is recorded at F0. H-14, and H-11 and H-12 for the `-exec` files, are recorded before the second step of F1, which comes before R4. Points IC-75 and IC-83, cases 7b and 7c, join F0 for the three paper files only if you choose a longer order lifetime than `F-AX3` or the setting `nextbar_fill` there. Under the other settings none of the three can occur `[AD3]`.
- **H-07 now covers both Strategy B windows and what a data gap in either does** `[Q1]`. It is needed at F0. Until revision 9 it was needed for S0 `[AA2]`.
- **H-07 has three parts** `[U1]` `[U2]`: (a) the band window; (b) the daily-volatility window of `B2`; (c) an open position at a `W-strict` decision with no band. F0 needs all three `[AA2]`.
- **H-17 is needed at F0** `[U3]` `[AA2]`. It decides what `A` is after a session with no recorded return (SPEC §0.3). H-11 to H-16 each decide the outcome of one order or one session, and a fixture can state the expected output under each setting. H-17 decides the figure from which every later session of a run is sized, in every file of both strategies. Until revision 9 it was therefore taken at S0, before the spec files were reviewed. Under the gates in force from revision 10, Phase S builds SPEC §0.3 as the provisional rule, with `fre` as a defined alternative, and every artefact that rests on it says so: the meaning of `A` at S1; the state-transition fixtures at S2 (A-44 to A-50, B-52 to B-57, and the clause of B-33 that refers to SPEC §0.3) `[Z1]`; the engine reports at S3 and S4; and assertions 19 and 20 at S5. None of these is settled, and no engine is reported as matching a frozen specification, until the answer is recorded at F0 and F1 has re-run them. A different answer to question (a) is the largest rework a decision can cause: the equity state rule in both implementations and about thirteen fixtures. Revision 6 said the open point blocked only the fixtures in which a priced session follows an unpriced one. That understated it: no engine is complete without the rule.
- **The code-file fixtures B-58 to B-63 divide in two `[Z1]`.** Their reconciliation-table outputs, which are B-58 to B-62 and the first output of B-63, are the listings' own arithmetic. They are read from the source. They do not wait on H-17 or on F-B12. Four things rest on F-B12, because each says how a code-file session counts outside the reconciliation table: the second output of B-63, which is every other output of a code file; the clause of B-55 that begins "for every other purpose"; the other-output clause of assertion 21, which says that no figure of the reconciliation table appears in another output for a session rule 7 leaves unpriced; and the two sentences of §8.5 about `literal_skipped_row`. They need two things: an answer to H-17 question (a), and your separate confirmation of F-B12 (DEC H-17). A yes to question (a) or (b) is not that confirmation. Neither is a yes to H-13. Until it is given, those outputs are not written, that clause is not checked, and no code file is reported as matching outside its reconciliation table. S2 and S5 can pass without them, with each listed as withheld. Nothing else in S1 to S5 waits for it.
- **Status when revision 10 was issued, 28 December 2026 `[AA1]`.** You gave G-1 and G-2 on that day. They are recorded word for word in DEC ("Approvals on record") and in `07_synthetic_prototype/S0_RECORD_2026-12-28.md`, and the configuration register is written (`07_synthetic_prototype/CONFIGURATION_REGISTER.md`). You reviewed the register the same day, in the words "Reviewed, pass S0", and S0 is passed. F0 is not passed: H-06, H-07, H-13, H-15, H-16, H-17, H-18, the H-08 structure and the F-B12 confirmation are unanswered. No other gate was passed, and no project code had been written. From here on the status of every gate is kept in one place, `07_synthetic_prototype/GATE_STATUS.md`. This file states the gates and does not track them.
- **The division of S0 proposed in `FINAL_CORRECTION_ADDENDUM_R9.md` §8 is in force from revision 10 `[AA2]`.** You accepted it on 28 December 2026 (G-2). It lets a parameterised synthetic prototype start before the answers that F0 needs, with every open decision carried as a labelled setting and no result citable. At revision 9 it was a proposal `[Z5]`. The tables of this section are now that structure.
- **Ten points found while the prototype was built also wait for your answer `[AB1]`.** They are listed in DEC ("Points found while the prototype was built"), with the reading that is built and the gate each is needed at. No Phase S gate needs them: the built reading is provisional and labelled. A specification cannot be frozen at F1 with one of them open, so they are answered with the F0 decisions, or before the second step of F1 where DEC says so.
- **Two further questions stand after them in DEC `[AD2]` `[AD3]`:** `SSR`, on short sales under a restriction, needed before the second step of F1; and `R2-GAP`, on a gap whose cause is never found, needed before gate R2 is judged. No Phase S gate needs either.
- **When a definition and a report are needed `[AD3]`.** A figure is defined before the first run that reports it (§8.1). A report is built, and passes its tests on synthetic data, before it is issued. F1 waits for what its row names, and that is no report. Six outputs must exist before any strategy runs on real data: the run log with the trial ledger, the output screening, the comparison of the two sources, the suspect prints of §5, and the unpriced sessions with the label that keeps a headline off an incomplete result. The full list is in section 5 of `07_synthetic_prototype/reports/REPORTING_REQUIREMENTS.md`. R4 waits for the runs that its list of cells names (§5), and for no other.

**Controls on Phase S `[AA2]`.** These are the controls of `FINAL_CORRECTION_ADDENDUM_R9.md` §8.4, with the conditions you attached to G-1 and G-2.
1. No market data, no vendor, no key and no broker at any point before R0 to R2. Phase S code reads hand-built synthetic bars only. G-1 and G-2 authorise no real market data, vendor download, broker connection, purchase, paper order or live order.
2. Every output carries the words *prototype, provisional configuration* and the full list of settings it ran with. A synthetic output is not a research result. None is cited, and none enters the trial ledger (§8.4 of this file).
3. A setting is in one of four states, and the label travels with every output: **provisional default** (a recommendation, awaiting your answer); **defined alternative** (has a fixture output; built so the fixture can be checked; unregistered); **not built** (no fixture output; built only if you approve it for testing); **settled** (a source fact or an accepted rule). Every unresolved decision stays labelled as unresolved.
4. No hypothesis and no sensitivity is registered by being built. An unapproved alternative is never described as a registered strategy. Registration happens only at F0, by your recorded answer.
5. The independent implementer sees specification text only. It does not see the primary engine or its outputs.
6. A later gate never repairs an earlier one. F1 re-runs S3 to S5 and does not inherit their passes.

**Phase F — freeze of the research specification. Synthetic only; no market data `[AA2]`.**

| # | Gate | Artefact | Pass condition |
|---|---|---|---|
| F0 | Decisions recorded | Your answers to H-06; H-07 (all three parts); the H-08 structure; H-13; H-15; H-16; H-17 (questions (a) and (b)); H-18; H-11 and H-12 for `B0-paper`, `B1-paper` and `B2-paper` `[AD3]`; and the separate F-B12 confirmation, given or withheld; in a dated decisions file. This is what S0 was until revision 9, with H-13, H-15, H-16, H-18 and F-B12 added | Exists |
| F1 | Research specification frozen | The spec files re-issued with the recorded answers and hashed; every fixture whose expected output changed, rewritten; S3, S4 and S5 re-run on the frozen configuration | Both implementations match the frozen fixtures, and all assertions in §3 hold. The paper, notebook and code files are frozen here, before R3. The `-exec` files are frozen the same way in a second step before R4, once H-14, and H-11 and H-12 for those files, are recorded `[AD3]` |

**Phase R — real data. Blocked until the rights gate and the run zone exist.**

| # | Gate | Artefact | Pass condition |
|---|---|---|---|
| R0 | Data rights in writing | Vendor answers on use, storage, AI exposure, derived outputs, deletion | Covers the output tier you intend to use |
| R1 | Run zone built | ARCH §3 checklist | Every reachability test passes |
| R2 | Data contract and quality audit | Manifest, audit report, bar-convention proof per vendor, the exchange calendar with early closes, the split and dividend records `[AD3]`, halt records and the gap-class table of SPEC §2.5 `[D3]`, and a recovery attempt from a second licensed source for every `G-data` gap in a regular session `[J3]` `[K3]` | No unexplained gaps in the sample; every gap in a regular session has a class. Passing this gate does not mean the series is complete: an explained gap is still missing (SPEC §2.6) `[K3]`. Whether a gap whose cause is never found fails this gate, or passes with its session unpriced, is open: question `R2-GAP` in DEC `[AD3]` |
| R3 | Source reconciliation and baseline replication (window W1) | Reconciliation report (§4) | Steps 1–2 exact; the rest explained. Requires F1 `[AA2]` |
| R4 | Cost and execution stress | Full grid (§5) | Every cell reported. Requires the second step of F1, for the `-exec` files `[AA2]` |
| R5 | Pre-registered neighbourhood | Full response surface (§6) | Every cell reported |
| R6 | Breakdown, concentration, capacity | Report (§7) | Exists |
| R7 | Statistics and power statement | Report (§8) | Published before W3 or W4 is opened |
| R8 | Read-only audit | Findings memo | No open blocking finding |
| R9 | Historical implementation check (window W3) | One run from a pre-registered manifest | Run once |
| R10 | Freeze record | One signed tag over specs, engine, protocol and data contract | Exists; W4 starts at the next session |
| R11 | Prospective evaluation (window W4) | Scheduled reports | Separate approval; later phase |

Passing S4 or R3 step 2 is necessary and not sufficient. Two implementations written from the same spec can share the same conceptual error. Source reconciliation, synthetic edge cases and event-time audits remain separate gates.

---

## 2. Synthetic fixtures

Hand-built one-minute series with known answers. Each fixture stores one expected trade list **per spec ID**. Where a spec's rule does not apply, the expected output says so.

**Strategy A**

| # | Situation | What differs by spec |
|---|---|---|
| A-1 | Up first candle, down first candle, flat first candle | All: long, short, no trade |
| A-2 | Open equals close but high differs from low | All: no trade |
| A-3 | 09:35 open at or beyond the stop | Paper files: no trade, logged. Notebook files: beyond the stop, mirrored stop and trade taken; exactly at the stop, the distance is zero, the share count is zero and the day is flat `[Z2]`. `-exec` at `E0`: fill stands; flag `filled_through_stop`; exit priced at `O[09:36]` less `s_stop`, never at `O[09:35]` `[C2]` |
| A-4 | One-cent stop distance | All: size set by the cap; no minimum-distance rejection |
| A-5 | Stop reached inside a bar | Paper: exit at the stop. `-exec`: stop less `s_stop` |
| A-6 | Bar opens beyond the stop | All: bar open (then `s_stop` for `-exec`) |
| A-7 | Stop and target in one bar | All: stop; flag |
| A-8 | High exactly equals the target | `.touch`: fill. `A-nb2026`: its level is the coded expression in doubles (SPEC §1.3). The fixture states the high against that figure: a high equal to it fills, and a high at the decimal target that falls below it does not `[Z2]`. `.through` and `A-nb2025` (with a target set): no fill. `-exec`: no fill |
| A-9 | Bar opens beyond the target | Paper and notebooks: bar open. `-exec`: the limit price |
| A-10 | Early-close session, with vendor bars after 13:00 present | Paper and `-exec`: exit at the calendar close, later bars ignored. `A-nb2025`: uses them. `A-nb2026`: removes them with its own calendar step (SPEC §1.3) `[Z7]` |
| A-11 | A one-minute bar missing among 09:30–09:35 | Missing among 09:30–09:34: paper and `-exec` no trade; notebooks use the next rows. Bar 09:35 missing: paper files no trade; `E1` unaffected by the absence itself, because it does not read that bar (a halt known at the decision is A-53) `[Z2]`; `E2` sends no order; at `E0` it is the fill reference and follows SPEC §2.5. A missing 09:36 at `E1` also follows SPEC §2.5 (A-29 to A-32) `[C1]` `[D3]`. How each no-trade case is recorded depends on the gap class: A-41 and A-42 `[P2]` |
| A-12 | Split day for TQQQ | Sizing on as-traded prices; no phantom gap |
| A-13 | Change only `O[09:35]` | `-exec` share count unchanged |
| A-14 | Change only the volume of the fill bar | No order size changes in any spec |
| A-15 | Bar 09:35 closes beyond the stop | `E1`: bar 09:35 is not an input, so the order is sent and fills at `O[09:36]`. Two cases: `O[09:36]` inside the stop gives an ordinary trade; beyond it gives A-16. `E2`: no order; `skipped_through_stop` `[C1]` |
| A-16 | `E1` fill at `O[09:36]` beyond the stop | Fill stands; `filled_through_stop`. `SX-next` at `O[09:37]` less `s_stop`; `SX-adv` from `min(L[09:36], O[09:37])` for a long and `max(H[09:36], O[09:37])` for a short. Both carry `fill_class = conditional_bar_scenario`. The entry and exit reference prints differ `[C2]` `[D2]` |
| A-17 | Short entry on a flagged short-sale-restriction session | Default rule: no entry; zero return; `short_restriction`. The flag counts only if the restriction was carried over from the previous session, or was triggered at a time that, with `δ_feed` added, is not later than `decision_ts`. A restriction triggered after the decision leaves the entry in place `[Z2]` |
| A-18 | Long and short mirrors of A-3 to A-9 | — |
| A-19 | Cap binds for a long but a lower cap binds for a short | Share counts follow the side's cap |
| A-20 | Fill exactly at the stop (`R_real = 0`), long and short | Same treatment as A-16 `[C2]` |
| A-21 | Fill beyond the stop in a fill bar that has one print (`O = H = L = C`) | `SX-next` at the next bar's open. The result is not a zero-move round trip `[C2]` |
| A-22 | Fill beyond the stop; the next bar opens back inside the stop | `SX-next` still at the next bar's open; the position is not re-opened; the result may be a gain; flag kept `[C2]` |
| A-23 | Fill beyond the stop; the next bar is missing | One expected output per gap class, from the closing-order table of SPEC §2.5. `G-halt`: exit at the open of the first bar after the recorded resumption, `exit_after_halt`. `G-notrade`: the next bar that exists, `exit_ref_delayed`. `G-data`: no exit price, no return recorded, `data_quality_unresolved` `[C2]` `[D3]` |
| A-24 | Long with `R_plan = 0`: `C[09:34] = L1` while `C[09:34] > O[09:30]`. Needs an opening bar whose open lies below its own low | `-exec`: no order; `no_order_zero_risk`. Paper files: F-A3 applied to their own entry price. Notebooks: as coded `[C3]` |
| A-25 | Short with `R_plan = 0`: `C[09:34] = H1` while `C[09:34] < O[09:30]` | Mirror of A-24 `[C3]` |
| A-26 | `R_plan < 0`, long and short, by the same construction | `-exec`: no order; `no_order_zero_risk` `[C3]` |
| A-27 | 09:34 close equal to the range extreme on the side away from the stop (long: `C[09:34] = H1`; short: `C[09:34] = L1`), well-formed bars | Ordinary trade; `R_plan > 0` `[C3]` |
| A-28 | Change every field of bar 09:35 | `E1`: order, size, fill and result identical. `E2`: only the pre-submission check can change. `E0`: the fill follows `O[09:35]`; the size is unchanged `[C1]` |
| A-29 | Fill-reference bar missing; `G-halt` known at the decision (notice available by `decision_ts`) | No order; `no_order_halt`; zero return `[D3]` |
| A-30 | Fill-reference bar missing; `G-halt` not known at the decision: one case where it begins later, one where its notice arrives after `decision_ts` | Order sent; `execution_unobservable`; no return recorded. `SG-reopen` output: `lifetime_rule = SG-reopen`, the extended `entry_expiry_ts`, and a fill at the open of the first bar after the recorded resumption `[D3]` `[J2]` |
| A-31 | Fill-reference bar missing; `G-notrade` | Order cancelled at `entry_expiry_ts`; `entry_expired_no_print`; zero return. `SG-nextbar` output: `lifetime_rule = SG-nextbar`, the extended `entry_expiry_ts`, and a fill at the open of the next bar that exists. Each other H-12 setting has its own expected output: next-bar fill of record, and no return recorded `[D3]` `[J2]` `[J4]` |
| A-32 | Fill-reference bar missing; `G-data`, and the same gap with no class supplied | `data_quality_unresolved`; no return recorded; no output fills at the next observed bar `[D3]` |
| A-33 | Declared delays at `E1` and `E2`: a total of exactly 60 s; a total of zero; a `δ_wait` that alone takes the total past 60 s; and a valid set with `δ_wait > 0` | The first three manifests are refused. The fourth runs, with `order_live_ts` strictly earlier than `fill_ref_bar_start_ts` `[D1]` |
| A-34 | `SG-reopen` where trading does not resume in the session; `SG-nextbar` where no later bar exists in the session | No fill under the sensitivity either. The output of record is unchanged and carries `lifetime_rule = F-AX3` `[J2]` |
| A-35 | A `G-data` gap at a fill reference: one that a second licensed source covers, one that it does not | Covered: priced by the ordinary rules from the second source, `recovered_second_source`. Not covered: `data_quality_unresolved`, no return recorded, never zero `[J3]` |
| A-36 | A result series with unpriced sessions where both observed-range scenarios of §8.5 leave the sign and the H-08 comparison unchanged | Cell classed `incomplete` all the same. No headline metric of any kind; not eligible for a promotion proposal. Priced-session metrics, dates and both scenarios shown, labelled descriptive `[J3]` `[K1]` |
| A-37 | The same series with every unpriced session recovered from the second source | Cell classed `complete_recovered`; headline metrics with the recovered count `[J3]` `[K1]` |
| A-38 | A position is open and a later bar is missing, by class | `G-halt`: carried, `carried_through_halt`; the first bar after the resumption is tested by the ordinary rules. `G-notrade`: carried, `carried_through_notrade`. `G-data`, or no class supplied: no return recorded, `data_quality_unresolved`, even where the bars on both sides lie inside the stop and the target `[K3]` |
| A-39 | A `G-data` gap after the position has closed; and a `G-data` gap in an open position that the second source covers | First: no effect. Second: priced by the ordinary rules, `recovered_second_source` `[K3]` |
| A-40 | The last regular bar is missing, by class | `G-halt` at the close: no return recorded, `execution_unobservable`. `G-notrade`: exit at the close of the latest existing bar, `scheduled_exit_carried`. `G-data`: no return recorded `[K3]` |
| A-41 | A bar among 09:30–09:34 is missing, by class. Paper and `-exec` | `G-halt` or `G-notrade`: no order, zero return, `no_trade_opening_verified`, listed. `G-data`, or no class supplied: no order, no return recorded, `data_quality_unresolved`, `gap_context = opening_input`. The same `G-data` bar present in the second source: priced by the ordinary rules, `recovered_second_source`. Two bars missing, one verified and one `G-data`: no return recorded. Setting `unpriced_any`: no return recorded in every case `[P2]` |
| A-42 | Bar 09:35 is missing, by class. Paper file (its entry bar) and `E2` (its decision bar) | As A-41 for each. `E1` is unaffected by the absence itself, because it does not read that bar `[P2]`. If the cause is a halt known at the decision, A-53 applies `[Z2]` |
| A-43 | A result series in which one session is as the `G-data` case of A-41; the same series with that bar classed `G-halt` | First: cell classed `incomplete`, no headline metric (§8.5). Second: cell classed `complete`; the day is a zero and is listed as a verified no-trade day `[P2]` |
| A-44 | Three sessions. Session 1 is priced, with a gain. Session 2 has no recorded return: in `A1-exec`, the `G-data` case of A-38; in `A1-paper`, a `G-data` opening bar (A-41), which leaves a paper file unpriced under SPEC §2.7 whatever H-18 decides `[Z2]`. Session 3 has complete data and a signal | Session 2 reads `equity_status = known`. In `A1-exec` it is sized from `A_0` plus the result of session 1; in `A1-paper` no order is modelled in it. In both, session 3 reads `unknown`: direction, `P_ref`, `R_plan`, stop, target, the fill reference, the exit, the result per share and the term that would set the size are recorded; `N` is empty; no dollar result; no return; `equity_unknown`. No row sizes session 3 from the equity after session 1 or from `A_0` `[U3]` |
| A-45 | As A-44, then session 3 has a flat first candle (A-1) and session 4 has a signal | Session 3: zero return, recorded, with `equity_status = unknown` on the row. Session 4: `equity_unknown`, no return. The status does not return to `known` after the zero `[U3]` |
| A-46 | As A-44, with the missing bar of session 2 present in the second source at R2 | Session 2 is priced, `recovered_second_source`. `equity_status = known` in every session. Session 3 is sized from the equity after session 2. The cell is `complete_recovered` `[U3]` |
| A-47 | The series of A-44 run as the companion `fre`, if H-17 registers it | Sessions 1 and 3 are sized from `A_ref = A_0` and priced. Session 2 has no recorded return. The run has its own trial-ledger row, class `sensitivity`, and its cell is `incomplete`. No figure of it appears in the compounding file's cell `[U3]` |
| A-48 | `A1-exec`. As A-44, and in session 3 a bar is missing with `G-data` while the position is open (A-38) | Session 3 has no recorded return and carries both flags, `equity_unknown` and `data_quality_unresolved`. It is counted once as unpriced. No result per share is recorded, because the exit is unknown `[U3]` |
| A-49 | `A1-exec`. As A-44, with session 3 in turn: (a) `R_plan ≤ 0`; (b) a halt known at the decision (`no_order_halt`); (c) an opening order that ends without a fill by a result SPEC §2.5 records as zero under the settings in force; (d) a planned risk so large that the share count would round to zero at a small equity and not at a large one | (a) to (c): zero return, recorded, with `equity_status = unknown` on the row; no position would be opened at any equity. (d): `equity_unknown`, no return; whether the count is zero depends on `A` `[U3]` |
| A-50 | `A1-exec` and a Strategy B file. The first session of the run has no recorded return | Session 1 reads `known` with `A = A_0`. Every later session reads `unknown`. No row after session 1 holds a share count `[U3]` |
| A-51 | `A1-paper`, both target variants. A-38 and A-40 again, on the paper file `[Z2]` | Under `paper_gap_rule = as_exec`, the provisional default of H-18: the outputs of A-38 and A-40, with the paper file's own stop, target and last close. A price that SPEC §2.6 supplies for a missing bar keeps the flag and fill class given there. No other setting has an expected output |
| A-52 | `A` is known. (a) The risk term and the cap term both give less than one share. (b) `A` is zero or negative at the start of the session `[Z2]` | No order; zero return, recorded; `no_order_zero_size`; `equity_status` stays `known`. Contrast A-49 (d), where `A` is unknown |
| A-53 | `A1-exec` at `E1`. A halt begins at 09:34:58 and ends at 09:35:40. Bar 09:36 exists. Two declarations of the delays: (i) `decision_ts` = 09:35:10, with the halt in force and known; (ii) `decision_ts` = 09:35:45, after the halt has ended `[Z2]` | (i) No order; `no_order_halt`; zero return, as A-29. The fill-reference bar that exists is not used. (ii) The order is sent and priced at `O[09:36]` in the ordinary way. The declared delays change whether an order is sent and never the proxy price (SPEC §2.5) |
| A-Q1 | Only if `CM-quote` is ever built: synthetic quote stream with an entry fill beyond the stop | Exit at the first eligible quote stamped later than `fill_ts + λ_stop`; never the quote that filled the entry. `λ_stop` is the declared time from the entry fill to the closing order being live `[C2]` `[D2]` |

**Strategy B**

| # | Situation | What differs by spec |
|---|---|---|
| B-1 | 14 identical prior sessions | Bands equal the reference price times one plus or minus the known constant |
| B-2 | Gap up; gap down | Upper band anchored to the higher of open and prior close; lower band to the lower |
| B-3 | Band crossed at 10:17 and held | Entry at the 10:30 decision, not before |
| B-4 | Outside at 10:30, inside at 10:42, outside at 11:00 | Position held throughout in every baseline |
| B-5 | Above the band, below VWAP | `B1-paper`: enters, then alternates. `B1-code`: no entry. `B0`: enters and holds |
| B-6 | Above the upper band at 11:00, below the lower at 11:30 | `B0`: long to short at one decision, as two orders (F-B6) `[Z3]`. `B1`: close then open; two orders |
| B-7 | Close exactly on the band; exactly on VWAP | No entry in any file. A position already held: code files and `.code` close it, because the signal is 0; `B0-paper` keeps it; `B1-paper` and `.text` keep it, because the stop test is strict (SPEC §4.1) `[Z3]` |
| B-8 | Fewer than 14 prior sessions | Paper and `-exec`: no trading. Code files: trading starts with 13 |
| B-9 | Half-day inside the window | Two expected outputs, one per setting of `window_rule`; `W-partial` is not registered and has none; `band_window_status` and the 14 source dates checked. By cause: B-32 to B-37 `[Q1]`. Under `W-strict`, a position open at 13:30 follows `strict_undefined_action` (B-49) `[U2]` |
| B-10 | Known daily returns | Three share counts: paper (14 to `t−1`, floor), MATLAB (15, round), Python (14 to `t−2`, round). The fixture avoids a share count exactly halfway between two integers, where the two languages round differently (SPEC §4.10) `[Z3]` |
| B-11 | Too little history for the daily volatility | Paper and `-exec`: a warm-up session; no order; `vol_window_status = insufficient_history`; outside the evaluated sample. Code files: 4× on the 15th and 16th days of the file. Volatility undefined by a verified absence: B-38 `[U1]`. Volatility that is unknown because of a data gap: B-39 `[Q2]` |
| B-12 | Ex-dividend day | Band anchor differs between paper and code readings |
| B-13 | 09:30 bar missing | Paper and `-exec`: no trading that session. Code files: first available bar. How the session is recorded depends on the gap class: B-25 `[P2]` |
| B-14 | Early-close session with later vendor bars | Calendar bounds in paper and `-exec` |
| B-15 | `E0` against `E1` | Fill from bar `τ` or bar `τ + 1 min`; never the decision bar's close in `-exec`. The decision reads only bars that end at or before `τ` `[C1]` |
| B-16 | Long cap and short cap differ | Share count changes on a reversal |
| B-17 | Change every field of bar `τ`, the bar that starts at the decision time | `E1`: decision, size, order and fill identical. `E0`: the fill follows `O` of bar `τ` `[C1]` |
| B-18 | Bar `τ + 1 min` missing when the order opens a position | Four expected outputs, as A-29 to A-32 `[D3]` |
| B-19 | Bar `τ + 1 min` missing when the order closes a position, and on a reversal | Closing order: three expected outputs, as A-23. Reversal: the closing leg follows the closing-order table and the opening leg the opening-order table `[D3]` |
| B-20 | Declared delays at `E1`, as A-33, with `Δ` counted from `τ` | Same refusals; the valid set has `order_live_ts` strictly earlier than `τ + 60 s` `[D1]` |
| B-21 | As A-34 to A-37, for Strategy B opening orders and cells | Same expected outputs `[J2]` `[J3]` |
| B-22 | The decision bar is missing, by class | `G-halt` or `G-notrade`: `p[τ]` is the close of the latest existing bar, `decision_price_carried`; the decision is taken, stop check included. `G-data`: no return recorded, `data_quality_unresolved` `[K3]` |
| B-23 | A bar that is not a decision bar is missing before the last decision, by class | `G-halt` or `G-notrade`: VWAP computed without it; no other effect. `G-data`: no return recorded for the session `[K3]` |
| B-24 | The last regular bar is missing; and a `G-data` gap after the last decision's fill that is not the last regular bar | First: as A-40. Second: no effect on the result; logged `[K3]` |
| B-25 | The 09:30 bar is missing, by class. Paper and `-exec` | As A-41, with one bar. A cell containing the `G-data` case: `incomplete`, as A-43 `[P2]` |
| B-26 | The last regular bar of session `t − 1` is missing; the latest existing regular bar is 15:52; by class | `G-halt` or `G-notrade` for every minute 15:53–15:59: `PC_raw` is the 15:52 close, `pc_status = carried`, `pc_carried`. Any of those minutes `G-data` or unclassed: session `t` has no recorded return, `data_quality_unresolved`, `gap_context = previous_close`. Changing any bar of session `t − 2` does not change `PC_raw` `[Q5]`. Setting `strict`, verified case: no trading in `t`, zero, `no_trade_pc_undefined` `[P1]` |
| B-27 | The last regular bar of `t − 1` exists and its close is zero, negative, not a number, or outside the bar's low-to-high range; and a valid close far from the previous bar's | Invalid: session `t` has no recorded return; the value is not replaced by the bar's open, high or low. Far but valid: used as it is `[P1]` |
| B-28 | Session `t − 1` closed at 13:00. The file also holds vendor bars from 13:00 to 15:59 | `PC_raw` is the close of bar 12:59, `pc_status = last_bar`. No later bar is used. With bar 12:59 missing: B-26 applies, counted to 13:00. Code file: the bar stamped 15:59 is used, as the notebook does `[P1]` |
| B-29 | The last regular bar of `t − 1`, in two sources | Primary has it, second lacks it: primary used; logged. Primary lacks it, second (unadjusted, with convention proof) has it: `pc_status = recovered`, `recovered_second_source`, session `t` priced. Primary lacks it, second holds only an adjusted series: not used; no recorded return. Both have it and differ: primary used; difference reported; result unchanged `[P1]` |
| B-30 | Session `t` is an ex-dividend date; `PC_raw` comes from B-26 (carried) and from B-29 (recovered) | `.text` and paper files use `PC_raw`. `.code` and code files use `PC_raw` less the dividend, subtracted once. No dividend amount in the record for that date: `.code` has no recorded return for `t`. A code file keeps its literal figure, computed with a dividend of zero as the listings do, with `literal_input_status = unresolved`; outside the reconciliation table the session is unpriced under rule 4 of SPEC §4.10, which is pending H-07 part (a). `.text` is unaffected `[P1]` `[Z3]` |
| B-31 | Session `t − 1` has no regular bar at all, by cause | Verified halt for the whole session: `pc_status = undefined`, no trading in `t`, zero return, `no_trade_pc_undefined`. Data gap or no class: no recorded return for `t`. The close of `t − 2` is not used in either case `[P1]` |
| B-32 | `W-substitute`. For the 14:30 decision of session `t`, window session `t − 3` has no value at bar 14:29 because of a market fact: (a) it closed at 13:00; (b) the bar is missing with `G-halt`; (c) the bar is missing with `G-notrade` | The observation is passed over and recorded with its status. The 14 slots are `t − 1`, `t − 2` and `t − 4` to `t − 15`. `band_window_status = substituted`. The session is priced by the ordinary rules. Changing bar 14:29 of `t − 15` changes `σ`; changing it in `t − 16` does not change that `σ` `[Q1]` |
| B-33 | `W-substitute`. As B-32, but the bar is missing with `G-data`, or with no class, or its close is invalid; and, separately, bar 09:30 of `t − 3` is missing with `G-data` | `band_window_status = unresolved` at the 14:30 decision. No older session is used. Session `t` has no recorded return: `data_quality_unresolved`, `gap_context = band_window`. The same holds for each of the 14 sessions after `t − 3`; the 15th has a `complete` band window, and SPEC §0.3 then decides what it records (B-52) `[U3]`. A cell containing one of them is `incomplete`. With bar 09:30 missing, all twelve decisions are unresolved `[Q1]` |
| B-34 | `W-substitute`. As B-33, and the missing bar is present in the second source | Unadjusted, with a convention proof: the observation is `recovered` and takes its slot; `recovered_second_source`; the session is priced; the cell is `complete_recovered`. Adjusted series only: not used; as B-33 `[Q1]` |
| B-35 | `W-strict`. The three market-fact cases of B-32 | `band_window_status = undefined_market_fact` at the 14:30 decision. No position is opened; `band_undefined_market_fact`. A position that is already open follows `strict_undefined_action` (B-49 to B-51) `[U2]`. The session is priced. The same for each of the 14 sessions after `t − 3`. The cell is `complete` `[Q1]` |
| B-36 | `W-strict`. (a) The `G-data` case of B-33, every other window observation valid. (b) The same, and window session `t − 5` closed at 13:00 | (a) `unresolved`; no recorded return, as B-33. (b) `undefined_market_fact`: the verified absence decides, whatever the missing bar holds. No position is opened, an open one follows `strict_undefined_action`, and the session is priced `[Q1]` `[U2]` |
| B-37 | Status of one observation. (a) Bar 09:30 of a window session is missing with `G-notrade` and bar `m` with `G-data`. (b) Bar 09:30 is missing with `G-data` and bar `m` with `G-halt`. (c) Minute `m` is after that session's early close and the file holds no class for it. (d) A holiday lies between two window sessions | (a) `absent_notrade`. (b) `absent_halt`. (c) `absent_calendar`. In each, `W-substitute` passes the session over and the window is `substituted`. (d) The holiday takes no slot and has no status `[Q1]` |
| B-38 | `B2-paper`, `B2-exec.text` and `B2-exec.code`. Session `t − 4` has no close on verified evidence: no trade printed in it. Separately, session `t − 4` closed at 13:00 | No close: `vol_window_status = undefined_market_fact` in all three files. No trade in `t`; zero return; `no_trade_vol_undefined`. No return is formed between the closes of `t − 5` and `t − 3`, and changing the close of `t − 16` changes nothing in session `t`. The same holds for the 15 sessions `t − 3` to `t + 11`; session `t − 3` also has no previous close (B-42); session `t + 12` is `complete`. With that absence and, in the same 15 sessions, a close missing with `G-data`: still undefined by rule; the verified absence decides. Early close: not a missing value; the 12:59 close is used and the status is `complete` `[Q2]` `[U1]` |
| B-39 | `B2-paper` and `B2-exec`. The last regular bar of session `t − 4` is missing with `G-data`, or its close is invalid. Run once on a session `t` whose decisions open a position, and once on one whose decisions open none | `vol_window_status = unresolved`. First run: no recorded return; `data_quality_unresolved`, `gap_context = vol_window`. Second run: zero by rule, priced, status kept on the row. Neither F-B5 nor 4× is applied. The window is unresolved for the 15 sessions after `t − 4`. The same bar present in an unadjusted second source: `recovered`; priced (B-48) `[Q2]` |
| B-40 | The last regular bar of session `s` is absent with `G-data`, in each of the three calculations. Separately, that bar is present and its close is not a finite number | Paper window: unresolved for sessions `s + 1` to `s + 15`. `B2-code-matlab`: the literal figure uses the last bar present on day `s`; `literal_input_status = unresolved` for `s + 1` to `s + 16`. `B2-code-py`: the same for `s + 2` to `s + 16`, and for `s + 1` through the previous close. No file sizes at 4× because of the absent bar. Close not finite: the paper window is unresolved over the same sessions; both code files carry `literal_input_status = unresolved` over theirs. By inference the literal sizing is 4× while the window holds that return; this is confirmed against the code before the fixture is written, because whether the loaders drop such a row is NOT VERIFIED `[Q2]` `[Q3]` |
| B-41 | Code files. Bar 14:29 of day `t − 3` is absent from the file: (a) by a verified market fact; (b) by `G-data` or with no class. (c) A whole calendar session `s` is absent from the file with no verified cause | The literal figure is the same in (a) and (b): the code takes the next older row. (a) `literal_input_status = resolved`. (b) `unresolved`; `literal_input_unresolved`; the session counts as unpriced and the cell is `incomplete`; the literal figure appears in the reconciliation table only, labelled. (c) Both windows reach one day further back and one daily return spans two sessions; `unresolved` for every session whose literal calculation used or passed over that day: `s + 1` to `s + 14` through the band in every code file, and to `s + 16` through the volatility in both `B2` code files `[Q3]` |
| B-42 | Session `t − 1` has no regular bar. Every regular minute is `G-notrade`, with feed coverage shown for each. The same file with every minute `G-halt` | Both: `pc_status = undefined`; no trading in `t`; zero return; `no_trade_pc_undefined`. The outputs are identical. The close of `t − 2` is not used `[Q5]` |
| B-43 | Session `t − 1` has no regular bar. A halt record covers 09:30 to 11:00; every later minute is `G-notrade` | As B-42 `[Q5]` |
| B-44 | As B-43, but one minute has class `G-data` or no class. Separately, that minute is the last regular minute and its bar is present in an unadjusted second source. Separately again, the second source holds a bar for a minute the primary classes `G-notrade` | First: session `t` has no recorded return; `data_quality_unresolved`, `gap_context = previous_close`; the cell is `incomplete`. Second: `pc_status = recovered`; session `t` is priced. Third: the class is contradicted; the minute is `G-data` and recovery applies `[Q5]` |
| B-45 | The data file starts 14, 15 and 16 sessions before `t0`, with no gap | 14: the paper band is defined at `t0`; `B2-paper` has `insufficient_history`, sends no order, and `t0` is a warm-up session outside its evaluated sample; the code band uses 13 observations; both code files size at 4×. 15: `B2-paper` is defined; the code band uses 14 observations; both code files still size at 4×. 16: every file is fully formed `[Q4]` |
| B-46 | `B2-paper`, `B2-exec.text` and `B2-exec.code`. The last regular bar of each of the sessions `t − 15` to `t − 1` exists and is valid. A weekend and a holiday fall among them | `vol_window_status = complete`. `vol_window_source_dates` lists exactly 15 closes, `t − 15` to `t − 1`, and 14 return intervals, each from one calendar session to the next: `(t − 15 → t − 14)` to `(t − 2 → t − 1)`. The weekend and the holiday take no slot. Divisor 13. The three files hold the same `σd`. The paper file caps the leverage term at 4 and the `-exec` files at `cap_d` `[U1]` |
| B-47 | The same 15 sessions, with the close of `t − 4` absent on verified evidence. The fixture carries a two-column table: the closes and intervals read under `V-consecutive`, and those the unregistered `V-span` would have read | `V-consecutive`: the sessions read are `t − 15` to `t − 1`; `t − 4` has status `absent_verified`; the intervals `(t − 5 → t − 4)` and `(t − 4 → t − 3)` cannot be formed; `undefined_market_fact`; no `σd` and no share count. For comparison only: `V-span` would have read `t − 16` to `t − 5` and `t − 3` to `t − 1`, and formed the interval `(t − 5 → t − 3)`, which covers two sessions. The engine output holds no such interval, reads no close of `t − 16`, and holds no figure labelled `V-span` `[U1]` |
| B-48 | As the first run of B-39, with the missing last bar of `t − 4` present in the second source: (a) unadjusted, with a convention proof; (b) as an adjusted series only | (a) The close is `recovered`; all 14 intervals are one-session; `vol_window_status = complete`; `recovered_second_source`; session `t` is priced in `B2-paper` and in both `B2-exec` files; the cell is `complete_recovered`. (b) Not used; as B-39 `[U1]` |
| B-49 | `W-strict`. Session `t − 3` closed at 13:00. In session `t` a long is opened at the 10:00 decision and is still open at 13:00. Run under `strict_undefined_action = exit` and under `hold`. Mirrored for a short | The bands at the decisions up to 13:00 are `complete`; from 13:30 on they are `undefined_market_fact`. `exit`: one closing order at the 13:30 decision, priced like any closing order of the file (paper files at `p[13:30]`; `E1` at the open of bar 13:31); `closed_band_undefined`; no order from 14:00 to 15:30; the session is priced. `hold`: no order from 13:30 to 15:30; no stop check; `held_band_undefined` at each; the scheduled final exit closes the position; the session is priced. The two results differ. Under `W-substitute` the same session has a band at every decision and neither flag `[U2]` |
| B-50 | `W-strict`. Bar 11:29 of session `t − 3` is missing with `G-halt`; there is no other absence. In session `t` a long is open at the 11:30 decision. Separately, the file is flat at 11:30 | Open, `exit`: closed at the 11:30 decision. At 12:00 the band is `complete` and the ordinary rules apply from flat, so a new long is opened if `p[12:00]` is above the upper band (and above VWAP under the `B1-code` rule). Open, `hold`: unchanged at 11:30; at 12:00 the ordinary stop check applies to the position held. Flat: no order at 11:30 under either setting; `band_undefined_market_fact` `[U2]` |
| B-51 | `W-strict`, the `B1-paper` rule, `exit`. A long is open at a decision with no band and (a) `p[τ]` below VWAP, (b) `p[τ]` above VWAP | Closed in both, with `closed_band_undefined`. The exit does not depend on VWAP. No output evaluates half of the stop `[U2]` |
| B-52 | `B1-paper` and both `B1-exec` files. Three sessions. Session 2 has no recorded return (an unresolved band window, B-33). Session 3 has complete inputs and a signal that opens a position | Session 2 reads `equity_status = known`. Session 3 reads `unknown`: bands, VWAP, signals, decisions, reference prices and the result per share are recorded; the share count is empty; no dollar result; no return; `equity_unknown`. No row sizes session 3 from the equity before session 2 or from `A_0` `[U3]` |
| B-53 | `B2-paper` and both `B2-exec` files. As B-52, with a `complete` volatility window in session 3. Separately, session 3 opens no position at any decision | First: `σd` and the leverage term are recorded; no share count is formed from them; `equity_unknown`. Second: zero return, recorded; `equity_status = unknown` on the row; session 4 still reads `unknown` `[U3]` |
| B-54 | Three sessions, no gap. (a) Sessions 1 and 2 are warm-up sessions. (b) Session 2 is a verified no-trade day (`no_trade_pc_undefined`). (c) Session 2 has no signal | (a) Session 3 reads `equity_status = known` with `A = A_0`. (b), (c): `A` is unchanged by session 2 and session 3 reads `known` with the same `A` `[U3]` |
| B-55 | Code files. Session 2 has `literal_input_status = unresolved`; session 3 has `resolved`. Separately, a complete file of 17 days | First: both are sessions of the run that the listing processes. Session 3 keeps its literal figure, sized from the equity that session 2's literal result wrote (B-60, B-61) `[Y1]`, in the reconciliation table only, labelled "literal, equity from an unresolved session"; for every other purpose rules 3 and 4 of SPEC §0.3 apply to it. Second: days 2 to 14 are skipped and never written; day 15 is sized from the starting capital, as in both listings; in the two `B2` code files days 15 and 16 size at 4× and day 17 from `σd` (SPEC §4.10) `[U3]` `[U4]`. The clause "for every other purpose" rests on F-B12 and is written only once that confirmation is given (§1) `[Z1]` |
| B-56 | As A-46 and A-47, for a Strategy B file | Same expected outputs `[U3]` |
| B-57 | `B2-paper` and both `B2-exec` files. Session `t` has `vol_window_status = undefined_market_fact` (B-38). In the same session, in turn: (a) the previous close is unknown; (b) bar 09:30 is missing with `G-data`; (c) a band window is `unresolved` at one decision | In each: no trade, zero return, `no_trade_vol_undefined`; the session is priced; the next session reads `equity_status = known`. The gap stays in the data-quality record. A `B1` file given the same session, which does not read `σd`, has no recorded return in each `[U1]` `[U3]` |
| B-58 | Python code files. A synthetic file of 20 days with finite prices throughout. Bar 12:49 is absent on days 3 to 6. Day 18 holds one bar only, at 12:49. Every other day has every regular minute. In the fixture's gap-class table every absent bar is a verified market fact: `G-notrade` on days 3 to 6, and a halt record on each side of the one bar of day 18. The prices are set so that days 15 to 17 trade and leave an equity `E17`, different from `AUM_0`, in row 17 | On day 18 minute 12:49 has 13 earlier rows, of which 12 hold a move. The only `sigma_open` of day 18 is therefore missing, and the day is skipped. On days 15 to 17 `sigma_open` is missing at 12:49 only, which is not a decision minute. The strategy table has rows for days 1 to 20. Rows 1 to 14 and row 18 are never written: each holds a missing return and `AUM_0`. Day 15 is sized from `AUM_0` (row 14), and days 16 and 17 from rows 15 and 16. Day 19 is sized from `AUM_0` (row 18), not from `E17`. Its return is its net result over `AUM_0`, and row 19 holds `AUM_0` plus that result. Day 20 is sized from row 19. `literal_row`: `not_in_loop` for day 1; `skipped` for days 2 to 14 and 18; `processed` for 15 to 17, 19 and 20. `literal_aum_source`: `unwritten` for 15 and 19; `written` for 16, 17 and 20. Days 19 and 20 carry "literal, equity restarted after a skipped row". `literal_input_status` is `resolved` on every day, because every absence is a verified market fact. No literal figure depends on it `[Y1]` |
| B-59 | MATLAB code files. (i) The file of B-58. (ii) The same file, except that day 18 has every regular bar from 12:49 to 15:59 and none before 12:49, under a halt record. (iii) A complete file, except that bar 09:30 is absent on day 7 by a verified market fact | (i) The first row of day 18 is the 14th row at its minute, so its `sigma_open` is missing and day 18 is skipped. `strat.AUM(18)` stays at `AUM_0` and `strat.ret(18)` stays missing. Day 19 is sized from `strat.AUM(18)`, which is `AUM_0`, not from `strat.AUM(17)`. Fields and labels as B-58. (ii) MATLAB skips day 18 again, with the same outputs: only the first row is tested. The Python code file, given file (ii), processes day 18, because the rows after 12:49 have a `sigma_open`. Its signal is zero at 12:49, row 18 is written as row 17's equity plus the day's net result, and day 19 is sized from row 18. (iii) On day 15 the 09:30 row is the 14th at its minute. MATLAB skips day 15 and first processes day 16, sized from `AUM_0`; `literal_row` is `skipped` for days 2 to 15. Python processes day 15, with a zero signal at 09:30. The two code files differ on files (ii) and (iii), and the fixture is to state both results `[Y1]` |
| B-60 | Python code files. Days 15 to 17 are processed, with equity `E17` in row 17. Day 18 has `literal_input_status = unresolved` and a `sigma_open` on at least one row. Day 19 has `resolved` (the arrangement of B-55) | Day 18 is processed. Its literal net result is computed. Row 18 holds `E17` plus that result, and its return is that result over `E17`. Day 19 is sized from row 18. `literal_row = processed` and `literal_aum_source = written` for days 18 and 19. Reconciliation table: day 18 "literal, inputs unresolved"; day 19 "literal, equity from an unresolved session" `[Y1]` |
| B-61 | MATLAB code files. As B-60, with the `sigma_open` of the first row of day 18 present | As B-60: `strat.AUM(18) = strat.AUM(17) +` the literal net result, `strat.ret(18)` is that result over `strat.AUM(17)`, and day 19 is sized from `strat.AUM(18)` `[Y1]` |
| B-62 | Code files, both languages. Day `s − 1` is processed and leaves equity `E`. Calendar session `s` has no row in the file: (a) with class `G-data` or no class; (b) because no trade printed in the whole session, with evidence for every regular minute (B-42). The next day present is `s + 1` | `all_days` has no entry for `s`, and the strategy table has no row for it: `literal_row = absent`. For `s + 1`: the previous day is `s − 1`; the previous close is the last close of `s − 1`; the daily return is the close of `s + 1` over the close of `s − 1`, less one, and covers two sessions; the band and volatility windows count rows and reach one day further back; the size is read from row `s − 1`, equity `E`, with `literal_aum_source = written`. Nothing restarts. (a) `literal_input_status = unresolved` for `s`, for `s + 1` to `s + 14`, and to `s + 16` in the `B2` code files (B-41 c). (b) `resolved` `[Y1]` |
| B-63 | B-58 to B-62 again, each with two expected outputs side by side: the reconciliation table, and every other output of the code file. The second depends on H-17 and F-B12. The first does not | B-58, and files (i) and (ii) of B-59 under MATLAB. Reconciliation: row 18 with a missing return and `AUM_0`; day 19 with its literal figures, sized from `AUM_0`; day 20 sized from row 19. Elsewhere: day 18 has no recorded return, flag `literal_skipped_row`; days 19 and 20, whose own inputs are `resolved`, are zeros if no position would be opened at any equity and otherwise carry `equity_unknown`; the cell is `incomplete`. File (ii) of B-59 under Python, and file (iii) under both: no session is unpriced, and the two outputs agree. B-60 and B-61. Reconciliation: every literal figure, labelled. Elsewhere: day 18 unpriced, `literal_input_unresolved`; days 19 and 20 fall under rules 3 and 4 of SPEC §0.3, a zero only if no position would be opened at any equity. B-62 (a). Reconciliation: no row for `s`; literal figures for the later days. Elsewhere: `s` and the sessions that pass over it are unpriced, and the sessions after those fall under rules 3 and 4 of SPEC §0.3. B-62 (b): the two outputs agree, with `s` a zero by a verified fact. In every case a later session whose own `literal_input_status` is `unresolved` is unpriced, whatever else applies. In no case does a literal figure change. In no case does another output hold a share count, a result or a return taken from the reconciliation table for an unpriced session `[Y1]` |
| B-64 | `B0-paper`, `B1-paper` and `B2-paper`. B-22 to B-24 again, on the paper files. B-22 to B-24 themselves are `-exec` fixtures (SPEC §2.6) `[Z3]` | Under `paper_gap_rule = as_exec`, the provisional default of H-18: the outputs of B-22 to B-24. A fill at a bar that exists is at `p[τ]` and `idealised`. A price or an order outcome that SPEC §2.5 or §2.6 supplies for a missing bar keeps the flag and fill class given there. `B0-paper` reads no VWAP, so the `G-data` case of B-23 has no effect on it and is logged. No other setting has an expected output |

Fixtures that involve a missing bar carry their own gap-class table and halt records. The engine is given the class; it never infers one from the gap `[D3]`.

---

## 3. Causality tests and the event ledger

Every signal input and every order records the ledger fields listed in ARCH §6.

Assertions:
1. For every input, `data_available_ts ≤ decision_ts`, where `data_available_ts` is the bar's end plus `δ_feed`. Equality is allowed: the 09:34 bar is available at 09:35:00. Equality does not make the next bar's open reachable; assertion 4 governs that `[C1]`.
2. For every order that is not idealised: `decision_bar_end_ts ≤ data_available_ts ≤ decision_ts ≤ order_submit_ts ≤ order_live_ts`, and `total_delay = order_live_ts − decision_bar_end_ts > 0`. For a bar-based fill, `order_live_ts < fill_ref_bar_start_ts ≤ fill_ts`, the first inequality strict. This holds for `E1` and `E2` in A and `E1` in B, each from its own decision bar `[C1]` `[D1]`.
3. Events sharing a timestamp are ordered by `event_seq`. Equal timestamps alone never establish that an order took part in a print.
4. A fill with `fill_class = next_bar_open_proxy` takes its price from the open of a bar that starts at or after `fill_ref_bar_start_ts`, which is 60 seconds after the end of the latest bar its decision read `[D1]`. No field of that bar, or of any bar between it and the decision bar, is an input to the decision, the size, or whether the order was sent. A `quote_based` fill takes a quote stamped strictly later than `order_live_ts` `[C1]`.
5. `E0` fills and paper fills carry `fill_class = idealised` with a sub-label (`zero_latency_next_print` for A paper and all `E0`; `same_print_as_decision` for B paper). They are reported as idealised references or replications and never as executable results `[J1]`. The one exception is a price or an order outcome that SPEC §2.5 or §2.6 supplies in place of a missing bar in a paper file under `paper_gap_rule`: it keeps the fill class given there `[Z2]`.
6. Order size depends on nothing with `data_available_ts > decision_ts`. The same holds for whether an order is sent, and for inputs that are not prices: a short-sale restriction flag, a halt notice, a dividend amount and the calendar each carry a `data_available_ts` and are read only if it is at or before `decision_ts` `[Z4]`.
7. No price observation is both the entry fill and an exit fill of the same trade. Every exit has a `fill_ts` strictly later than its entry's. In bars, an exit that is not at a resting order's level (`S` or `T`) takes its price from a bar that starts after the entry's fill bar starts `[C2]`. Three cases, 7a to 7c below, break this and follow from other rules of SPEC. They are let through **provisionally**. You have not approved them, and this assertion is not settled for them `[AB1]`. Any other exit in the entry's own bar is a failure. The assertion binds paper and `-exec` files. A notebook or code file takes what its code takes: on a day of exactly six rows, a notebook enters at the open of the sixth row and leaves at its close.
8. No order exists for a session where `R_plan ≤ 0`; the session carries `no_order_zero_risk` `[C3]`.
9. A closing order after a fill at or beyond the stop has `exit_live_ts − fill_ts = λ_stop > 0`. With bars, its price carries `fill_class = conditional_bar_scenario` and is never reported as a fill or as a bound `[D2]`.
10. Every missing fill-reference bar carries a `gap_class` with its evidence reference. Every opening order carries a `lifetime_rule`. Under `F-AX3`, the specification of record, no opening order has a fill at or after its `entry_expiry_ts`. Under `SG-reopen` or `SG-nextbar` the row carries that rule and its extended `entry_expiry_ts`, and the fill is before it. A `G-data` gap yields no fill price and no recorded return under any rule `[D3]` `[J2]`.
11. An `E1` or `E2` entry, in A or B, carries `fill_class = next_bar_open_proxy`. No output calls its price a fill, an executed price or an executable estimate. A `quote_based` row is a quote-based simulated execution estimate. No row is an observed fill: that term is reserved for a broker's execution record `[J1]` `[K2]`.
12. Every evaluation cell carries its count of unpriced sessions and a completeness class (§8.5). No unpriced session has a return of zero, and no headline metric is produced for a cell classed `incomplete` `[J3]`. A cell with any unpriced session is `incomplete`, and no metric of such a cell is labelled unaffected `[K1]`.
13. No stop, target or decision is evaluated across a `G-data` gap. A session with such a gap while a position is open (A), or at or before a decision that reads the affected input (B), has no recorded return unless the bar was recovered. Every affected row carries `gap_class` and `gap_context` `[K3]`.
14. A zero-return no-trade day is recorded only for a rule outcome or a verified market fact. No session is a zero-return no-trade day because an opening input or the previous close was missing by `G-data`: such a session has no recorded return unless the bar was recovered (SPEC §2.7, SPEC §4.8) `[P2]`.
15. Every Strategy B session carries `pc_status`. `PC_raw` is taken only from the last regular bar of the previous calendar session, from the latest existing regular bar of that session under verified evidence, or from a recovered bar. It is never taken from an earlier session, from a bar at or after the calendar close, or from an adjusted series `[P1]`. These limits bind paper and `-exec` files. A code file takes what the code takes, and SPEC §4.10 decides how the session counts `[Q3]`.
16. Every Strategy B decision in a paper or `-exec` file carries `band_window_status` and its source dates. No observation with status `unknown` is passed over or replaced by an older session: an `unresolved` band window at a decision that is taken gives no recorded return. A market-fact absence is passed over only under `W-substitute`, and is recorded `[Q1]`. Under `W-strict`, a decision with `undefined_market_fact` opens no position; an order sent there is a closing order with `closed_band_undefined` under `exit`, and under `hold` no order is sent there `[U2]`.
17. Every `B2` session in a paper or `-exec` file carries `vol_window_status`. Unknown volatility is never treated as volatility undefined by rule: neither F-B5 nor the 4× branch is applied to it. The 4× branch appears only in code files, on days where the code itself has no volatility figure `[Q2]`. In a paper or `-exec` file every return in the window joins the closes of two consecutive calendar sessions, and no row carries `vol_window_status = substituted` `[U1]`.
18. Every code-file session of Strategy B carries `literal_input_status`. A session with `unresolved` counts as unpriced in §8.5, whatever figure the code path produced `[Q3]`.
19. Every session and every order row carries `equity_status`. In a run with `equity_rule = compound`: a share count, a dollar result and an equity figure exist only where it is `known`, apart from a code file's literal figures in the reconciliation table (SPEC §4.10); `A` is never carried across a session with no recorded return, never reset and never estimated; a session read with `unknown` has a return only when it is zero under rule 3 of SPEC §0.3, and otherwise carries `equity_unknown` and counts as unpriced. In a `fre` run the status is `known` in every session and the sizing figure is `A_ref` `[U3]`.
20. Once `equity_status` is `unknown` in a run, it is `unknown` in every later session of that run. No output of a `fre` run appears in the cell of a compounding file `[U3]`.
21. Every calendar session of a Strategy B code file carries `literal_row`, which is `not_in_loop` for the first day of the file, and every processed day carries `literal_aum_source`. The literal equity follows the listing in every case: a processed day's row is written, a skipped day's row keeps the starting capital, an absent session has no row. The rule of SPEC §0.3 is never put in place of that arithmetic, and no figure of the reconciliation table appears in another output for a session that SPEC §4.10 rule 7 leaves unpriced. The literal equity column is not `A`: "never reset" in assertion 19 is about `A`, and the restart after a skipped row exists in the reconciliation table only `[Y1]`. The clause above about another output ("no figure of the reconciliation table appears in another output") rests on F-B12. That clause is checked only once the confirmation is given (§1) `[Z1]`.

**Exits in the entry's own bar, let through provisionally `[AB1]`.** SPEC §2.6 and the extended order lifetimes of SPEC §2.5 lead to exits that assertion 7 forbids. Revision 10 did not say so. The conflict is recorded here and in DEC. It is not resolved. Until you decide, the test lets through an exit only when every condition of one row holds, and counts each one it lets through.

| Case | Conditions, all of them | The two prices | Where it can occur |
|---|---|---|---|
| 7a. Carried scheduled exit | The exit is the scheduled exit. The last regular bar is missing with class `G-notrade`. Every regular minute after the entry's fill bar is missing, each with class `G-notrade` or `G-halt`. The price is the close of the fill bar. The trade carries `scheduled_exit_carried` and the class `conditional_bar_scenario`. In Strategy A the entry is inside the stop, and the fill bar reached neither the stop nor the target, by the file's own test of each | A Strategy B paper file entered at a decision bar's close: **one print is both the entry and the exit**, and the trade loses its costs. Any other entry: the open and the close of one bar, which can be one print or two | Every paper and `-exec` file, at the settings of record too |
| 7b. Ordinary scheduled exit | The exit is the scheduled exit, at the close of the last regular bar. The opening order was extended (`SG-reopen`, `SG-nextbar` or `nextbar_fill`), and it filled at the open of that same bar. In Strategy A the entry is inside the stop, and that bar reached neither the stop nor the target, by the file's own test of each, as in 7a `[AC1]` | The open and the close of one bar, which can be one print or two | Only under an extended order lifetime |
| 7c. Signal exit | A Strategy B paper file. The opening order was extended and filled at the open of bar `τ − 1`. The decision at `τ` closes the position at `p[τ]`, the close of that same bar | The open and the close of one bar, which can be one print or two | Only under an extended order lifetime. Not in an `-exec` file: its orders are priced after the decision |

- **What a bar cannot show `[AC1]`.** In 7b, in 7c, and in 7a after an entry at an open, the two prices are the open and the close of one one-minute bar. A bar gives four prices and a volume. It does not say how many trades the minute held, so the open and the close can be one print or two. `fill_ts` is the start of the bar for both. None of these cases is therefore evidence of two different prints, or of an exit that came after the entry. No program, fixture or test of this package claims that. The second and third sentences of assertion 7 fail for all three cases. Whether the first one holds cannot be tested on bars where the two prices are an open and a close. Revision 10.1 said here that the exit's price is observed after the entry's. That was more than a bar shows. For the same reason, the words "has one print" in fixture row A-21 (§2) describe a bar with four equal prices and say nothing about the number of trades.
- The exception covers nothing else. It does not cover an exit after a fill at or beyond the stop, whose price comes from a later bar (SPEC §2.3). It does not cover a stop or a target that the entry's bar never reached. It does not cover a session in which one minute after the entry is `G-data` or has no class, or whose last regular minute is `G-halt`: such a session has no recorded return (SPEC §2.6). It does not cover a session with any later bar: the exit is then priced in that bar.
- An exit at a resting level in the entry's own bar needs both of these: the entry was inside the level, and the bar's range reached it.
- A stop or a target that a bar reached, by the file's own test, is never passed over for a later or a scheduled exit. That holds with no bar after the entry too: an entry bar that reaches the stop gives the exit at the stop. After a fill at or beyond the stop with no later bar, there is no exit price and no recorded return (SPEC §2.5).
- `SX-adv` is a second figure beside the result of record, not an exit of the trade record. Its formula reads the fill bar and can return the entry's own print (SPEC §2.3; DEC, point IC-93). The test recomputes it and counts such cases.
- The alternatives, and what each would change, are in DEC.

Tests:
- **Future perturbation.** Randomise every price and volume after a time `T`; everything stamped at or before `T` must be identical. At least 200 values of `T`, including mid-session. The same test is run on the inputs that are not prices: a restriction flag, a halt record or a dividend amount dated after `T` changes nothing at or before `T` `[Z4]`.
- **Truncation.** Trades from data ending on day `D` must be a prefix of trades from data ending on `D + k`.
- **Fill-bar perturbation.** Change only the fill bar's open, then only its volume. No size changes in any `-exec` spec.
- **Delay boundary `[D1]`.** A manifest whose declared delays give `order_live_ts ≥ fill_ref_bar_start_ts`, or a total delay of zero, is refused for `E1` and `E2`.
- **Gap class `[D3]`.** Remove a fill-reference bar and supply each gap class in turn, then none. The outputs must differ only as SPEC §2.5 says, and with no class supplied the gap is treated as `G-data`.
- **Lifetime rule `[J2]`.** Run one missing-bar fixture under `F-AX3`, `SG-reopen` and `SG-nextbar`. Only a row whose `lifetime_rule` is an `SG` rule may have a fill at or after the F-AX3 expiry.
- **Exits in the entry's own bar `[AB1]`.** Build each of the cases 7a to 7c, and the cases next to them: one later bar kept; a halt between the entry and the close; a last regular minute of class `G-halt`; one minute with `G-data` or no class; a fill one bar before the last; the same gaps under `F-AX3`; an entry at the stop and one beyond it; a stop, a target or both reached in the entry's bar, or in a later bar with nothing after it; an entry's bar with four equal prices `[AC1]`. Only 7a to 7c may show an exit in the entry's bar that is not at a resting level.
- **Gap in an open position `[K3]`.** Remove a bar while a position is open and supply each gap class in turn, then none. With `G-data` or no class, the session has no recorded return whatever the neighbouring bars show.
- **Opening input and previous close `[P1]` `[P2]`.** Remove each opening input bar, then the last regular bar of the previous session, and supply each gap class in turn, then none. With `G-data` or no class, the session has no recorded return.
- **Historical windows `[Q1]` `[Q2]`.** Remove a decision bar, the 09:30 bar and the last regular bar from one window session. Supply each gap class in turn, then none. With a verified class the result follows the window rule. With `G-data` or no class, every session whose window reaches the gap has no recorded return, except a `B2` session whose volatility alone is unresolved and in which no position is opened (SPEC §4.9). Changing any bar older than a window's last slot does not change that window's value.
- **Equity state `[U3]`.** In a compounding series with one unpriced session, change `A_0`. Share counts and dollar results change up to and including the unpriced session. No share count, dollar result or non-zero return appears in any later session, and no row of those sessions changes. Remove the gap, and every later share count is formed and changes with `A_0`.
- **Intervening-bar perturbation `[C1]`.** Change every field of the bar between the decision bar and the fill-reference bar: bar 09:35 for A at `E1`, bar `τ` for B at `E1`. The order, its size, its fill and the trade's result must be identical.
- **Bar-stamp convention.** Per vendor, a test proving whether a bar stamped 09:30 covers 09:30:00–09:30:59.
- **Adjusted-data leak.** Sizing and cents-based costs use as-traded prices; adjusted series are derived views.
- **Calendar.** Daylight-saving changes, holidays, early closes, unscheduled closes and market-wide halts each have an expected-behaviour row.
- **No silent fallback.** A missing bar in the canonical layer raises a logged event. Any derived fill is a named view.

---

## 4. Reconciliation, in place of numeric tolerances

| Step | Compare | Gate |
|---|---|---|
| 1 | Engine against fixtures, per spec | Exact |
| 2 | Engine against the independent implementation on the same real data | Identical trade lists |
| 3 | Coverage: sessions, early closes, bars per session, first and last bar, against the calendar | Reported |
| 4 | Opening range built from one-minute bars against the vendor's native five-minute bar, where both are licensed | Reported; differences listed by date |
| 5 | Signals: direction per session (A); signal and band values per decision (B); across vendors; against the dated examples the authors published | Reported |
| 6 | Entry, stop, target and exit, each separately, per trade | Reported |
| 7 | Attribution of every differing trade to one cause: feed or venue coverage, bar construction, timestamp convention, calendar, corporate action, price adjustment (the ORB paper does not say whether its prices were split-adjusted: F-A12, SPEC §1.2) `[AD2]`, fill model, spec reading, **unexplained** | The unexplained set is listed in full and investigated |
| 8 | Metric bridge from the published figure to ours, as a waterfall by cause, shown as a range across vendors and readings | Reported |

A difference from a paper is a replication finding. It neither supports nor contradicts the trading hypothesis.

---

## 5. Cost and execution stress

Formulas are in SPEC §5. The grid is fixed before the run and every cell is reported.

| Dimension | Levels |
|---|---|
| Entry level | `E0`, `E1`; for Strategy A also `E2`, class `sensitivity` `[C1]`; `EQ` with declared delays only if quote data is licensed. The bar levels are proxies, not fills (SPEC §2.1) `[J1]` |
| Fill at or beyond the stop | Scenarios `SX-next` (the result of record) and `SX-adv` (SPEC §2.3), both reported in every cell and labelled conditional `[C2]` `[D2]` |
| Missing fill reference | Classes and results of record as SPEC §2.5; sensitivities `SG-reopen` and `SG-nextbar` reported beside them, each under its own extended order lifetime `[D3]` `[J2]` |
| Missing bar in an open position, at a decision or at the scheduled exit | Classes and treatment as SPEC §2.6 `[K3]` |
| Missing opening input or previous close | Classes and treatment as SPEC §2.7 and SPEC §4.8 `[P1]` `[P2]` |
| Missing value in a Strategy B window | Band window: `W-substitute` and `W-strict`, the latter with `strict_undefined_action = exit`; statuses and treatment as SPEC §4.5. Volatility window of `B2`: `V-consecutive` in both, SPEC §4.9 `[Q1]` `[Q2]` `[U1]` `[U2]` |
| Cost model | `CM-bar`; `CM-quote` only with quote data. Never both in one run |
| `s_in = s_out` | 0, 0.25, 0.5, 1, 1.5, 2, 3¢ |
| `s_stop` | Same levels, varied separately |
| Commission | Paper value, $0.0035, $0.005; a minimum per order only from a named broker's schedule |
| Margin scenario | `M-1x`, `M-maint-ref`; `M-broker-written` once it exists |
| Same-bar ambiguity | Stop first |
| Short side | Default restriction rule; entry-taken sensitivity |
| Scheduled exit | Last regular close; last regular bar's open |
| Account size | $25,000 baseline; larger sizes with realised participation reported and the prior-sessions median cap |

Reporting rules:
- Gross, paper cost, `S1` and `S2` appear side by side in every table, with the break-even all-in cost per share.
- `S1` and `S2` are provisional stress points. Neither is called the expected or realistic cost.
- With bars only, every result carries this sentence: prices are bar-based modelled prices, not observed broker executions; `E1` and `E2` entries are next-bar-open proxies; no result is an executable estimate `[J1]` `[K4]`.
- Before any promotion, the cost model is anchored either to licensed quote or trade data for the decision windows, or the conclusion is explicitly limited to the bar-only range tested.
- The dimensions above are not run as a full factorial. Before R4 the cells to be run are written as a list, each with its run class. Until that list exists the grid cannot be enumerated and the trial count is not known `[Z4]`.

Data-cleaning policy: rules that change the data come only from the exchange calendar and documented vendor conventions and are fixed before any strategy run. No bar is removed or repaired because of its effect on a result. Suspect prints are flagged and shown as a sensitivity.

What makes a print suspect is not defined, and SPEC §4.8 sets no outlier test and no threshold. Neither is what the sensitivity does with such a print. Both are defined here before the first run on real data `[AB3]`.

---

## 6. Parameter neighbourhood

No optimisation. Class `sensitivity`. Every cell is reported and counted.

| Candidate | Parameter | Published | Neighbourhood |
|---|---|---|---|
| A | Opening range length | 5 min | 3, 5, 10, 15 |
| A | Target, as a multiple of the stop distance | 10 | 5, 10, none |
| A | Risk budget | 1% | 0.5%, 1% |
| B | Lookback | 14 sessions | 7, 10, 14, 20, 30 |
| B | Band multiplier | 1.0 | 0.8, 1.0, 1.2, 1.5 |
| B | Decision spacing | 30 min | 15, 30, 60 |
| B2 | Volatility target | 2% | 1%, 2% |
| B | Missing-minute rule, band window only `[U1]` | — | `W-substitute`, `W-strict` |

Reading the surface: the published cell should not be an isolated peak, and the sign of the net result should be stable across neighbours. This is descriptive. No cell replaces the published one.

---

## 7. Breakdowns, concentration, capacity

For every `execution_evaluation` result, at each reported cost scenario:
- By year, side, weekday, volatility tercile and overnight-gap tercile.
- Share of total result from the best 1, 5, 10 and 20 days, and the result without them; longest time without a new equity high; worst rolling 12 months.
- Beta and correlation to buy-and-hold on daily returns, with HAC standard errors.
- Realised participation: median and 5th percentile of fill-bar volume to order size.
- Which rule set the size (risk budget or cap), as a share of trades.
- The compounded result always appears beside the fixed-fraction, non-compounded result.
- Both figures are computed from the daily returns of the same compounding file: the second is their sum, and no session is sized again. It is not the companion `fre` of SPEC §0.3. Where the cell is `incomplete` neither figure exists `[U3]`.

---

## 8. Statistics

### 8.1 Unit and estimators

| Item | Use | Limit |
|---|---|---|
| Unit of observation | Daily net portfolio return, zero on no-trade days. A session with no recorded return is not a no-trade day and is never entered as zero (§8.5) `[J3]`. A day on which no order was modelled because an input was missing by data gap is such a session, not a no-trade day (SPEC §2.7, SPEC §4.8) `[P2]`. So is a Strategy B day that SPEC §4.5 or SPEC §4.9 leaves without a recorded return because a window is unresolved `[Q1]`. So is a session that SPEC §0.3 leaves without one because account equity is unknown `[U3]` | Trade-level statistics overstate evidence in B, where trades within a day are dependent |
| Stationary block bootstrap | Intervals for mean daily return, Sharpe, drawdown; power simulation | Needs a block-length choice; report several |
| HAC (Newey–West) errors | Alpha and beta regressions; mean return under serial correlation | Asymptotic; weak with heavy tails |
| Sharpe standard error with skew, kurtosis and autocorrelation terms | Reporting | Approximation |
| Direction-randomisation placebo | Does direction carry information beyond the exit structure? | Descriptive |
| Deflated Sharpe ratio | Diagnostic for our own trial count, shown under several assumed counts | The authors' and the community's trials cannot be counted. Not a pass mark |
| PBO by CSCV | Only if we ever choose among variants | Undefined for a single fixed rule |
| CPCV | Not used | Built for fitted models with overlapping labels. Never a substitute for chronological evaluation of fixed rules |
| Chronological prospective test | The only clean evidence | Slow |

None of these repairs look-ahead, wrong fills, wrong costs or a contaminated window.

**Definitions used in every table `[Z4]`.** No file defined these before revision 9. They are reporting conventions, declared before any run. They are not findings.
- Daily net return: the session's net profit or loss over `A`, the equity at the previous session's close.
- Annualised return: the growth of equity over the window, raised to the power of 252 over the number of sessions, less one. The mean daily return times 252 is shown beside it.
- Annualised volatility: the sample standard deviation of the daily net returns (divisor n − 1), times √252.
- Annualised Sharpe ratio: the mean daily net return over that standard deviation, times √252, with a risk-free rate of zero. Zero-return no-trade days are in the series. Warm-up sessions are not.
- The papers do not state their estimators (SPEC §6 item 8). The ORB notebooks divide by n, and the 2025 one subtracts a risk-free term that it sets to 0 (SPEC §1.3) `[AD1]`. The Strategy B listings print their own statistics. A reconciliation run reports the source's own figure beside this one. A difference that comes from the estimator is attributed to it in the metric bridge of §4 and is not a replication failure.
- A different estimator is a change to this section, registered before the run that uses it.
- **Figures that are required and not yet defined `[AB3]`.** Five figures have a requirement in this package and no formula: the hit rate (named in §8.5); the opening-range size and the overnight gap of an unpriced session (§8.5, step 3); the break-even all-in cost per share "read off the grid" (§5, SPEC §5.4); and the net result of a whole cell under `SX-adv` (SPEC §2.3), which does not say whether equity compounds on the `SX-adv` figures. Each gets its definition in this section, registered before the first run that reports it. None is defined here. The breakdowns of §7 name their figures and leave choices open: which volatility and which sample fix the terciles, the overnight gap again, how the last 12 months are counted, the percentile rule, and the lag of the standard errors. So does the share of the net result that trades filled beyond the stop make up (SPEC §2.3) when the net result is near zero or negative. Those are defined in the same way, before the gate that reports them. The state of every required output is in `07_synthetic_prototype/reports/REPORTING_REQUIREMENTS.md`.

### 8.2 Minimum effect, chosen before confirmatory evaluation

1. After the cost feasibility review (R4 on W1, or licensed quote evidence), you state, per candidate, the smallest net result that would make it worth continuing, and the cost scenario it applies to.
2. It is stated in one of: annualised net Sharpe; net `R_budget` per day; or net annual return against a named benchmark.
3. It is recorded before R7, R9 or W4. It is not revised after any of them.
4. No figure is fixed in this document. A net Sharpe of 0.5 appeared in earlier drafts as a suggestion only.
5. The minimum effect is also the bar a candidate must meet to be proposed for prospective tracking (§10). Because you declare it after seeing the R4 results on W1, meeting it on W1 is a consistency condition and not evidence `[D4]`.
6. The record of step 1 also names what the figure applies to `[Z4]`. §10 already fixes the window (W1) and the entry level (`E1`), and step 1 gives the cost scenario. Still to be named: the margin scenario, the `window_rule` setting and the account size of the cell of record, and what counts as one candidate. For the prospective window it names the test as well: the statistic, the null value, whether it is one- or two-sided, the level, how the scheduled looks share that level, and how many candidates are tested together. None of the items still to be named is fixed in this document. Until they are recorded, R7 cannot publish a power statement for a defined test.

### 8.3 Power

The illustration from the High pass is kept as an illustration: with a daily dispersion of about 1.83 `R_budget`, which is the paper's published 29% annual volatility over √252 at 1% of equity for one `R_budget` (derived here; the paper does not publish it) `[Z7]`, and independent, normal daily results, detecting 0.13 `R_budget` at one-sided 5% and 80% power needs about 1,225 sessions; rounding of the inputs moves this between about 1,100 and 1,370. Equivalently about 6.2 ÷ Sharpe² years. This is not a required sample size, not a pass threshold and not a universal minimum. The payoff is skewed, exposure changes when caps bind, results may be dependent, and the 0.13 is in-sample and after the paper's commission, which is its only cost (SPEC §1.4) `[AD1]`.

Procedure once our own returns exist:
1. Take daily net returns from W1 under the declared cost scenario. Keep their dispersion, skew and dependence; remove their mean.
2. Add the declared minimum effect.
3. Resample with a stationary block bootstrap at several block lengths.
4. Report power at horizons of 1, 2, 3 and 5 years, with the assumptions listed.
5. Publish before W3 or W4 is opened.

Verdicts are supported, inconclusive or contradicted. Inconclusive is acceptable and, for horizons of one to three years, likely.

### 8.4 Trial accounting

- A trial is any run whose results someone could look at: every spec, vendor, cost cell and sensitivity cell, and every failed or abandoned run. A run on synthetic fixtures in Phase S is not a trial: it holds no market data and says nothing about a strategy. It is recorded in the test report of its gate `[Z4]`.
- Each ledger row has: trial ID, run class, spec hash, data hash, code commit, window, who or what launched it, whether results were viewed, the order-lifetime rule (`lifetime_rule`), the count of unpriced sessions and the completeness class of §8.5 `[J2]` `[J3]`. The full list of fields is in ARCH §7, the one list both files use `[Z6]`.
- Counts are kept per class. `source_reconciliation` and `baseline_replication` runs are counted and are not treated as newly discovered strategies. `sensitivity` cells are counted and flagged as non-selective.
- Each row also carries `equity_rule`. A `fre` run, if H-17 registers it, is a `sensitivity` cell: counted, flagged as non-selective, and never reported as the original strategy (SPEC §0.3) `[U3]`.
- `E2`, `SG-reopen` and `SG-nextbar` runs are `sensitivity` cells: counted, flagged as non-selective, reported apart from the `E1` headline and never in place of it `[D1]` `[D3]`. An `SG` row differs from the row of record in its order lifetime as well as its price, and its `lifetime_rule` records that `[J2]`.
- The deflated Sharpe diagnostic uses the `execution_evaluation` and `new_hypothesis` counts as its base case, and all runs as its conservative case.

### 8.5 Sessions with no recorded return `[J3]` `[K1]`

Pending your decision H-13. Until you decide, this is the default the documents are drafted on. It is not approved.

A session has no recorded return when its outcome exists in the market but cannot be priced from the data held: flags `execution_unobservable` and `data_quality_unresolved` (SPEC §2.5, SPEC §2.6, SPEC §2.7, SPEC §4.5, SPEC §4.8, SPEC §4.9) and, for a code file, `literal_input_unresolved` (SPEC §4.10) `[Q3]`. A code-file day that the listing skips after its first processed day has no return in the listing either. It is counted the same way, flagged `literal_skipped_row` (SPEC §4.10 rule 7) `[Y1]`. That counting is F-B12. It waits on its own confirmation under H-17, and a yes to H-13 does not give it `[Z1]`. A session that would open a position and cannot be sized, because an earlier session is unpriced, carries `equity_unknown` (SPEC §0.3) `[U3]`. These are called *unpriced sessions* here.

**Why leaving them out is not neutral.**
- A session is unpriced because of what happened in it: a halt, or a feed that failed. Both can be more common on disorderly days. The missing outcomes are therefore not a random sample of all outcomes (INFERENCE).
- A mean daily return, a Sharpe ratio or a drawdown computed on the priced sessions alone can be biased, in either direction. The size of the bias cannot be estimated from the priced sessions.
- Entering zero is not a remedy. It invents an outcome and understates dispersion. An unknown return is never replaced by zero. One convention in this package does enter a zero for an outcome that is not known: the default of H-12 for a verified no-trade minute (SPEC §2.5). It is flagged, listed and pending your decision, and it is the one stated exception `[Z7]`.

**Order of handling.**
1. *Recover.* For every `G-data` gap in a regular session of the sample, look for the bar in a second licensed source. This is done for all such gaps at R2, before any strategy run, and never by reference to a result. The second source must have its own bar-convention proof. A recovered session is priced by the ordinary rules and carries `recovered_second_source`. A gap on a date the second source does not cover cannot be recovered. A halt case (`execution_unobservable`) is not a data fault and no bar source can resolve it; quote or trade data might (H-04).
2. *Disclose.* Every cell shows the sessions in the window, the priced sessions, the unpriced sessions by flag with their dates, and the recovered sessions.
3. *Describe the missing sessions.* Their dates are listed with the opening-range size and the overnight gap, where those exist, beside the same figures for priced sessions. This is description, not a test.
4. *Classify.*

| Class | When | What may be reported |
|---|---|---|
| `complete` | No unpriced session | Headline metrics |
| `complete_recovered` | Every unpriced session was recovered in step 1 | Headline metrics, with the recovered count |
| `incomplete` | Any session is still unpriced after step 1 | No headline metric of any kind and no headline conclusion. What is shown is listed below, in a table marked incomplete |

5. *Show, for an incomplete cell, as description only:* the metrics on priced sessions, each labelled "priced sessions only, n of N"; the dates of the unpriced sessions; and the two observed-range scenarios.

**Observed-range scenarios `[K1]`.** `OR-low` gives every unpriced session the lowest daily net return among the priced sessions of the same cell. `OR-high` gives each the highest. Every reported metric is recomputed under each.
- They are sensitivity scenarios drawn from the observed range. They are not bounds: a real missing outcome can lie outside that range.
- They show how far the figures move under two stated assumptions, and nothing more. A conclusion that holds under both has survived two scenarios. It has not been shown to be safe from the unknown outcomes.
- They never change the class. No cell, and no single metric, is labelled "unaffected" on their strength. The revision 3 class `conclusion_unaffected` is withdrawn.

**Scope: every metric, not only the H-08 comparison `[K1]`.** Completeness is a property of the cell's return series, so it applies to everything computed from that series: mean return, Sharpe ratio, drawdown, hit rate, every interval, the H-08 comparison and the power statement. An incomplete cell has no headline value for any of them.

**A missing input before any order `[P2]`.** A session is also unpriced when no order was modelled because an input was missing by data gap: an opening-range bar or the 09:30 bar (SPEC §2.7), or the previous-session close (SPEC §4.8). Revision 4 recorded those days as zero-return no-trade days.
- They count like any other unpriced session. Recovery is attempted first, under step 1. One of them left unrecovered makes the cell `incomplete`.
- A no-trade day caused by a verified halt or a verified no-trade minute stays a zero. It is flagged, listed, and does not affect completeness.
- Completeness therefore depends on more than the minutes in which a position was open. It also depends on the opening bars of every session: five or six for Strategy A, one for Strategy B, and for Strategy B the last regular bar of the session before.
- The earlier zero hid these sessions among true no-trade days. The count of incomplete evaluations may rise. That reflects the data, not a change to either strategy.

**A missing value in a historical window `[Q1]` `[Q2]` `[Q3]`.** Strategy B reads two windows built from earlier sessions: the 14-session band window and, for `B2`, the daily-volatility window (SPEC §4.5, SPEC §4.9). A session is also unpriced when a window it reads is unresolved. There is one exception: a `B2` session whose volatility alone is unresolved, and in which no position is opened, has a return of zero whatever the share count (SPEC §4.9). A window is unresolved when an unrecovered data gap, an unclassified gap or an invalid price sits where an observation should be.
- These sessions count like any other unpriced session, after recovery under step 1. Recovery covers the warm-up sessions before the sample as well as the sample.
- One gap reaches many sessions. An unrecovered gap at a decision bar leaves that minute's band unresolved for the next 14 sessions. An unrecovered gap in a session's last regular bar leaves the `B2` volatility unresolved for the next 15, and the next session unpriced for every B file (SPEC §4.8). Those counts are the sessions touched through a window; through account equity the first unpriced session reaches every later session of the run `[U3]`.
- A verified market fact in a window is handled by rule and does not affect completeness. In the band window it is passed over under `W-substitute`; under `W-strict` no position is opened at that decision and an open one follows `strict_undefined_action` `[U2]`. In the volatility window it gives a no-trade day for the `B2` file (`V-consecutive`) `[U1]`.
- A number is not completeness. A code file passes over a gap without knowing its cause and still produces a return (SPEC §4.10). That session is unpriced here, flagged `literal_input_unresolved`. Its literal figure appears only in the source-reconciliation table, labelled. A day that a listing skips after its first processed day has no return at all in the listing. It is unpriced here as well, flagged `literal_skipped_row`, and the listing's restart of its equity column at the starting capital is reproduced in the reconciliation table only (SPEC §4.10 rule 7) `[Y1]`. The `literal_skipped_row` counting is F-B12, as said above `[Z1]`.
- A warm-up session, whose window would need data from before the declared start of the history, is outside the evaluated sample. It is neither priced nor unpriced (SPEC §4.5).
- For these windows, completeness therefore depends on bar 09:30, the twelve decision bars and the last regular bar of every session in the sample and of the 14 to 16 sessions before it.
- A history held from one vendor, with no second source on the same dates, cannot recover a gap. Any such gap that reaches a session leaves the cell `incomplete`.

**Account equity after an unpriced session `[U3]`.** Pending your decision H-17. Not approved. Share counts are computed from the equity at the previous session's close. After an unpriced session that equity is unknown (SPEC §0.3).
- Every later session of the same run is read with `equity_status = unknown`. It is a zero if no position would be opened whatever the equity. Otherwise it has no recorded return, flag `equity_unknown`, and is an unpriced session like any other.
- Step 2 discloses the two kinds apart: the sessions that are unpriced for a reason of their own, and those unpriced only because equity is unknown, with the date on which the status changed.
- The "priced sessions only, n of N" description then covers the sessions before that date and no others. It can be a short stretch. It is not lengthened by sizing later sessions from a carried, reset or reference figure.
- The zeros recorded after that date are counted and disclosed, and enter no descriptive figure. After the change only days without a position can be priced, and a sample of those describes nothing about the strategy.
- The observed-range scenarios treat every session without a recorded return alike, the `equity_unknown` ones included. They widen accordingly. That describes what is not known; it is not repaired.
- The class does not change. The cell is already `incomplete` because of the first unpriced session.
- The companion analysis `fre`, if H-17 registers it, is reported in its own table under its own name, with its own class. It never supplies a figure to the compounding cell, and it is never described as the original strategy.

**No bound is proposed `[K1]`.** A defensible bound on a missing session's return would need independent evidence: for example a named broker's written margin and liquidation terms (H-05) and the exchange price-limit rules, read from the source. Neither is held. None is invented here. If a bound is ever proposed, it is registered as a change to this section before any run that uses it, and approved by you.

- One unpriced session is enough. No count or percentage is used as a threshold.
- A cell can be `incomplete` for a reason that no data source repairs `[Z4]`. If a market-wide halt begins after the Strategy A decision at 09:35:00 and before any print in the fill-reference minute, the `E1` order is `execution_unobservable` and the session is unpriced in every vendor's bars. Market-wide halts fall inside W1, in March 2020. By an official record the one of 12 March 2020 began at 09:35:44 and lasted 15 minutes. That meets this condition, unless that day's first candle was flat (SPEC §6 item 25, with the source) `[AD1]`. The `E1` cell of W1 is then `incomplete` under this default, and under the default of H-17 the later sessions that would trade are unpriced as well. The times are checked again at R2.
- An `incomplete` cell cannot support a promotion proposal (§10). Any statistic derived from it (§8.1, §8.3) carries the same label.
- Only pricing the missing outcome from an independent licensed source moves a cell out of `incomplete`. Shortening the window or dropping the day after results are seen does not.

---

## 9. Time windows

| Label | Strategy A | Strategy B | Supports |
|---|---|---|---|
| **W1** Published-sample replication | 1 Jan 2016 → 17 Feb 2023 | May 2007 → Apr 2024, or 2016 → Apr 2024 labelled partial | A replication finding |
| **W2** Publicly reported post-publication period | 18 Feb 2023 → freeze | May 2024 → freeze | Description only. Outcomes are already public and are why these strategies were picked |
| **W3** Historical implementation check | A slice of W2 not yet run by us, fixed in a manifest beforehand | Same | Whether our engine and costs behave on data we did not tune on. Not independent evidence |
| **W4** Prospective | First session after the freeze record | Same | The only clean evidence |

- No historical window is called a holdout.
- The freeze record is one signed tag covering spec hashes, engine commit, protocol version and data contract. W4 begins at the next NYSE session after its timestamp.
- Interim looks at W4 are scheduled in advance, logged by the runner, and descriptive only. No spec, cost or threshold changes after a look.
- The final confirmatory horizon is declared in the freeze record. It is your decision (H-08).
- W3 runs once. A second run requires a new candidate version and is reported as a second look.
- Gates R3 to R7 read W1 only. No run reads any part of W2 until the W3 slice has its own date range in the allow-list and the permitted range of W2 there leaves it out (ARCH §5.3). The runner's refusal of a date range that exceeds its window then keeps a W2 run out of the slice `[Z4]`.

---

## 10. Promotion and prohibited shortcuts

A candidate may be proposed for prospective tracking only if all of the following hold `[C5]` `[D4]`:
- gates through R9 exist;
- your H-08 record exists: the minimum effect, its unit, and the cost scenario it applies to, with the items of §8.2 step 6 `[Z4]` (§8.2);
- on W1, at `E1`, under that cost scenario, the net result in that unit is at or above the minimum effect. This is the result of record: fills at or beyond the stop priced by `SX-next` (SPEC §2.3) and missing fill references handled as in SPEC §2.5. Its entry prices are next-bar-open proxies, not fills (SPEC §2.1) `[J1]`. A positive result below the minimum effect does not qualify;
- that W1 evaluation is not classed `incomplete` (§8.5) `[J3]`;
- shown beside it: the same result under `SX-adv`, under `SG-reopen` and under `SG-nextbar`; the `E0` result and, for Strategy A, the `E2` result; the W3 result; and the number of sessions recovered from a second source (§8.5) `[K1]`. If the result falls below the minimum effect under `SX-adv` or either `SG` sensitivity, the proposal says so;
- the power statement, the trial counts, the number of sessions in the evaluated window and the concentration figures of §7 are disclosed beside the result;
- the limitation sentence in §5 is attached;
- you approve in writing.

The minimum effect is the only numeric bar, and it is yours (H-08). Nothing else is added: no significance level, no condition on an interval, and no pass mark on W3, which is run once and is not independent evidence.

What meeting it does and does not show: you declare the minimum effect after seeing the R4 results on W1 (§8.2), so meeting it on W1 shows only that the proposal is consistent with what you said was worth continuing. It is not evidence that the effect is real. That is left to W4, whose power statement (§8.3) is built on the same minimum effect.

No minimum number of days, sessions or trades is a promotion condition. The 26 December text named a "pre-declared number of days" that no document defined; it is removed. Sample length is addressed by the power statement (§8.3) and concentration by §7. Both are disclosed, and your written approval is where they are weighed.

If you ever want a numeric condition on either, you set it as part of H-08. It is written into the same dated record as the minimum effect (§8.2), before R7, and is not revised afterwards. None is proposed here.

Prohibited:
- Choosing between spec readings, vendors or target rules by which performs better.
- Adding a filter after seeing a drawdown. That is a new hypothesis.
- Calling an `E0` or paper result executable, or calling an `E1` or `E2` price an actual fill or an executable estimate `[J1]`.
- Calling an `EQ` or `CM-quote` result an observed fill or an actual execution. It is a quote-based simulated estimate `[K2]`.
- Treating a result that survives the observed-range scenarios as shown to be robust to the missing outcomes `[K1]`.
- Entering an unknown return as zero, or reporting a headline metric from a series that silently omits unpriced sessions `[J3]`.
- Calling any margin ratio broker-feasible without a broker's written schedule.
- A second run of W3, or an unscheduled look at W4, without recording it as such.
- Any model-produced "confidence" in position size.
- Reporting compounded dollar outcomes alone.

---

## References (methods)

Carried from the Medium protocol; not re-read in this pass.

- Bailey and López de Prado (2014), The Deflated Sharpe Ratio. <https://ssrn.com/abstract=2460551>
- Bailey, Borwein, López de Prado and Zhu (2017), The Probability of Backtest Overfitting. <https://doi.org/10.21314/JCF.2016.322>
- López de Prado (2018), Advances in Financial Machine Learning, ch. 7 and 12.
- Lo (2002), The Statistics of Sharpe Ratios. <https://doi.org/10.2469/faj.v58.n4.2453>
- Politis and Romano (1994), The Stationary Bootstrap. <https://doi.org/10.1080/01621459.1994.10476870>
- Harvey, Liu and Zhu (2016). <https://doi.org/10.1093/rfs/hhv059>
- McLean and Pontiff (2016). <https://doi.org/10.1111/jofi.12365>
