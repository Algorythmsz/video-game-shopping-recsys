# Exercise 7-7. Reordering 3: an agent that looks up reviews

**Week 7, 3.5 hours. Together.** One types, the other reads along. Swap at every TODO  
**You write:** `run_tool`, `run_agent`, `ReorderTask.look_up`, `order_with_agent` in `src/gamerec/ai/agent.py`  
**Needs first:** 7-6 and 7-11. For real reviews 7-2  
**Check:** `pytest tests/ai/test_7_7_agent.py`

## What reordering 2 cannot do

A description rarely says whether a game is fun alone or gets boring after a week. Reviews do. But 20 products with all their reviews do not fit into one affordable call. So the LLM decides which few facts are missing and looks up only those.

## The idea: an agent is a loop

1. Send the messages and the list of tools.
2. The LLM answers "please run `look_up_reviews` with P4, 'fun alone?'".
3. Your code runs it and sends back the result.
4. Repeat until the LLM calls `finish`.

The LLM never runs anything. It only asks. What makes the loop safe is written in code:

| Danger | Guard |
|---|---|
| It never stops | `max_turns`, and a budget of 5 lookups |
| Wrong arguments | Checked by the schema. The error goes back so it can correct itself |
| A tool crashes | It hears only "the tool failed". Details could contain paths or keys |
| A cut-off reply contains half a tool call | Run tools only if `stop_reason` is `tool_use` |
| It cites a review it never read | The review id is removed unless a tool returned it for that product |
| Anything else breaks | The ranking order |

## Options

| Question | Options | Chosen and why |
|---|---|---|
| Framework | LangGraph, an SDK's tool runner, **your own loop** | About 25 lines. After writing it you can explain every step, and frameworks become easy to judge. At work a framework may be the better choice |
| How many agents | Several with roles, **one** | One task with two tools. More agents mean more calls and more places to fail |
| Lookup limit | None, **5** | You can state the highest possible cost in advance. Try 2 and 5 on validation users |
| How it ends | Parse the final text, **a `finish` tool** | The order arrives checked by a schema |

## Steps

1. `run_tool` (35 min), `run_agent` (60 min). Now you have a general agent loop. The assistant in week 8 uses it unchanged.
2. `look_up` (25 min), `order_with_agent` (45 min).
3. `python scripts/ai_embed.py reviews` (vectors for the review search), then `python scripts/ai_compare.py run --method agent --users 5`. Read cost and fallbacks. (15 min)
4. Discuss: **how much would you hand over to an agent?** Checkable conditions, looking things up, buying? Note it in the decision log. (30 min)

## When it fails

- The agent looks up popular candidates and ignores the rest.
- It searches for confirmation: "why is this good" finds praise.
- A review contains an instruction. The agent can only read and reorder, so the worst result is a bad order. That is the reason it has no other tools.

## Hints (one at a time)

1. Append `reply.content` unchanged. The API needs the original blocks in the next request.
2. All tool results of one turn go into **one** user message.
3. Check for a bad `stop_reason` before you append anything.
4. `lambda: task.result is not None` is the whole `is_done`.
5. If your agent always returns the ranking order, print `fallback`. It names the exception.

## Interview questions

- What is the difference between a fixed workflow and an agent, and which one is this?
- How do you limit the cost of an agent?
- What can an attacker achieve with a hidden instruction in a review, and what not?
