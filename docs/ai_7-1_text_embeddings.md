# 7-1: Text embeddings of products

*Week 3, AI side, about 3 hours. Code: `product_text`, `mean_pool` and `nearest` in [`embedding.py`](../src/gamerec/ai/embedding.py). Tests: `python scripts/course.py check 7-1`*

To ALS a product is just a number. If nobody has rated a game it has no vector and never gets recommended. But it has a description from day one, so let's use that.

A text embedding turns a text into a list of numbers, and texts that mean similar things end up close together. The model first splits the text into tokens and gives each token a vector. Then we average those into one vector, which is called mean pooling. Shorter texts get filled up with padding tokens that mean nothing, so they have to stay out of the average, and the mask tells you which tokens are real. At the end we divide by the length so every vector is 1 long. After that the dot product is the same as the cosine similarity.

Try it by hand once. Tokens `[3, 0]` and `[0, 4]` plus one padding token: the average of the two real ones is `[1.5, 2]`, its length is 2.5, so you get `[0.6, 0.8]`.

E5, the model we use, has one odd habit. It wants `query: ` in front of what you search with and `passage: ` in front of what you want to find. If you forget, nothing crashes. The results just get worse.

## Which model?

| | Good | Bad |
|---|---|---|
| Word counts (TF-IDF) | Fast, easy to explain, a useful baseline | "relaxing" and "calm" have nothing in common |
| multilingual-e5-small (we use this) | Runs on a laptop, 384 numbers, MIT license, reads other languages too | 512 tokens at most |
| A large embedding model | Often better in benchmarks | Slower, more memory. We don't know if it helps on short product texts |
| An embedding API | Nothing to run yourself | Costs money, texts leave your computer, the model can disappear |
| Training your own | Fits your data | You need pairs of similar texts, and we don't have any |

For the search we simply compare against all 26,000 vectors, which takes milliseconds. An index like FAISS starts to pay off with far more products.

## What to do

About two hours for the three functions. Then:

```bash
python scripts/ai_embed.py products                        # the first run downloads about 0.5 GB
python scripts/ai_similar.py "a relaxing farming game"
```

Try five requests, one of them in another language, and write down what surprised you. Then tell the recommender side that `artifacts/product_text_vectors.npz` is there, because Two-Tower reads it in week 5.

Some strange results you'll probably see: the title dominates, so two controllers are close just because both say "Wireless Controller for". And "not scary" lands right next to "scary". Keep that second one in mind for 7-10.

## If you're stuck

1. Build a list of parts in order, drop the empty ones, then join with a line break.
2. `mask[:, :, None]` makes the mask fit the token vectors.
3. To avoid dividing by zero, use `np.where(length == 0, 1, length)`.
4. `np.argsort(-scores, kind="stable")` keeps the original order on a tie.

## Interview questions

- What would go wrong if padding were part of the average?
- When do the dot product and the cosine similarity give the same order?
- What can text embeddings do that ALS can't, and the other way round?
