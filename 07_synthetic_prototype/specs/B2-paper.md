# B2-paper

**Prototype, provisional configuration.** Specification draft, version 0.5, 28 December 2026. Not frozen. Run class `baseline_replication`; SPY, synthetic bars only.

The rules of this file are the configuration block, the reading below it, and the rule modules it lists. The modules are verbatim extracts of the register and the validation protocol. The hash of this file covers all three.

## Configuration

```json
{
 "spec_id": "B2-paper",
 "spec_version": "0.5",
 "label": "prototype, provisional configuration",
 "gate": "S1 draft; not a freeze",
 "run_class": "baseline_replication",
 "strategy": "B",
 "family": "paper",
 "instrument": "SPY",
 "register": {
  "file": "06_final_reconciliation/supporting/FINAL_STRATEGY_SPEC_REGISTER.md",
  "revision": 10,
  "sha256": "80600653078fcacfdfd05f55197a170284a626465cb4d22944ba977443e95b75"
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
   "id": "R-2.6",
   "file": "rules/R-2.6_missing_bar_in_session.md",
   "sha256": "04617e66a64a49e97b0e495884423ab828355315a7b8f005fb9aa076dbde857a"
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
   "id": "V-8.1",
   "file": "rules/V-8.1_estimators.md",
   "sha256": "294fcd2eb0d03d01598219da6af41b4942e85b132996c51d5bc76685e84610fd"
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
  },
  {
   "id": "R-4.9",
   "file": "rules/R-4.9_B_volatility_window.md",
   "sha256": "8bce9da0d320e8c98a0eef555c8aa5d056d791b7835b7de531ea288c3d96371e"
  }
 ]
}
```

## Reading

- The signal is that of `B1-paper`. Only the share count differs: SPEC §4.3 and §4.9.
- Fills are at `p[τ]`, the decision bar's own close, with $0.001 a share of slippage against the order and $0.0035 a share of commission, on every order, the final exit included.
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
| R-2.6 | `rules/R-2.6_missing_bar_in_session.md` | `04617e66a64a49e97b0e495884423ab828355315a7b8f005fb9aa076dbde857a` |
| R-2.7 | `rules/R-2.7_missing_opening_bar.md` | `d369e9ba60268db5baf8560e769576351ea714a1632aa59c40d5e50da837be8b` |
| R-4.5 | `rules/R-4.5_B_band_window.md` | `cf069b414aed0914fd30e2298f2e37ca98dfeb7c817bd9afcfe00df188cbf2ca` |
| R-4.8 | `rules/R-4.8_B_previous_close.md` | `edb39dde742e55522478479241ea762c453ceaa012925ca74607df675cc238d1` |
| V-8.1 | `rules/V-8.1_estimators.md` | `294fcd2eb0d03d01598219da6af41b4942e85b132996c51d5bc76685e84610fd` |
| V-8.5 | `rules/V-8.5_sessions_with_no_return.md` | `391c410d9d1fa1f3e7799db06772e2f9ef1fdf565991c9fb28f5298a9adde340` |
| IC | `rules/IC_IMPLEMENTATION_CONVENTIONS.md` | `23bdc4c0a27481aa0c0c02983a21755161af92322a17df062bd56fc4d01b6302` |
| R-4.9 | `rules/R-4.9_B_volatility_window.md` | `8bce9da0d320e8c98a0eef555c8aa5d056d791b7835b7de531ea288c3d96371e` |
