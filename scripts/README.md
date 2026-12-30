# Commands

You run these from the top folder. They're all finished. They call the functions we write in [`src/gamerec/`](../src/gamerec/README.md) and save files that the next command reads. Each file says at the top how to run it.

With `GAMEREC_HOME=sample` in front, a Python command uses the made-up shop.

## How they connect

```mermaid
flowchart LR
    down[download_data.sh] --> prep[prepare_data.py]
    sample[make_sample_data.py] --> prep
    prep --> als[train_als.py]
    prep --> tt[train_two_tower.py]
    img[embed_images.py] --> tt
    als --> cmp[compare_candidates.py]
    tt --> cmp
    als --> rank[rank_candidates.py]
    tt --> rank
    rank --> exp[export_recommendations.py] --> api[API]
    rank --> ai[AI commands]
```

## Every week

| File | What it does | Reads | Writes |
|---|---|---|---|
| [`course.py`](course.py) | Shows how far we are, runs the tests of a week, creates the GitHub issues | `course.json` | – |

## Data

| File | What it does | Reads | Writes |
|---|---|---|---|
| [`make_sample_data.py`](make_sample_data.py) | Makes up a small shop in the format of the real data | – | `sample/data/raw/` |
| [`download_data.sh`](download_data.sh) | Downloads the real data | The dataset site | `data/raw/` |
| [`prepare_data.py`](prepare_data.py) | Cleans the raw files | `data/raw/` | `data/processed/` |

## Models

| File | What it does | Reads | Writes |
|---|---|---|---|
| [`run_baseline.py`](run_baseline.py) | Scores the popular lists | Ratings | `results/baseline.json` |
| [`train_als.py`](train_als.py) | Trains and scores ALS | Ratings | Candidates |
| [`train_two_tower.py`](train_two_tower.py) | Trains and scores the Two-Tower model | Ratings, vectors | Candidates |
| [`embed_images.py`](embed_images.py) | Turns product pictures into vectors, and searches them | Picture links | Picture vectors |
| [`compare_candidates.py`](compare_candidates.py) | Compares two saved lists on the same users | Candidates | A table |
| [`rank_candidates.py`](rank_candidates.py) | Trains the ranking model and writes the files the AI part starts from | Candidates | 20 per user, evaluation cases |

## Service

| File | What it does | Reads | Writes |
|---|---|---|---|
| [`make_sample_recommendations.py`](make_sample_recommendations.py) | Makes up a small recommendation file | – | `artifacts/recommendations.jsonl` |
| [`export_recommendations.py`](export_recommendations.py) | Turns a saved list into the file the API reads | Candidates | `artifacts/recommendations.jsonl` |
| [`use_database.py`](use_database.py) | Loads lists and review vectors into PostgreSQL, switches between models, compares it with the files | `artifacts/recommendations.jsonl`, review vectors | PostgreSQL |
| [`kind_deploy.sh`](kind_deploy.sh) | Runs the API on a local Kubernetes cluster | The image | A cluster |
| [`time_requests.py`](time_requests.py) | Measures how fast the API answers | URL | Times |
| [`watch_requests.py`](watch_requests.py) | Keeps sending requests and reports failures | URL | Failures |

## AI part

| File | What it does | Reads | Writes |
|---|---|---|---|
| [`ai_embed.py`](ai_embed.py) | Turns products or reviews into vectors | Products, reviews | Text vectors |
| [`ai_similar.py`](ai_similar.py) | Shows the products closest to a text | Text vectors | A list |
| [`ai_search_reviews.py`](ai_search_reviews.py) | Compares three kinds of review search | Reviews, questions | A table |
| [`ai_tastes.py`](ai_tastes.py) | Writes the taste texts, shows their quotes and cost | Evaluation cases, reviews | `artifacts/tastes.jsonl` |
| [`ai_compare.py`](ai_compare.py) | Runs the orderings, prints the table, writes the grading sheet | 20 per user, tastes | `results/reordering/` |
| [`ai_assistant.py`](ai_assistant.py) | Chat, 30 requests, chat page | All of the above | `results/assistant/` |
| [`ai_common.py`](ai_common.py) | Paths and loading, shared by the others. You don't run it | – | – |

[`_setup.py`](_setup.py) lets the commands find the package. You don't run that one either.
