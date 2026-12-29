# Week 3. First model and API

**Jan 18 to Jan 24** · Recommender developer about 14.5 h · AI tools developer about 11.5 h

**By the end of this week:** A request with a user ID returns 10 personal recommendations, and the tools that read products and reviews exist.

The API is ready before the good model is, so you can deploy next week and improve afterwards.

## 1. Study and decide

**In plain words:** ALS gives every user and every product a short list of numbers. If the numbers fit together, the product suits the user. The lists are computed in advance, and the API only looks them up.

- **Read:** Steps 5 and 8 of the [study guide](../study/README.md), and [Embeddings explained](../docs/embeddings.md)
- **Discuss, 45 minutes:** [What do we show a first-time customer?](../discussions/week3.md)
- **Decide before you build:**
  - What a first-time customer sees
  - What the API takes in and gives back
  - What a product tool returns when it finds nothing

## 2. Build

Install what is new this week:

```bash
pip install -r requirements-api.txt -r requirements-ai.txt -c constraints.txt
```

| Who | Exercise | You write | Time |
|---|---|---|---|
| **Recommender** | [1-1. ALS matrix factorization](../docs/1-1_als.md) | [`als.py`](../src/gamerec/als.py) (2 blanks) | 5 h |
| **Recommender** | [1-2. A list for every user](../docs/1-2_lists_for_everyone.md) | [`als.py`](../src/gamerec/als.py) (1 blank) | 2.5 h |
| **Recommender** | [1-3. Recommendation API](../docs/1-3_api.md) | [`api.py`](../src/gamerec/api.py) (2 blanks) | 3 h |
| **AI tools** | [7-1. Text embeddings of products](../docs/ai_7-1_text_embeddings.md) | [`embedding.py`](../src/gamerec/ai/embedding.py) (3 blanks) | 3 h |
| **AI tools** | [7-6. Product tools](../docs/ai_7-6_product_tools.md) | [`lookup.py`](../src/gamerec/ai/lookup.py) (4 blanks) | 4 h |

Each blank is a line `raise NotImplementedError  # TODO …`. Replace it with your code, then run the tests:

```bash
python scripts/course.py check 3        # the whole week
python scripts/course.py check 1-1      # one exercise
```

**Then use it on the data:**

```bash
python scripts/train_als.py --reg 10 --alpha 10                  # validation, at most three settings
python scripts/train_als.py --reg 10 --alpha 10 --period test    # once
python scripts/export_recommendations.py als
uvicorn --factory gamerec.api:app_from_env --app-dir src --port 8000
python scripts/ai_embed.py products
python scripts/ai_similar.py "a relaxing farming game"
```

Put `GAMEREC_HOME=sample` in front of a Python command to try it on the invented shop first.

**Write down what you found:** [`03_als.md`](../notes/03_als.md), [`search_and_embeddings.md`](../notes/ai/search_and_embeddings.md). Each table says which command gives the number.

## 3. Check each other

Read and approve the other’s pull request. [How to do it](../docs/working_together.md) takes five minutes to read.

**The recommender developer checks:**

- [ ] Call each product tool with a product number that does not exist. The answer must be clear, not a crash.

**The AI tools developer checks:**

- [ ] Ask the API for a known user, an unknown user, and `k=0`. Is each answer what you agreed on?
- [ ] Take one game you know and look at the ten closest products. Do they make sense?

## 4. Done when

- [ ] `python scripts/course.py check 3` passes.
- [ ] The API returns 10 products for a known user, and popular products for an unknown one.
- [ ] ALS and the popular list stand in one table, with a 95% interval.
- [ ] The tools find a product by words and return its facts and reviews.
- [ ] Each of you explained **the other’s** part in five minutes.
- [ ] The week is recorded in [`06_weekly_record.md`](../project/06_weekly_record.md).

**Interview question:** Why can ALS not handle a new customer or a new product?

---

[← Week 2](week2.md) · [All weeks](README.md) · [Week 4 →](week4.md)
