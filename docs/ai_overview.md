# AI Track Overview

The traditional recommender predicts *what* a user is likely to buy, but not *why*. The AI track extracts explicit preferences from historical reviews, uses them to rerank the recommender's top 20 candidates, and measures whether the quality lift justifies the added latency and LLM cost.

Because the recommender narrows 26,000 products down to 20, the AI layer cannot recover an item that failed to make the top 20—its job is to surface the strongest matches to the top of that list.

Throughout the project, **taste text** refers to a structured, quote-backed summary of a user's likes and dislikes generated once offline by an LLM. Taste extraction is a single offline batch job, not an agent. The only agentic components are **Reordering 3** and the **shopping assistant**, where the LLM dynamically chooses which tools to invoke.

## Four-Way Reranking Ablation

| Method | Mechanism | LLM Calls / User |
|---|---|---|
| Ranking | Baseline order from the LightGBM ranker | 0 |
| Reordering 1 | Cosine similarity between product embeddings and taste embeddings | 0 (uses precomputed taste text) |
| Reordering 2 | Single LLM call scoring all 20 candidates against the taste text | 1 |
| Reordering 3 | Tool-calling agent that searches product reviews before deciding | ~2–6 |

Each tier adds latency and cost, so every method is benchmarked against the cheaper tiers above it. If a single LLM call matches the agent's accuracy, the extra complexity of an agent is not justified.

## Exercises

| Week | Exercise | Track | Est. Time |
|---|---|---|---|
| 3 | [7-1: Text embeddings](ai_7-1_text_embeddings.md) | AI tools | 3 h |
| 3 | [7-6: Product lookup tools](ai_7-6_product_tools.md) | AI tools | 4 h |
| 5 | [7-2: Review search](ai_7-2_review_search.md) | AI tools | 4 h |
| 6 | [7-3 & 7-4: Taste text](ai_7-3_taste_text.md) | AI tools | 4.5 h |
| 6 | [7-10: Reordering 1](ai_7-10_reorder_embedding.md) | Recommender | 1 h |
| 6 | [7-11: Reordering 2](ai_7-11_reorder_one_call.md) | AI tools | 2.5 h |
| 7 | [7-7: Reordering 3 (agent)](ai_7-7_agent.md) | Joint | 3.5 h |
| 7 | [7-5: Four-way comparison](ai_7-5_comparison.md) | Joint | 2 h |
| 7 | [7-12: Price & console filters](ai_7-12_filters.md) | AI tools | 2 h |
| 8 | [S-1: Answer self-check](ai_s-1_self_check.md) | Recommender | 1.5 h |
| 8 | [7-13: Shopping assistant](ai_7-13_assistant.md) | Joint | 3 h |
| 8 | [7-8: 30-request evaluation](ai_7-8_mistake_tests.md) | AI tools | 2 h |
| 8 | [7-9: Final report](ai_7-9_report.md) | Joint | 3 h |

For joint exercises, pair-program and alternate roles at each `TODO`.

## If something isn't ready yet

Every script supports standalone development without waiting on upstream artifacts or live APIs:

| Dependency | Fallback Mode |
|---|---|
| Products, reviews, top-20 candidates | Prefix commands with `GAMEREC_HOME=sample` to use synthetic sample data |
| Embedding model | Run `python scripts/ai_embed.py products --hash` for deterministic word-hash vectors |
| LLM API key / budget | Pass `--fake` to CLI scripts (automated unit tests never call a live LLM) |
| Taste texts for 7-10 | Provided directly by test fixtures |
| Deployed API for 7-13 | Omit `--api` to read exported candidate files directly |

Outputs produced with `--hash`, `--fake`, or `GAMEREC_HOME=sample` verify pipeline execution only and must not be logged as experimental findings.

## Experimental Fairness

- **Matched cutoffs**: Both the ranking model and taste-text extraction stop at `history_end_ms`.
- **Leakage prevention**: `visible_reviews` (exercise 7-6) blocks reviews posted at or after `target_time_ms`. Post-hoc 2023 aggregates (`average_rating`, `rating_number`, `bought_together`, `helpful_vote`) are stripped so the LLM cannot infer future popularity.
- **Single-shot test evaluation**: Tune prompts and settings on `--period valid` only; execute `--period test` once.

Finding minimal or zero lift from LLM reranking is a legitimate result—many users have sparse review histories, and documenting a negative finding rigorously is part of the experiment.

## API Key & Cost Budget

```bash
uv pip install -r requirements-ai.txt -c constraints.txt
export ANTHROPIC_API_KEY=...        # never commit
export GAMEREC_LLM=claude-haiku-5-5 # default model
```

Using the default small model, estimated cost is ~$0.0005/user for Reordering 2 and ~$0.002/user for the agent—keeping a 300-user run under $1. Validate actual spend on 5 users first before scaling up. Keep the model fixed throughout the baseline comparison; testing a larger model changes cost and quality simultaneously and should be logged as a separate experiment.

When running without `--fake`, review excerpts are transmitted to the LLM provider. Never send fields beyond what the scripts select, and never commit raw review text to Git, issues, or screenshots.

## Validation Status

All AI modules are currently verified against synthetic sample data, `--hash` embeddings, and `--fake` LLM stubs. End-to-end prompt tuning on the real Amazon dataset, E5 embeddings, and live Claude calls takes place in Weeks 6–7.
