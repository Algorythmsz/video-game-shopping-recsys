# 1-2: A list for every user

*Week 3, recommender side, about 2.5 hours. Code: `recommend_top_k` in [`als.py`](../src/gamerec/als.py). Tests: `python scripts/course.py check 1-2`. The script and one test need 1-1.*

ALS leaves us with vectors, but the service needs lists. In principle that's easy, you score every product for every user and take the best ones. In practice that's 2.5 billion scores, about 20 GB. So we go through the users in batches and only keep the top of each row.

How do you get the best 100 out of 26,000?

| | Good | Bad |
|---|---|---|
| Sort the whole row | Simple | Sorts 26,000 numbers to use 100 of them |
| `np.argpartition`, then sort those k (we use this) | Much faster | The k best come out unsorted, so there's one more step |
| Approximate search (FAISS HNSW, a vector database) | Fast with millions of products | Misses some, and it's one more thing to run. We don't need it for 26,000 |

Once the tests pass, pick the settings on the validation period. Three runs are enough. Try `--reg` and `--alpha` at values like 1, 10 and 100, and write down why you tried each one. Then score the test period once with the winner and publish the lists:

```bash
python scripts/train_als.py --reg ... --alpha ... --period test
python scripts/compare_candidates.py popular als --period test
python scripts/export_recommendations.py als       # writes artifacts/recommendations.jsonl for the API
```

The export takes the product names from `scripts/prepare_data.py`, so run that first. The scores go into [`notes/03_als.md`](../notes/03_als.md).

## If you're stuck

1. The scores of one batch are `users @ items.T`.
2. Set the scores of products they've rated to minus infinity. Then those only get picked when there's nothing else, and you can drop them at the end.
3. `np.argpartition` wants a k that's smaller than the number of columns.

## Interview questions

- Why do you remove rated products before taking the top k and not after?
- When would you compute lists on request?
- Somebody buys something between two nightly runs. What should happen?
