# B2-paper

**Prototype, provisional configuration.** Specification draft, version 0.6.3, 31 December 2026. Not frozen. Run class `baseline_replication`; SPY, synthetic bars only.

The rules of this file are the configuration block, the reading below it, and the rule modules it lists. The modules are verbatim extracts of the register and the validation protocol. The hash of this file covers all three.

## Configuration

```json
{
 "spec_id": "B2-paper",
 "spec_version": "0.6.3",
 "label": "prototype, provisional configuration",
 "gate": "S1 draft; not a freeze",
 "run_class": "baseline_replication",
 "strategy": "B",
 "family": "paper",
 "instrument": "SPY",
 "register": {
  "file": "06_final_reconciliation/supporting/FINAL_STRATEGY_SPEC_REGISTER.md",
  "revision": "10.1.3",
  "sha256": "27f0602586cb6005019c4bed3a737cbfcf8b26ba9663ae78e297ab9b6fecb5af"
 },
 "fixed": {
  "A_0": "100000",
  "commission_per_share": "0.0035",
  "slippage_per_share": "0.001",
  "fill": "close of the decision bar",
  "previous_close": "raw",
  "window": 14,
  "position_rule": "B1-paper",
  "sizing": "floor(A*min(4, 0.02/sd)/Oday)",
  "vol_target": "0.02",
  "cap": "4",
  "vol_returns": 14,
  "vol_divisor": 13
 },
 "fixed_state": "SETTLED",
 "fixed_follows_setting": {
  "vol_returns": "vol_window_rule",
  "vol_divisor": "vol_window_rule"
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
   "id": "R-4.5",
   "file": "rules/R-4.5_B_band_window.md",
   "sha256": "164d7f66227756314ef3ea661e27ceb66185399043f016827609fa5ae43c15d8"
  },
  {
   "id": "R-4.8",
   "file": "rules/R-4.8_B_previous_close.md",
   "sha256": "727369064c972b5a05303e42095df888adc459ceb598f387120787ebe24be96c"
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

- The signal is that of `B1-paper`. Only the share count differs: SPEC §4.3 and §4.9.
- Flat, with the price beyond the band and on the wrong side of VWAP, this file enters and leaves again at the next decision while that lasts. The paper's words fit this and its Figure 5(b) does not: on 20 January 2022 it shows such a price at 13:30 and no new order. SPEC §4.2 lists three readings. H-06 is open.
- The commission is $0.0035 a share on every order. The paper estimates that it paid a lower rate, $0.0020, on about 20% of the days (SPY paper p.24). This file does not model that. It may end 1% to 2% below the paper for this reason (rough estimate).
- The paper's p.31 has the monthly returns of this strategy for its whole sample. They are a comparison for this file, with a limit: they compound to about 2,010%, and Table 3 says 1,985% (SPEC §4.7).
- The cap of 4 is `M-paper` of SPEC §3: a figure of the source, fixed in this file. It is not a margin scenario that a run can select.
- Fills are at `p[τ]`, the decision bar's own close. The paper states no fill price for its backtest. This one is a choice of this project, taken from both listings (F-B13).
- Slippage is $0.001 a share against the order and commission $0.0035 a share (SPY paper p.10), on every order, the final exit included.
- Prices are as traded. The paper does not say whether its prices were adjusted, so that is a choice of this project (F-B14).
- A row of `trades` is a round trip and stands for two orders. The paper's trade counts, 5,494 for `B0` and 7,668 for `B1` and `B2`, are almost certainly counts of orders (SPEC §4.7). They are compared with orders and never with the rows of `trades`.
- The previous close is raw: no dividend step.
- A bar missing inside the session follows SPEC §2.6, read as `paper_gap_rule = as_exec`. The fill reference of a decision is the decision bar; when it is missing the order follows SPEC §2.5 at that minute.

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
| `paper_gap_rule` | `as_exec` | PROVISIONAL DEFAULT | H-18 | — | rows present; any missing bar unpriced |
| `vol_window_rule` | `V-consecutive` | PROVISIONAL DEFAULT | H-07 (b) | — | V-span; V-scaled |

## Fixed entries

No run can change one of these, so each carries the label SETTLED. The label does not say where the value comes from. This table does. An entry that is a choice of this project is not in the source, and your review of this file is where you accept or change it.

| Entry | Value | Basis | Where |
|---|---|---|---|
| `A_0` | 100000 | The paper | SPY paper p.10 |
| `commission_per_share` | 0.0035 | The paper | SPY paper p.10 |
| `slippage_per_share` | 0.001 | The paper | SPY paper p.10 |
| `fill` | close of the decision bar | Choice of this project | F-B13, SPEC §4.4: from both listings. The paper states no fill price |
| `previous_close` | raw | The paper | SPY paper p.7 |
| `window` | 14 | The paper | SPY paper p.6 |
| `position_rule` | B1-paper | The paper, with a choice of this project | SPY paper p.13. The order of the steps and no re-entry at the same decision are F-B4, SPEC §4.2 |
| `sizing` | floor(A*min(4, 0.02/sd)/Oday) | The paper | SPY paper p.15 |
| `vol_target` | 0.02 | The paper | SPY paper p.15 |
| `cap` | 4 | The paper | SPY paper p.15 |
| `vol_returns` | 14 | The paper; follows the open setting `vol_window_rule` | SPY paper p.15; SPEC §4.9 |
| `vol_divisor` | 13 | The paper; follows the open setting `vol_window_rule` | SPY paper p.15; SPEC §4.9 |

An entry named in `fixed_follows_setting` is the consequence of that open setting and is as open as it is. The conventions `IC-01` onward are not settings and have no state: each is provisional, and your review of this file is where you accept or change it.

## Rule modules

| Module | File | SHA-256 |
|---|---|---|
| R-0.0 | `rules/R-0.0_conventions.md` | `e5070d0fb44519f8386078d60607b49369fc1e2617f424fd7a96cc567250bf0d` |
| R-0.3 | `rules/R-0.3_account_equity.md` | `b14686862bc0402d36e3e2845fa8d1dc1be2fba5f0b1218696d3569e271b802f` |
| R-4.1 | `rules/R-4.1_B_definitions.md` | `1745f400170a4c627b62aef85f2b726c927436b0ad4a7d2733f224bbe6b38ad8` |
| R-4.2 | `rules/R-4.2_B_position_rules.md` | `a9b7ba7e474cd8666e483b2415d85de62f581e8bbb76e83310235c8c085a6066` |
| R-4.3 | `rules/R-4.3_B_sizing.md` | `42e2b70e5e7ad58a0474674a216459fbe9a497f23a6428f10582a605c85cf447` |
| R-4.4 | `rules/R-4.4_B_paper_against_code.md` | `d1772198c152af4dbbb0d4be8de55da85e0cb03608c61a57806b78db5fe4d4ae` |
| R-2.5 | `rules/R-2.5_missing_fill_reference.md` | `7172f6c92071bf3ea7fa0a5e561aaa4c292de0367dad2d0706802a2f08325cd6` |
| R-2.6 | `rules/R-2.6_missing_bar_in_session.md` | `23602e66b410f20a6c68ca1b4b225ade2c813d0dc8d659cd05315477ba75e000` |
| R-2.7 | `rules/R-2.7_missing_opening_bar.md` | `f5aaebee68004f9408b160fd3b2495395ff0ad64fbebdb45b51faa27fcd75ef8` |
| R-4.5 | `rules/R-4.5_B_band_window.md` | `164d7f66227756314ef3ea661e27ceb66185399043f016827609fa5ae43c15d8` |
| R-4.8 | `rules/R-4.8_B_previous_close.md` | `727369064c972b5a05303e42095df888adc459ceb598f387120787ebe24be96c` |
| V-8.1 | `rules/V-8.1_estimators.md` | `764c80a0d0de3d6c3100cd86413daaf30b7fbd6b3bb0bdefa50656c5ac7d1740` |
| V-8.5 | `rules/V-8.5_sessions_with_no_return.md` | `97105b3c19d439895f9b21056b2193c4ec62a14a044fef71257c2b8cc1a18a56` |
| IC | `rules/IC_IMPLEMENTATION_CONVENTIONS.md` | `b58dddcf61f0ab20501d58d5ae9125cac8622180735cb8571ced547bf8cae2d3` |
| R-4.9 | `rules/R-4.9_B_volatility_window.md` | `058ccf34ce72f6884c0f0831510bc398f6ab5a4c92001b5257408c2a064141e7` |
