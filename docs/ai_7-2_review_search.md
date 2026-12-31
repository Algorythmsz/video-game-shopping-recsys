# 7-2: Searching reviews

*Week 5, AI side, about 4 hours. Code: `bm25_scores`, `fuse`, and `ReviewSearch.search` in [`review_search.py`](../src/gamerec/ai/review_search.py). Tests: `python scripts/course.py check 7-2`. You need 7-6 first, and 7-1 for the vector part on real data.*

A popular game has thousands of reviews, and the agent only has room for about three. If the question is "is it fun to play alone?", which three should it read?

There are two ways to search for them, and we build both. BM25 matches the words in the question: rare words count more ("split" says more than "game"), repeating a word has diminishing returns, and longer texts are penalized slightly because they contain more words by chance. Vector search compares meaning, so it can find "no friends needed" when you ask for "alone," even with zero word overlap.

You can also combine them. Because their scores are on different scales, adding them directly makes no sense. Reciprocal rank fusion only looks at rank positions, giving each result `1 / (60 + rank)` per list. Suppose keyword search returns A, B and vector search returns B, C: A gets 1/61, B gets 1/62 + 1/61, and C gets 1/62, so the fused order is B, A, C.

Filter before you score. If you score everything and filter the top 5 afterward, you might be left with a single result. Worse, reviews that should have been hidden would still have skewed word-rarity statistics.

## Is this RAG?

Yes—it's retrieval followed by an LLM. In classic RAG, every question triggers a single search. Here, the agent decides whether to search, what to search for, and how many times. That's more flexible, but every search costs another LLM call; in 7-5 we'll see whether it pays off.

| | Good | Bad |
|---|---|---|
| BM25 (start here) | Handles exact names, needs no model, every score is explainable | Misses paraphrases and synonyms |
| Vectors (we compare) | Finds paraphrases and related wording | Weak on exact names, numbers, and negation |
| Both, fused (we compare) | Often more reliable than either alone | A weak list can drag down a strong one |
| Reranking model on the top 20 | Usually more precise | Another model to run |
| Elasticsearch or a vector database | Handles many users and frequent updates | Requires maintaining a server; we only ever search reviews for a few products at a time. In week 6 the recommender side tries [pgvector](3-7_postgres.md) on the same vectors |

We write BM25 ourselves because it's about ten lines and we want to be able to explain every piece of it. In production, you'd use a library.

## What to do

Write `bm25_scores` first, then `fuse`, then `search`—about two and a half hours in total. Then try it on the sample data:

```bash
GAMEREC_HOME=sample python scripts/ai_embed.py reviews --hash --questions evals/ai/review_questions_sample.jsonl
GAMEREC_HOME=sample python scripts/ai_search_reviews.py --questions evals/ai/review_questions_sample.jsonl
```

Next, write 10 questions about real products in `evals/ai/review_questions.jsonl`. Since we only search reviews from before the evaluation period, pick products that already had reviews by then.

```bash
python scripts/ai_embed.py reviews --questions evals/ai/review_questions.jsonl
python scripts/ai_search_reviews.py --show      # read the results and mark the good reviews
python scripts/ai_search_reviews.py             # now compare the three modes
```

Review the results from all three modes before marking anything. If you only grade what BM25 returned, BM25 will win by default.

Keep the mode with the best hit rate. If they're close, stick with BM25 since it's simpler—with 10 questions, each question is 10 percentage points, so 0.7 vs. 0.8 doesn't mean much. Record your decision in `notes/ai/search_and_embeddings.md`. You can commit review IDs and your own questions, but never commit review text.

Note that both methods will return "not fun alone" when you search for "fun alone." The LLM has to read the review and catch the negation.

## If you're stuck

1. A `Counter` per text gives you both the word counts and the length.
2. Loop over `set(words_of(query))`; otherwise a repeated word gets counted twice.
3. In `fuse`, a dictionary keeps the order of first appearance, and `sorted` keeps it on a tie.
4. Write two small inner functions, `keyword()` and `vector()`, that return complete lists of IDs, and slice to `k` only at the end.

## Interview questions

- When does keyword search beat vector search?
- Why do you fuse ranks and not scores?
- How would you test search quality when nobody has labeled the results?
