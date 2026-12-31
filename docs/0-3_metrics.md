# 0-3: Recall@K and NDCG@K

*Week 2, AI side, about 3 hours. Code: `recall_at_k`, `ndcg_at_k`, and `evaluate` in [`metrics.py`](../src/gamerec/metrics.py). Tests: `python scripts/course.py check 0-3`*

Suppose a model recommends ten games for a user. Later we find out which games that person actually liked. How good was the list? We use two metrics because we're asking two different questions.

Recall@K asks how many of the right games we found:

    Recall@K = (relevant items in the top K) / (all relevant items)

It doesn't care about rank order. We use it for candidate generation—the step that narrows thousands of products down to 100, where the only priority is not losing good candidates.

NDCG@K asks whether the right games landed near the top. People look at the first few items and rarely scroll, so a hit at rank 1 counts more than one at rank 9:

    DCG@K  = sum of 1 / log2(r + 1) for each rank r that holds a relevant item
    IDCG@K = the DCG@K you would get with all relevant items at the very top
    NDCG@K = DCG@K / IDCG@K

We use it whenever rank order is the point: for the ranking model and for the four-way comparison in week 7.

Other metrics exist, and it's worth knowing why we didn't choose them:

| Metric | What it asks | Why it isn't our main metric |
|---|---|---|
| Precision@K | How many of the K were right? | Most users have one or two relevant items, so it's always close to 0 |
| Hit rate@K | Was at least one right? | Finding one of five counts the same as finding all five |
| RMSE of the stars | How close is the predicted rating? | A store shows a ranked list; nobody sees the predicted star rating |

## An example by hand

Suppose we recommend `["B10", "B20", "B30", "B40"]`, the user liked `{"B10", "B30", "B99"}`, and K is 3.

| Rank | Product | Relevant? | 1 / log2(r + 1) |
|---|---|---|---|
| 1 | B10 | yes | 1.0000 |
| 2 | B20 | no | 0.6309 |
| 3 | B30 | yes | 0.5000 |

- Recall@3 = 2 / 3 = 0.6667
- DCG@3 = 1.0 + 0.5 = 1.5
- IDCG@3 = 1.0 + 0.6309 + 0.5 = 2.1309
- NDCG@3 = 1.5 / 2.1309 = 0.7039

Work through K = 2 on paper before writing any code.

The file also includes two finished functions: `relevant_products` and `paired_bootstrap`. The first defines what counts as a relevant item (liked later, not previously rated). The second tests whether the difference between two models could just be noise. Every evaluation table in this project goes through them, so take a look.

## If you're stuck

1. `enumerate(..., start=1)` counts ranks starting from 1.
2. IDCG doesn't always have K terms, and it doesn't always have one per relevant item either. With 5 relevant items and K = 3, how many slots can you fill?
3. `evaluate` has to loop over `relevant`, not over `recommendations`. If you skip users you had no list for, the score looks artificially high.

## Interview questions

- Why Recall for finding candidates and NDCG for ranking?
- What's the highest Recall@K you can get for a user with more than K relevant items?
- A game the person would have loved but never bought counts as wrong. What does that do to the metrics?
