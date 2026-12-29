# Exercise 0-3. Recall@K and NDCG@K (about 2 hours)

**You write:** `recall_at_k`, `ndcg_at_k` and `evaluate` in `src/gamerec/metrics.py`  
**Needed first:** nothing.  
**Check:** `pytest tests/test_metrics.py`

## Recall@K: how many of the right answers did you find?

    Recall@K = (relevant items in the top K) / (all relevant items)

It ignores order. It is used when narrowing thousands of products down to candidates, because at that point not missing anything is what matters.

## NDCG@K: did you put the right answers first?

    DCG@K  = sum of 1 / log2(r + 1) for each rank r that holds a relevant item
    IDCG@K = the DCG@K you would get with all relevant items at the very top
    NDCG@K = DCG@K / IDCG@K

Users look at the top more, so lower ranks earn less. It is used in the ranking stage, which decides the final order.

## Options

| Metric | Answers | Why not as the main one here |
|---|---|---|
| Precision@K | How many of the K were right? | Most users have only one or two right answers, so it is always close to 0 |
| Hit rate@K | Was at least one right? | Treats finding one of five like finding all five |
| **Recall@K** | How many of the right ones did we find? | Used for candidates |
| **NDCG@K** | Were they near the top? | Used for ordering |
| RMSE of the stars | How close is the predicted rating? | A shop shows a list, not a predicted number of stars |

## Work it out by hand

The recommendations are `["B10", "B20", "B30", "B40"]`, the relevant items are `{"B10", "B30", "B99"}` and K is 3.

| Rank | Product | Relevant? | 1 / log2(r + 1) |
|---|---|---|---|
| 1 | B10 | Yes | 1.0000 |
| 2 | B20 | No | 0.6309 |
| 3 | B30 | Yes | 0.5000 |

- Recall@3 = 2 / 3 = 0.6667
- DCG@3 = 1.0 + 0.5 = 1.5
- IDCG@3 = 1.0 + 0.6309 + 0.5 = 2.1309
- NDCG@3 = 1.5 / 2.1309 = 0.7039

Before you write any code, calculate the case where K is 2 yourself.

## Hints (take one at a time when stuck)

1. `enumerate(..., start=1)` counts ranks from 1.
2. The number of terms in IDCG is not always the number of relevant items, and not always K. With 5 relevant items and K = 3, how many slots can you fill?
3. `evaluate` has to loop over `relevant`, not `recommendations`. Leaving out users you failed to serve makes the score look better.

## Also in this file

`relevant_products` and `paired_bootstrap` are finished. The first decides what a right answer is: liked later, and not rated before. The second tells you whether a difference between two models is larger than luck. Read both, because every table in this project uses them.

## Interview questions

- Why measure candidate generation with Recall and ranking with NDCG?
- What is the highest possible Recall@K for a user with more than K relevant items?
- A game the person would have loved but never bought counts as a wrong answer. How does that distort the metrics?
