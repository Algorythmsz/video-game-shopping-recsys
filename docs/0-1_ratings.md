# 0-1: Loading the ratings

*Week 1, recommender side, about 2 hours. Code: `load_ratings` and `summarize_ratings` in [`ratings.py`](../src/gamerec/ratings.py). Tests: `python scripts/course.py check 0-1`*

This is the least exciting exercise and probably the one that can hurt us the most. If a product ID loses a leading zero, or we read milliseconds as seconds, nothing crashes—we just get wrong results for eight weeks without noticing.

So we'll write a loader that produces one clean table, along with a short summary we can check against the published numbers.

## Which ratings do we use?

The video games split of [Amazon Reviews 2023](https://amazon-reviews-2023.github.io/) has about 4.6 million ratings from 2.8 million people. Most of those people rated exactly one item, which doesn't leave much to learn from. The authors also publish a 5-core version, where every user and every product has at least 5 ratings:

| | What you get | What's the catch |
|---|---|---|
| All ratings | Everyone is included | Hardly any history per person |
| 5-core (we use this) | 95,000 users, 26,000 products, 815,000 ratings, and scores comparable with published work | Only about 3% of all users—and the most active ones—so scores look better than they would across the whole population |

It has four columns: `user_id`, `parent_asin`, `rating`, and `timestamp`. `parent_asin` is the ID of the product family—different colors or editions share the same one, and the dataset authors recommend using it.

```bash
bash scripts/download_data.sh --ratings-only
PYTHONPATH=src python -c "from gamerec.ratings import *; print(summarize_ratings(load_ratings('data/raw/ratings_5core.csv.gz')))"
```

If the download doesn't work yet, `python scripts/make_sample_data.py` generates a small sample shop with the same columns in `sample/data/raw/`.

The dataset has no stated license, so keep the files local. Both `data/` and `sample/` are in `.gitignore`.

When the tests pass, fill in the first part of [`notes/01_data.md`](../notes/01_data.md) and compare your output with the numbers above. If they're far off, figure out why before doing anything else.

## If you're stuck

1. pandas infers column types automatically. A product ID made only of digits gets parsed as an integer, so `0439394422` loses its leading zero. `read_csv` has an argument for that.
2. `sort_values` can reorder rows that share the same timestamp. One value of `kind` preserves their original order.
3. The timestamps have 13 digits. Which unit is that? `pd.to_datetime` needs to know.
4. pandas can flag duplicate rows, and you can tell it which columns to check.

## Interview questions

- Why did you train on a dense part of the data, and what does that mean for your scores?
- A review has a timestamp. What does it tell you about when the product was bought?
