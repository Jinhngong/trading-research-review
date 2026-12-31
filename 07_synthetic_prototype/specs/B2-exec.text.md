# B2-exec.text

**Prototype, provisional configuration.** Specification draft, version 0.6.3, 31 December 2026. Not frozen. Run class `execution_evaluation`; SPY, synthetic bars only.

The rules of this file are the configuration block, the reading below it, and the rule modules it lists. The modules are verbatim extracts of the register and the validation protocol. The hash of this file covers all three.

## Configuration

```json
{
 "spec_id": "B2-exec.text",
 "spec_version": "0.6.3",
 "label": "prototype, provisional configuration",
 "gate": "S1 draft; not a freeze",
 "run_class": "execution_evaluation",
 "strategy": "B",
 "family": "exec",
 "instrument": "SPY",
 "register": {
  "file": "06_final_reconciliation/supporting/FINAL_STRATEGY_SPEC_REGISTER.md",
  "revision": "10.1.3",
  "sha256": "27f0602586cb6005019c4bed3a737cbfcf8b26ba9663ae78e297ab9b6fecb5af"
 },
 "fixed": {
  "A_0": "100000",
  "window": 14,
  "position_rule": "B1-paper",
  "previous_close": "raw",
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
   "value": "text",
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
   "sha256": "e5070d0fb44519f8386078d60607b49369fc1e2617f424fd7a96cc567250bf0d"
  },
  {
   "id": "R-0.3",
   "file": "rules/R-0.3_account_equity.md",
   "sha256": "b14686862bc0402d36e3e2845fa8d1dc1be2fba5f0b1218696d3569e271b802f"
  },
  {
   "id": "R-4.1",
   "file": "rules/R-4.1_B_definitions.md",
   "sha256": "1745f400170a4c627b62aef85f2b726c927436b0ad4a7d2733f224bbe6b38ad8"
  },
  {
   "id": "R-4.2",
   "file": "rules/R-4.2_B_position_rules.md",
   "sha256": "a9b7ba7e474cd8666e483b2415d85de62f581e8bbb76e83310235c8c085a6066"
  },
  {
   "id": "R-4.3",
   "file": "rules/R-4.3_B_sizing.md",
   "sha256": "42e2b70e5e7ad58a0474674a216459fbe9a497f23a6428f10582a605c85cf447"
  },
  {
   "id": "R-4.4",
   "file": "rules/R-4.4_B_paper_against_code.md",
   "sha256": "d1772198c152af4dbbb0d4be8de55da85e0cb03608c61a57806b78db5fe4d4ae"
  },
  {
   "id": "R-2.1",
   "file": "rules/R-2.1_A_event_sequence.md",
   "sha256": "dfce6dde6cb9c9f2a1f48a44b28a2dbe8634c42104ff4f450227a64dad31792f"
  },
  {
   "id": "R-2.3",
   "file": "rules/R-2.3_A_sizing_and_orders.md",
   "sha256": "b2a593cbc8c0e330586a62e18dc1fe0cbb57c8fa7a2b36fcbc19fe6dd2ee6f50"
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
   "id": "R-3",
   "file": "rules/R-3_margin_scenarios.md",
   "sha256": "dd1aa088c1892fe66b4899942c7f1e46a4d78ac325e52e5a1dc46028e50b1545"
  },
  {
   "id": "R-4.5",
   "file": "rules/R-4.5_B_band_window.md",
   "sha256": "164d7f66227756314ef3ea661e27ceb66185399043f016827609fa5ae43c15d8"
  },
  {
   "id": "R-4.6",
   "file": "rules/R-4.6_B_executable.md",
   "sha256": "9958a6cb3b3e38e755775a56d29e52836f87e3ff67b606babe9a74fb9ba1edee"
  },
  {
   "id": "R-4.8",
   "file": "rules/R-4.8_B_previous_close.md",
   "sha256": "727369064c972b5a05303e42095df888adc459ceb598f387120787ebe24be96c"
  },
  {
   "id": "R-5.1",
   "file": "rules/R-5.1_cost_parameters.md",
   "sha256": "320254dada4cd2e06c517c94dfa8d7aeea98b64e9a476073f1cd46c27f32360c"
  },
  {
   "id": "R-5.2",
   "file": "rules/R-5.2_cost_CM-bar.md",
   "sha256": "aeea5758b7ae40e9db734e67bf217989f5be33e70c1092eca6ffdea6fb482cbd"
  },
  {
   "id": "R-5.4",
   "file": "rules/R-5.4_cost_scenarios.md",
   "sha256": "708ee20d4567a68eb0752b56e5ae5ebae2cf51a4513a4bbac45ccae6b4a5477f"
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
   "id": "R-4.9",
   "file": "rules/R-4.9_B_volatility_window.md",
   "sha256": "058ccf34ce72f6884c0f0831510bc398f6ab5a4c92001b5257408c2a064141e7"
  }
 ]
}
```

## Reading

- SPEC §4.6 is the rule set, in the `.text` reading: the `B1-paper` position rule and the raw previous close.
- `E1` is the bar-only result of record and a next-bar-open proxy, not a fill. `E0` is idealised. `E2` is not defined.
- A short order is sent also while a short-sale restriction is in force. That is a choice of this project (F-BX5, IC-35), and Strategy A has the opposite one. Question `SSR` in DEC is open.
- The final exit is a scheduled market exit at the close of the last regular bar, at cost `s_out`.
- Flat, with the price beyond the band and on the wrong side of VWAP, this reading enters and leaves again at the next decision while that lasts. The paper's words fit this and its Figure 5(b) does not: on 20 January 2022 it shows such a price at 13:30 and no new order. SPEC §4.2 lists three readings. H-06 is open.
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
| `signal_reading` | `text` | PROVISIONAL DEFAULT | H-06 | — | — |
| `vol_window_rule` | `V-consecutive` | PROVISIONAL DEFAULT | H-07 (b) | — | V-span; V-scaled |

## Fixed entries

No run can change one of these, so each carries the label SETTLED. The label does not say where the value comes from. This table does. An entry that is a choice of this project is not in the source, and your review of this file is where you accept or change it.

| Entry | Value | Basis | Where |
|---|---|---|---|
| `A_0` | 100000 | The paper | SPY paper p.10 |
| `window` | 14 | The paper | SPY paper p.6 |
| `position_rule` | B1-paper | Follows the open setting `signal_reading` | SPEC §4.6 |
| `previous_close` | raw | Follows the open setting `signal_reading` | SPEC §4.6 |
| `entry_levels` | E0, E1 | Choice of this project | SPEC §4.6 |
| `level_of_record` | E1 | Choice of this project | SPEC §4.6 |
| `sizing` | floor(A*min(cap_d, 0.02/sd)/Oday), by side | The paper, with a choice of this project | SPY paper p.15. The cap of each side in place of the paper's 4 is SPEC §4.6 |
| `vol_target` | 0.02 | The paper | SPY paper p.15 |
| `vol_returns` | 14 | The paper; follows the open setting `vol_window_rule` | SPY paper p.15; SPEC §4.9 |
| `vol_divisor` | 13 | The paper; follows the open setting `vol_window_rule` | SPY paper p.15; SPEC §4.9 |

An entry named in `fixed_follows_setting` is the consequence of that open setting and is as open as it is. The conventions `IC-01` onward are not settings and have no state: each is provisional, and your review of this file is where you accept or change it.

Set in the run and not in this file, and open as well: the margin scenario (H-05) and the cost scenario (H-08). `M-1x` and `M-maint-ref` run side by side and no broker is named.

## Rule modules

| Module | File | SHA-256 |
|---|---|---|
| R-0.0 | `rules/R-0.0_conventions.md` | `e5070d0fb44519f8386078d60607b49369fc1e2617f424fd7a96cc567250bf0d` |
| R-0.3 | `rules/R-0.3_account_equity.md` | `b14686862bc0402d36e3e2845fa8d1dc1be2fba5f0b1218696d3569e271b802f` |
| R-4.1 | `rules/R-4.1_B_definitions.md` | `1745f400170a4c627b62aef85f2b726c927436b0ad4a7d2733f224bbe6b38ad8` |
| R-4.2 | `rules/R-4.2_B_position_rules.md` | `a9b7ba7e474cd8666e483b2415d85de62f581e8bbb76e83310235c8c085a6066` |
| R-4.3 | `rules/R-4.3_B_sizing.md` | `42e2b70e5e7ad58a0474674a216459fbe9a497f23a6428f10582a605c85cf447` |
| R-4.4 | `rules/R-4.4_B_paper_against_code.md` | `d1772198c152af4dbbb0d4be8de55da85e0cb03608c61a57806b78db5fe4d4ae` |
| R-2.1 | `rules/R-2.1_A_event_sequence.md` | `dfce6dde6cb9c9f2a1f48a44b28a2dbe8634c42104ff4f450227a64dad31792f` |
| R-2.3 | `rules/R-2.3_A_sizing_and_orders.md` | `b2a593cbc8c0e330586a62e18dc1fe0cbb57c8fa7a2b36fcbc19fe6dd2ee6f50` |
| R-2.5 | `rules/R-2.5_missing_fill_reference.md` | `7172f6c92071bf3ea7fa0a5e561aaa4c292de0367dad2d0706802a2f08325cd6` |
| R-2.6 | `rules/R-2.6_missing_bar_in_session.md` | `23602e66b410f20a6c68ca1b4b225ade2c813d0dc8d659cd05315477ba75e000` |
| R-2.7 | `rules/R-2.7_missing_opening_bar.md` | `f5aaebee68004f9408b160fd3b2495395ff0ad64fbebdb45b51faa27fcd75ef8` |
| R-3 | `rules/R-3_margin_scenarios.md` | `dd1aa088c1892fe66b4899942c7f1e46a4d78ac325e52e5a1dc46028e50b1545` |
| R-4.5 | `rules/R-4.5_B_band_window.md` | `164d7f66227756314ef3ea661e27ceb66185399043f016827609fa5ae43c15d8` |
| R-4.6 | `rules/R-4.6_B_executable.md` | `9958a6cb3b3e38e755775a56d29e52836f87e3ff67b606babe9a74fb9ba1edee` |
| R-4.8 | `rules/R-4.8_B_previous_close.md` | `727369064c972b5a05303e42095df888adc459ceb598f387120787ebe24be96c` |
| R-5.1 | `rules/R-5.1_cost_parameters.md` | `320254dada4cd2e06c517c94dfa8d7aeea98b64e9a476073f1cd46c27f32360c` |
| R-5.2 | `rules/R-5.2_cost_CM-bar.md` | `aeea5758b7ae40e9db734e67bf217989f5be33e70c1092eca6ffdea6fb482cbd` |
| R-5.4 | `rules/R-5.4_cost_scenarios.md` | `708ee20d4567a68eb0752b56e5ae5ebae2cf51a4513a4bbac45ccae6b4a5477f` |
| V-8.1 | `rules/V-8.1_estimators.md` | `764c80a0d0de3d6c3100cd86413daaf30b7fbd6b3bb0bdefa50656c5ac7d1740` |
| V-8.5 | `rules/V-8.5_sessions_with_no_return.md` | `97105b3c19d439895f9b21056b2193c4ec62a14a044fef71257c2b8cc1a18a56` |
| IC | `rules/IC_IMPLEMENTATION_CONVENTIONS.md` | `b58dddcf61f0ab20501d58d5ae9125cac8622180735cb8571ced547bf8cae2d3` |
| R-4.9 | `rules/R-4.9_B_volatility_window.md` | `058ccf34ce72f6884c0f0831510bc398f6ab5a4c92001b5257408c2a064141e7` |
