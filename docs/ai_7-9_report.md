# 7-9: Do we switch it on?

*Week 8, together, about 3 hours. Code: `verdict` and `blind_sheet` in [`report.py`](../src/gamerec/ai/report.py), and the report in `notes/ai/report.md`. Tests: `python scripts/course.py check 7-9`. You need the table from 7-5.*

We have a table now, but somebody still has to say "we switch this on" or "we don't". We wrote the limits down before the test run, so we can't bend them now.

`verdict` goes through these questions in this order:

| Question | If no | If yes |
|---|---|---|
| Could the gain reach what we need? | hold: gain_too_small | next |
| Is it more than chance? | hold: not_proven | next |
| Is it affordable? | hold: too_expensive | next |
| Is it fast enough while someone waits? | with conditions: compute_in_advance | next |
| Is the average gain large enough? | with conditions: gain_uncertain | adopt |

Don't mix up "not proven" and "too small". With the first one you need more customers. With the second you can stop.

Every version gets compared with the step above it. So the agent's row really asks what looking up reviews added to a single call.

## Reading the reasons blind

NDCG can't tell whether a reason is convincing. This command writes the first five products and the reasons of each version for 20 customers, with letters where the names would be:

```bash
python scripts/ai_compare.py sheet
```

Grade first, then open the key. You'll recognise the version without reasons right away, so mostly look at reordering 2 against 3.

## What we decided

| Question | Options | Ours, and why |
|---|---|---|
| When to set the limits | After the result, or before | Before. Otherwise every result is a success |
| Format | Slides, or one page plus the table | One page. That's what a manager will actually read |
| A weak result | Leave it out, or report it | Report it. "We tested an agent and didn't switch it on, here's why" is a good answer in an interview |

## What to do

About an hour for the code and 40 minutes to grade the sheet, each on our own. Then fill in `notes/ai/report.md`. The recommender side checks every number against the table and the AI side checks every example. Describe reviews in your own words, because we can't publish them.

At the end the recommender side writes down a verdict without looking at the other one, and we compare.

Be careful with sentences like "offline NDCG rose, so sales will rise". We didn't measure that. Say what an A/B test would have to show. And look at the limits once more: would we pay for this with our own money?

## If you're stuck

1. It's all about the order of the checks. Return early.
2. Use one random generator for the whole sheet. A new one per customer with the same seed would give everyone the same letters.
3. `chr(ord("A") + i)` gives you the letters.

## Interview questions

- Explain your decision in one minute to somebody who has never heard of NDCG.
- What would have to change for a different verdict?
- Where was AI not needed?
