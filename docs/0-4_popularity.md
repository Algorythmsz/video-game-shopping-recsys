# Exercise 0-4. Popularity and the first score (about 2 hours)

**You write:** `popular_products`, `well_rated_products` and `recommend_popular` in `src/gamerec/popularity.py`  
**Needed first:** for the script, exercises 0-1 to 0-3. The tests need nothing.  
**Check:** `python scripts/course.py check 0-4`

## Why it matters

"Show everybody the bestsellers" costs nothing and is hard to beat. A model that cannot beat it is not worth running. The same list is also the answer for customers we know nothing about, and for the day the model breaks.

## Options

| List | Good | Bad |
|---|---|---|
| Most likes, all time | Stable | Full of old games |
| **Most likes, recent days** | Follows what is new | Noisy if the window is short |
| Best average rating | Quality counts | One 5-star review puts an unknown product at the top |
| Smoothed average rating | Fixes that | You must choose how strong the smoothing is |

You build all of them, and the validation period decides.

## The smoothing

Give every product `strength` invented ratings of average quality before you compute its mean. A product with one rating stays close to the average. A product with 500 ratings hardly notices.

## Then

```bash
python scripts/run_baseline.py          # writes results/baseline.json
```

Run it twice. Both files must be identical. Fill in [`notes/02_baseline.md`](../notes/02_baseline.md). The output has a separate score for users with 0, 1 to 4, 5 to 9 and 10 or more earlier ratings. Report them separately, because an average hides the new customers.

## Hints (take one at a time when stuck)

1. Python sorts tuples from left to right. `(-likes, product_id)` gives the highest number first and breaks ties by ID.
2. "The latest rating" is about all ratings, not only the likes.
3. The average in the smoothing formula is taken over all ratings, not over the averages of the products.
4. A user with many products can have seen the whole top 10. So keep walking down the list until you have k.

## Interview questions

- Your model beats popularity by 2%. Would you launch it?
- Why does a popularity list look better offline than it feels to a customer?
