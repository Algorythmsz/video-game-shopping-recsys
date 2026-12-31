# Week 8: the assistant, the report, and the demo

*Feb 22 to 28, about 13.5 hours for the recommender side and 13 for the AI side*

Final week. We turn what we've built into something you can talk to and write up what we found.

The assistant reuses nearly everything. You type a request, it extracts the price limit and console, plain code filters the products, and last week's reordering does the rest. Before the answer goes out, a self-check looks for products, prices, or quotes that don't exist. The only UI we build is a simple chat window.

It has to run behind a login, because it quotes reviews and the dataset has no license.

The other half of the week is the report. For each AI feature, we give one of three verdicts: adopt it, adopt it with conditions, or leave it out. Each verdict needs a number behind it.

Read steps 1, 2, and 12 of the [study notes](../study/README.md) again—they read differently after seven weeks. The [discussion](../discussions/week8.md) asks whether the shop should use AI at all.

## What we need to decide

The verdict for each AI feature, and who presents which part of the demo.

## What we build

| | Exercise | File | Time |
|---|---|---|---|
| Together | [7-13 Shopping assistant](../docs/ai_7-13_assistant.md) | [`assistant.py`](../src/gamerec/ai/assistant.py) | 3 h |
| Together | [7-9 Report](../docs/ai_7-9_report.md) | [`report.py`](../src/gamerec/ai/report.py) | 3 h |
| Together | [6-1 README and demo](../docs/6-1_readme_and_demo.md) | no code | 2 h |
| Recommender | [S-1 Self-check](../docs/ai_s-1_self_check.md) | [`self_check.py`](../src/gamerec/ai/self_check.py) | 1.5 h |
| Recommender | Recheck last week's numbers from the saved orders | [`comparison.md`](../notes/ai/comparison.md) | 1 h |
| AI tools | [7-8 Thirty requests](../docs/ai_7-8_mistake_tests.md) | [`requests30.py`](../src/gamerec/ai/requests30.py) | 2 h |

Do S-1 first—the assistant depends on it.

```bash
python scripts/course.py check 8

python scripts/ai_assistant.py chat
python scripts/ai_assistant.py chat --llm-down
python scripts/ai_assistant.py requests
python scripts/ai_compare.py sheet
```

Results go into [`notes/ai/mistake_tests.md`](../notes/ai/mistake_tests.md) and [`notes/ai/report.md`](../notes/ai/report.md).

We each grade the 30 answers separately, then go through every one where we disagree. The AI side also tries to trick the assistant into recommending a product that doesn't exist or saving a taste without asking. Finally, we find someone who has never seen the repo, hand them the README, and watch where they get stuck without stepping in.

## Done when

- [ ] `python scripts/course.py check 8` passes
- [ ] the assistant never recommends a product that doesn't exist
- [ ] no taste is saved unless the customer confirms
- [ ] the assistant runs behind a login
- [ ] someone new got the project running in ten minutes using only the README
- [ ] every AI feature has a verdict with a number behind it
- [ ] we can both explain what the other developer did
- [ ] the week is in the [weekly record](../project/06_weekly_record.md)

Interview question: where did you not need AI?

[Week 7](week7.md) · [All weeks](README.md) · [What comes later](../README.md#later)
