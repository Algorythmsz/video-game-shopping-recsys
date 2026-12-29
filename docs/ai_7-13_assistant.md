# Exercise 7-13. The shopping assistant

**Week 8, 3 hours. Together.** One types, the other reads along. Swap at every TODO  
**You write:** `Session.find`, `resolve_pending`, `answer` in `src/gamerec/ai/assistant.py`  
**Needs first:** 7-6, 7-7, 7-12, S-1  
**Check:** `pytest tests/ai/test_7_13_assistant.py`

## What is new

The reordering agent starts with 20 given products. Here the customer speaks first: "a game to play with a friend on one screen, under $30". The recommender becomes a **tool** that the assistant calls.

```
request -> find_products: recommender or title search -> filters (code) -> reordering -> 8 products
        -> look_up_reviews: "fun with a friend?"
        -> show_products: self-check (code) -> at most 3 products with reasons
```

Everything in this chain exists already. You write how the parts work together.

## Three decisions

**The recommender suggests, code filters, the taste orders.** The filter runs before the reordering. The other way round you would pay for ordering products that are thrown away.

**The customer decides what is remembered.** "I don't like horror" makes the LLM propose a taste. The page asks yes or no. The click calls `resolve_pending`, which is **not** a tool. If it were one, the LLM could say yes for the customer, or a hidden instruction in a review could.

**It never shows an error.** If the LLM is down, the customer sees recommendations that still respect the limits understood so far.

## Options

| Question | Options | Chosen and why |
|---|---|---|
| Structure | Fixed steps, **an agent with 4 tools**, several agents | Requests differ too much for fixed steps. One agent is enough for four tools |
| Reordering inside | Whatever sounds best, **what won in 7-5** | Use `--reorder ranking` if AI did not help. That is a good result, not a failure |
| Memory | **The conversation only**, a database | Enough for the demo. A real shop needs storage, a list to view and a delete button |
| Page | A framework, **one HTML page** | The interface is not what you want to show |

## Steps

1. `find` (45 min), `resolve_pending` (25 min), `answer` (45 min).
2. `python scripts/ai_assistant.py chat`. Try a request, a request that cannot be met, and "I don't like horror".
3. Outage drill: `python scripts/ai_assistant.py chat --llm-down`. It must still show products.
4. The page: `APP_USER=... APP_PASSWORD=... python scripts/ai_assistant.py serve`, then deploy it the way you did in week 4, with one instance at most (`--max-instances 1`), because conversations live in memory. Put the key and the login into the cloud's secret store, not into the image. (45 min)

**The assistant stays behind the login.** It quotes reviews, and the data has no stated licence. The public address shows only product number, name and score.

`--api URL` takes the candidates from your deployed API instead of the saved file. The API returns at most 20 products, so a strict filter can leave none. Without `--api` popular products fill the pool to 100.

## When it fails

- The LLM puts "relaxing" into `words`, and no title contains it. Look at the tool calls when a result surprises you.
- A long conversation costs more with every message, because all of it is sent again.
- Two people share one login, so there is no real customer account.

## Hints (one at a time)

1. `(arguments.words or "").strip()` covers null and spaces.
2. Do not call the reordering with an empty list.
3. Remember `len(messages) - 1` before you start. In the fallback, delete from there.
4. `AgentStopped` is an `Exception` too, so catch it first.

## Interview questions

- Where was AI not needed in this assistant?
- What happens if the LLM is down for an hour?
- Why can the LLM not confirm a taste itself?
