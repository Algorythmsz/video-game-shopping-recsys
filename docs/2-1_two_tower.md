# Exercise 2-1. Two-Tower model (about 6 hours)

**You write:** four blanks in `src/gamerec/two_tower.py`  
**Needed first:** nothing for the tests. The training script needs exercises 0-1 to 0-4, and 7-1 for the text vectors.  
**Check:** `python scripts/course.py check 2-1`  
**Read first:** [Embeddings explained](embeddings.md)

## The idea

One small network turns a customer into a vector, another turns a product into a vector. Training pulls a customer close to the products they liked and pushes the others away. Product vectors can be computed in advance, so finding candidates is a fast search.

| | ALS | Two-Tower |
|---|---|---|
| What it knows about a customer | An ID | An ID and the last 20 liked products |
| What it knows about a product | An ID | An ID, plus description and picture vectors if you want |
| A product without ratings | No useful vector | A vector from its content |
| Training | Exact steps, few settings | Gradient descent, many settings |

## Where do the wrong answers come from?

We know what people liked, not what they rejected.

| Negatives | Good | Bad |
|---|---|---|
| Random products | Simple | Too easy after a while |
| **The other products in the batch** | Free, already computed | Popular products appear as wrong answers too often |
| Hard negatives (almost right) | Teach fine differences | Some are really right answers |

The bias of the middle row can be corrected (logQ correction). That is left out here and listed under next steps in the front README.

## Steps

1. Read `recent_history` and follow the example in its test by hand. (30 min)
2. Complete the user tower: `history_mean` and `user_vectors`. (1 h 30 min)
3. Write `in_batch_softmax_loss`. First draw the table for a batch of 3 on paper. (1 h)
4. Write `recommend_unseen`. (1 h)
5. Train, compare and fill in [`notes/05_candidates.md`](../notes/05_candidates.md). (2 h)

```bash
python scripts/train_two_tower.py --content none          # IDs only
python scripts/train_two_tower.py --content text          # with the vectors from exercise 7-1
python scripts/train_two_tower.py --content text+image    # with exercise 2-9 as well
python scripts/compare_candidates.py als two_tower_text
```

Agree on at most three experiments before you see the first result. Then run the best one once with `--period test`.

The last line of the comparison looks only at **products nobody had rated before**. ALS and the ID-only model cannot find them at all. Content can.

**Losing to ALS is a valid result.** Every later step accepts either list: `--candidates als` or `--candidates two_tower_text`.

## How a new product gets a vector

In 30% of the training rows the script hides the product's ID (index 0), so the network also learns to describe a product by its content alone. A new product is then treated the same way.

## Hints (one at a time, when stuck)

1. `history > 0` is (B, L) and the embeddings are (B, L, dim). The mask needs one more axis before you can multiply.
2. You avoid dividing by zero with a minimum for the denominator.
3. B users times B products gives a (B, B) table. Where in it are the right answers? That makes this a classification with B classes.
4. If you take the top k and then drop the rated products, fewer than k remain.

## Interview questions

- How did you choose the wrong answers, and what bias does that bring?
- A larger batch raises the loss value. Did the model get worse?
- What did pictures add beyond text? How do you know it was not luck?
