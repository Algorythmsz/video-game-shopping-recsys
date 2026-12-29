# The eight weeks

One guide per week. Each has the same four parts: study and decide, build, check each other, done when. Start with [week 1](week1.md).

| Week | Dates | Recommender developer | AI tools developer | Together | Hours |
|---|---|---|---|---|---|
| [1. Understand the whole path first](week1.md) | Jan 4 to Jan 10 | [0-1](../docs/0-1_ratings.md) | – | – | 12 / 12 |
| [2. Data, a fair test and the first score](week2.md) | Jan 11 to Jan 17 | [0-2](../docs/0-2_split.md), [0-4](../docs/0-4_popularity.md) | [0-1b](../docs/0-1b_data_analysis.md), [0-3](../docs/0-3_metrics.md) | – | 11.5 / 8.5 |
| [3. First model and API](week3.md) | Jan 18 to Jan 24 | [1-1](../docs/1-1_als.md), [1-2](../docs/1-2_lists_for_everyone.md), [1-3](../docs/1-3_api.md) | [7-1](../docs/ai_7-1_text_embeddings.md), [7-6](../docs/ai_7-6_product_tools.md) | – | 14.5 / 11.5 |
| [4. Online: Docker, Cloud Run and Kubernetes](week4.md) | Jan 25 to Jan 31 | – | – | [1-4](../docs/1-4_docker.md), [1-5](../docs/1-5_cloud_run.md), [1-7](../docs/1-7_kubernetes.md) | 15 / 15 |
| [5. Deep learning, embeddings and review search](week5.md) | Feb 1 to Feb 7 | [2-1](../docs/2-1_two_tower.md), [3-6](../docs/3-6_switch_the_service.md) | [2-9](../docs/2-9_images.md), [7-2](../docs/ai_7-2_review_search.md) | – | 12.5 / 10.5 |
| [6. Ranking and tastes in words](week6.md) | Feb 8 to Feb 14 | [3-2](../docs/3-2_ranking.md), [7-10](../docs/ai_7-10_reorder_embedding.md) | [7-3](../docs/ai_7-3_taste_text.md), [7-4](../docs/ai_7-3_taste_text.md), [7-11](../docs/ai_7-11_reorder_one_call.md) | – | 9.5 / 11.5 |
| [7. The agent, and the big comparison](week7.md) | Feb 15 to Feb 21 | – | [7-12](../docs/ai_7-12_filters.md) | [7-7](../docs/ai_7-7_agent.md), [7-5](../docs/ai_7-5_comparison.md) | 10 / 12 |
| [8. Assistant, verdict and demo](week8.md) | Feb 22 to Feb 28 | [S-1](../docs/ai_s-1_self_check.md) | [7-8](../docs/ai_7-8_mistake_tests.md) | [6-1](../docs/6-1_readme_and_demo.md), [7-13](../docs/ai_7-13_assistant.md), [7-9](../docs/ai_7-9_report.md) | 13.5 / 13 |

Hours include study, meetings, and reading and testing each other's code. **Total: 98.5 and 94 hours.**

## If you fall behind

1. Drop picture vectors (2-9) first, then the Kubernetes lab (1-7).
2. At most three model experiments a week. If a target is missed, write one paragraph about the cause and go on.
3. **Never drop** the evaluation in week 2, the deployment in week 4 and the comparison in week 7.

## If you are ahead

Take something from [Where to go next](../README.md#where-to-go-next), or leave the hours free. They are meant for surprises.

## Check your progress

```bash
python scripts/course.py                # which blanks are filled in, by person
python scripts/course.py check 3        # the tests of week 3
```

To make the milestones and issues on GitHub (already done if you see them there):

```bash
python scripts/course.py issues --repo <owner>/<name> --start 2027-01-04 --dry-run
```
