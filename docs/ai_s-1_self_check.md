# Exercise S-1. Self-check before the answer is shown

**Week 8, 1.5 hours. Owner: recommender.** You did not write the filters, so you look at them with fresh eyes  
**You write:** `prices_in`, `find_problems` in `src/gamerec/ai/self_check.py`  
**Needs first:** 7-12  
**Check:** `pytest tests/ai/test_s_1_self_check.py`

## What is missing without it

The tools return true data. But the LLM writes the final answer, and between reading and writing it can mix things up: the price of one game with the name of another, or a quote nobody wrote.

## The idea

The assistant does not show anything directly. It calls `show_products`, and this check runs first.

| Kind | Example | How code finds it |
|---|---|---|
| `unknown_product` | A game that does not exist | Not in the product table |
| `not_offered` | A real game, but from memory | No tool returned it |
| `repeated` | The same game twice | Seen earlier in the list |
| `breaks_conditions` | $45 although the limit is $30 | `check_product` is not "ok" |
| `wrong_price` | "Only $19.99", but it costs $29.99 | Dollar amounts in the reason |
| `unread_review` | Cites a review of another game | Not among the reviews that were read |
| `false_quote` | A quote nobody wrote | Not found in the review |

Problems go **back to the LLM** with their names, and it can try again. If it does not manage within the turn limit, the customer gets ordinary recommendations.

## Options

| Option | Good | Bad | |
|---|---|---|---|
| Ask the LLM "are you sure?" | Easy | The same model makes the same mistake | |
| A second LLM as judge | Can judge meaning | Costs a call and is wrong at times | Later, for "does the quote support the reason?" |
| **Compare with the data in code** | Exact, free, fast | Only for facts that are in a table | **Chosen** |

## Steps

`prices_in` (25 min), `find_problems` (45 min). Then try to fool it together: which false sentence passes? Write two into `notes/ai/mistake_tests.md`. (20 min)

## When it fails

- "Great for two players" without a quote passes, although no review says so.
- "Thirty dollars" in words is not found.
- A real quote can be cut so that the meaning changes: "fun" from "not fun".

## Hints (one at a time)

1. In the pattern for prices, try "digits with commas" before "digits only".
2. Collect the kinds of one product in a list and add them at the end. Only `unknown_product` skips the rest.
3. The customer's own limit may be mentioned: "under your $30" is not a wrong price.
4. If the review belongs to another product, treat it as if there were no review.

## Interview questions

- Which kinds of made-up statements can code find, and which not?
- Why send the problem back to the LLM instead of deleting the product?
