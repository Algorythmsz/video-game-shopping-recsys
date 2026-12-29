# Exercise 7-10. Reordering 1: sort by closeness to the taste

**Week 6, 1 hour. Owner: recommender.**  
**You write:** `taste_scores`, `order_with_embeddings` in `src/gamerec/ai/reorder_embedding.py`  
**Needs first:** nothing for the tests. For real data the vectors of 7-1 and the tastes of 7-4  
**Check:** `pytest tests/ai/test_7_10_reorder_embedding.py`

## Why this step exists

If you compare an LLM only with the ranking model, you do not know whether the gain comes from the LLM or simply from using the taste text at all. This version uses the same taste text without another LLM call. It costs almost nothing and answers in milliseconds.

## The idea

Embed each like and each dislike **separately**. Then:

`score = similarity to the closest like - weight * similarity to the closest dislike`

Example with weight 0.5: a horror racing game is 0.8 close to "realistic racing" and 0.6 close to the dislike "horror". Score 0.8 - 0.3 = 0.5. A plain racing game with 0.75 and 0.1 gets 0.70 and wins.

## Options

| Question | Options | Chosen and why |
|---|---|---|
| Several tastes | Average of all likes, **closest like** | Someone may like racing and farming. The average points to neither |
| Dislikes | Put them into one text, ignore them, **subtract** | "Avoids horror" lands close to "loves horror", because an embedding mostly captures the subject |
| Mix with the ranking score | Add both, **use only the taste** | Mixed, you could not see what the taste alone does. Good next experiment |
| No tastes, or no vectors | Error, **keep the ranking order** and say why | A customer always gets a list |

## Steps

`taste_scores` (20 min), `order_with_embeddings` (30 min), then `python scripts/ai_compare.py run --method embedding --users 50`. (10 min)

Choose the weight with `--period valid` only. Try 0, 0.5 and 1. More values on few users only finds luck.

## When it fails

- Similarities of E5 lie close together, often all above 0.7. The order is what counts, not the value.
- All products match "fun games" equally well. A vague taste gives a random order.

## Hints (one at a time)

1. All vectors have length 1, so `products @ tastes.T` is the table of similarities.
2. `max` of an empty table is an error. Return zeros if there are no rows.
3. `embed_query([])` fails with real models. Do not call it for an empty list.

## Interview questions

- Why is this baseline needed if you already have the ranking model and the LLM?
- Why not embed "likes racing, avoids horror" as one sentence?
