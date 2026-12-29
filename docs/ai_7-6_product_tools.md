# Exercise 7-6. Tools that look up products and reviews

**Week 3, 4 hours. Owner: AI tools.**  
**You write:** `visible_reviews`, `find_products`, `product_facts`, `sample_reviews` in `src/gamerec/ai/lookup.py`  
**Needs first:** nothing  
**Check:** `pytest tests/ai/test_7_6_lookup.py`

## What is missing without it

An LLM has read about many games and will happily state a price from memory. It can be wrong, outdated or invented. With tools, facts come from your tables and the LLM only chooses what to look up.

## The idea

A tool is an ordinary function with a name, a description and typed arguments. The LLM asks for it, **your code** runs it. So the function decides what the LLM can ever see. Two decisions matter here.

**Hide the answer.** Suppose the customer reviewed the hidden product on 5 May. A review of it from 6 May may say "everyone is buying this now", and the customer's own review says "I loved it". `visible_reviews` removes both. If it lets one through, the agent looks brilliant in week 7 and the number is worthless.

| Review | Written | Visible with `before_ms` = 5 May, 10:00? |
|---|---|---|
| Another customer | 4 May | Yes |
| Another customer | 5 May, 10:00 exactly | No, "before" is strict |
| The same customer, same product | any time | No |

**Say what is unknown.** Many products have no price. `None` stays `None`. If you send 0, the LLM recommends a free game. If you leave out an unknown product silently, the LLM fills the gap.

## Options

| Question | Options | Chosen and why |
|---|---|---|
| Product search | Vector search, a search server, **words in the title** | Words: customers often name a series or a device. Exact names are the weak spot of embeddings |
| Unknown id | Raise an error, skip it, **report it in `unknown_ids`** | The LLM must learn that its product does not exist |
| Reviews without a question | Newest, best rated, **alternating bad and good** | Only praise would hide the reason a customer returns the product |
| Description length | Full, **first 300 characters** | 20 full descriptions cost a lot of tokens on every call |

## Steps

`visible_reviews` (30 min), `find_products` (60 min), `product_facts` (40 min), `sample_reviews` (60 min). Then read the output for five real products together with the recommender owner. (30 min)

## When it fails

- Title search does not find "that plumber game". The assistant then has to ask or to search with other words.
- Titles in the data are written by sellers and can be long and full of keywords. That is why a shorter title wins a tie.
- A review is dated when it was written, not when the game was bought.

## Hints (one at a time)

1. `before_ms or ...` treats 0 as "no limit". Compare with `is None`.
2. For `hide`, compare the pair `(user_id, product_id)` at once.
3. A tuple such as `(-score, title_length, product_id)` sorts by all three rules.
4. For alternating, put the reviews into three lists first, then take from two of them in a loop.

## Interview questions

- Why does the leakage check live in the tool and not in the prompt?
- Which facts would you never let an LLM write from memory?
- What is the difference between "no result" and "I could not search", and why should the LLM know it?
