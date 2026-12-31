# Tests

Every coding exercise comes with its own test suite. Tests run on tiny synthetic fixtures—many with hand-calculated expected outputs—making them useful executable examples to read alongside each guide. No dataset downloads, API keys, or cloud accounts are needed; only exercise 3-7 requires a running local PostgreSQL container.

```bash
python scripts/course.py check 3      # run all tests for week 3
python scripts/course.py check 2-1    # run tests for a single exercise
pytest tests/test_metrics.py -v       # run one file with verbose test names
```

Before you implement an exercise, its tests fail with `NotImplementedError`. That's expected. GitHub Actions CI only executes tests for completed exercises.

Never edit or skip a test just to make it pass. If a test looks wrong, discuss it with your partner first.

| Test file | Exercise | Owner | Week |
|---|---|---|---|
| [`test_ratings.py`](test_ratings.py) | 0-1: Loading the ratings | Recommender | 1 |
| [`test_split.py`](test_split.py) | 0-2: Splitting by time | Recommender | 2 |
| [`test_popularity.py`](test_popularity.py) | 0-4: Popularity baseline | Recommender | 2 |
| [`test_products.py`](test_products.py) | 0-1b: Exploratory data analysis | AI tools | 2 |
| [`test_metrics.py`](test_metrics.py) | 0-3: Recall@K and NDCG@K | AI tools | 2 |
| [`test_als.py`](test_als.py) | 1-1: ALS | Recommender | 3 |
| [`test_recommend.py`](test_recommend.py) | 1-2: Generating recommendations for every user | Recommender | 3 |
| [`test_api.py`](test_api.py) | 1-3: The recommendation API | Recommender | 3 |
| [`ai/test_7_1_embedding.py`](ai/test_7_1_embedding.py) | 7-1: Product text embeddings | AI tools | 3 |
| [`ai/test_7_6_lookup.py`](ai/test_7_6_lookup.py) | 7-6: Product and review lookup tools | AI tools | 3 |
| [`ai/test_ai_formats.py`](ai/test_ai_formats.py) | 7-6: Shared AI formats and validation | AI tools | 3 |
| [`test_smoke.py`](test_smoke.py) | 1-4: Docker and post-deploy smoke test | Together | 4 |
| [`test_kubernetes.py`](test_kubernetes.py) | 1-7: Running the API on Kubernetes | Optional | – |
| [`test_two_tower.py`](test_two_tower.py) | 2-1: Two-Tower retrieval | Recommender | 5 |
| [`test_images.py`](test_images.py) | 2-9: Product image embeddings | AI tools | 5 |
| [`ai/test_7_2_review_search.py`](ai/test_7_2_review_search.py) | 7-2: Review search | AI tools | 5 |
| [`test_ranker.py`](test_ranker.py) | 3-2: Ranking from 100 to 20 | Recommender | 6 |
| [`ai/test_7_10_reorder_embedding.py`](ai/test_7_10_reorder_embedding.py) | 7-10: Reordering 1 — embedding similarity | Recommender | 6 |
| [`test_database.py`](test_database.py) | 3-7: Storing lists in PostgreSQL | Recommender | 6 |
| [`ai/test_7_3_taste.py`](ai/test_7_3_taste.py) | 7-3: Reading and verifying reviews | AI tools | 6 |
| [`ai/test_7_4_taste_run.py`](ai/test_7_4_taste_run.py) | 7-4: Generating taste texts | AI tools | 6 |
| [`ai/test_7_11_reorder_llm.py`](ai/test_7_11_reorder_llm.py) | 7-11: Reordering 2 — single LLM call | AI tools | 6 |
| [`ai/test_7_12_filters.py`](ai/test_7_12_filters.py) | 7-12: Price and console filters | AI tools | 7 |
| [`ai/test_7_7_agent.py`](ai/test_7_7_agent.py) | 7-7: Reordering 3 — the agent | Together | 7 |
| [`ai/test_7_5_compare.py`](ai/test_7_5_compare.py) | 7-5: Four-way comparison | Together | 7 |
| [`ai/test_s_1_self_check.py`](ai/test_s_1_self_check.py) | S-1: Answer self-check | Recommender | 8 |
| [`ai/test_7_8_requests.py`](ai/test_7_8_requests.py) | 7-8: Thirty evaluation requests | AI tools | 8 |
| [`ai/test_7_13_assistant.py`](ai/test_7_13_assistant.py) | 7-13: The shopping assistant | Together | 8 |
| [`ai/test_7_9_report.py`](ai/test_7_9_report.py) | 7-9: Final recommendation report | Together | 8 |

Evaluation prompts for the shopping assistant live in `evals/ai/`: [`requests_30.jsonl`](../evals/ai/requests_30.jsonl) holds starter request examples, and [`review_questions_sample.jsonl`](../evals/ai/review_questions_sample.jsonl) pairs with the sample shop.

[`helpers.py`](helpers.py) constructs small DataFrame fixtures for the tests. [`conftest.py`](conftest.py) holds shared pytest config and, in CI, skips tests that depend on an incomplete exercise. [`ai/ai_fakes.py`](ai/ai_fakes.py) provides synthetic products and a scripted mock LLM so no test ever calls a live API.
