# 7-11: Reordering 2, one LLM call

*Week 6, AI side, about 2.5 hours. Code: `render_choice`, `repair_order`, and `order_with_one_call` in [`reorder_llm.py`](../src/gamerec/ai/reorder_llm.py). Tests: `python scripts/course.py check 7-11`. You need 7-6 first.*

An embedding only compares topics. It can't figure out that a two-player party game fits someone who "plays with my brother," or that a steering wheel fits someone who loves realistic driving. An LLM viewing all 20 products at once can—and it can explain why.

We send the customer's tastes and the 20 products with short labels, P1 to P20, and get back an ordered list of labels. Never trust that list blindly:

| The LLM returns | What `repair_order` does |
|---|---|
| P3, P3, P1 | Drops the second P3 |
| P27 | Drops it since we never offered that product |
| Only 15 labels | Appends the missing 5 at the end in base ranking order |

That way we always return the exact same 20 products, and an invented product can never reach the customer. If the call fails, gets truncated, or returns fewer than half the labels, we fall back to the base ranking order and log the reason. The comparison tracks these under `fallback_rate`.

## How do you ask an LLM to sort?

| | Calls for 20 products | Good | Bad |
|---|---|---|---|
| Score each product individually | 20 | Prompt order can't bias the score | Scores aren't calibrated across calls, and it takes many calls |
| Pairwise comparison | up to 190 | Thorough | Slow and expensive |
| Single list (we use this) | 1 | Cheap and sees all candidates at once | Prompt order can bias the output (we measure this in 7-5) |

Don't include the original rank, score, or popularity—the LLM would just copy the base ranking and we'd learn nothing.

## What to do

The code takes a bit under two hours. Then start with 5 users:

```bash
python scripts/ai_compare.py run --method one_call --users 5
```

Check the cost and fallback count, then scale up to 50 users. Read through ten rankings along with their explanations. You can revise the prompt at most three times, always on `--period valid`.

LLMs tend to favor items listed first and well-known titles. The prompt asks it not to, but only the shuffled run in 7-5 will show whether that works. Also, take the explanations with a grain of salt—they're written to sound plausible, not to reveal how the model actually decided.

## If you're stuck

1. `product_facts` already cuts the description and keeps an unknown price as `None`. Remove `product_id` from its result.
2. `dict.fromkeys(...)` removes duplicates while preserving order—that's most of `repair_order`.
3. Map labels back using the order you displayed, then pad any missing items using the base ranking order.
4. Check `stop_reason` before you touch `data`.

## Interview questions

- Why 20 candidates and not all products?
- How do you guarantee that no invented product reaches the user?
- Single list vs. pairwise comparison: how would you decide for 100 candidates?
