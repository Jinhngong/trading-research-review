# A2-paper.through

**Prototype, provisional configuration.** Specification draft, version 0.6, 29 December 2026. Not frozen. Run class `baseline_replication`; TQQQ, synthetic bars only.

The rules of this file are the configuration block, the reading below it, and the rule modules it lists. The modules are verbatim extracts of the register and the validation protocol. The hash of this file covers all three.

## Configuration

```json
{
 "spec_id": "A2-paper.through",
 "spec_version": "0.6",
 "label": "prototype, provisional configuration",
 "gate": "S1 draft; not a freeze",
 "run_class": "baseline_replication",
 "strategy": "A",
 "family": "paper",
 "instrument": "TQQQ",
 "register": {
  "file": "06_final_reconciliation/supporting/FINAL_STRATEGY_SPEC_REGISTER.md",
  "revision": "10.1",
  "sha256": "e06c7ec704ecd687326a6df545cc989dd2f01e54f799fd8cfccfd11f3d6a1fd5"
 },
 "fixed": {
  "A_0": "25000",
  "risk_fraction": "0.01",
  "cap": "4",
  "target_R": "10",
  "target_test": "through",
  "commission_per_share": "0.0005",
  "slippage": "0",
  "entry_bar": "09:35",
  "exit_scan_from": "09:35"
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
   "id": "R-1.1",
   "file": "rules/R-1.1_A_paper.md",
   "sha256": "3739b00cd77f4cb81c9d7d492e0fbc58b7656536b282362cd81228eb743c23d7"
  },
  {
   "id": "R-1.5",
   "file": "rules/R-1.5_two_R_units.md",
   "sha256": "edc0fb6aa52f39802faea448fef5a47b0fde29b4ca0097a1697fc9a9df2a7d0c"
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
   "id": "R-1.2",
   "file": "rules/R-1.2_A2_paper.md",
   "sha256": "271921f2989fa757f8e52b398acb6875a03e9ae387c3ccf2c9130357f8b822be"
  }
 ]
}
```

## Reading

- SPEC §1.1 is the rule set. The target is filled only when a bar trades **through** it: long `H[b] > T`, short `L[b] < T`.
- All prices, the direction included, are TQQQ's own one-minute bars.
- Bars 09:30 to 09:35 are opening inputs (SPEC §2.7). A bar missing after the entry follows SPEC §2.6, read as `paper_gap_rule = as_exec`; a price taken from a bar that exists is this file's own.
- The entry bar 09:35 is an opening input and never a missing fill reference, so no opening order of this file reaches SPEC §2.5. `lifetime_rule` and `notrade_record` are carried and have no effect.
- The two target variants differ in the target test and in nothing else. Neither was chosen by result.
- The cap of 4 is `M-paper` of SPEC §3: a figure of the source, fixed in this file. It is not a margin scenario that a run can select.

## Open settings

None of these is approved. The value is the one this file uses until you decide.

| Setting | Value | State | Waits for | Defined alternatives, unregistered | Not built |
|---|---|---|---|---|---|
| `equity_rule` | `compound` | PROVISIONAL DEFAULT | H-17 (a), (b) | `fre` | carry the last equity; restart from the starting capital; stop at the first unpriced session |
| `opening_gap_record` | `by_cause` | PROVISIONAL DEFAULT | H-15 | `unpriced_any` | — |
| `paper_gap_rule` | `as_exec` | PROVISIONAL DEFAULT | H-18 | — | rows present; any missing bar unpriced |
| `lifetime_rule` | `F-AX3` | PROVISIONAL DEFAULT | H-11 | `SG-reopen`, `SG-nextbar` | a lifetime in minutes |
| `notrade_record` | `zero_no_fill` | PROVISIONAL DEFAULT | H-12 | `nextbar_fill`, `unpriced` | — |

Every entry of `fixed` is SETTLED: a source fact, or a rule an earlier review accepted. An entry named in `fixed_follows_setting` is the consequence of that open setting and is as open as it is. The conventions `IC-01` onward are not settings and have no state: each is provisional, and your review of this file is where you accept or change it.

## Rule modules

| Module | File | SHA-256 |
|---|---|---|
| R-0.0 | `rules/R-0.0_conventions.md` | `1d0a297642e922077401c8510215ff0314799a0264fcb62df1d01fe0916f528c` |
| R-0.3 | `rules/R-0.3_account_equity.md` | `49fa83062fcaa66a00263099d18d48975523f35a5690680bebf409c9122a9580` |
| R-1.1 | `rules/R-1.1_A_paper.md` | `3739b00cd77f4cb81c9d7d492e0fbc58b7656536b282362cd81228eb743c23d7` |
| R-1.5 | `rules/R-1.5_two_R_units.md` | `edc0fb6aa52f39802faea448fef5a47b0fde29b4ca0097a1697fc9a9df2a7d0c` |
| R-2.5 | `rules/R-2.5_missing_fill_reference.md` | `1bf1de9feed7487b37a0c420e22c39a7fc54c5366e2d3ed3b3479b90ccebe294` |
| R-2.6 | `rules/R-2.6_missing_bar_in_session.md` | `6d5dcf36c7ff7d828ece7abea926a91a0bf34a70edb7fd7a224d784d4f01f73b` |
| R-2.7 | `rules/R-2.7_missing_opening_bar.md` | `a9f0816c50e67c2324b25301346c99ec4865698d60a548db235a91c4874f8d25` |
| V-8.1 | `rules/V-8.1_estimators.md` | `1c8f90869190acac767e70ba461e22d704bb561b0455e4e407ae6bcddee25fbd` |
| V-8.5 | `rules/V-8.5_sessions_with_no_return.md` | `0dbaa68e4f4ca142b72fe0a004e5ca2cfac129212428dc8be802f3364065d582` |
| IC | `rules/IC_IMPLEMENTATION_CONVENTIONS.md` | `9a8414b416c4544cce0070b4439d82f28c5d31e7e55d164112e11a17681b4249` |
| R-1.2 | `rules/R-1.2_A2_paper.md` | `271921f2989fa757f8e52b398acb6875a03e9ae387c3ccf2c9130357f8b822be` |
