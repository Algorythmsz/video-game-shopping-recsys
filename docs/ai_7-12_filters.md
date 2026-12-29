# Exercise 7-12. Price and console filters

**Week 7, 2 hours. Owner: AI tools.**  
**You write:** `platforms_in`, `check_product`, `filter_products` in `src/gamerec/ai/filters.py`  
**Needs first:** nothing  
**Check:** `pytest tests/ai/test_7_12_filters.py`

## What is missing without it

"Under $30" is either true or false. An LLM gets it right most of the time, and the one time it does not, the customer has a $45 game in the cart. A comparison in code is right every time, takes no time and costs nothing.

## The idea: three answers, not two

| Product | Condition: max $30, Nintendo Switch | Result |
|---|---|---|
| $30.00, Switch | Both met. The limit itself is allowed | ok |
| $35, console unknown | The price fails for certain | fails |
| No price, Switch | Nobody knows | **unknown** |

Unknown products are not shown, but they are **counted**. Then the assistant can say "2 more have no known price".

The LLM still has a job: it turns "around thirty bucks, for my Switch" into `max_price: 30, platforms: ["Switch"]`. From there code takes over. `tighten` (provided) keeps a limit for the whole request, so the LLM cannot drop it when it finds nothing.

## Options

| Question | Options | Chosen and why |
|---|---|---|
| Who reads the request | Fixed patterns, **the LLM** | People write limits in too many ways |
| Who applies the limit | The LLM, **code** | It must always hold |
| Unknown price | Treat as matching, hide silently, **separate answer** | The first breaks a promise, the second hides the gap in the data |
| "Xbox" | Ask back, one console, **all current ones** | Rather one product too many than none |

## Steps

`platforms_in` (40 min), `check_product` (35 min), `filter_products` (20 min). Then count for the real data: how many products have a price, how many a console? Write both numbers down. They decide how useful the filters are. (25 min)

## When it fails

- Prices are from 2023. The page says so.
- A price can belong to another edition of the same product.
- A controller for the Switch passes the console filter. The filter knows the console, not whether it is a game.

## Hints (one at a time)

1. Build one pattern of all names, the longest first, with `\b` on both sides. `re.findall` never uses a part of the text twice.
2. `if conditions.max_price` is wrong for 0. Compare with `is not None`.
3. A certain "fails" beats "unknown", so do not return "unknown" too early.

## Interview questions

- Which parts of a request belong to the LLM, and which to code?
- What do you do with missing values in a filter, and who should decide that?
