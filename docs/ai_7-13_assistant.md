# 7-13: The shopping assistant

*Week 8, together, about 3 hours. Code: `Session.find`, `resolve_pending` and `answer` in [`assistant.py`](../src/gamerec/ai/assistant.py). Tests: `python scripts/course.py check 7-13`. You need 7-6, 7-7, 7-12 and S-1.*

Until now somebody handed the agent 20 products. Here the customer speaks first: "a game to play with a friend on one screen, under $30". The recommender turns into one of the tools the assistant can call.

```
request -> find_products: recommender or title search -> filters (code) -> reordering -> 8 products
        -> look_up_reviews: "fun with a friend?"
        -> show_products: self-check (code) -> at most 3 products with reasons
```

All the pieces exist already. What's left is making them work together, and a few things to get right on the way.

The filter runs before the reordering. The other way round we'd pay an LLM to sort products we then throw away.

The customer decides what we remember. If they write "I don't like horror", the LLM may suggest saving that, and the page asks yes or no. The click calls `resolve_pending`, which is not a tool, and that's on purpose. If it were one, the LLM could say yes for the customer, and so could a hidden instruction in a review.

And the customer never sees an error page. If the LLM is down, they get normal recommendations that still respect the limits we've understood so far.

## What we decided

| Question | Options | Ours, and why |
|---|---|---|
| Structure | Fixed steps, one agent with 4 tools, several agents | One agent. Requests are too different for fixed steps, and four tools don't need a team |
| Reordering inside | Whatever sounds best, or what won in 7-5 | What won. If AI didn't help, use `--reorder ranking` and say so |
| Memory | Only the conversation, or a database | The conversation. It's enough for a demo. A real shop needs storage, a page where you see it and a delete button |
| Page | A framework, or one HTML page | One page. The interface isn't what we want to show |

## What to do

About two hours for the three functions. Then talk to it:

```bash
python scripts/ai_assistant.py chat
python scripts/ai_assistant.py chat --llm-down      # it must still show products
```

Try a normal request, one that can't be met, and "I don't like horror". If a result surprises you, look at the tool calls. Often the LLM put something like "relaxing" into `words`, and no title contains that.

Then the page:

```bash
APP_USER=... APP_PASSWORD=... python scripts/ai_assistant.py serve
```

Deploy it like in week 4, but with one instance at most (`--max-instances 1`), because the conversations live in memory. The key and the login go into the cloud's secret store, never into the image.

The assistant has to stay behind the login. It quotes reviews, and the dataset doesn't come with a license. The public URL only shows product number, name and score.

With `--api URL` it takes the candidates from the deployed API. That one returns at most 20 products, so a strict filter can leave nothing. Without `--api`, popular products fill the pool up to 100.

Two limits we accept for a demo: a long conversation gets more expensive with every message, because everything is sent again, and everybody shares one login, so there are no real customer accounts.

## If you're stuck

1. `(arguments.words or "").strip()` covers null and spaces.
2. Don't call the reordering with an empty list.
3. Remember `len(messages) - 1` before you start. In the fallback, delete from there.
4. `AgentStopped` is an `Exception` too, so catch it first.

## Interview questions

- Where was AI not needed in this assistant?
- What happens if the LLM is down for an hour?
- Why can't the LLM confirm a taste itself?
