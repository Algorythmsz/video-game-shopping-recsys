# Video game shopping assistant

**From recommendations that know only what you bought, to recommendations that understand why you like it. And then: is that worth the cost?**

This is an eight-week project for two developers. You build a recommendation service and an AI assistant for an online shop that sells video games, consoles and accessories, and put them online. It does three things for a customer:

- **Suggests products** they will probably enjoy, based on what they rated before.
- **Answers requests in words**, such as "a game under $30 to play with a friend", with the review behind every reason.
- **Remembers tastes**, but only after the customer says yes.

> **Status:** this repository holds the plan, starter code and tests. The two developers fill in the rest from January 4 to February 28, 2027.

## Why an agent?

Two people give the same racing game five stars. One loves playing it with a friend on the sofa. The other loves how real the driving feels. A model that sees only stars treats them as the same customer.

The reasons are in their reviews. Reading reviews of 26,000 products for every customer would be slow and expensive, so the work is shared:

| | Recommender | Agent |
|---|---|---|
| Job | Cuts 26,000 products to 20 | Reorders these 20 and says why |
| Reads | Ratings, popularity, vectors of text and pictures | The person's taste in words, reviews, product facts |
| Strength | Fast and cheap | Understands text, and looks up what is missing |

The agent may only choose from what the recommender or the search returns. Code checks price and console. If the agent fails, the customer sees the recommender's order.

**The question:** is the agent's order better, and worth its time and money? You compare four ways to order the same 20 products and report the answer, even if it is no.

## How it works

```mermaid
flowchart LR
    R[(Ratings)] --> C[100 candidates<br/>ALS, Two-Tower] --> K[Best 20<br/>ranking model]
    V[(Reviews)] --> T[Taste in words<br/>written once by an LLM]
    K --> A[Reorder by taste<br/>agent]
    T --> A
    V --> S[Review search] --> A
    K --> P[Public API]
    A --> H[Shopping assistant<br/>behind a login]
    U[Request in words] --> H
```

## The eight weeks

| Week | Recommender developer | AI tools developer | Together |
|---|---|---|---|
| [1. Understand the whole path first](weeks/week1.md) | Load and check the ratings | Draft requirements | Study the whole path, set the goal |
| [2. Data, a fair test and the first score](weeks/week2.md) | Split by date, popular list | Data analysis, metrics | Check the metrics by hand |
| [3. First model and API](weeks/week3.md) | ALS model, API | Text vectors, product and review tools | Agree on what the API returns |
| [4. Online: Docker, Cloud Run and Kubernetes](weeks/week4.md) | One deployment alone | One deployment alone | Docker, Cloud Run, Kubernetes lab |
| [5. Deep learning, embeddings and review search](weeks/week5.md) | Two-Tower, switch the service | Picture vectors, review search | Read the comparison with ALS |
| [6. Ranking and tastes in words](weeks/week6.md) | Ranking model, reordering 1 | Taste text, reordering 2 | A/B test design |
| [7. The agent, and the big comparison](weeks/week7.md) | Fairness check | Price and console filters | Reordering agent, four-way comparison |
| [8. Assistant, verdict and demo](weeks/week8.md) | Self-check of answers | 30 test requests | Assistant, report, demo |

Plan 13 to 14 hours a week each. [All weeks, dates and what to drop if you fall behind](weeks/README.md). You read and approve each other's code: [Working together](docs/working_together.md).

## Start here

You need Git and Python 3.13. Docker follows in week 4, and an API key for an LLM in week 6.

```bash
git clone https://github.com/Algorythmsz/video-game-shopping-recsys.git
cd video-game-shopping-recsys
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt -c constraints.txt
python scripts/course.py                  # where you are
python scripts/make_sample_data.py        # an invented shop to try things on
```

Then open [week 1](weeks/week1.md). It starts with [how a recommender is built](study/README.md), before any code.

Functions you write contain `raise NotImplementedError  # TODO …`. Tests tell you when they work:

```bash
python scripts/course.py check 1          # the tests of week 1
```

**Tests of exercises you have not started fail. That is expected.** On GitHub, only finished exercises are tested. No solutions are included.

## Where things are

Every folder has a README that explains its files and how they connect.

```text
video-game-shopping-recsys/
├── weeks/          start here: one guide per week
├── study/          how a recommender is built, step by step
├── discussions/    one question to argue about per week
├── docs/           one guide per exercise, and background
├── src/gamerec/    the code
│   ├── (files)     data, models, ranking, metrics, API
│   └── ai/         tastes, review search, tools, agent, assistant
├── scripts/        commands: download, train, compare, publish
├── tests/          checks for every exercise
├── evals/ai/       requests and questions that test the assistant
├── notes/          what you found, and the verdict on AI
├── project/        goals, decisions, speed and cost
├── deploy/         Docker and Kubernetes
├── course.json     exercises, owners and weeks, read by scripts/course.py
└── .github/        automatic checks, forms for issues and pull requests
```

| Folder | Its README | Folder | Its README |
|---|---|---|---|
| `weeks/` | [The eight weeks](weeks/README.md) | `scripts/` | [Commands](scripts/README.md) |
| `study/` | [Study plan](study/README.md) | `tests/` | [Tests](tests/README.md) |
| `discussions/` | [Topics](discussions/README.md) | `notes/` | [Results](notes/README.md) |
| `docs/` | [Guides](docs/README.md) | `project/` | [Decisions](project/README.md) |
| `src/gamerec/` | [Code](src/gamerec/README.md), [AI code](src/gamerec/ai/README.md) | `deploy/` | [Running the service](deploy/README.md) |

**How they work together.** A weekly guide points to exercises in `docs/`. You fill in `src/gamerec/` until `tests/` pass. The commands in `scripts/` run your code on the data. You write what the numbers mean in `notes/`, and turn that into decisions in `project/`.

| File at the top | What it is for |
|---|---|
| `requirements.txt` | Packages for weeks 1 to 4 and the tests |
| `requirements-api.txt` | Packages of the API, also used by Docker |
| `requirements-models.txt` | Packages for training, from week 5 |
| `requirements-ai.txt` | Packages of the AI part |
| `constraints.txt` | Exact versions that work together |
| `pyproject.toml` | Settings for the tests |

## The data

The video games part of [Amazon Reviews 2023](https://amazon-reviews-2023.github.io/), collected by the McAuley Lab at UC San Diego.

| | Users | Products | Ratings | Used for |
|---|---|---|---|---|
| Everything | 2.8 million | 137,000 | 4.6 million | Review texts |
| Users and products with at least 5 ratings | 94,800 | 25,600 | 814,600 | Training and testing |

**The dataset states no licence.** This repository therefore holds no reviews, pictures or product files, and `.gitignore` blocks them. The public API shows only product number, name and score. The assistant quotes reviews, so it stays behind a login.

## What this project cannot show

- **How real customers react.** There are none. Everything is tested on past reviews.
- **What people saw but ignored.** The data has no clicks.
- **When people bought.** You know the time of the review, not of the purchase.
- **Today's prices.** They were collected in 2023.

The course files were tested with invented data only. The first run on the real data, on a real cloud account and with a real LLM is yours, so check those steps early.

## Where to go next

None of this is in the eight weeks, and there are no guides for it here. Hours are estimates.

| Topic | What you could say afterwards | Hours |
|---|---|---|
| Automatic deployment | Approved code goes online by itself | 2 |
| Tastes over time | I measured whether updating the taste after each new review helps | 4 |
| Simulated customers | I tested the assistant with hundreds of made-up conversations | 6 |
| Deep ranking (DCN) | I trained a model that learns combinations of features | 8 |
| More candidate models (logQ correction, SASRec, approximate search) | I corrected popularity bias and used the order of purchases | 30 |
| Real-time serving (Redis, ONNX, load tests) | An action from seconds ago changes the next list | 36 |
| Automatic operations (retraining, canary releases, monitoring) | A bad model is stopped without a person | 36 |

If you do only one, choose real-time serving.
