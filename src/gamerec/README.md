# The code: `src/gamerec/`

Everything the service is made of. The files here belong to the recommender. The AI part has its own folder, [`ai/`](ai/README.md).

**Given** means finished code: read it, there is no need to change it. A name with a number means that this person fills in the blanks of that exercise.

## Structure

```text
src/gamerec/
├── ratings.py      Loads the ratings and checks whether they can be trusted
├── products.py     Cleans the product and review files, and recognises the console from the text
├── split.py        Cuts the ratings at two moments and proves that nothing from the future leaks
├── metrics.py      Scores lists with Recall@K and NDCG@K, and compares two models with an interval
├── popularity.py   The simplest recommender: the same popular products for everybody
├── periods.py      Decides who is judged on what, so every model is compared in the same way
├── als.py          First personal model, ALS
├── two_tower.py    Neural model with one side for users and one for products
├── images.py       Joins text and picture vectors, and finds pictures with words
├── ranker.py       Small ranking model that cuts 100 candidates to 20
├── api.py          The public web service
├── smoke.py        Calls a deployed address and reports wrong answers
├── paths.py        Where data and results are kept
└── ai/             Tastes, review search, tools, agent and assistant
```

## How the files connect

```mermaid
flowchart LR
    raw[(Raw files)] --> ratings[ratings.py] --> split[split.py] --> periods[periods.py]
    raw --> products[products.py]
    periods --> pop[popularity.py] --> cand[(100 candidates)]
    periods --> als[als.py] --> cand
    periods --> tt[two_tower.py] --> cand
    images[images.py] --> tt
    cand --> ranker[ranker.py] --> top[(20 products)]
    top --> api[api.py]
    top --> ai[ai/]
    products --> ai
    cand --> metrics[metrics.py]
    top --> metrics
```

1. **Data.** `ratings.py` loads, `split.py` cuts by date, and `periods.py` decides who is judged on what.
2. **Candidates.** `popularity.py`, `als.py` and `two_tower.py` each pick 100 of 26,000 products per user. You keep the best one.
3. **Ranking.** `ranker.py` puts the best 20 first.
4. **Service.** `api.py` returns these lists. The code in `ai/` reorders them by taste.
5. **Measurement.** `metrics.py` scores every list in the same way.

Most files do not import each other. The commands in [`scripts/`](../../scripts/README.md) call them in this order and pass files between them. The formats are in [Data formats](../../docs/data_formats.md).

## What each file does

| File | What it does | Takes in | Gives out | Written by | Tests |
|---|---|---|---|---|---|
| [`ratings.py`](ratings.py) | Loads the ratings and checks whether they can be trusted | Ratings file | One clean table, a summary | Recommender (0-1) | [`test_ratings.py`](../../tests/test_ratings.py) |
| [`products.py`](products.py) | Cleans the product and review files, and recognises the console from the text | Raw files | Tables of products, reviews, picture links | Given | [`test_products.py`](../../tests/test_products.py) |
| [`split.py`](split.py) | Cuts the ratings at two moments and proves that nothing from the future leaks | Ratings | Training, validation and test tables | Recommender (0-2) | [`test_split.py`](../../tests/test_split.py) |
| [`metrics.py`](metrics.py) | Scores lists with Recall@K and NDCG@K, and compares two models with an interval | Lists, liked products | Scores | AI tools (0-3) | [`test_metrics.py`](../../tests/test_metrics.py) |
| [`popularity.py`](popularity.py) | The simplest recommender: the same popular products for everybody | Training ratings | One list per user | Recommender (0-4) | [`test_popularity.py`](../../tests/test_popularity.py) |
| [`periods.py`](periods.py) | Decides who is judged on what, so every model is compared in the same way | All ratings | Users, answers, saved lists | Given | – |
| [`als.py`](als.py) | First personal model, ALS | Likes | Vectors for users and products, top lists | Recommender (1-1, 1-2) | [`test_als.py`](../../tests/test_als.py)<br>[`test_recommend.py`](../../tests/test_recommend.py) |
| [`two_tower.py`](two_tower.py) | Neural model with one side for users and one for products | Likes, text and picture vectors | Vectors in one shared space | Recommender (2-1) | [`test_two_tower.py`](../../tests/test_two_tower.py) |
| [`images.py`](images.py) | Joins text and picture vectors, and finds pictures with words | Vectors | One content vector per product | AI tools (2-9) | [`test_images.py`](../../tests/test_images.py) |
| [`ranker.py`](ranker.py) | Small ranking model that cuts 100 candidates to 20 | Candidates, earlier ratings | The best 20 per user | Recommender (3-2) | [`test_ranker.py`](../../tests/test_ranker.py) |
| [`api.py`](api.py) | The public web service. Looks up lists that were computed in advance | `artifacts/recommendations.jsonl` | JSON | Recommender (1-3) | [`test_api.py`](../../tests/test_api.py) |
| [`smoke.py`](smoke.py) | Calls a deployed address and reports wrong answers | URL | List of problems | Together (1-4) | [`test_smoke.py`](../../tests/test_smoke.py) |
| [`paths.py`](paths.py) | Where data and results are kept. `GAMEREC_HOME=sample` switches to the invented shop | – | Paths | Given | – |

The file `__init__.py` is empty. It tells Python that the folder is a package.
