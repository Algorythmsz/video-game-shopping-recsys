# S-1: Self-check before we show an answer

*Week 8, recommender side, about 1.5 hours. Code: `prices_in` and `find_problems` in [`self_check.py`](../src/gamerec/ai/self_check.py). Tests: `python scripts/course.py check S-1`. You need 7-12 first.*

The tools return accurate data, but the LLM still writes the final response—and it can mix things up along the way. It might attach one game's price to another game's title, or quote a review nobody wrote.

So the assistant never displays products directly. It calls `show_products`, which runs this self-check first. The recommender side writes it, since whoever built the filters is likely blind to their own edge cases.

| Kind | Example | How code finds it |
|---|---|---|
| `unknown_product` | A game that doesn't exist | Not in the product table |
| `not_offered` | A real game, but from memory | No tool returned it |
| `repeated` | The same game twice | Already in the list |
| `breaks_conditions` | Costs $45 when the limit is $30 | `check_product` is not "ok" |
| `wrong_price` | Says "Only $19.99" when it costs $29.99 | Dollar amounts parsed from the explanation |
| `unread_review` | Cites a review from another game | Not among the reviews returned by tools |
| `false_quote` | A quote nobody wrote | Not found in the review |

Any flagged issues are returned to the LLM by name so it can retry. If it still fails within the turn limit, the customer falls back to standard recommendations.

## Who should check?

| | Good | Bad |
|---|---|---|
| Ask the LLM "are you sure?" | Easy | The same model makes the same mistake |
| Second LLM as judge | Understands meaning | Costs another call and still makes mistakes; could be worth adding later to check whether a quote supports the explanation |
| Check against data in code (we use this) | Exact, free, fast | Only catches facts stored in a table |

## What to do

Expect a bit over an hour for both functions. Then sit down together and try to break it: what false claims slip past? Record two of them in `notes/ai/mistake_tests.md`.

You'll definitely find some. "Great for two players" passes without a quote even if no review says it. Spelled-out prices like "thirty dollars" aren't caught. And you can snip a real quote to invert its meaning, like pulling "fun" out of "not fun."

## If you're stuck

1. In the pattern for prices, try "digits with commas" before "digits only".
2. Collect all issue kinds for a product in a list and append them at the end; only `unknown_product` skips the remaining checks.
3. The customer's own limit may be mentioned: "under your $30" is not a wrong price.
4. If the review belongs to another product, treat it as if there were no review.

## Interview questions

- Which kinds of hallucinated statements can code catch, and which can't it?
- Why send the errors back to the LLM instead of just dropping the product?
