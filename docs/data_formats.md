# Data Formats & Contracts

The recommender and AI tracks communicate strictly through the versioned file schemas below. When an upstream artifact is not yet available, either track can proceed independently using synthetic sample data (`python scripts/make_sample_data.py`). Any schema change requires agreement from both tracks.

**Conventions**: All IDs are strings. All timestamps are integer milliseconds in UTC. Temporal cutoffs ("before") are strictly exclusive (`<`).

## Artifact Map

| Path | Producer | Consumers |
|---|---|---|
| `data/processed/products.parquet`, `reviews.parquet`, `image_links.parquet` | `scripts/prepare_data.py` | Both tracks |
| `artifacts/product_text_vectors.npz` | AI tools (7-1) | Two-Tower, Reordering 1 |
| `artifacts/product_image_vectors.npz` | AI tools (2-9) | Two-Tower |
| `artifacts/candidates/<period>/<name>.parquet` | Recommender (100/user) | LightGBM ranker |
| `artifacts/eval_cases.parquet` | Recommender (3-2) | Taste text, comparison |
| `artifacts/candidates_top20.parquet` | Recommender (3-2) | Reranking methods, comparison |
| `artifacts/valid/` | Recommender (3-2) | Validation copies of the two files above for prompt/setting tuning |
| `artifacts/tastes.jsonl` | AI tools (7-4) | Reranking methods, shopping assistant |
| `artifacts/recommendations.jsonl` | `scripts/export_recommendations.py` | Recommendation API, PostgreSQL (3-7) |
| `results/reordering/<period>/<method>.jsonl` | Joint (7-5) | Four-way comparison table |

## Schemas

- **`products`** (one row per product): `product_id`, `title`, `description`, `features` (empty string if missing), `categories` (`list[str]`), `platforms` (`list[str]`, empty if unknown), `price` (USD float, null if unknown), `store`.
- **`reviews`** (one row per review): `review_id` (deterministic per review), `user_id`, `product_id`, `rating`, `title`, `text`, `timestamp_ms`. Includes all users' reviews for products in the catalog.
- **`eval_cases`** (one row per user): `user_id`, `target_product_id` (most recent liked product in the period not previously rated by the user), `target_time_ms`, `history_end_ms`.
- **`candidates_top20`** (20 rows per user): `user_id`, `product_id`, `rank` (1–20), `score`, `popularity` (rating count strictly before `history_end_ms`; 0 for unseen products). Excludes items the user has already rated.
- **Embedding archives (`.npz`)**: `product_ids`, `vectors` (L2-normalized unit rows), `model`.
- **`tastes.jsonl`** (one JSON object per line): `user_id`, `history_end_ms`, `status` (`ok`, `too_few_reviews`, or `failed`), `tastes` (list of `{text, polarity, review_id, quote}`), `summary`, `model`, `prompt_version`.
- **Reranking outputs (`results/reordering/...`)** (one JSON object per user/method/run): `user_id`, `method` (`ranking`, `embedding`, `one_call`, or `agent`), `shuffle_seed`, `product_ids` (reordered 20 IDs), `reasons`, `fallback`, `seconds`, `calls`, `input_tokens`, `output_tokens`, `usd`.

The PostgreSQL tables in [exercise 3-7](3-7_postgres.md) mirror these artifacts for benchmarking only and are defined in [`schema.sql`](../src/gamerec/schema.sql).

## Fairness & Leakage Rules

1. **Shared history cutoff**: Both the recommender and taste-text generation stop at `history_end_ms` (the start of the evaluation period), ensuring neither side has access to newer interactions.
2. **Review visibility gating**: During evaluation, the agent can only read reviews posted strictly before `target_time_ms`, and never the target user's own review of the held-out item.
3. **Validation/test separation**: All prompt and hyperparameter tuning happens on `artifacts/valid/`, which contains only users not used to train the ranking model. The test split is evaluated once. It is separated by time, not by user, so some test users may also have been used to train the ranking model.
