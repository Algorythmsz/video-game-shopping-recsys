# 1-3: The API

*Week 3, recommender side, about 3 hours. Code: `recommend_for_user` and `recommendations` in [`api.py`](../src/gamerec/api.py). Tests: `python scripts/course.py check 1-3`*

Now we put a small web service in front of the lists. You ask for a user, you get ten products.

Talk about the format before anybody writes code, because the assistant reads the same answer later. This is what we'd suggest:

```json
{"user_id": "SAMPLEUSER0001", "source": "personal", "model": "als",
 "items": [{"product_id": "SAMPLE0042", "title": "Invented game 0042", "score": 0.91}]}
```

| Who's asking | What they get |
|---|---|
| A customer we know | Their own list, `source: personal` |
| A customer we don't know | Popular products with `score: null`, `source: popular` |
| An ID that can't exist, or k outside 1 to 20 | Status 422 and an explanation |

We mark where the list came from because otherwise nobody notices when the model stops working. Everybody gets popular products and it all looks fine.

There's only the number, the name and the score in it because this URL is public and the dataset has no license. Reviews and pictures wait until week 8, behind a login.

## Where do the lists come from?

| | Good | Bad |
|---|---|---|
| Read a finished file at startup (we do this) | Answers in about a millisecond, very little can break | Doesn't know what you bought a minute ago |
| Run the model on every request | Always fresh | Needs the model, its data and a time limit |
| Read from a database (we try it in [3-7](3-7_postgres.md)) | Lists change without a new deployment | One more service to pay for and watch |

## Writing it

`recommend_for_user` is a plain function, so you can test it without FastAPI. All the rules go in there. `recommendations` only checks the input and builds the answer.

Then run it and play with it:

```bash
python scripts/make_sample_recommendations.py      # only if you have no real file yet
PYTHONPATH=src uvicorn --factory gamerec.api:app_from_env --reload
```

Open http://127.0.0.1:8000/docs and try `SAMPLEUSER0001`, `UNKNOWNUSER0000`, `abc` and `k=0`.

## If you're stuck

1. Slicing a tuple gives you a new one. If you `append` to a list inside `store`, you change the answer for everybody.
2. Check for duplicates with a set.
3. In `Annotated[int, Query(...)]`, "at least" and "at most" are `ge` and `le`. FastAPI makes the 422 for you.
4. `titles.get(product, "")` survives a product without a name.

## Interview questions

- What's good and what's bad about reading the file once at startup?
- We fill up short lists with popular products, and the customer may own some of them. How would you prevent that?
- What would work better than popularity for new customers?
