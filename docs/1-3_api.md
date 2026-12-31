# 1-3: The API

*Week 3, recommender side, about 3 hours. Code: `recommend_for_user` and `recommendations` in [`api.py`](../src/gamerec/api.py). Tests: `python scripts/course.py check 1-3`*

Now we put a small web service in front of the recommendation lists. You request a user, and you get ten products back.

Agree on the response format before writing code, because the assistant will consume the same payload later. Here's what we suggest:

```json
{"user_id": "SAMPLEUSER0001", "source": "personal", "model": "als",
 "items": [{"product_id": "SAMPLE0042", "title": "Invented game 0042", "score": 0.91}]}
```

| Who's asking | What they get |
|---|---|
| A customer we know | Their personal list, `source: personal` |
| A customer we don't know | Popular products with `score: null`, `source: popular` |
| An invalid ID, or k outside 1 to 20 | Status 422 with an error message |

We include `source` in the response so a broken model can't fail silently—otherwise everyone would receive popular products and everything would still look fine.

Each item contains only the product ID, title, and score so we can safely expose this URL publicly later even though the dataset has no stated license. Reviews and images wait until week 8, behind authentication.

## Where do the lists come from?

| | Good | Bad |
|---|---|---|
| Load a precomputed file at startup (we do this) | Responds in about a millisecond, with very little that can break | Doesn't reflect what you bought a minute ago |
| Run the model on every request | Always fresh | Requires serving the model, its data, and meeting a latency budget |
| Read from a database (we try it in [3-7](3-7_postgres.md)) | Lists update without a new deployment | One more service to pay for and monitor |

## Writing it

`recommend_for_user` is a plain Python function, so you can test it without FastAPI. Put all the business logic there; `recommendations` only validates the input and builds the response.

Then run the server and try it out:

```bash
python scripts/make_sample_recommendations.py      # only if you have no real file yet
PYTHONPATH=src uvicorn --factory gamerec.api:app_from_env --reload
```

Open http://127.0.0.1:8000/docs and test `SAMPLEUSER0001`, `UNKNOWNUSER0000`, `abc`, and `k=0`.

## If you're stuck

1. Slicing a tuple returns a new one. If you `append` to a list inside `store`, you mutate the stored data for every subsequent request.
2. Check for duplicates with a set.
3. In `Annotated[int, Query(...)]`, "at least" and "at most" are `ge` and `le`. FastAPI generates the 422 response automatically.
4. `titles.get(product, "")` handles products missing a title.

## Interview questions

- What's good and what's bad about reading the file once at startup?
- We fill up short lists with popular products, and the customer may own some of them. How would you prevent that?
- What would work better than popularity for new customers?
