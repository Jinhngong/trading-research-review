# B2-code-matlab

**Prototype, provisional configuration.** Specification draft, version 0.6.2, 30 December 2026. Not frozen. Run class `source_reconciliation`; SPY, synthetic bars only.

The rules of this file are the configuration block, the reading below it, and the rule modules it lists. The modules are verbatim extracts of the register and the validation protocol. The hash of this file covers all three.

## Configuration

```json
{
 "spec_id": "B2-code-matlab",
 "spec_version": "0.6.2",
 "label": "prototype, provisional configuration",
 "gate": "S1 draft; not a freeze",
 "run_class": "source_reconciliation",
 "strategy": "B",
 "family": "code",
 "instrument": "SPY",
 "register": {
  "file": "06_final_reconciliation/supporting/FINAL_STRATEGY_SPEC_REGISTER.md",
  "revision": "10.1.1",
  "sha256": "2ca0041de2dd91ac70e99c962b736720d0e8d0fbdab8928d5edf7736da3867de"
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
   "id": "R-2.5",
   "file": "rules/R-2.5_missing_fill_reference.md",
   "sha256": "7ee5f3fef8d9cb7621e6cd7da855afe9cbbf719ea184f8a1fe994ea0b806d824"
  },
  {
   "id": "R-2.7",
   "file": "rules/R-2.7_missing_opening_bar.md",
   "sha256": "1cde47660eb5952f429d1f3aa99c82018394546028e70fd3c329d47d8a253ff6"
  },
  {
   "id": "R-4.5",
   "file": "rules/R-4.5_B_band_window.md",
   "sha256": "333ca5467a7800efddcdb679cae5b1489df2afff938d65e7f419c4021a905c86"
  },
  {
   "id": "R-4.8",
   "file": "rules/R-4.8_B_previous_close.md",
   "sha256": "9211686a95b099d66bac9803408b8861ab81bb099f090cf420a120aef95d8ec1"
  },
  {
   "id": "R-4.9",
   "file": "rules/R-4.9_B_volatility_window.md",
   "sha256": "0bde304655d4fbcfd750f345a3d7f6f60af3faa9365621978a0a5c74354367f1"
  },
  {
   "id": "R-4.10",
   "file": "rules/R-4.10_B_code_files.md",
   "sha256": "a0cf0c9f750fc2da2b9a6e727d5ddf1c0a34d8ba70760281e1c53fdee2e61a2b"
  },
  {
   "id": "V-8.5",
   "file": "rules/V-8.5_sessions_with_no_return.md",
   "sha256": "d9f2017d6eac38f4843af7733792fd132dfa0d1c483c786893a976618c95e8d3"
  },
  {
   "id": "IC",
   "file": "rules/IC_IMPLEMENTATION_CONVENTIONS.md",
   "sha256": "ca9886cb238cad390501cd08f69c59325a7862956b686411d96e7d064022f777"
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
| R-0.0 | `rules/R-0.0_conventions.md` | `c6791fb96ff7550be508e88e33704ff5971a7837c89c11daf220429611f0dd27` |
| R-0.3 | `rules/R-0.3_account_equity.md` | `3e498b2a02e36e521fbc385745341e3214207a601cf9fc504e1a163a252ee698` |
| R-4.1 | `rules/R-4.1_B_definitions.md` | `28923c585db162292ee329742f56fc7786c98e02c7642811a5077489e4389dc5` |
| R-4.2 | `rules/R-4.2_B_position_rules.md` | `2fd61bc0fe3b23942a5441fa596c4ffc8f0be638e0c806be93273fd7325e1dfd` |
| R-4.3 | `rules/R-4.3_B_sizing.md` | `e66dc4f2502c1a28b8f535bb3cc5fe6fc2671c50ddb140ea09eb571311d0d919` |
| R-4.4 | `rules/R-4.4_B_paper_against_code.md` | `c05eb6066c9f7f608281b2125b888ff773bcb251e6c00eba4a022a28a2b8a215` |
| R-2.5 | `rules/R-2.5_missing_fill_reference.md` | `7ee5f3fef8d9cb7621e6cd7da855afe9cbbf719ea184f8a1fe994ea0b806d824` |
| R-2.7 | `rules/R-2.7_missing_opening_bar.md` | `1cde47660eb5952f429d1f3aa99c82018394546028e70fd3c329d47d8a253ff6` |
| R-4.5 | `rules/R-4.5_B_band_window.md` | `333ca5467a7800efddcdb679cae5b1489df2afff938d65e7f419c4021a905c86` |
| R-4.8 | `rules/R-4.8_B_previous_close.md` | `9211686a95b099d66bac9803408b8861ab81bb099f090cf420a120aef95d8ec1` |
| R-4.9 | `rules/R-4.9_B_volatility_window.md` | `0bde304655d4fbcfd750f345a3d7f6f60af3faa9365621978a0a5c74354367f1` |
| R-4.10 | `rules/R-4.10_B_code_files.md` | `a0cf0c9f750fc2da2b9a6e727d5ddf1c0a34d8ba70760281e1c53fdee2e61a2b` |
| V-8.5 | `rules/V-8.5_sessions_with_no_return.md` | `d9f2017d6eac38f4843af7733792fd132dfa0d1c483c786893a976618c95e8d3` |
| IC | `rules/IC_IMPLEMENTATION_CONVENTIONS.md` | `ca9886cb238cad390501cd08f69c59325a7862956b686411d96e7d064022f777` |
