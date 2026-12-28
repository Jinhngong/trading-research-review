# B2-code-matlab

**Prototype, provisional configuration.** Specification draft, version 0.5, 28 December 2026. Not frozen. Run class `source_reconciliation`; SPY, synthetic bars only.

The rules of this file are the configuration block, the reading below it, and the rule modules it lists. The modules are verbatim extracts of the register and the validation protocol. The hash of this file covers all three.

## Configuration

```json
{
 "spec_id": "B2-code-matlab",
 "spec_version": "0.5",
 "label": "prototype, provisional configuration",
 "gate": "S1 draft; not a freeze",
 "run_class": "source_reconciliation",
 "strategy": "B",
 "family": "code",
 "instrument": "SPY",
 "register": {
  "file": "06_final_reconciliation/supporting/FINAL_STRATEGY_SPEC_REGISTER.md",
  "revision": 10,
  "sha256": "80600653078fcacfdfd05f55197a170284a626465cb4d22944ba977443e95b75"
 },
 "fixed": {
  "A_0": "100000",
  "commission_per_share": "0.0035",
  "min_commission_per_order": "0.35",
  "arithmetic": "IEEE double, coded order",
  "position_rule": "B1-code",
  "listing": "MATLAB",
  "sizing_type": "vol_target",
  "target_vol": "0.02",
  "max_leverage": "4",
  "skip_test": "the first sigma_open of the day is missing",
  "rounding": "half away from zero",
  "volatility": "15 returns, days k-15 to k-1 of the file, divisor 14"
 },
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
   "sha256": "40c9bf4e16d6c289a765376638ed0c1715ff4a569f736f0f165071349e1ca652"
  },
  {
   "id": "R-0.3",
   "file": "rules/R-0.3_account_equity.md",
   "sha256": "5bcda1d21c13302f9a5089b847011590194526d1a37e7dfcc58b1fe49affab85"
  },
  {
   "id": "R-4.1",
   "file": "rules/R-4.1_B_definitions.md",
   "sha256": "1daeb4d4e96bdaeeb8ada25295f52f9e13413761bf104eb067cd85dcb9de9765"
  },
  {
   "id": "R-4.2",
   "file": "rules/R-4.2_B_position_rules.md",
   "sha256": "d669ff538922f9721ffae00b74e2021fe77aeefc3b4c3a35cfdf505df5a0311d"
  },
  {
   "id": "R-4.3",
   "file": "rules/R-4.3_B_sizing.md",
   "sha256": "7fd69226c96a8ed59525784e94150844928c3bdd0865f79f97a2579ba3881824"
  },
  {
   "id": "R-4.4",
   "file": "rules/R-4.4_B_paper_against_code.md",
   "sha256": "a5c3bc5c8ff5fd6a7dbd00fd9f9a93e5503efc677aac5a182c6616f466752f5e"
  },
  {
   "id": "R-2.5",
   "file": "rules/R-2.5_missing_fill_reference.md",
   "sha256": "53f4d991b2ec47e9685b0bcfac49ae6cc2546618fc9f04d18cf82abd630f32aa"
  },
  {
   "id": "R-2.7",
   "file": "rules/R-2.7_missing_opening_bar.md",
   "sha256": "d369e9ba60268db5baf8560e769576351ea714a1632aa59c40d5e50da837be8b"
  },
  {
   "id": "R-4.5",
   "file": "rules/R-4.5_B_band_window.md",
   "sha256": "cf069b414aed0914fd30e2298f2e37ca98dfeb7c817bd9afcfe00df188cbf2ca"
  },
  {
   "id": "R-4.8",
   "file": "rules/R-4.8_B_previous_close.md",
   "sha256": "edb39dde742e55522478479241ea762c453ceaa012925ca74607df675cc238d1"
  },
  {
   "id": "R-4.9",
   "file": "rules/R-4.9_B_volatility_window.md",
   "sha256": "8bce9da0d320e8c98a0eef555c8aa5d056d791b7835b7de531ea288c3d96371e"
  },
  {
   "id": "R-4.10",
   "file": "rules/R-4.10_B_code_files.md",
   "sha256": "b4f9013f36bc7d3b9346620f220fbfbf3d03c714506cb0f3b30b48c154921584"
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

- The MATLAB listing as printed whole, with `sizing_type = "vol_target"`.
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

## Rule modules

| Module | File | SHA-256 |
|---|---|---|
| R-0.0 | `rules/R-0.0_conventions.md` | `40c9bf4e16d6c289a765376638ed0c1715ff4a569f736f0f165071349e1ca652` |
| R-0.3 | `rules/R-0.3_account_equity.md` | `5bcda1d21c13302f9a5089b847011590194526d1a37e7dfcc58b1fe49affab85` |
| R-4.1 | `rules/R-4.1_B_definitions.md` | `1daeb4d4e96bdaeeb8ada25295f52f9e13413761bf104eb067cd85dcb9de9765` |
| R-4.2 | `rules/R-4.2_B_position_rules.md` | `d669ff538922f9721ffae00b74e2021fe77aeefc3b4c3a35cfdf505df5a0311d` |
| R-4.3 | `rules/R-4.3_B_sizing.md` | `7fd69226c96a8ed59525784e94150844928c3bdd0865f79f97a2579ba3881824` |
| R-4.4 | `rules/R-4.4_B_paper_against_code.md` | `a5c3bc5c8ff5fd6a7dbd00fd9f9a93e5503efc677aac5a182c6616f466752f5e` |
| R-2.5 | `rules/R-2.5_missing_fill_reference.md` | `53f4d991b2ec47e9685b0bcfac49ae6cc2546618fc9f04d18cf82abd630f32aa` |
| R-2.7 | `rules/R-2.7_missing_opening_bar.md` | `d369e9ba60268db5baf8560e769576351ea714a1632aa59c40d5e50da837be8b` |
| R-4.5 | `rules/R-4.5_B_band_window.md` | `cf069b414aed0914fd30e2298f2e37ca98dfeb7c817bd9afcfe00df188cbf2ca` |
| R-4.8 | `rules/R-4.8_B_previous_close.md` | `edb39dde742e55522478479241ea762c453ceaa012925ca74607df675cc238d1` |
| R-4.9 | `rules/R-4.9_B_volatility_window.md` | `8bce9da0d320e8c98a0eef555c8aa5d056d791b7835b7de531ea288c3d96371e` |
| R-4.10 | `rules/R-4.10_B_code_files.md` | `b4f9013f36bc7d3b9346620f220fbfbf3d03c714506cb0f3b30b48c154921584` |
| V-8.5 | `rules/V-8.5_sessions_with_no_return.md` | `391c410d9d1fa1f3e7799db06772e2f9ef1fdf565991c9fb28f5298a9adde340` |
| IC | `rules/IC_IMPLEMENTATION_CONVENTIONS.md` | `23bdc4c0a27481aa0c0c02983a21755161af92322a17df062bd56fc4d01b6302` |
