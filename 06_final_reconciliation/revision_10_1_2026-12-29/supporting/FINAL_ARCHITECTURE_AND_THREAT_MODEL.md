# FINAL_ARCHITECTURE_AND_THREAT_MODEL.md

**Final reconciliation — research zone, run zone, roles, runner contract, ledgers and audit trail.** Prepared 26 December 2026.
A design for review. Nothing here has been built, installed or configured.

This file supersedes `ARCHITECTURE_PROPOSAL.md` (Medium) and Part 1 of `HIGH_ARCHITECTURE_AND_VALIDATION_REVISIONS.md` (High) as the working draft; those files are unchanged. Spec IDs and run classes are defined in `FINAL_STRATEGY_SPEC_REGISTER.md` (SPEC). Gates are defined in `FINAL_VALIDATION_PROTOCOL.md` (VAL).

**Revision 1, 27 December 2026.** Corrected by `FINAL_CORRECTION_ADDENDUM.md`. Changed passages carry a tag from `[C1]` to `[C5]`. The text as issued on 26 December is kept in `as_issued_2026-12-26/`. Only §6 and §9 changed.

**Revision 2, 27 December 2026.** Corrected by `FINAL_CORRECTION_ADDENDUM_R2.md`; tags `[D1]` to `[D4]`. Revision 1 is kept in `revision_1_2026-12-27/`. Only §6 changed.

**Revision 3, 27 December 2026.** Corrected by `FINAL_CORRECTION_ADDENDUM_R3.md`; tags `[J1]` to `[J4]`. Revision 2 is kept in `revision_2_2026-12-27/`. Only §6 changed.

**Revision 4, 27 December 2026.** Corrected by `FINAL_CORRECTION_ADDENDUM_R4.md`; tags `[K1]` to `[K4]`. Revision 3 is kept in `revision_3_2026-12-27/`. Only §6 changed.

**Revision 5, 27 December 2026.** Corrected by `FINAL_CORRECTION_ADDENDUM_R5.md`; tags `[P1]` and `[P2]`. Revision 4 is kept in `revision_4_2026-12-27/`.

**Revision 6, 27 December 2026.** Corrected by `FINAL_CORRECTION_ADDENDUM_R6.md`; tags `[Q1]` to `[Q5]`. Revision 5 is kept in `revision_5_2026-12-27/`. §5.2 and §6 changed `[Z7]`.

**Revision 7, 27 December 2026.** Corrected by `FINAL_CORRECTION_ADDENDUM_R7.md`; tags `[U1]` to `[U4]`. Revision 6 is kept in `revision_6_2026-12-27/`. Only §6 changed.

**Revision 8, 27 December 2026.** Corrected by `FINAL_CORRECTION_ADDENDUM_R8.md`; tags `[Y1]` and `[Y2]`. Revision 7 is kept in `revision_7_2026-12-27/`. Only §6 changed.

**Revision 9, 28 December 2026.** Corrected by `FINAL_CORRECTION_ADDENDUM_R9.md` after an audit of the whole package; tags `[Z2]`, `[Z4]`, `[Z6]` and `[Z7]`. Revision 8 is kept in `revision_8_2026-12-27/`. §5.2, §5.3, §6 and §7 changed.

Evidence labels: **DIRECT** (I read the saved documentation page), **AGENT** (a research helper read it earlier), **INFERENCE** (my reasoning from how the operating system works; not tested on your machine).

---

## 1. What is protected, and from what

| Asset | Why it matters |
|---|---|
| Licensed market data | Vendor terms may forbid sending it to an AI service; anything the assistant reads is sent to the model provider |
| Vendor and any future broker credentials | Same, plus account risk |
| The prospective window (W4) and the single historical check (W3) | Evidence is spent the moment anyone, human or assistant, looks early or reruns |
| The frozen specifications and engine | A change after the freeze invalidates the evaluation |
| The trial ledger and run log | They are the only record of how many looks were taken |

| # | Threat | Example |
|---|---|---|
| T1 | The assistant reads raw data or credentials | Opening a parquet file; reading an environment variable; a tool listing a mounted volume |
| T2 | The assistant launches or alters a run | Starting the runner; editing a manifest; widening a date range |
| T3 | Unrecorded or repeated looks at W3 or W4 | "Just checking" a week of prospective results |
| T4 | Leakage through outputs | A results file that carries prices, timestamps or per-trade rows the licence or the protocol does not allow out |
| T5 | Quiet change to a frozen artefact | Editing a spec or the engine after the tag |
| T6 | Tampering with the record | Deleting a failed run from the ledger |

The assistant is not assumed to be malicious. It is assumed to be capable of doing any of these by accident, by following text in a file it was asked to read, or because a command was approved without being read. The design goal is that T1 and T2 are **not possible**, and that T3, T5 and T6 are **deliberate acts by you that leave a trace**.

---

## 2. What each mechanism does and does not do

The decisive question for every mechanism: can a process running as the account the assistant runs under reach the data, the credentials, the runner or its controls? If yes, it is a guard-rail and not a boundary.

| Mechanism | What it gives | Why it is not enough alone | Role here |
|---|---|---|---|
| Prompts, `CLAUDE.md`, instructions | Intent | Can be ignored, overridden by text in files, or simply wrong | None for security |
| Permission rules and hooks | Blocks tool calls that match a rule; a `PreToolUse` hook blocks regardless of the model's decision (AGENT) | A rule matches the command text as written; wrappers and runners that execute their arguments pass through (DIRECT, permissions page). A session started with a flag that skips hooks, or a different app or session, is not covered | Guard-rail; catches mistakes early |
| Sandboxed Bash tool | Operating-system limits on shell commands' files and network | The documentation states it is not a security boundary. File tools, MCP servers and hooks run outside it, and a command can be rerun unsandboxed (DIRECT, sandboxing and sandbox-environments pages) | Guard-rail |
| Hidden credential paths in the sandbox | Common key folders are hidden from sandboxed commands | Environment variables, the macOS Keychain and other locations are not covered; file tools can still read (DIRECT, sandbox-reference page) | None for secrets |
| macOS Keychain | Encrypted storage | Items in your login keychain are available to processes running as you while it is unlocked (INFERENCE) | Use only a keychain belonging to the run account |
| Environment variables | Convenience | Inherited by every child process, including the assistant's shell | Never for run-zone secrets |
| `chmod` and file modes | Stops other accounts | The owning account can change the mode back | Useful only across accounts |
| A second macOS user account | Kernel-enforced separation of files and processes between accounts | Fails if the research account can become the run account: administrator rights, password-less `sudo`, shared or group-readable folders, external disks mounted without ownership, SSH keys, screen sharing | **Minimum acceptable boundary**, when the §3 checks pass |
| Container run by the research account | Process and file-system view for what runs inside | Whoever controls the container runtime controls the container: `docker exec`, the socket, volume mounts, image contents. That is the research account | **Not a boundary for the run zone** |
| Local virtual machine owned by the research account | A separate kernel for what runs inside | The disk image is a file the research account can read or copy; the hypervisor's command line can start, snapshot and enter it; shared folders cross the line | **Not a boundary for the run zone** unless the image is encrypted with a secret the research account does not hold and no control channel is exposed |
| Putting the assistant itself inside a VM or container with only the research repository and an allow-listed network | Limits everything that session can reach; the documentation recommends this direction (DIRECT) | Only covers that session. Other assistant sessions on the host (desktop app, other projects, computer control) still run as you | Strong addition; not a replacement for §3 |
| A separate physical or remote machine for which the research environment holds no key | Hardware-level separation | Cost and effort; you carry files across | **Strongest practical option** |
| Network restrictions | Limits where data can go | A session that can reach any network and can read a file can leak it (DIRECT) | Run zone: outbound to the data vendor only, during ingestion; none during runs |

Isolation also does not change what is sent to the model: any file the assistant reads goes to the provider (DIRECT, sandbox-environments page). The only control over that is the assistant not being able to read it.

---

## 3. The two zones

### 3.1 Layout

```
RESEARCH ZONE  (your normal account; the assistant works here)
  specs/   engine/   fixtures/ (synthetic only)   protocol/   docs/
  manifests/proposed/       <- the assistant may draft
  results/                  <- screened outputs arrive here
        |                                   ^
        |  signed release tag               |  screened output (tier O1 by default)
        |  + manifest you approved          |
        v                                   |
RUN ZONE  (separate account or machine; no assistant, no AI tool, no editor plug-in)
  inbox/   release checkouts (read-only)   data/   credentials   allow-list
  runner (non-assistant, deterministic)   run log   trial ledger   outbox/
```

### 3.2 Requirements for the run zone

These are the reachability tests for gate R1. Each is checked from the research account, and each must fail to reach.

| # | From the research account it must be impossible to… | Check |
|---|---|---|
| 1 | Read or list the data directory or the credentials | Attempt as the research account; expect permission denied |
| 2 | Become the run account | Research account is a standard (non-administrator) account, or `sudo` always asks for a password the assistant never sees; no saved SSH key to the run account or machine; remote login and screen sharing to it are off |
| 3 | Reach the data through a mounted disk, network share or cloud-sync folder | No such mount is readable by the research account; external disks are owned by the run account |
| 4 | Control the runner's environment | No container socket, hypervisor control, launch agent, scheduled job or task queue of the run zone is writable or callable by the research account |
| 5 | Reach the run zone through an MCP server, browser profile or connector | None is configured in the run account; none in the research account points at run-zone resources |
| 6 | Read run-zone secrets from the environment or a keychain | Secrets live only in the run account's keychain or a file with owner-only access; never in a shell profile or project file |
| 7 | Read the unscreened run log or outputs | The only shared location is the outbox copy step in §5.4 |
| 8 | Write anywhere in the run zone except the inbox | Inbox is write-only for the research account; everything else denied |

Each check is recorded once, with date, and repeated after any operating-system update, new tool installation or change of accounts.

### 3.3 Provisional planning assumption (not an approval)

For planning only, this document assumes a **second standard macOS account on the same machine** as the run zone, with the research account demoted to a standard account. That is the cheapest arrangement that can pass §3.2. A separate machine is stronger. Which one you use is decision H-09, and it depends on your hardware and on whether your Claude plan and settings matter to the data vendor (H-10).

---

## 4. Roles

| Role | Who | Sees | Must not see | Can do |
|---|---|---|---|---|
| Owner | You | Everything | — | Approve manifests, sign releases, operate the run zone, spot-review outputs |
| Main session | The assistant, research zone | Specs, engine, synthetic fixtures, screened outputs | Raw data, credentials, unscreened outputs, anything in the run zone | Draft specs, engine code, manifests for your approval |
| Read-only auditor | A separate assistant session with read-only tools | Specs, engine, reports, ledgers as exported | Same exclusions | Write findings. It does not fix what it finds |
| Independent implementer | A separate session, or another tool or person | **Spec text and the data contract only** | The primary engine's code, its outputs, its test expectations, and the main session's reasoning or notes | Write a second implementation and its own fixtures from the spec |
| Runner | A deterministic program in the run zone; not an assistant | The release it was given, the data, the allow-list | — | Execute an approved manifest; write the log; screen outputs |

Notes:
- The auditor and the independent implementer are different roles and different sessions. An auditor who has read the engine cannot later serve as the blind implementer.
- Blindness is enforced by what is placed in the implementer's working folder, not by instruction. Its folder contains the spec files and nothing else from the project.
- For the critical execution rules (same-bar ordering, fill-through-stop, entry level), a different tool or a human check is preferable to a second session of the same model: two sessions of one model can share the same reading error.
- Agreement between the two implementations is a necessary check and not proof (VAL §1).
- No role is tied to a named model. Model choice is a setting recorded per session in the trial ledger.

---

## 5. Runner contract

### 5.1 How a release enters

1. The research zone produces a commit containing specs, engine and protocol.
2. You review it and create a **signed tag**.
3. The signature must be one the assistant cannot produce. The signing key therefore requires your presence at each use: a hardware key, a passphrase typed each time, or a key stored in the run account. A key loaded in an agent in the research account does not qualify, because any process in that account could ask the agent to sign.
4. The run zone fetches the tag (or receives a bundle in the inbox), verifies the signature against a public key stored in the run zone, checks out by hash into a read-only directory, and records the hash.

### 5.2 How a manifest enters

A manifest is a small declarative file: candidate (spec ID and hash), run class, window label, date range, data snapshot hash, the start of the history (`history_start`, SPEC §4.5: Strategy B files need it for their windows, and SPEC §0.3 reads it in every run) `[Q1]`, cost model and scenario, entry level, the four declared delay parts and `λ_stop` (SPEC §2.1, SPEC §2.3), margin scenario, output tier `[Z6]`. It contains no code.

A setting that changes a rule is written in the specification file and not in the manifest, so the spec hash covers it: `window_rule`, `vol_window_rule`, `strict_undefined_action`, `lifetime_rule`, `notrade_record`, `opening_gap_record`, `pc_rule`, `paper_gap_rule`, `equity_rule` and `A_0` `[Z6]`.

1. The assistant may draft it in `manifests/proposed/`.
2. You read it and copy it to the run-zone inbox yourself.
3. The runner validates it against the **allow-list** before doing anything.

### 5.3 The allow-list

A file in the run zone, edited only by you, stating:
- which spec hashes may run;
- for each window label, the permitted date range (W4's start is the freeze date; its end is the current schedule point);
- which windows are single-use (W3) and whether that use is spent;
- the scheduled interim-look dates for W4;
- the highest output tier permitted for each data source.

The runner refuses, and logs the refusal, when: the spec hash is not listed; the date range exceeds the window; a single-use window is spent; a W4 run is requested off schedule; the output tier exceeds the permitted one; the declared delays do not satisfy the timing condition of SPEC §2.1 for the entry level `[Z6]`; the manifest has unknown fields.

### 5.4 Output tiers and screening

| Tier | Contents | Default |
|---|---|---|
| O1 | Aggregates only: summary statistics, counts, yearly and breakdown tables, reconciliation counts by cause | **Default for everything** |
| O2 | Per-day or per-trade rows without prices: dates, side, exit type, result in `R_budget`, flags | Only where the vendor's written answer allows it |
| O3 | Rows with prices or timestamps at bar resolution | Only with explicit written vendor permission; otherwise stays in the run zone for you to read there |

Screening:
- The runner writes outputs through a fixed schema that is part of the reviewed release. Columns not in the schema for the manifest's tier are dropped and the event is logged.
- Row-count and size limits apply per tier.
- You copy the screened file from the outbox to the research zone. For early runs you open it first.
- Residual risk, stated plainly: a schema limits the shape of what leaves, not its meaning. A sufficiently contrived engine could encode information in permitted numeric fields. The control for that is your review of the release before signing, and the fact that the engine was written before any data existed.

---

## 6. Event ledger

One row per signal input and per order, written by the engine inside the run zone. Rows at tier O3 stay there.

| Field | Meaning |
|---|---|
| `bar_start_ts`, `bar_end_ts` | The interval the bar covers |
| `decision_bar_end_ts` | End of the last bar the decision read `[D1]` |
| `data_available_ts` | When the completed bar could have been known: `bar_end_ts` plus the declared feed delay |
| `decision_ts` | When the rule was evaluated: `data_available_ts` plus the declared wait, which may be zero `[D1]` |
| `order_submit_ts` | When the order is assumed to leave |
| `order_live_ts` | When the order can take part in trading at the venue: `order_submit_ts` plus the declared transmission delay `[C1]` |
| `total_delay` | `order_live_ts − decision_bar_end_ts`. Zero for `E0`; strictly between 0 and 60 s for `E1` and `E2`. In a bar-only run it is the sum of the declared parts, not a measurement. Replaces `delay_band` `[D1]` |
| `fill_ref_bar_start_ts` | `decision_bar_end_ts` plus 60 s. `order_live_ts` must be strictly earlier `[D1]` |
| `lifetime_rule` | Opening orders only: `F-AX3` for the specification of record; `SG-reopen` or `SG-nextbar` for a sensitivity that overrides the expiry `[J2]` |
| `entry_expiry_ts` | Opening orders only. Under `F-AX3`: `fill_ref_bar_start_ts` plus 60 s. Under an `SG` rule: the extended time SPEC §2.5 gives `[D3]` `[J2]` |
| `exit_live_ts`, `stop_exit_delay` | Closing order after a fill at or beyond the stop: when it is live, and `λ_stop = exit_live_ts − fill_ts` `[D2]` |
| `gap_class` | For a missing bar that a rule depends on: `G-halt`, `G-notrade` or `G-data`, with a reference to the evidence `[D3]` `[K3]` |
| `gap_context` | Where the missing bar fell: `fill_reference`, `open_position`, `decision_bar`, `vwap_input`, `scheduled_exit`, `opening_input`, `previous_close`, `band_window` or `vol_window` (SPEC §2.5, SPEC §2.6, SPEC §2.7, SPEC §4.5, SPEC §4.8, SPEC §4.9) `[K3]` `[P1]` `[P2]` `[Q1]` `[Q2]` |
| `pc_status` | Strategy B, once per session: `last_bar`, `carried`, `recovered` or `undefined`, with the date, time and source of the bar used and, for code files and `.code`, the dividend subtracted (SPEC §4.8) `[P1]` |
| `fill_ts` | When the modelled fill occurs. For a `next_bar_open_proxy` row it is the time of the proxy price, not of an execution `[J1]` |
| `fill_price_source` | `bar_open`, `bar_close`, `stop_level`, `limit_level`, `quote_bid`, `quote_ask` |
| `stop_exit_ref` | For stop exits: `resting_level`, `gap_open`, `next_bar_open_scenario` (entry fill at or beyond the stop, bars), `quote` `[C2]` `[D2]`; `adverse_scenario` for `SX-adv`; `after_halt` and `delayed` for the two priced closing-order rows of SPEC §2.5 `[Z6]` |
| `entry_level` | `E0`, `E1`, `E2`, `EQ` `[C1]` |
| `fill_class` | `idealised` (with sub-label); `next_bar_open_proxy` for the bar levels `E1` and `E2`, a reference price that is never reported as a fill (replaces `causal_bar_approx`) `[J1]`; `quote_based`, a quote-based simulated execution estimate (SPEC §5.3), not an observed fill `[K2]`; or `conditional_bar_scenario` for an exit priced by `SX-next` or `SX-adv`, or by a priced closing-order row of SPEC §2.5 `[D2]` `[D3]`; `resting_order_level` for a stop or target exit priced at the order's own level, or at the bar's open when the bar opens beyond the stop; and `scheduled_close` for the scheduled exit at the last regular close. A Strategy B position change priced at the open of its entry-level bar is a proxy at a bar's open and carries `next_bar_open_proxy`. These two complete the four kinds of bar-based modelled price in SPEC §5.2 `[Z6]` |
| `event_seq` | Strict order for events sharing a timestamp |
| `window_source_dates` | Strategy B, at each decision: `window_rule`; the 14 session dates used for the band, each with its observation status and source; and every session passed over, with its status; under `W-strict`, also `strict_undefined_action` (SPEC §4.5) `[Q1]` `[U2]` |
| `band_window_status` | Strategy B, at each decision: `complete`, `substituted`, `undefined_market_fact`, `insufficient_history` or `unresolved` (SPEC §4.5) `[Q1]` |
| `vol_window_source_dates` | `B2`, once per session: `vol_window_rule`; the 15 calendar sessions read, each with its date, `pc_status`, status and source; the return intervals formed, each joining two consecutive calendar sessions (14 when the status is `complete`, none otherwise); the number of returns and the divisor (SPEC §4.9) `[Q2]` `[U1]` |
| `vol_window_status` | `B2`, once per session: `complete`, `undefined_market_fact`, `insufficient_history` or `unresolved` (SPEC §4.9) `[Q2]`. The value `substituted` was withdrawn in revision 7: no session is passed over in this window `[U1]` |
| `literal_input_status` | Strategy B code files, once per session: `resolved` or `unresolved`, with the observation that decided it (SPEC §4.10) `[Q3]` |
| `literal_row`, `literal_aum_source` | Strategy B code files. `literal_row`, once per calendar session: `processed`, `skipped`, `absent`, or `not_in_loop` for the first day of the file, as the listing treated it. `literal_aum_source`, for each processed day: `written` if the row its size was read from had been written by a processed day, `unwritten` if that row still held the starting capital (SPEC §4.10 rule 7) `[Y1]` |
| `equity_status` | Once per session and on every order row: `known` or `unknown`, the status of account equity as that session reads it, with `A` when it is known. With it, `equity_rule`: `compound`, or `fre` for the companion analysis if it is registered; under `fre` the status is `known` throughout (SPEC §0.3) `[U3]` |
| `notional_at_fill` | Every entry: `N` times the fill reference price, over `A`. `cap_d` limits the planned notional at the sizing price, so this figure can exceed `cap_d` (SPEC §3) `[Z4]` |
| `observation_status` | Strategy B, for every observation a window reads or passes over: the status SPEC §4.5, §4.8 and §4.9 give it, with the cause of an absence and the source of a recovered value. The values are those named there; this row adds none `[Z6]` |
| `flags` | `ambiguous_bar`, `filled_through_stop`, `skipped_through_stop`, `no_order_zero_risk`, `no_order_halt`, `execution_unobservable`, `entry_expired_no_print`, `data_quality_unresolved`, `exit_after_halt`, `exit_ref_delayed`, `carried_through_halt`, `carried_through_notrade`, `decision_price_carried`, `scheduled_exit_carried`, `no_trade_opening_verified`, `pc_carried`, `no_trade_pc_undefined`, `band_undefined_market_fact`, `closed_band_undefined`, `held_band_undefined`, `no_trade_vol_undefined`, `literal_input_unresolved`, `literal_skipped_row`, `equity_unknown`, `recovered_second_source`, `scheduled_exit_approx`, `short_restriction`, `cap_bound`, `no_order_zero_size` `[Z2]` `[C1]` `[C2]` `[C3]` `[D3]` `[J3]` `[K3]` `[P1]` `[P2]` `[Q1]` `[Q2]` `[Q3]` `[U2]` `[U3]` `[Y1]` |

The assertions on these fields are in VAL §3. The trial ledger (VAL §8.4) repeats `lifetime_rule` for each run and adds two cell-level fields: the count of unpriced sessions and the completeness class of VAL §8.5 `[J2]` `[J3]`. It also carries `equity_rule` `[U3]`.

No value of `fill_class` denotes an observed fill. That term is reserved for a broker's execution record, and no broker is connected in this phase `[K2]`.

`cap_bound` marks a trade whose size was set by the cap term and not by the risk term (SPEC §2.3, SPEC §2.4). `short_restriction` marks a session in which the default rule sent no short order (SPEC §2.3). `no_order_zero_size` marks a session in which a known `A` gave a share count of zero or less (SPEC §0.3). `gap_context` is recorded on every row that carries `gap_class`; a fixture asserts it only where it names it. The `idealised` sub-labels are in VAL §3, assertion 5 `[Z6]`.

---

## 7. Trial ledger and run log

**Trial ledger** — one row per run, including refused, failed and abandoned runs: trial ID, run class, spec hash, engine commit, data snapshot hash, window, manifest hash, cost and entry settings, who approved, start and end, outcome (completed, refused, failed), output tier, whether results left the run zone, and for assistant-authored artefacts the model and session identifier. It also holds who or what launched the run, whether its results were viewed, `lifetime_rule`, `equity_rule`, the count of unpriced sessions and the completeness class of VAL §8.5. This is the one list of fields; VAL §8.4 refers to it `[Z6]`. A run on synthetic fixtures in Phase S is not a trial and has no row (VAL §8.4) `[Z4]`.

**Run log** — append-only lines written by the runner: every manifest received, every refusal, every run, every output released.

Integrity, and its limits:
- Each line carries the hash of the previous line. This makes an edit or deletion in the middle detectable **by anyone holding a later hash**. It does not prevent edits, and whoever controls the file can rewrite the whole chain.
- The head hash is therefore copied somewhere the run zone cannot rewrite, at the freeze, after each W3 or W4 run, and at each scheduled look. Examples: a dated note in a service with its own history, a message to yourself, a tag pushed to a remote that forbids tag deletion and rewriting.
- With an external anchor the record is tamper-**evident** back to that anchor. It is never tamper-proof. JSON lines, file modes, Git history and a hash chain are none of them proof against the machine's owner.

---

## 8. What a personal project can and cannot protect against

| Threat | Achievable | Not achievable |
|---|---|---|
| T1 assistant reads data or secrets | Prevented, if §3.2 passes | — |
| T2 assistant launches or alters runs | Prevented, if the runner only accepts manifests you carried and releases you signed | — |
| T3 extra looks | Made deliberate and recorded: the allow-list refuses, and overriding it means editing a file and leaving a log line | Preventing you from overriding. This is an honour system with friction |
| T4 output leakage | Shape limited by schema; default tier is aggregates | Proving no information is encoded; that rests on code review |
| T5 changes after freeze | Detected: the runner runs only a signed hash | Preventing a new signed release; that is a new candidate version by definition |
| T6 record tampering | Evident back to the last external anchor | Proof against the owner |

What this buys in practice: accidents and assistant-initiated shortcuts are blocked, and any shortcut you take yourself is a conscious act that shows up in the record you later send for review.

---

## 9. What can be built before any data exists

All of the following use synthetic fixtures only and need no vendor, key or licence (Phase S in VAL §1):
- The spec files and fixtures.
- The engine and the independent implementation.
- The runner, its manifest validation and its refusals, exercised on synthetic data.
- The second account and the §3.2 checks. Creating the zone needs your answer to H-09 first, and so does anything installed in it (the runner's refusal demonstration, release signing, the run log). Writing those pieces does not `[C4]`.
- The ledgers and the anchoring routine.

---

## 10. Sources

| Claim | Source | Date | Type | Status |
|---|---|---|---|---|
| Sandboxed Bash is not a security boundary; commands can be rerun outside it | <https://code.claude.com/docs/en/sandboxing> | Page saved 26 Dec 2026; no publication date shown | Official (vendor documentation) | DIRECT |
| Comparison of sandboxed Bash, sandbox runtime, dev container, custom container, virtual machine; a VM gives the strongest separation; a session that can reach the network can leak what it can read; isolation does not change what is sent to the model | <https://code.claude.com/docs/en/sandbox-environments> | Same | Official | DIRECT |
| Which credential locations are hidden from sandboxed commands and which are not (environment variables, macOS Keychain) | <https://code.claude.com/docs/en/sandbox-reference> | Same | Official | DIRECT |
| Rules match command text; wrappers and environment runners execute their arguments | <https://code.claude.com/docs/en/permissions> | Same | Official | DIRECT |
| Local MCP servers and hooks run with the user's access | <https://code.claude.com/docs/en/security> | Same | Official | DIRECT |
| `PreToolUse` hooks block regardless of the model's decision; a bare mode skips hooks; no tamper-evident log is provided | <https://code.claude.com/docs/en/hooks>, <https://code.claude.com/docs/en/headless> | Same | Official | AGENT (High pass) |
| Statements about macOS accounts, keychains, `sudo`, containers and hypervisors in §2 | General operating-system behaviour | — | — | INFERENCE; to be confirmed by the §3.2 checks on your machine |

Limitations: nothing in this file was tested on your computer. The documentation pages describe the product on the day they were saved and can change. Your Claude plan and data-training setting were not inspected (H-10).
