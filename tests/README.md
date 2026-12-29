# Tests: `tests/`

Every exercise with code has tests. They use small invented data and often compare the result with a calculation done by hand. They need no download, no key and no cloud account. **Do not change a test to make it pass.** If you think a test is wrong, talk about it first.

```bash
python scripts/course.py check 3      # the tests of week 3
python scripts/course.py check 2-1    # the tests of one exercise
pytest tests/test_metrics.py -v       # one file, with the name of every test
```

Before an exercise is filled in, its tests fail with `NotImplementedError`. That is expected. On GitHub, only finished exercises are tested.

| Test file | Exercise | Owner | Week |
|---|---|---|---|
| [`test_ratings.py`](test_ratings.py) | 0-1. Load the ratings and check them | Recommender | 1 |
| [`test_split.py`](test_split.py) | 0-2. Split by date without leaks | Recommender | 2 |
| [`test_popularity.py`](test_popularity.py) | 0-4. Popular products and the first score | Recommender | 2 |
| [`test_products.py`](test_products.py) | 0-1b. Data analysis on one page | AI tools | 2 |
| [`test_metrics.py`](test_metrics.py) | 0-3. Recall@K and NDCG@K | AI tools | 2 |
| [`test_als.py`](test_als.py) | 1-1. ALS matrix factorization | Recommender | 3 |
| [`test_recommend.py`](test_recommend.py) | 1-2. A list for every user | Recommender | 3 |
| [`test_api.py`](test_api.py) | 1-3. Recommendation API | Recommender | 3 |
| [`ai/test_7_1_embedding.py`](ai/test_7_1_embedding.py) | 7-1. Text embeddings of products | AI tools | 3 |
| [`ai/test_7_6_lookup.py`](ai/test_7_6_lookup.py) | 7-6. Product tools | AI tools | 3 |
| [`ai/test_ai_formats.py`](ai/test_ai_formats.py) | 7-6. Product tools | AI tools | 3 |
| [`test_smoke.py`](test_smoke.py) | 1-4. Docker and a deployment check | Together | 4 |
| [`test_kubernetes.py`](test_kubernetes.py) | 1-7. The API on Kubernetes | Together | 4 |
| [`test_two_tower.py`](test_two_tower.py) | 2-1. Two-Tower model | Recommender | 5 |
| [`test_images.py`](test_images.py) | 2-9. Pictures of products | AI tools | 5 |
| [`ai/test_7_2_review_search.py`](ai/test_7_2_review_search.py) | 7-2. Review search | AI tools | 5 |
| [`test_ranker.py`](test_ranker.py) | 3-2. A small ranking model | Recommender | 6 |
| [`ai/test_7_10_reorder_embedding.py`](ai/test_7_10_reorder_embedding.py) | 7-10. Reordering 1: closeness to the taste | Recommender | 6 |
| [`ai/test_7_3_taste.py`](ai/test_7_3_taste.py) | 7-3. Taste text: read and check the reviews | AI tools | 6 |
| [`ai/test_7_4_taste_run.py`](ai/test_7_4_taste_run.py) | 7-4. Taste text: one LLM call per customer | AI tools | 6 |
| [`ai/test_7_11_reorder_llm.py`](ai/test_7_11_reorder_llm.py) | 7-11. Reordering 2: one LLM call | AI tools | 6 |
| [`ai/test_7_12_filters.py`](ai/test_7_12_filters.py) | 7-12. Price and console filters | AI tools | 7 |
| [`ai/test_7_7_agent.py`](ai/test_7_7_agent.py) | 7-7. Reordering 3: an agent that looks up reviews | Together | 7 |
| [`ai/test_7_5_compare.py`](ai/test_7_5_compare.py) | 7-5. Four-way comparison | Together | 7 |
| [`ai/test_s_1_self_check.py`](ai/test_s_1_self_check.py) | S-1. Self-check before the answer is shown | Recommender | 8 |
| [`ai/test_7_8_requests.py`](ai/test_7_8_requests.py) | 7-8. Mistake tests with 30 requests | AI tools | 8 |
| [`ai/test_7_13_assistant.py`](ai/test_7_13_assistant.py) | 7-13. Shopping assistant | Together | 8 |
| [`ai/test_7_9_report.py`](ai/test_7_9_report.py) | 7-9. Report: adopt or hold | Together | 8 |

**Test requests for the assistant** are not here but in `evals/ai/`: [`requests_30.jsonl`](../evals/ai/requests_30.jsonl) starts with a few examples, and [`review_questions_sample.jsonl`](../evals/ai/review_questions_sample.jsonl) belongs to the invented shop.

**Helpers:** [`helpers.py`](helpers.py) makes small invented tables. [`conftest.py`](conftest.py) holds shared settings and skips tests on GitHub that need an unfinished exercise. [`ai/ai_fakes.py`](ai/ai_fakes.py) holds invented products and a scripted LLM. No test calls a real LLM.
