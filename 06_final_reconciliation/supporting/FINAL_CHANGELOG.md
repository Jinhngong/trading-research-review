# FINAL_CHANGELOG.md

**Final reconciliation — every substantive change from the High package.** Prepared 26 December 2026.

- The High and Medium files are unchanged. Each row names the High location, what it said, what the final package says instead, why, and the evidence.
- Type: **Error** (High was wrong), **Conflict** (High contradicted itself), **Refine** (right in substance; wording or scope tightened), **Gap** (High missed it or left it unverified), **Withdrawn** (a High recommendation no longer made).
- Origin: **Review** (raised by the reconciliation review and verified here), **Own** (found in this pass), **Both**.
- Evidence labels: DIRECT, AGENT, INFERENCE as defined in `FINAL_RECONCILIATION_REPORT.md` §2.
- Abbreviations for High files: H-SPEC = `HIGH_STRATEGY_SPEC_CORRECTIONS.md`; H-ARCH = `HIGH_ARCHITECTURE_AND_VALIDATION_REVISIONS.md`; H-DATA = `HIGH_DATA_AND_LICENCE_REVIEW.csv`; H-DEC = `HIGH_OPEN_DECISIONS.md`; H-VER = `HIGH_SOURCE_AND_CODE_VERIFICATION.md`; H-AUDIT = `HIGH_SECOND_PASS_AUDIT.md`.
- Final files: REPORT, SPEC, DATA, ARCH, VAL, DEC, CHECK (the `FINAL_` files by their middle word).
- **Revision 1, 27 December 2026.** Section L, at the end, lists the corrections made after a second independent review. Sections A to K are as issued. Rows B1, B3 and B4 are qualified by L1 and L2; the full text is in `FINAL_CORRECTION_ADDENDUM.md`.
- **Revision 2, 27 December 2026.** Section M lists four further corrections after a third review; the full text is in `FINAL_CORRECTION_ADDENDUM_R2.md`. Rows L1, L2 and L6 are qualified by M1 to M3.
- **Revision 3, 27 December 2026.** Section N lists four final corrections after a fourth review; the full text is in `FINAL_CORRECTION_ADDENDUM_R3.md`. Rows L1, M1 and M3 are qualified by N1 to N4.
- **Revision 4, 27 December 2026.** Section O lists four narrow corrections after a fifth review; the full text is in `FINAL_CORRECTION_ADDENDUM_R4.md`. Rows N1 and N3 are qualified by O1, O2 and O4; row M3 by O3.
- **Revision 5, 27 December 2026.** Section P closes two specification gaps after a sixth review; the full text is in `FINAL_CORRECTION_ADDENDUM_R5.md`. Row O3 is qualified by P1 and P2.
- **Revision 6, 27 December 2026.** Section Q gives the rule for Strategy B's two historical windows, the warm-up dates and one correction after a seventh review; the full text is in `FINAL_CORRECTION_ADDENDUM_R6.md`. Rows P1 and P2 are qualified by Q3 and Q5; the open point they left (SPEC §6 item 16) is closed by Q1 and Q2.
- **Revision 7, 27 December 2026.** Section U gives the corrections after an eighth review of three points in revision 6; the full text is in `FINAL_CORRECTION_ADDENDUM_R7.md`. Row Q2 is qualified by U1, row Q1 by U2, and the open point of revision 6 (SPEC §6 item 18) is closed by U3. The letters R, S and T are not used as tags: R and S already name the gates.
- **Revision 8, 27 December 2026.** Section Y gives two corrections after a ninth review; the full text is in `FINAL_CORRECTION_ADDENDUM_R8.md`. Row U3 is qualified by Y1 and row U1 by Y2. The letters V, W and X are not used as tags: they already name settings and a fill-in.
- **Revision 9, 28 December 2026.** Section Z lists the corrections made after an audit of the whole package; the full text, the decision sheet and the gate proposal are in `FINAL_CORRECTION_ADDENDUM_R9.md`. Row Y1 is qualified by Z1. No rule that an earlier review accepted is reversed.
- **Revision 10.1.3, 31 December 2026.** Section AD records the corrections that the audit of specification version 0.6.2 led to; the full text is in `FINAL_CORRECTION_ADDENDUM_R10_1_3.md`. Rows Z2, Z3, Z4 and AA2 are qualified by AD1 to AD3. No trading rule and no decision status changed. Revision 10.1.2 changed `07_synthetic_prototype/` only.
- **Revision 10.1.1, 30 December 2026.** Section AC records two corrections after your review of the published revision 10.1; the full text is in `FINAL_CORRECTION_ADDENDUM_R10_1_1.md`. Row AB1 is qualified by AC1. No trading rule and no decision status changed.
- **Revision 10.1, 29 December 2026.** Section AB records three corrections that building the synthetic prototype showed to be needed; the full text is in `FINAL_CORRECTION_ADDENDUM_R10_1.md`. Row L2 is qualified by AB1. No trading rule and no decision status changed.
- **Revision 10, 28 December 2026.** Section AA records your approvals G-1 and G-2 and the gate structure they put into force; the full text is in `FINAL_CORRECTION_ADDENDUM_R10.md`. Row L4 is qualified by AA2. No trading rule, fixture output or decision status changed. The two-letter tag follows Z and names no setting.

---

## A. Margin and leverage

| # | High | Final | Type · Origin | Why and evidence |
|---|---|---|---|---|
| A1 | H-SPEC: scenario `M-rule-min`, described as a rule-minimum inference | Renamed `M-maint-ref`, "maintenance-only reference ratio" | Refine · Review | The amended rule sets no multiple and no position cap. A trade beyond the ratio creates a deficit to be satisfied; it is not prohibited. Rule 4210(a)(17)–(19), (d)(2), DIRECT |
| A2 | H-DEC H-05: `M-rule-min` recommended as the headline | No multiplier selected. `M-1x` and `M-maint-ref` side by side; nothing called broker-feasible without `M-broker-written` | Withdrawn · Review | Broker, entity, account type and jurisdiction are unknown; a firm may be on either regime until 20 Oct 2027 and may set house rates. Rule 4210(d)(1), DIRECT; SEC order 91 FR 20735, DIRECT passage |
| A3 | Regulation T not read | Read. 50% long, 150% short; computed on the day's combined transactions; no intraday requirement; silent on leveraged funds | Gap · Own | 12 CFR 220.4(c)(1), 220.12, DIRECT passages; rest AGENT |
| A4 | Old regime described loosely | Under the old regime the limit was four times the **previous day's** maintenance excess, with no long/short split. 1.333 for a 3× long fund is stated in the 2009 notice. 3.33× and 1.11× appear in no regulator text | Refine · Own | Regulatory Notice 09-53, DIRECT passage; deleted rule text, AGENT |
| A5 | Short ratios given without conditions | 3.33× holds only where 30% exceeds the $5-a-share floor (above about $16.67). Whether the floor scales for leveraged funds: not found | Gap · Own | Rule 4210(c)(3), DIRECT; interpretation 4210(c)/13, DIRECT passage |
| A6 | Closing the trade the same day not addressed | It does not cancel a deficit | Gap · Own | Rule 4210(d)(2)(B)(iv)b., (C)(ii), DIRECT |
| A7 | Scope for non-US customers not addressed | No residence rule found. The duty follows the carrying member firm (INFERENCE). One broker's FAQ shows it depends on the carrying entity. US figures are not presumed | Gap · Review | Rule 4210(a)(3), AGENT; broker FAQ, DIRECT passage |
| A8 | Short-sale rules mentioned, not read | Locate requirement and the 10% price-test trigger read | Gap · Own | 17 CFR 242.203(b)(1), 242.201(b), DIRECT passages |
| A9 | — | Draft questions for a broker added | Gap · Own | REPORT §4 |

## B. Execution timing and fills

| # | High | Final | Type · Origin | Why and evidence |
|---|---|---|---|---|
| B1 | H-SPEC: `E0` (09:35 open) is the baseline of `A1-exec`. H-ARCH: the 09:35 open is `paper_idealised` and barred from evaluation | `E0` is idealised: an optimistic bound, always reported, never the promotion result. `E1` (09:36 open) is the bar-only headline | Conflict · Review | The first print at or after 09:35:00 can precede an order that depends on the 09:34 close. Timing logic |
| B2 | "Executable" used for bar-based results | With bars only nothing is called executable. Fill classes are `idealised`, `causal_bar_approx`, `quote_based` | Refine · Own | Same |
| B3 | H-SPEC: at the `E1` fill, a trade already through the stop "is rejected and logged". The review asked the same for `E0` and `E1` | **Not adopted.** A pre-submission check on the last completed bar; if a fill still lands beyond the stop the trade stands as an immediate stop-out, flagged and counted | Error · Own | Rejecting on the fill price uses information available only after the fill and removes the worst fills. INFERENCE |
| B4 | Strategy B `-exec`: fill at the open of the bar stamped at the decision time | B has `E0` and `E1` too | Gap · Own | Same defect as B1. Neither High nor the review raised it |
| B5 | `EQ` not named | Quote-based level `EQ` defined, with the data it needs | Refine · Review | SPEC §2.2 |
| B6 | End-of-day exit at the last close less `s` | Labelled `scheduled_exit_approx`; sensitivity at the last bar's open | Refine · Own | The last print cannot be assumed for a market order. INFERENCE |
| B7 | Short-sale restriction days not handled | Flagged sessions; default no short entry; sensitivity | Gap · Own | 17 CFR 242.201 |

## C. Costs

| # | High | Final | Type · Origin | Why and evidence |
|---|---|---|---|---|
| C1 | One all-in `s` plus `s_stop`; formulas partly in prose | One formula per order type; separate `s_in`, `s_out`, `s_stop`; each order pays exactly one or none | Refine · Both | Prevents double counting. SPEC §5 |
| C2 | 1¢ "central", 2¢ "pessimistic" | `S1` and `S2`, provisional stress points; never called expected or realistic | Refine · Review | No independent cost measurement exists in the material |
| C3 | — | Gross, paper cost, `S1`, `S2` and the break-even cost per share shown together in every table | Gap · Review | VAL §5 |
| C4 | Target fill not tied to the cost model | Limit fill at the target pays no spread term and needs a trade through by one tick | Refine · Own | SPEC §5.2 |
| C5 | Impact and regulatory fees unstated | Explicit terms: impact zero at baseline as a labelled assumption; fees zero and flagged until a broker schedule exists | Gap · Own | SPEC §5.1 |
| C6 | H-DEC H-08: Sharpe 0.5 at 1¢ recommended as the threshold | No number fixed. Structure agreed first; numbers after the cost feasibility review | Withdrawn · Review | The hurdle is a preference, and the cost level is unknown |

## D. Strategy A specifications

| # | High | Final | Type · Origin | Why and evidence |
|---|---|---|---|---|
| D1 | Bar source of the opening range not stated | Both notebooks build it from one-minute bars, by row count. Final specs use five one-minute bars by clock time; row counting stays in the notebook specs; native five-minute bars are a reconciliation comparison | Gap · Review | Notebook cells, DIRECT |
| D2 | `A1-paper`, `A1-paper-strict` | Renamed `A1-paper.touch`, `A1-paper.through`; `A2-paper` gets the same pair | Refine · Own | Symmetry; neither is preferred |
| D3 | Status of the notebooks relative to the paper not stated explicitly | Described as later educational implementations on other data: reconciliation targets, not the paper's private code | Refine · Review | Notebook text, DIRECT |
| D4 | H-VER: ORB paper has 23 pages | 18 pages. Pinpoints were correct | Error · Own | PDF metadata and extracted text, DIRECT |
| D5 | Fill-ins listed in prose | Numbered fill-in table F-A1 to F-A11 | Refine · Own | SPEC §1.1 |

## E. Strategy B specifications

| # | High | Final | Type · Origin | Why and evidence |
|---|---|---|---|---|
| E1 | `W-substitute` as default for all specs | It is the public code's behaviour. In paper and executable specs it is a declared implementation assumption; `W-strict` is a pre-declared sensitivity; your choice (H-07) | Refine · Review | The paper states no rule. Paper p.6, DIRECT; Python cell 7, DIRECT |
| E2 | — | The 14 source dates are recorded at every band calculation; no forward-fill in the canonical data layer | Gap · Review | ARCH §6; VAL §3 |
| E3 | `B1-exec`, `B2-exec` with the signal left to H-06 | Written as `.text` and `.code` variants with every other rule common | Refine · Review | SPEC §4.6 |
| E4 | Order of operations in `B1-paper` implicit | Stated as fill-in F-B4: exit check first; no same-direction re-entry at that decision; alternation counted | Gap · Own | Paper pp.9, 13, DIRECT |
| E5 | B0 and B1 share-count rounding inferred | Floor confirmed from the rendered page | Refine · Own | Paper p.10, DIRECT (image) |
| E6 | Paper's slippage study cited as support for the executable fill | Kept as author evidence for SPY only, at the authors' size; says nothing about QQQ or TQQQ | Refine · Own | Paper p.25, DIRECT |

## F. Validation and statistics

| # | High | Final | Type · Origin | Why and evidence |
|---|---|---|---|---|
| F1 | 1,225 sessions presented as the requirement for 80% power | Illustration only, with a range of about 1,100 to 1,370. No sample-size threshold | Refine · Review | Depends on normality, independence and an in-sample gross effect |
| F2 | Minimum effect proposed in the decisions file | Chosen by you, after the cost review, before any confirmatory run; procedure in VAL §8.2 | Refine · Review | — |
| F3 | Runs counted without classes | Five run classes; all counted; counts kept per class | Gap · Review | SPEC §0.1; VAL §8.4 |
| F4 | Agreement of two implementations treated as the replication gate | Necessary, not sufficient | Refine · Review | Shared spec errors survive it |
| F5 | Gates G-1 to G11 in one list | Split into Phase S (synthetic, no data) and Phase R (real data) | Refine · Own | Makes clear what can proceed now. VAL §1 |
| F6 | Fixture for entry through the stop: "rejected" in `-exec` | Fixtures A-3, A-15, A-16 follow B3 | Error · Own | Consequence of B3 |
| F7 | — | Reconciliation step added: one-minute-built against native five-minute opening range | Gap · Review | VAL §4 |
| F8 | — | Data-cleaning policy: rules fixed before any strategy run; none chosen by effect on results | Gap · Own | The authors' own update shows cleaning choices moving results. AUTHOR |

## G. Data and licences

| # | High | Final | Type · Origin | Why and evidence |
|---|---|---|---|---|
| G1 | H-DEC H-03: buy the Kibot set "if you are willing to spend about $145" | **Withdrawn.** No purchase recommended until provenance and bar rules are answered in writing | Withdrawn · Review | Upstream source and trade-condition rules are not published. Vendor pages, DIRECT and AGENT |
| G2 | H-DEC H-03: on a 2016 start "three quarters of the B sample is untested" | About half | Error · Own | May 2007 to Dec 2015 is about 8.7 of 17 years |
| G3 | Alpaca free plan treated as giving consolidated history | Its documentation pages disagree on this; added to the written questions. If not available, no adequate cost-free source is confirmed | Gap · Own | Three documentation pages, DIRECT |
| G4 | FirstRate: "AI permitted" | The permission is in the FAQ; the licence text speaks only of service providers | Refine · Own | Licence and FAQ, AGENT |
| G5 | IQFeed terms "not found" | General DTN terms found (14 Apr 2026): internal use, licences end on termination. The IQFeed subscriber agreement itself is still not public | Refine · Own | AGENT; termination passage DIRECT |
| G6 | Databento: consolidated set starts 30 Jun 2025 | Confirmed for every schema; nothing in its US-equity list starts before 1 May 2018; use rights end on termination | Refine · Own | AGENT; termination clause DIRECT |
| G7 | Massive Developer "misses most of 2016" | Today its rolling window reaches back to about late December 2016; quotes exist only at the $199 tier | Refine · Own | Knowledge-base page, DIRECT passage |
| G8 | Institutional access listed as an option without terms | Published terms: institutions only; academic, non-commercial research. Whether this use qualifies is for the institution | Gap · Review | Terms of use, DIRECT passage. No specific institution was looked up |
| G9 | Bar conventions per vendor not recorded | Kibot, FirstRate and Alpaca all state start-of-bar stamps and omit no-trade minutes | Gap · Own | Vendor pages, DIRECT and AGENT |
| G10 | Vendor questions as a CSV column | Full, paste-ready questions per vendor, including output tiers, second account, retention | Refine · Review | DATA §6 |
| G11 | A single-exchange feed not ruled out explicitly | Stated as inadequate for these strategies | Gap · Own | Vendor documentation gives its share as about 2.5% of volume, DIRECT |

## H. Architecture

| # | High | Final | Type · Origin | Why and evidence |
|---|---|---|---|---|
| H1 | H-DEC H-09: recommended a virtual machine or container holding key, data and runner | A container or local VM controlled by the assistant's own account is **not** a boundary. Minimum: a second standard account passing eight reachability checks. Stronger: a separate machine | Refine · Own | High required "no route from the assistant's environment" but did not say that a same-account container or VM fails that test. Whoever controls the runtime, image file or mounts controls the contents. Claude Code documentation, DIRECT; operating-system reasoning, INFERENCE |
| H2 | Second account described as "lighter and adequate only if…" | Conditions made into a checklist that is a gate (R1) | Refine · Own | ARCH §3.2 |
| H3 | Signed release required | The signature must need your presence; a key held in an agent in the research account does not qualify | Gap · Own | INFERENCE |
| H4 | Manifests and allow-list implied | Runner contract written out: manifest fields, allow-list contents, refusal conditions, single-use windows | Gap · Review | ARCH §5 |
| H5 | Tier O1 included daily returns and the equity curve | O1 is aggregates only. Daily returns and equity curves are O2 until a vendor permits them | Refine · Both | One vendor's agreement counts derived data as market data. Contract §1, DIRECT |
| H6 | Hash-chained log "with external anchor" | Stated limits: tamper-evident back to the anchor, never tamper-proof; nothing protects against the owner | Refine · Review | ARCH §7, §8 |
| H7 | Independent implementer sees "the frozen spec and the fixtures" | Sees spec text and the data contract only, and writes its own fixtures. Never the engine, its outputs, its expected results or the main session's reasoning | Refine · Review | ARCH §4 |
| H8 | — | Table of what each mechanism does and does not do, including Keychain, environment variables and network limits | Gap · Review | ARCH §2 |
| H9 | — | Threat table T1–T6 with what is and is not achievable for a personal project | Gap · Review | ARCH §1, §8 |

## I. Decisions

| # | High | Final | Type · Origin |
|---|---|---|---|
| I1 | Each decision had one recommended option | Each has: what research resolves, what needs you, default, alternatives, dependencies, one exact question, and a labelled provisional planning assumption | Refine · Review |
| I2 | H-02 recommended Alpaca, else Kibot | Alpaca only if its written answer permits; no purchase recommended | Withdrawn · Review |
| I3 | H-05 recommended a headline scenario | None selected | Withdrawn · Review |
| I4 | H-08 recommended numbers | Structure now, numbers later | Withdrawn · Review |
| I5 | H-09 recommended VM or container | Second standard account or separate machine | Refine · Own |
| I6 | H-10 allowed O3 under two licences | O1 until each vendor answers the specific question | Refine · Review |
| I7 | Decisions listed H-01 to H-10 | Same numbering, with an order of consequence and which ones unblock synthetic work | Refine · Own |

## J. What did not change

- Source hierarchy: paper, then authors' code, then authors' later commentary, then independent sources, then anecdote.
- Two target rules for the ORB paper specs; no mirrored stop outside the notebook specs; no minimum stop distance; no fill-bar volume in sizing.
- The SPY absolute-move formula, band anchors, decision clock and sampled stops.
- Separate paper, Python and MATLAB specifications for Strategy B.
- Windows W1 to W4 and the signed freeze.
- No numeric replication tolerance; no universal trade-count rule.
- DSR as a diagnostic, PBO only when selecting, CPCV not used.
- One small custom runner; no framework stack; no agent swarm.
- Reddit: nothing collected; manual reading only if ever.
- No broker connection and no order code in this phase.

## K. Still unverified after three passes

| Item | Status |
|---|---|
| The ORB paper's private code and its original data | Unavailable |
| Sharpe and trade-count conventions in both papers | Unknown |
| TQQQ split dates from the fund sponsor | Relayed only |
| Any broker's actual margin treatment | No broker named or asked |
| Every vendor point listed in DATA §5 | Needs written answers |
| Real trading costs at 09:35 and at the half-hours | No quote data examined |
| Operating-system isolation on your machine | Not tested |
| The sec.gov copy of the SEC order; SEC Rule 15c6-1 | Not read |

## L. Revision 1 — corrections to the 26 December final package

These rows change the final package itself, not the High package. Origin is the second independent review unless marked Own. Each tag matches `FINAL_CORRECTION_ADDENDUM.md`.

| # | Final package, 26 December | Revision 1, 27 December | Type · Origin | Where |
|---|---|---|---|---|
| L1 `[C1]` | `E1` filled at the 09:36 open while its pre-submission check read the 09:35 close | `E1` reads nothing from bar 09:35 and stays at the 09:36 open, valid for a total delay under 60 seconds. One admissibility rule for all bar-based fills. The check on the 09:35 close moves to a new sensitivity level `E2`, filled at the 09:37 open. Strategy B audited: no change needed | Error · Review | SPEC §2.1–§2.3, §4.6; VAL §2, §3, §5; ARCH §6 |
| L2 `[C2]` | A fill beyond the stop closed "in the fill bar", which priced entry and exit off the same opening print | The trade stands and is closed at a later price. Quotes: first eligible quote after the fill plus a declared delay. Bars: next bar's open as the central figure, with an adverse bound shown beside it | Error · Review | SPEC §2.3, §5.2, §5.3; VAL §2, §3, §5, §10 |
| L3 `[C3]` | `R_plan` "> 0 by construction"; the `E0` check "always passes" | `R_plan ≤ 0` sends no order, logged. Positive planned risk holds only for well-formed bars, and the spec no longer relies on it | Refine · Review | SPEC §2.3; VAL §2, §3 |
| L4 `[C4]` | Three different lists of decisions needed before synthetic work (VAL S0, CHECK Stage 1, DEC) | One list. S0: H-06, H-07, H-08 structure. H-09 before the run zone (S6, R1). H-05 not needed in Phase S; needed before R4 | Conflict · Review | VAL §1; CHECK Stages 0, 1, 3, 4; DEC; REPORT §1; SPEC §6; ARCH §9 |
| L5 `[C5]` | Promotion required "a pre-declared number of days", defined nowhere | Removed. Sample length and concentration are disclosed, not thresholded. A numeric condition exists only if you set one under H-08 | Error · Review | VAL §10 |
| L6 `[C1]` | `-exec` files: any missing bar among 09:30–09:35 meant no trade | A missing fill-reference bar provisionally fills at the next bar that exists, flagged. Pending your acceptance | Refine · Own | SPEC §2.3, §6; VAL §2 (A-11) |

Unchanged by revision 1: every strategy rule in the paper and notebook specs, the cost parameters and scenario values, the margin scenarios, the data and licence findings, the statistical methods, the windows, and all ten user decisions.

## M. Revision 2 — further corrections after the third review

The third review accepted C3, C4 and C5 as resolved and accepted `E2` as a Strategy A sensitivity, kept apart from the `E1` headline and counted in the trial ledger. It asked for four more corrections. Each tag matches `FINAL_CORRECTION_ADDENDUM_R2.md`.

| # | Revision 1 | Revision 2 | Type · Origin | Where |
|---|---|---|---|---|
| M1 `[D1]` | Total delay was the sum of feed, processing and transmission delay. The time between a bar arriving and the rule being evaluated was left out | Total delay is defined directly as `order_live_ts − decision_bar_end_ts`, with a four-part breakdown that includes the wait. `order_live_ts` must be strictly earlier than the start of the fill-reference bar. Applied to A `E1`, A `E2` and B `E1` | Error · Review | SPEC §2.1, §2.2, §4.6; VAL §2, §3; ARCH §6 |
| M2 `[D2]` | The exit after a fill beyond the stop had a "central figure" and an "adverse bound"; `λ_stop` was undefined; the text assumed how a stop order behaves | `λ_stop` is the whole time from the entry fill to the closing order being live. The two conditions the figures depend on are stated. Both figures are labelled conditional bar-based scenarios, `SX-next` and `SX-adv`. The favourable figure and the broker-behaviour sentence are withdrawn | Refine · Review | SPEC §2.3, §5.2; VAL §2, §3, §5; ARCH §6 |
| M3 `[D3]` | A missing fill-reference bar filled at the next bar that exists, whatever the reason | Three classes, set by evidence outside the bars: verified halt, verified no-trade minute, data gap. Opening orders expire at the end of the fill-reference minute. A data gap is never priced. Next-bar and reopening fills are sensitivities only | Error · Review | SPEC §2.3, §2.5, §4.6, §6; VAL §1, §2, §3, §5, §8.4; ARCH §6; DATA §2, §6; CHECK 2.8, 5.2 |
| M4 `[D4]` | Promotion required only a positive net result, while VAL §8.2 required a declared minimum effect | The minimum effect is the promotion bar. No other threshold is added. The text says that meeting it on W1 is a consistency condition, not evidence | Conflict · Review | VAL §8.2, §10; DEC H-08; CHECK 5.5; REPORT §1 |
| M5 `[D1]` | `E2` awaited acceptance | Accepted in review; reported apart from the headline; counted in the trial ledger | Refine · Review | SPEC §2.2, §6; VAL §8.4; DEC |

Unchanged by revision 2: every paper and notebook rule, direction, stop, target and sizing, the `E0`, `E1` and `E2` fill references, the cost parameters and grid, the margin scenarios, every vendor and licence finding, the statistical methods, the windows, the gate order, and all ten user decisions.

## N. Revision 3 — final corrections after the fourth review

The fourth review accepted D2 and D4, and the arithmetic of D1. It asked for four more corrections. Each tag matches `FINAL_CORRECTION_ADDENDUM_R3.md`. The tags run `J1` to `J4`: the letters E to I already name entry levels, fill-ins, gap classes, decisions and the impact term.

| # | Revision 2 | Revision 3 | Type · Origin | Where |
|---|---|---|---|---|
| N1 `[J1]` | `E1` and `E2` required the order to be live before the fill-reference bar and then took that bar's open as the fill. A market order live in the intervening minute would execute earlier | `E1` and `E2` (A) and `E1` (B) are defined as next-bar-open proxies: causally admissible reference prices, not estimates of a market order's fill. `EQ` is the only level that models an actual fill. `fill_class` value renamed `next_bar_open_proxy`. `E0` is called an idealised reference, no longer a bound | Error · Review | SPEC §0.1, §2.1, §2.2, §4.6, §5.1, §5.2; VAL §3, §5, §10; ARCH §6; DEC H-04; DATA §2; REPORT §1, issue 2 |
| N2 `[J2]` | F-AX3 expired opening orders at the end of the fill-reference minute, while `SG-reopen` and `SG-nextbar` filled later with no stated lifetime | Both sensitivities are defined as overriding F-AX3 with an extended lifetime. `lifetime_rule` and the extended expiry are recorded in the event ledger and the trial ledger. The result of record is unchanged | Conflict · Review | SPEC §2.5; VAL §2, §3, §5, §8.4; ARCH §6 |
| N3 `[J3]` | Sessions with no recorded return were left out of the return series, with a count | The text states that this is a non-random missing-data problem that can bias the mean and Sharpe. Order of handling: recover from a second licensed source, disclose, test under two extreme-case imputations, and class the evaluation `incomplete` when the unknown outcomes could change the conclusion. Never zero | Refine · Review | VAL §1, §2, §3, §8.1, §8.4, §8.5, §10; SPEC §2.5; ARCH §6; DATA §2; CHECK 5.2 |
| N4 `[J4]` | F-AX3, the no-trade result of record and the treatment of unpriced sessions were listed for acceptance in the addendum only | Each is a numbered pending decision, H-11 to H-13, marked not approved, with its own provisional assumption and question | Refine · Review | DEC; SPEC §2.5, §6; VAL §1; CHECK 4.9, 5.4; REPORT §1 |

Unchanged by revision 3: every paper and notebook rule, direction, stop, target and sizing, every fill reference and timestamp condition, the stop-exit scenarios (D2), the gap classes and every result of record in SPEC §2.5, the promotion bar (D4), the cost parameters and grid, the margin scenarios, every vendor and licence finding, the statistical methods of VAL §8.1 to §8.4, the windows, the gate order and the Phase S prerequisites, and decisions H-01 to H-10.

## O. Revision 4 — narrow corrections after the fifth review

The fifth review accepted J1, J2 and J4. It raised three substantive points and one of wording. Each tag matches `FINAL_CORRECTION_ADDENDUM_R4.md`.

| # | Revision 3 | Revision 4 | Type · Origin | Where |
|---|---|---|---|---|
| O1 `[K1]` | An evaluation with unpriced sessions could be classed `conclusion_unaffected` if two "extreme-case imputations" left the sign and the H-08 comparison unchanged. The same text said the imputations were not bounds | Any session still unpriced after the recovery attempt makes the evaluation `incomplete`, for every metric. The two figures are renamed observed-range scenarios (`OR-low`, `OR-high`), shown as description only. `conclusion_unaffected` is withdrawn. No bound is proposed | Error · Review | VAL §2, §3, §8.5, §10; DEC H-13 |
| O2 `[K2]` | `EQ` was called the only level that models an actual market-order fill | `EQ` and `CM-quote` are a quote-based fill model whose output is a simulated execution estimate. "Observed fill" and "actual execution" are reserved for broker execution records. The model's assumptions on quote freshness, displayed size, partial fills, impact and routing are listed, with what quote data can and cannot establish | Refine · Review | SPEC §2.1, §2.2, §4.6, §5.3; VAL §3, §10; ARCH §6; DATA §2; DEC H-04; REPORT issue 2 |
| O3 `[K3]` | A missing bar while a position was open was left to gate R2 | R2 requires gaps to be explained, not absent, so it does not keep them out. New SPEC §2.6 defines the handling by gap class for Strategy A, Strategy B and the scheduled exit. A data gap is never read as "no stop or target reached"; the session has no recorded return. New pending decision H-14 | Error · Review | SPEC §2.5, §2.6, §6; VAL §1, §2, §3, §5, §8.5; ARCH §6; DATA §2; DEC H-14; CHECK 4.9, 5.2 |
| O4 `[K4]` | Every bar-only result carried "entry and exit prices are bar-open proxies, not fills" | "Prices are bar-based modelled prices, not observed broker executions; `E1` and `E2` entries are next-bar-open proxies." SPEC §5.2 lists the four kinds of bar-based price | Refine · Review | VAL §5; SPEC §5.2 |

Unchanged by revision 4: every paper and notebook rule, direction, stop, target and sizing, every fill reference and timestamp condition (D1), the stop-exit scenarios (D2), the gap classes and every result of record in SPEC §2.5 (D3), the promotion bar (D4), the proxy definition of the bar levels (J1), the sensitivity order lifetimes (J2), decisions H-11 and H-12 (J4), the cost parameters and grid, the margin scenarios, every vendor and licence finding, the statistical methods of VAL §8.1 to §8.4, the windows, the gate order and the Phase S prerequisites, and decisions H-01 to H-10.

## P. Revision 5 — two specification gaps closed after the sixth review

The sixth review accepted K1 to K4 in principle. It asked for two gaps to be closed before the Phase S specifications are frozen. Each tag matches `FINAL_CORRECTION_ADDENDUM_R5.md`.

| # | Revision 4 | Revision 5 | Type · Origin | Where |
|---|---|---|---|---|
| P1 `[P1]` | Strategy B's previous-session close had no rule for a missing or invalid last bar. Noted as open in SPEC §2.6 and §6 item 14 | New SPEC §4.8 (FILL-IN F-B9): the bar is fixed by the exchange calendar, early closes included; seven cases tested in order, each with one outcome; no older close, forward-filled value, post-close bar or adjusted series is ever used; a two-source table; one missing-data rule for paper, code and executable files. New ledger field `pc_status`. New pending decision H-16 | Gap · Review | SPEC §4.1, §4.4, §4.8, §6; VAL §1, §2, §3, §5, §8.5; ARCH §6; DATA §2; DEC H-16; CHECK 4.10, 5.3 |
| P2 `[P2]` | F-A1 and F-B1 recorded a zero-return no-trade day when an opening bar was missing, whatever the cause. Noted as a weakness in SPEC §2.6 and raised inside H-14 | New SPEC §2.7 (F-AX5, F-BX2): the trading rule is unchanged; the record depends on the cause. Verified halt or verified no-trade minute: zero, flagged. Data gap: no return recorded after a recovery attempt, which makes the evaluation incomplete under VAL §8.5. New pending decision H-15; the question is moved out of H-14 | Error · Review | SPEC §1.1, §2.5, §2.6, §2.7, §4.4, §6; VAL §1, §2, §3, §5, §8.1, §8.5; ARCH §6; DATA §2; DEC H-14, H-15; CHECK 4.10, 5.3 |

Unchanged by revision 5: the trading rules F-A1 and F-B1 themselves, every other paper and notebook rule, direction, stop, target and sizing, the band formulas, every fill reference and timestamp condition (D1), the stop-exit scenarios (D2), the gap classes and every result of record in SPEC §2.5 (D3), the promotion bar (D4), the proxy definition of the bar levels (J1), the sensitivity order lifetimes (J2), decisions H-01 to H-13 (H-07 gained one note), the three classes and the incompleteness rule of VAL §8.5 (K1), the quote-based wording (K2), the treatment of a missing bar while a position is open (K3), the general disclaimer (K4), the cost model, the margin scenarios, every vendor and licence finding, the windows, the gate order and the Phase S prerequisites.

---

## Q. Revision 6 — the Strategy B window rules, the warm-up and one correction, after the seventh review

The seventh review accepted the direction of P1 and P2 provisionally. It asked for item 16 of SPEC §6 to be resolved, for each `B2` volatility calculation to be examined separately, for the minimum history to be calculated, and for case 5 of SPEC §4.8 to be reviewed. The paper pages and both public code listings were read again for this pass. Each tag matches `FINAL_CORRECTION_ADDENDUM_R6.md`. The tags are unrelated to fixture `A-Q1`.

| # | Revision 5 | Revision 6 | Type · Origin | Where |
|---|---|---|---|---|
| Q1 `[Q1]` | `W-substitute` was "the 14 most recent sessions that contain the minute". A session with a data gap at that minute does not contain it, so the gap was passed over and an older session used with no record. `W-strict` did not separate a market fact from a data gap either | SPEC §4.5 rewritten (FILL-IN F-B2). Each observation has one status from the calendar, the bars and the gap classes. `W-substitute` passes over verified market facts only. An unknown observation stops the scan; the window is unresolved and the session has no recorded return. `W-strict`: a verified absence gives a flat decision, a data gap an unresolved window. Recovery first. New ledger field `band_window_status` | Error · Review | SPEC §2.7, §4.1, §4.4, §4.5, §6; VAL §1, §2, §3, §5, §8.1, §8.5; ARCH §5.2, §6; DEC H-07; CHECK 1.2 |
| Q2 `[Q2]` | One line said the daily return was last regular close over previous last regular close. F-B5 gave "no trade" for any undefined volatility. The three `B2` calculations had no missing-data rule | New SPEC §4.9 (F-B10). Three calculations kept apart, with the returns and closes each needs. The daily close is the §4.8 close. The same `window_rule` governs it. Undefined by rule: F-B5, no trade. Unknown because of a data gap: no recorded return if a position would be opened; neither F-B5 nor the 4× branch is applied. New fields `vol_window_status`, `vol_window_source_dates` | Gap · Review | SPEC §4.3, §4.4, §4.6, §4.9; VAL §2, §3, §5, §8.5; ARCH §6; DEC H-07 |
| Q3 `[Q3]` | SPEC §4.4 and §4.8 said the code uses the bar stamped 15:59 and marked its behaviour when that bar is absent as NOT VERIFIED. Code files were to apply the §4.8 cases as a fill-in | Read from the code (AGENT, 27 December 2026): the last bar kept on the previous day present in the file, with no calendar; an older row for a missing minute; 4× only on the 15th and 16th days of a file. New SPEC §4.10 (F-BX3): code files stay literal; each session carries `literal_input_status`; a literal figure that passed over an unknown observation is kept for the reconciliation table only and the session counts as unpriced | Error · Own | SPEC §2.7, §4, §4.4, §4.8, §4.10; VAL §3, §8.5; ARCH §6; DEC H-07, H-16 |
| Q4 `[Q4]` | DATA §2 gave the full-sample need as "mid-April 2007 … (14 sessions before May 2007)" | 16 sessions: Monday 9 April 2007 for a first evaluated session of 1 May 2007. 14 sessions serve the paper band only; `B2-paper` needs 15 closes; both code calculations reach `t0 − 16`. Calculation and its two unverified assumptions in DATA §2 | Error · Review | DATA §2; SPEC §4.9, §6 item 17; VAL §2; DEC H-03; CHECK 5.2 |
| Q5 `[Q5]` | SPEC §4.8 case 5 named a verified halt for the whole session and sent every other empty session to the data-gap case, including a whole session of verified no-trade minutes | Case 5 covers any verified mixture of `G-halt` and `G-notrade` over every regular minute: no trading next session, zero. One `G-data` or unclassified minute: no recorded return. The close of `t − 2` is used in neither | Error · Review | SPEC §4.8; VAL §2, §3; DEC H-16 |

**Tightened before issue.** The new sections were read cold by an independent reviewer before this revision was issued. Its findings were checked against the text and these were corrected under the same tags: a declared start of the history (`history_start`) and warm-up sessions outside the evaluated sample; a fixed test order for the window statuses; the one exception for a `B2` session in which no position is opened, stated wherever the rule is stated; the claim about the code's 4× branch limited to absent bars and days; the order of testing in SPEC §4.8 and recovery of an invalid bar; the scope of assertions 15 and 17; three fixture statements that said a change "changes nothing"; B-9 and B-11. The list is in `FINAL_CORRECTION_ADDENDUM_R6.md` §11.

Unchanged by revision 6: every Strategy A rule, the band formulas and position rules of SPEC §4.2, the sizing table of §4.3, the timing and fill rules of §4.6, the gap classes and results of record of §2.5 (D3), §2.6 (K3), the record for a missing opening bar in §2.7 (P2), cases 1 to 4, 6 and 7 of §4.8 and its two-source table (P1), the three classes and the incompleteness rule of VAL §8.5 (K1), the promotion bar (D4), the cost model, the margin scenarios, every vendor and licence finding, and decisions H-01, H-02, H-04 to H-06 and H-08 to H-15. Nothing is approved.

---

## U. Revision 7 — three technical corrections to revision 6, after the eighth review

The eighth review accepted the main result of revision 6 and challenged three points in it: the `B2` volatility window under `W-substitute`, the fate of an open position under `W-strict`, and account equity after an unpriced session. It also asked for the window arithmetic and the code's first days to be verified again from loop bounds and array indices. The SPY paper's text and both public code listings were read again for this pass, and the language documentation was read for the missing-value behaviour. Each tag matches `FINAL_CORRECTION_ADDENDUM_R7.md`.

| # | Revision 6 | Revision 7 | Type · Origin | Where |
|---|---|---|---|---|
| U1 `[U1]` | One parameter, `window_rule`, governed both Strategy B windows. Under `W-substitute` a session with no close on verified evidence was passed over, and the return between the closes on either side of it entered the sample standard deviation as one daily return | The volatility window has its own parameter, `vol_window_rule`, with one registered setting, `V-consecutive`: the 15 calendar sessions before the session, 14 returns, each between two consecutive sessions. A close absent on verified evidence: undefined by rule, no `B2` trade, zero. A data-gap close: unknown, as before. `V-span` and `V-scaled` are listed and not registered. `W-substitute` stays the default for the band window only | Error · Review | SPEC §4.3, §4.4, §4.5, §4.9, §4.10, §6; VAL §1, §2, §3, §5, §6, §8.5; ARCH §6; DEC H-07, H-16, the needed-before table; CHECK 1.2; DATA §2; REPORT §1 |
| U2 `[U2]` | Under `W-strict`, a band undefined by a market fact made the file "flat": an open position was closed. The rule was implied by one word and had no source | Stated as a fill-in of its own (F-B11), with a parameter: `strict_undefined_action`. `exit` is the stated treatment of the `W-strict` sensitivity; `hold` is the alternative and is not registered. Both are assumptions. The result of record is not affected | Gap · Review | SPEC §4.4, §4.5, §6; VAL §1, §2, §3, §5, §8.5; ARCH §6; DEC H-07; CHECK 1.2; REPORT §1 |
| U3 `[U3]` | SPEC §6 item 18 recorded that no rule defines account equity after an unpriced session, and said it blocked only some fixtures at gate S2 | New SPEC §0.3 (F-X1). `equity_status` is `unknown` from the first session with no recorded return to the end of the run. No share count, dollar result or return is formed from a carried, reset or estimated figure. A later session is a zero only if no position would be opened whatever the equity; otherwise `equity_unknown`. A fixed-reference-equity companion (`fre`) is listed and not registered. New decision H-17, needed at S0 | Gap · Own, then review | SPEC §0, §0.3, §2.3, §2.6, §4.3, §4.5, §4.9, §4.10, §6; VAL §1, §2, §3, §7, §8.1, §8.4, §8.5; ARCH §6; DEC H-13, H-17, the rank table, the needed-before table, the settled list; CHECK 1.5, 1.7, Stage 3; DATA §2; REPORT §1 |
| U4 `[U4]` | The counts for the three volatility calculations and the code's first days were stated in words | Verified again from the code lines and set out as an index table for the first 17 days of a file. No count changed. The missing-value behaviour was read in the MATLAB and pandas documentation, with the release of each page. The conditions on the 9 April 2007 start are listed | Clarification · Review | SPEC §4.5, §4.10, §6 item 21; DATA §2; VAL §2; REPORT Issue 5 |

Unchanged by revision 7: every Strategy A trading rule, the band formulas and position rules of SPEC §4.2, the sizing formulas of §4.3, the timing and fill rules of §4.6, the gap classes of §2.5, §2.6 and §2.7, every case of §4.8, the band-window statuses and the two settings of `window_rule` in §4.5, the three volatility calculations and their counts in §4.9, the code-file rule of §4.10, the classes of VAL §8.5, the cost model, the margin scenarios, every vendor and licence finding, the warm-up dates, and decisions H-01 to H-06, H-08 to H-12, H-14 and H-15. Nothing is approved.

An independent read of the revised text, made before issue, found further points. Those that held are corrected in the same files under the same tags; `FINAL_CORRECTION_ADDENDUM_R7.md` §10 lists them.

---

## Y. Revision 8 — code-file equity and one statistical statement, after the ninth review

The ninth review accepted the direction of revision 7 and raised two points. Both listings were read again, directly, for the equity arithmetic and the skip tests. The variance statement of U1 was derived again for simple returns. Each tag matches `FINAL_CORRECTION_ADDENDUM_R8.md`.

| # | Revision 7 | Revision 8 | Type · Origin | Where |
|---|---|---|---|---|
| Y1 `[Y1]` | The code-file part of SPEC §0.3 and rule 7 of §4.10 treated one case: a session after one with unresolved inputs. They said a skipped day "is never written" without saying what the next day then reads in the middle of a file, and said that with finite prices only the days before the first trade are skipped. The two skip tests were named in one table row and not set against each other | Three cases are kept apart: a processed day (row written, the next day reads it), a skipped day (row keeps the starting capital and a missing return, the next day is sized from the starting capital), and a session absent from the file (no row; the next day reads the previous present row and its return and windows pass over the absence). The Python and MATLAB skip tests are stated as different, with the cases in which they disagree. Literal figures are unchanged in every case; outside the reconciliation table each case has a stated treatment (F-B12), which needs its own confirmation under H-17. The claim about finite prices is corrected, and a complete file is defined | Error · Review | SPEC §0.3, §4.4, §4.10, §6 item 18; VAL §2, §3, §8.5; ARCH §6; DEC H-17; REPORT §1; README `[Z7]` |
| Y2 `[Y2]` | SPEC §4.9 said a two-session return has twice the variance, that the expected sample variance is 15/14 of the one-session variance, and that `σd` is about 3.5% too high on average and leverage about 3.4% too low | For simple returns the variance is `2v(1 + m)² + v²` under independence and equal first two moments; twice is its first-order value. The expected sample variance is given exactly, with 15/14 as its first-order ratio. The statements about the expected `σd` and the expected leverage are withdrawn: they were the square root of a ratio of expected variances and its reciprocal, not expected changes | Error · Review | SPEC §4.9 |

Unchanged by revision 8: the recommendation `V-consecutive`, every rule for paper and `-exec` files, the rule of SPEC §0.3 itself, the index table and language table of §4.10, rules 1 to 6 of §4.10, every fixture before B-58 except one clause of B-55, every decision's status, and the gates. Nothing is approved.

An independent read of the revised text, made before issue, found further points. Those that held are corrected in the same files under the same tags; `FINAL_CORRECTION_ADDENDUM_R8.md` §8.1 lists them.

---

## Z. Revision 9 — corrections after an audit of the whole package

Revision 9 was not a response to one review point. The whole active package was read again against the two papers, both ORB notebooks and both Strategy B listings, and the files were checked against each other. No finding prevents a parameterised synthetic prototype. The corrections that could be made without a decision are below, by tag. The findings that need a decision are in `FINAL_USER_DECISIONS.md` (H-18, the F-B12 confirmation, and rows added to other decisions) and in the decision sheet of `FINAL_CORRECTION_ADDENDUM_R9.md` §7.

| # | Revision 8 | Revision 9 | Type · Origin | Where |
|---|---|---|---|---|
| Z1 `[Z1]` | The F-B12 confirmation was named in one row of DEC H-17 only. Every other file said "pending H-17", so a yes to question (a) or (b) read as approving it. VAL §1 listed the fixtures that wait on H-17 as A-44 to A-50 and B-52 to B-56 | F-B12 is a separate confirmation with its own question in DEC, its own items in CHECK (1.8, 1.9) and its own sentence wherever a file says "pending H-17" for it. VAL §1 states what waits on it: the second output of B-63, one clause of B-55, the other-output clause of assertion 21 and two sentences of VAL §8.5, and nothing else. S2 and S5 can pass without them. B-58 to B-62 and the first output of B-63 do not wait on H-17 or F-B12. The H-17 fixture list is completed with B-57 and one clause of B-33 | Gap · Review and own | SPEC §0.3, §4.4, §4.10 rule 7, §6 item 18; VAL §1, §2 (B-55), §3 assertion 21, §8.5; DEC H-17, the rank table, the needed-before table; CHECK 1.7, 1.8, 1.9, 3.3, 3.6, Stage 3; REPORT §1 |
| Z2 `[Z2]` | Strategy A. `P_fill` was used and not defined. The risk-at-stop field left out the entry costs. The `-exec` stop test and the first bar of the target scan were not written. A short-sale restriction had no condition on when it could be known. A zero share count with known equity had no stated result. A halt known at the decision had a row only where the fill-reference bar was missing. No rule covered a bar missing after the entry in a paper file. The notebooks' level arithmetic and equity carriage were not recorded | Each is written down. `P_fill` is the fill reference before costs. The risk field matches the cost model. The restriction counts only if known at the decision. A share count of zero or less sends no order (`no_order_zero_size`). A known halt sends no order whether or not the fill-reference bar exists. Paper files get a provisional by-cause rule (F-AX6), pending the new decision H-18. The notebooks' doubles, their text-against-code difference and their equity loop are recorded. The paper's sentence on capped losses is recorded beside F-A5 and F-A7 as a source limitation; those fill-ins are kept | Gap · Own | SPEC §0.3, §1.1, §1.3, §2.3, §2.5, §2.6, §6 items 22 and 23; VAL A-3, A-8, A-11, A-17, A-42, A-44, A-51 to A-53; ARCH §6; DEC H-18, the settled list |
| Z3 `[Z3]` | Strategy B. `B1-code` was one ID for two listings that differ. SPEC §4.8 said a missing dividend amount left a code file's close undefined, against rule 1 of §4.10. A price exactly on a band with a position held was not recorded by file. The listings' position, lag, order-count and commission lines were not in the register. B paper files had no rule for a bar missing inside the session. The Python page's printed results were not recorded. Nothing said the listings are not shown to be the paper's code | `B1-code` is two files, one for each listing, with nothing chosen between them. A code file keeps the listings' zero for a missing dividend amount and the session is `unresolved`. The effect of equality is stated for each file. The listings' lines are quoted, with what follows from them and two further differences between the listings. Paper files get the provisional by-cause rule (F-BX4), pending H-18. The Python page's figures are recorded as a reference, not a pass mark. The source limitation is stated | Gap and Conflict · Own | SPEC §0.2, §4, §4.1, §4.2, §4.3, §4.4, §4.7, §4.8, §4.10, §6 items 22 and 23; VAL B-6, B-7, B-10, B-30, B-64; DEC H-18, the settled list |
| Z4 `[Z4]` | Statistics. No file defined the annualised return, volatility or Sharpe ratio it reports. The test for the prospective window and the cell of record were not named anywhere. `cap_d` was described as a cap on leverage, and it limits only the planned notional. The causality assertions named prices and volume only. Whether a synthetic run is a trial was not said. The grid was not enumerable. A structural cause of an incomplete `E1` cell was not recorded | The estimators are defined as declared conventions. The H-08 record must name the test, the family and the cell of record before R7. The notional at each fill over equity is recorded. The assertions and the perturbation test cover inputs that are not prices. A synthetic run is not a trial. The cells to be run are listed before R4. A market-wide halt after the decision is recorded as a cause no data source repairs, with its dates NOT VERIFIED | Gap · Own | SPEC §1.3, §3, §4.6, §6 items 8, 24 and 25; VAL §3, §5, §8.1, §8.2, §8.4, §8.5, §9, §10; ARCH §6, §7; DEC H-08, H-13, the settled list; CHECK 5.5 |
| Z5 `[Z5]` | Gates and decisions. VAL §1 said H-11 to H-14 were each a declared parameter with a fixture output under each setting; that held for H-11 only. H-13 was placed before R4 although paper files have needed it since revision 5. CHECK left H-05 and the short-sale rule out of what R4 waits on, had no item for the calendar or the dividend record, and put R5 and R6 behind the H-08 numbers. Seven decisions had no row saying what they block. `hold` had fixture outputs while described as not registered | H-12 gets a named parameter (`notrade_record`) for the three results A-31 already states. H-13 and H-14 are described as specified at their default only. H-13 is needed before R3. CHECK is aligned. Every decision from H-04 on has a row saying what it blocks. `hold` is implemented for its two fixtures and used in no market-data run unless registered. A proposal to divide gate S0 is recorded as a proposal, not in force | Conflict · Own | SPEC §2.5, §4.5, §6; VAL §1; DEC, the needed-before table and H-04 to H-17; CHECK 3.4, 3.5, 4.9, 4.10, 5.2, 5.4, 5.6, items 2.9 and 2.10; REPORT §1 |
| Z6 `[Z6]` | Ledger and manifest. The manifest's field list had no delay parts although SPEC declares them there, and the runner refuses unknown fields. The refusal list omitted the delay boundary. Where `window_rule` and `lifetime_rule` are written was not said. `fill_class` and `stop_exit_ref` lacked values for prices that SPEC §5.2 and §2.5 name. The trial ledger had two different field lists | The manifest lists the delay parts and `λ_stop`; rule-changing settings are in the specification file. The refusal is listed. The two enumerations are completed. ARCH §7 holds the one list of trial-ledger fields and VAL §8.4 refers to it | Conflict · Own | SPEC §2.5, §4.5; VAL §8.4; ARCH §5.2, §5.3, §6, §7 |
| Z7 `[Z7]` | Traceability. The ORB paper's data source was called unknown; it names Interactive Brokers and omits only the bar size. Differences between the paper's text and its Table 2 were not recorded. Several figures were labelled as published or as the paper's own when they are derived. CHECK had no revision 8 note and asked for "the eight `FINAL_` files". Nine provisional assumptions lacked the words "Not approved" | Each is corrected or labelled. No rule changes | Refine · Own | SPEC §0, §1.4, §1.5, §2.2, §2.4, §3, §4.4, §4.6, §4.7; VAL A-10, §8.3, §8.5; ARCH header; DEC PA-1 to PA-10; CHECK header, 0.1; REPORT issues 4 and 5; README |

Unchanged by revision 9: every rule an earlier review accepted; the recommendation `V-consecutive`; the rule of SPEC §0.3; the three-case equity text and rules 1 to 7 of §4.10 apart from the two input-list additions in rule 2 under Z3 and the F-B12 sentence in rule 7 under Z1; every fixture output before A-51 and B-64 except the clauses named above; the gate table of VAL §1; every decision's status. Nothing is approved.

## AA. Revision 10 — two approvals recorded, and the gate structure they put into force

Revision 10 is not a correction. On 28 December 2026 you answered the two questions of `FINAL_CORRECTION_ADDENDUM_R9.md` §7.0. The files that described gate S0, or said that nothing was approved or started, were brought into line with those answers. Each tag matches `FINAL_CORRECTION_ADDENDUM_R10.md`.

| # | Revision 9 | Revision 10 | Type · Origin | Where |
|---|---|---|---|---|
| AA1 `[AA1]` | No approval of any kind was on record. DEC said nothing in it was approved. CHECK said nothing on its list had been started and that Stage 3 was not authorised | G-1 and G-2 are recorded word for word, with the four conditions you attached. G-1 authorises synthetic-only project development. No H-numbered decision is answered and the F-B12 confirmation is not given. A dated record and the configuration register are written in `07_synthetic_prototype/`. You reviewed the register the same day, and gate S0 is passed. When revision 10 was issued no project code had been written | Decision · You | DEC head and "Approvals on record"; VAL §1 (S0 row, status bullet); CHECK head, items 1.10 to 1.12, 3.4, 3.5; REPORT §1 |
| AA2 `[AA2]` | S0 was "Specification decisions recorded" and held S1 to S5 behind H-06, H-07, H-17 and the H-08 structure. The division of S0 was a proposal and not in force | S0 is "Prototype configuration recorded": G-1, G-2 and the configuration register, reviewed by you. New gates F0 ("Decisions recorded") and F1 ("Research specification frozen") stand before R3; the `-exec` files are frozen in a second step before R4. The answers S0 used to need are needed at F0, with H-13, H-15, H-16, H-18 and the F-B12 confirmation. Six controls on Phase S are written into VAL §1. S1 to S6 and R0 to R11 are otherwise as they were | Decision · You | VAL §1; DEC rank 17, the needed-before table, H-06, H-07, H-08, H-17; CHECK Stage 1, items 1.5, 3.1, 3.12, 5.3, 5.4; SPEC §6; REPORT §1 |

Unchanged by revision 10: every trading rule; every fixture row and assertion; the status, question and recommended default of H-01 to H-18; the F-B12 confirmation, which is still not given; gates S1 to S6 and R0 to R11 apart from the two "Requires" clauses on R3 and R4; `FINAL_ARCHITECTURE_AND_THREAT_MODEL.md` and `FINAL_DATA_AND_LICENCE_DECISION.md`, which were not edited. G-1 and G-2 are the approvals of `FINAL_CORRECTION_ADDENDUM_R9.md` §7.0; they are not the High package's gates "G-1 to G11" of row F5.

## AB. Revision 10.1 — three corrections after the prototype was built

Revision 10.1 answers a review of the synthetic prototype. It corrects the text where building the prototype showed a conflict or a gap. It settles none of the open points. Each tag matches `FINAL_CORRECTION_ADDENDUM_R10_1.md`.

| # | Revision 10 | Revision 10.1 | Type · Origin | Where |
|---|---|---|---|---|
| AB1 `[AB1]` | SPEC §2.6 priced a scheduled exit in the entry's own bar when nothing traded afterwards, and VAL §3, assertion 7, forbade it. Neither text named the other. Two further cases under an extended order lifetime broke the same assertion, and one of them, a signal exit in a Strategy B paper file, had not been noticed. Five more conflicts found while building were recorded in folder 07 only. Three more were found during this review: a halt that begins inside the last minute, the end of a halt used before its notice, and an adverse scenario that can be the entry's own print | The conflict is written into both passages. Assertion 7 lets through three cases, 7a to 7c, each under exact conditions, provisionally and without approval. A test of those cases and of the cases next to them is added. DEC lists the ten open points, with the built reading, the alternative and the gate | Correct · Review and own | VAL §1, §3; SPEC §2.3, §2.5, §2.6; DEC "Points found while the prototype was built" and the needed-before table; CHECK 1.13 |
| AB2 `[AB2]` | `M-paper` stood in the table of margin scenarios of the `-exec` files, and the configuration register called it a defined alternative | It is a source figure, fixed in the paper files that have a cap. It is not an alternative within H-05 | Correct · Review | SPEC §3; DEC H-05 |
| AB3 `[AB3]` | Five figures were required in reports and had no formula. "Suspect prints" had no rule that says what one is | VAL §8.1 names the five figures, and the choices that the breakdowns of §7 leave open, and says that each is defined there before the first run that reports it. VAL §5 says the same of suspect prints. None is defined yet | Gap · Review and own | VAL §5, §8.1 |

Unchanged by revision 10.1: every trading rule; every fixture row of VAL §2; assertions 1 to 6 and 8 to 21; the status, question and recommended default of H-01 to H-18; the F-B12 confirmation, which is still not given; the gate tables. `FINAL_ARCHITECTURE_AND_THREAT_MODEL.md` and `FINAL_DATA_AND_LICENCE_DECISION.md` were not edited.

## AC. Revision 10.1.1 — two corrections after the published revision 10.1 was reviewed

Revision 10.1.1 settles none of the open points. Each tag matches `FINAL_CORRECTION_ADDENDUM_R10_1_1.md`.

| # | Revision 10.1 | Revision 10.1.1 | Type · Origin | Where |
|---|---|---|---|---|
| AC1 `[AC1]` | VAL §3 said that in cases 7b and 7c the exit's price is observed after the entry's. A one-minute bar does not say how many trades it held, so its open and its close can be one print. SPEC §4.6 said that no B trade enters and exits on one print, which cases 7a and 7b of an `-exec` file do not bear out. The condition of Strategy A on the stop and the target stood in full under 7a only, and SPEC and DEC did not name it | VAL, SPEC and DEC say what a bar cannot show, and that no case is evidence of two prints. SPEC §4.6 names the two cases. The condition stands in full under 7b as well, and SPEC and DEC name it. The list of tests names the cases next to it. Cases 7a to 7c stay provisional and not approved | Correct · Review | VAL §3; SPEC §2.5, §2.6, §4.6; DEC "Points found while the prototype was built" |
| AC2 `[AC2]` | The addendum of revision 10.1, section 5, said that the revision had not been pushed. It was pushed the same day | A dated note in that section gives the commit. The file as first published is in the snapshot | Correct · Review | `FINAL_CORRECTION_ADDENDUM_R10_1.md` §5 |

Unchanged by revision 10.1.1: every trading rule; every fixture row of VAL §2; the wording of assertions 1 to 21; the built reading, the alternatives and the gate of all ten open points; the status, question and recommended default of H-01 to H-18; the F-B12 confirmation, which is still not given; the gate tables. `FINAL_PREIMPLEMENTATION_CHECKLIST.md`, `FINAL_ARCHITECTURE_AND_THREAT_MODEL.md` and `FINAL_DATA_AND_LICENCE_DECISION.md` were not edited.

## AD. Revision 10.1.3 — the corrections of the audit of specification version 0.6.2

The audit is in `08_independent_audit_v0.6.2/S1_AUDIT_REPORT.md`. Its section C lists 22 corrections, and you asked for them on 31 December 2026. They are made in one batch. The numbers below are those of that list. Revision 10.1.3 settles none of the open points. Each tag matches `FINAL_CORRECTION_ADDENDUM_R10_1_3.md`.

| # | Revision 10.1.1 | Revision 10.1.3 | Type · Origin | Where |
|---|---|---|---|---|
| AD1 `[AD1]` (1 to 9) | The register said that the SPY paper does not cover a price above the band and below VWAP. It gave no unit for the paper's trade counts. It had the March 2020 halt times as not verified. It did not use the ORB paper's figures on losses beyond the stop, called every figure in the SPY paper's answers another sample, and did not say that the free second source misses the first window. It called 0.13 gross, and did not say that the 2025 notebook's risk-free rate is 0 | Each statement is replaced by the evidence, with its page or source and its limit. Figure 5(b) of the SPY paper shows the case, with no new order. A third reading is named, unregistered and not built. The 12 March 2020 halt leaves the `E1` order of Strategy A without a price, unless that day's first candle was flat | Error and Gap · Own (audit) | SPEC §1.1, §1.3, §4.2, §4.4, §4.7, §6; VAL §8.1, §8.3, §8.5; DEC H-02, H-03, H-06, H-13, H-15, "Not decisions"; DATA §2, §3.2; CHECK 2.10; folder 07 |
| AD2 `[AD2]` (10 to 18) | As-traded prices, the fill price of the Strategy B paper files and both short-sale rules carried no label as this project's own choices. The half-hour stop was stated as a fact. The 2025 notebook's published results, the notebooks' samples and the 2026 notebook's second mode were missing | F-A12, F-AX7, F-B13, F-B14 and F-BX5 label the choices. The stop is called the best-supported reading, with its evidence. The missing facts are in. A new question, `SSR`, is put to you | Gap and Refine · Own (audit) | SPEC §0, §1.1 to §1.5, §2.3, §4.1, §4.4, §4.6, §6; VAL §1, §4; DEC; CHECK 1.13, 4.7; folder 07 |
| AD3 `[AD3]` (19 to 21) | H-11 and H-12 were asked after three files that carry them had been frozen and run. The reporting list held up F1 and R4 for reports that VAL did not ask for there. The list of artefacts of R2 left out the calendar, the splits and the dividends, and the treatment of a gap never explained could be read in two ways | H-11 and H-12 are asked at F0 for `B0-paper`, `B1-paper` and `B2-paper`. VAL says when a definition and when a report is needed. The R2 list is complete. The gap is a question to you, `R2-GAP` | Conflict and Gap · Own (audit) | VAL §1; SPEC §2.5, §6; DEC, "When each decision is needed", H-11, H-12 and the points after H-18; CHECK 1.5, 1.14, 4.9, 5.2; folder 07 |
| AD4 (22) | The engine took a list of entry levels that it does not implement, and would have run the level `EQ` with the prices of `E1` | The engine stops, as the second program did. No file had such a list | Error · Own (audit) | Folder 07 only |

Unchanged by revision 10.1.3: every trading rule; every fixture row of VAL §2; the wording of assertions 1 to 21; the built reading and the other reading of all ten open points; the status, question and recommended default of H-01 to H-18; the F-B12 confirmation, which is still not given; every gate row of VAL §1 except F0, F1 and R2. `FINAL_ARCHITECTURE_AND_THREAT_MODEL.md` was not edited.
