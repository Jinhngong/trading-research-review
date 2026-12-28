# B2-exec.code

**Prototype, provisional configuration.** Specification draft, version 0.6, 29 December 2026. Not frozen. Run class `execution_evaluation`; SPY, synthetic bars only.

The rules of this file are the configuration block, the reading below it, and the rule modules it lists. The modules are verbatim extracts of the register and the validation protocol. The hash of this file covers all three.

## Configuration

```json
{
 "spec_id": "B2-exec.code",
 "spec_version": "0.6",
 "label": "prototype, provisional configuration",
 "gate": "S1 draft; not a freeze",
 "run_class": "execution_evaluation",
 "strategy": "B",
 "family": "exec",
 "instrument": "SPY",
 "register": {
  "file": "06_final_reconciliation/supporting/FINAL_STRATEGY_SPEC_REGISTER.md",
  "revision": "10.1",
  "sha256": "e06c7ec704ecd687326a6df545cc989dd2f01e54f799fd8cfccfd11f3d6a1fd5"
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
   "sha256": "1d0a297642e922077401c8510215ff0314799a0264fcb62df1d01fe0916f528c"
  },
  {
   "id": "R-0.3",
   "file": "rules/R-0.3_account_equity.md",
   "sha256": "49fa83062fcaa66a00263099d18d48975523f35a5690680bebf409c9122a9580"
  },
  {
   "id": "R-4.1",
   "file": "rules/R-4.1_B_definitions.md",
   "sha256": "caeeef200406c0fdd62d70126a3bac374ae9f0b3818c1b30d8d895413f9eb1bf"
  },
  {
   "id": "R-4.2",
   "file": "rules/R-4.2_B_position_rules.md",
   "sha256": "918865141a00a9cb175bd0bff68f04f8c5f99221f2fc45712aca533fbfd80d6b"
  },
  {
   "id": "R-4.3",
   "file": "rules/R-4.3_B_sizing.md",
   "sha256": "733425a004f4ed384f2345b5b29f2c774a08d13663165be444245fe6b9e5ef05"
  },
  {
   "id": "R-4.4",
   "file": "rules/R-4.4_B_paper_against_code.md",
   "sha256": "fe92f85f519e8a27b5c0ba10ff341a9981cb666d97cd5f56c6817a9881be0bf6"
  },
  {
   "id": "R-2.1",
   "file": "rules/R-2.1_A_event_sequence.md",
   "sha256": "5566808cf52c8b8dcf3ae3c9b5fb009aef6eef129c3ad991dbf04d5439955f6a"
  },
  {
   "id": "R-2.3",
   "file": "rules/R-2.3_A_sizing_and_orders.md",
   "sha256": "44b7e9ca4cd3bcfb8d8bbbfa4f794df769a2b7821d9d9f9fc861d9fe21488ca7"
  },
  {
   "id": "R-2.5",
   "file": "rules/R-2.5_missing_fill_reference.md",
   "sha256": "1bf1de9feed7487b37a0c420e22c39a7fc54c5366e2d3ed3b3479b90ccebe294"
  },
  {
   "id": "R-2.6",
   "file": "rules/R-2.6_missing_bar_in_session.md",
   "sha256": "6d5dcf36c7ff7d828ece7abea926a91a0bf34a70edb7fd7a224d784d4f01f73b"
  },
  {
   "id": "R-2.7",
   "file": "rules/R-2.7_missing_opening_bar.md",
   "sha256": "a9f0816c50e67c2324b25301346c99ec4865698d60a548db235a91c4874f8d25"
  },
  {
   "id": "R-3",
   "file": "rules/R-3_margin_scenarios.md",
   "sha256": "371d53f9863b0a0a3579356086f52fc55a99109de891c1577a35bad8f536fdff"
  },
  {
   "id": "R-4.5",
   "file": "rules/R-4.5_B_band_window.md",
   "sha256": "61983772051e47258404fb6c126c0c70fa209b20fdf5ada615b55366ceb19ee4"
  },
  {
   "id": "R-4.6",
   "file": "rules/R-4.6_B_executable.md",
   "sha256": "59c1c011e642135ae0cd234c17eda08db18497832e8efd90ad714dbf988029ed"
  },
  {
   "id": "R-4.8",
   "file": "rules/R-4.8_B_previous_close.md",
   "sha256": "3d96c9c5c5ae0f6012f13d404b1c5db1415a535e947ad52f4f076788d71da7f0"
  },
  {
   "id": "R-5.1",
   "file": "rules/R-5.1_cost_parameters.md",
   "sha256": "4d1ed45bdef3b5a184e57fcddc43df705aa9912968af9499ef1d5598093bd197"
  },
  {
   "id": "R-5.2",
   "file": "rules/R-5.2_cost_CM-bar.md",
   "sha256": "c160ec38d91c35ec4204be2b19ff0514ddc648c78faeb3e523639ef99fe57212"
  },
  {
   "id": "R-5.4",
   "file": "rules/R-5.4_cost_scenarios.md",
   "sha256": "ed703404725e607e32897c972a9ce55bd0445256176dc325bf2b5e7e19aae186"
  },
  {
   "id": "V-8.1",
   "file": "rules/V-8.1_estimators.md",
   "sha256": "1c8f90869190acac767e70ba461e22d704bb561b0455e4e407ae6bcddee25fbd"
  },
  {
   "id": "V-8.5",
   "file": "rules/V-8.5_sessions_with_no_return.md",
   "sha256": "0dbaa68e4f4ca142b72fe0a004e5ca2cfac129212428dc8be802f3364065d582"
  },
  {
   "id": "IC",
   "file": "rules/IC_IMPLEMENTATION_CONVENTIONS.md",
   "sha256": "9a8414b416c4544cce0070b4439d82f28c5d31e7e55d164112e11a17681b4249"
  },
  {
   "id": "R-4.9",
   "file": "rules/R-4.9_B_volatility_window.md",
   "sha256": "751826d8a720287289a625c73eccb3db9d97a6e61f3f7cfa4cad4734db55337c"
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
| R-0.0 | `rules/R-0.0_conventions.md` | `1d0a297642e922077401c8510215ff0314799a0264fcb62df1d01fe0916f528c` |
| R-0.3 | `rules/R-0.3_account_equity.md` | `49fa83062fcaa66a00263099d18d48975523f35a5690680bebf409c9122a9580` |
| R-4.1 | `rules/R-4.1_B_definitions.md` | `caeeef200406c0fdd62d70126a3bac374ae9f0b3818c1b30d8d895413f9eb1bf` |
| R-4.2 | `rules/R-4.2_B_position_rules.md` | `918865141a00a9cb175bd0bff68f04f8c5f99221f2fc45712aca533fbfd80d6b` |
| R-4.3 | `rules/R-4.3_B_sizing.md` | `733425a004f4ed384f2345b5b29f2c774a08d13663165be444245fe6b9e5ef05` |
| R-4.4 | `rules/R-4.4_B_paper_against_code.md` | `fe92f85f519e8a27b5c0ba10ff341a9981cb666d97cd5f56c6817a9881be0bf6` |
| R-2.1 | `rules/R-2.1_A_event_sequence.md` | `5566808cf52c8b8dcf3ae3c9b5fb009aef6eef129c3ad991dbf04d5439955f6a` |
| R-2.3 | `rules/R-2.3_A_sizing_and_orders.md` | `44b7e9ca4cd3bcfb8d8bbbfa4f794df769a2b7821d9d9f9fc861d9fe21488ca7` |
| R-2.5 | `rules/R-2.5_missing_fill_reference.md` | `1bf1de9feed7487b37a0c420e22c39a7fc54c5366e2d3ed3b3479b90ccebe294` |
| R-2.6 | `rules/R-2.6_missing_bar_in_session.md` | `6d5dcf36c7ff7d828ece7abea926a91a0bf34a70edb7fd7a224d784d4f01f73b` |
| R-2.7 | `rules/R-2.7_missing_opening_bar.md` | `a9f0816c50e67c2324b25301346c99ec4865698d60a548db235a91c4874f8d25` |
| R-3 | `rules/R-3_margin_scenarios.md` | `371d53f9863b0a0a3579356086f52fc55a99109de891c1577a35bad8f536fdff` |
| R-4.5 | `rules/R-4.5_B_band_window.md` | `61983772051e47258404fb6c126c0c70fa209b20fdf5ada615b55366ceb19ee4` |
| R-4.6 | `rules/R-4.6_B_executable.md` | `59c1c011e642135ae0cd234c17eda08db18497832e8efd90ad714dbf988029ed` |
| R-4.8 | `rules/R-4.8_B_previous_close.md` | `3d96c9c5c5ae0f6012f13d404b1c5db1415a535e947ad52f4f076788d71da7f0` |
| R-5.1 | `rules/R-5.1_cost_parameters.md` | `4d1ed45bdef3b5a184e57fcddc43df705aa9912968af9499ef1d5598093bd197` |
| R-5.2 | `rules/R-5.2_cost_CM-bar.md` | `c160ec38d91c35ec4204be2b19ff0514ddc648c78faeb3e523639ef99fe57212` |
| R-5.4 | `rules/R-5.4_cost_scenarios.md` | `ed703404725e607e32897c972a9ce55bd0445256176dc325bf2b5e7e19aae186` |
| V-8.1 | `rules/V-8.1_estimators.md` | `1c8f90869190acac767e70ba461e22d704bb561b0455e4e407ae6bcddee25fbd` |
| V-8.5 | `rules/V-8.5_sessions_with_no_return.md` | `0dbaa68e4f4ca142b72fe0a004e5ca2cfac129212428dc8be802f3364065d582` |
| IC | `rules/IC_IMPLEMENTATION_CONVENTIONS.md` | `9a8414b416c4544cce0070b4439d82f28c5d31e7e55d164112e11a17681b4249` |
| R-4.9 | `rules/R-4.9_B_volatility_window.md` | `751826d8a720287289a625c73eccb3db9d97a6e61f3f7cfa4cad4734db55337c` |
