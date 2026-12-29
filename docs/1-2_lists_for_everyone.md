# Exercise 1-2. A list for every user, compared with popularity (about 4 hours)

**You write:** `recommend_top_k` in `src/gamerec/als.py`  
**Needed first:** exercise 1-1 for one test and for the script.  
**Check:** `python scripts/course.py check 1-2`

## Why it matters

The model gives you vectors. The service needs lists. 95,000 users times 26,000 products are 2.5 billion scores, about 20 GB. So you compute them in batches and keep only the best of each row.

## Options for finding the top k

| Way | Good | Bad |
|---|---|---|
| Sort every row | Simple | Sorts 26,000 numbers to use 100 |
| **`np.argpartition`, then sort the k** | Much faster | The k best come out unsorted, so one more step |
| Approximate search (FAISS HNSW, a vector database) | Fast with millions of products | Misses some, and is one more thing to run. Not needed for 26,000 |

## Steps

1. Write `recommend_top_k` and pass the tests. (2 h)
2. Choose the settings on the validation period. Limit yourself to six runs: `--reg` and `--alpha`, each at 1, 10 and 100, but not all combinations. Write down why you tried each one. (1 h)
3. Score the test period once, publish the lists and fill in [`notes/03_als.md`](../notes/03_als.md). (1 h)

```bash
python scripts/train_als.py --reg ... --alpha ... --period test
python scripts/compare_candidates.py popular als --period test
python scripts/export_recommendations.py als       # writes artifacts/recommendations.jsonl for the API
```

`export_recommendations.py` takes the names of the products from `scripts/prepare_data.py`.

## Hints (one at a time, when stuck)

1. The score matrix of one batch is `users @ items.T`.
2. Set the scores of rated products to minus infinity. Then they can only be picked when nothing else is left, and you can drop them at the end.
3. `np.argpartition` needs a k that is smaller than the number of columns.

## Interview questions

- Why remove rated products before taking the top k and not after?
- When would you compute lists on request instead of in advance?
- What must happen when a customer buys something between two nightly runs?
