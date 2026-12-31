# 1-2: A list for every user

*Week 3, recommender side, about 2.5 hours. Code: `recommend_top_k` in [`als.py`](../src/gamerec/als.py). Tests: `python scripts/course.py check 1-2`. The script and one test need 1-1.*

ALS leaves us with vectors, but the service needs ranked lists. In principle that's simple: score every product for every user and take the top ones. In practice that's 2.5 billion scores—about 20 GB. So we process users in batches and keep only the top items from each row.

How do you get the best 100 out of 26,000?

| | Good | Bad |
|---|---|---|
| Sort the whole row | Simple | Sorts 26,000 numbers just to use 100 of them |
| `np.argpartition`, then sort those k (we use this) | Much faster | The top k come out unsorted, so it takes one extra step |
| Approximate search (FAISS HNSW, a vector database) | Fast with millions of products | Misses some results, and adds another system to run—unnecessary for 26,000 products |

Once the tests pass, tune the settings on the validation split. Three runs are enough: try `--reg` and `--alpha` at values like 1, 10, and 100, and write down why you picked each combination. Then evaluate the winner once on the test split and export the lists:

```bash
python scripts/train_als.py --reg ... --alpha ... --period test
python scripts/compare_candidates.py popular als --period test
python scripts/export_recommendations.py als       # writes artifacts/recommendations.jsonl for the API
```

The export reads product titles from `scripts/prepare_data.py`, so run that first. Record the scores in [`notes/03_als.md`](../notes/03_als.md).

## If you're stuck

1. The scores for one batch are `users @ items.T`.
2. Set the scores of already-rated products to negative infinity. Then they only get selected when nothing else is left, and you can filter them out at the end.
3. `np.argpartition` requires a k smaller than the number of columns.

## Interview questions

- Why do you remove rated products before taking the top k and not after?
- When would you compute lists on request?
- Somebody buys something between two nightly runs. What should happen?
