# Eight-Week Schedule

Each weekly guide defines the week's objective, open design decisions, track assignments, verification commands, and completion criteria. Start with [Week 1](week1.md) and track cross-cutting engineering skills in the [Learning & Engineering Skills Checklist](../docs/learning_checklist.md).

Exercise IDs below link directly to their respective guides.

| Week | Dates | Recommender | AI tools | Joint | Est. Hours (Rec / AI) |
|---|---|---|---|---|---|
| [1: How does a recommender work?](week1.md) | Jan 4 – Jan 10 | [0-1](../docs/0-1_ratings.md) | – | – | 12 / 12 |
| [2: How do we know a recommendation is good?](week2.md) | Jan 11 – Jan 17 | [0-2](../docs/0-2_split.md), [0-4](../docs/0-4_popularity.md) | [0-1b](../docs/0-1b_data_analysis.md), [0-3](../docs/0-3_metrics.md) | – | 11.5 / 8.5 |
| [3: A first model and an API around it](week3.md) | Jan 18 – Jan 24 | [1-1](../docs/1-1_als.md), [1-2](../docs/1-2_lists_for_everyone.md), [1-3](../docs/1-3_api.md) | [7-1](../docs/ai_7-1_text_embeddings.md), [7-6](../docs/ai_7-6_product_tools.md) | – | 14.5 / 11.5 |
| [4: Deploying it](week4.md) | Jan 25 – Jan 31 | – | – | [1-4](../docs/1-4_docker.md), [1-5](../docs/1-5_docker_compose.md) | 10 / 10 |
| [5: A neural model and review search](week5.md) | Feb 1 – Feb 7 | [2-1](../docs/2-1_two_tower.md), [3-6](../docs/3-6_switch_the_service.md) | [2-9](../docs/2-9_images.md), [7-2](../docs/ai_7-2_review_search.md) | – | 12.5 / 10.5 |
| [6: From what people bought to why they liked it](week6.md) | Feb 8 – Feb 14 | [3-2](../docs/3-2_ranking.md), [7-10](../docs/ai_7-10_reorder_embedding.md), [3-7](../docs/3-7_postgres.md) | [7-3](../docs/ai_7-3_taste_text.md), [7-4](../docs/ai_7-3_taste_text.md), [7-11](../docs/ai_7-11_reorder_one_call.md) | – | 13.5 / 11.5 |
| [7: Is the agent worth it?](week7.md) | Feb 15 – Feb 21 | – | [7-12](../docs/ai_7-12_filters.md) | [7-7](../docs/ai_7-7_agent.md), [7-5](../docs/ai_7-5_comparison.md) | 10 / 12 |
| [8: The assistant, the report, and the demo](week8.md) | Feb 22 – Feb 28 | [S-1](../docs/ai_s-1_self_check.md) | [7-8](../docs/ai_7-8_mistake_tests.md) | [6-1](../docs/6-1_readme_and_demo.md), [7-13](../docs/ai_7-13_assistant.md), [7-9](../docs/ai_7-9_report.md) | 13.5 / 13 |

Estimated totals include study, weekly syncs, PR reviews, and manual verification: ~97.5 hours for the Recommender track and ~89 hours for the AI tools track.

## Scope & Contingency Plan

If schedule pressure arises, descope in this order:
1. **Product image embeddings (2-9)** — no downstream dependency.
2. **PostgreSQL & pgvector lab (3-7)** — standalone exercise; the API continues serving from file artifacts.
3. **Model tuning** — cap at three experiments per week; document root causes and move forward.

**Non-negotiable milestones**: Week 2 evaluation harness, Week 4 Docker Compose deployment, and Week 7 four-way comparison.

If ahead of schedule, tackle the optional [Cloud Run](../docs/1-5b_cloud_run.md) or [Kubernetes](../docs/1-7_kubernetes.md) guides, or pull items from the [future backlog](../README.md#later).

## Progress & Issue Automation

```bash
python scripts/course.py             # view exercise completion status
python scripts/course.py check 3     # run tests for Week 3
```

Generate GitHub milestones and issues directly from `course.json`:

```bash
python scripts/course.py issues --repo <owner>/<name> --start 2027-01-04 --dry-run
```
