# The four-way comparison (7-5, 7-7, 7-10, 7-11)

## Our thresholds, written down before the test run

| | Value | Why |
|---|---|---|
| Smallest NDCG@10 gain worth shipping | | |
| Maximum acceptable latency (p95, seconds) | | |
| Maximum cost per 1,000 customers (dollars) | | |
| Number of customers | | |

Date:

Settings fixed on validation customers (weight, lookups, prompt versions):

## Test customers (one run)

Reordering can help at most ... % of customers (where the hidden product is in the top 20).

| | NDCG@10 | vs. ranking (95% CI) | vs. previous step (95% CI) | Gain across all users | p95 (s) | $ per 1,000 | Fallbacks |
|---|---|---|---|---|---|---|---|
| Ranking | | | | | | | |
| Reordering 1 | | | | | | | |
| Reordering 2 | | | | | | | |
| Reordering 3 | | | | | | | |

## Position and popularity bias

| | Top-5 overlap after shuffling | Popularity lift | NDCG popular | NDCG rare |
|---|---|---|---|---|
| Reordering 2 | | | | |
| Reordering 3 | | | | |

## Was it fair? (recommender side)

- [ ] Same `history_end_ms`, same customers
- [ ] No changes after the test run
- [ ] Three customers checked by hand: no review from after the hidden product

What we can say:

What we can't say:
