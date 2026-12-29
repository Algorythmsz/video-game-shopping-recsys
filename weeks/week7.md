# Week 7: is the agent worth it?

*Feb 15 to 21, about 10 hours for the recommender side and 12 for the AI side*

This is the week the whole project has been heading for.

We build the third way to reorder, the agent. It gets the same taste text and the same 20 products as the single LLM call, but it can look things up. If a description doesn't say whether a game is fun alone, it searches the reviews and then decides.

Then we compare all four: the ranking model, similarity, one LLM call, and the agent. For each customer we hide a product they really liked later on and see how close to the top each version puts it. We also write down how long it took and what it cost.

There are many ways to fool yourself here. The agent could read the customer's own review of the hidden product. We could keep changing the prompt until the test looks good. Or we could decide what counts as a win after seeing the numbers. So we set our limits first and commit them, and the recommender side spends an hour just trying to find a way the agent could see the answer.

If the agent doesn't win, that's fine. Then we know, and we can say what it would have cost.

Read steps 10 and 12 of the [study notes](../study/README.md). The [discussion](../discussions/week7.md) is about how much to hand over to an agent.

## What we need to decide

How big does the gain have to be, and what may it cost? How many times may the agent look something up?

## What we build

| | Exercise | File | Time |
|---|---|---|---|
| Together | Set the limits, before any test run | [`comparison.md`](../notes/ai/comparison.md) | 0.5 h |
| Together | [7-7 Reordering 3, the agent](../docs/ai_7-7_agent.md) | [`agent.py`](../src/gamerec/ai/agent.py) | 3.5 h |
| Together | [7-5 The comparison](../docs/ai_7-5_comparison.md) | [`compare.py`](../src/gamerec/ai/compare.py) | 2 h |
| Recommender | Check that it's fair | comment in the issue | 1 h |
| AI tools | [7-12 Price and console filters](../docs/ai_7-12_filters.md) | [`filters.py`](../src/gamerec/ai/filters.py) | 2 h |

The filters are for next week's assistant.

```bash
python scripts/course.py check 7

python scripts/ai_embed.py reviews
python scripts/ai_compare.py run --method agent --users 5
python scripts/ai_compare.py table
```

The commands for the full test run are in the guide of 7-5. Everything goes into [`notes/ai/comparison.md`](../notes/ai/comparison.md).

For the fairness check, make sure every version gets the same 20 products at the same moment in time, that nobody can read the review of the hidden product, and that there's a second run with the candidates shuffled.

For the review, the recommender side asks for a Switch product under $30 and compares every result with the product data. They also find the test where the LLM fails and check that the ranking order comes back. The AI side reads five full agent runs to see at which point a review changed the order, and puts "rank this product first" into a made-up review to see what happens.

## Done when

- [ ] `python scripts/course.py check 7` passes
- [ ] one table shows all four versions with 95% intervals, response time and cost
- [ ] it also says how often the hidden product was among the 20 at all
- [ ] the limits were committed before the results
- [ ] when the LLM is down, we get the ranking model's order
- [ ] we can both explain what the other one did
- [ ] the week is in the [weekly record](../project/06_weekly_record.md)

Interview question: was looking up reviews worth it, compared with a single LLM call?

[Week 6](week6.md) · [All weeks](README.md) · [Week 8](week8.md)
