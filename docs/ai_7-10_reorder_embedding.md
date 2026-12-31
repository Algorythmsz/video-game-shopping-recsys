# 7-10: Reordering 1, closeness to the taste

*Week 6, recommender side, about 1 hour. Code: `taste_scores` and `order_with_embeddings` in [`reorder_embedding.py`](../src/gamerec/ai/reorder_embedding.py). Tests: `python scripts/course.py check 7-10`. Real data needs the vectors from 7-1 and the tastes from 7-4.*

Suppose the LLM beats the ranking model. Is that thanks to the LLM, or would any method using the taste text have helped? To find out, we need a baseline that uses the same taste text without making another LLM call. This is that baseline—it costs almost nothing and runs in milliseconds.

We embed every like and every dislike separately and compute

`score = similarity to the closest like - weight * similarity to the closest dislike`

With a weight of 0.5, a horror racing game with 0.8 similarity to "realistic racing" and 0.6 similarity to the dislike "horror" scores 0.8 - 0.3 = 0.5. A plain racing game with 0.75 and 0.1 scores 0.70 and wins.

## What we decided

| Question | Options | Ours, and why |
|---|---|---|
| Multiple tastes | Average all likes, or take the closest match | Closest match. If someone likes racing and farming, the average matches neither |
| Dislikes | Combine into one string, ignore them, or subtract them | Subtract them. "Avoids horror" lands close to "loves horror" because embeddings mainly capture topic |
| Blending with base score | Combine both, or use taste score alone | Taste score alone; otherwise we can't isolate what it contributes. Blending would be a good follow-up experiment |
| Missing tastes or vectors | Raise an error, or keep the base ranking | Keep the base ranking and log why—the customer should always get a list |

## What to do

Write the two functions, then run:

```bash
python scripts/ai_compare.py run --method embedding --users 50
```

Try weights of 0, 0.5, and 1—only on `--period valid`. With this few users, tuning finer values mostly overfits to noise.

E5 similarities cluster tightly, often all above 0.7. That's fine because we only care about the ordering. Still, a vague taste like "fun games" matches everything equally well, leaving the ordering essentially random.

## If you're stuck

1. Since all vectors have unit length, `products @ tastes.T` gives the similarity matrix.
2. Taking `max` of an empty array raises an error, so return zeros when there are no rows.
3. `embed_query([])` fails with real models. Don't call it for an empty list.

## Interview questions

- Why do you need this baseline if you already have the ranking model and the LLM?
- Why not embed "likes racing, avoids horror" as one sentence?
