# 0-1: Loading the ratings

*Week 1, recommender side, about 2 hours. Code: `load_ratings` and `summarize_ratings` in [`ratings.py`](../src/gamerec/ratings.py). Tests: `python scripts/course.py check 0-1`*

This is the least exciting exercise and probably the one that can hurt us most. If a product number loses a leading zero, or we read milliseconds as seconds, nothing crashes. We just get wrong results for eight weeks and don't notice.

So we write a loader that gives us one clean table, and a short summary we can compare with the published numbers.

## Which ratings do we use?

The video games part of [Amazon Reviews 2023](https://amazon-reviews-2023.github.io/) has about 4.6 million ratings from 2.8 million people. Most of those people rated exactly one thing, which doesn't leave much to learn from. The authors also publish a 5-core version, where every user and every product has at least 5 ratings:

| | What you get | What's the catch |
|---|---|---|
| All ratings | Everybody is in there | Hardly any history per person |
| 5-core (we use this) | 95,000 users, 26,000 products, 815,000 ratings, and scores that can be compared with other people's work | Only about 3% of all users, and the most active ones, so the scores look better than they'd be for everybody |

It has four columns: `user_id`, `parent_asin`, `rating` and `timestamp`. The `parent_asin` is the number of the product family. Different colours or editions share one, and the authors tell you to use it.

```bash
bash scripts/download_data.sh --ratings-only
PYTHONPATH=src python -c "from gamerec.ratings import *; print(summarize_ratings(load_ratings('data/raw/ratings_5core.csv.gz')))"
```

If the download doesn't work yet, `python scripts/make_sample_data.py` makes up a small shop with the same columns in `sample/data/raw/`.

The dataset has no stated licence, so the files stay on your computer. `data/` and `sample/` are both in `.gitignore`.

When the tests pass, fill in the first part of [`notes/01_data.md`](../notes/01_data.md) and compare with the numbers above. If they're far off, find out why before doing anything else.

## If you're stuck

1. pandas guesses types. A product number made of digits only becomes a number, and `0439394422` loses its zero. `read_csv` has an argument for that.
2. `sort_values` can shuffle rows that have the same time. One value of `kind` keeps their order.
3. The times have 13 digits. Which unit is that? `pd.to_datetime` wants to know.
4. pandas can find rows that repeat an earlier one, and you can tell it which columns to look at.

## Interview questions

- Why did you train on a dense part of the data, and what does that mean for your scores?
- A review has a timestamp. What does it tell you about when the product was bought?
