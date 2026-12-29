# Exercise 0-1. Load the ratings and check them (about 2 hours)

**You write:** `load_ratings` and `summarize_ratings` in `src/gamerec/ratings.py`  
**Needed first:** nothing.  
**Check:** `python scripts/course.py check 0-1`

## Why it matters

Everything later stands on this table. A wrong column, a lost zero in a product number or a time in the wrong unit does not crash. It quietly makes every result wrong.

## The data

The video games part of [Amazon Reviews 2023](https://amazon-reviews-2023.github.io/) holds about 4.6 million ratings by 2.8 million people for 137,000 products. We train on the **5-core** version: only users and products with at least 5 ratings. That is about 95,000 users, 26,000 products and 815,000 ratings, with only four columns: `user_id`, `parent_asin`, `rating`, `timestamp`.

| Option | Good | Bad |
|---|---|---|
| All ratings | Nobody is left out | Most people have a single rating, so there is no history to learn from |
| **5-core, for training and scores** | Every user has some history, and results can be compared with others | About 3% of all users, the most active ones. Scores look better than they would for everybody |

`parent_asin` is the number of the product family. Colours and editions of the same product share it, and the makers of the dataset say to use it.

```bash
bash scripts/download_data.sh --ratings-only
PYTHONPATH=src python -c "from gamerec.ratings import *; print(summarize_ratings(load_ratings('data/raw/ratings_5core.csv.gz')))"
```

No download yet? `python scripts/make_sample_data.py` invents a small shop with the same columns in `sample/data/raw/`.

**The dataset states no licence.** Keep the files on your computer. `data/` and `sample/` are in `.gitignore`, so they are not uploaded by accident.

## Then

Fill in [`notes/01_data.md`](../notes/01_data.md), first section. Compare your numbers with the ones above. If they differ a lot, find out why before you go on.

## Hints (take one at a time when stuck)

1. pandas guesses types. A product number made only of digits becomes a number, and `0439394422` loses its zero. `read_csv` has an argument for that.
2. `sort_values` may reorder rows with equal times. One value of its argument `kind` keeps their order.
3. The times have 13 digits. What unit is that? `pd.to_datetime` needs to know.
4. pandas can find rows that repeat an earlier row, and you can tell it which columns to compare.

## Interview questions

- Why do we train on a dense part of the data, and what must we say about the scores because of it?
- What is the time of a review, and how does it differ from the time of the purchase?
