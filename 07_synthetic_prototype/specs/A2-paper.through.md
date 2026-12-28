# A2-paper.through

**Prototype, provisional configuration.** Specification draft, version 0.5, 28 December 2026. Not frozen. Run class `baseline_replication`; TQQQ, synthetic bars only.

The rules of this file are the configuration block, the reading below it, and the rule modules it lists. The modules are verbatim extracts of the register and the validation protocol. The hash of this file covers all three.

## Configuration

```json
{
 "spec_id": "A2-paper.through",
 "spec_version": "0.5",
 "label": "prototype, provisional configuration",
 "gate": "S1 draft; not a freeze",
 "run_class": "baseline_replication",
 "strategy": "A",
 "family": "paper",
 "instrument": "TQQQ",
 "register": {
  "file": "06_final_reconciliation/supporting/FINAL_STRATEGY_SPEC_REGISTER.md",
  "revision": 10,
  "sha256": "80600653078fcacfdfd05f55197a170284a626465cb4d22944ba977443e95b75"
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
   "sha256": "40c9bf4e16d6c289a765376638ed0c1715ff4a569f736f0f165071349e1ca652"
  },
  {
   "id": "R-0.3",
   "file": "rules/R-0.3_account_equity.md",
   "sha256": "5bcda1d21c13302f9a5089b847011590194526d1a37e7dfcc58b1fe49affab85"
  },
  {
   "id": "R-1.1",
   "file": "rules/R-1.1_A_paper.md",
   "sha256": "7efb4db45d5bde043b50c35b2915b3cca70432e6c8a8a9b849582ede5fd95d91"
  },
  {
   "id": "R-1.5",
   "file": "rules/R-1.5_two_R_units.md",
   "sha256": "548ed340aeff3b5e753d893a8f400cdffdcd656aa694f26141996dc1f50b89fd"
  },
  {
   "id": "R-2.5",
   "file": "rules/R-2.5_missing_fill_reference.md",
   "sha256": "53f4d991b2ec47e9685b0bcfac49ae6cc2546618fc9f04d18cf82abd630f32aa"
  },
  {
   "id": "R-2.6",
   "file": "rules/R-2.6_missing_bar_in_session.md",
   "sha256": "04617e66a64a49e97b0e495884423ab828355315a7b8f005fb9aa076dbde857a"
  },
  {
   "id": "R-2.7",
   "file": "rules/R-2.7_missing_opening_bar.md",
   "sha256": "d369e9ba60268db5baf8560e769576351ea714a1632aa59c40d5e50da837be8b"
  },
  {
   "id": "V-8.1",
   "file": "rules/V-8.1_estimators.md",
   "sha256": "294fcd2eb0d03d01598219da6af41b4942e85b132996c51d5bc76685e84610fd"
  },
  {
   "id": "V-8.5",
   "file": "rules/V-8.5_sessions_with_no_return.md",
   "sha256": "391c410d9d1fa1f3e7799db06772e2f9ef1fdf565991c9fb28f5298a9adde340"
  },
  {
   "id": "IC",
   "file": "rules/IC_IMPLEMENTATION_CONVENTIONS.md",
   "sha256": "23bdc4c0a27481aa0c0c02983a21755161af92322a17df062bd56fc4d01b6302"
  },
  {
   "id": "R-1.2",
   "file": "rules/R-1.2_A2_paper.md",
   "sha256": "75f6a0965ca653a80c0da9f4a53b08203a94990a6719ac345b989a09b1b7b35c"
  }
 ]
}
```

## Reading

- SPEC §1.1 is the rule set. The target is filled only when a bar trades **through** it: long `H[b] > T`, short `L[b] < T`.
- All prices, the direction included, are TQQQ's own one-minute bars.
- Bars 09:30 to 09:35 are opening inputs (SPEC §2.7). A bar missing after the entry follows SPEC §2.6, read as `paper_gap_rule = as_exec`; a price taken from a bar that exists is this file's own.
- The entry bar 09:35 is an opening input and never a missing fill reference, so no opening order of this file reaches SPEC §2.5. `lifetime_rule` and `notrade_record` are carried and have no effect.
- The two target variants differ in the target test and in nothing else. Neither was chosen by result.

## Open settings

None of these is approved. The value is the one this file uses until you decide.

| Setting | Value | State | Waits for | Defined alternatives, unregistered | Not built |
|---|---|---|---|---|---|
| `equity_rule` | `compound` | PROVISIONAL DEFAULT | H-17 (a), (b) | `fre` | carry the last equity; restart from the starting capital; stop at the first unpriced session |
| `opening_gap_record` | `by_cause` | PROVISIONAL DEFAULT | H-15 | `unpriced_any` | — |
| `paper_gap_rule` | `as_exec` | PROVISIONAL DEFAULT | H-18 | — | rows present; any missing bar unpriced |
| `lifetime_rule` | `F-AX3` | PROVISIONAL DEFAULT | H-11 | `SG-reopen`, `SG-nextbar` | a lifetime in minutes |
| `notrade_record` | `zero_no_fill` | PROVISIONAL DEFAULT | H-12 | `nextbar_fill`, `unpriced` | — |

## Rule modules

| Module | File | SHA-256 |
|---|---|---|
| R-0.0 | `rules/R-0.0_conventions.md` | `40c9bf4e16d6c289a765376638ed0c1715ff4a569f736f0f165071349e1ca652` |
| R-0.3 | `rules/R-0.3_account_equity.md` | `5bcda1d21c13302f9a5089b847011590194526d1a37e7dfcc58b1fe49affab85` |
| R-1.1 | `rules/R-1.1_A_paper.md` | `7efb4db45d5bde043b50c35b2915b3cca70432e6c8a8a9b849582ede5fd95d91` |
| R-1.5 | `rules/R-1.5_two_R_units.md` | `548ed340aeff3b5e753d893a8f400cdffdcd656aa694f26141996dc1f50b89fd` |
| R-2.5 | `rules/R-2.5_missing_fill_reference.md` | `53f4d991b2ec47e9685b0bcfac49ae6cc2546618fc9f04d18cf82abd630f32aa` |
| R-2.6 | `rules/R-2.6_missing_bar_in_session.md` | `04617e66a64a49e97b0e495884423ab828355315a7b8f005fb9aa076dbde857a` |
| R-2.7 | `rules/R-2.7_missing_opening_bar.md` | `d369e9ba60268db5baf8560e769576351ea714a1632aa59c40d5e50da837be8b` |
| V-8.1 | `rules/V-8.1_estimators.md` | `294fcd2eb0d03d01598219da6af41b4942e85b132996c51d5bc76685e84610fd` |
| V-8.5 | `rules/V-8.5_sessions_with_no_return.md` | `391c410d9d1fa1f3e7799db06772e2f9ef1fdf565991c9fb28f5298a9adde340` |
| IC | `rules/IC_IMPLEMENTATION_CONVENTIONS.md` | `23bdc4c0a27481aa0c0c02983a21755161af92322a17df062bd56fc4d01b6302` |
| R-1.2 | `rules/R-1.2_A2_paper.md` | `75f6a0965ca653a80c0da9f4a53b08203a94990a6719ac345b989a09b1b7b35c` |
