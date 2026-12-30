# A2-exec

**Prototype, provisional configuration.** Specification draft, version 0.6.1, 30 December 2026. Not frozen. Run class `execution_evaluation`; TQQQ, synthetic bars only.

The rules of this file are the configuration block, the reading below it, and the rule modules it lists. The modules are verbatim extracts of the register and the validation protocol. The hash of this file covers all three.

## Configuration

```json
{
 "spec_id": "A2-exec",
 "spec_version": "0.6.1",
 "label": "prototype, provisional configuration",
 "gate": "S1 draft; not a freeze",
 "run_class": "execution_evaluation",
 "strategy": "A",
 "family": "exec",
 "instrument": "TQQQ",
 "register": {
  "file": "06_final_reconciliation/supporting/FINAL_STRATEGY_SPEC_REGISTER.md",
  "revision": "10.1.1",
  "sha256": "2ca0041de2dd91ac70e99c962b736720d0e8d0fbdab8928d5edf7736da3867de"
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
  "stop_exit_of_record": "SX-next"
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
   "defined_alternatives": [],
   "alternatives_state": null,
   "not_built": [
    "M-broker-written"
   ],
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
   "sha256": "c6791fb96ff7550be508e88e33704ff5971a7837c89c11daf220429611f0dd27"
  },
  {
   "id": "R-0.3",
   "file": "rules/R-0.3_account_equity.md",
   "sha256": "3e498b2a02e36e521fbc385745341e3214207a601cf9fc504e1a163a252ee698"
  },
  {
   "id": "R-1.1",
   "file": "rules/R-1.1_A_paper.md",
   "sha256": "88f8adfa8fb4857517fa52d6cf0aaac06ccea129a98776260183c0b764473fc1"
  },
  {
   "id": "R-1.5",
   "file": "rules/R-1.5_two_R_units.md",
   "sha256": "1f76b39019c2e89a74695d330026a052e27ec30dbcfd22524bca2d7df7359884"
  },
  {
   "id": "R-2.1",
   "file": "rules/R-2.1_A_event_sequence.md",
   "sha256": "c689a73e20bd262487789a7c4c12016a659591ee1d30e1179ae25e6d9fcd7cec"
  },
  {
   "id": "R-2.2",
   "file": "rules/R-2.2_A_entry_levels.md",
   "sha256": "a38de0a6792006c564387eb8bb0a961f00a2d3ee620c8a59a8eda5f50871afbc"
  },
  {
   "id": "R-2.3",
   "file": "rules/R-2.3_A_sizing_and_orders.md",
   "sha256": "cf6f1575f36be89711fb44e3c1870a63c9bbdab8a4e6617d7107bbd7c163df39"
  },
  {
   "id": "R-2.4",
   "file": "rules/R-2.4_A2_exec.md",
   "sha256": "b008a1bea8a55c705274bcca5bbfb6c1391e785d56d769b29c56cb3365f5a9b7"
  },
  {
   "id": "R-2.5",
   "file": "rules/R-2.5_missing_fill_reference.md",
   "sha256": "7ee5f3fef8d9cb7621e6cd7da855afe9cbbf719ea184f8a1fe994ea0b806d824"
  },
  {
   "id": "R-2.6",
   "file": "rules/R-2.6_missing_bar_in_session.md",
   "sha256": "de94545f64d518268a7fa7885c00bedd6e9e1c7c5e0b0fc5848a657084e18cc9"
  },
  {
   "id": "R-2.7",
   "file": "rules/R-2.7_missing_opening_bar.md",
   "sha256": "1cde47660eb5952f429d1f3aa99c82018394546028e70fd3c329d47d8a253ff6"
  },
  {
   "id": "R-3",
   "file": "rules/R-3_margin_scenarios.md",
   "sha256": "83398fd38b38e210254727f0fcdd9c46bee12f69a1cf4d76207fbaefbca6b31e"
  },
  {
   "id": "R-5.1",
   "file": "rules/R-5.1_cost_parameters.md",
   "sha256": "8a13afb0967bcb55bc9eaef103c816023eb670d283a0f72b05b25ba96a4d0aa0"
  },
  {
   "id": "R-5.2",
   "file": "rules/R-5.2_cost_CM-bar.md",
   "sha256": "ff7c7329262d48a3f1806c1a59031a98e79445eb4d43f34b46e1b237d1f5d2c0"
  },
  {
   "id": "R-5.4",
   "file": "rules/R-5.4_cost_scenarios.md",
   "sha256": "d930d2574bb29497f6a3ba8a0982ee9770f54bedbcd24c281cea3c8c0c3f6867"
  },
  {
   "id": "V-8.1",
   "file": "rules/V-8.1_estimators.md",
   "sha256": "0359b8548c026e55c0f4f1d8cb246730f3b41c583cb035c98606cadaac07c5c1"
  },
  {
   "id": "V-8.5",
   "file": "rules/V-8.5_sessions_with_no_return.md",
   "sha256": "d9f2017d6eac38f4843af7733792fd132dfa0d1c483c786893a976618c95e8d3"
  },
  {
   "id": "IC",
   "file": "rules/IC_IMPLEMENTATION_CONVENTIONS.md",
   "sha256": "25453e107a3366d1a4fe249f941b460f0cf7ae4c6e261034f524c7549a41a716"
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

Every entry of `fixed` is SETTLED: a source fact, or a rule an earlier review accepted. An entry named in `fixed_follows_setting` is the consequence of that open setting and is as open as it is. The conventions `IC-01` onward are not settings and have no state: each is provisional, and your review of this file is where you accept or change it.

Set in the run and not in this file, and open as well: the margin scenario (H-05) and the cost scenario (H-08). `M-1x` and `M-maint-ref` run side by side and no broker is named.

## Rule modules

| Module | File | SHA-256 |
|---|---|---|
| R-0.0 | `rules/R-0.0_conventions.md` | `c6791fb96ff7550be508e88e33704ff5971a7837c89c11daf220429611f0dd27` |
| R-0.3 | `rules/R-0.3_account_equity.md` | `3e498b2a02e36e521fbc385745341e3214207a601cf9fc504e1a163a252ee698` |
| R-1.1 | `rules/R-1.1_A_paper.md` | `88f8adfa8fb4857517fa52d6cf0aaac06ccea129a98776260183c0b764473fc1` |
| R-1.5 | `rules/R-1.5_two_R_units.md` | `1f76b39019c2e89a74695d330026a052e27ec30dbcfd22524bca2d7df7359884` |
| R-2.1 | `rules/R-2.1_A_event_sequence.md` | `c689a73e20bd262487789a7c4c12016a659591ee1d30e1179ae25e6d9fcd7cec` |
| R-2.2 | `rules/R-2.2_A_entry_levels.md` | `a38de0a6792006c564387eb8bb0a961f00a2d3ee620c8a59a8eda5f50871afbc` |
| R-2.3 | `rules/R-2.3_A_sizing_and_orders.md` | `cf6f1575f36be89711fb44e3c1870a63c9bbdab8a4e6617d7107bbd7c163df39` |
| R-2.4 | `rules/R-2.4_A2_exec.md` | `b008a1bea8a55c705274bcca5bbfb6c1391e785d56d769b29c56cb3365f5a9b7` |
| R-2.5 | `rules/R-2.5_missing_fill_reference.md` | `7ee5f3fef8d9cb7621e6cd7da855afe9cbbf719ea184f8a1fe994ea0b806d824` |
| R-2.6 | `rules/R-2.6_missing_bar_in_session.md` | `de94545f64d518268a7fa7885c00bedd6e9e1c7c5e0b0fc5848a657084e18cc9` |
| R-2.7 | `rules/R-2.7_missing_opening_bar.md` | `1cde47660eb5952f429d1f3aa99c82018394546028e70fd3c329d47d8a253ff6` |
| R-3 | `rules/R-3_margin_scenarios.md` | `83398fd38b38e210254727f0fcdd9c46bee12f69a1cf4d76207fbaefbca6b31e` |
| R-5.1 | `rules/R-5.1_cost_parameters.md` | `8a13afb0967bcb55bc9eaef103c816023eb670d283a0f72b05b25ba96a4d0aa0` |
| R-5.2 | `rules/R-5.2_cost_CM-bar.md` | `ff7c7329262d48a3f1806c1a59031a98e79445eb4d43f34b46e1b237d1f5d2c0` |
| R-5.4 | `rules/R-5.4_cost_scenarios.md` | `d930d2574bb29497f6a3ba8a0982ee9770f54bedbcd24c281cea3c8c0c3f6867` |
| V-8.1 | `rules/V-8.1_estimators.md` | `0359b8548c026e55c0f4f1d8cb246730f3b41c583cb035c98606cadaac07c5c1` |
| V-8.5 | `rules/V-8.5_sessions_with_no_return.md` | `d9f2017d6eac38f4843af7733792fd132dfa0d1c483c786893a976618c95e8d3` |
| IC | `rules/IC_IMPLEMENTATION_CONVENTIONS.md` | `25453e107a3366d1a4fe249f941b460f0cf7ae4c6e261034f524c7549a41a716` |
