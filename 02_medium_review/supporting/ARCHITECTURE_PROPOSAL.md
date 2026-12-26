# ARCHITECTURE_PROPOSAL.md

**Status:** proposal for review, 26 Dec 2026. No code, repo, account or service was created.
Claude Code facts below were read from the official docs at code.claude.com on 26 Dec 2026; each carries its page. Items I could not confirm are marked **not verified**.

---

## 1. Principles

1. **The runner does not know Claude exists.** A plain Python command takes a run manifest, validates it, executes, writes outputs. No LLM call anywhere in the path from manifest to metrics.
2. **Specs are data, not prose.** A frozen spec is a versioned file with a hash. The runner refuses a manifest whose spec hash is not in `specs/approved/`.
3. **Real restrictions come from the operating system.** Claude Code's own controls are useful for workflow and context hygiene. They are not what protects the holdout.
4. **Smallest thing that works.** One engine, one repo, three roles. Add parts only when a named problem requires them.

---

## 2. What each Claude Code feature actually gives you

| Feature | What it is good for | Is it an access control? | Source (official, read 26 Dec 2026) |
|---------|--------------------|--------------------------|--------------------------------------|
| `CLAUDE.md` | Persistent project conventions. Docs suggest keeping each file under ~200 lines. | **No.** Docs: Claude "treats CLAUDE.md files … as context. They aren't enforced configuration." | https://code.claude.com/docs/en/memory.md |
| Subagents | Separate context window per role; only a summary returns. Per-agent `tools` / `disallowedTools`, `model`, `effort`, `isolation: worktree`. | **No.** A tool list removes tools, but docs note a subagent "can still change files through Bash." Path-scoped restriction per subagent: **not verified**. | https://code.claude.com/docs/en/sub-agents.md |
| Skills | On-demand procedures (body loads only when invoked). | **No.** `allowed-tools` grants, it does not restrict. | https://code.claude.com/docs/en/skills.md |
| Hooks | Deterministic checks around tool calls; `PreToolUse` can block (exit code 2 or a `deny` decision). | **Partial.** Docs advise using the permission system "rather than a hook to enforce an allow or deny"; a timed-out `PreToolUse` hook does not block. | https://code.claude.com/docs/en/hooks.md |
| Permission rules (`deny`/`ask`/`allow`) | Blocking specific tool calls; deny wins in every scope and still applies in bypass mode. | **Partial.** `Read(...)` deny covers the Read tool and recognised file commands (`cat`, `head`…), but docs say other commands (e.g. a Python subprocess) "can still read or change a denied file", and Bash patterns are "fragile". | https://code.claude.com/docs/en/permissions.md |
| Bash sandbox (Seatbelt on macOS) | OS-level limits on shell commands: `sandbox.filesystem.denyRead`, network allow-list. | **Partial.** Docs: "Bash sandboxing isn't a security boundary." Read/Edit/Write tools, hooks and local MCP servers run outside it. | https://code.claude.com/docs/en/sandboxing.md |
| Worktrees | Parallel code changes without collisions. | **No.** Isolates edits, not access. | https://code.claude.com/docs/en/worktrees.md |
| MCP | External tools. | **No**, and a risk: docs warn servers that fetch external content expose you to prompt injection; Read-deny rules do not cover files an MCP server opens itself. | https://code.claude.com/docs/en/mcp.md , https://code.claude.com/docs/en/security.md |
| Model aliases | Convenience. | n/a. Docs: "Aliases update over time"; pin a full model name if a version matters. | https://code.claude.com/docs/en/model-config.md |
| Headless `claude -p` / CI | Scripted Claude runs. `--bare` skips hooks, skills, MCP, CLAUDE.md. | n/a | https://code.claude.com/docs/en/headless.md |
| **Separate OS user, container or VM** | Keeping files out of reach of the whole Claude process. | **Yes** — the strongest option the docs describe. | https://code.claude.com/docs/en/sandbox-environments.md |

Two consequences the design brief understates:

- **Anything Claude can read is sent to the model provider.** Docs: "Your prompts and the files Claude reads are transmitted to the Anthropic API". So a holdout the agent *can* read is not sealed even if the agent is told not to read it. Isolation has to be physical absence, not a rule.
- **Vendor-licensed data in the workspace has the same property, and at least one vendor's terms address it directly.** Alpaca's Master Market Data Services User Agreement (last updated 19 Oct 2026), §9(i), bars making market data available "to any AI Tool that may retain, train on or use Market Data for its own purposes" or through an MCP-type interface unless expressly permitted. Whether that agreement or the older Brokerage Agreement governs a free-plan account was **not verified**. Design consequence regardless: **raw vendor bars are processed by scripts, never opened by the agent.** The agent sees manifests, hashes, summary statistics, run outputs (trades, equity) and synthetic fixtures. Deny rules on `~/quant-data/raw/**` and `normalized/**` support this; they are a guard-rail, and the real control is that scripts, not the agent, do the reading. This is a user decision (OPEN_DECISIONS D-07) because run outputs are derived from the data and the line needs your judgement and, ideally, a question to the vendor.

---

## 3. Roles — three, not seven

**Verdict on the seven-agent proposal: REJECT as an initial build.** Each extra agent adds a hand-off where detail is lost, and none of the seven boundaries is enforced by Claude Code anyway. Context separation is the real benefit of a subagent; that is worth having in exactly one place — the auditor, who should not inherit the implementer's reasoning.

| Role | Does | Tools | Why separate |
|------|------|-------|--------------|
| **Main session** (researcher + spec writer + implementer) | Source review, draft specs, write code and tests, launch runs via the runner CLI, draft reports | Normal dev tools, sandbox on, deny rules for raw data and secrets | One context keeps spec and code consistent |
| **Auditor subagent** | Reviews a diff or a completed run against the frozen spec; produces a findings memo | `Read, Grep, Glob` only — **no Bash** (Bash is the documented write bypass) | Fresh context, not anchored on the author's reasoning |
| **Evaluator** — *not a Claude agent* | Runs the sealed holdout once from a signed manifest | A Python CLI under a different OS user | Must be outside Claude's reach entirely |

Add later, only on a named trigger:
- *Literature/practitioner researcher* — when source volume makes the main context unwieldy.
- *Data engineer* — when a second vendor is added and reconciliation becomes its own workstream.
- *Reporter* — when reports are produced on a schedule.
- A dedicated Reddit agent is **not** recommended; see DECISION_REVIEW_REPORT §6.

Model choice: do not hard-code a model name in agent files. Use `inherit` or an alias, and record the *resolved* model ID in each audit memo for traceability. Use the highest-effort setting for spec audits and look-ahead reviews; default effort elsewhere.

---

## 4. Engine: custom runner vs. existing frameworks

Requirements, from the specs: 1–3 symbols; 1-minute bars (optionally 1-second or trades around stops); at most a few trades a day; flat overnight; explicit, auditable fill rules (gap-through, same-bar stop/target, entry latency, participation cap); as-traded prices with cents-per-share costs; calendar-aware sessions; deterministic output.

Versions and fill rules below were read from PyPI, GitHub and each project's docs or source on 26 Dec 2026.

| Engine | Latest release / status | Licence | How it resolves stops inside a bar | Fit |
|--------|------------------------|---------|-------------------------------------|-----|
| **Custom loop** | n/a | ours | Whatever the spec says, in ~40 readable lines | **Best**: every fill rule is explicit and testable against fixtures |
| NautilusTrader | 1.231.0 (2 Aug 2026); 2.0 in release-candidate (rc12 on 26 Dec 2026). Very active | LGPL-3.0+ | Splits each bar into synthetic O→H→L→C ticks; "The first visited level determines which order can fill first"; docs say there is no native next-bar-open fill mode | Powerful, heavy; API churn during the 2.0 transition; its bar heuristic is not our spec |
| vectorbt (open source) | 1.2.3 (24 Dec 2026). Active again | Apache-2.0 + Commons Clause | Stop checked first; "If hit before open, returns open"; stop beats target in the same bar | Good for fast sweeps; price-level stops such as a band/VWAP need custom order functions |
| VectorBT PRO | v2026.10.5; paid ($25/month or $500 lifetime), private source | Proprietary | Not examined (docs gated) | Not justified |
| Backtrader | 1.9.78.123 (19 Apr 2023); no commits since | GPLv3+ | Stop gaps fill at the open; same-bar stop/target decided by order-processing order | Unmaintained; avoid for new work |
| backtesting.py | 0.6.6 (22 Jul 2026). Low cadence | AGPL-3.0 | Stop-market fills at the worse of open and stop; warns that same-bar outcomes are "somewhat dubious"; single asset | Fine for a quick look, not for audit |
| zipline-reloaded | 3.2.1 (25 Oct 2026). One maintainer | Apache-2.0 | Triggers tested on the bar **close** only; no intrabar stop | Poor fit |
| QuantConnect LEAN (local) | Continuous builds; CLI 1.0.237 (21 Dec 2026) | Apache-2.0 | Stop-market fills at `min(open, stop)` minus slippage for sells; no fill on the submission bar | Capable; Docker and data plumbing overhead; ties to their ecosystem |
| bt | 1.4.1 (10 Oct 2026) | MIT | No order-level stops | Wrong tool (portfolio rebalancing) |

No engine resolves same-bar stop-versus-target ordering from one-minute data; each applies its own convention. So the convention has to be ours and written in the spec regardless of engine.

**Recommendation: a small custom event loop (roughly 500–800 lines including the fill model), pandas/NumPy + `exchange_calendars`, no framework.** Reasons:
- The hard part of these strategies is the fill model, and every framework hides it behind its own conventions. Auditing someone else's intrabar logic costs more than writing forty lines we fully control.
- The published author code for both strategies is plain pandas loops, so a like-for-like comparison is simplest in the same style.
- Nothing here needs portfolio-scale vectorisation, order-book simulation or live adapters.

**Independent cross-check (optional, recommended once):** rather than a second framework, a second *implementation* — the auditor role (or a fresh session) writes a ~150-line vectorised recomputation of the trade list from the written spec alone, never seeing the main engine. Agreement trade-by-trade is strong evidence the spec is unambiguous. Both videos describe doing exactly this ("independent rebuild", V1 lines 111–113, V2 lines 176–180) and it is the cheapest high-value control available.

Rejected: running VectorBT + Backtrader + NautilusTrader side by side. Three sets of fill semantics produce three answers and no way to say which is right.

---

## 5. Holdout isolation (real controls)

1. **Location.** The sealed window is never downloaded into the research repo. It lives under a different macOS user account (e.g. `quant-eval`), in a directory with mode `700` owned by that user, or on an encrypted disk image/external volume that is unmounted during research.
2. **Acquisition.** The data-pull script takes an explicit `--end-date`. The research user's config pins that date to the day before the sealed window starts. The sealed pull is run by the evaluator account only, at G10.
3. **Evaluator program.** A separate small repo or a tagged, read-only checkout of the runner. Input: a run manifest (spec hash, code commit, data hash, cost model) signed off by the user. It verifies hashes, runs once, writes a report and an entry in an append-only log, and refuses a second run with the same candidate ID.
4. **Belt and braces inside Claude Code** (convenience, not the boundary): `permissions.deny` for `Read(//<abs path to sealed dir>/**)`; `sandbox.filesystem.denyRead` for the same path; sandbox network allow-list limited to the data vendor's API host so an agent cannot pull the sealed dates itself; no vendor API key in the research user's environment — the pull script reads it from the macOS keychain or a file the agent is denied.
5. **The honest weak point.** Data vendors serve the sealed dates to anyone with the API key. The key is therefore the thing to protect. If the agent's shell can read the key, the holdout is only sealed by convention.
6. **What is recorded.** Date/time, manifest hash, operator, outputs hash. A second look requires a new candidate version and is reported as such.

---

## 6. Directory layout (amended from the brief)

Changes from the brief's tree: `experiments/registry.json` becomes an append-only JSONL (a single JSON file gets rewritten, which defeats append-only); raw data is moved out of the repo; `src/features` and `src/portfolio` are dropped until something needs them; `.claude/agents` holds one file.

```text
quant-research/                  # git repo, research user
├── CLAUDE.md                    # <200 lines: conventions, forbidden actions, where things live
├── README.md
├── pyproject.toml
├── uv.lock
├── specs/
│   ├── drafts/
│   └── approved/                # frozen; change = new version file, never edit
├── configs/
│   ├── data_sources.yaml        # vendors, feeds, end-date pin
│   └── runs/                    # run manifests (one file per run)
├── research/
│   ├── source_register.csv
│   ├── evidence_ledger.csv
│   ├── hypothesis_register.yaml
│   └── practitioner_notes/      # user-supplied links/excerpts only
├── src/qr/
│   ├── data/                    # loaders, normalisation, calendar, quality checks
│   ├── engine/                  # event loop, fill model, cost model, sizing
│   ├── strategies/              # one module per approved spec ID
│   ├── metrics/
│   └── cli.py                   # `qr run <manifest>`  — the only way to run
├── tests/
│   ├── fixtures/                # synthetic CSVs + expected trades
│   ├── unit/
│   ├── execution/
│   ├── lookahead/
│   └── data_quality/
├── experiments/
│   ├── registry.jsonl           # append-only trial log
│   └── runs/<run_id>/           # manifest copy, trades, equity, metrics, logs; chmod a-w after write
├── reports/
│   ├── decisions/               # this package lives here
│   ├── replication/
│   ├── robustness/
│   └── audits/
└── .claude/
    ├── settings.json            # deny rules, sandbox config
    ├── agents/auditor.md
    └── skills/                  # run-backtest, register-hypothesis, audit-run

~/quant-data/                    # OUTSIDE the repo, research user
├── raw/<vendor>/<dataset>/      # immutable, hashed, never edited
├── normalized/
└── manifests/

/Users/quant-eval/…              # other OS user: sealed data + evaluator checkout
```

---

## 7. Runner contract

`qr run configs/runs/<id>.yaml` does, in order:
1. Load manifest; reject unknown keys.
2. Verify: spec file hash is in `specs/approved/`; git tree is clean and commit matches; `uv.lock` hash matches; every data file hash matches its data manifest; date range lies inside the allowed (non-sealed) range.
3. Append a `started` line to `registry.jsonl` (so crashed and abandoned runs are counted).
4. Execute deterministically (no wall-clock, no unseeded randomness; stochastic tests take an explicit seed).
5. Write trades (with `decision_ts`, `last_input_ts`, `fill_ts`, fill rule used, ambiguity flags), daily equity, metrics, environment info; make the run directory read-only; append a `finished` line with output hashes.

A manifest contains: strategy ID + spec version/hash; dataset ID + hashes; code commit; lock hash; all parameters; cost and fill model IDs with parameters; start/end; split label (replication/validation); trial family; seed; free-text purpose written **before** the run.

Hooks worth having (as guard-rails, not security): a `PreToolUse` check that blocks edits under `specs/approved/` and `experiments/runs/`; a `PostToolUse` formatter/test trigger. Put the equivalent protection in git too (a pre-commit check and, if hosted, branch protection on `specs/approved/`).

---

## 8. Explicitly out of scope for this phase

No broker SDK in dependencies. No order code. No account connection, paper or live. No MCP server with market or account access. No scheduled jobs. No purchases.
