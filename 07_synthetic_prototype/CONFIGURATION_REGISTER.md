# CONFIGURATION_REGISTER.md

**Configuration register for the parameterised synthetic prototype.** Version 0.3, 31 December 2026. Version 0.1 was written and reviewed on 28 December. **Prototype, provisional configuration.**

This is the register that gate S0 requires (`06_final_reconciliation/supporting/FINAL_VALIDATION_PROTOCOL.md` §1). It is the table of `FINAL_CORRECTION_ADDENDUM_R9.md` §8.4, which you accepted as part of G-2, written out as a file with a state label on every entry. It adds no setting and no rule.

**You reviewed version 0.1 on 28 December 2026, and gate S0 is passed.** Section 6 says what the review confirmed. It approved none of the fifteen settings. **Version 0.2 corrected two entries after your review R10.1, and version 0.3 says more exactly what SETTLED means. You have reviewed neither.** Section 7 lists the corrections. No default, no built alternative and no decision changed.

Short names: SPEC, VAL and DEC are `FINAL_STRATEGY_SPEC_REGISTER.md`, `FINAL_VALIDATION_PROTOCOL.md` and `FINAL_USER_DECISIONS.md` in `06_final_reconciliation/supporting/`.

---

## 1. What this register is, and is not

- It lists every open decision that changes what the prototype builds, as a named setting, with the value the prototype uses by default.
- A default here is a **provisional default**: my recommendation in DEC, awaiting your answer. It is not your decision and it is not approved.
- Nothing in this file registers a hypothesis or a sensitivity. Registration happens only at gate F0, by your recorded answer.
- No output produced under this register is a research result.

## 2. The four states

Every setting value is in exactly one state. The label is written beside the value in every specification file, fixture and report.

| State | Meaning | Built in the prototype? |
|---|---|---|
| **PROVISIONAL DEFAULT** | The recommended default in DEC. Awaiting your answer | Yes |
| **DEFINED ALTERNATIVE — UNREGISTERED** | An alternative that already has a fixture output in VAL §2. Built only so that the fixture can be checked | Yes, labelled unregistered |
| **NOT BUILT** | An alternative that DEC describes and that has no fixture output | No. Built only if you approve it for testing, after its rule and fixtures are written |
| **SETTLED** | Fixed in the file, and no setting: no run can change it. It is a source fact, a figure of the listing or notebook, or a choice of this project that no earlier review rejected (DEC, "Not decisions"). The label does not say which. Each specification file says it for every fixed entry, in its table "Fixed entries". A choice of this project is yours to accept or change when you review the file at S1 | Yes |

## 3. The settings

Every row is an open decision. None is approved.

| # | Setting | Where defined | Decision | PROVISIONAL DEFAULT | DEFINED ALTERNATIVE — UNREGISTERED | NOT BUILT |
|---|---|---|---|---|---|---|
| 1 | Strategy B signal reading | SPEC §0.2, §4.6 | H-06 | Both readings, as the separate files `.text` and `.code` | — | — |
| 2 | `window_rule` | SPEC §4.5 | H-07 (a) | `W-substitute` | `W-strict` | Passing over data gaps; a carried price in the window |
| 3 | `vol_window_rule` | SPEC §4.9 | H-07 (b) | `V-consecutive` | — | `V-span`, `V-scaled` |
| 4 | `strict_undefined_action` | SPEC §4.5 | H-07 (c) | `exit` | `hold` | Close only when beyond VWAP |
| 5 | `equity_rule` | SPEC §0.3 | H-17 (a), (b) | `compound`, with the rule of SPEC §0.3 | `fre` | Carry the last equity; restart from the starting capital; stop at the first unpriced session |
| 6 | Code-file output outside the reconciliation table | SPEC §4.10 rule 7 (F-B12) | The separate F-B12 confirmation | **Off.** A code file produces its reconciliation table only | — | SPEC §4.10 rule 7 outside the reconciliation table, until you confirm F-B12 or approve it for testing |
| 7 | `opening_gap_record` | SPEC §2.7 | H-15 | `by_cause` | `unpriced_any` | — |
| 8 | `pc_rule` | SPEC §4.8 | H-16 | `carry_verified` | `strict` | The official daily close |
| 9 | `paper_gap_rule` | SPEC §2.5, §2.6 | H-18 | `as_exec` | — | Rows present; any missing bar unpriced |
| 10 | `lifetime_rule` | SPEC §2.5 | H-11 | `F-AX3` | `SG-reopen`, `SG-nextbar` | A lifetime in minutes |
| 11 | `notrade_record` | SPEC §2.5 | H-12 | `zero_no_fill` | `nextbar_fill`, `unpriced` | — |
| 12 | A missing bar in an open position | SPEC §2.6 | H-14 | SPEC §2.6 as written | — | A stricter rule; a looser rule |
| 13 | Completeness rule for a headline | VAL §8.5 | H-13 | VAL §8.5 as written | — | Leaving the rule out; an ex-ante bound |
| 14 | `cap_d` and the margin scenario | SPEC §3 | H-05 | `M-1x` and `M-maint-ref`, side by side, no broker named | — | `M-broker-written`, which needs a broker's written schedule |
| 15 | Cost model and cost scenario | SPEC §5 | H-08 | `CM-bar`; Gross, Paper cost, `S1` and `S2` as labels only | The grid levels of VAL §5 | `CM-quote` and `EQ`, which need quote data |

Notes on single rows:
- **Row 5.** A different answer to H-17 (a) is the largest rework a decision can cause: the equity state rule in both implementations and fixtures A-44 to A-50 and B-52 to B-57.
- **Row 6.** Four things stay withheld until F-B12 is answered: the second output of fixture B-63, one clause of B-55, the other-output clause of assertion 21, and two sentences of VAL §8.5. They are listed as withheld wherever they would appear.
- **Row 14.** Version 0.1 listed `M-paper` as a defined alternative. It is not one (section 3.1).
- **Row 15.** No hurdle, cost range or horizon is set. The H-08 numbers are yours and are needed before R7.

### 3.1 Source facts that look like settings, and are not

| Entry | Value | State | Why it is not a setting |
|---|---|---|---|
| `target_R` in `A-nb2025` | `inf`: the notebook as coded has no target | SETTLED | It is read from the notebook. It has no alternative. Another multiple can be given only as a test input, so that the coded calculation can be checked. Version 0.5 of the specification file listed 10 as an alternative under a label that is not one of the four states |
| `M-paper`, the cap in `A1-paper.*`, `A2-paper.*` and `B2-paper` | 4.00, long and short | SETTLED | It is a figure the papers state (SPEC §3). Each of those files holds it as a fixed value. No run can change it there, and every `-exec` run that names it is refused. It is no answer to H-05 |

**Test inputs** (convention IC-89) are numbers a test hands to a program beside the run: a target multiple, a starting capital, a cap or four costs. They are in no state, because they are no setting. They are in no specification file and cannot be written into a run.

### 3.2 Sensitivities the specification names and no program can run

VAL §5 lists these dimensions. They need no answer from you before F0, and none is built. The first belongs to the question `SSR` in DEC, which is needed before the second step of F1.

| Dimension | Where | State |
|---|---|---|
| A short entry taken although a short-sale restriction is known, in Strategy A. Strategy B sends the order in every `-exec` run (SPEC §4.6, IC-35), and leaving it out is not built there. Both rules are choices of this project | SPEC §2.3; VAL §5 | NOT BUILT |
| The scheduled exit at the open of the last regular bar | SPEC §2.3; VAL §5 | NOT BUILT |
| Larger account sizes with the cap on the median volume of the same minute | SPEC §2.3; VAL §5 | NOT BUILT |

## 4. The specification files the prototype covers

Nineteen spec IDs, from SPEC §0.2. Their existence is SETTLED; their open settings are the rows above.

| Strategy | Spec IDs |
|---|---|
| A, paper | `A1-paper.touch`, `A1-paper.through`, `A2-paper.touch`, `A2-paper.through` |
| A, notebook | `A-nb2025`, `A-nb2026` |
| A, executable | `A1-exec`, `A2-exec` |
| B, paper | `B0-paper`, `B1-paper`, `B2-paper` |
| B, code | `B1-code-py`, `B1-code-matlab`, `B2-code-py`, `B2-code-matlab` |
| B, executable | `B1-exec.text`, `B1-exec.code`, `B2-exec.text`, `B2-exec.code` |

Not built in the prototype: anything SPEC §0.2 places outside every baseline, each of which would need registration as a new hypothesis.

## 5. Controls

These are the six controls of VAL §1, which carry the conditions you attached to G-1 and G-2.

1. Synthetic bars only. No market data, vendor, key or broker.
2. Every output carries the words *prototype, provisional configuration* and the full list of settings it ran with. No output is a research result, is cited, or enters the trial ledger.
3. Every setting value carries one of the four state labels of section 2. Every unresolved decision stays labelled as unresolved.
4. Nothing is registered by being built. An unapproved alternative is never described as a registered strategy.
5. The independent implementer sees specification text only.
6. A pass at S3, S4 or S5 is a pass on this configuration. F1 re-runs them on the frozen configuration and does not inherit the pass.

## 6. What your review is asked to confirm

Reviewing this file approves none of the fifteen decisions. It confirms three things only:

1. The fifteen rows are the complete list of open settings you expect the prototype to carry.
2. Each value sits in the right column: a default you have not approved is shown as provisional, and nothing unapproved is shown as registered.
3. The "NOT BUILT" column is right: nothing in it is built unless you approve it for testing.

If you want a NOT BUILT alternative built for testing, or a DEFINED ALTERNATIVE left out, say which, and I will change the register before S1 begins.

## 7. Change log of this register

| Version | Date | Change |
|---|---|---|
| 0.1 | 28 December 2026 | First written, from `FINAL_CORRECTION_ADDENDUM_R9.md` §8.4. Reviewed by you the same day, in the words "Reviewed, pass S0". No setting was changed or approved |
| 0.2 | 29 December 2026 | After your review R10.1. Row 14: `M-paper` removed from the defined alternatives; it is a fixed source figure. New section 3.1 for the two source facts, and section 3.2 for three sensitivities that SPEC names and that were in no list. No default and no built alternative changed. **Not yet reviewed by you** |
| 0.3 | 31 December 2026 | After the audit of specification version 0.6.2. Section 2: SETTLED does not say that the source says so, and the specification files now print the basis of each fixed entry. Section 3.2: the opposite short-sale rules of the two strategies, and the question `SSR`. No row of section 3, no default and no built alternative changed. **Not yet reviewed by you** |
