# 7-1: Text embeddings of products

*Week 3, AI side, about 3 hours. Code: `product_text`, `mean_pool`, and `nearest` in [`embedding.py`](../src/gamerec/ai/embedding.py). Tests: `python scripts/course.py check 7-1`*

To ALS, a product is just an ID. If nobody has rated a game, it has no vector and never gets recommended. It does have a description from day one, though, so let's use that.

A text embedding turns text into a list of numbers, placing texts with similar meanings close together. The model first splits the text into tokens and assigns each token a vector. Then we average those into a single vector—a step called mean pooling. Shorter texts get padded with meaningless padding tokens that have to stay out of the average; the mask tells you which tokens are real. Finally, we divide by the vector's length so every vector has length 1. Once normalized, the dot product equals the cosine similarity.

Try it by hand once. With tokens `[3, 0]` and `[0, 4]` plus one padding token, the average of the two real tokens is `[1.5, 2]`. Its length is 2.5, so normalizing gives `[0.6, 0.8]`.

E5, the model we use, has one quirk: it expects `query: ` in front of search queries and `passage: ` in front of passages you want to retrieve. If you forget, nothing crashes—the results just get worse.

## Which model?

| | Good | Bad |
|---|---|---|
| Word counts (TF-IDF) | Fast, easy to explain, useful baseline | Treats "relaxing" and "calm" as unrelated |
| multilingual-e5-small (we use this) | Runs on a laptop, 384 dimensions, MIT license, handles multiple languages | 512-token limit |
| Large embedding model | Often scores higher on benchmarks | Slower and uses more memory; unclear if it helps on short product texts |
| Embedding API | Nothing to run locally | Costs money, sends text off your machine, and the model can be deprecated |
| Custom-trained model | Fits your data | Requires pairs of similar texts, which we don't have |

For search, we simply compare against all 26,000 vectors, which takes milliseconds. An index like FAISS only pays off with far more products.

## What to do

Expect about two hours for the three functions. Then run:

```bash
python scripts/ai_embed.py products                        # the first run downloads about 0.5 GB
python scripts/ai_similar.py "a relaxing farming game"
```

Try five queries—including one in another language—and write down what surprised you. Then let the recommender side know that `artifacts/product_text_vectors.npz` is ready, since Two-Tower reads it in week 5.

Some quirks you'll probably see: titles dominate, so two controllers end up close just because both start with "Wireless Controller for." Also, "not scary" lands right next to "scary." Keep that second one in mind for 7-10.

## If you're stuck

1. Build a list of parts in order, drop the empty ones, then join with a line break.
2. `mask[:, :, None]` makes the mask fit the token vectors.
3. To avoid dividing by zero, use `np.where(length == 0, 1, length)`.
4. `np.argsort(-scores, kind="stable")` keeps the original order on a tie.

## Interview questions

- What would go wrong if padding were part of the average?
- When do dot product and cosine similarity produce the same ranking?
- What can text embeddings do that ALS can't, and the other way around?
