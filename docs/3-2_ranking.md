# 3-2: From 100 to 20

*Week 6, recommender side, about 4 hours. Code: `shared_platform_rate`, `label_candidates`, and `top_k_per_user` in [`ranker.py`](../src/gamerec/ranker.py). Tests: `python scripts/course.py check 3-2`. The script needs saved candidates from week 3 or 5.*

Why do we need a second model? The first stage has to scan 26,000 products, so it can't inspect any of them closely. This stage only scores 100 candidates and can use richer features—like how popular a product is right now, how old it is, and whether the customer even owns that console.

The 20 items it keeps are all the agent will ever see. If a good product doesn't make the cut, no prompt can bring it back.

| | Good | Bad |
|---|---|---|
| Hand-crafted rules | Easy for everyone to understand | Someone has to keep tuning them manually |
| Logistic regression | Easy to interpret | Misses feature interactions |
| LightGBM with LambdaRank (we use this) | Strong on tabular data like this, trains in seconds, optimizes rank order directly | No raw text, no IDs |
| Deep network (DCN) | Learns interactions across IDs and text | Needs more data and tuning; on our list for [later](../README.md#later) |

There's one limitation to be upfront about: a real store knows what it displayed and what shoppers ignored, whereas we don't. When a customer didn't review a candidate, we treat it as a negative even though they might have loved it. That's why we keep this model small and don't interpret its output as a true probability.

## Who do we train it on?

The users from the validation period, split as follows:

| Share | What for |
|---|---|
| 60% | training |
| 20% | early stopping |
| 20%, held out | your comparison this week, plus all prompt tuning in weeks 6 and 7 |

We evaluate on the test users once, at the end.

## What to do

Write the three functions (about 2.5 hours), then train and evaluate:

```bash
python scripts/rank_candidates.py --candidates two_tower_text
python scripts/rank_candidates.py --candidates two_tower_text --period test    # once
```

Which features matter most, and do they make sense for a video game store? If the top feature looks strange, there may be a bug.

The second command writes the files the AI side starts from (columns are documented in [data formats](data_formats.md)). It also prints how often the hidden product lands in the top 20. Record that ceiling in [`notes/06_ranking.md`](../notes/06_ranking.md)—no reordering method can beat it.

## If you're stuck

1. `set(a) & set(b)` is empty when nothing is shared, and an empty set evaluates to `False`.
2. `groupby(...).transform("max")` returns each group's maximum on every row, which is what you need for filtering.
3. `groupby(...).cumcount()` numbers the rows within each group starting from 0.

## Interview questions

- Why two models and not one?
- Your ranker was trained on candidates from ALS and now gets them from Two-Tower. What can go wrong?
- Which of these features would be a leak if we computed it on the full data?
