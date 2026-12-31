# Scripts

Run all scripts from the repository root. Every script here is already implemented—they call the functions we write in [`src/gamerec/`](../src/gamerec/README.md) and pass artifacts from one stage to the next. Usage examples are documented at the top of each file.

Prefix any Python script with `GAMEREC_HOME=sample` to run it against the synthetic sample dataset.

## Pipeline flow

```mermaid
flowchart LR
    down["download_data.sh"] --> prep["prepare_data.py"]
    sample["make_sample_data.py"] --> prep
    prep --> als["train_als.py"]
    prep --> tt["train_two_tower.py"]
    img["embed_images.py"] --> tt
    als --> cmp["compare_candidates.py"]
    tt --> cmp
    als --> rank["rank_candidates.py"]
    tt --> rank
    rank --> exp["export_recommendations.py"]
    exp --> api["API"]
    rank --> ai["AI commands"]
```

## Course management

| File | Purpose | Reads | Writes |
|---|---|---|---|
| [`course.py`](course.py) | Shows progress, runs weekly/exercise tests, validates links, creates GitHub issues | `course.json` | – |

## Data

| File | Purpose | Reads | Writes |
|---|---|---|---|
| [`make_sample_data.py`](make_sample_data.py) | Generates a small synthetic store matching the real schema | – | `sample/data/raw/` |
| [`download_data.sh`](download_data.sh) | Downloads the Amazon Reviews 2023 Video Games dataset | Dataset mirror | `data/raw/` |
| [`prepare_data.py`](prepare_data.py) | Cleans and converts raw downloads to Parquet | `data/raw/` | `data/processed/` |

## Models

| File | Purpose | Reads | Writes |
|---|---|---|---|
| [`run_baseline.py`](run_baseline.py) | Evaluates popularity baselines | Ratings | `results/baseline.json` |
| [`train_als.py`](train_als.py) | Trains and evaluates ALS | Ratings | Candidate lists |
| [`train_two_tower.py`](train_two_tower.py) | Trains and evaluates the Two-Tower retrieval model | Ratings, embeddings | Candidate lists |
| [`embed_images.py`](embed_images.py) | Computes product image embeddings and runs text-to-image search | Image URLs | Image embeddings |
| [`compare_candidates.py`](compare_candidates.py) | Compares two candidate lists on the same evaluation users | Candidate lists | Summary table |
| [`rank_candidates.py`](rank_candidates.py) | Trains LightGBM ranker and exports top-20 inputs for the AI pipeline | Candidate lists | Top 20 per user, evaluation cases |

## Service & deployment

| File | Purpose | Reads | Writes |
|---|---|---|---|
| [`make_sample_recommendations.py`](make_sample_recommendations.py) | Generates a sample recommendation file for local API testing | – | `artifacts/recommendations.jsonl` |
| [`export_recommendations.py`](export_recommendations.py) | Exports saved candidate lists into the API serving format | Candidate lists | `artifacts/recommendations.jsonl` |
| [`use_database.py`](use_database.py) | Loads recommendation lists and review vectors into PostgreSQL, switches active runs, and benchmarks against files | `artifacts/recommendations.jsonl`, review vectors | PostgreSQL |
| [`kind_deploy.sh`](kind_deploy.sh) | Deploys the API to a local Kubernetes cluster (optional, 1-7) | Docker image | Local `kind` cluster |
| [`time_requests.py`](time_requests.py) | Benchmarks API latency | API URL | Latency stats |
| [`watch_requests.py`](watch_requests.py) | Sends continuous requests and logs failures during restarts/rollbacks | API URL | Failure count |

## AI pipeline

| File | Purpose | Reads | Writes |
|---|---|---|---|
| [`ai_embed.py`](ai_embed.py) | Generates text embeddings for products or reviews | Products, reviews | Text embeddings |
| [`ai_similar.py`](ai_similar.py) | Finds the products closest to a text query | Text embeddings | Ranked list |
| [`ai_search_reviews.py`](ai_search_reviews.py) | Benchmarks BM25, vector, and hybrid review search | Reviews, questions | Comparison table |
| [`ai_tastes.py`](ai_tastes.py) | Generates taste texts, inspects supporting quotes, and tracks API cost | Evaluation cases, reviews | `artifacts/tastes.jsonl` |
| [`ai_compare.py`](ai_compare.py) | Runs all four ranking methods, prints the comparison table, and exports the blind grading sheet | Top 20 per user, tastes | `results/reordering/` |
| [`ai_assistant.py`](ai_assistant.py) | Runs interactive chat, the 30-request eval suite, and the local web UI | All AI artifacts | `results/assistant/` |
| [`ai_common.py`](ai_common.py) | Shared path resolution and data loaders (helper module, not run directly) | – | – |

[`_setup.py`](_setup.py) adds `src/` to `sys.path` so scripts can import `gamerec` without an editable install (also not run directly).
