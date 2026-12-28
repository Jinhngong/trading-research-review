# A2-exec

**Prototype, provisional configuration.** Specification draft, version 0.5, 28 December 2026. Not frozen. Run class `execution_evaluation`; TQQQ, synthetic bars only.

The rules of this file are the configuration block, the reading below it, and the rule modules it lists. The modules are verbatim extracts of the register and the validation protocol. The hash of this file covers all three.

## Configuration

```json
{
 "spec_id": "A2-exec",
 "spec_version": "0.5",
 "label": "prototype, provisional configuration",
 "gate": "S1 draft; not a freeze",
 "run_class": "execution_evaluation",
 "strategy": "A",
 "family": "exec",
 "instrument": "TQQQ",
 "register": {
  "file": "06_final_reconciliation/supporting/FINAL_STRATEGY_SPEC_REGISTER.md",
  "revision": 10,
  "sha256": "80600653078fcacfdfd05f55197a170284a626465cb4d22944ba977443e95b75"
 },
 "fixed": {
  "A_0": "25000",
  "risk_fraction": "0.01",
  "target_R": "10",
  "target_test": "through by one tick",
  "tick": "0.01",
  "entry_levels": [
   "E0",
   "E1",
   "E2"
  ],
  "level_of_record": "E1",
  "stop_exit_of_record": "SX-next",
  "cap_table": {
   "M-1x": [
    "1.00",
    "1.00"
   ],
   "M-maint-ref": [
    "1.33",
    "1.11"
   ]
  }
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
 "manifest_fields": {
  "margin_scenarios": {
   "values": [
    "M-1x",
    "M-maint-ref"
   ],
   "state": "PROVISIONAL DEFAULT",
   "decision": "H-05",
   "fixture_only": "cap_d set directly",
   "not_built": [
    "M-broker-written"
   ]
  },
  "cost_model": {
   "value": "CM-bar",
   "state": "PROVISIONAL DEFAULT",
   "decision": "H-08",
   "scenarios": [
    "Gross",
    "Paper cost",
    "S1",
    "S2"
   ],
   "defined_alternatives": [
    "Grid, at the levels of VAL §5"
   ],
   "alternatives_state": "DEFINED ALTERNATIVE — UNREGISTERED",
   "not_built": [
    "CM-quote",
    "EQ"
   ],
   "note": "Scenario labels only. No hurdle, cost range or horizon is set."
  }
 },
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
   "id": "R-2.1",
   "file": "rules/R-2.1_A_event_sequence.md",
   "sha256": "16273d0281eada8d3dcb6b287284e6e78ddaece8f9d790020279b15c2bd8746d"
  },
  {
   "id": "R-2.2",
   "file": "rules/R-2.2_A_entry_levels.md",
   "sha256": "1f7a61be35763e251ff174774084caf01e33ecf1a867cd32697a56f4570dcf46"
  },
  {
   "id": "R-2.3",
   "file": "rules/R-2.3_A_sizing_and_orders.md",
   "sha256": "43eca6cb2f780a2e82aa330ee690d864f4fc156d505737390b9f1c7b4b1fe02b"
  },
  {
   "id": "R-2.4",
   "file": "rules/R-2.4_A2_exec.md",
   "sha256": "849a5904acf57bb9e82f64a3cbf33183f0dae11e82de3a97eb4da4d9fda08b17"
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
   "id": "R-3",
   "file": "rules/R-3_margin_scenarios.md",
   "sha256": "7bcb7d8d9a99e522db2f12202143a9be0f9e82e938619785d883a05e26ad73ec"
  },
  {
   "id": "R-5.1",
   "file": "rules/R-5.1_cost_parameters.md",
   "sha256": "94e32506483287d3017da865596173c546724fb2a3f85f3bd27813dc80478a99"
  },
  {
   "id": "R-5.2",
   "file": "rules/R-5.2_cost_CM-bar.md",
   "sha256": "6c930bcdbabb28cdd755442d83c040a84396568a6d611f11478b789b7ef8ce2b"
  },
  {
   "id": "R-5.4",
   "file": "rules/R-5.4_cost_scenarios.md",
   "sha256": "c31bb19c6c0cc40a14fcba9aac05fff89ef31b2bfe61cd3d8c80ccf1c4ee8fa5"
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
  }
 ]
}
```

## Reading

- SPEC §2 is the rule set. From §1.1 it takes the opening range, the direction and the stop; the entry, the size, the target and the costs are those of §2 and §5.
- All prices are TQQQ's own one-minute bars, as traded.
- `E1` is the bar-only result of record and a next-bar-open proxy, not a fill. `E0` is idealised. `E2` is a `sensitivity`.
- SPEC §2.6 is built as written (F-AX4, pending H-14).
- The short-sale restriction is built at its default, no short entry. The entry-taken sensitivity of SPEC §2.3 and the scheduled exit at the last bar's open are not in the configuration register and are not built.
- `f` is 0 and flagged as unset: no broker is named.

## Open settings

None of these is approved. The value is the one this file uses until you decide.

| Setting | Value | State | Waits for | Defined alternatives, unregistered | Not built |
|---|---|---|---|---|---|
| `equity_rule` | `compound` | PROVISIONAL DEFAULT | H-17 (a), (b) | `fre` | carry the last equity; restart from the starting capital; stop at the first unpriced session |
| `opening_gap_record` | `by_cause` | PROVISIONAL DEFAULT | H-15 | `unpriced_any` | — |
| `lifetime_rule` | `F-AX3` | PROVISIONAL DEFAULT | H-11 | `SG-reopen`, `SG-nextbar` | a lifetime in minutes |
| `notrade_record` | `zero_no_fill` | PROVISIONAL DEFAULT | H-12 | `nextbar_fill`, `unpriced` | — |

Set in the run and not in this file, and open as well: the margin scenario (H-05) and the cost scenario (H-08). `M-1x` and `M-maint-ref` run side by side and no broker is named.

## Rule modules

| Module | File | SHA-256 |
|---|---|---|
| R-0.0 | `rules/R-0.0_conventions.md` | `40c9bf4e16d6c289a765376638ed0c1715ff4a569f736f0f165071349e1ca652` |
| R-0.3 | `rules/R-0.3_account_equity.md` | `5bcda1d21c13302f9a5089b847011590194526d1a37e7dfcc58b1fe49affab85` |
| R-1.1 | `rules/R-1.1_A_paper.md` | `7efb4db45d5bde043b50c35b2915b3cca70432e6c8a8a9b849582ede5fd95d91` |
| R-1.5 | `rules/R-1.5_two_R_units.md` | `548ed340aeff3b5e753d893a8f400cdffdcd656aa694f26141996dc1f50b89fd` |
| R-2.1 | `rules/R-2.1_A_event_sequence.md` | `16273d0281eada8d3dcb6b287284e6e78ddaece8f9d790020279b15c2bd8746d` |
| R-2.2 | `rules/R-2.2_A_entry_levels.md` | `1f7a61be35763e251ff174774084caf01e33ecf1a867cd32697a56f4570dcf46` |
| R-2.3 | `rules/R-2.3_A_sizing_and_orders.md` | `43eca6cb2f780a2e82aa330ee690d864f4fc156d505737390b9f1c7b4b1fe02b` |
| R-2.4 | `rules/R-2.4_A2_exec.md` | `849a5904acf57bb9e82f64a3cbf33183f0dae11e82de3a97eb4da4d9fda08b17` |
| R-2.5 | `rules/R-2.5_missing_fill_reference.md` | `53f4d991b2ec47e9685b0bcfac49ae6cc2546618fc9f04d18cf82abd630f32aa` |
| R-2.6 | `rules/R-2.6_missing_bar_in_session.md` | `04617e66a64a49e97b0e495884423ab828355315a7b8f005fb9aa076dbde857a` |
| R-2.7 | `rules/R-2.7_missing_opening_bar.md` | `d369e9ba60268db5baf8560e769576351ea714a1632aa59c40d5e50da837be8b` |
| R-3 | `rules/R-3_margin_scenarios.md` | `7bcb7d8d9a99e522db2f12202143a9be0f9e82e938619785d883a05e26ad73ec` |
| R-5.1 | `rules/R-5.1_cost_parameters.md` | `94e32506483287d3017da865596173c546724fb2a3f85f3bd27813dc80478a99` |
| R-5.2 | `rules/R-5.2_cost_CM-bar.md` | `6c930bcdbabb28cdd755442d83c040a84396568a6d611f11478b789b7ef8ce2b` |
| R-5.4 | `rules/R-5.4_cost_scenarios.md` | `c31bb19c6c0cc40a14fcba9aac05fff89ef31b2bfe61cd3d8c80ccf1c4ee8fa5` |
| V-8.1 | `rules/V-8.1_estimators.md` | `294fcd2eb0d03d01598219da6af41b4942e85b132996c51d5bc76685e84610fd` |
| V-8.5 | `rules/V-8.5_sessions_with_no_return.md` | `391c410d9d1fa1f3e7799db06772e2f9ef1fdf565991c9fb28f5298a9adde340` |
| IC | `rules/IC_IMPLEMENTATION_CONVENTIONS.md` | `23bdc4c0a27481aa0c0c02983a21755161af92322a17df062bd56fc4d01b6302` |
