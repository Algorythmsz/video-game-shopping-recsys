# S-1: Self-check before we show an answer

*Week 8, recommender side, about 1.5 hours. Code: `prices_in` and `find_problems` in [`self_check.py`](../src/gamerec/ai/self_check.py). Tests: `python scripts/course.py check S-1`. You need 7-12 first.*

The tools return true data, but the LLM still writes the final answer, and on the way it can mix things up. It might put the price of one game next to the name of another, or quote a review nobody wrote.

So the assistant never shows anything directly. It calls `show_products`, and this check runs first. The recommender side writes it, because whoever wrote the filters is probably blind to their holes.

| Kind | Example | How code finds it |
|---|---|---|
| `unknown_product` | A game that doesn't exist | Not in the product table |
| `not_offered` | A real game, but from memory | No tool returned it |
| `repeated` | The same game twice | Already in the list |
| `breaks_conditions` | $45 although the limit is $30 | `check_product` is not "ok" |
| `wrong_price` | "Only $19.99", but it costs $29.99 | Dollar amounts in the reason |
| `unread_review` | Cites a review of another game | Not among the reviews that were read |
| `false_quote` | A quote nobody wrote | Not found in the review |

The problems go back to the LLM with their names and it can try again. If it doesn't manage within the turn limit, the customer gets ordinary recommendations.

## Who should check?

| | Good | Bad |
|---|---|---|
| Ask the LLM "are you sure?" | Easy | The same model makes the same mistake |
| A second LLM as judge | Understands meaning | Costs a call, and it's wrong sometimes. Could be worth it later, for "does the quote support the reason?" |
| Compare with the data in code (we use this) | Exact, free, fast | Only works for facts that are in a table |

## What to do

Both functions take a bit over an hour. Then sit down together and try to fool it. Which false sentence gets through? Write two of them into `notes/ai/mistake_tests.md`.

You will find some. "Great for two players" without a quote passes, even if no review says so. "Thirty dollars" in words isn't found. And you can cut a real quote so that it means the opposite, like "fun" from "not fun".

## If you're stuck

1. In the pattern for prices, try "digits with commas" before "digits only".
2. Collect the kinds of one product in a list and add them at the end. Only `unknown_product` skips the rest.
3. The customer's own limit may be mentioned: "under your $30" is not a wrong price.
4. If the review belongs to another product, treat it as if there were no review.

## Interview questions

- Which kinds of made-up statements can code find, and which not?
- Why send the problem back to the LLM and not just delete the product?
