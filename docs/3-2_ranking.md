# Exercise 3-2. A small ranking model: from 100 to 20 (about 4 hours)

**You write:** `shared_platform_rate`, `label_candidates` and `top_k_per_user` in `src/gamerec/ranker.py`  
**Needed first:** nothing for the tests. The script needs saved candidates from week 3 or 5.  
**Check:** `python scripts/course.py check 3-2`

## Why a second model?

The candidate model looks at 26,000 products and must be fast, so it knows little. The ranking model looks at 100 and can use more: how popular a product is right now, how old it is, and whether the customer owns that console. The 20 products it keeps are what the AI sees next week. **A product that is not among them is lost, however clever the agent is.**

## Options

| Model | Good | Bad |
|---|---|---|
| Hand-written rules | Everybody understands them | Someone has to keep tuning them |
| Logistic regression | Readable | Misses combinations |
| **LightGBM with LambdaRank** | Strong on tables like this, trains in seconds, learns the order directly | No text or IDs |
| Deep network (DCN) | Learns combinations of IDs and text | More data and tuning. Listed under next steps |

## The catch: we have no real "no"

A shop knows what it showed and what was ignored. This dataset does not. So a candidate that the customer did not review counts as wrong, although they might have loved it. That is why the model stays small, and why we do not call its output a probability.

## Who is it trained on?

| Users of the validation period | Used for |
|---|---|
| 60% | Training |
| 20% | Deciding when to stop |
| 20% **held out** | Your comparison this week, and all prompt tuning in weeks 6 and 7 |

The test users are touched once, at the end.

## Steps

1. Write the three functions. (2 h 30 min)
2. Train and compare. Which features matter? Does that make sense for a game shop? (1 h)
3. Run the test period once and fill in [`notes/06_ranking.md`](../notes/06_ranking.md). (30 min)

```bash
python scripts/rank_candidates.py --candidates two_tower_text
python scripts/rank_candidates.py --candidates two_tower_text --period test
```

The second command writes the files your partner starts from. Their columns are in [`data_formats.md`](data_formats.md). It also prints how often the hidden product is among the 20. Write that number down: it is the ceiling for every reordering method.

## Hints (one at a time, when stuck)

1. `set(a) & set(b)` is empty when nothing is shared, and an empty set counts as False.
2. `groupby(...).transform("max")` gives every row the maximum of its group, which is just what you need to filter.
3. `groupby(...).cumcount()` numbers the rows inside each group, starting at 0.

## Interview questions

- Why are candidate search and ranking two models?
- Your ranker was trained on candidates from ALS and now gets candidates from Two-Tower. What can go wrong?
- Which feature here would be a leak if we computed it on the full data?
