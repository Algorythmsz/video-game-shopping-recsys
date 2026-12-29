# Exercise 0-1b. One page of data analysis (about 2 hours)

**You write:** the second section of [`notes/01_data.md`](../notes/01_data.md). There is no code to hand in.  
**Needed first:** exercise 0-1, or your own `pandas.read_csv`.

## Why it matters

The page answers one question: **what in this data could mislead us later?** Plots without that question are decoration.

## Steps

1. Build the clean tables. This needs the full download, about 1 GB. (30 min, mostly waiting)

   ```bash
   bash scripts/download_data.sh
   python scripts/prepare_data.py
   ```

2. Answer the questions in the note, one or two lines each. (1 h)
3. Read 30 reviews with 5 stars and 30 with 1 or 2 stars. Do they talk about the game, or about the delivery? (30 min)

## What to look at

| Question | Why we ask |
|---|---|
| How many ratings does the median user have? And the median product? | Models fail quietly for people and products with little history |
| What share of ratings are 4 or 5 stars? | It is our definition of "liked" |
| How many users in the test period appear for the first time? | Only popular products can be shown to them |
| How many products have a platform, a price, a description, a picture? | Filters, embeddings and the assistant depend on them |
| How long is a typical review? | The taste text in week 6 can only be as good as these texts |

`prepare_data.py` prints the shares. It recognises the platform from the categories, or else from the title. Check 20 products by hand: is it right?

## What was left out on purpose

`average_rating`, `rating_number`, `bought_together` and `helpful_vote` are not in the clean tables. They were collected in 2023, after the test period. Whoever sees them knows which products became popular later. `price` is from 2023 too. It stays for the price filter, but no model uses it.

## Interview questions

- Which column would have made our scores look great and be wrong?
- What does this dataset not tell us that a real shop would know?
