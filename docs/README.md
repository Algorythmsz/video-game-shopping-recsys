# Documentation & Guides

This directory contains background architecture references and step-by-step exercise guides. Each exercise guide covers the problem framing, design alternatives, implementation scope, progressive hints (without full solutions), and technical interview questions.

Start with [Working Together](working_together.md) and track your progress across the [Learning & Engineering Skills Checklist](learning_checklist.md).

## Background & Reference

| File | Description |
|---|---|
| [`learning_checklist.md`](learning_checklist.md) | End-to-end checklist of engineering skills, tooling, and concepts |
| [`working_together.md`](working_together.md) | Track ownership, Git/PR workflow, local setup, and review standards |
| [`data_formats.md`](data_formats.md) | Shared artifact schemas and fairness rules between tracks |
| [`technology_choices.md`](technology_choices.md) | Tooling decisions, alternatives considered, and switch triggers |
| [`embeddings.md`](embeddings.md) | ID, text, and image embeddings (CLIP, SigLIP, contrastive learning) |
| [`ai_overview.md`](ai_overview.md) | AI track overview: four reranking methods, mock modes, keys, and cost |

## Exercise Guides

| Week | Guide | Track | Est. Time |
|---|---|---|---|
| 1 | [0-1: Loading the ratings](0-1_ratings.md) | Recommender | 2 h |
| 2 | [0-2: Splitting by time](0-2_split.md) | Recommender | 3 h |
| 2 | [0-4: Popularity baseline](0-4_popularity.md) | Recommender | 2 h |
| 2 | [0-1b: Exploratory data analysis](0-1b_data_analysis.md) | AI tools | 2.5 h |
| 2 | [0-3: Recall@K and NDCG@K](0-3_metrics.md) | AI tools | 3 h |
| 3 | [1-1: ALS](1-1_als.md) | Recommender | 5 h |
| 3 | [1-2: Generating recommendations for every user](1-2_lists_for_everyone.md) | Recommender | 2.5 h |
| 3 | [1-3: The recommendation API](1-3_api.md) | Recommender | 3 h |
| 3 | [7-1: Product text embeddings](ai_7-1_text_embeddings.md) | AI tools | 3 h |
| 3 | [7-6: Product and review lookup tools](ai_7-6_product_tools.md) | AI tools | 4 h |
| 4 | [1-4: Docker and post-deploy smoke test](1-4_docker.md) | Joint | 3 h |
| 4 | [1-5: Docker Compose and rollbacks](1-5_docker_compose.md) | Joint | 3 h |
| – | [1-5b: Cloud Run (public URL)](1-5b_cloud_run.md) | Optional | 4 h |
| – | [1-7: Running the API on Kubernetes](1-7_kubernetes.md) | Optional | 4 h |
| 5 | [2-1: Two-Tower retrieval](2-1_two_tower.md) | Recommender | 7 h |
| 5 | [3-6: Updating the service with a new list](3-6_switch_the_service.md) | Recommender | 1 h |
| 5 | [2-9: Product image embeddings](2-9_images.md) | AI tools | 2 h |
| 5 | [7-2: Review search](ai_7-2_review_search.md) | AI tools | 4 h |
| 6 | [3-2: Ranking from 100 to 20](3-2_ranking.md) | Recommender | 4 h |
| 6 | [7-10: Reordering 1 — embedding similarity](ai_7-10_reorder_embedding.md) | Recommender | 1 h |
| 6 | [3-7: Storing lists in PostgreSQL](3-7_postgres.md) | Recommender | 4 h |
| 6 | [7-3: Reading and verifying reviews](ai_7-3_taste_text.md) | AI tools | 2 h |
| 6 | [7-4: Generating taste texts](ai_7-3_taste_text.md) | AI tools | 2.5 h |
| 6 | [7-11: Reordering 2 — single LLM call](ai_7-11_reorder_one_call.md) | AI tools | 2.5 h |
| 7 | [7-12: Price and console filters](ai_7-12_filters.md) | AI tools | 2 h |
| 7 | [7-7: Reordering 3 — the agent](ai_7-7_agent.md) | Joint | 3.5 h |
| 7 | [7-5: Four-way comparison](ai_7-5_comparison.md) | Joint | 2 h |
| 8 | [S-1: Answer self-check](ai_s-1_self_check.md) | Recommender | 1.5 h |
| 8 | [7-8: Thirty evaluation requests](ai_7-8_mistake_tests.md) | AI tools | 2 h |
| 8 | [6-1: README and demo](6-1_readme_and_demo.md) | Joint | 2 h |
| 8 | [7-13: The shopping assistant](ai_7-13_assistant.md) | Joint | 3 h |
| 8 | [7-9: Final recommendation report](ai_7-9_report.md) | Joint | 3 h |
