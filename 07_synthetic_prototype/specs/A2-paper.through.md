# A2-paper.through

**Prototype, provisional configuration.** Specification draft, version 0.6.3, 31 December 2026. Not frozen. Run class `baseline_replication`; TQQQ, synthetic bars only.

The rules of this file are the configuration block, the reading below it, and the rule modules it lists. The modules are verbatim extracts of the register and the validation protocol. The hash of this file covers all three.

## Configuration

```json
{
 "spec_id": "A2-paper.through",
 "spec_version": "0.6.3",
 "label": "prototype, provisional configuration",
 "gate": "S1 draft; not a freeze",
 "run_class": "baseline_replication",
 "strategy": "A",
 "family": "paper",
 "instrument": "TQQQ",
 "register": {
  "file": "06_final_reconciliation/supporting/FINAL_STRATEGY_SPEC_REGISTER.md",
  "revision": "10.1.3",
  "sha256": "27f0602586cb6005019c4bed3a737cbfcf8b26ba9663ae78e297ab9b6fecb5af"
 },
 "fixed": {
  "A_0": "25000",
  "risk_fraction": "0.01",
  "cap": "4",
  "target_R": "10",
  "target_test": "through",
  "commission_per_share": "0.0005",
  "slippage": "0",
  "entry_bar": "09:35",
  "exit_scan_from": "09:35"
 },
 "fixed_state": "SETTLED",
 "fixed_follows_setting": {},
 "settings": {
  "equity_rule": {
   "value": "compound",
   "state": "PROVISIONAL DEFAULT",
   "decision": "H-17 (a), (b)",
   "defined_alternatives": [
    "fre"
   ],
   "alternatives_state": "DEFINED ALTERNATIVE — UNREGISTERED",
   "not_built": [
    "carry the last equity",
    "restart from the starting capital",
    "stop at the first unpriced session"
   ],
   "defined_in": "SPEC §0.3"
  },
  "opening_gap_record": {
   "value": "by_cause",
   "state": "PROVISIONAL DEFAULT",
   "decision": "H-15",
   "defined_alternatives": [
    "unpriced_any"
   ],
   "alternatives_state": "DEFINED ALTERNATIVE — UNREGISTERED",
   "not_built": [],
   "defined_in": "SPEC §2.7"
  },
  "paper_gap_rule": {
   "value": "as_exec",
   "state": "PROVISIONAL DEFAULT",
   "decision": "H-18",
   "defined_alternatives": [],
   "alternatives_state": null,
   "not_built": [
    "rows present",
    "any missing bar unpriced"
   ],
   "defined_in": "SPEC §2.5, §2.6"
  },
  "lifetime_rule": {
   "value": "F-AX3",
   "state": "PROVISIONAL DEFAULT",
   "decision": "H-11",
   "defined_alternatives": [
    "SG-reopen",
    "SG-nextbar"
   ],
   "alternatives_state": "DEFINED ALTERNATIVE — UNREGISTERED",
   "not_built": [
    "a lifetime in minutes"
   ],
   "defined_in": "SPEC §2.5"
  },
  "notrade_record": {
   "value": "zero_no_fill",
   "state": "PROVISIONAL DEFAULT",
   "decision": "H-12",
   "defined_alternatives": [
    "nextbar_fill",
    "unpriced"
   ],
   "alternatives_state": "DEFINED ALTERNATIVE — UNREGISTERED",
   "not_built": [],
   "defined_in": "SPEC §2.5"
  }
 },
 "manifest_fields": null,
 "rule_modules": [
  {
   "id": "R-0.0",
   "file": "rules/R-0.0_conventions.md",
   "sha256": "e5070d0fb44519f8386078d60607b49369fc1e2617f424fd7a96cc567250bf0d"
  },
  {
   "id": "R-0.3",
   "file": "rules/R-0.3_account_equity.md",
   "sha256": "b14686862bc0402d36e3e2845fa8d1dc1be2fba5f0b1218696d3569e271b802f"
  },
  {
   "id": "R-1.1",
   "file": "rules/R-1.1_A_paper.md",
   "sha256": "f174f8a6360de36b2b71e9f1d41377468c792290283ae371843489a291f2fddc"
  },
  {
   "id": "R-1.5",
   "file": "rules/R-1.5_two_R_units.md",
   "sha256": "8eb3d468d5f8cda8845d77a6b751dc0879c473d69b49a4945e9b792e8b92e248"
  },
  {
   "id": "R-2.5",
   "file": "rules/R-2.5_missing_fill_reference.md",
   "sha256": "7172f6c92071bf3ea7fa0a5e561aaa4c292de0367dad2d0706802a2f08325cd6"
  },
  {
   "id": "R-2.6",
   "file": "rules/R-2.6_missing_bar_in_session.md",
   "sha256": "23602e66b410f20a6c68ca1b4b225ade2c813d0dc8d659cd05315477ba75e000"
  },
  {
   "id": "R-2.7",
   "file": "rules/R-2.7_missing_opening_bar.md",
   "sha256": "f5aaebee68004f9408b160fd3b2495395ff0ad64fbebdb45b51faa27fcd75ef8"
  },
  {
   "id": "V-8.1",
   "file": "rules/V-8.1_estimators.md",
   "sha256": "764c80a0d0de3d6c3100cd86413daaf30b7fbd6b3bb0bdefa50656c5ac7d1740"
  },
  {
   "id": "V-8.5",
   "file": "rules/V-8.5_sessions_with_no_return.md",
   "sha256": "97105b3c19d439895f9b21056b2193c4ec62a14a044fef71257c2b8cc1a18a56"
  },
  {
   "id": "IC",
   "file": "rules/IC_IMPLEMENTATION_CONVENTIONS.md",
   "sha256": "b58dddcf61f0ab20501d58d5ae9125cac8622180735cb8571ced547bf8cae2d3"
  },
  {
   "id": "R-1.2",
   "file": "rules/R-1.2_A2_paper.md",
   "sha256": "ad7bae06c6436aa4c7be3a18499a6a34b8bea17e0e0b614fff9b1c319841dfc6"
  }
 ]
}
```

## Reading

- SPEC §1.1 is the rule set. The target is filled only when a bar trades **through** it: long `H[b] > T`, short `L[b] < T`.
- All prices, the direction included, are TQQQ's own one-minute bars, as traded. The paper does not say whether its prices were adjusted for splits, so that is a choice of this project (F-A12). A figure of the paper suggests that they were. A result above the paper's may come from this (SPEC §1.2).
- The paper's sample is 1 January 2016 to 17 February 2023 (ORB p.4). It reports 1,795 trades, and by a calendar count the sample has as many sessions. This file should make fewer: a flat first candle opens no position, and halts covered opening minutes on two days of March 2020 (SPEC §1.1).
- Bars 09:30 to 09:35 are opening inputs (SPEC §2.7). A bar missing after the entry follows SPEC §2.6, read as `paper_gap_rule = as_exec`; a price taken from a bar that exists is this file's own.
- The entry bar 09:35 is an opening input and never a missing fill reference, so no opening order of this file reaches SPEC §2.5. `lifetime_rule` and `notrade_record` are carried and have no effect.
- The two target variants differ in the target test and in nothing else. Neither was chosen by result.
- The cap of 4 is `M-paper` of SPEC §3: a figure of the source, fixed in this file. It is not a margin scenario that a run can select.

## Open settings

None of these is approved. The value is the one this file uses until you decide.

| Setting | Value | State | Waits for | Defined alternatives, unregistered | Not built |
|---|---|---|---|---|---|
| `equity_rule` | `compound` | PROVISIONAL DEFAULT | H-17 (a), (b) | `fre` | carry the last equity; restart from the starting capital; stop at the first unpriced session |
| `opening_gap_record` | `by_cause` | PROVISIONAL DEFAULT | H-15 | `unpriced_any` | — |
| `paper_gap_rule` | `as_exec` | PROVISIONAL DEFAULT | H-18 | — | rows present; any missing bar unpriced |
| `lifetime_rule` | `F-AX3` | PROVISIONAL DEFAULT | H-11 | `SG-reopen`, `SG-nextbar` | a lifetime in minutes |
| `notrade_record` | `zero_no_fill` | PROVISIONAL DEFAULT | H-12 | `nextbar_fill`, `unpriced` | — |

## Fixed entries

No run can change one of these, so each carries the label SETTLED. The label does not say where the value comes from. This table does. An entry that is a choice of this project is not in the source, and your review of this file is where you accept or change it.

| Entry | Value | Basis | Where |
|---|---|---|---|
| `A_0` | 25000 | The paper | ORB p.5; Table 1, p.6 |
| `risk_fraction` | 0.01 | The paper | ORB p.5; Table 1, p.6 |
| `cap` | 4 | The paper | ORB p.5; Table 1, p.6 |
| `target_R` | 10 | The paper | ORB p.5; Table 1, p.6 |
| `target_test` | through | Choice of this project | F-A6, SPEC §1.1. The paper does not say, and the two notebooks disagree. There is one file for each reading |
| `commission_per_share` | 0.0005 | The paper | ORB p.5; Table 1, p.6 |
| `slippage` | 0 | The paper | ORB Table 1, p.6 |
| `entry_bar` | 09:35 | The paper | ORB p.5; Table 1, p.6: the open of the second five-minute candle |
| `exit_scan_from` | 09:35 | Choice of this project | SPEC §1.1. The paper does not say that the entry bar is scanned |

An entry named in `fixed_follows_setting` is the consequence of that open setting and is as open as it is. The conventions `IC-01` onward are not settings and have no state: each is provisional, and your review of this file is where you accept or change it.

## Rule modules

| Module | File | SHA-256 |
|---|---|---|
| R-0.0 | `rules/R-0.0_conventions.md` | `e5070d0fb44519f8386078d60607b49369fc1e2617f424fd7a96cc567250bf0d` |
| R-0.3 | `rules/R-0.3_account_equity.md` | `b14686862bc0402d36e3e2845fa8d1dc1be2fba5f0b1218696d3569e271b802f` |
| R-1.1 | `rules/R-1.1_A_paper.md` | `f174f8a6360de36b2b71e9f1d41377468c792290283ae371843489a291f2fddc` |
| R-1.5 | `rules/R-1.5_two_R_units.md` | `8eb3d468d5f8cda8845d77a6b751dc0879c473d69b49a4945e9b792e8b92e248` |
| R-2.5 | `rules/R-2.5_missing_fill_reference.md` | `7172f6c92071bf3ea7fa0a5e561aaa4c292de0367dad2d0706802a2f08325cd6` |
| R-2.6 | `rules/R-2.6_missing_bar_in_session.md` | `23602e66b410f20a6c68ca1b4b225ade2c813d0dc8d659cd05315477ba75e000` |
| R-2.7 | `rules/R-2.7_missing_opening_bar.md` | `f5aaebee68004f9408b160fd3b2495395ff0ad64fbebdb45b51faa27fcd75ef8` |
| V-8.1 | `rules/V-8.1_estimators.md` | `764c80a0d0de3d6c3100cd86413daaf30b7fbd6b3bb0bdefa50656c5ac7d1740` |
| V-8.5 | `rules/V-8.5_sessions_with_no_return.md` | `97105b3c19d439895f9b21056b2193c4ec62a14a044fef71257c2b8cc1a18a56` |
| IC | `rules/IC_IMPLEMENTATION_CONVENTIONS.md` | `b58dddcf61f0ab20501d58d5ae9125cac8622180735cb8571ced547bf8cae2d3` |
| R-1.2 | `rules/R-1.2_A2_paper.md` | `ad7bae06c6436aa4c7be3a18499a6a34b8bea17e0e0b614fff9b1c319841dfc6` |
