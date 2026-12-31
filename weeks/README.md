# The eight weeks

There's one guide per week. It says what the week is about, what we have to decide, what each of us builds, and when we're done. Start with [week 1](week1.md).

The numbers below are the exercises, and they link to their guides.

| Week | Dates | Recommender | AI tools | Together | Hours |
|---|---|---|---|---|---|
| [1: How does a recommender work?](week1.md) | Jan 4 to Jan 10 | [0-1](../docs/0-1_ratings.md) | – | – | 12 / 12 |
| [2: How do we know a recommendation is good?](week2.md) | Jan 11 to Jan 17 | [0-2](../docs/0-2_split.md), [0-4](../docs/0-4_popularity.md) | [0-1b](../docs/0-1b_data_analysis.md), [0-3](../docs/0-3_metrics.md) | – | 11.5 / 8.5 |
| [3: A first model, and an API around it](week3.md) | Jan 18 to Jan 24 | [1-1](../docs/1-1_als.md), [1-2](../docs/1-2_lists_for_everyone.md), [1-3](../docs/1-3_api.md) | [7-1](../docs/ai_7-1_text_embeddings.md), [7-6](../docs/ai_7-6_product_tools.md) | – | 14.5 / 11.5 |
| [4: Putting it online](week4.md) | Jan 25 to Jan 31 | – | – | [1-4](../docs/1-4_docker.md), [1-5](../docs/1-5_cloud_run.md), [1-7](../docs/1-7_kubernetes.md) | 15 / 15 |
| [5: A neural model, and searching the reviews](week5.md) | Feb 1 to Feb 7 | [2-1](../docs/2-1_two_tower.md), [3-6](../docs/3-6_switch_the_service.md) | [2-9](../docs/2-9_images.md), [7-2](../docs/ai_7-2_review_search.md) | – | 12.5 / 10.5 |
| [6: From what people bought to why they liked it](week6.md) | Feb 8 to Feb 14 | [3-2](../docs/3-2_ranking.md), [7-10](../docs/ai_7-10_reorder_embedding.md), [3-7](../docs/3-7_postgres.md) | [7-3](../docs/ai_7-3_taste_text.md), [7-4](../docs/ai_7-3_taste_text.md), [7-11](../docs/ai_7-11_reorder_one_call.md) | – | 13.5 / 11.5 |
| [7: Is the agent worth it?](week7.md) | Feb 15 to Feb 21 | – | [7-12](../docs/ai_7-12_filters.md) | [7-7](../docs/ai_7-7_agent.md), [7-5](../docs/ai_7-5_comparison.md) | 10 / 12 |
| [8: The assistant, the report and the demo](week8.md) | Feb 22 to Feb 28 | [S-1](../docs/ai_s-1_self_check.md) | [7-8](../docs/ai_7-8_mistake_tests.md) | [6-1](../docs/6-1_readme_and_demo.md), [7-13](../docs/ai_7-13_assistant.md), [7-9](../docs/ai_7-9_report.md) | 13.5 / 13 |

The hours include studying, meetings, and reading and testing each other's code. In total that's 102.5 hours for the recommender side and 94 for the AI side.

## If we fall behind

The product pictures (2-9) go first, then the Kubernetes lab (1-7), then the database exercise (3-7). Nothing later depends on them. We also stop at three model experiments a week. If a result is bad after that, we write a paragraph about what we think happened and move on.

The evaluation in week 2, the deployment in week 4 and the comparison in week 7 have to stay. Without them there's not much left to show.

If we're ahead, there's a list of [things for later](../README.md#later). Or we just take the time off, some week will need it.

## Where are we?

```bash
python scripts/course.py             # which exercises are filled in
python scripts/course.py check 3     # tests for week 3
```

The GitHub milestones and issues were made from `course.json` with `python scripts/course.py issues --repo <owner>/<name> --start 2027-01-04`. Add `--dry-run` to only see what it would create.
