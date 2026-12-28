# FINAL_CORRECTION_ADDENDUM_R10.md

**Revision 10 of the final reconciliation package.** Prepared 28 December 2026.

Revision 10 is not a correction and not a review response. It records two approvals you gave on 28 December 2026, G-1 and G-2, and brings the files into line with them. It changes no trading rule, no fixture output and no decision's status. It was document work only: no project code, no fixture file and no test was written, and nothing was run.

**Amended the same day.** This addendum was first given to you before you had reviewed the configuration register, and it said gate S0 was not yet passed. You then answered "Reviewed, pass S0". Revision 10 had not been published, so I amended it in place instead of issuing a revision for one status line. The amended passages are the status bullet of VAL §1, one bullet of DEC "Approvals on record", the head of CHECK and its item 1.12, the revision 10 paragraph of REPORT §1, row AA1 of the changelog, and sections 6 and 8 below. From here on the status of every gate is kept in one file, `07_synthetic_prototype/GATE_STATUS.md`, so that a gate passing does not need a revision of this package.

How to read this file:
- Section 1 gives your approvals word for word. Section 2 says what changed, under two tags, `AA1` and `AA2`. The same tag marks every changed passage inside the final files.
- Section 3 is the gate structure now in force. Section 6 is where the gates stand.
- Appendix A gives every changed passage, before and after, cut from the files by script. "Before" is revision 9 as published. "After" is the file as it now stands.
- This file adds to the nine earlier addenda. Where they differ, this one governs. `FINAL_CORRECTION_ADDENDUM_R9.md` §8 was a proposal; its §8.3 and §8.4 are now in force as written in `FINAL_VALIDATION_PROTOCOL.md` §1.
- Revision 9 is kept in `revision_9_2026-12-28/`. No archive folder and no earlier addendum was modified.
- File short names: SPEC, VAL, CHECK, DEC, ARCH, DATA, REPORT, CL, as in `FINAL_CHANGELOG.md`.

---

## 1. The approvals, word for word

Received 28 December 2026, as one message, in answer to G-1 and G-2 of `FINAL_CORRECTION_ADDENDUM_R9.md` §7.0.

> G-1: YES.
>
> I authorise synthetic-only project development, including versioned
> specification files, synthetic fixture files, the primary engine,
> the independent implementation and causality tests.
>
> G-2: YES.
>
> I accept the proposed division of gate S0 in R9 §8, allowing
> parameterised synthetic development to begin with provisional
> configurations.
>
> All unresolved decisions must remain explicitly labelled.
> Unapproved alternatives must not be represented as registered
> strategies. Synthetic outputs are not research results.
>
> No real market data, vendor downloads, broker connections,
> purchases, paper orders or live orders are authorised by these
> approvals.

| ID | Status | What it does |
|---|---|---|
| G-1 | APPROVED, 28 December 2026 | Authorises synthetic-only project development: the artefacts of gates S1 to S5 |
| G-2 | APPROVED, 28 December 2026 | Puts the gate structure of `FINAL_CORRECTION_ADDENDUM_R9.md` §8.3 into force, with the controls of §8.4 |

These are the only approvals on record. H-01 to H-18 are unanswered, and the F-B12 confirmation is not given.

---

## 2. What changed

| Tag | Revision 9 | Revision 10 | Where |
|---|---|---|---|
| `AA1` | No approval of any kind was on record. DEC said nothing in it was approved. CHECK said nothing on its list had been started and that Stage 3 was not authorised | G-1 and G-2 are recorded word for word, with the conditions you attached. A dated record and the configuration register are written in `07_synthetic_prototype/`. No H-numbered decision is answered. You reviewed the register the same day and S0 is passed. When revision 10 was issued no project code had been written | DEC head and the new section "Approvals on record"; VAL §1, the S0 row and the status bullet; CHECK head and items 1.10 to 1.12, 3.4, 3.5; REPORT §1 |
| `AA2` | S0 was "Specification decisions recorded". It held S1 to S5 behind H-06, H-07, H-17 and the H-08 structure. The division of S0 was a proposal and not in force | S0 is "Prototype configuration recorded". Two gates are new: F0, "Decisions recorded", and F1, "Research specification frozen". R3 requires F1, and R4 requires its second step. The answers S0 used to need are needed at F0. Six controls on Phase S are written into VAL §1 | VAL §1; DEC rank 17, the needed-before table, and the "Depends on / blocks" rows of H-06, H-07, H-08 and H-17; CHECK Stage 1 and items 1.5, 1.8, 3.1, 3.12, 5.3, 5.4; SPEC §6; REPORT §1 |

Every sentence that said a decision was "needed at S0" now says it is needed at F0, and says that it was needed at S0 until revision 9. Three passages were replaced outright, because what they said is no longer true: the line "S0 is not passed", one row of the needed-before table in DEC, and the heading of block 1A in CHECK. Appendix A shows the old text of each.

---

## 3. The gate structure now in force

This is `FINAL_CORRECTION_ADDENDUM_R9.md` §8.3 as accepted. The full text is VAL §1.

| Gate | Until revision 9 | From revision 10 |
|---|---|---|
| S0 | "Specification decisions recorded": your answers to H-06, H-07, H-17 and the H-08 structure | "Prototype configuration recorded": G-1 and G-2 in a dated record, and the configuration register written down. Passes when you have reviewed the register |
| S1 to S5 | Spec drafts, fixtures, engine, independent implementation, causality tests | The same content. Every artefact is labelled *prototype, provisional configuration*. A pass is a pass on that configuration and is not reported as a match to a frozen specification |
| S6 | Run-zone prototype; needs H-09 | Unchanged |
| F0, new | — | "Decisions recorded": your answers to H-06; H-07 (a), (b), (c); the H-08 structure; H-13; H-15; H-16; H-17 (a), (b); H-18; and the F-B12 confirmation, given or withheld |
| F1, new | — | "Research specification frozen": the spec files re-issued with the recorded answers and hashed; changed fixtures rewritten; S3, S4 and S5 re-run on the frozen configuration. Paper, notebook and code files before R3. The `-exec` files in a second step before R4, once H-11, H-12 and H-14 are recorded |
| R0 to R2 | Rights, run zone, data contract | Unchanged |
| R3 | First strategy run on real data | Unchanged, and it requires F1 |
| R4 | Cost and execution stress | Unchanged, and it requires the second step of F1 |
| R5 to R11 | — | Unchanged |

The six controls, as written into VAL §1:
1. No market data, no vendor, no key and no broker before R0 to R2. Phase S code reads hand-built synthetic bars only.
2. Every output carries the words *prototype, provisional configuration* and its full list of settings. A synthetic output is not a research result, is not cited, and does not enter the trial ledger.
3. Every setting is in one of four states, and the label travels with every output: provisional default, defined alternative, not built, settled.
4. Nothing is registered by being built. An unapproved alternative is never described as a registered strategy. Registration happens only at F0.
5. The independent implementer sees specification text only.
6. A later gate never repairs an earlier one. F1 re-runs S3 to S5 and does not inherit their passes.

---

## 4. Files changed

| File | Passages changed | Lines changed | New tags | What changed |
|---|---|---|---|---|
| `FINAL_VALIDATION_PROTOCOL.md` | 13 | 38 | `AA1`, `AA2` | §1 only: the S0 row, the new Phase F table, the R3 and R4 pass conditions, the bullets on what each gate needs, the status bullet and the six controls |
| `FINAL_USER_DECISIONS.md` | 10 | 42 | `AA1`, `AA2` | The head of the file, the new section "Approvals on record", the needed-before table, and the "Depends on / blocks" rows of H-06, H-07, H-08 and H-17 |
| `FINAL_PREIMPLEMENTATION_CHECKLIST.md` | 15 | 37 | `AA1`, `AA2` | The head of the file; items 1.10 to 1.12 and 3.12; the gate named in Stage 1 and in items 1.5, 1.8, 3.1, 3.4, 3.5, 5.3 and 5.4 |
| `FINAL_RECONCILIATION_REPORT.md` | 3 | 7 | `AA1`, `AA2` | A revision 10 paragraph under the verdict, one sentence of the revision 9 paragraph, and the addendum row |
| `FINAL_STRATEGY_SPEC_REGISTER.md` | 3 | 8 | `AA2` | §6 only: which gate items 2, 3, 4, 16, 18, 19 and 20 are needed at |
| `FINAL_CHANGELOG.md` | 2 | 12 | `AA1`, `AA2` | The revision 10 bullet and section AA |
| `FINAL_SUPPORTING_FILES_COMBINED.md` | rebuilt | — | — | Recompiled from the seven supporting files as they now stand |
| `README.md` (project root) | 6 | — | — | Revision 10 in the tree, the send list and the reading order; the revision 9 snapshot; folder 07 |
| `FINAL_CORRECTION_ADDENDUM_R10.md` | new | — | — | This file |
| `revision_9_2026-12-28/` | new folder | — | — | The package as it stood at revision 9, copied before any edit: 18 files |
| `07_synthetic_prototype/` (project root) | new folder | — | — | `README.md`, `S0_RECORD_2026-12-28.md`, `CONFIGURATION_REGISTER.md`, `GATE_STATUS.md`. Documents only |
| `FINAL_ARCHITECTURE_AND_THREAT_MODEL.md`, `FINAL_DATA_AND_LICENCE_DECISION.md` | 0 | 0 | — | Not edited |

46 passages changed in all. Each is in Appendix A.

---

## 5. What did not change

- Every trading rule, every fixture row of VAL §2 and every assertion of VAL §3. Those two sections are byte for byte as in revision 9.
- The status, the question and the recommended default of every decision H-01 to H-18. In DEC, inside the eighteen decision sections, only four "Depends on / blocks" rows changed, and each change is the name of a gate.
- The F-B12 confirmation. It is not given.
- Gates S1 to S6 and R0 to R11, apart from the "Requires" clause added to R3 and to R4.
- The first sentence of the verdict in REPORT §1: the design is not ready for specification freeze.
- ARCH and DATA, which were not edited.

| Decision | Status after revision 10 |
|---|---|
| H-01 to H-05, H-08 to H-10 | USER DECISION. Unanswered |
| H-06, H-07, H-11 to H-18 | NOT APPROVED. Unanswered |
| F-B12 confirmation | Not given |

---

## 6. Where the gates stand

| Gate | Status when revision 10 was issued, 28 December 2026 |
|---|---|
| S0 | **Passed, 28 December 2026.** G-1 and G-2 are recorded, the configuration register is written, and you reviewed it in the words "Reviewed, pass S0" |
| S1 to S5 | Not started. S1 may begin |
| S6 | Not started; needs H-09 |
| F0, F1 | Not passed |
| R0 to R11 | Blocked |

Your review is recorded in `07_synthetic_prototype/S0_RECORD_2026-12-28.md` §7. It passes S0. It approves none of the fifteen settings in the register: each keeps its label, and each is answered only at F0.

The next step is step 1 of the sequence in `FINAL_CORRECTION_ADDENDUM_R9.md` §9.1: the nineteen specification files, the configuration schema, the evidence register and the trial-ledger schema. Gate S1 passes when you have reviewed them. The status of each gate from here on is kept in `07_synthetic_prototype/GATE_STATUS.md`.

---

## 7. Three readings of your message that I want you to see

Each is a reading I had to make to write the files. None changes a rule. Say so if any is wrong.

| # | Point | How I read it | If you meant otherwise |
|---|---|---|---|
| 1 | G-1 names five kinds of artefact. The run-zone prototype (S6) is not among them | S6 is not authorised yet. It also needs H-09, which is unanswered. Nothing is built for it | Say that the runner may be written on synthetic data. Creating the run zone still needs H-09 |
| 2 | F0 lists "the F-B12 confirmation" | F0 needs your answer on F-B12, given or withheld. If you withhold it, a code file keeps producing its reconciliation table only, as in row 6 of the register | Say that F0 should require the confirmation itself |
| 3 | "G-1" and "G-2" also appear in row F5 of the changelog, as the High package's old gate names "G-1 to G11" | The two are unrelated. DEC and CL say so | — |

---

## 8. What was and was not executed

Executed:
- A copy of revision 9 to `revision_9_2026-12-28/`, compared byte for byte with the published copy.
- Text edits to six live files, the root README and the combined file, applied by a script that starts from the revision 9 snapshot.
- Four new documents in `07_synthetic_prototype/`: its README, the S0 record, the configuration register and the gate status file.
- A scripted consistency check of the documents (section 9).

Not executed:
- No project code, specification file, fixture file or test was written in revision 10. No engine exists.
- Nothing was run on any data, synthetic or real. No market data was read, downloaded or requested.
- No vendor or broker was contacted. Nothing was purchased. No account was opened or connected. No order of any kind was placed.
- No H-numbered decision was answered or approved, and the F-B12 confirmation was not given.
- No gate was passed by me. S0 was passed by your words, and no other gate is passed.
- Revision 10 has not been pushed to the published repository. Folder `07_synthetic_prototype/` is new, and your publishing decisions of 27 December do not cover it.

---

## 9. Cross-document consistency check

A scripted check of the documents against each other and against revision 9. It shows that the files agree. It is not proof that a rule is right.

| # | Check | Result | What was compared |
|---|---|---|---|
| 1 | Archives and earlier passes untouched | Pass | Published repository at `be8d9b1` (revision 9), staging copy clean. 126 archived files and earlier addenda compared byte for byte with the published copy: no difference. Snapshot `revision_9_2026-12-28/`: 18 files, each equal to the published live file. Folders 02 to 05: 23 files, no difference except the one line the published copy redacts (1 file) |
| 2 | Scope of the change | Pass | Six files changed (VAL, DEC, CHECK, REPORT, SPEC, CL); ARCH and DATA are byte for byte as in revision 9. New lines: VAL 22, DEC 26, CHECK 19, REPORT 4, SPEC 4, CL 7. The only new tags are `AA1` and `AA2`, and each file's revision 10 note names the tags it carries. SPEC changed in §6 only. Sections A to Z of the changelog are unchanged. The combined file is its header and the seven supporting files, byte for byte |
| 3 | Decisions: nothing approved beyond G-1 and G-2 | Pass | H-01 to H-18: every heading and status is word for word as in revision 9. Inside the eighteen sections only the "Depends on / blocks" rows of H-06, H-07, H-08 and H-17 changed. The only entries marked APPROVED in any live file are the two rows G-1 and G-2. Your four passages appear word for word in DEC, in the S0 record and in this addendum, and both questions are quoted as revision 9 asked them. No new sentence says an H-numbered decision or F-B12 is approved, confirmed or answered |
| 4 | Gate structure | Pass | S0 is "Prototype configuration recorded"; F0 and F1 are in the table. Gates S1 to S6, R0 to R2 and R5 to R11 are word for word as in revision 9; R3 and R4 differ only by an added "Requires" clause. The six controls are in VAL §1. Seven statements of what F0 needs (VAL three times, DEC, REPORT, the S0 record, this addendum) name the same nine items and none of H-05, H-09, H-11, H-12 or H-14. Your words "Reviewed, pass S0" are quoted in VAL, DEC, CHECK, the S0 record, the gate status file and this addendum, and S0 is stated as passed on them; no file says any other gate is passed. VAL §2 to §10 are byte for byte as in revision 9 |
| 5 | No statement left behind | Pass | 15 phrases that were true at revision 9 and are not now were searched for in the seven live files: none remains. 32 lines name S0; every one that says a decision was needed at or blocked S0 says "until revision 9". The root README names revision 10, the revision 9 snapshot and folder 07, and no longer says the folder holds no code without qualification |
| 6 | Configuration register | Pass | `CONFIGURATION_REGISTER.md` has fifteen rows, in the order of `FINAL_CORRECTION_ADDENDUM_R9.md` §8.4, each tied to the same decision. Every named value (39 names) sits in the same column as in §8.4: provisional default, defined alternative, not built. The register adds no setting. Its nineteen spec IDs are those of SPEC §0.2. No row is marked approved or registered. Folder `07_synthetic_prototype/` held four documents and no code when the check was run |
| 7 | Cross-references | Pass | Every file and folder named in a new passage exists. 22 checklist items cited in changed lines of CHECK all exist, the new items 1.10, 1.11, 1.12 and 3.12 among them. 28 section and row references in the new passages and new files resolve. 16 fixtures cited there are all in VAL §2 |
| 8 | The addendum against the files | Pass | Appendix A holds 77 quoted blocks. Every quoted line was found in the file it is quoted from: "Before" and replaced text in revision 9, "After" and "New" in the live files. The passage counts in section 4 add up to the stated total. No placeholder is left |
| 9 | Tables, claims and private details | Pass | In the six changed files, the three new documents and this addendum, every table row has as many columns as its header. No new passage claims that code was built, a fixture or test was run, or that a strategy is profitable. The statement of what was and was not executed is in section 8 and in the S0 record. No e-mail address, local path or token appears in any new or changed text |

---

## Appendix A. Every changed passage, before and after

"Before" is revision 9 as published. "After" is the live file. Long lines are trimmed to the changed part, with "…" where unchanged text was left out. The revision notes at the head of each file are not repeated.

### A.1 `FINAL_VALIDATION_PROTOCOL.md` (VAL)

#### VAL — 1. Gates

**row S0** · `AA1` `AA2`

Before:

> | S0 | Specification decisions recorded `[C4]` | Your answers to H-06, H-07 (all three parts), H-17 (questions (a) and (b)) and the H-08 structure, written down `[U3]`. The separate F-B12 confirmation under H-17 is recorded beside them when you give it; it is not a condition of S0 `[Z1]` | Exists |

After:

> | S0 | Prototype configuration recorded `[AA2]` | Your go-ahead to write synthetic-only project code (G-1) and your acceptance of this gate structure (G-2), in a dated record; and the configuration register, written down. Both are in `07_synthetic_prototype/` `[AA1]`. Until revision 9 this gate was "Specification decisions recorded" `[C4]` `[U3]`; that content is now gate F0 | The record and the register exist, and you have reviewed the register |

**Passage** · `AA2`

New:

> Every artefact of S1 to S5 is labelled *prototype, provisional configuration*. A pass at S3, S4 or S5 is a pass on that configuration. It is not reported as a match to a frozen specification `[AA2]`.

**S0** · `AA2`

Before:

> - **S0 to S5 (specifications, fixtures, engines, causality tests)** need H-06, H-07, H-17 and the H-08 structure, and nothing else `[U3]`. The separate F-B12 confirmation is not among them: S2 and S5 can pass without it, with the outputs that rest on it listed as withheld `[Z1]`. The H-08 structure changes no fixture; it is taken here because the cost-scenario labels in every `-exec` file are reviewed at S1.

After:

> - **S0** needs your approvals G-1 and G-2 and the configuration register, and no H-numbered answer `[AA2]`. **S1 to S5 (specifications, fixtures, engines, causality tests)** need no H-numbered answer either. Every open decision is a named setting in the configuration register: it is built at its provisional default and at each defined alternative, and it is labelled. Until revision 9 these gates stood behind H-06, H-07, H-17 and the H-08 structure `[U3]`. Those answers are now needed at F0. The separate F-B12 confirmation is needed at F0 as well and not before: S2 and S5 can pass without it, with the outputs that rest on it listed as withheld `[Z1]`. The H-08 structure changes no fixture; the cost-scenario labels in every `-exec` file are reviewed at S1 as provisional labels.

**F0 collects every answer needed before R3 `[AA2]`:** · `AA2`

New:

> - **F0 collects every answer needed before R3 `[AA2]`:** H-06, H-07, the H-08 structure, H-13, H-15, H-16, H-17, H-18 and the F-B12 confirmation. Where a bullet above says a decision is needed before R3, it is recorded at F0. H-11, H-12 and H-14 are recorded before the second step of F1, which comes before R4.

**Passage** · `AA2`

Before:

> - **H-07 now covers both Strategy B windows and what a data gap in either does** `[Q1]`. It is needed for S0, as before.

After:

> - **H-07 now covers both Strategy B windows and what a data gap in either does** `[Q1]`. It is needed at F0. Until revision 9 it was needed for S0 `[AA2]`.

**H-07 has three parts** · `AA2`

Before:

> - **H-07 has three parts** `[U1]` `[U2]`: (a) the band window; (b) the daily-volatility window of `B2`; (c) an open position at a `W-strict` decision with no band. S0 needs all three.

After:

> - **H-07 has three parts** `[U1]` `[U2]`: (a) the band window; (b) the daily-volatility window of `B2`; (c) an open position at a `W-strict` decision with no band. F0 needs all three `[AA2]`.

**H-17 is needed at F0** · `AA2`

Before:

> - **H-17 is needed for S0** `[U3]`. It decides what `A` is after a session with no recorded return (SPEC §0.3). H-11 to H-16 each decide the outcome of one order or one session, and a fixture can state the expected output under each setting. H-17 decides the figure from which every later session of a run is sized, in every file of both strategies. It is therefore taken before the spec files are reviewed. Without it, S1 has no settled meaning for `A`; S2 cannot write the state-transition fixtures (A-44 to A-50, B-52 to B-57, and the clause of B-33 that refers to SPEC §0.3) `[Z1]`; S3 and S4 cannot report an engine as matching; and S5 cannot check assertions 19 and 20. Revision 6 said the open point blocked only the fixtures in which a priced session follows …

After:

> - **H-17 is needed at F0** `[U3]` `[AA2]`. It decides what `A` is after a session with no recorded return (SPEC §0.3). H-11 to H-16 each decide the outcome of one order or one session, and a fixture can state the expected output under each setting. H-17 decides the figure from which every later session of a run is sized, in every file of both strategies. Until revision 9 it was therefore taken at S0, before the spec files were reviewed. Under the gates in force from revision 10, Phase S builds SPEC §0.3 as the provisional rule, with `fre` as a defined alternative, and every artefact that rests on it says so: the meaning of `A` at S1; the state-transition fixtures at S2 (A-44 to A-50, B-52 to B-57, and the clause of B-33 that refers to SPEC §0.3) `[Z1]`; the engine reports at S3 and S4; and assertions 19 and 20 at S5. None of these is settled, and no engine is reported as matching a frozen specification, until the answer is recorded at F0 and F1 has re-run them. A different answer to question (a) is the largest rework a decision can cause: the equity state rule in both implementations and about thirteen fixtures. Revision 6 said the open point blocked only the fixtures in which a priced session follows …

**Status when revision 10 was issued, 28 December 2026 `[AA1]`.** · `AA1`

New:

> - **Status when revision 10 was issued, 28 December 2026 `[AA1]`.** You gave G-1 and G-2 on that day. They are recorded word for word in DEC ("Approvals on record") and in `07_synthetic_prototype/S0_RECORD_2026-12-28.md`, and the configuration register is written (`07_synthetic_prototype/CONFIGURATION_REGISTER.md`). You reviewed the register the same day, in the words "Reviewed, pass S0", and S0 is passed. F0 is not passed: H-06, H-07, H-13, H-15, H-16, H-17, H-18, the H-08 structure and the F-B12 confirmation are unanswered. No other gate was passed, and no project code had been written. From here on the status of every gate is kept in one place, `07_synthetic_prototype/GATE_STATUS.md`. This file states the gates and does not track them.

**Passage** · `AA2`

Before:

> - **A proposal to divide S0 is in `FINAL_CORRECTION_ADDENDUM_R9.md` §8 `[Z5]`.** It would let a parameterised synthetic prototype start before these answers, with every open decision carried as a labelled setting and no result citable. It is a proposal for your review. It is not in force, and the table above is unchanged.

After:

> - **The division of S0 proposed in `FINAL_CORRECTION_ADDENDUM_R9.md` §8 is in force from revision 10 `[AA2]`.** You accepted it on 28 December 2026 (G-2). It lets a parameterised synthetic prototype start before the answers that F0 needs, with every open decision carried as a labelled setting and no result citable. At revision 9 it was a proposal `[Z5]`. The tables of this section are now that structure.

**Controls on Phase S `[AA2]`.** · `AA2`

New:

> **Controls on Phase S `[AA2]`.** These are the controls of `FINAL_CORRECTION_ADDENDUM_R9.md` §8.4, with the conditions you attached to G-1 and G-2.
> 1. No market data, no vendor, no key and no broker at any point before R0 to R2. Phase S code reads hand-built synthetic bars only. G-1 and G-2 authorise no real market data, vendor download, broker connection, purchase, paper order or live order.
> 2. Every output carries the words *prototype, provisional configuration* and the full list of settings it ran with. A synthetic output is not a research result. None is cited, and none enters the trial ledger (§8.4 of this file).
> 3. A setting is in one of four states, and the label travels with every output: **provisional default** (a recommendation, awaiting your answer); **defined alternative** (has a fixture output; built so the fixture can be checked; unregistered); **not built** (no fixture output; built only if you approve it for testing); **settled** (a source fact or an accepted rule). Every unresolved decision stays labelled as unresolved.
> 4. No hypothesis and no sensitivity is registered by being built. An unapproved alternative is never described as a registered strategy. Registration happens only at F0, by your recorded answer.
> 5. The independent implementer sees specification text only. It does not see the primary engine or its outputs.
> 6. A later gate never repairs an earlier one. F1 re-runs S3 to S5 and does not inherit their passes.
>
> **Phase F — freeze of the research specification. Synthetic only; no market data `[AA2]`.**
>
> | # | Gate | Artefact | Pass condition |
> |---|---|---|---|
> | F0 | Decisions recorded | Your answers to H-06; H-07 (all three parts); the H-08 structure; H-13; H-15; H-16; H-17 (questions (a) and (b)); H-18; and the separate F-B12 confirmation, given or withheld; in a dated decisions file. This is what S0 was until revision 9, with H-13, H-15, H-16, H-18 and F-B12 added | Exists |
> | F1 | Research specification frozen | The spec files re-issued with the recorded answers and hashed; every fixture whose expected output changed, rewritten; S3, S4 and S5 re-run on the frozen configuration | Both implementations match the frozen fixtures, and all assertions in §3 hold. The paper, notebook and code files are frozen here, before R3. The `-exec` files are frozen the same way in a second step before R4, once H-11, H-12 and H-14 are recorded |

**Passage**

Replaced by the new passage beside it. The old text was:

> - S0 is not passed: H-06, H-07, H-17 and the H-08 structure are unanswered.

**row R3** · `AA2`

Before:

> | R3 | Source reconciliation and baseline replication (window W1) | Reconciliation report (§4) | Steps 1–2 exact; the rest explained |

After:

> | R3 | Source reconciliation and baseline replication (window W1) | Reconciliation report (§4) | Steps 1–2 exact; the rest explained. Requires F1 `[AA2]` |

**row R4** · `AA2`

Before:

> | R4 | Cost and execution stress | Full grid (§5) | Every cell reported |

After:

> | R4 | Cost and execution stress | Full grid (§5) | Every cell reported. Requires the second step of F1, for the `-exec` files `[AA2]` |

### A.2 `FINAL_USER_DECISIONS.md` (DEC)

#### DEC — FINAL_USER_DECISIONS.md

**Final reconciliation — the eighteen decisions that are yours.** · `AA1`

Before:

> … H-04, H-06 to H-08 and H-10 to H-17 what each one blocks `[Z1]` `[Z2]` `[Z3]` `[Z4]` `[Z5]`.

After:

> … H-04, H-06 to H-08 and H-10 to H-17 what each one blocks `[Z1]` `[Z2]` `[Z3]` `[Z4]` `[Z5]`. Revision 10 recorded your two approvals G-1 and G-2, which are not H-numbered, and changed no decision `[AA1]`.

**Passage** · `AA1`

Before:

> Nothing in this file is approved. Each decision has a recommended default and a **provisional planning assumption** (PA) used …

After:

> No H-numbered decision in this file is approved. The only approvals on record are G-1 and G-2, given on 28 December 2026 and set out under "Approvals on record" below. They answer none of H-01 to H-18 and do not give the F-B12 confirmation `[AA1]`. Each decision has a recommended default and a **provisional planning assumption** (PA) used …

#### DEC — Approvals on record `[AA1]`

**Passage** · `AA2`

New:

> Two approvals were given on 28 December 2026. They are not H-numbered. They were asked as G-1 and G-2 in `FINAL_CORRECTION_ADDENDUM_R9.md` §7.0.
>
> | ID | Question asked | Your answer, word for word | Status |
> |---|---|---|---|
> | G-1 | Do you give the go-ahead to write synthetic-only project code: specification files, fixture files, the engine and the independent implementation? | "G-1: YES. I authorise synthetic-only project development, including versioned specification files, synthetic fixture files, the primary engine, the independent implementation and causality tests." | APPROVED, 28 December 2026 |
> | G-2 | Do you accept the division of gate S0 proposed in section 8, so that the prototype can start before the decisions of group 1 are answered? | "G-2: YES. I accept the proposed division of gate S0 in R9 §8, allowing parameterised synthetic development to begin with provisional configurations." | APPROVED, 28 December 2026 |
>
> Conditions you attached, word for word:
> - "All unresolved decisions must remain explicitly labelled. Unapproved alternatives must not be represented as registered strategies. Synthetic outputs are not research results."
> - "No real market data, vendor downloads, broker connections, purchases, paper orders or live orders are authorised by these approvals."
>
> What the approvals cover, and what they do not:
> - G-1 authorises synthetic-only project development. It names five kinds of artefact, and they are those of gates S1 to S5 (`FINAL_VALIDATION_PROTOCOL.md` §1): versioned specification files, synthetic fixture files, the primary engine, the independent implementation and the causality tests.
> - The run-zone prototype (S6) is not among the five, and it needs H-09, which is unanswered. Nothing is built for it yet.
> - G-2 puts the gate structure of `FINAL_CORRECTION_ADDENDUM_R9.md` §8.3 into force `[AA2]`: S0 becomes "Prototype configuration recorded", and gates F0 and F1 stand before R3.
> - Neither approval answers any of H-01 to H-18, gives the F-B12 confirmation, registers a hypothesis or a sensitivity, or passes a gate by itself. S0 passes when the configuration register has been written and you have reviewed it. You reviewed it on 28 December 2026, in the words "Reviewed, pass S0". That review passes S0 and approves none of the fifteen settings in the register.
> - The dated record is `07_synthetic_prototype/S0_RECORD_2026-12-28.md`. The configuration register is `07_synthetic_prototype/CONFIGURATION_REGISTER.md`.
> - G-1 and G-2 here are the two approvals of `FINAL_CORRECTION_ADDENDUM_R9.md` §7.0. They are not the High package's gates "G-1 to G11" named in row F5 of `FINAL_CHANGELOG.md`.

#### DEC — Order of consequence

**row 17** · `AA2`

Before:

> … evaluation can be described at all. Ranked last only because it was added last; it is needed at S0 `[U3]`. The separate F-B12 confirmation sits under it and is not given by an answer to (a) or (b) …

After:

> … evaluation can be described at all. Ranked last only because it was added last; it is needed at F0, and was needed at S0 until revision 9 `[U3]` `[AA2]`. The separate F-B12 confirmation sits under it and is not given by an answer to (a) or (b) …

**row The synthetic prototype starts (gate S0)** · `AA1` `AA2`

New:

> | The synthetic prototype starts (gate S0) | No H-numbered decision. Your approvals G-1 and G-2, given on 28 December 2026, and the configuration register reviewed by you `[AA1]` `[AA2]` |
> | The research specification is frozen (gates F0 and F1, before R3) | H-06, H-07 (three parts), H-17 (questions (a) and (b)), the structure of H-08 `[U1]` `[U2]` `[U3]`. Until revision 9 these four were needed at S0. F0 also needs H-13, H-15, H-16, H-18 and the F-B12 confirmation, which the rows below name as well `[AA2]` |

**row Specifications are finalised and fixtures written (gate S0)**

Replaced by the new passage beside it. The old text was:

> | Specifications are finalised and fixtures written (gate S0) | H-06, H-07 (three parts), H-17 (questions (a) and (b)), the structure of H-08 `[U1]` `[U2]` `[U3]` |

#### DEC — H-06 — Which Strategy B signal is evaluated · NOT APPROVED

**row Depends on / blocks** · `AA2`

Before:

> | Depends on / blocks | Needed at gate S0 under the gates in force. Both readings are already written as separate files, so the answer changes which files are run and changes no rule `[Z5]` |

After:

> | Depends on / blocks | Needed at gate F0. Until revision 9 it was needed at S0 `[AA2]`. Both readings are already written as separate files, so the answer changes which files are run and changes no rule `[Z5]` |

#### DEC — H-07 — The window rule for Strategy B when a value is missing (F-B2, F-B10, F-B11, F-BX3) · NOT APPROVED

**row Depends on / blocks** · `AA2`

Before:

> | Depends on / blocks | Needed at gate S0 under the gates in force. Fixture outputs exist for both settings of `window_rule`, for `V-consecutive`, and for `exit` and `hold`. `V-span` has a read table only (B-47). `V-scaled`, alternatives (2) and (3) of part (a) and alternative (3) of part (c) have none, so choosing one of them means new fixtures first `[Z5]` |

After:

> | Depends on / blocks | Needed at gate F0. Until revision 9 it was needed at S0 `[AA2]`. Fixture outputs exist for both settings of `window_rule`, for `V-consecutive`, and for `exit` and `hold`. `V-span` has a read table only (B-47). `V-scaled`, alternatives (2) and (3) of part (a) and alternative (3) of part (c) have none, so choosing one of them means new fixtures first `[Z5]` |

#### DEC — H-08 — Economic hurdle, cost range and horizon · USER DECISION

**row Depends on / blocks** · `AA2`

Before:

> | Depends on / blocks | The structure is needed at gate S0 under the gates in force, and changes no fixture. The numbers are needed before R7 `[Z5]` |

After:

> | Depends on / blocks | The structure is needed at gate F0, and changes no fixture. Until revision 9 it was needed at S0 `[AA2]`. The numbers are needed before R7 `[Z5]` |

#### DEC — H-17 — Account equity after a session with no recorded return (F-X1) · NOT APPROVED

**row Depends on / blocks** · `AA2`

Before:

> | Depends on / blocks | Needed at gate S0. It fixes what `A` means in every spec file, so it stands before S1 to S5 as well: no engine is complete without it. Related to H-13, which decides how an incomplete evaluation is reported. The separate F-B12 confirmation is not a condition of S0. With an answer to (a), it is needed before any code-file output outside the reconciliation …

After:

> | Depends on / blocks | Needed at gate F0. Until revision 9 it was needed at S0 `[AA2]`. It fixes what `A` means in every spec file, and no engine is complete without it. In Phase S the rule of §0.3 is built as the provisional default and labelled as such; no engine is reported as matching a frozen specification until the answer is recorded and F1 has re-run it. Related to H-13, which decides how an incomplete evaluation is reported. The separate F-B12 confirmation is recorded at F0 beside it and is not given by it. With an answer to (a), it is needed before any code-file output outside the reconciliation …

### A.3 `FINAL_PREIMPLEMENTATION_CHECKLIST.md` (CHECK)

#### CHECK — FINAL_PREIMPLEMENTATION_CHECKLIST.md

**Passage** · `AA1`

Before:

> Nothing on this list has been started. Completing this list is not approval to implement; each stage needs your go-ahead.

After:

> Until 28 December 2026 nothing on this list had been started. On that day you gave G-1 and G-2 (`FINAL_USER_DECISIONS.md`, "Approvals on record"). They authorise synthetic-only development, which is items 3.1 to 3.6, and nothing that touches real data, a vendor or a broker `[AA1]`. Items 1.10 to 1.12 were done the same day, so gate S0 is passed. When revision 10 was issued no project code had been written; the status of each later item is kept in `07_synthetic_prototype/GATE_STATUS.md`. Completing this list is not approval to implement; every other stage needs your go-ahead.

**Passage** · `AA2`

Before:

> Gate names (S0–S6, R0–R11) are those in `FINAL_VALIDATION_PROTOCOL.md` §1.

After:

> Gate names (S0–S6, F0, F1, R0–R11 `[AA2]`) are those in `FINAL_VALIDATION_PROTOCOL.md` §1.

#### CHECK — Stage 1 — Decisions that unblock synthetic work `[C4]`

**Passage** · `AA1` `AA2`

New:

> **1.0. Needed to start the synthetic prototype (gate S0) `[AA1]` `[AA2]`.**
>
> | # | Item | Who | Blocked by |
> |---|---|---|---|
> | 1.10 | Give G-1 (go-ahead for synthetic-only project code) and G-2 (the gate structure of `FINAL_CORRECTION_ADDENDUM_R9.md` §8.3). Given on 28 December 2026 | You | — |
> | 1.11 | Record G-1 and G-2 word for word in a dated record, and write the configuration register (`07_synthetic_prototype/`). Done on 28 December 2026 | Assistant | 1.10 |
> | 1.12 | Review the configuration register. Gate S0 passes when you have. Done on 28 December 2026, in the words "Reviewed, pass S0" | You | 1.11 |
>
> **1A. Needed to freeze the research specification (gate F0). Until revision 9 these stood at gate S0 and held up items 3.1–3.6. They no longer do `[AA2]`.**

**Passage**

Replaced by the new passage beside it. The old text was:

> **1A. Needed to finalise the specifications and write fixtures (gate S0).**

**row 1.5** · `AA2`

Before:

> | 1.5 | Record the answers to 1.1–1.3 and 1.7 in a dated decisions file (gate S0) | Assistant | 1.1–1.3, 1.7 |

After:

> | 1.5 | Record the answers to 1.1–1.3 and 1.7, and to item 4.10, in a dated decisions file (gate F0, with item 1.9; until revision 9 this was gate S0, without 4.10) `[AA2]` | Assistant | 1.1–1.3, 1.7, 4.10 |

**row 1.8** · `AA2`

Before:

> … reconciliation table. A yes to H-17 (a) or (b) does not give it. It is not a condition of S0. It is needed for item 3.3 to write the second output of fixture B-63 and one clause of B-55, …

After:

> … reconciliation table. A yes to H-17 (a) or (b) does not give it. It is not a condition of S0; your answer is recorded at F0 `[AA2]`. It is needed for item 3.3 to write the second output of fixture B-63 and one clause of B-55, …

#### CHECK — Stage 3 — Possible with no market data at all (Phase S)

**row 3.1** · `AA2`

Before:

> | 3.1 | Split the spec register into one versioned file per spec ID; hash each | S1 | Assistant drafts, you review | 1.5 |

After:

> | 3.1 | Split the spec register into one versioned file per spec ID, each with its configuration block; hash each | S1 | Assistant drafts, you review | 1.12 `[AA2]` |

**row 3.4** · `AA1`

Before:

> | 3.4 | Build the engine against the fixtures | S3 | Main session | 3.1, your go-ahead to write code; 3.3 before the gate can pass `[Z5]` |

After:

> | 3.4 | Build the engine against the fixtures | S3 | Main session | 3.1; your go-ahead to write code, given as G-1 `[AA1]`; 3.3 before the gate can pass `[Z5]` |

**row 3.5** · `AA1`

Before:

> | 3.5 | Build the independent implementation from spec text only | S4 | Independent implementer, blind | 3.1, your go-ahead; 3.3 before the gate can pass `[Z5]` |

After:

> | 3.5 | Build the independent implementation from spec text only | S4 | Independent implementer, blind | 3.1; your go-ahead, given as G-1 `[AA1]`; 3.3 before the gate can pass `[Z5]` |

**row 3.12** · `AA2`

New:

> | 3.12 | Freeze. Re-issue and hash the spec files with the recorded answers; rewrite any fixture whose expected output changed; re-run 3.4 to 3.6 and 3.11 on the frozen configuration. The paper, notebook and code files first; the `-exec` files in a second step once item 4.9 is answered `[AA2]` | F1 | As for 3.1 to 3.6 and 3.11 | 1.5, 1.9, 3.4 to 3.6; for the second step also 4.9 |

**Passage** · `AA2`

Before:

> Items 3.1 to 3.6 all stand behind item 1.5, and so behind H-17 as well as H-06, H-07 and the H-08 structure. The equity rule is part of every spec file (3.1), of the fixture set (3.3), of both engines (3.4, 3.5) and of the causality assertions (3.6) `[U3]`. H-17 here means questions (a) and (b). The separate F-B12 confirmation (items 1.8 and 1.9) …

After:

> Until revision 9, items 3.1 to 3.6 all stood behind item 1.5, and so behind H-17 as well as H-06, H-07 and the H-08 structure. From revision 10 they stand behind item 1.12 only, and are built on the provisional configuration of the register `[AA2]`. The equity rule is still part of every spec file (3.1), of the fixture set (3.3), of both engines (3.4, 3.5) and of the causality assertions (3.6) `[U3]`. Each of those is therefore provisional until H-17 is recorded at F0 and item 3.12 has re-run them. H-17 here means questions (a) and (b). The separate F-B12 confirmation (items 1.8 and 1.9) …

**Passage** · `AA1`

Before:

> Stage 3 writes code. This document does not authorise it.

After:

> Stage 3 writes code. This document does not authorise it. Your approval G-1 of 28 December 2026 does, for synthetic-only work: items 3.1 to 3.6 `[AA1]`. It authorises no real market data, vendor download, broker connection, purchase, paper order or live order. Items 3.7 to 3.10 concern the run zone and wait for H-09.

**Passage** · `AA2`

Before:

> A proposal to let a parameterised synthetic prototype begin before item 1.5 is in `FINAL_CORRECTION_ADDENDUM_R9.md` §8. It is not in force, and the tables here are unchanged by it `[Z5]`.

After:

> The division of gate S0 proposed in `FINAL_CORRECTION_ADDENDUM_R9.md` §8 is in force from revision 10: you accepted it as G-2 on 28 December 2026 `[AA2]`. A parameterised synthetic prototype may begin once item 1.12 is done, before item 1.5. At revision 9 this was a proposal `[Z5]`.

#### CHECK — Stage 5 — Real data, inside the run zone only (Phase R)

**row 5.3** · `AA2`

Before:

> | 5.3 | Source reconciliation and baseline replication on W1 | R3 | 5.2, 4.10 `[P1]` `[P2]` |

After:

> | 5.3 | Source reconciliation and baseline replication on W1 | R3 | 5.2, 4.10 `[P1]` `[P2]`, 3.12 `[AA2]` |

**row 5.4** · `AA2`

Before:

> | 5.4 | Cost and execution stress on W1. Bar-level entry prices are proxies, not fills `[J1]` | R4 | 5.3, 4.6, 4.7, 4.9 `[Z5]` |

After:

> | 5.4 | Cost and execution stress on W1. Bar-level entry prices are proxies, not fills `[J1]` | R4 | 5.3, 4.6, 4.7, 4.9 `[Z5]`, the second step of 3.12 `[AA2]` |

### A.4 `FINAL_RECONCILIATION_REPORT.md` (REPORT)

#### REPORT — 1. Verdict

**Revision 9 `[Z5]`.** · `AA2`

Before:

> … those answers, with every open decision carried as a labelled setting and no result citable. That proposal is for your review and is not in force. There are now eighteen decisions: H-18 is new, and the F-B12 confirmation under H-17 is separate …

After:

> … those answers, with every open decision carried as a labelled setting and no result citable. At revision 9 that proposal was for your review and was not in force; the revision 10 paragraph below records what changed `[AA2]`. There are now eighteen decisions: H-18 is new, and the F-B12 confirmation under H-17 is separate …

**Revision 10 `[AA1]` `[AA2]`.** · `AA1` `AA2`

New:

> **Revision 10 `[AA1]` `[AA2]`.** On 28 December 2026 you gave two approvals, G-1 and G-2 (`FINAL_USER_DECISIONS.md`, "Approvals on record"). G-1 authorises synthetic-only project development. G-2 accepts the division of gate S0, which is therefore in force (`FINAL_VALIDATION_PROTOCOL.md` §1). The second sentence of the verdict is superseded to this extent: a parameterised synthetic prototype may begin once you have reviewed the configuration register (gate S0), without waiting for H-06, H-07, H-17 or the structure of H-08. Those answers, with H-13, H-15, H-16, H-18 and the F-B12 confirmation, are now needed at gate F0, before the specification is frozen. The first sentence stands: the design is not ready for specification freeze, and no H-numbered decision is approved. Everything that touches real market data remains blocked. You reviewed the register the same day and S0 is passed. When revision 10 was issued no project code had been written. A synthetic output, when one exists, is not a research result. From here on the status of each gate is kept in `07_synthetic_prototype/GATE_STATUS.md`.

**row `FINAL_CORRECTION_ADDENDUM_R10.md`**

New:

> | `FINAL_CORRECTION_ADDENDUM_R10.md` | Revision 10, 28 December 2026: your approvals G-1 and G-2, word for word; the gate structure they put into force, with before and after; and what gate S0 still needs |

### A.5 `FINAL_STRATEGY_SPEC_REGISTER.md` (SPEC)

#### SPEC — 6. Unresolved before any spec can be frozen

**Passage** · `AA2`

Before:

> Which gate each item blocks `[C4]`: items 2 and 3, and the structure of item 4, block the spec drafts and fixtures (gate S0). Item 10 is closed. Items 9 and 11 are needed at gate R2 and do not block Phase S, because fixtures supply their own gap classes and halt records. Item 12 is needed before R4, and its third choice (H-13) before R3, because a paper file can hold an unpriced session since revision 5 `[Z5]`. It does not block Phase S: H-11 and H-12 are declared parameters with a fixture output under each setting, and H-13 is specified at its default `[J4]` `[Z5]`. Item 13 (H-14) is needed before R4 and does not block Phase S; it is specified at its default `[K3]` `[Z5]`. Items 14 and 15 are needed before R3 and do not block Phase S, for the same reason `[P1]` `[P2]`. Item 16 is written in §4.5, §4.9 and §4.10 and waits on item 3 `[Q1]`. Item 17 is needed at gate R2 and does not block Phase S `[Q4]`. Item 18 is written in §0.3 and waits on H-17. It blocks gate S0, and through it S1 to S5. Revision 6 said it blocked only some fixtures at S2, which understated it `[U3]`. Items 19 and 20 wait on H-07 and block S0 with item 3 `[U1]` `[U2]`. Item 21 blocks no gate `[U4]`. The rest block a Phase R gate or the freeze, not Phase …

After:

> Which gate each item blocks `[C4]`: items 2 and 3, and the structure of item 4, are needed at gate F0, before the research specification is frozen. Until revision 9 they blocked the spec drafts and fixtures at gate S0; from revision 10 Phase S proceeds on the provisional configuration (VAL §1) `[AA2]`. Item 10 is closed. Items 9 and 11 are needed at gate R2 and do not block Phase S, because fixtures supply their own gap classes and halt records. Item 12 is needed before R4, and its third choice (H-13) before R3, because a paper file can hold an unpriced session since revision 5 `[Z5]`. It does not block Phase S: H-11 and H-12 are declared parameters with a fixture output under each setting, and H-13 is specified at its default `[J4]` `[Z5]`. Item 13 (H-14) is needed before R4 and does not block Phase S; it is specified at its default `[K3]` `[Z5]`. Items 14 and 15 are needed before R3 and do not block Phase S, for the same reason `[P1]` `[P2]`. Item 16 is written in §4.5, §4.9 and §4.10 and waits on item 3 `[Q1]`. Item 17 is needed at gate R2 and does not block Phase S `[Q4]`. Item 18 is written in §0.3 and waits on H-17. It is needed at F0; until revision 9 it blocked gate S0, and through it S1 to S5 `[AA2]`. Revision 6 said it blocked only some fixtures at S2, which understated it `[U3]`. Items 19 and 20 wait on H-07 and are needed at F0 with item 3 `[U1]` `[U2]` `[AA2]`. Item 21 blocks no gate `[U4]`. The rest block a Phase R gate or the freeze, not Phase …

**row 16** · `AA2`

Before:

> | 16 | The 14-session window and the daily-volatility window when a value is missing. Rule written in §4.5 (F-B2), §4.9 (F-B10) and §4.10 (F-BX3) `[Q1]` `[Q2]` `[Q3]` | Your decision H-07. Not approved. It blocks gate S0 together with item 3 |

After:

> | 16 | The 14-session window and the daily-volatility window when a value is missing. Rule written in §4.5 (F-B2), §4.9 (F-B10) and §4.10 (F-BX3) `[Q1]` `[Q2]` `[Q3]` | Your decision H-07. Not approved. It is needed at gate F0 together with item 3 `[AA2]` |

**row 18** · `AA2`

Before:

> … H-17, which a yes to (a) or (b) does not give `[Z1]`. Not approved. Questions (a) and (b) block gate S0: `A` is part of every spec file, and no engine is complete without the rule. The F-B12 confirmation holds up only what VAL §1 lists: the second output of fixture B-63, …

After:

> … H-17, which a yes to (a) or (b) does not give `[Z1]`. Not approved. Questions (a) and (b) are needed at gate F0 `[AA2]`: `A` is part of every spec file, and no engine is complete without the rule. In Phase S the rule of §0.3 is built as the provisional default. The F-B12 confirmation holds up only what VAL §1 lists: the second output of fixture B-63, …

### A.6 `FINAL_CHANGELOG.md` (CL)

#### CL — FINAL_CHANGELOG.md

**Revision 10, 28 December 2026.**

New:

> - **Revision 10, 28 December 2026.** Section AA records your approvals G-1 and G-2 and the gate structure they put into force; the full text is in `FINAL_CORRECTION_ADDENDUM_R10.md`. Row L4 is qualified by AA2. No trading rule, fixture output or decision status changed. The two-letter tag follows Z and names no setting.

#### CL — AA. Revision 10

**section AA**

New:

> (Section AA of `FINAL_CHANGELOG.md` is new: two rows, AA1 and AA2, and a closing paragraph. It repeats section 3 above in changelog form and is not quoted again here.)
