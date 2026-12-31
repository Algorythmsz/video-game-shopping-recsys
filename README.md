# video-game-shopping-recsys

We're building a recommender and a shopping assistant for a video game store, and we have eight weeks for it (Jan 4 to Feb 28, 2027). There are two of us. We wanted to build something and actually deploy it, and we wanted to work with agents, retrieval and deep learning on a problem where we can check whether they help.

The problem we picked is this. Two customers give the same racing game five stars. One of them plays it with a friend on the sofa, the other likes how real the driving feels. If all you have is ratings, they look like the same customer. The reason is usually right there in the review, but a model trained on ratings never reads it.

So can an agent that does read the reviews make better recommendations? And if it can, is the difference big enough to pay for all those LLM calls? That's what we want to find out. We don't know the answer, and "no" is quite possible, since most people in this data have only written a few reviews.

We won't build payments or orders, and there are no real customers. Everything is tested on past reviews from [Amazon Reviews 2023](https://amazon-reviews-2023.github.io/), the video games part.

At the moment the repo has the plan, starter code and tests. We write the rest as we go.

## How it works

At a high level there are two parts, a recommender and an agent, and they do different jobs.

The recommender goes first. It takes the 26,000 products in the store and cuts them down to 20 for each customer, using ratings and later also product descriptions and images. This is the classic setup: one model finds about 100 candidates, a second one ranks them and keeps the best 20. It's fast and cheap, but it can't tell you why somebody likes a game.

Then the agent takes over. An LLM has already gone through the customer's old reviews once and written down what they seem to like, together with the review it got that from. The agent compares the 20 products with that text, looks things up in other people's reviews when something is missing ("is it fun to play alone?"), and puts the products in a new order with a reason for each.

Why only 20? Because letting an LLM read about 26,000 products for every customer would take forever and cost a fortune.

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

We don't trust the agent with everything. It can only pick from products that the recommender or the search gave it, and price and console are checked in plain code. If it breaks or takes too long, the customer just gets the recommender's order.

By the end you should be able to type "a game under $30 to play with a friend" and get a few games back, with the reviews that back them up. If you tell it you don't like horror, it asks whether it should remember that.

The part we care about most comes in week 7. We take the same 20 products and order them in four ways: the ranking model alone, embedding similarity, a single LLM call, and the agent. Then we compare how good each order is, how long it took and what it cost.

## Try it

You need Git and [uv](https://docs.astral.sh/uv/getting-started/installation/), which sets up Python 3.13 for you. Docker comes in week 4 and an LLM API key in week 6. You don't have to download anything to look around, there's a script that makes up a small shop.

```bash
git clone https://github.com/Algorythmsz/video-game-shopping-recsys.git
cd video-game-shopping-recsys
uv venv --python 3.13
source .venv/bin/activate
uv pip install -r requirements.txt -c constraints.txt

python scripts/make_sample_data.py     # small made-up shop, no download needed
python scripts/course.py               # which exercises are done
python scripts/course.py check 1       # tests for week 1
```

Most tests fail at first, and that's fine. The functions we haven't written yet raise `NotImplementedError  # TODO ...`. CI only runs the tests of exercises that are finished.

If you want to follow along, start with [week 1](weeks/week1.md).

You can also let a coding agent guide you. Open the repo in it and paste this:

```text
Read AGENTS.md and coach me through this course. Ask me which side I'm on, then find my next exercise.
```

[`AGENTS.md`](AGENTS.md) tells it to explain and give hints, and to leave the exercises to you.

## The eight weeks

One of us owns the recommender, the other the AI tools. We do the deployment, the agent and the final comparison together, and we review each other's pull requests ([how we work](docs/working_together.md)). It should come to 13 or 14 hours a week each.

We put the first simple version online in week 4, before the model is any good. After that, improving it means swapping one file.

| Week | Recommender | AI tools | Together |
|---|---|---|---|
| [1](weeks/week1.md) | Load and check the ratings | Draft requirements | Study the whole pipeline, set the goal |
| [2](weeks/week2.md) | Split by date, popularity baseline | Data analysis, metrics | |
| [3](weeks/week3.md) | ALS, API | Text embeddings, product tools | |
| [4](weeks/week4.md) | | | Docker, Cloud Run, Kubernetes on a laptop |
| [5](weeks/week5.md) | Two-Tower, update the service | Image embeddings, review search | |
| [6](weeks/week6.md) | Ranking model, reordering 1, lists in PostgreSQL | Taste text, reordering 2 | A/B test design |
| [7](weeks/week7.md) | Fairness check | Price and console filters | Reordering agent, four-way comparison |
| [8](weeks/week8.md) | Self-check of answers | 30 test requests | Assistant, report, demo |

## Finding your way around

`weeks/` tells you what to do and links to the exercise guides in `docs/`. The code goes into `src/gamerec/`, and the commands in `scripts/` run it on the data. What we find out ends up in `notes/`, and what we decide in `project/`. Every folder has its own README that goes through the files.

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
| [`deploy/`](deploy/README.md) | Dockerfile, Kubernetes files and a local PostgreSQL |
| [`AGENTS.md`](AGENTS.md) | Instructions for a coding agent that helps you through the course |
| `course.json` | Exercises, owners and weeks. `scripts/course.py` reads it |

There are five requirements files so the Docker image stays small: `requirements.txt` for the basics and the tests, `-api` for the web service, `-models` for training, `-db` for PostgreSQL and `-ai` for the AI part. `constraints.txt` pins the versions.

## The data

The dataset has ratings, review texts, product descriptions, image links and prices. We train on the 5-core version, which only keeps users and products with at least 5 ratings, and take the review texts from the full one.

| | Users | Products | Ratings |
|---|---|---|---|
| All video games | 2.8M | 137,000 | 4.6M |
| 5-core (at least 5 ratings per user and product) | 94,800 | 25,600 | 814,600 |

One thing to be careful about: the dataset doesn't state a license. That's why there are no reviews, images or product files in this repo, and why `.gitignore` blocks them. The public API only returns the product number, name and score. The assistant quotes reviews, so it stays behind a login.

It also can't tell us everything. There are no clicks, so we don't know what people saw and skipped. We know when a review was written, but not when the game was bought. Prices are from 2023. And past reviews can't show whether a real customer would buy more, you'd need an A/B test in a real shop for that.

So far we've only run the code on made-up data. The real download, Cloud Run, Kubernetes and a real LLM still have to be tried.

## Later

Eight weeks isn't enough for everything a real team would have. This is what we left out, with a guess at the hours. Real-time serving is what we'd do first.

- Real-time serving with Redis, ONNX and load tests (36 h)
- Automatic deployment (2 h)
- Updating the taste text after each new review, and checking if that helps (4 h)
- Simulated customers for testing the assistant (6 h)
- DCN as a deep ranking model (8 h)
- logQ correction, SASRec, approximate search (30 h)
- Retraining, canary releases, monitoring (36 h)
