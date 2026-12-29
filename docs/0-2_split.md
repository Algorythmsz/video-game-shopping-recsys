# 0-2: Splitting by time

*Week 2, recommender side, about 3 hours. Code: `split_by_time` and `check_no_leakage` in [`split.py`](../src/gamerec/split.py). Tests: `python scripts/course.py check 0-2`*

A recommender learns from the past and has to guess the future, so we test it the same way. If even a few ratings from the test period end up in the training data, the score goes up for no good reason. This is called leakage, and you usually find out after launch.

There are a few ways to split, and the common ones have problems:

| | What goes wrong |
|---|---|
| Random | You learn from 2022 to predict 2021 |
| Hide each user's last product | One person's last review is from 2015, another's from 2023. The model gets to see the future of the first one |
| Two fixed dates for everybody (we use this) | Nothing leaks, but some people appear for the first time in the test period and we know nothing about them |

The third one is closest to how a shop would launch a model. We take the official dates of the dataset, so we can compare with others:

| Part | When (UTC) | What for | Ratings |
|---|---|---|---|
| Train | before August 11, 2021 | fitting the model | about 737,000 |
| Validation | until July 16, 2022 | choosing settings and prompts | about 35,000 |
| Test | after that | the score, once, at the end | about 43,000 |

For the final test a model may learn from train and validation together. [`periods.py`](../src/gamerec/periods.py) handles this in the same way for every model. It's worth reading once your tests pass.

## If you're stuck

1. Both dates belong to the later part. Which side gets `<` and which gets `>=`?
2. You don't have to compare every pair of rows to find an overlap. One time from each side will do.
3. The `max()` of an empty column isn't a number, and comparing anything with it gives False. So an empty table can slip through your check without a word.

## Interview questions

- Why does hiding each user's last product make the score look better than it is?
- What can still leak after you split by time? Think of `average_rating` in the product file.
- The 5-core filter looked at all ratings, including later ones. Is that leakage, and how bad is it?
