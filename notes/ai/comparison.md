# Notes: four-way comparison (7-5, 7-7, 7-10, 7-11)

## Written down BEFORE the test run

| Limit | Value | Reason |
|---|---|---|
| Smallest gain in NDCG@10 that is worth it | | |
| Longest acceptable waiting time (p95, seconds) | | |
| Highest cost per 1,000 customers (dollars) | | |
| Number of customers | | |

Date: . Settings fixed on validation customers: weight , lookups , prompt versions

## Result on the test customers (one run)

Reordering can reach  % of the customers.

| | NDCG@10 | Against ranking (95%) | Against the step above (95%) | Gain for all | p95 seconds | $ per 1,000 | Fallbacks |
|---|---|---|---|---|---|---|---|
| Ranking | | | | | | | |
| Reordering 1 | | | | | | | |
| Reordering 2 | | | | | | | |
| Reordering 3 | | | | | | | |

## Biases

| | Top 5 that stays when shuffled | Popularity lift | NDCG popular | NDCG rare |
|---|---|---|---|---|
| Reordering 2 | | | | |
| Reordering 3 | | | | |

## Fairness check by the recommender owner

- [ ] Same `history_end_ms`, same customers
- [ ] No change after the test run
- [ ] Three customers looked up by hand: no review from after the hidden one

**What we can say:**
**What we cannot say:**
