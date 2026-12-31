# 7-9: Do we switch it on?

*Week 8, together, about 3 hours. Code: `verdict` and `blind_sheet` in [`report.py`](../src/gamerec/ai/report.py), and the report in `notes/ai/report.md`. Tests: `python scripts/course.py check 7-9`. You need the table from 7-5.*

We have our results table now, but someone still has to make the call: ship it or don't. Because we wrote down our thresholds before the test run, we can't move the goalposts now.

`verdict` evaluates these questions in order:

| Question | If no | If yes |
|---|---|---|
| Could the gain reach what we need? | hold: gain_too_small | next |
| Is it more than chance? | hold: not_proven | next |
| Is it affordable? | hold: too_expensive | next |
| Is it fast enough while someone waits? | with conditions: compute_in_advance | next |
| Is the average gain large enough? | with conditions: gain_uncertain | adopt |

Don't confuse "not proven" with "too small." The first means you need a larger sample; the second means you can stop.

Each method is compared against the step directly above it, so the agent's row really asks how much looking up reviews added over a single LLM call.

## Reading the reasons blind

NDCG can't tell whether an explanation is actually convincing. This command outputs the top five products and reasons from each method for 20 customers, replacing method names with letters:

```bash
python scripts/ai_compare.py sheet
```

Grade first, then open the answer key. You'll recognize the version without explanations right away, so focus mainly on comparing Reordering 2 against Reordering 3.

## What we decided

| Question | Options | Ours, and why |
|---|---|---|
| When to set thresholds | After seeing results, or before | Before. Otherwise every result looks like a win |
| Format | Slide deck, or one page plus the table | One page plus the table—that's what a manager will actually read |
| Weak result | Omit it, or report it | Report it. "We tested an agent and decided not to ship it—here's why" is a strong interview answer |

## What to do

Expect about an hour for the code and 40 minutes to grade the blind sheet independently. Then fill in `notes/ai/report.md`. The recommender side verifies every number against the table, and the AI side checks every example. Paraphrase reviews in your own words since we can't publish raw review text.

At the end, the recommender side writes down a verdict before looking at the AI side's, and then we compare.

Watch out for claims like "offline NDCG rose, so sales will rise." We didn't measure sales. State clearly what an A/B test would need to prove. And look at the thresholds one more time: would we pay for this out of our own pockets?

## If you're stuck

1. It's all about the order of the checks. Return early.
2. Use one random generator for the whole sheet. A new one per customer with the same seed would give everyone the same letters.
3. `chr(ord("A") + i)` gives you the letters.

## Interview questions

- Explain your decision in one minute to somebody who has never heard of NDCG.
- What would have to change for a different verdict?
- Where was AI not needed?
