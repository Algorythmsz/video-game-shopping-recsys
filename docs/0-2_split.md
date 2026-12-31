# 0-2: Splitting by time

*Week 2, recommender side, about 3 hours. Code: `split_by_time` and `check_no_leakage` in [`split.py`](../src/gamerec/split.py). Tests: `python scripts/course.py check 0-2`*

A recommender learns from the past to predict the future, so we evaluate it the same way. If even a few ratings from the test period end up in the training data, scores rise for the wrong reason. This is called leakage, and you usually don't catch it until after launch.

There are several ways to split ratings, and the most common ones have flaws:

| | What goes wrong |
|---|---|
| Random | Learns from 2022 data to predict 2021 |
| Hide each user's last product | One person's last review is from 2015 and another's is from 2023, so the model sees the first user's future |
| Two fixed dates for everyone (we use this) | Nothing leaks, though some users appear for the first time in the test period with no history |

The third approach is closest to how a real store launches a model. We use the dataset's official split dates so our results are comparable to other benchmarks:

| Part | When (UTC) | What for | Ratings |
|---|---|---|---|
| Train | before August 11, 2021 | fitting the model | about 737,000 |
| Validation | until July 16, 2022 | choosing settings and prompts | about 35,000 |
| Test | after that | final evaluation, run once at the end | about 43,000 |

For the final test, a model may train on train and validation together. [`periods.py`](../src/gamerec/periods.py) handles this consistently for every model—it's worth reading once your tests pass.

## If you're stuck

1. Both cutoff dates belong to the later split. Which side gets `<` and which gets `>=`?
2. You don't have to compare every pair of rows to detect an overlap. One timestamp from each side is enough.
3. The `max()` of an empty column isn't a number, and comparing anything with it returns `False`, so an empty table can silently slip past your check.

## Interview questions

- Why does hiding each user's last product make the score look better than it is?
- What can still leak after you split by time? Think of `average_rating` in the product file.
- The 5-core filter looked at all ratings, including later ones. Is that leakage, and how bad is it?
