# 0-4: The popular list

*Week 2, recommender side, about 2 hours. Code: `popular_products`, `well_rated_products` and `recommend_popular` in [`popularity.py`](../src/gamerec/popularity.py). Tests: `python scripts/course.py check 0-4`*

The simplest recommender shows everybody the bestsellers. It costs nothing, it never breaks, and a lot of fancy models have trouble beating it. If ours can't, there's no point in running it.

We'd need this list anyway. It's what we show to people we know nothing about, and what the service falls back to when a model fails.

"Popular" can mean different things though:

| | Good | Bad |
|---|---|---|
| Most likes ever | Stable | Full of old games |
| Most likes in the last months | Follows what's new | Noisy if the window is short |
| Best average rating | Quality counts | One 5-star review puts an unknown product on top |
| Best average, smoothed | Fixes that | You have to choose how much to smooth |

We build all of them and let the validation period pick.

Smoothing sounds complicated but isn't. Before you compute a product's average, you give it a few made-up ratings of average quality (`strength` says how many). A product with one real rating stays near the average, and one with 500 ratings barely moves.

The script needs exercises 0-1 to 0-3, the tests don't.

```bash
python scripts/run_baseline.py          # writes results/baseline.json
```

Run it twice and check that both files are the same. Then fill in [`notes/02_baseline.md`](../notes/02_baseline.md). You'll see separate scores for users with 0, 1 to 4, 5 to 9, and 10 or more earlier ratings. Keep them separate, because in an average the new customers disappear.

## If you're stuck

1. Python sorts tuples from left to right. `(-likes, product_id)` puts the highest number first and breaks ties by ID.
2. "The latest rating" means of all ratings, not only of the likes.
3. The average in the smoothing formula is over all ratings, not over the products' averages.
4. Somebody with many products may have seen the entire top 10. Keep walking down the list until you have k.

## Interview questions

- Your model beats popularity by 2%. Do you launch it?
- Why does a popularity list look better in an offline test than it feels to a customer?
