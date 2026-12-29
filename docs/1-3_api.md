# Exercise 1-3. Recommendation API (about 3 hours)

**You write:** `recommend_for_user` and `recommendations` in `src/gamerec/api.py`  
**Needed first:** nothing.  
**Check:** `python scripts/course.py check 1-3`

## What it returns

Agree on this before either of you writes code. The AI tools and the assistant read the same answer.

```json
{"user_id": "SAMPLEUSER0001", "source": "personal", "model": "als",
 "items": [{"product_id": "SAMPLE0042", "title": "Invented game 0042", "score": 0.91}]}
```

| Request | Answer |
|---|---|
| A customer we know | Their own list, `source: personal` |
| A customer we do not know | Popular products with `score: null`, `source: popular` |
| An ID that cannot exist, or k outside 1 to 20 | Status 422 with an explanation |

**Why only number, name and score?** The URL is public, and the dataset states no licence. Reviews and pictures stay behind a login in week 8.

**Why mark the source?** Later you want to know how many people got a personal answer. If popular products come unmarked, nobody notices when the model stops working.

## Options

| | Good | Bad |
|---|---|---|
| **Read a finished file at start** | Answers in a millisecond, has little that can break | A purchase from a minute ago is unknown |
| Ask the model on every request | Fresh | Needs the model, its data and a time limit |
| Read from a database | Lists change without a new deployment | One more service to pay for and watch |

## Steps

1. Write `recommend_for_user`. It is a plain function that can be tested without FastAPI. (1 h)
2. Write `recommendations`. Keep the rules in the first function. Here you only check the input and build the answer. (1 h)
3. Run it yourself. (1 h)

   ```bash
   python scripts/make_sample_recommendations.py      # only if you have no real file yet
   PYTHONPATH=src uvicorn --factory gamerec.api:app_from_env --reload
   ```

   Open http://127.0.0.1:8000/docs and try `SAMPLEUSER0001`, `UNKNOWNUSER0000`, `abc` and `k=0`.

## Hints (one at a time, when stuck)

1. Slicing a tuple creates a new one. Using `append` on a list inside `store` changes the answer for every user.
2. Check for duplicates with a set, not a list.
3. In `Annotated[int, Query(...)]`, "at least" and "at most" are `ge` and `le`. FastAPI produces the 422 answer for you.
4. `titles.get(product, "")` survives a product without a name.

## Interview questions

- What is good and what is bad about reading the file once at startup?
- We fill short lists with popular products. Some may be products the customer already owns. How would you prevent that?
- What would work better than popularity for new customers?
