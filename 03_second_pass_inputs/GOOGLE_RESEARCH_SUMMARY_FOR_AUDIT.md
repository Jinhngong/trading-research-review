# Google Research Summary — Provided by User for Independent Audit

The following is the research summary supplied by the user. It is included verbatim in substance so the High-effort review can verify the claims and cited discussions rather than relying on an indirect reference to the original chat.

The most reliable way to build a quant strategy with Claude—based on threads across r/ClaudeCode, r/algotrading, and r/quantfinance—is to treat it as a research engineer and code generator inside a strict pipeline, never as a live trade caller or alpha oracle.

One r/ClaudeCode build allegedly logged 133 hypotheses, 68 backtested variants, 11 paper-traded strategies, and 0 live promotions.

References supplied:
- https://www.reddit.com/r/algotrading/comments/1srt3nl/has_anyone_tried_algo_trading_with_claude_if_yes/
- https://www.reddit.com/r/quantfinance/comments/1u740xl/is_is_possible_to_create_a_quantitative_trading/
- https://www.reddit.com/r/ClaudeCode/comments/1s7zxzj/built_a_claudepowered_quant_research_lab_133/

## 1. Pick the right Claude surface

- Use higher-reasoning models for research specs, challenge assumptions and audit logs before touching capital.
- Use Claude Code (or CLI/MCP) to scaffold data loaders, backtest engines and Git-tracked experiment records rather than one-off chat prompts.
- Check official documentation directly when commands and integrations change; do not rely on stale Reddit snippets.

Additional references supplied:
- https://www.linkedin.com/posts/claude_choosing-the-right-claude-model-activity-7482864857025916928-Wd_I
- https://www.facebook.com/fb-answers/claude-for-trading-reddit-discussions/
- https://claude.com/ja/resources/guides/claude-for-the-financial-industry/product-overview
- https://www.reddit.com/r/ClaudeCode/comments/1vayqmg/been_using_claude_for_months_building_a_trading/

## 2. Separate data, research and execution

- Keep Claude out of the execution loop; deterministic code, broker APIs or bridges should control orders and pre-trade risk limits.
- Freeze datasets locally (e.g. CSV/Parquet) and log append-only experiments/trades.
- Pair conceptual drafting with independent code/math verification; manually validate assumptions such as risk-free rates and time-to-expiry.

Additional references supplied:
- https://www.reddit.com/r/quantfinance/comments/1u740xl/is_is_possible_to_create_a_quantitative_trading/
- https://www.reddit.com/r/algotrading/comments/1srt3nl/has_anyone_tried_algo_trading_with_claude_if_yes/
- https://www.reddit.com/r/ClaudeCode/comments/1s7zxzj/built_a_claudepowered_quant_research_lab_133/
- https://www.facebook.com/fb-answers/claude-for-trading-reddit-discussions/

## 3. Anti-overfitting gates before paper trading

- Audit look-ahead and fill bias, bar-by-bar timestamps, and cutoff rules.
- Consider Deflated Sharpe, out-of-sample validation, CPCV splits, parameter perturbations and regime stress tests, including 2008 and 2022 where applicable.
- A suggestion in the discussions said 50–60+ trades can be a basic sanity check. This must be challenged; it is not a universal statistical power threshold.
- Do not size up based on noisy or overextended LLM conviction scores.

Additional references supplied:
- https://www.reddit.com/r/algotrading/comments/1vsadkf/update_on_the_claude_built_me_a_strategy_post/
- https://www.reddit.com/r/ClaudeAI/comments/1r7yuf2/i_spent_8_months_asking_claude_dumb_questions_now/
- https://www.reddit.com/r/ClaudeCode/comments/1s7zxzj/built_a_claudepowered_quant_research_lab_133/
- https://www.facebook.com/fb-answers/claude-for-trading-reddit-discussions/

## 4. Suggested practitioner workflow

1. Build basic competence in pandas, probability and coding where necessary.
2. Write a falsifiable hypothesis including assets, holding window, economic rationale, costs and failure criteria.
3. Backtest and independently audit the implementation.
4. Forward paper-trade; investigate discrepancies between backtest and paper results.
5. Require hard risk limits and independent approval before any live-capital promotion.

Additional references supplied:
- https://www.reddit.com/r/algotrading/comments/1o6e3ov/lets_build_a_quant_trading_strategy_part_1_ml/
- https://www.reddit.com/r/algotrading/comments/1srt3nl/has_anyone_tried_algo_trading_with_claude_if_yes/
- https://www.reddit.com/r/algotrading/comments/1vsadkf/update_on_the_claude_built_me_a_strategy_post/

The user wants this summary audited, not accepted as established evidence. Check that posts exist, are accessible under current rules, support the quoted claims and are not misrepresented. Distinguish anecdotal build statistics from generally applicable research methodology.
