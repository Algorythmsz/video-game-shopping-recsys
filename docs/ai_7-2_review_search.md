# Exercise 7-2. Search reviews by word and by meaning

**Week 5, 4 hours. Owner: AI tools.**  
**You write:** `bm25_scores`, `fuse`, `ReviewSearch.search` in `src/gamerec/ai/review_search.py`  
**Needs first:** 7-6. For the vector part on real data also 7-1  
**Check:** `pytest tests/ai/test_7_2_review_search.py`

## What is missing without it

A popular game has thousands of reviews. The agent has room for three. Which three answer "is it fun to play alone?"

## The idea

**BM25 (keyword).** A text scores when it contains the words of the question.
- Rare words count more. "split" says more than "game".
- Repeating a word helps less each time.
- Long texts are pulled down a little, because they contain more words by chance.

**Vectors (meaning).** The question and the reviews are embedded, and the closest win. "No friends needed" can be found with "alone", although no word matches.

**Both.** The two scores have different scales, so do not add them. **Reciprocal rank fusion** uses only positions: `1 / (60 + rank)` from each list.

By hand: keyword finds A, B. Vectors find B, C. A gets 1/61, B gets 1/62 + 1/61, C gets 1/62. The order is B, A, C.

**Filter first, then score.** If you score everything and filter the top 5 afterwards, perhaps one result is left. And hidden reviews would still have changed how rare each word is.

## Is this still RAG?

Yes, retrieval followed by an LLM. The newer part is who decides. In classic RAG every question triggers one search. Here the agent decides whether to search, for what, and how often. That is flexible, but every search costs another LLM call. Exercise 7-5 measures whether it pays.

## Options

| Option | Good | Bad | |
|---|---|---|---|
| **BM25** | Exact names, no model, explainable | Misses other wordings | **Start here** |
| **Vectors** | Finds other wordings | Weak on names and numbers, negation | **Compare** |
| **Fusion** | Often steadier than either alone | A bad list drags down a good one | **Compare** |
| A reranking model on the top 20 | Usually more precise | Another model to run | Later |
| Elasticsearch, a vector database | Many users, many updates | A server to operate | Not needed: each search reads one product's reviews |

You write BM25 yourself because it is ten lines and you can explain every term afterwards. In a company you would use a library or a search server.

## Steps

1. `bm25_scores` (70 min), `fuse` (25 min), `search` (60 min).
2. Try it on the sample: `GAMEREC_HOME=sample python scripts/ai_search_reviews.py --questions evals/ai/review_questions_sample.jsonl`. Before it, run `ai_embed.py reviews --questions` with the same file.
3. Write 10 questions for real products in `evals/ai/review_questions.jsonl`. Run `python scripts/ai_embed.py reviews --questions evals/ai/review_questions.jsonl`, then `ai_search_reviews.py --show`. Mark the good reviews **after looking at the results of all three modes**, then run without it. (60 min)
4. Keep the mode with the best hit rate. If they are close, keep BM25, because it is simpler. Fill in `notes/ai/search_and_embeddings.md`.

Only reviews from before the period are searched, so choose products that already had reviews then.

Review ids and your own questions may be committed, review texts may not.

## When it fails

- With 10 questions, one question is 10 points. Do not read much into 0.7 against 0.8.
- If you mark relevant reviews only from the BM25 results, BM25 wins by construction.
- "Not fun alone" is found for "fun alone" by both methods. The LLM has to read the text.

## Hints (one at a time)

1. A `Counter` per text gives both the word counts and the length.
2. Loop over `set(words_of(query))`, otherwise a repeated word counts twice.
3. In `fuse`, a dictionary keeps the order of first appearance and `sorted` keeps it on a tie.
4. Write two small inner functions, `keyword()` and `vector()`, that return complete lists of ids. Cut to `k` only at the end.

## Interview questions

- When does keyword search beat vector search?
- Why fuse ranks and not scores?
- How would you test a search when nobody has labelled the results?
