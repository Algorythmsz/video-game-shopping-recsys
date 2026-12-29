# 3-2: From 100 to 20

*Week 6, recommender side, about 4 hours. Code: `shared_platform_rate`, `label_candidates` and `top_k_per_user` in [`ranker.py`](../src/gamerec/ranker.py). Tests: `python scripts/course.py check 3-2`. The script needs saved candidates from week 3 or 5.*

Why do we need a second model? The first one has to get through 26,000 products, so it can't look at any of them closely. This one only sees 100 and can use more, like how popular a product is right now, how old it is, and whether the customer owns that console at all.

The 20 it keeps are all the agent will ever see. If a good product doesn't make it, no prompt is going to bring it back.

| | Good | Bad |
|---|---|---|
| Rules by hand | Everybody understands them | Somebody has to keep adjusting them |
| Logistic regression | Easy to read | Misses combinations |
| LightGBM with LambdaRank (we use this) | Strong on tables like this, trains in seconds, learns the order directly | No text, no IDs |
| Deep network (DCN) | Learns combinations of IDs and text | More data, more tuning. On the list for [later](../README.md#later) |

There's one thing to be honest about. A shop knows what it showed and what people ignored, and we don't. When a customer didn't review a candidate we count it as wrong, even though they might have loved it. That's why this model stays small, and why we don't call its output a probability.

## Who do we train it on?

The users of the validation period, split up like this:

| Share | What for |
|---|---|
| 60% | training |
| 20% | deciding when to stop |
| 20%, held out | your comparison this week, and all the prompt tuning in weeks 6 and 7 |

We use the test users once, at the end.

## What to do

Write the three functions (about 2.5 hours), then train and compare:

```bash
python scripts/rank_candidates.py --candidates two_tower_text
python scripts/rank_candidates.py --candidates two_tower_text --period test    # once
```

Which features matter most? Does that make sense for a game shop? If the top one looks strange, there may be a bug.

The second command writes the files the AI side starts from. Their columns are in [data formats](data_formats.md). It also prints how often the hidden product is among the 20. Put that number into [`notes/06_ranking.md`](../notes/06_ranking.md), because no reordering can do better than that.

## If you're stuck

1. `set(a) & set(b)` is empty when nothing is shared, and an empty set counts as False.
2. `groupby(...).transform("max")` gives every row the maximum of its group, which is what you need to filter.
3. `groupby(...).cumcount()` numbers the rows inside each group from 0.

## Interview questions

- Why two models and not one?
- Your ranker was trained on candidates from ALS and now gets them from Two-Tower. What can go wrong?
- Which of these features would be a leak if we computed it on the full data?
