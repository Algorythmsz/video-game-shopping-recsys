# video-game-shopping-recsys

A recommender and a shopping assistant for a video game store, built by two people over eight weeks (Jan 4 to Feb 28, 2027). It runs on the video games part of [Amazon Reviews 2023](https://amazon-reviews-2023.github.io/).

Two customers give the same racing game five stars. One plays it with a friend on the sofa, the other likes how real the driving feels. A model trained on ratings can't tell them apart. The reason is usually sitting in the review text, which that model never reads.

So we first build a normal recommender from the ratings and put it online. Then we let an agent read the reviews and reorder what the recommender found, and measure whether the new order is better and what it costs. We don't know the answer yet. If it isn't worth it, that goes in the report too.

When it's finished, a customer can:

- get products picked from what they rated before
- ask for something like "a game under $30 to play with a friend" and see which reviews the answer is based on
- have a taste remembered, after they agree to it

Right now the repo has the plan, starter code and tests. We fill in the rest week by week.

## How it fits together

```mermaid
flowchart LR
    R[(Ratings)] --> C[100 candidates<br/>ALS, Two-Tower] --> K[Best 20<br/>ranking model]
    V[(Reviews)] --> T[Taste text<br/>written once by an LLM]
    K --> A[Reorder by taste<br/>agent]
    T --> A
    V --> S[Review search] --> A
    K --> P[Public API]
    A --> H[Shopping assistant<br/>behind a login]
    U[Request in words] --> H
```

The recommender cuts 26,000 products down to 20. That part is fast and cheap. The agent only sees those 20, because having an LLM go through the whole catalogue for every customer would be slow and expensive. It can't suggest anything the recommender or the product search didn't return. Price and console are checked in code. If the agent fails or takes too long, the customer gets the recommender's order.

In week 7 we order the same 20 products in four ways (ranking model, embedding similarity, one LLM call, agent) and compare quality, response time and cost.

## Setup

Git and Python 3.13. We need Docker from week 4 and an LLM API key from week 6.

```bash
git clone https://github.com/Algorythmsz/video-game-shopping-recsys.git
cd video-game-shopping-recsys
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt -c constraints.txt

python scripts/make_sample_data.py     # small invented shop, no download needed
python scripts/course.py               # which exercises are done
python scripts/course.py check 1       # tests for week 1
```

Unfinished functions raise `NotImplementedError  # TODO ...`, so most tests fail at the start. CI only runs the tests of finished exercises.

Start with [week 1](weeks/week1.md).

## Plan

| Week | Recommender | AI tools | Together |
|---|---|---|---|
| [1](weeks/week1.md) | Load and check the ratings | Draft requirements | Study the whole pipeline, set the goal |
| [2](weeks/week2.md) | Split by date, popularity baseline | Data analysis, metrics | |
| [3](weeks/week3.md) | ALS, API | Text embeddings, product tools | |
| [4](weeks/week4.md) | | | Docker, Cloud Run, Kubernetes on a laptop |
| [5](weeks/week5.md) | Two-Tower, update the service | Image embeddings, review search | |
| [6](weeks/week6.md) | Ranking model, reordering 1 | Taste text, reordering 2 | A/B test design |
| [7](weeks/week7.md) | Fairness check | Price and console filters | Reordering agent, four-way comparison |
| [8](weeks/week8.md) | Self-check of answers | 30 test requests | Assistant, report, demo |

It comes to 13 or 14 hours a week each. We review each other's pull requests, see [working together](docs/working_together.md).

## What's in the repo

Each folder has a README that goes through its files.

| | |
|---|---|
| [`weeks/`](weeks/README.md) | What to do each week |
| [`study/`](study/README.md) | Notes on how recommenders are built, read in week 1 |
| [`discussions/`](discussions/README.md) | One topic a week to argue about, with options |
| [`docs/`](docs/README.md) | A guide per exercise, plus data formats and background |
| [`src/gamerec/`](src/gamerec/README.md) | Data loading, models, ranking, metrics, API |
| [`src/gamerec/ai/`](src/gamerec/ai/README.md) | Taste text, review search, product tools, agent, assistant |
| [`scripts/`](scripts/README.md) | Commands to download, train, compare and publish |
| [`tests/`](tests/README.md) | Tests for every exercise |
| `evals/ai/` | Test requests for the assistant |
| [`notes/`](notes/README.md) | Results and the final report |
| [`project/`](project/README.md) | Goals, decision log, costs, A/B test design |
| [`deploy/`](deploy/README.md) | Dockerfile and Kubernetes files |
| `course.json` | Exercises, owners and weeks. `scripts/course.py` reads it |

A weekly guide links to exercises in `docs/`. The code goes into `src/gamerec/`, and the commands in `scripts/` run it on the data. Results get written up in `notes/`, decisions in `project/`.

There are four requirements files so the Docker image stays small: `requirements.txt` for the basics and the tests, `-api` for the web service, `-models` for training and `-ai` for the AI part. `constraints.txt` pins the versions.

## Data

| | Users | Products | Ratings |
|---|---|---|---|
| All video games | 2.8M | 137,000 | 4.6M |
| 5-core (at least 5 ratings per user and product) | 94,800 | 25,600 | 814,600 |

We train and test on the 5-core version and take the review texts from the full one.

The dataset has no stated licence, so there are no reviews, images or product files in this repo, and `.gitignore` blocks them. The public API returns product number, name and score. The assistant quotes reviews, so it stays behind a login.

## Limits

There are no real customers here. We test on old reviews, which can't tell us whether anyone would buy more. The data has no clicks, so we don't know what people saw and skipped. Review dates aren't purchase dates, and the prices are from 2023.

So far the code has only run on invented data. The real download, Cloud Run, Kubernetes and a real LLM are still untested.

## Later

Not planned for these eight weeks, roughly in the order we'd pick them up. The hours are guesses.

- Real-time serving with Redis, ONNX and load tests (36 h)
- Automatic deployment (2 h)
- Updating the taste text after each new review, and checking if that helps (4 h)
- Simulated customers for testing the assistant (6 h)
- DCN as a deep ranking model (8 h)
- logQ correction, SASRec, approximate search (30 h)
- Retraining, canary releases, monitoring (36 h)
