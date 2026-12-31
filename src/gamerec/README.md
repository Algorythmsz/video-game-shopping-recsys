# Source code

This directory contains the `gamerec` Python package. Top-level modules implement the traditional recommendation pipeline, while the LLM and retrieval components live under [`ai/`](ai/README.md).

Files marked "Given" are already complete—you don't need to edit them, though they're worth reading. The remaining files contain `TODO` stubs; the table below shows who owns each module and which exercise implements it.

## Package layout

```text
src/gamerec/
├── ratings.py      Loads and validates the ratings dataset
├── products.py     Cleans product/review metadata and extracts console platforms
├── split.py        Splits ratings chronologically and verifies no future data leaks
├── metrics.py      Recall@K, NDCG@K, and bootstrap confidence intervals
├── popularity.py   Popularity baseline serving the same top items to everyone
├── periods.py      Defines shared evaluation splits, ground truth, and saved candidate paths
├── als.py          ALS collaborative filtering (first personalized model)
├── two_tower.py    Two-Tower neural retrieval model for users and products
├── images.py       Combines text and image embeddings; runs text-to-image search
├── ranker.py       LightGBM ranking model that narrows 100 candidates down to 20
├── api.py          FastAPI recommendation service
├── database.py     PostgreSQL + pgvector storage for recommendation runs and review search
├── schema.sql      Table definitions for database.py
├── smoke.py        Post-deployment smoke test against a running API URL
├── paths.py        Centralized data and artifact path helpers
└── ai/             Taste texts, review search, product tools, agent, and assistant
```

## How the modules connect

```mermaid
flowchart LR
    raw[("Raw files")] --> ratings["ratings.py"]
    ratings --> split["split.py"]
    split --> periods["periods.py"]
    raw --> products["products.py"]
    periods --> pop["popularity.py"]
    pop --> cand[("100 candidates")]
    periods --> als["als.py"]
    als --> cand
    periods --> tt["two_tower.py"]
    tt --> cand
    images["images.py"] --> tt
    cand --> ranker["ranker.py"]
    ranker --> top[("20 products")]
    top --> api["api.py"]
    top --> ai["ai/"]
    top --> db["database.py"]
    products --> ai
    cand --> metrics["metrics.py"]
    top --> metrics
```

Ratings flow through `ratings.py`, `split.py` partitions them by timestamp, and `periods.py` ensures every model evaluates on the exact same users and ground-truth targets. `popularity.py`, `als.py`, and `two_tower.py` each retrieve 100 candidates per user from the 26,000-item catalog, and we carry forward whichever performs best. `ranker.py` narrows those 100 down to the top 20 served by `api.py` and reordered by `ai/`. `metrics.py` scores every stage consistently.

Most modules stay decoupled and don't import one another directly. Instead, the CLI scripts in [`scripts/`](../../scripts/README.md) orchestrate the pipeline and pass artifacts between stages using the schemas in [`docs/data_formats.md`](../../docs/data_formats.md).

## Module reference

| File | Purpose | Inputs | Outputs | Owner | Tests |
|---|---|---|---|---|---|
| [`ratings.py`](ratings.py) | Loads and summarizes the ratings table | Raw ratings file | Clean DataFrame, summary stats | Recommender (0-1) | [`test_ratings.py`](../../tests/test_ratings.py) |
| [`products.py`](products.py) | Cleans product/review dumps and infers console platforms | Raw metadata/reviews | Products, reviews, and image URL tables | Given | [`test_products.py`](../../tests/test_products.py) |
| [`split.py`](split.py) | Splits ratings by date and checks for leakage | Ratings table | Train, validation, and test splits | Recommender (0-2) | [`test_split.py`](../../tests/test_split.py) |
| [`metrics.py`](metrics.py) | Recall@K, NDCG@K, and confidence intervals for model deltas | Ranked lists, ground truth | Metric scores | AI tools (0-3) | [`test_metrics.py`](../../tests/test_metrics.py) |
| [`popularity.py`](popularity.py) | Popularity baseline | Training ratings | Ranked list per user | Recommender (0-4) | [`test_popularity.py`](../../tests/test_popularity.py) |
| [`periods.py`](periods.py) | Shared evaluation user sets, targets, and candidate I/O | Full ratings | Evaluation cases, saved lists | Given | – |
| [`als.py`](als.py) | Implicit-feedback ALS model and top-K scoring | Implicit likes | User/item factors, top-K lists | Recommender (1-1, 1-2) | [`test_als.py`](../../tests/test_als.py)<br>[`test_recommend.py`](../../tests/test_recommend.py) |
| [`two_tower.py`](two_tower.py) | Dual-encoder neural retrieval model | Likes, text & image embeddings | Shared-space embeddings | Recommender (2-1) | [`test_two_tower.py`](../../tests/test_two_tower.py) |
| [`images.py`](images.py) | Merges text and image vectors; searches images by text | Embedding arrays | Combined content embeddings | AI tools (2-9) | [`test_images.py`](../../tests/test_images.py) |
| [`ranker.py`](ranker.py) | LightGBM LambdaRank model narrowing 100 candidates to 20 | Candidates, past ratings | Top 20 per user | Recommender (3-2) | [`test_ranker.py`](../../tests/test_ranker.py) |
| [`api.py`](api.py) | FastAPI service serving precomputed recommendations | `artifacts/recommendations.jsonl` | JSON responses | Recommender (1-3) | [`test_api.py`](../../tests/test_api.py) |
| [`database.py`](database.py) | Stores model runs in PostgreSQL and searches review vectors with pgvector (standalone exercise, not wired to the API) | Lists, review embeddings | Tables, lists, review IDs | Recommender (3-7) | [`test_database.py`](../../tests/test_database.py) |
| [`schema.sql`](schema.sql) | PostgreSQL schema for `database.py` | – | – | Given | – |
| [`smoke.py`](smoke.py) | Runs post-deploy sanity checks against a live URL | Service URL | List of detected issues | Together (1-4) | [`test_smoke.py`](../../tests/test_smoke.py) |
| [`paths.py`](paths.py) | Resolves data/artifact paths (`GAMEREC_HOME=sample` switches to sample data) | – | Path objects | Given | – |

`__init__.py` is intentionally empty and marks the directory as a Python package.
