# 2-1: Two-Tower

*Week 5, recommender side, about 7 hours. Code: four blanks in [`two_tower.py`](../src/gamerec/two_tower.py). Tests: `python scripts/course.py check 2-1`. The training script needs 0-1 through 0-4, and 7-1 for the text embeddings.*

ALS memorizes a vector for every product ID, which breaks the moment a new game comes out. Two-Tower learns to compute the vector from what we know about the product instead.

It consists of two small networks: one maps a customer to a vector, and the other maps a product to a vector. Training pulls customers close to products they liked and pushes everything else away. Because product vectors don't depend on the customer, you can precompute them all ahead of time, making candidate retrieval a fast vector search.

If embeddings are new to you, read [embeddings](embeddings.md) first.

| | ALS | Two-Tower |
|---|---|---|
| Knows about a customer | An ID | An ID and the last 20 products they liked |
| Knows about a product | An ID | An ID, plus description and image embeddings if enabled |
| Product without ratings | No useful vector | A vector computed from its content |
| Training | Exact steps, few settings | Gradient descent, many settings |

## Where do the wrong answers come from?

To learn what a good match looks like, the model also needs negative examples. But we only know what people liked—nobody told us what they'd reject.

| | Good | Bad |
|---|---|---|
| Random products | Simple | Becomes too easy as training progresses |
| The other products in the batch (we use this) | Free—they're already computed | Popular products get sampled as wrong answers too often |
| Hard negatives (almost right) | Teach fine-grained distinctions | Some are actually false negatives |

There's a fix for the popularity bias called logQ correction. We're leaving it out for now—it's on our list of [things for later](../README.md#later).

## What to do

Walk through `recent_history` and work out the example in its test by hand. Then finish the user tower (`history_mean` and `user_vectors`). For `in_batch_softmax_loss`, sketch the table for a batch of 3 on paper before writing any code—it takes ten minutes and saves an hour. `recommend_unseen` comes last. Expect about five hours for implementation, and two more for training and evaluation.

```bash
python scripts/train_two_tower.py --content none          # IDs only
python scripts/train_two_tower.py --content text          # with the vectors from 7-1
python scripts/train_two_tower.py --content text+image    # with 2-9 as well
python scripts/compare_candidates.py als two_tower_text
```

We agreed on at most three experiments, so choose them before looking at the first result. Then evaluate the winner once with `--period test` and fill in [`notes/05_candidates.md`](../notes/05_candidates.md).

Check the last line of the comparison: it evaluates only products nobody had rated before. ALS and the ID-only model can't retrieve any of those, so if text embeddings help, you'll see it there.

And if Two-Tower loses to ALS, it loses. Every downstream step accepts either list (`--candidates als` or `--candidates two_tower_text`).

One detail about cold-start products: in 30% of training rows, the script masks out the product's ID (index 0), forcing the network to rely on content alone. A brand-new product is handled the exact same way at inference time.

## If you're stuck

1. `history > 0` has shape `(B, L)` and the embeddings have shape `(B, L, dim)`. The mask needs one extra dimension before you can multiply.
2. Clamp the denominator to a small minimum so you never divide by zero.
3. B users times B products produces a `(B, B)` matrix. Where are the positive matches? That turns the problem into a B-class classification task.
4. If you take the top k first and filter out rated products afterward, you'll end up with fewer than k items.

## Interview questions

- How did you choose the wrong answers, and what bias does that introduce?
- A larger batch gives a higher loss. Did the model get worse?
- What did images add on top of text? How do you know it wasn't just noise?
