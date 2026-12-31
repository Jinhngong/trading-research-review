<!-- Rule module R-3. Prototype, provisional configuration.
     Verbatim extract of the register, revision 10.1.3, lines 567 to 592.
     Do not edit: change the source and rebuild. -->

## 3. Margin scenarios

A named parameter of every `-exec` file. None of these is a statement of what any broker will allow.

| Scenario | Long cap | Short cap | What it is |
|---|---|---|---|
| `M-paper` | 4.00 | 4.00 | The papers' assumption. Paper files only. A fixed source figure, not a scenario that an `-exec` run can select `[AB2]` |
| `M-1x` | 1.00 | 1.00 | No leverage. Shorting still needs a margin account |
| `M-maint-ref` QQQ, SPY | 4.00 | 3.33 | **Maintenance-only reference ratio**: equity ÷ FINRA minimum maintenance rate (25% long, 30% short) |
| `M-maint-ref` TQQQ | 1.33 | 1.11 | Same, with 75% long and 90% short for a 3× fund |
| `M-broker-written` | from the broker | from the broker | Unset until a broker, legal entity and account type are named and its schedule is in writing |

What `M-maint-ref` is (rule text DIRECT; arithmetic INFERENCE): the largest single position that creates no intraday margin deficit under FINRA Rule 4210(d)(2) at the minimum maintenance rates, in an all-cash account with no other positions and no house add-on. Above it, the member firm must determine a deficit and require it to be met; closing the position the same day does not cancel it. It is **not** buying power, **not** a guaranteed limit, and a firm may set a lower one, block earlier, or still be on the pre-June-2026 regime.

Further limits on these ratios:
- The short figures assume the 30% rate exceeds the $5-per-share floor, which holds above about $16.67 a share at the 30% rate, and above about $5.56 at the 90% rate used for a 3× fund `[Z7]`. Whether that floor is scaled for leveraged funds was not found in any text read.
- The 75% and 90% rates for a 3× fund come from a FINRA interpretation, not the rule text.
- A position still open at the close is separately subject to initial margin (Regulation T: 50% long, 150% short). These strategies close every position the same day.
- `cap_d` limits the planned notional at the sizing price: `P_ref` in §2.3, `Oday` in §4.3. The notional at the fill reference can be higher, so the realised leverage can exceed `cap_d` by the move between the two prices. Every entry records its notional at the fill reference over `A` (ARCH §6, `notional_at_fill`). No buffer is applied. A buffer would be a new parameter and is not registered `[Z4]`.

Detail and sources are in `FINAL_RECONCILIATION_REPORT.md`, issue 1.

Provisional planning assumption, not an approval: executable results are shown under `M-1x` and `M-maint-ref` side by side. Nothing is labelled broker-feasible without `M-broker-written`.

**What `M-paper` is `[AB2]`.** It is listed in the table above for comparison. It is a figure the papers state, and it is written as a fixed cap of 4 in the files that reproduce a leveraged paper rule: the four Strategy A paper files and `B2-paper`. `B0-paper` and `B1-paper` trade the full notional and have no cap. It is not an answer to H-05, not an alternative within H-05, and not a level of the margin dimension in VAL §5. Until revision 10.1 the configuration register listed it as a defined alternative.
