# 7-2: Searching reviews

*Week 5, AI side, about 4 hours. Code: `bm25_scores`, `fuse` and `ReviewSearch.search` in [`review_search.py`](../src/gamerec/ai/review_search.py). Tests: `python scripts/course.py check 7-2`. You need 7-6 first, and 7-1 for the vector part on real data.*

A popular game has thousands of reviews and the agent has room for about three. So if the question is "is it fun to play alone?", which three?

There are two ways to look for them, and we build both. BM25 looks for the words of the question. Rare words count more ("split" says more than "game"), repeating a word helps less each time, and long texts get pulled down a bit because they contain more words by chance. Vector search compares meaning, so it can find "no friends needed" when you ask for "alone", even though no word matches.

You can also combine them. Their scores are on different scales, so adding them up makes no sense. Reciprocal rank fusion only looks at positions and gives each result `1 / (60 + rank)` per list. Say keyword search finds A, B and vector search finds B, C. Then A gets 1/61, B gets 1/62 + 1/61 and C gets 1/62, and the order is B, A, C.

Filter before you score. If you score everything and filter the top 5 afterwards you might be left with one result. Also, reviews that should be hidden would still have changed how rare each word is.

## Is this RAG?

Yes, it's retrieval followed by an LLM. In classic RAG every question triggers one search. In our case the agent decides whether to search, what for, and how often. It's more flexible, but every search means another LLM call, and in 7-5 we find out if that pays off.

| | Good | Bad |
|---|---|---|
| BM25 (start here) | Exact names, no model, you can explain every score | Misses other wordings |
| Vectors (we compare) | Finds other wordings | Weak on names, numbers and negation |
| Both, fused (we compare) | Often steadier than either alone | A bad list drags down a good one |
| A reranking model on the top 20 | Usually more precise | One more model to run |
| Elasticsearch or a vector database | Many users, many updates | A server to look after. We only ever search the reviews of a few products at a time. In week 6 the recommender side tries [pgvector](3-7_postgres.md) on the same vectors |

We write BM25 ourselves because it's about ten lines and we want to be able to explain each part of it. In a company you'd take a library.

## What to do

Write `bm25_scores` first, then `fuse`, then `search`, about two and a half hours together. Try it on the sample data:

```bash
GAMEREC_HOME=sample python scripts/ai_embed.py reviews --hash --questions evals/ai/review_questions_sample.jsonl
GAMEREC_HOME=sample python scripts/ai_search_reviews.py --questions evals/ai/review_questions_sample.jsonl
```

Then write 10 questions about real products into `evals/ai/review_questions.jsonl`. We only search reviews from before the period, so pick products that already had some by then.

```bash
python scripts/ai_embed.py reviews --questions evals/ai/review_questions.jsonl
python scripts/ai_search_reviews.py --show      # read the results and mark the good reviews
python scripts/ai_search_reviews.py             # now compare the three modes
```

Look at the results of all three modes before you mark anything. If you only mark what BM25 found, BM25 wins, of course.

Keep the mode with the best hit rate. If they're close we stay with BM25 because it's simpler. With 10 questions, one question is 10 points, so 0.7 against 0.8 doesn't mean much. Write it down in `notes/ai/search_and_embeddings.md`. You can commit review IDs and your own questions, but no review texts.

By the way, both methods find "not fun alone" when you search for "fun alone". The LLM has to read the text and notice.

## If you're stuck

1. A `Counter` per text gives you both the word counts and the length.
2. Loop over `set(words_of(query))`, otherwise a repeated word counts twice.
3. In `fuse`, a dictionary keeps the order of first appearance, and `sorted` keeps it on a tie.
4. Write two small inner functions, `keyword()` and `vector()`, that return complete lists of IDs. Cut to `k` only at the end.

## Interview questions

- When does keyword search beat vector search?
- Why do you fuse ranks and not scores?
- How would you test a search when nobody has labelled the results?
