# 7-13: The shopping assistant

*Week 8, together, about 3 hours. Code: `Session.find`, `resolve_pending`, and `answer` in [`assistant.py`](../src/gamerec/ai/assistant.py). Tests: `python scripts/course.py check 7-13`. You need 7-6, 7-7, 7-12, and S-1.*

Up to now, we handed the agent 20 products. Here, the customer speaks first: "a game to play with a friend on one screen, under $30." The recommender becomes one of the tools the assistant can call.

```
request -> find_products: recommender or title search -> filters (code) -> reordering -> 8 products
        -> look_up_reviews: "fun with a friend?"
        -> show_products: self-check (code) -> at most 3 products with reasons
```

All the pieces already exist. What's left is wiring them together—and getting a few subtle details right along the way.

Filtering runs before reordering. The other way around, we'd pay an LLM to sort products we immediately throw away.

The customer controls what gets remembered. If they write "I don't like horror," the LLM can propose saving that preference, and the UI asks the customer to confirm yes or no. Clicking calls `resolve_pending`, which is intentionally not a tool—if it were, the LLM (or a hidden instruction in a review) could approve it on the customer's behalf.

And the customer should never see an error page. If the LLM is down, they fall back to standard recommendations that still honor every constraint parsed so far.

## What we decided

| Question | Options | Ours, and why |
|---|---|---|
| Architecture | Fixed pipeline, one agent with 4 tools, or multiple agents | One agent. Requests vary too much for a fixed pipeline, and four tools don't warrant multiple agents |
| Internal reordering | Whatever sounds best, or the winner from 7-5 | The winner from 7-5. If AI didn't help, use `--reorder ranking` and state why |
| Memory | In-conversation only, or a database | In-conversation only—enough for a demo. A real store needs persistent storage, a settings page to view preferences, and a delete button |
| UI | A frontend framework, or a single HTML page | A single HTML page. The frontend isn't the focus of this project |

## What to do

Expect about two hours for the three functions. Then try chatting with it:

```bash
python scripts/ai_assistant.py chat
python scripts/ai_assistant.py chat --llm-down      # it must still show products
```

Try a normal request, an impossible one, and "I don't like horror." If a result surprises you, inspect the tool calls—often the LLM puts a word like "relaxing" into `words`, and no product title contains it.

Then launch the web UI:

```bash
APP_USER=... APP_PASSWORD=... python scripts/ai_assistant.py serve
```

It runs locally, just like the API. Run only a single instance because conversations live in memory. Keep the API key and login credentials in environment variables—never in a committed file or container image. If you deploy it later, move them to your cloud's secret manager and set `--max-instances 1` on Cloud Run.

The assistant has to stay behind a login because it quotes reviews and the dataset has no redistribution license. The recommendation API only returns product ID, name, and score.

With `--api URL` (for example, `--api http://127.0.0.1:8080`), it pulls candidates from the running API. Because that endpoint returns at most 20 products, a strict filter can leave zero matches. Without `--api`, popular products pad the pool up to 100.

Two limitations we accept for a demo: long conversations get more expensive with every turn because the full history is resent, and everyone shares a single login instead of having real customer accounts.

## If you're stuck

1. `(arguments.words or "").strip()` handles `None` and whitespace.
2. Don't call the reorderer on an empty list.
3. Save `len(messages) - 1` before starting, and truncate from there on fallback.
4. `AgentStopped` is an `Exception` too, so catch it first.

## Interview questions

- Where was AI not needed in this assistant?
- What happens if the LLM is down for an hour?
- Why can't the LLM confirm a taste itself?
