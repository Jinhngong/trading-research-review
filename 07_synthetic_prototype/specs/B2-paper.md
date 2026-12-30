# B2-paper

**Prototype, provisional configuration.** Specification draft, version 0.6.2, 30 December 2026. Not frozen. Run class `baseline_replication`; SPY, synthetic bars only.

The rules of this file are the configuration block, the reading below it, and the rule modules it lists. The modules are verbatim extracts of the register and the validation protocol. The hash of this file covers all three.

## Configuration

```json
{
 "spec_id": "B2-paper",
 "spec_version": "0.6.2",
 "label": "prototype, provisional configuration",
 "gate": "S1 draft; not a freeze",
 "run_class": "baseline_replication",
 "strategy": "B",
 "family": "paper",
 "instrument": "SPY",
 "register": {
  "file": "06_final_reconciliation/supporting/FINAL_STRATEGY_SPEC_REGISTER.md",
  "revision": "10.1.1",
  "sha256": "2ca0041de2dd91ac70e99c962b736720d0e8d0fbdab8928d5edf7736da3867de"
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
   "sha256": "ca9886cb238cad390501cd08f69c59325a7862956b686411d96e7d064022f777"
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

- The signal is that of `B1-paper`. Only the share count differs: SPEC §4.3 and §4.9.
- The cap of 4 is `M-paper` of SPEC §3: a figure of the source, fixed in this file. It is not a margin scenario that a run can select.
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
| R-2.6 | `rules/R-2.6_missing_bar_in_session.md` | `de94545f64d518268a7fa7885c00bedd6e9e1c7c5e0b0fc5848a657084e18cc9` |
| R-2.7 | `rules/R-2.7_missing_opening_bar.md` | `1cde47660eb5952f429d1f3aa99c82018394546028e70fd3c329d47d8a253ff6` |
| R-4.5 | `rules/R-4.5_B_band_window.md` | `333ca5467a7800efddcdb679cae5b1489df2afff938d65e7f419c4021a905c86` |
| R-4.8 | `rules/R-4.8_B_previous_close.md` | `9211686a95b099d66bac9803408b8861ab81bb099f090cf420a120aef95d8ec1` |
| V-8.1 | `rules/V-8.1_estimators.md` | `0359b8548c026e55c0f4f1d8cb246730f3b41c583cb035c98606cadaac07c5c1` |
| V-8.5 | `rules/V-8.5_sessions_with_no_return.md` | `d9f2017d6eac38f4843af7733792fd132dfa0d1c483c786893a976618c95e8d3` |
| IC | `rules/IC_IMPLEMENTATION_CONVENTIONS.md` | `ca9886cb238cad390501cd08f69c59325a7862956b686411d96e7d064022f777` |
| R-4.9 | `rules/R-4.9_B_volatility_window.md` | `0bde304655d4fbcfd750f345a3d7f6f60af3faa9365621978a0a5c74354367f1` |
