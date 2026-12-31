# The code

This is the package itself. The files here are the recommender, and the AI part has its own folder, [`ai/`](ai/README.md).

Some files are finished and marked "given". You don't have to change them, but do read them. The others have blanks, and the table at the end says who fills them in and in which exercise.

## Structure

```text
src/gamerec/
├── ratings.py      Loads the ratings and checks if we can trust them
├── products.py     Cleans the product and review files and finds the console in the text
├── split.py        Cuts the ratings at two dates and checks that nothing from the future leaks
├── metrics.py      Recall@K, NDCG@K, and an interval for the difference between two models
├── popularity.py   The simplest recommender, the same popular products for everybody
├── periods.py      Decides which users and products we score, the same for every model
├── als.py          ALS, the first model with personal lists
├── two_tower.py    Neural model with one side for users and one for products
├── images.py       Joins text and picture vectors, and finds pictures with words
├── ranker.py       Small ranking model that cuts 100 candidates to 20
├── api.py          The public web service
├── database.py     The same lists in PostgreSQL, and a vector search with pgvector
├── schema.sql      The tables for database.py
├── smoke.py        Calls a deployed URL and reports wrong answers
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
    top --> db[database.py]
    products --> ai
    cand --> metrics[metrics.py]
    top --> metrics
```

The ratings come in through `ratings.py`, `split.py` cuts them by date, and `periods.py` decides which users and products we score. `popularity.py`, `als.py` and `two_tower.py` each pick 100 of the 26,000 products per user, and we keep whichever does best. From those, `ranker.py` picks the 20 that `api.py` can serve and that the code in `ai/` reorders by taste. `metrics.py` scores all of these lists the same way.

Most of these files don't import each other. The commands in [`scripts/`](../../scripts/README.md) call them in this order and pass files between them, in the formats described in [data formats](../../docs/data_formats.md).

## File by file

| File | What it does | In | Out | Who | Tests |
|---|---|---|---|---|---|
| [`ratings.py`](ratings.py) | Loads the ratings and checks if we can trust them | Ratings file | One clean table, a summary | Recommender (0-1) | [`test_ratings.py`](../../tests/test_ratings.py) |
| [`products.py`](products.py) | Cleans the product and review files and finds the console in the text | Raw files | Tables of products, reviews, picture links | Given | [`test_products.py`](../../tests/test_products.py) |
| [`split.py`](split.py) | Cuts the ratings at two dates and checks that nothing from the future leaks | Ratings | Training, validation and test tables | Recommender (0-2) | [`test_split.py`](../../tests/test_split.py) |
| [`metrics.py`](metrics.py) | Recall@K, NDCG@K, and an interval for the difference between two models | Lists, liked products | Scores | AI tools (0-3) | [`test_metrics.py`](../../tests/test_metrics.py) |
| [`popularity.py`](popularity.py) | The simplest recommender, the same popular products for everybody | Training ratings | One list per user | Recommender (0-4) | [`test_popularity.py`](../../tests/test_popularity.py) |
| [`periods.py`](periods.py) | Decides which users and products we score, the same for every model | All ratings | Users, answers, saved lists | Given | – |
| [`als.py`](als.py) | ALS, the first model with personal lists | Likes | Vectors for users and products, top lists | Recommender (1-1, 1-2) | [`test_als.py`](../../tests/test_als.py)<br>[`test_recommend.py`](../../tests/test_recommend.py) |
| [`two_tower.py`](two_tower.py) | Neural model with one side for users and one for products | Likes, text and picture vectors | Vectors in one shared space | Recommender (2-1) | [`test_two_tower.py`](../../tests/test_two_tower.py) |
| [`images.py`](images.py) | Joins text and picture vectors, and finds pictures with words | Vectors | One content vector per product | AI tools (2-9) | [`test_images.py`](../../tests/test_images.py) |
| [`ranker.py`](ranker.py) | Small ranking model that cuts 100 candidates to 20 | Candidates, earlier ratings | The best 20 per user | Recommender (3-2) | [`test_ranker.py`](../../tests/test_ranker.py) |
| [`api.py`](api.py) | The public web service. Looks up lists we computed beforehand | `artifacts/recommendations.jsonl` | JSON | Recommender (1-3) | [`test_api.py`](../../tests/test_api.py) |
| [`database.py`](database.py) | Keeps the lists of several models in PostgreSQL and searches review vectors. The public API doesn't use it | Lists, review vectors | Tables, lists, review ids | Recommender (3-7) | [`test_database.py`](../../tests/test_database.py) |
| [`schema.sql`](schema.sql) | The tables for `database.py` | – | – | Given | – |
| [`smoke.py`](smoke.py) | Calls a deployed URL and reports wrong answers | URL | List of problems | Together (1-4) | [`test_smoke.py`](../../tests/test_smoke.py) |
| [`paths.py`](paths.py) | Where data and results are kept. `GAMEREC_HOME=sample` switches to the made-up shop | – | Paths | Given | – |

`__init__.py` is empty. Python needs it to treat the folder as a package.
