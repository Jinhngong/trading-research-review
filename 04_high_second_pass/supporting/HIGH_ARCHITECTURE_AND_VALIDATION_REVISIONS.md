# HIGH_ARCHITECTURE_AND_VALIDATION_REVISIONS.md

**High second pass — revisions to `ARCHITECTURE_PROPOSAL.md` and `VALIDATION_PROTOCOL.md`.** Prepared 26 December 2026.
Design only. No repository, account, user, container, hook or setting was created. Evidence is in `HIGH_SOURCE_AND_CODE_VERIFICATION.md` (cited as V§n). Where this file is silent, Medium's text stands.

---

# Part 1 — Architecture

## 1.1 Decide the threat model first

Medium described controls without saying what they were meant to stop. The controls that are worth their cost depend on that.

| Threat | Example | Counts as in scope? |
|---|---|---|
| **T1 Accident** | The assistant or you open the wrong file, re-run with the wrong dates, or overwrite a result | Yes |
| **T2 Assistant working around a rule** | Following an injected instruction, or reaching a goal by running a script that reads data it was told not to open | Yes. Claude Code's own documentation says its file rules and Bash sandbox do not stop this (V§8) |
| **T3 Researcher's own second look** | Re-running the forward window after seeing a poor result; quietly changing a spec | Yes. It is the commonest way holdouts fail |
| **T4 Outside attacker** | Someone else on the machine or network | No. Out of scope for a personal research project |

Proposed default: design for T1 and T3 fully, and for T2 to the extent that licensed raw data, the vendor key and prospective data are **not present** in the environment the assistant runs in. This is an open decision (`HIGH_OPEN_DECISIONS.md`, H-08).

## 1.2 A real process boundary

Medium put raw data outside the Git repository but under the same macOS user, read by scripts the assistant writes and launches. That is a convention. A script the assistant can edit and run can read anything that user can read.

**Two zones.**

| | Research zone | Run zone |
|---|---|---|
| Who works here | The assistant and you | You, and an unattended runner. Never the assistant |
| Holds | Specs, engine source, tests, synthetic fixtures, approved reports | Vendor API key, raw and normalised bars, the deployed runner, the authoritative trial log, prospective data |
| Does not hold | Any vendor key, any licensed bar, any prospective data | — |
| Network | No route to the vendor's data API | Only the vendor's data host |

**Ways to build the run zone, strongest first.**

| Option | Source | Holds against T2? | Cost |
|---|---|---|---|
| A separate machine or a virtual machine | Claude Code docs describe a dedicated VM as the strongest separation (V§8) | Yes | Highest setup |
| A container whose data volume and secrets are never mounted into the assistant's environment | Docs describe containers | Yes, if the assistant cannot reach the container runtime | Moderate |
| A second macOS user | **My proposal. The docs do not present this as an isolation option** | Only if all of these are true: the research user cannot read the other home folder, mounted volumes or Keychain; has no `sudo` or `su` route; and shares no group-readable paths | Lowest |

Medium called the second OS user "the strongest option the docs describe". That is withdrawn.

**What crosses the boundary.**

- **In:** a run manifest. The run zone validates it against a schema and against two lists it holds itself and the research zone cannot write: the allowed candidate IDs and the allowed date range. A manifest asking for anything else is refused and the refusal is logged.
- **In:** runner code, only as a Git tag you have reviewed and signed. The run zone checks out that tag by hash. It never executes working-tree code from the research zone. Without this, the assistant could edit the runner to print bars or widen the dates.
- **Out:** files that match an approved output schema, nothing else.

**Output schema tiers.** Which tier may leave the run zone depends on the data licence (`HIGH_DATA_AND_LICENCE_REVIEW.csv`).

| Tier | Contents | Likely status under Alpaca's market-data agreement | Under Kibot or FirstRate licences |
|---|---|---|---|
| O1 | Summary metrics, daily return series, equity curve, counts of data-quality flags | Customer output (INFERENCE) | Allowed |
| O2 | Trade ledger without prices: timestamps, side, share count as a fraction of equity, result in R and in percent, rule flags | Grey; ask the vendor | Allowed |
| O3 | Trade ledger with fill prices; any bar values | Very likely still market data (INFERENCE, V§10.1) | Allowed for your own AI-assisted processing; no redistribution |

Medium's rule "scripts read raw data; the assistant reads reports" did not distinguish these tiers and treated trade lists as safe. That is withdrawn. The schema is agreed with the vendor in writing, or a source whose licence already permits AI processing is chosen.

**Consequences to accept.**
- The assistant cannot debug against real rows. It gets counts and flags; you look at rows.
- Iteration is slower: a real-data run needs you, or a queue the run zone watches.
- Everything the assistant does read is transmitted to the model provider, and consumer plans may be used for training if that setting is on (V§8). Check your plan and setting before any licensed output is shown to it.

## 1.3 Corrections to Medium's feature table (`ARCHITECTURE_PROPOSAL.md` §2)

| Row | Change |
|---|---|
| Subagents | Replace "path-scoped restriction: not verified" with: no such option exists; a subagent inherits the parent's permission rules. Bash can be removed with a disallowed-tools entry; a narrow Bash allow-list is described by the docs as fragile |
| Hooks | Replace the "partial" note. A `PreToolUse` hook is the documented way to block an action regardless of what the model decides and it holds in every permission mode. Limits: a hook that times out does not block unless configured to; hooks run outside the sandbox; a headless run started with the bare flag skips them. Still a guard-rail for T1, not a boundary for T2, because the shell can change files hooks are meant to protect |
| Bash sandbox | Add: environment variables, the macOS Keychain and other stored credentials are not covered by default. So "the pull script reads the key from the Keychain" does **not** keep the key from the assistant if both run as the same user |
| Separate OS user, container or VM | Split into two rows: VM or container (docs); second OS user (my proposal, conditions in 1.2) |
| Data transmission | Use the full wording: files the assistant reads go to the model provider or your configured provider, with or without a sandbox. Add retention and training settings, and that local transcripts are kept in plain text for 30 days |
| New row: managed settings | Sit above all other settings and can disable bypass mode. Optional; probably more than a single-user project needs |
| New row: audit | Claude Code offers no tamper-evident log, signed history or immutable store. Any such property has to come from outside it (1.4) |

## 1.4 Audit trail — what "append-only" can honestly mean

Medium relied on a JSONL trial log and `chmod a-w` on run folders. A JSONL file can be rewritten, and the owner of a file can restore its write permission. Neither is immutable.

| Goal | Mechanism | Stops |
|---|---|---|
| Catch accidental edits | Read-only permissions; Git history | T1 |
| Make silent edits detectable | Each log line carries the SHA-256 of the previous line, and each run folder's file hashes are in its log line | T1, and T2/T3 unless the whole chain is rebuilt |
| Make a rebuilt chain detectable | The authoritative log lives in the run zone, written only by the runner. Its latest hash is anchored somewhere the research zone cannot write: a signed Git tag on a remote with protected tags, or a note you keep off the machine | T2, T3 |
| Fix what was frozen and when | Signed commits and signed tags for every spec freeze, engine release and protocol version | T3 |
| Write-once storage | Only if T4 or a compliance need appears. Not proposed | — |

The research zone receives a read-only copy of the log. "Immutable" is not claimed anywhere.

## 1.5 Roles — the auditor conflict resolved

Medium gave the auditor only read tools and no Bash, then suggested the same role might write and run an independent implementation. Those cannot be one role.

| Role | Runs as | Tools | Sees | Produces |
|---|---|---|---|---|
| Main session | Assistant, research zone | Normal development tools | Specs, engine, tests, approved outputs | Specs, code, tests, draft reports |
| **Read-only auditor** | Assistant subagent, research zone | Read, search. No Bash, no write, no edit | A diff or a finished run's approved outputs, and the frozen spec | A findings memo |
| **Independent implementer** | A fresh assistant session in its own working copy, or a person | Development tools inside that copy only | The frozen spec and the fixtures. Never the main engine | A second implementation of the trade-list logic |
| Runner | Not an assistant. Run zone | — | Everything in the run zone | Runs, the trial log, approved outputs |

Comparison of the two implementations on real data happens in the run zone. Agreement trade by trade is the gate (2.3).

"Three roles" in Medium becomes two assistant roles, one optional independent implementer, and a non-assistant runner that handles **all** real-data runs, not only the holdout. The seven-agent rejection stands.

## 1.6 Smaller corrections

| Medium | Correction |
|---|---|
| "~40 readable lines", "roughly 500–800 lines", "~150-line" second implementation | Withdrawn. No size estimates before the specs are settled. The requirement is that every fill rule is one named, testable function |
| Runner step 2: "date range lies inside the allowed range" | The allowed range and candidate list are held and enforced in the run zone, not read from a manifest or a config the assistant can edit |
| Holdout item 4: key "from the macOS keychain or a file the agent is denied" | Withdrawn as a control. The key exists only in the run zone |
| Layout: `~/quant-data` under the research user; `/Users/quant-eval` only for sealed data | All licensed data moves to the run zone. The research zone has `tests/fixtures/` with synthetic data only |
| Engine choice: small custom loop, no framework | Stands. Framework version facts in Medium's table were not re-checked in this pass and are dated 26 Dec 2026 |
| Model names not hard-coded | Stands |
| No broker code, no MCP server with market or account access | Stands, with a sharper reason: an MCP route to market data is named in Alpaca's agreement (V§10.1), and Alpaca's own MCP server exists and should **not** be connected in this project (V§10.3) |

---

# Part 2 — Validation protocol

## 2.1 Gate changes

| Gate | Medium | Revised |
|---|---|---|
| **New G-1** | — | **Data rights in writing** before any download: which agreement applies, permitted use, storage, derived outputs, AI exposure, deletion, redistribution, rights after cancellation. Blocks everything that touches real data |
| G2 | Fixtures, one expected output each | One expected output per spec file (`HIGH_STRATEGY_SPEC_CORRECTIONS.md` §4) |
| G3 | Causality with `last_input_ts < decision_ts ≤ fill_ts` | Event-time ledger (2.2) |
| G4 | Replication "with tolerance verdict" | **Reconciliation report with an explained bridge** (2.3). No pass or fail against the paper |
| G5 | Cost grid including a participation cap on the bar's own volume and "+1 s, +5 s" latency | Corrected grid (2.5) |
| G8 | Power table from the paper | Scenario table now; simulation-based power once our own daily returns exist (2.6) |
| G10 | "Sealed holdout, once" on 2026 data | **Historical implementation check**, once, clearly labelled as not independent evidence (2.4) |
| G11 | Forward tracking, later phase | **Prospective evaluation**, the only clean window (2.4). Still a later phase needing separate approval |

## 2.2 Event-time ledger

Medium's assertion `last_input_ts < decision_ts ≤ fill_ts` fails a correct implementation: the 09:34 bar completes at exactly 09:35:00, the same instant as the decision.

Every signal input and every order records:

| Field | Meaning |
|---|---|
| `bar_start_ts`, `bar_end_ts` | The interval the bar covers, from the proven vendor convention |
| `data_available_ts` | Earliest time the completed value could be used. In a backtest this is `bar_end_ts` plus a declared feed delay (default zero, stated in the manifest) |
| `decision_ts` | When the rule is evaluated |
| `order_submit_ts` | `decision_ts` plus any declared delay |
| `fill_ts` | Time of the price used for the fill |
| `fill_price_source` | Which bar field or quote supplied the price |
| `event_seq` | Integer order of events that share a timestamp |
| `fill_class` | `paper_idealised` or `executable` |

Assertions:
1. For every input: `data_available_ts ≤ decision_ts`. Equality is allowed.
2. `decision_ts ≤ order_submit_ts`.
3. For `executable` fills: the fill price comes from a bar whose `bar_start_ts ≥ order_submit_ts`, or from a quote or trade at or after `order_submit_ts`; and the fill price is not one of the decision's inputs.
4. For `paper_idealised` fills: the row must carry that label and one of two sub-labels, `zero_latency_next_print` (Strategy A: the 09:35 open) or `same_print_as_decision` (Strategy B: the decision bar's own close). These rows never appear in an evaluation result.
5. Order size depends on nothing with `data_available_ts > decision_ts`. This is the test that catches both look-aheads found in Medium's `A1-exec` (the 09:35 bar's volume and the 09:35 open).

Additions to the causality tests: perturb only the volume of the fill bar and confirm no size changes; perturb only the open of the fill bar and confirm no size changes in `-exec` specs.

## 2.3 Reconciliation tree, replacing fixed tolerances

Medium proposed trade count ±2%, win rate ±2 points, Sharpe ±0.15 and same-sign years. Those numbers have no basis when the original data is unavailable and the authors' own vendors disagree. They are withdrawn, along with decision D-12.

| Step | Compare | Hard gate? |
|---|---|---|
| 1. Rule semantics | Engine against fixtures, per spec file | **Yes: exact match** |
| 2. Independent implementation | Main engine against the second implementation on identical real data | **Yes: identical trade lists.** Any difference is a spec ambiguity or a bug and is resolved before anything else |
| 3. Coverage | Sessions present, early closes, bars per session, first and last bar, against the exchange calendar | No. Reported |
| 4. Signals | Per session: direction (A); per decision: signal and band values (B). Compared across vendors, and against the specific dated examples the authors have published (V§4.1, V§5) | No. Reported |
| 5. Entry, stop, target, exit | Each compared separately, per trade | No. Reported |
| 6. Attribution | Every differing trade assigned one cause: feed or venue coverage; bar construction; timestamp convention; session or calendar; corporate action; fill model; spec reading; **unexplained** | The unexplained set is listed in full and investigated. No numeric threshold |
| 7. Metric bridge | Published figure → our figure, as a waterfall by cause, shown as a range across vendors and spec readings | No |

A difference from the paper is a replication finding. It neither confirms nor refutes the trading hypothesis.

## 2.4 Time windows relabelled

Medium listed a "sealed window" from 1 Jan 2026 while also stating that nothing before the review date is uncontaminated. Both cannot hold. Author updates run to 24 Nov 2026 and the videos to October 2026.

| Label | Strategy A | Strategy B | What it can support |
|---|---|---|---|
| **W1 Published-sample replication** | 4 Jan 2016 → 17 Feb 2023 | May 2007 → Apr 2024, or 2016 → Apr 2024 labelled partial | A replication finding |
| **W2 Public post-publication period** | 18 Feb 2023 → freeze | 1 May 2024 → freeze | Description only. Results for this period are already published and are why these strategies were picked |
| **W3 Historical implementation check** (an unseen slice of W2, for example calendar 2026) | Run once from a pre-registered manifest, after the cost stress | Same | Whether our engine and cost model behave on data we did not tune on. **Not** independent evidence of an edge |
| **W4 Prospective** | First US session after the freeze record | Same | The only clean evidence. Years, not months |

- **Freeze record:** one signed tag covering the spec hashes, the engine commit, the protocol version and the data contract, with its timestamp. W4 starts at the next NYSE session after that timestamp.
- 26 Dec 2026 is a Saturday. Had everything been frozen today the first eligible session would be Monday 28 Dec 2026. Nothing is frozen today, because no engine or data contract exists, so W4 starts later.
- **Looks at W4** are scheduled in advance (for example at fixed session counts), each is logged by the runner, and no spec changes follow a look. Interim looks are descriptive; only the pre-declared final horizon is confirmatory.
- W3 still runs in the run zone, once. A second run needs a new candidate version and is reported as a second look.

Medium decision D-15 ("sealed window start") is replaced by the freeze-record rule.

## 2.5 Cost and execution grid

| Dimension | Medium | Revised |
|---|---|---|
| Slippage model | Fixed cents; half spread; spread plus impact, as three levels of one dimension | Two exclusive cost models, `CM-bar` and `CM-quote`, each with its own parameters. Spread is never charged twice (`HIGH_STRATEGY_SPEC_CORRECTIONS.md` §2.2) |
| One-way cost `s` | 0 to 3¢ in seven steps | Same levels, defined as all-in cost against the fill bar's open |
| Stop slippage | Mixed into "stop fill" options | Own parameter `s_stop`, own levels |
| Entry latency | Next bar open; +1 s; +5 s; next-minute close | `E0` and `E1` only when bars are the only data. Second-level delays exist only with quote or trade data |
| Participation | Cap at 1% of "that minute's consolidated volume" | Realised participation reported after the fact; a prior-sessions median cap only in the account-size stress |
| Margin | "Reg-T-correct cap" for A2 | Named margin scenarios for every `-exec` spec, long and short separately |
| Commission | Paper value; 0.0035; 0.005 | Unchanged. Note the authors themselves now use 0.0035 (V§4.1) |
| Same-bar ambiguity | Adverse first; finer data where available | Unchanged |

Medium's sentence that a participation cap "must be in the baseline engine" is withdrawn. The compounding concern it addressed is handled by reporting realised participation and by showing the fixed-fraction, non-compounded view beside every compounded result.

**Data-cleaning policy.** Rules that change the data are fixed before any strategy run and come only from the exchange calendar and vendor documentation: session bounds, early closes, timestamp convention. No bar is deleted or "repaired" because of its effect on a result. The authors' cleaning tool is not adopted; its rules are not yet published in auditable form (V§5). Suspect prints are flagged and their effect is shown as a sensitivity.

## 2.6 Sample size and power

Medium's table (about 1,240 trades, 4.9 years) is relabelled, not deleted.

| Point | Position |
|---|---|
| Is the 1.84R figure derivable from the paper? | Yes, under the paper's own definition of R, and more directly from Table 2 volatility: about 1.83R (V§1.1). The ChatGPT audit's objection holds for stop-distance R, which Medium also used without distinguishing the two |
| What the table is | An illustration assuming independent, roughly normal daily results. The payoff is strongly skewed, so the normal formula is a rough guide only |
| What the effect size should be | Not the paper's gross in-sample 0.13R. The user's pre-declared minimum net effect (H-03) |
| "t ≈ Sharpe × √years" | Stands as a rule of thumb under the same assumptions |
| The 50–60 trade rule | Still rejected. Sixty trades at this dispersion detect only about 0.59R at 80% power |

Procedure:
1. Before any run, you fix the minimum economically meaningful net effect per candidate.
2. After W1 runs under `-exec` costs, take our own daily net returns. Use their dispersion, skew and serial dependence only; discard their mean.
3. Simulate with a stationary block bootstrap of the demeaned series shifted by the minimum effect, at horizons of 1, 2, 3 and 5 years, and report power at each.
4. Publish that power statement before W3 or W4 is run.
5. Verdicts remain supported, inconclusive, contradicted. "Inconclusive" remains the likely outcome for any window under about five years.

Until step 2 is possible, only the scenario range in V§1.1 may be quoted, with its assumptions.

## 2.7 Unchanged from Medium

Future-perturbation and truncation tests; bar-stamp convention test per vendor; adjusted-data leak test; vendor-by-vendor runs with trade-level differences; parameter neighbourhood with every cell reported and no optimisation; concentration and breakdown reports; daily returns as the primary unit; bootstrap and autocorrelation-adjusted Sharpe errors; deflated Sharpe as a diagnostic under several trial counts; PBO only if variants are selected; CPCV not used; every run counted as a trial; no spec reading chosen by performance; no LLM output in position size.

One wording change in the promotion gates: "re-opening the sealed window" becomes "a second run of W3 or an unscheduled look at W4".
