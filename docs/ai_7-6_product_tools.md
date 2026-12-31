# 7-6: Tools that look up products and reviews

*Week 3, AI side, about 4 hours. Code: `visible_reviews`, `find_products`, `product_facts`, and `sample_reviews` in [`lookup.py`](../src/gamerec/ai/lookup.py). Tests: `python scripts/course.py check 7-6`*

An LLM has read about plenty of games and will happily quote a price from memory—even if it's wrong, outdated, or completely invented. So we give it tools: facts come from our tables, and the LLM only decides what to look up.

A tool is just a function with a name, a description, and typed arguments. The LLM requests a call and our code executes it, which means these functions control everything the LLM can see. Two details require care.

First, the held-out answer has to stay hidden. Suppose the customer reviewed the hidden product on 5 May at 10:00. A review from 6 May might say "everyone is buying this now," and the customer's own review says "I loved it." `visible_reviews` has to filter out both. If either slips through, the agent looks brilliant in week 7 and the metric is worthless.

| Review | Written | Visible with `before_ms` = 5 May, 10:00? |
|---|---|---|
| Another customer | 4 May | Yes |
| Another customer | 5 May, 10:00 exactly | No, "before" is strict |
| The same customer, same product | Any time | No |

Second, be explicit when data is missing. Many products have no price, and `None` must stay `None`—if you send 0, the LLM will recommend it as a free game. Likewise, if you silently omit a nonexistent product, the LLM will fill in the gap from memory.

## What we decided

| Question | Options | Ours, and why |
|---|---|---|
| Product search | Vectors, a search server, or title keywords | Title keywords. Users often name a series or console, and exact names are where embeddings are weak |
| Unknown ID | Raise an error, skip it, or report it in `unknown_ids` | Report it in `unknown_ids`, so the LLM learns that the product doesn't exist |
| Reviews without a query | Newest, highest rated, or alternating negative and positive | Alternating. Showing only praise hides why someone might return the product |
| Description length | Full text, or the first 300 characters | First 300 characters. Twenty full descriptions burn too many tokens on every call |

## What to do

Start with `visible_reviews` (about 30 minutes), then tackle the other three (at most an hour each). Once the tests pass, inspect the output for five real products together with the recommender side.

Title search won't find "that plumber game," so the assistant has to ask follow-up questions or try other terms. Sellers also stuff titles with keywords, which is why shorter titles win ties.

## If you're stuck

1. `before_ms or ...` treats 0 as "no limit". Compare with `is None`.
2. For `hide`, compare the pair `(user_id, product_id)` at once.
3. A tuple like `(-score, title_length, product_id)` sorts by all three rules.
4. For the alternating reviews, put them into three lists first, then take from two of them in a loop.

## Interview questions

- Why is the leakage check in the tool and not in the prompt?
- Which facts would you never let an LLM write from memory?
- What's the difference between "no results" and "search failed," and why should the LLM know which happened?
