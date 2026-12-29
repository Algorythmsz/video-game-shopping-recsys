# Exercise 7-11. Reordering 2: one LLM call

**Week 6, 2.5 hours. Owner: AI tools.**  
**You write:** `render_choice`, `repair_order`, `order_with_one_call` in `src/gamerec/ai/reorder_llm.py`  
**Needs first:** 7-6  
**Check:** `pytest tests/ai/test_7_11_reorder_llm.py`

## What reordering 1 cannot do

An embedding compares subjects. It cannot reason that a two-player party game suits "plays with my brother", or that a steering wheel suits someone who loves realistic driving. An LLM that sees all 20 products at once can, and it can say why.

## The idea

Send the tastes and 20 products with short labels P1 to P20, get back an order of labels. Then **never trust the list**:

| The LLM returns | `repair_order` |
|---|---|
| P3, P3, P1 | Drops the second P3 |
| P27 | Drops it: that product was never offered |
| Only 15 labels | Adds the missing 5 at the end, in the ranking order |

After the repair the result is always the same 20 products. An invented product cannot reach the customer.

If the call fails, is cut off or returns fewer than half of the labels, use the ranking order and record why. The comparison counts these cases as `fallback_rate`.

## Options

| Option | Calls for 20 products | Good | Bad | |
|---|---|---|---|---|
| Score each product alone | 20 | Order in the prompt cannot matter | The scores are hard to compare, more calls | |
| Compare pairs | up to 190 | Careful | Slow and expensive | |
| **One list** | 1 | Cheap, sees everything at once | The order in the prompt can influence the answer | **Chosen**, and 7-5 measures the influence |

Do not show rank, score or popularity. The LLM would copy the ranking and you would learn nothing.

## Steps

1. `render_choice` (35 min), `repair_order` (25 min), `order_with_one_call` (45 min).
2. `python scripts/ai_compare.py run --method one_call --users 5`, read cost and fallbacks, then 50 users.
3. Read ten orders with their reasons. Change the prompt at most three times, on `--period valid`. (30 min)

## When it fails

- LLMs tend to favour what is listed first and what is famous. The prompt forbids it, but only the shuffled run in 7-5 shows whether that helps.
- A reason is written to sound good. It is not a record of how the model decided.

## Hints (one at a time)

1. `product_facts` already cuts the description and keeps an unknown price as `None`. Remove `product_id` from its result.
2. `dict.fromkeys(...)` removes repetitions and keeps the order. That solves most of `repair_order`.
3. Translate labels back with the order you **showed**, but fill up with the **ranking** order.
4. Check `stop_reason` before you touch `data`.

## Interview questions

- Why 20 candidates and not all products?
- How do you guarantee that no invented product is shown?
- One list or pairs: how would you decide for 100 candidates?
