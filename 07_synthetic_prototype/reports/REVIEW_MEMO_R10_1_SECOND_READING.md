# Second reading by the same reviewer, 29 December 2026

**Prototype, provisional configuration.** Word for word, from the reviewer who wrote `REVIEW_MEMO_R10_1.md`. It read the corrections made after that memo. Same limits: read-only, synthetic data, the same kind of model as the author in a separate context. What was done about each point is in `AUDIT_DISPOSITION.md`, part 3. Line numbers, counts and hashes are those of the moment it was written.

---

# Second pass: corrections after memo R10.1

**Blocking for S1? No.** Two corrections should go in before the owner reads: the DEC line under RV-06, and RV-11. Fixtures: 4,978 outputs, 0 differ, both programs.

| | Verdict | Evidence |
|---|---|---|
| RV-01 | **Partly** | My two forgeries are now caught. Case 7a still lets forbidden trades through. Confirmed by running, two faults in engine copies, no bar after the fill bar. **(a)** A fill beyond the stop leaves at the fill bar's close: 299,205 causality checks, 0 failed; fixtures catch it (4 outputs). **(b)** Entry 100.8, stop 99, fill-bar low 98.9; the stop is skipped and the trade leaves at 100.6: 299,231 checks, 0 failed, **and 0 of 4,978 fixture outputs differ**. `same_bar_case` never asks whether the fill was beyond the stop or the bar reached a level. The 7a row of VAL §3 does not say so either. My first memo said 7a to 7c hold; that was too generous |
| RV-02 | Fixed | My own damaged data, readable prices: 720 runs, 429 using a recovered bar, 0 differ. But see RV-12 |
| RV-03 | **Partly** | Confirmed by running: small changes to each number in 13 files move both programs alike, or stop both. (The changed minimum commission and `B2-paper` cap did not bind.) The engine still runs without a word when a key is missing: `window`, `vol_divisor`, `sizing`, `stop_exit_of_record`. The second program stops. See RV-11 |
| RV-04 | Fixed | SPEC §2.6, DEC and IC-91 put both halves, neutrally, as open. Built reading unchanged (run) |
| RV-05 | Fixed | By reading: all six listed; 2.19 now needed at R3 |
| RV-06 | **Partly** | The IC-93 question is complete and neutral. But DEC, under "Not decisions — settled unless you object", still says such a fill is closed "never at the entry print". SPEC §5.2 still says no row uses that print. The same point is therefore open and settled |
| RV-07 | Fixed | SPEC §2.5, DEC and IC-17 agree, as open. Built reading unchanged (run) |
| RV-08 | Fixed | Both programs stop (run, three files) |
| RV-09 | **Partly** | 318 malformed runs, 4 differ: a list or object as `scenario` crashes the engine. **Prices** are not covered: in code and notebook files the engine reads `.5` or `1e2` as numbers and crashes on `1/3`. IC-87 says these are not numbers, and the second program follows it. Confirmed by running |
| RV-10 | **Partly** | `S1_REVIEW_PACKAGE.md` still does not exist. GATE_STATUS and README send the owner there. The disposition says the missing files now exist |

## New findings

### RV-11. A setting that no program implements runs silently under its own name. Important.
- **Where:** `settings` in the specification files; IC-94; AMB-57; T-42.
- **Confirmed by running**, on copied files: `equity_rule` = "carry the last equity", `pc_rule` = "the official daily close", `window_rule` = "passing over data gaps". Each file lists these as `not_built`. Both programs ran, gave the default's figures, and reported the unbuilt setting in their output.
- **Why it matters:** these are the H-decisions the owner may answer. T-42 calls this a damaged file. It is the likeliest edit. IC-94's last sentence forbids it, but its scope is the `fixed` block.
- **Suggestion:** accept only `value` and `defined_alternatives`; otherwise stop.

### RV-12. IC-92 goes against SPEC §4.8. Important.
- SPEC: a second-source bar for a `G-notrade` minute contradicts that class; the minute becomes `G-data`. IC-92: an invalid bar "contradicts nothing".
- **Confirmed by running:** last bar missing as `G-notrade`; second-source close valid (78.16), its open one cent above its high. Both programs carry 78.19 and price the session. Under SPEC's wording it is recovered or unpriced.
- A bar with inconsistent prices is still evidence that something traded. The convention takes the lenient side.
- It came from a mismatch, is not in DEC, and is missing from the section 19 table (H-16).
- **Suggestion:** let such a bar contradict the class without recovering it, or ask the owner.

### RV-13. The rules changed; the version did not. Minor.
- By comparison with my earlier copy: IC-87, IC-92 and IC-94 changed behaviour, yet the files still say 0.6, and SPEC still says 10.1. Only the hash separates them.

### RV-14. The price of a later stop is not tested. Minor.
- **Confirmed by running:** a bar opens at 97 beyond a stop at 99. An exit forged at 99, or at 100.5, passes the output checks. The AUD-07 answer says every exit price is checked. Fixtures cover the gap rule.

**`R_budget`:** IC-94 replaces SPEC §1.5's printed 0.01 with `risk_fraction`, after the programs differed. No figure changes today. The owner should be told.

## The `gap_class` message

T-39, the disposition and AMBIGUITIES now agree, and the implementer was told. I could not confirm the order of events: the author's own log is not in my record. T-26 still says only the engine changed; AMBIGUITIES says the second program did too. The new messages to the writers contain no program output.

## Not checked

`tests/frozen_values.py` (read, not run), full-scale causality runs, S-18's hand working, reports being rewritten, and the combined files. For about two minutes I ran up to four processes, not two. I changed nothing in the project.
