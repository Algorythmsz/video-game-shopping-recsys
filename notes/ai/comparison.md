# The four-way comparison (7-5, 7-7, 7-10, 7-11)

## Our limits, written down before the test run

| | Value | Why |
|---|---|---|
| Smallest gain in NDCG@10 that's worth it | | |
| Longest wait we'd accept (p95, seconds) | | |
| Most we'd pay per 1,000 customers (dollars) | | |
| Number of customers | | |

Date:

Settings we fixed on validation customers (weight, lookups, prompt versions):

## Test customers, one run

Reordering can reach ... % of the customers.

| | NDCG@10 | Against ranking (95%) | Against the step above (95%) | Gain for all | p95 seconds | $ per 1,000 | Fallbacks |
|---|---|---|---|---|---|---|---|
| Ranking | | | | | | | |
| Reordering 1 | | | | | | | |
| Reordering 2 | | | | | | | |
| Reordering 3 | | | | | | | |

## First in the list, and famous

| | Top 5 that stays when shuffled | Popularity lift | NDCG popular | NDCG rare |
|---|---|---|---|---|
| Reordering 2 | | | | |
| Reordering 3 | | | | |

## Was it fair? (recommender side)

- [ ] Same `history_end_ms`, same customers
- [ ] No change after the test run
- [ ] Three customers looked up by hand: no review from after the hidden one

What we can say:

What we can't say:
