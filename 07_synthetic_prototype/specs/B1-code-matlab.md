# B1-code-matlab

**Prototype, provisional configuration.** Specification draft, version 0.6.3, 31 December 2026. Not frozen. Run class `source_reconciliation`; SPY, synthetic bars only.

The rules of this file are the configuration block, the reading below it, and the rule modules it lists. The modules are verbatim extracts of the register and the validation protocol. The hash of this file covers all three.

## Configuration

```json
{
 "spec_id": "B1-code-matlab",
 "spec_version": "0.6.3",
 "label": "prototype, provisional configuration",
 "gate": "S1 draft; not a freeze",
 "run_class": "source_reconciliation",
 "strategy": "B",
 "family": "code",
 "instrument": "SPY",
 "register": {
  "file": "06_final_reconciliation/supporting/FINAL_STRATEGY_SPEC_REGISTER.md",
  "revision": "10.1.3",
  "sha256": "27f0602586cb6005019c4bed3a737cbfcf8b26ba9663ae78e297ab9b6fecb5af"
 },
 "fixed": {
  "A_0": "100000",
  "commission_per_share": "0.0035",
  "min_commission_per_order": "0.35",
  "arithmetic": "IEEE double, coded order",
  "position_rule": "B1-code",
  "listing": "MATLAB",
  "sizing_type": "full_notional",
  "target_vol": "0.02",
  "max_leverage": "4",
  "skip_test": "the first sigma_open of the day is missing",
  "rounding": "half away from zero",
  "volatility": null
 },
 "fixed_state": "SETTLED",
 "fixed_follows_setting": {},
 "settings": {
  "code_file_other_output": {
   "value": "off",
   "state": "PROVISIONAL DEFAULT",
   "decision": "the F-B12 confirmation",
   "defined_alternatives": [],
   "alternatives_state": null,
   "not_built": [
    "SPEC §4.10 rule 7 outside the reconciliation table"
   ],
   "defined_in": "SPEC §4.10"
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
   "id": "R-4.9",
   "file": "rules/R-4.9_B_volatility_window.md",
   "sha256": "058ccf34ce72f6884c0f0831510bc398f6ab5a4c92001b5257408c2a064141e7"
  },
  {
   "id": "R-4.10",
   "file": "rules/R-4.10_B_code_files.md",
   "sha256": "5fdce1e1c48b1a2238409b5aa1ee1aea7bae07531ad045e43aada2ee26ea6327"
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
  }
 ]
}
```

## Reading

- The MATLAB listing as printed whole, with `sizing_type = "full_notional"`.
- The minute of day counts from 1 at 09:30. A row is a decision row when that count is a multiple of 30: bars 09:59, 10:29, … 15:59.
- The previous close is that of the last row of the previous day in the file, less the dividend dated on the day being traded, zero when none is recorded.
- The bands are `max(open, previous close)·(1 + sigma_open)` and `min(open, previous close)·(1 − sigma_open)`, evaluated at every row.
- VWAP is the running sum of volume × (high + low + close)/3 over the running sum of volume, over the day's rows.
- This file produces its reconciliation table only. Everything that rests on F-B12 is withheld.

## Open settings

None of these is approved. The value is the one this file uses until you decide.

| Setting | Value | State | Waits for | Defined alternatives, unregistered | Not built |
|---|---|---|---|---|---|
| `code_file_other_output` | `off` | PROVISIONAL DEFAULT | the F-B12 confirmation | — | SPEC §4.10 rule 7 outside the reconciliation table |

## Fixed entries

No run can change one of these, so each carries the label SETTLED. The label does not say where the value comes from. This table does. An entry that is a choice of this project is not in the source, and your review of this file is where you accept or change it.

| Entry | Value | Basis | Where |
|---|---|---|---|
| `A_0` | 100000 | The MATLAB listing | SPEC §4.4, §4.10 |
| `commission_per_share` | 0.0035 | The MATLAB listing | SPEC §4.4, §4.10 |
| `min_commission_per_order` | 0.35 | The MATLAB listing | SPEC §4.4, §4.10 |
| `arithmetic` | IEEE double, coded order | The MATLAB listing | SPEC §4.10. The authors' language computes in doubles |
| `position_rule` | B1-code | The MATLAB listing | SPEC §4.4, §4.10 |
| `listing` | MATLAB | The MATLAB listing | SPEC §4.4, §4.10 |
| `sizing_type` | full_notional | Choice of this project | SPEC §4.2: the listing's own switch. The listing is printed with `vol_target` |
| `target_vol` | 0.02 | The MATLAB listing | In the listing, and not used under `full_notional` |
| `max_leverage` | 4 | The MATLAB listing | In the listing, and not used under `full_notional` |
| `skip_test` | the first sigma_open of the day is missing | The MATLAB listing | SPEC §4.4, §4.10 |
| `rounding` | half away from zero | The MATLAB listing | SPEC §4.10. `round` is in the listing. What it does at an exact half is inferred from the language and NOT VERIFIED |
| `volatility` | none | Choice of this project | Empty: not used under `full_notional` |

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
| R-2.7 | `rules/R-2.7_missing_opening_bar.md` | `f5aaebee68004f9408b160fd3b2495395ff0ad64fbebdb45b51faa27fcd75ef8` |
| R-4.5 | `rules/R-4.5_B_band_window.md` | `164d7f66227756314ef3ea661e27ceb66185399043f016827609fa5ae43c15d8` |
| R-4.8 | `rules/R-4.8_B_previous_close.md` | `727369064c972b5a05303e42095df888adc459ceb598f387120787ebe24be96c` |
| R-4.9 | `rules/R-4.9_B_volatility_window.md` | `058ccf34ce72f6884c0f0831510bc398f6ab5a4c92001b5257408c2a064141e7` |
| R-4.10 | `rules/R-4.10_B_code_files.md` | `5fdce1e1c48b1a2238409b5aa1ee1aea7bae07531ad045e43aada2ee26ea6327` |
| V-8.5 | `rules/V-8.5_sessions_with_no_return.md` | `97105b3c19d439895f9b21056b2193c4ec62a14a044fef71257c2b8cc1a18a56` |
| IC | `rules/IC_IMPLEMENTATION_CONVENTIONS.md` | `b58dddcf61f0ab20501d58d5ae9125cac8622180735cb8571ced547bf8cae2d3` |
