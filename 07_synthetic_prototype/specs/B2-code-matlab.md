# B2-code-matlab

**Prototype, provisional configuration.** Specification draft, version 0.6, 29 December 2026. Not frozen. Run class `source_reconciliation`; SPY, synthetic bars only.

The rules of this file are the configuration block, the reading below it, and the rule modules it lists. The modules are verbatim extracts of the register and the validation protocol. The hash of this file covers all three.

## Configuration

```json
{
 "spec_id": "B2-code-matlab",
 "spec_version": "0.6",
 "label": "prototype, provisional configuration",
 "gate": "S1 draft; not a freeze",
 "run_class": "source_reconciliation",
 "strategy": "B",
 "family": "code",
 "instrument": "SPY",
 "register": {
  "file": "06_final_reconciliation/supporting/FINAL_STRATEGY_SPEC_REGISTER.md",
  "revision": "10.1",
  "sha256": "e06c7ec704ecd687326a6df545cc989dd2f01e54f799fd8cfccfd11f3d6a1fd5"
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
   "id": "R-2.5",
   "file": "rules/R-2.5_missing_fill_reference.md",
   "sha256": "1bf1de9feed7487b37a0c420e22c39a7fc54c5366e2d3ed3b3479b90ccebe294"
  },
  {
   "id": "R-2.7",
   "file": "rules/R-2.7_missing_opening_bar.md",
   "sha256": "a9f0816c50e67c2324b25301346c99ec4865698d60a548db235a91c4874f8d25"
  },
  {
   "id": "R-4.5",
   "file": "rules/R-4.5_B_band_window.md",
   "sha256": "61983772051e47258404fb6c126c0c70fa209b20fdf5ada615b55366ceb19ee4"
  },
  {
   "id": "R-4.8",
   "file": "rules/R-4.8_B_previous_close.md",
   "sha256": "3d96c9c5c5ae0f6012f13d404b1c5db1415a535e947ad52f4f076788d71da7f0"
  },
  {
   "id": "R-4.9",
   "file": "rules/R-4.9_B_volatility_window.md",
   "sha256": "751826d8a720287289a625c73eccb3db9d97a6e61f3f7cfa4cad4734db55337c"
  },
  {
   "id": "R-4.10",
   "file": "rules/R-4.10_B_code_files.md",
   "sha256": "052e420edf4e5d4af45c9c32d4a667c93d2014ba63e11c78fa9faf53df099699"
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

Every entry of `fixed` is SETTLED: a source fact, or a rule an earlier review accepted. An entry named in `fixed_follows_setting` is the consequence of that open setting and is as open as it is. The conventions `IC-01` onward are not settings and have no state: each is provisional, and your review of this file is where you accept or change it.

## Rule modules

| Module | File | SHA-256 |
|---|---|---|
| R-0.0 | `rules/R-0.0_conventions.md` | `1d0a297642e922077401c8510215ff0314799a0264fcb62df1d01fe0916f528c` |
| R-0.3 | `rules/R-0.3_account_equity.md` | `49fa83062fcaa66a00263099d18d48975523f35a5690680bebf409c9122a9580` |
| R-4.1 | `rules/R-4.1_B_definitions.md` | `caeeef200406c0fdd62d70126a3bac374ae9f0b3818c1b30d8d895413f9eb1bf` |
| R-4.2 | `rules/R-4.2_B_position_rules.md` | `918865141a00a9cb175bd0bff68f04f8c5f99221f2fc45712aca533fbfd80d6b` |
| R-4.3 | `rules/R-4.3_B_sizing.md` | `733425a004f4ed384f2345b5b29f2c774a08d13663165be444245fe6b9e5ef05` |
| R-4.4 | `rules/R-4.4_B_paper_against_code.md` | `fe92f85f519e8a27b5c0ba10ff341a9981cb666d97cd5f56c6817a9881be0bf6` |
| R-2.5 | `rules/R-2.5_missing_fill_reference.md` | `1bf1de9feed7487b37a0c420e22c39a7fc54c5366e2d3ed3b3479b90ccebe294` |
| R-2.7 | `rules/R-2.7_missing_opening_bar.md` | `a9f0816c50e67c2324b25301346c99ec4865698d60a548db235a91c4874f8d25` |
| R-4.5 | `rules/R-4.5_B_band_window.md` | `61983772051e47258404fb6c126c0c70fa209b20fdf5ada615b55366ceb19ee4` |
| R-4.8 | `rules/R-4.8_B_previous_close.md` | `3d96c9c5c5ae0f6012f13d404b1c5db1415a535e947ad52f4f076788d71da7f0` |
| R-4.9 | `rules/R-4.9_B_volatility_window.md` | `751826d8a720287289a625c73eccb3db9d97a6e61f3f7cfa4cad4734db55337c` |
| R-4.10 | `rules/R-4.10_B_code_files.md` | `052e420edf4e5d4af45c9c32d4a667c93d2014ba63e11c78fa9faf53df099699` |
| V-8.5 | `rules/V-8.5_sessions_with_no_return.md` | `0dbaa68e4f4ca142b72fe0a004e5ca2cfac129212428dc8be802f3364065d582` |
| IC | `rules/IC_IMPLEMENTATION_CONVENTIONS.md` | `9a8414b416c4544cce0070b4439d82f28c5d31e7e55d164112e11a17681b4249` |
