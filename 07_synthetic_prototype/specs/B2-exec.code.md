# B2-exec.code

**Prototype, provisional configuration.** Specification draft, version 0.6.1, 30 December 2026. Not frozen. Run class `execution_evaluation`; SPY, synthetic bars only.

The rules of this file are the configuration block, the reading below it, and the rule modules it lists. The modules are verbatim extracts of the register and the validation protocol. The hash of this file covers all three.

## Configuration

```json
{
 "spec_id": "B2-exec.code",
 "spec_version": "0.6.1",
 "label": "prototype, provisional configuration",
 "gate": "S1 draft; not a freeze",
 "run_class": "execution_evaluation",
 "strategy": "B",
 "family": "exec",
 "instrument": "SPY",
 "register": {
  "file": "06_final_reconciliation/supporting/FINAL_STRATEGY_SPEC_REGISTER.md",
  "revision": "10.1.1",
  "sha256": "2ca0041de2dd91ac70e99c962b736720d0e8d0fbdab8928d5edf7736da3867de"
 },
 "fixed": {
  "A_0": "100000",
  "window": 14,
  "position_rule": "B1-code",
  "previous_close": "less the cash dividend on the ex-dividend date",
  "entry_levels": [
   "E0",
   "E1"
  ],
  "level_of_record": "E1",
  "sizing": "floor(A*min(cap_d, 0.02/sd)/Oday), by side",
  "vol_target": "0.02",
  "vol_returns": 14,
  "vol_divisor": 13
 },
 "fixed_state": "SETTLED",
 "fixed_follows_setting": {
  "vol_returns": "vol_window_rule",
  "vol_divisor": "vol_window_rule",
  "position_rule": "signal_reading",
  "previous_close": "signal_reading"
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
  "pc_rule": {
   "value": "carry_verified",
   "state": "PROVISIONAL DEFAULT",
   "decision": "H-16",
   "defined_alternatives": [
    "strict"
   ],
   "alternatives_state": "DEFINED ALTERNATIVE — UNREGISTERED",
   "not_built": [
    "the official daily close"
   ],
   "defined_in": "SPEC §4.8"
  },
  "window_rule": {
   "value": "W-substitute",
   "state": "PROVISIONAL DEFAULT",
   "decision": "H-07 (a)",
   "defined_alternatives": [
    "W-strict"
   ],
   "alternatives_state": "DEFINED ALTERNATIVE — UNREGISTERED",
   "not_built": [
    "passing over data gaps",
    "a carried price in the window"
   ],
   "defined_in": "SPEC §4.5"
  },
  "strict_undefined_action": {
   "value": "exit",
   "state": "PROVISIONAL DEFAULT",
   "decision": "H-07 (c)",
   "defined_alternatives": [
    "hold"
   ],
   "alternatives_state": "DEFINED ALTERNATIVE — UNREGISTERED",
   "not_built": [
    "close only when beyond VWAP"
   ],
   "defined_in": "SPEC §4.5"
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
  },
  "signal_reading": {
   "value": "code",
   "state": "PROVISIONAL DEFAULT",
   "decision": "H-06",
   "defined_alternatives": [],
   "alternatives_state": null,
   "not_built": [],
   "defined_in": "SPEC §4.6",
   "note": "Both readings are built as separate files."
  },
  "vol_window_rule": {
   "value": "V-consecutive",
   "state": "PROVISIONAL DEFAULT",
   "decision": "H-07 (b)",
   "defined_alternatives": [],
   "alternatives_state": null,
   "not_built": [
    "V-span",
    "V-scaled"
   ],
   "defined_in": "SPEC §4.9"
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
     "4.00",
     "3.33"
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
   "id": "R-4.1",
   "file": "rules/R-4.1_B_definitions.md",
   "sha256": "28923c585db162292ee329742f56fc7786c98e02c7642811a5077489e4389dc5"
  },
  {
   "id": "R-4.2",
   "file": "rules/R-4.2_B_position_rules.md",
   "sha256": "2fd61bc0fe3b23942a5441fa596c4ffc8f0be638e0c806be93273fd7325e1dfd"
  },
  {
   "id": "R-4.3",
   "file": "rules/R-4.3_B_sizing.md",
   "sha256": "e66dc4f2502c1a28b8f535bb3cc5fe6fc2671c50ddb140ea09eb571311d0d919"
  },
  {
   "id": "R-4.4",
   "file": "rules/R-4.4_B_paper_against_code.md",
   "sha256": "c05eb6066c9f7f608281b2125b888ff773bcb251e6c00eba4a022a28a2b8a215"
  },
  {
   "id": "R-2.1",
   "file": "rules/R-2.1_A_event_sequence.md",
   "sha256": "c689a73e20bd262487789a7c4c12016a659591ee1d30e1179ae25e6d9fcd7cec"
  },
  {
   "id": "R-2.3",
   "file": "rules/R-2.3_A_sizing_and_orders.md",
   "sha256": "cf6f1575f36be89711fb44e3c1870a63c9bbdab8a4e6617d7107bbd7c163df39"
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
   "id": "R-4.5",
   "file": "rules/R-4.5_B_band_window.md",
   "sha256": "333ca5467a7800efddcdb679cae5b1489df2afff938d65e7f419c4021a905c86"
  },
  {
   "id": "R-4.6",
   "file": "rules/R-4.6_B_executable.md",
   "sha256": "e9845e1268b959da03e8df8e29cdf1539813261f0d6435524e61dedcf750b942"
  },
  {
   "id": "R-4.8",
   "file": "rules/R-4.8_B_previous_close.md",
   "sha256": "9211686a95b099d66bac9803408b8861ab81bb099f090cf420a120aef95d8ec1"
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
  },
  {
   "id": "R-4.9",
   "file": "rules/R-4.9_B_volatility_window.md",
   "sha256": "0bde304655d4fbcfd750f345a3d7f6f60af3faa9365621978a0a5c74354367f1"
  }
 ]
}
```

## Reading

- SPEC §4.6 is the rule set, in the `.code` reading: the `B1-code` position rule and the dividend-adjusted previous close.
- `E1` is the bar-only result of record and a next-bar-open proxy, not a fill. `E0` is idealised. `E2` is not defined.
- The final exit is a scheduled market exit at the close of the last regular bar, at cost `s_out`.
- The share count is formed once a day for each side, from `cap_d` of that side.
- SPEC §2.6 is built as written (F-BX1, pending H-14).

## Open settings

None of these is approved. The value is the one this file uses until you decide.

| Setting | Value | State | Waits for | Defined alternatives, unregistered | Not built |
|---|---|---|---|---|---|
| `equity_rule` | `compound` | PROVISIONAL DEFAULT | H-17 (a), (b) | `fre` | carry the last equity; restart from the starting capital; stop at the first unpriced session |
| `opening_gap_record` | `by_cause` | PROVISIONAL DEFAULT | H-15 | `unpriced_any` | — |
| `pc_rule` | `carry_verified` | PROVISIONAL DEFAULT | H-16 | `strict` | the official daily close |
| `window_rule` | `W-substitute` | PROVISIONAL DEFAULT | H-07 (a) | `W-strict` | passing over data gaps; a carried price in the window |
| `strict_undefined_action` | `exit` | PROVISIONAL DEFAULT | H-07 (c) | `hold` | close only when beyond VWAP |
| `lifetime_rule` | `F-AX3` | PROVISIONAL DEFAULT | H-11 | `SG-reopen`, `SG-nextbar` | a lifetime in minutes |
| `notrade_record` | `zero_no_fill` | PROVISIONAL DEFAULT | H-12 | `nextbar_fill`, `unpriced` | — |
| `signal_reading` | `code` | PROVISIONAL DEFAULT | H-06 | — | — |
| `vol_window_rule` | `V-consecutive` | PROVISIONAL DEFAULT | H-07 (b) | — | V-span; V-scaled |

Every entry of `fixed` is SETTLED: a source fact, or a rule an earlier review accepted. An entry named in `fixed_follows_setting` is the consequence of that open setting and is as open as it is. The conventions `IC-01` onward are not settings and have no state: each is provisional, and your review of this file is where you accept or change it.

Set in the run and not in this file, and open as well: the margin scenario (H-05) and the cost scenario (H-08). `M-1x` and `M-maint-ref` run side by side and no broker is named.

## Rule modules

| Module | File | SHA-256 |
|---|---|---|
| R-0.0 | `rules/R-0.0_conventions.md` | `c6791fb96ff7550be508e88e33704ff5971a7837c89c11daf220429611f0dd27` |
| R-0.3 | `rules/R-0.3_account_equity.md` | `3e498b2a02e36e521fbc385745341e3214207a601cf9fc504e1a163a252ee698` |
| R-4.1 | `rules/R-4.1_B_definitions.md` | `28923c585db162292ee329742f56fc7786c98e02c7642811a5077489e4389dc5` |
| R-4.2 | `rules/R-4.2_B_position_rules.md` | `2fd61bc0fe3b23942a5441fa596c4ffc8f0be638e0c806be93273fd7325e1dfd` |
| R-4.3 | `rules/R-4.3_B_sizing.md` | `e66dc4f2502c1a28b8f535bb3cc5fe6fc2671c50ddb140ea09eb571311d0d919` |
| R-4.4 | `rules/R-4.4_B_paper_against_code.md` | `c05eb6066c9f7f608281b2125b888ff773bcb251e6c00eba4a022a28a2b8a215` |
| R-2.1 | `rules/R-2.1_A_event_sequence.md` | `c689a73e20bd262487789a7c4c12016a659591ee1d30e1179ae25e6d9fcd7cec` |
| R-2.3 | `rules/R-2.3_A_sizing_and_orders.md` | `cf6f1575f36be89711fb44e3c1870a63c9bbdab8a4e6617d7107bbd7c163df39` |
| R-2.5 | `rules/R-2.5_missing_fill_reference.md` | `7ee5f3fef8d9cb7621e6cd7da855afe9cbbf719ea184f8a1fe994ea0b806d824` |
| R-2.6 | `rules/R-2.6_missing_bar_in_session.md` | `de94545f64d518268a7fa7885c00bedd6e9e1c7c5e0b0fc5848a657084e18cc9` |
| R-2.7 | `rules/R-2.7_missing_opening_bar.md` | `1cde47660eb5952f429d1f3aa99c82018394546028e70fd3c329d47d8a253ff6` |
| R-3 | `rules/R-3_margin_scenarios.md` | `83398fd38b38e210254727f0fcdd9c46bee12f69a1cf4d76207fbaefbca6b31e` |
| R-4.5 | `rules/R-4.5_B_band_window.md` | `333ca5467a7800efddcdb679cae5b1489df2afff938d65e7f419c4021a905c86` |
| R-4.6 | `rules/R-4.6_B_executable.md` | `e9845e1268b959da03e8df8e29cdf1539813261f0d6435524e61dedcf750b942` |
| R-4.8 | `rules/R-4.8_B_previous_close.md` | `9211686a95b099d66bac9803408b8861ab81bb099f090cf420a120aef95d8ec1` |
| R-5.1 | `rules/R-5.1_cost_parameters.md` | `8a13afb0967bcb55bc9eaef103c816023eb670d283a0f72b05b25ba96a4d0aa0` |
| R-5.2 | `rules/R-5.2_cost_CM-bar.md` | `ff7c7329262d48a3f1806c1a59031a98e79445eb4d43f34b46e1b237d1f5d2c0` |
| R-5.4 | `rules/R-5.4_cost_scenarios.md` | `d930d2574bb29497f6a3ba8a0982ee9770f54bedbcd24c281cea3c8c0c3f6867` |
| V-8.1 | `rules/V-8.1_estimators.md` | `0359b8548c026e55c0f4f1d8cb246730f3b41c583cb035c98606cadaac07c5c1` |
| V-8.5 | `rules/V-8.5_sessions_with_no_return.md` | `d9f2017d6eac38f4843af7733792fd132dfa0d1c483c786893a976618c95e8d3` |
| IC | `rules/IC_IMPLEMENTATION_CONVENTIONS.md` | `25453e107a3366d1a4fe249f941b460f0cf7ae4c6e261034f524c7549a41a716` |
| R-4.9 | `rules/R-4.9_B_volatility_window.md` | `0bde304655d4fbcfd750f345a3d7f6f60af3faa9365621978a0a5c74354367f1` |
