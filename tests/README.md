# Tests

Every exercise with code has tests. They use small made-up data, and in many of them the expected result was worked out by hand, so they're also good examples to read. You don't need a download, a key or a cloud account. Only the tests of 3-7 need something running, a local PostgreSQL in Docker.

```bash
python scripts/course.py check 3      # the tests of week 3
python scripts/course.py check 2-1    # the tests of one exercise
pytest tests/test_metrics.py -v       # one file, with the name of every test
```

Until you fill in an exercise, its tests fail with `NotImplementedError`. That's normal. On GitHub we only test finished exercises.

Please don't change a test to make it pass. If you think a test is wrong, let's talk about it first.

| Test file | Exercise | Who | Week |
|---|---|---|---|
| [`test_ratings.py`](test_ratings.py) | 0-1: Loading the ratings | Recommender | 1 |
| [`test_split.py`](test_split.py) | 0-2: Splitting by time | Recommender | 2 |
| [`test_popularity.py`](test_popularity.py) | 0-4: The popular list | Recommender | 2 |
| [`test_products.py`](test_products.py) | 0-1b: A page about the data | AI tools | 2 |
| [`test_metrics.py`](test_metrics.py) | 0-3: Recall@K and NDCG@K | AI tools | 2 |
| [`test_als.py`](test_als.py) | 1-1: ALS | Recommender | 3 |
| [`test_recommend.py`](test_recommend.py) | 1-2: A list for every user | Recommender | 3 |
| [`test_api.py`](test_api.py) | 1-3: The API | Recommender | 3 |
| [`ai/test_7_1_embedding.py`](ai/test_7_1_embedding.py) | 7-1: Text embeddings of products | AI tools | 3 |
| [`ai/test_7_6_lookup.py`](ai/test_7_6_lookup.py) | 7-6: Tools that look up products and reviews | AI tools | 3 |
| [`ai/test_ai_formats.py`](ai/test_ai_formats.py) | 7-6: Tools that look up products and reviews | AI tools | 3 |
| [`test_smoke.py`](test_smoke.py) | 1-4: Docker, and a check after deploying | Together | 4 |
| [`test_kubernetes.py`](test_kubernetes.py) | 1-7: The same API on Kubernetes | Together | 4 |
| [`test_two_tower.py`](test_two_tower.py) | 2-1: Two-Tower | Recommender | 5 |
| [`test_images.py`](test_images.py) | 2-9: Product pictures | AI tools | 5 |
| [`ai/test_7_2_review_search.py`](ai/test_7_2_review_search.py) | 7-2: Searching reviews | AI tools | 5 |
| [`test_ranker.py`](test_ranker.py) | 3-2: From 100 to 20 | Recommender | 6 |
| [`ai/test_7_10_reorder_embedding.py`](ai/test_7_10_reorder_embedding.py) | 7-10: Reordering 1, closeness to the taste | Recommender | 6 |
| [`test_database.py`](test_database.py) | 3-7: The lists in PostgreSQL | Recommender | 6 |
| [`ai/test_7_3_taste.py`](ai/test_7_3_taste.py) | 7-3: Taste text, reading and checking the reviews | AI tools | 6 |
| [`ai/test_7_4_taste_run.py`](ai/test_7_4_taste_run.py) | 7-4: Taste text, one LLM call per customer | AI tools | 6 |
| [`ai/test_7_11_reorder_llm.py`](ai/test_7_11_reorder_llm.py) | 7-11: Reordering 2, one LLM call | AI tools | 6 |
| [`ai/test_7_12_filters.py`](ai/test_7_12_filters.py) | 7-12: Price and console filters | AI tools | 7 |
| [`ai/test_7_7_agent.py`](ai/test_7_7_agent.py) | 7-7: Reordering 3, the agent | Together | 7 |
| [`ai/test_7_5_compare.py`](ai/test_7_5_compare.py) | 7-5: The four-way comparison | Together | 7 |
| [`ai/test_s_1_self_check.py`](ai/test_s_1_self_check.py) | S-1: Self-check before we show an answer | Recommender | 8 |
| [`ai/test_7_8_requests.py`](ai/test_7_8_requests.py) | 7-8: Thirty requests | AI tools | 8 |
| [`ai/test_7_13_assistant.py`](ai/test_7_13_assistant.py) | 7-13: The shopping assistant | Together | 8 |
| [`ai/test_7_9_report.py`](ai/test_7_9_report.py) | 7-9: Do we switch it on? | Together | 8 |

The test requests for the assistant are in `evals/ai/`. [`requests_30.jsonl`](../evals/ai/requests_30.jsonl) starts with a few examples, and [`review_questions_sample.jsonl`](../evals/ai/review_questions_sample.jsonl) goes with the made-up shop.

[`helpers.py`](helpers.py) makes small tables for the tests. [`conftest.py`](conftest.py) has shared settings and, on GitHub, skips tests that need an unfinished exercise. [`ai/ai_fakes.py`](ai/ai_fakes.py) has made-up products and a scripted LLM, so no test calls a real one.
