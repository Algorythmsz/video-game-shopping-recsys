# Week 3: a first model, and an API around it

*Jan 18 to 24, about 14.5 hours for the recommender side and 11.5 for the AI side*

This week we get our first real recommendations. By the end of the week, you can send a user ID to an API and get ten products back.

The model is ALS, short for alternating least squares. It gives every user and every product a short list of numbers and adjusts them until they fit the ratings. If a user's numbers and a product's numbers match well, the product is probably a good suggestion. It's an old method and still a decent one.

We don't run the model when a request comes in. We compute a list for every user beforehand, save it to a file, and the API looks it up. That way, the API is ready before the model is strong, we can deploy next week, and upgrading to a better model later is just swapping in a new file.

The AI side builds two pieces we'll need starting in week 5: turning product descriptions into embeddings, and a set of functions that look up products and reviews.

Read steps 5 and 8 of the [study notes](../study/README.md) and the first part of [embeddings](../docs/embeddings.md). The [discussion](../discussions/week3.md) is about first-time customers.

## What we need to decide

What does someone who has never rated anything see? What exactly goes into the API, and what comes out? And what should a product tool return when it finds nothing? An empty list and an error mean different things to an LLM.

## What we build

There are new packages this week:

```bash
uv pip install -r requirements-api.txt -r requirements-ai.txt -c constraints.txt
```

| | Exercise | File | Time |
|---|---|---|---|
| Recommender | [1-1 ALS](../docs/1-1_als.md) | [`als.py`](../src/gamerec/als.py) | 5 h |
| Recommender | [1-2 A list for every user](../docs/1-2_lists_for_everyone.md) | [`als.py`](../src/gamerec/als.py) | 2.5 h |
| Recommender | [1-3 The API](../docs/1-3_api.md) | [`api.py`](../src/gamerec/api.py) | 3 h |
| AI tools | [7-1 Text embeddings](../docs/ai_7-1_text_embeddings.md) | [`embedding.py`](../src/gamerec/ai/embedding.py) | 3 h |
| AI tools | [7-6 Product tools](../docs/ai_7-6_product_tools.md) | [`lookup.py`](../src/gamerec/ai/lookup.py) | 4 h |

```bash
python scripts/course.py check 3

python scripts/train_als.py --reg 10 --alpha 10                  # validation, three settings at most
python scripts/train_als.py --reg 10 --alpha 10 --period test    # once
python scripts/export_recommendations.py als
uvicorn --factory gamerec.api:app_from_env --app-dir src --port 8000

python scripts/ai_embed.py products
python scripts/ai_similar.py "a relaxing farming game"
```

Prefixing a Python command with `GAMEREC_HOME=sample` runs it on the sample shop. Results go into [`notes/03_als.md`](../notes/03_als.md) and [`notes/ai/search_and_embeddings.md`](../notes/ai/search_and_embeddings.md).

For the review, the recommender side calls each product tool with a product ID that doesn't exist; it should say so clearly without crashing. The AI side queries the API for a known user, an unknown user, and `k=0`, checking the responses against what we agreed on. Then they pick a game they know and inspect its ten closest products to see if they make sense.

## Done when

- [ ] `python scripts/course.py check 3` passes
- [ ] the API returns 10 products for a known user and popular ones for an unknown user
- [ ] ALS and the popular list are in one table, with a 95% interval
- [ ] the tools find a product by words and return its facts and reviews
- [ ] we can both explain what the other developer did
- [ ] the week is in the [weekly record](../project/06_weekly_record.md)

Interview question: why can't ALS handle a new customer or a new product?

[Week 2](week2.md) · [All weeks](README.md) · [Week 4](week4.md)
