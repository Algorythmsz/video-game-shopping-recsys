# 7-6: Tools that look up products and reviews

*Week 3, AI side, about 4 hours. Code: `visible_reviews`, `find_products`, `product_facts` and `sample_reviews` in [`lookup.py`](../src/gamerec/ai/lookup.py). Tests: `python scripts/course.py check 7-6`*

An LLM has read about a lot of games and will happily tell you a price from memory. The price might be wrong, or old, or completely made up. So we give it tools. The facts come from our tables and the LLM only picks what to look up.

A tool is just a function with a name, a description and typed arguments. The LLM asks for it and our code runs it, which means these functions decide what the LLM ever gets to see. Two things need care.

First, the answer has to stay hidden. Say the customer reviewed the hidden product on 5 May at 10:00. A review from 6 May might say "everyone is buying this now", and their own review says "I loved it". `visible_reviews` has to remove both. If one slips through, the agent looks brilliant in week 7 and the number is worthless.

| Review | Written | Visible with `before_ms` = 5 May, 10:00? |
|---|---|---|
| Another customer | 4 May | Yes |
| Another customer | 5 May, 10:00 exactly | No, "before" is strict |
| The same customer, same product | any time | No |

Second, say it when something is unknown. Many products have no price, and `None` stays `None`. If you send 0, the LLM recommends a free game. If you silently leave out a product that doesn't exist, the LLM fills the gap itself.

## What we decided

| Question | Options | Ours, and why |
|---|---|---|
| Product search | Vectors, a search server, words in the title | Words in the title. People often name a series or a device, and exact names are where embeddings are weak |
| Unknown ID | Raise an error, skip it, report it in `unknown_ids` | Report it, so the LLM finds out that its product doesn't exist |
| Reviews without a question | Newest, best rated, alternating bad and good | Alternating. With praise only, you never see why somebody would send it back |
| Description length | All of it, or the first 300 characters | 300 characters. Twenty full descriptions cost a lot of tokens in every call |

## What to do

Start with `visible_reviews` (30 min), then the other three, about an hour each at most. When the tests pass, look at the output for five real products together with the recommender side.

Searching titles won't find "that plumber game", so the assistant has to ask or try other words. Sellers also stuff their titles with keywords, which is why a shorter title wins a tie.

## If you're stuck

1. `before_ms or ...` treats 0 as "no limit". Compare with `is None`.
2. For `hide`, compare the pair `(user_id, product_id)` at once.
3. A tuple like `(-score, title_length, product_id)` sorts by all three rules.
4. For the alternating reviews, put them into three lists first, then take from two of them in a loop.

## Interview questions

- Why is the leakage check in the tool and not in the prompt?
- Which facts would you never let an LLM write from memory?
- What's the difference between "no result" and "I could not search", and why should the LLM know it?
