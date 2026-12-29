# Exercise 7-1. Text embeddings of products

**Week 3, 3 hours. Owner: AI tools.**  
**You write:** `product_text`, `mean_pool`, `nearest` in `src/gamerec/ai/embedding.py`  
**Needs first:** nothing  
**Check:** `pytest tests/ai/test_7_1_embedding.py`

## What is missing without it

ALS knows a product only as a number. A game that nobody has rated has no vector, so it is never recommended. A description exists from the first day.

## The idea

A text embedding turns a text into a list of numbers so that texts with a similar meaning land close together.

1. The model splits the text into **tokens** and gives each one a vector.
2. **Mean pooling** averages them into one vector for the text. Shorter texts are filled up with padding tokens. They mean nothing, so they must not enter the average. The mask says which ones are real.
3. Dividing by the length makes every vector 1 long. Then the **dot product equals the cosine similarity**, which looks only at the direction.

By hand: the tokens `[3, 0]` and `[0, 4]` plus one padding token. The average of the two real ones is `[1.5, 2]`, its length is 2.5, so the result is `[0.6, 0.8]`.

E5 was trained as a pair of roles: `query: ` in front of what you search with, `passage: ` in front of what should be found. Without these words the results get worse and no error appears.

## Options

| Option | Good | Bad | |
|---|---|---|---|
| Word counts (TF-IDF) | Fast, easy to explain | "relaxing" and "calm" have nothing in common | A useful baseline |
| **multilingual-e5-small** | Runs on a laptop, 384 numbers, MIT licence, also reads Korean requests | At most 512 tokens | **Chosen** |
| A large embedding model | Often better in benchmarks | Slower, more memory. The gain for short product texts is unknown | Try later as one experiment |
| An embedding API | No local model | Cost, texts leave your computer, the model can be withdrawn | Not needed for 26,000 texts |
| Training your own | Fits your data | Needs pairs of similar texts, which you do not have | Later |

For the search itself, 26,000 vectors are compared one by one in milliseconds. An index such as FAISS pays off at much larger sizes, so it is optional here.

## Steps

1. `product_text` (30 min), `mean_pool` (50 min), `nearest` (30 min).
2. `python scripts/ai_embed.py products` (the first run downloads about 0.5 GB).
3. `python scripts/ai_similar.py "a relaxing farming game"`. Try five requests, one of them in another language, and note what surprises you. (40 min)
4. Tell the recommender owner that `artifacts/product_text_vectors.npz` is ready. The Two-Tower model in week 5 reads it.

## When it fails

- The title dominates. Two controllers can be close because both titles say "Wireless Controller for", not because players use them the same way.
- Negation gets lost. "Not scary" is close to "scary". This matters in 7-10.
- Vectors from different models cannot be compared. The file stores the model name for that reason.

## Hints (one at a time)

1. Build a list of parts in order, drop the empty ones, then join with a line break.
2. `mask[:, :, None]` makes the mask fit the token vectors.
3. To avoid a division by zero, divide by `np.where(length == 0, 1, length)`.
4. `np.argsort(-scores, kind="stable")` keeps the original order on a tie.

## Interview questions

- What would go wrong if padding were part of the average?
- When do the dot product and the cosine similarity give the same order?
- What can text embeddings do that ALS cannot, and the other way round?
