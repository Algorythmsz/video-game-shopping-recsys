# Exercise 0-2. Split by time and prevent leakage (about 3 hours)

**You write:** `split_by_time` and `check_no_leakage` in `src/gamerec/split.py`  
**Needed first:** nothing. The test on the downloaded data runs once exercise 0-1 is done.  
**Check:** `python scripts/course.py check 0-2`

## Why it matters

A recommender learns from the past and has to predict the future. If one future rating gets into the training data, the score looks better than it is, and you only find out after the launch. This is data leakage.

| Way to split | Problem |
|---|---|
| Random | You learn from reviews of 2022 to predict 2021 |
| Hold out each user's last product | One user's last review may be from 2015 and another's from 2023, so the model learns from the future of the first |
| **The same two moments for everybody** | Matches a real launch. The price: some people appear for the first time in the test period |

We use the official moments of the dataset, so results can be compared with other work:

| Part | Time (UTC) | Used for | About |
|---|---|---|---|
| Train | before August 11, 2021 | fitting the model | 737,000 ratings |
| Validation | until July 16, 2022 | choosing settings and prompts | 35,000 |
| Test | after that | the score, once at the end | 43,000 |

For the final test the model may learn from train **and** validation. `src/gamerec/periods.py` takes care of this for every model in the same way. Read it when your tests pass.

## Hints (take one at a time when stuck)

1. Both moments belong to the later part. So which side gets `<` and which `>=`?
2. You do not need to compare every pair of rows to find an overlap. One time from each side is enough.
3. The `max()` of an empty column is not a number, and comparing with it is always False. An unchecked empty table therefore passes silently.

## Interview questions

- Why does holding out each user's last product inflate the score?
- What can still leak after a split by time? (Think of `average_rating` in the product file.)
- The 5-core filter looked at all ratings, also later ones. Is that leakage? How much does it matter?
