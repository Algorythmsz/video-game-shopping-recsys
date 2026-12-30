# Data formats

We work on two separate parts, and these files are where they meet. If one side isn't ready, the other keeps going with made-up data in the same format (`python scripts/make_sample_data.py`). If you want to change a format, tell the other one first.

IDs are strings. Times are whole milliseconds in UTC. "Before" always means strictly earlier.

| File | Written by | Read by |
|---|---|---|
| `data/processed/products.parquet`, `reviews.parquet`, `image_links.parquet` | `scripts/prepare_data.py` | everybody |
| `artifacts/product_text_vectors.npz` | AI tools, 7-1 | Two-Tower, reordering 1 |
| `artifacts/product_image_vectors.npz` | AI tools, 2-9 | Two-Tower |
| `artifacts/candidates/<period>/<name>.parquet` | recommender, 100 per user | ranking model |
| `artifacts/eval_cases.parquet` | recommender, 3-2 | taste text, comparison |
| `artifacts/candidates_top20.parquet` | recommender, 3-2 | reordering, comparison |
| `artifacts/valid/` | recommender, 3-2 | the same two files for tuning prompts and settings |
| `artifacts/tastes.jsonl` | AI tools, 7-4 | reordering, assistant |
| `artifacts/recommendations.jsonl` | `scripts/export_recommendations.py` | the API, PostgreSQL in 3-7 |
| `results/reordering/<period>/<method>.jsonl` | together, 7-5 | the comparison table |

## Tables

**products**, one row per product: `product_id`, `title`, `description`, `features` (empty text if missing), `categories` (list), `platforms` (list, empty if unknown), `price` (dollars, empty if unknown), `store`.

**reviews**, one row per review: `review_id` (always the same for the same review), `user_id`, `product_id`, `rating`, `title`, `text`, `timestamp_ms`. It holds the reviews of all users for the products above.

**eval_cases**, one row per user: `user_id`, `target_product_id` (the latest product the user liked in the period and had not rated before), `target_time_ms`, `history_end_ms`.

**candidates_top20**, 20 rows per user: `user_id`, `product_id`, `rank` (1 to 20), `score`, `popularity` (number of ratings before `history_end_ms`, 0 for a new product). Nothing the user has rated before.

**vector files**: `product_ids`, `vectors` (one row each, length 1), `model`.

**tastes**, one JSON object per line: `user_id`, `history_end_ms`, `status` (`ok`, `too_few_reviews` or `failed`), `tastes` (a list of `text`, `polarity`, `review_id`, `quote`), `summary`, `model`, `prompt_version`.

**orders**, one JSON object per user, method and run: `user_id`, `method` (`ranking`, `embedding`, `one_call` or `agent`), `shuffle_seed`, `product_ids` (the same 20 in a new order), `reasons`, `fallback`, `seconds`, `calls`, `input_tokens`, `output_tokens`, `usd`.

The PostgreSQL tables from 3-7 are copies for one exercise. No other part reads them, and their columns are in [`schema.sql`](../src/gamerec/schema.sql).

## Keeping the comparison fair

Everybody stops at the same moment. `history_end_ms` is the start of the period, and neither the recommender nor the taste text gets to see anything after it. If the AI saw newer reviews it would win because it knows more, and we'd think it understands better.

The agent can't look up the answer. During the comparison it only sees reviews from before `target_time_ms`, and never the user's own review of the hidden product.

Prompts and settings are tuned on `artifacts/valid/`, and the test runs once. The users in there weren't used to train the ranking model.
