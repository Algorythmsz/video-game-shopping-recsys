# 2-1: Two-Tower

*Week 5, recommender side, about 7 hours. Code: four blanks in [`two_tower.py`](../src/gamerec/two_tower.py). Tests: `python scripts/course.py check 2-1`. The training script needs 0-1 to 0-4, and 7-1 for the text vectors.*

ALS memorizes a vector for every product ID. That stops working the moment a new game comes out. Two-Tower learns to compute the vector instead, from things we know about the product.

It's two small networks. One turns a customer into a vector, the other turns a product into a vector. Training pulls customers close to the products they liked and pushes the rest away. And because product vectors don't depend on the customer, you can compute them all beforehand, and finding candidates is just a fast search.

If embeddings are new to you, read [embeddings](embeddings.md) first.

| | ALS | Two-Tower |
|---|---|---|
| Knows about a customer | An ID | An ID and the last 20 products they liked |
| Knows about a product | An ID | An ID, plus description and picture vectors if you want |
| Product without ratings | No useful vector | A vector from its content |
| Training | Exact steps, few settings | Gradient descent, many settings |

## Where do the wrong answers come from?

To learn what a good match is, the model also has to see bad ones. But we only know what people liked. Nobody told us what they'd reject.

| | Good | Bad |
|---|---|---|
| Random products | Simple | Too easy after a while |
| The other products in the batch (we use this) | Free, they're already computed | Popular products get used as wrong answers too often |
| Hard negatives, almost right | Teach fine differences | Some of them are really right answers |

There's a fix for the popularity problem, called logQ correction. We leave it out for now, it's on the list of [things for later](../README.md#later).

## What to do

Go through `recent_history` and work out the example in its test by hand. Then finish the user tower (`history_mean` and `user_vectors`). For `in_batch_softmax_loss`, draw the table for a batch of 3 on paper before you type anything. It takes ten minutes and saves an hour. `recommend_unseen` comes last. That's about five hours, and the other two go into training and comparing.

```bash
python scripts/train_two_tower.py --content none          # IDs only
python scripts/train_two_tower.py --content text          # with the vectors from 7-1
python scripts/train_two_tower.py --content text+image    # with 2-9 as well
python scripts/compare_candidates.py als two_tower_text
```

We agreed on three experiments at most, so pick them before you see the first result. Then run the best one once with `--period test` and fill in [`notes/05_candidates.md`](../notes/05_candidates.md).

Look at the last line of the comparison. It only counts products nobody had rated before. ALS and the ID-only model can't find any of those. If the text is good for something, you'll see it there.

And if it loses to ALS, it loses. All later steps take either list, `--candidates als` or `--candidates two_tower_text`.

One detail about new products: in 30% of the training rows the script hides the product's ID (index 0), so the network has to learn to get by with the content alone. A new product is then treated the same way.

## If you're stuck

1. `history > 0` is (B, L) and the embeddings are (B, L, dim). The mask needs one more axis before you can multiply.
2. Give the denominator a minimum and you never divide by zero.
3. B users times B products gives a (B, B) table. Where are the right answers? That turns it into a classification with B classes.
4. If you take the top k and then drop the rated products, you end up with fewer than k.

## Interview questions

- How did you choose the wrong answers, and what bias does that bring in?
- A bigger batch gives a higher loss. Did the model get worse?
- What did pictures add on top of text? How do you know it wasn't luck?
