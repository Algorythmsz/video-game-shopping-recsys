# Experiment Notes & Findings

CLI scripts produce raw metrics; these documents record the interpretation, diagnostics, and conclusions behind each milestone. The implementing engineer completes the corresponding note, and the reviewer verifies that every conclusion is supported by the recorded numbers. Never paste verbatim review text—summarize in your own words.

| File | Contents | Exercises |
|---|---|---|
| [`01_data.md`](01_data.md) | Dataset integrity checks, EDA findings, and data-quality risks | 0-1, 0-1b |
| [`02_baseline.md`](02_baseline.md) | Popularity baseline metrics overall and segmented by history length | 0-4 |
| [`03_als.md`](03_als.md) | ALS evaluation vs. popularity baseline | 1-2 |
| [`05_candidates.md`](05_candidates.md) | Two-Tower vs. ALS (ID-only, text embeddings, image embeddings) | 2-1, 2-9, 3-6 |
| [`06_ranking.md`](06_ranking.md) | LightGBM ranker vs. raw candidate ordering | 3-2 |
| [`06_database.md`](06_database.md) | PostgreSQL + `pgvector` benchmark vs. in-memory file serving | 3-7 |
| [`ai/search_and_embeddings.md`](ai/search_and_embeddings.md) | Text embedding quality and BM25/vector/hybrid review search benchmarks | 7-1, 7-2 |
| [`ai/taste_check.md`](ai/taste_check.md) | Manual audit verifying review grounding of generated taste texts | 7-3, 7-4 |
| [`ai/comparison.md`](ai/comparison.md) | Pre-registered thresholds and four-way reranking ablation results | 7-5, 7-7, 7-10, 7-11 |
| [`ai/mistake_tests.md`](ai/mistake_tests.md) | 30-request evaluation scores and error taxonomy | 7-8, S-1 |
| [`ai/report.md`](ai/report.md) | Final recommendation: adopt, adopt with conditions, or hold | 7-9 |

Numeric prefixes correspond to the curriculum week.
