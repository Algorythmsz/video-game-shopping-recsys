# video-game-shopping-recsys

An end-to-end recommendation system and LLM-powered shopping assistant for a video game store, built as a two-engineer, eight-week project (Jan 4 – Feb 28, 2027).

The project combines a classic two-stage recommendation pipeline with an LLM review-reading agent, evaluated under a strict offline harness to measure whether LLM reranking justifies its latency and cost.

## Problem & Motivation

Standard collaborative filtering models learn *what* users liked, not *why*. Two players who both give the same racing game five stars may want completely different things—one values couch co-op with a friend, while the other cares about realistic driving physics. From ratings alone, the two users look identical, even though their reasons are written in their reviews.

This project investigates two concrete questions:
1. Can an LLM agent that reads customer reviews improve recommendation quality over a strong rating- and content-based ranker?
2. If so, is the improvement large enough to justify the added latency and API cost?

Because most users in e-commerce datasets write only a few reviews, a negative result is a valid outcome—the goal is a clean, controlled measurement rather than assuming the LLM wins.

All models are evaluated offline on historical reviews from the Video Games subset of [Amazon Reviews 2023](https://amazon-reviews-2023.github.io/). Payments, checkout, and live user traffic are out of scope.

## System Architecture

The system separates high-throughput candidate generation from review-grounded LLM reasoning:

1. **Two-stage recommender**: Narrows ~26,000 catalog items to ~100 candidates per user (ALS, then Two-Tower with text and image embeddings), followed by a LightGBM ranker that selects the top 20.
2. **Review-grounded LLM layer**: Offline, an LLM summarizes each user's past reviews into a quote-backed *taste text*. At reranking time, an agent compares the top 20 candidates against that taste text, searches other users' reviews for missing details (e.g., solo playability), and reorders the list with short explanations.

Restricting the LLM to the top 20 candidates keeps latency and token costs bounded while letting the retrieval and ranking stages handle catalog scale.

```mermaid
flowchart LR
    R[("Ratings")] --> C["100 candidates<br/>ALS, Two-Tower"]
    C --> K["Top 20<br/>ranking model"]
    V[("Reviews")] --> T["Taste text<br/>precomputed by LLM"]
    K --> A["Taste-based reranking<br/>agent"]
    T --> A
    V --> S["Review search"]
    S --> A
    K --> P["Recommendation API"]
    A --> H["Shopping assistant<br/>behind login"]
    U["Natural-language query"] --> H
```

### Guardrails & Controlled Evaluation

- **Bounded selection**: The agent can only recommend products returned by the recommender or search tools. Hard constraints (price, console) are enforced deterministically in Python, and any failure or timeout falls back to the ranking model's order.
- **Four-way ablation (Week 7)**: The exact same 20 candidates are ranked four ways—ranking model alone, embedding similarity, a single LLM call, and the full tool-calling agent—comparing `NDCG@10`, latency, and USD cost side by side.
- **Shopping assistant (Week 8)**: Supports natural-language queries (e.g., *"a game under $30 to play with a friend"*) with verified review quotes, deterministic constraint filtering, and user-confirmed preference updates.

## Quick Start

Prerequisites: Git and [uv](https://docs.astral.sh/uv/getting-started/installation/) (which installs Python 3.13 automatically if needed). Docker is introduced in Week 4 and an LLM API key in Week 6. A synthetic sample generator lets you run and inspect the pipeline without downloading the full dataset.

```bash
git clone https://github.com/Algorythmsz/video-game-shopping-recsys.git
cd video-game-shopping-recsys
uv venv --python 3.13
source .venv/bin/activate
uv pip install -r requirements.txt -c constraints.txt

python scripts/make_sample_data.py     # generate a synthetic sample catalog (no download)
python scripts/course.py               # view exercise completion status
python scripts/course.py check 1       # run Week 1 tests
```

Unimplemented exercise stubs raise `NotImplementedError  # TODO ...`, so failing tests are the expected initial state. CI runs tests only for completed exercises.

To start the curriculum, see [Week 1](weeks/week1.md) and the [Learning & Skills Checklist](docs/learning_checklist.md).

> **Using a coding agent as a coach:** [`AGENTS.md`](AGENTS.md) configures an AI coding agent to give hints and code reviews without writing exercise solutions. Paste the following prompt to begin:
> ```text
> Read AGENTS.md and coach me through this course. Ask me which side I'm on, then find my next exercise.
> ```

## Eight-Week Roadmap

Work is split between two tracks—**Recommender** and **AI tools**—with shared ownership of deployment, the agent, and the final evaluation, plus mandatory PR reviews ([Working Together](docs/working_together.md)). Estimated effort is ~11–12 hours per week per engineer.

An initial version of the API is deployed locally with Docker Compose in Week 4—before optimizing the models—so later improvements require only swapping the exported recommendation artifact.

| Week | Recommender | AI tools | Joint |
|---|---|---|---|
| [1](weeks/week1.md) | Load and validate ratings | Draft requirements | System design study, project goals |
| [2](weeks/week2.md) | Chronological split, popularity baseline | Exploratory data analysis, metrics | |
| [3](weeks/week3.md) | ALS, recommendation API | Text embeddings, product lookup tools | |
| [4](weeks/week4.md) | | | Docker, Docker Compose, rollbacks |
| [5](weeks/week5.md) | Two-Tower retrieval, service update | Image embeddings, review search | |
| [6](weeks/week6.md) | LightGBM ranker, Reordering 1, PostgreSQL | Taste text, Reordering 2 | Online A/B test design |
| [7](weeks/week7.md) | Fairness & leakage audit | Price and console filters | Reordering agent, four-way comparison |
| [8](weeks/week8.md) | Answer self-check | 30-request evaluation suite | Shopping assistant, final report, demo |

## Repository Structure

| Path | Description |
|---|---|
| [`weeks/`](weeks/README.md) | Weekly schedules, milestones, and checklists |
| [`study/`](study/README.md) | 12-step recommender systems design study (Week 1) |
| [`discussions/`](discussions/README.md) | Weekly engineering trade-off debates |
| [`docs/`](docs/README.md) | Exercise guides, schemas, and architecture references |
| [`docs/learning_checklist.md`](docs/learning_checklist.md) | End-to-end engineering skills & concepts checklist |
| [`src/gamerec/`](src/gamerec/README.md) | Core package: data, retrieval, ranking, metrics, API, PostgreSQL |
| [`src/gamerec/ai/`](src/gamerec/ai/README.md) | AI package: embeddings, review search, taste text, agent, assistant |
| [`scripts/`](scripts/README.md) | Pipeline CLI scripts (download, train, evaluate, export, compare) |
| [`tests/`](tests/README.md) | Unit and integration tests for every exercise |
| `evals/ai/` | Evaluation prompts for the shopping assistant |
| [`notes/`](notes/README.md) | Experimental results, audits, and final report |
| [`project/`](project/README.md) | Requirements, decision log (ADRs), latency/cost notes, A/B test design |
| [`deploy/`](deploy/README.md) | Dockerfile, Docker Compose, local PostgreSQL, optional Kubernetes manifests |
| [`AGENTS.md`](AGENTS.md) | Coaching guidelines for AI coding assistants |
| `course.json` | Course metadata consumed by `scripts/course.py` |

Dependencies are split across five requirements files to keep container images lean: `requirements.txt` (core & tests), `-api` (serving), `-models` (training), `-db` (PostgreSQL/pgvector), and `-ai` (embeddings & LLM client), all version-pinned via `constraints.txt`.

## Dataset & Scope

Models are trained on the 5-core subset (users and items with ≥5 ratings), with full review text joined from the complete Video Games dataset.

| Subset | Users | Products | Ratings |
|---|---|---|---|
| Full Video Games | 2.8M | 137,000 | 4.6M |
| 5-core (≥5 ratings per user & product) | 94,800 | 25,600 | 814,600 |

### Licensing & Limitations

- **Data licensing**: Amazon Reviews 2023 does not specify a redistribution license. Raw data, reviews, images, and product metadata are excluded from version control via `.gitignore`. The recommendation API returns only product IDs, titles, and scores; the shopping assistant quotes review text and therefore stays behind authentication.
- **Offline constraints**: The dataset contains no click or impression logs (unseen vs. skipped items are indistinguishable), timestamps reflect review dates rather than purchase dates, and prices are 2023 snapshots. Offline rating prediction cannot prove online conversion lift—that requires a live A/B test (designed in [`project/04_ab_test_design.md`](project/04_ab_test_design.md)).
- **Current status**: The repository currently holds the starter framework, tests, and guides validated on synthetic sample data. Full-dataset runs, live LLM evaluations, and optional Cloud Run/Kubernetes deployments are executed over the eight-week schedule.

## Later

Items intentionally scoped out of the eight-week build, with rough effort estimates (real-time serving is the highest priority):

### Modeling & Product
- Incremental taste-text updates after each new review (4 h)
- Simulated user personas for assistant evaluation (6 h)
- Deep ranking with DCN (8 h)
- logQ sampling correction, SASRec sequential retrieval, and ANN search (30 h)

### Serving, MLOps & Cloud Scale-Up
- Public deployment on [Cloud Run](docs/1-5b_cloud_run.md) (4 h) and local multi-replica [Kubernetes](docs/1-7_kubernetes.md) (4 h)
- Real-time inference serving with Redis, ONNX Runtime / Triton Inference Server (or KServe), and load testing (36 h)
- Automated ML pipelines with Kubeflow Pipelines (local `kind` or Vertex AI Pipelines) or Airflow/Dagster + MLflow, including automated evaluation gates before deployment (20 h)
- Cloud data warehouse & batch ETL: loading the full 4.6M-row dataset into BigQuery for SQL feature engineering, plus an Apache Beam / Cloud Dataflow batch pipeline (16 h)
- Automated CI/CD deployment, scheduled retraining, canary releases, and production monitoring (36 h)
