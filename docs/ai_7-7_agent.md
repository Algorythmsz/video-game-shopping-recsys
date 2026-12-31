# 7-7: Reordering 3, the agent

*Week 7, together, about 3.5 hours. Code: `run_tool`, `run_agent`, `ReorderTask.look_up`, and `order_with_agent` in [`agent.py`](../src/gamerec/ai/agent.py). Tests: `python scripts/course.py check 7-7`. You need 7-6 and 7-11, and 7-2 for real reviews.*

Product descriptions rarely say whether a game is fun solo or gets boring after a week. Reviews do. Still, you can't afford to stuff 20 products and all their reviews into a single call. Instead, the LLM decides which few facts are missing and looks up only those.

If you've never written an agent, it's less mysterious than it sounds. It's a loop:

1. Send the messages and the list of tools.
2. The LLM replies with a tool request, such as "run `look_up_reviews` with P4, 'fun alone?'."
3. Your code runs it and sends back the result.
4. Repeat until the LLM calls `finish`.

The LLM never executes anything itself—it only makes requests. That puts all the guardrails in our code:

| What can go wrong | What we do |
|---|---|
| Infinite loop | Cap with `max_turns` and at most 5 lookups |
| Invalid arguments | The schema rejects them and returns the error so the LLM can retry |
| Tool crash | Return only "the tool failed," since tracebacks could leak paths or keys |
| Reply truncated mid-tool-call | Only execute tools when `stop_reason` is `tool_use` |
| Cites an unread review | Strip any review ID not returned by a tool for that product |
| Any other failure | Fall back to the base ranking order |

## What we decided

| Question | Options | Ours, and why |
|---|---|---|
| Framework | LangGraph, an SDK tool runner, or a custom loop | Our own loop. It's about 25 lines, lets us explain every step, and helps us evaluate frameworks later. On the job, a framework may well be the better call |
| Number of agents | Multiple specialized agents, or one | One. It's a single task with two tools, and extra agents mean more calls and more failure points |
| Lookup limit | Unlimited, or 5 | 5, so we can bound maximum cost up front. Try both 2 and 5 on validation users |
| Termination | Parse final text, or use a `finish` tool | A `finish` tool, so the final ordering arrives already schema-validated |

## What to do

`run_tool` and `run_agent` take about an hour and a half. That gives you a general agent loop that the shopping assistant in week 8 reuses as-is. `look_up` and `order_with_agent` take a bit over an hour. Then run:

```bash
python scripts/ai_embed.py reviews                              # vectors for the review search
python scripts/ai_compare.py run --method agent --users 5       # look at cost and fallbacks
```

Inspect a few runs step by step. Does it only look up popular products? Does it search for biased queries like "why is this good," which naturally surface praise?

Then spend half an hour discussing how much autonomy you'd actually hand an agent—checking constraints, looking up info, making a purchase—and record your conclusion in the decision log.

One note on reviews containing hidden instructions: this agent can only read and reorder, so the worst-case outcome is a bad ranking. That's also why we don't give it any other tools.

## If you're stuck

1. Append `reply.content` unchanged. The API needs the original blocks in the next request.
2. Put all tool results from a single turn into one user message.
3. Check for a bad `stop_reason` before you append anything.
4. `lambda: task.result is not None` is the whole `is_done`.
5. If your agent always returns the ranking order, print `fallback`. It names the exception.

## Interview questions

- What's the difference between a fixed workflow and an agent, and which one is this?
- How do you limit the cost of an agent?
- What can an attacker accomplish with a hidden instruction in a review, and what can't they do?
