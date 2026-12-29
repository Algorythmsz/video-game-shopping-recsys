# Exercise 7-9. The report: adopt, adopt with conditions, or hold

**Week 8, 3 hours. Together**  
**You write:** `verdict`, `blind_sheet` in `src/gamerec/ai/report.py`, and the report in `notes/ai/report.md`  
**Needs first:** the table of 7-5  
**Check:** `pytest tests/ai/test_7_9_report.py`

## The idea

A table is not a decision. Somebody has to say "we switch this on" and stand by it. The rule is written down **before** the result is known, so that nobody can bend it afterwards.

| Question | If no | If yes |
|---|---|---|
| Could the gain reach what we need? | hold: gain_too_small | next |
| Is it more than chance? | hold: not_proven | next |
| Is it affordable? | hold: too_expensive | next |
| Is it fast enough while someone waits? | with conditions: compute_in_advance | next |
| Is the average gain large enough? | with conditions: gain_uncertain | adopt |

"Not proven" and "too small" are different. The first says you need more customers, the second says you can stop.

Compare each version with the step above it. By the same rule, read the row of the agent as "what did looking up reviews add to one call?"

## Read the reasons without knowing who wrote them

NDCG does not see whether a reason is convincing. `python scripts/ai_compare.py sheet` writes the first five products and reasons of each version for 20 customers, with letters instead of names. Grade first, then open the key. The version without reasons is easy to recognise, so compare mainly reordering 2 with 3.

## Options

| Question | Options | Chosen and why |
|---|---|---|
| The limits | After the result, **before it** | Otherwise every result is a success |
| Format | Slides, **one page plus the table** | A manager reads one page |
| A weak result | Leave it out, **report it** | "We tested an agent and did not switch it on, here is why" is a strong interview answer |

## Steps

1. `verdict` (25 min), `blind_sheet` (30 min).
2. Grade the sheet separately. (40 min)
3. Fill in `notes/ai/report.md`. The recommender owner checks every number against the table, the AI tools owner every quoted example. (75 min)
4. The recommender owner writes a verdict without seeing the other's. Compare. (10 min)

Do not publish review texts in the report. Describe them in your own words.

## When it fails

- Limits written so low that everything passes. Ask: would we pay for this with our own money?
- "Offline NDCG rose, so sales will rise." You have not measured that. Say what an A/B test would have to show.

## Hints (one at a time)

1. The order of the checks is the whole exercise. Return early.
2. Use one random generator for the whole sheet. A new one per customer with the same seed would give everyone the same letters.
3. `chr(ord("A") + i)` gives the letters.

## Interview questions

- Explain your decision in one minute to someone who has never heard of NDCG.
- What would have to change for a different verdict?
- Where was AI not needed?
