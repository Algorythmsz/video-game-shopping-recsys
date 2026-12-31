# 0-4: The popular list

*Week 2, recommender side, about 2 hours. Code: `popular_products`, `well_rated_products`, and `recommend_popular` in [`popularity.py`](../src/gamerec/popularity.py). Tests: `python scripts/course.py check 0-4`*

The simplest recommender shows everyone the bestsellers. It costs nothing, never breaks, and plenty of fancy models struggle to beat it. If ours can't, there's no point in running it.

We need this list anyway: it's what we show to users we know nothing about, and what the service falls back to when a model fails.

"Popular" can mean different things, though:

| | Good | Bad |
|---|---|---|
| Most likes ever | Stable | Dominated by older games |
| Most likes in recent months | Tracks what's new | Noisy if the window is short |
| Best average rating | Quality counts | A single 5-star review puts an obscure product on top |
| Best average, smoothed | Fixes that | Requires choosing how much to smooth |

We build all of them and let the validation split decide.

Smoothing sounds complicated, but it isn't. Before computing a product's average, you add a few synthetic ratings equal to the overall average (`strength` sets how many). A product with one real rating stays near the global mean, while one with 500 ratings barely moves.

The script depends on exercises 0-1 through 0-3, though the unit tests don't.

```bash
python scripts/run_baseline.py          # writes results/baseline.json
```

Run it twice and verify that both files are identical. Then fill in [`notes/02_baseline.md`](../notes/02_baseline.md). You'll see separate scores for users with 0, 1 to 4, 5 to 9, and 10 or more earlier ratings. Keep those buckets separate—in a single overall average, new customers disappear.

## If you're stuck

1. Python sorts tuples from left to right. `(-likes, product_id)` puts the highest count first and breaks ties by ID.
2. "The latest rating" means across all ratings, not just likes.
3. The average in the smoothing formula is over all ratings, not the average of per-product averages.
4. A user with many ratings may have already seen the entire top 10. Keep walking down the list until you have k items.

## Interview questions

- Your model beats popularity by 2%. Do you launch it?
- Why does a popularity list look better in an offline test than it feels to a customer?
