# 7-11: Reordering 2, one LLM call

*Week 6, AI side, about 2.5 hours. Code: `render_choice`, `repair_order` and `order_with_one_call` in [`reorder_llm.py`](../src/gamerec/ai/reorder_llm.py). Tests: `python scripts/course.py check 7-11`. You need 7-6 first.*

An embedding only compares subjects. It can't work out that a two-player party game suits somebody who "plays with my brother", or that a steering wheel suits somebody who loves realistic driving. An LLM that sees all 20 products at once can, and it can tell us why.

We send the tastes and the 20 products with short labels, P1 to P20, and get back an order of labels. Never trust that list:

| The LLM returns | What `repair_order` does |
|---|---|
| P3, P3, P1 | Drops the second P3 |
| P27 | Drops it, we never offered that product |
| Only 15 labels | Adds the missing 5 at the end, in the ranking order |

So we always end up with the same 20 products, and a made-up one can't reach the customer. If the call fails, gets cut off or returns fewer than half of the labels, we use the ranking order and write down why. The comparison counts those as `fallback_rate`.

## How do you ask an LLM to sort?

| | Calls for 20 products | Good | Bad |
|---|---|---|---|
| Score each product alone | 20 | The order in the prompt can't matter | The scores are hard to compare, and it's a lot of calls |
| Compare pairs | up to 190 | Careful | Slow and expensive |
| One list (we use this) | 1 | Cheap, sees everything at once | The order in the prompt can influence the answer. We measure that in 7-5 |

Don't show it the rank, the score or the popularity. It would just copy the ranking and we'd learn nothing.

## What to do

The code takes a bit under two hours. Then start with 5 users:

```bash
python scripts/ai_compare.py run --method one_call --users 5
```

Look at the cost and the fallbacks, then go to 50. Read ten orders with their reasons. You can change the prompt three times at most, on `--period valid`.

LLMs like whatever comes first and whatever is famous. The prompt tells it not to, but only the shuffled run in 7-5 shows whether that helps. And don't take the reasons too seriously. They're written to sound good, they don't tell you how the model decided.

## If you're stuck

1. `product_facts` already cuts the description and keeps an unknown price as `None`. Remove `product_id` from its result.
2. `dict.fromkeys(...)` removes repetitions and keeps the order. That's most of `repair_order`.
3. Translate labels back with the order you showed, but fill up with the ranking order.
4. Check `stop_reason` before you touch `data`.

## Interview questions

- Why 20 candidates and not all products?
- How do you guarantee that no made-up product is shown?
- One list or pairs: how would you decide for 100 candidates?
