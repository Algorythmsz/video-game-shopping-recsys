# 7-12: Price and console filters

*Week 7, AI side, about 2 hours. Code: `platforms_in`, `check_product` and `filter_products` in [`filters.py`](../src/gamerec/ai/filters.py). Tests: `python scripts/course.py check 7-12`*

"Under $30" is either true or it isn't. An LLM gets that right most of the time, and the one time it doesn't, somebody has a $45 game in the cart. An `if` in Python gets it right every time and costs nothing.

The LLM still has something to do here. It turns "around thirty bucks, for my Switch" into `max_price: 30, platforms: ["Switch"]`, and from there our code takes over. `tighten`, which is already written, keeps a limit for the whole request, so the LLM can't quietly drop it when it finds nothing.

The filter has three answers:

| Product | Condition: at most $30, Nintendo Switch | Result |
|---|---|---|
| $30.00, Switch | Both met. The limit itself is allowed | ok |
| $35, console unknown | The price fails for sure | fails |
| No price, Switch | Nobody knows | unknown |

We don't show the unknown ones, but we count them, so the assistant can say "2 more have no known price".

## What we decided

| Question | Options | Ours, and why |
|---|---|---|
| Who reads the request | Fixed patterns, or the LLM | The LLM. People write limits in too many ways |
| Who applies the limit | The LLM, or code | Code, because it has to hold every time |
| Unknown price | Treat it as matching, hide it silently, or a separate answer | A separate answer. The first breaks a promise and the second hides a gap in the data |
| "Xbox" | Ask back, pick one console, or take all current ones | All current ones. Better one product too many than none |

## What to do

About an hour and a half for the functions. Then count in the real data how many products have a price and how many have a console, and write both numbers down. If most have no price, the price filter isn't worth much.

The prices are from 2023 (the page says so) and can belong to another edition of the same product. And a Switch controller passes the console filter, because the filter doesn't know whether something is a game.

## If you're stuck

1. Build one pattern of all names, the longest first, with `\b` on both sides. `re.findall` never uses a part of the text twice.
2. `if conditions.max_price` is wrong for 0. Compare with `is not None`.
3. A certain "fails" beats "unknown", so don't return "unknown" too early.

## Interview questions

- Which parts of a request belong to the LLM, and which to code?
- What do you do with missing values in a filter, and who should decide that?
