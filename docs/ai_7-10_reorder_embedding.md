# 7-10: Reordering 1, closeness to the taste

*Week 6, recommender side, about 1 hour. Code: `taste_scores` and `order_with_embeddings` in [`reorder_embedding.py`](../src/gamerec/ai/reorder_embedding.py). Tests: `python scripts/course.py check 7-10`. Real data needs the vectors from 7-1 and the tastes from 7-4.*

Say the LLM beats the ranking model. Is that because of the LLM, or would anything have helped that reads the taste text? To find out we need a version that uses the same text without another LLM call. This is it. It costs almost nothing and answers in milliseconds.

We embed every like and every dislike separately and compute

`score = similarity to the closest like - weight * similarity to the closest dislike`

With weight 0.5, a horror racing game that is 0.8 close to "realistic racing" and 0.6 close to the dislike "horror" gets 0.8 - 0.3 = 0.5. A plain racing game with 0.75 and 0.1 gets 0.70 and wins.

## What we decided

| Question | Options | Ours, and why |
|---|---|---|
| Several tastes | Average all likes, or take the closest one | The closest. If somebody likes racing and farming, the average is neither |
| Dislikes | One text for everything, ignore them, subtract them | Subtract. "Avoids horror" lands close to "loves horror", because embeddings mostly capture the subject |
| Mix in the ranking score | Add both, or use only the taste | Only the taste, otherwise we can't see what it does by itself. Mixing would be a good next experiment |
| No tastes or no vectors | Error, or keep the ranking order | Keep the order and say why. The customer always gets a list |

## What to do

Write the two functions, then run

```bash
python scripts/ai_compare.py run --method embedding --users 50
```

Try the weights 0, 0.5 and 1, only with `--period valid`. With so few users, trying more values mostly finds luck.

E5 similarities sit close together, often all above 0.7. That's fine, we only need the order. But a vague taste like "fun games" fits everything equally well, and then the order is more or less random.

## If you're stuck

1. All vectors have length 1, so `products @ tastes.T` is the table of similarities.
2. `max` of an empty table is an error. Return zeros if there are no rows.
3. `embed_query([])` fails with real models. Don't call it for an empty list.

## Interview questions

- Why do you need this baseline if you already have the ranking model and the LLM?
- Why not embed "likes racing, avoids horror" as one sentence?
