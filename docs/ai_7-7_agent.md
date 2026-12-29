# 7-7: Reordering 3, the agent

*Week 7, together, about 3.5 hours. Code: `run_tool`, `run_agent`, `ReorderTask.look_up` and `order_with_agent` in [`agent.py`](../src/gamerec/ai/agent.py). Tests: `python scripts/course.py check 7-7`. You need 7-6 and 7-11, and 7-2 for real reviews.*

Descriptions rarely say whether a game is fun alone or gets boring after a week. Reviews do. But you can't put 20 products with all their reviews into one call and still afford it. So here the LLM decides which few facts are missing and looks up only those.

If you've never written an agent, it's less mysterious than it sounds. It's a loop:

1. Send the messages and the list of tools.
2. The LLM answers something like "please run `look_up_reviews` with P4, 'fun alone?'".
3. Your code runs it and sends back the result.
4. Repeat until the LLM calls `finish`.

The LLM never runs anything itself, it only asks. So all the safety is in our code:

| What can go wrong | What we do |
|---|---|
| It never stops | `max_turns`, and at most 5 lookups |
| Wrong arguments | The schema catches them, and the error goes back so it can try again |
| A tool crashes | It only hears "the tool failed", because details could contain paths or keys |
| The reply is cut off in the middle of a tool call | We only run tools if `stop_reason` is `tool_use` |
| It cites a review it never read | We remove the review ID unless a tool returned it for that product |
| Anything else | The ranking order |

## What we decided

| Question | Options | Ours, and why |
|---|---|---|
| Framework | LangGraph, an SDK's tool runner, your own loop | Our own. It's about 25 lines, and afterwards we can explain every step and judge the frameworks better. At work a framework may well be the better choice |
| How many agents | Several with roles, or one | One. It's one task with two tools, and more agents means more calls and more places to fail |
| Lookup limit | None, or 5 | 5, so we know the highest possible cost in advance. Try 2 and 5 on validation users |
| How it ends | Parse the final text, or a `finish` tool | The `finish` tool. The order arrives already checked by a schema |

## What to do

`run_tool` and `run_agent` take about an hour and a half. That gives you a general agent loop, and the assistant in week 8 uses it as it is. `look_up` and `order_with_agent` take a bit over an hour. Then:

```bash
python scripts/ai_embed.py reviews                              # vectors for the review search
python scripts/ai_compare.py run --method agent --users 5       # look at cost and fallbacks
```

Read a few runs step by step. Does it only look up the famous products? Does it search for things like "why is this good", which of course finds praise?

Then take half an hour and talk about how much you'd hand over to an agent. Checking conditions, looking things up, buying something? Put your answer in the decision log.

One thing about reviews with hidden instructions: this agent can only read and reorder, so the worst that can happen is a bad order. That's also why it has no other tools.

## If you're stuck

1. Append `reply.content` unchanged. The API needs the original blocks in the next request.
2. All tool results of one turn go into one user message.
3. Check for a bad `stop_reason` before you append anything.
4. `lambda: task.result is not None` is the whole `is_done`.
5. If your agent always returns the ranking order, print `fallback`. It names the exception.

## Interview questions

- What's the difference between a fixed workflow and an agent, and which one is this?
- How do you limit the cost of an agent?
- What can an attacker achieve with a hidden instruction in a review, and what not?
