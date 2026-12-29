# Week 8. Assistant, verdict and demo

**Feb 22 to Feb 28** · Recommender developer about 13.5 h · AI tools developer about 13 h

**By the end of this week:** A customer can ask in words, and a stranger can understand and start your project in ten minutes.

Work that nobody can try or understand does not count in an interview.

## 1. Study and decide

**In plain words:** The assistant reads the request, lets code filter by price and console, and reuses the reordering of week 7. Before it answers, it checks its own claims.

- **Read:** Steps 1, 2 and 12 of the [study guide](../study/README.md)
- **Discuss, 45 minutes:** [Should the shop adopt AI?](../discussions/week8.md)
- **Decide before you build:**
  - Adopt, adopt with conditions, or hold, for each AI feature
  - Who presents which part of the demo

## 2. Build

| Who | Exercise | You write | Time |
|---|---|---|---|
| **Recommender** | [S-1. Self-check before the answer is shown](../docs/ai_s-1_self_check.md) | [`self_check.py`](../src/gamerec/ai/self_check.py) (2 blanks) | 1.5 h |
| **AI tools** | [7-8. Mistake tests with 30 requests](../docs/ai_7-8_mistake_tests.md) | [`requests30.py`](../src/gamerec/ai/requests30.py) (2 blanks) | 2 h |
| **Together** | [6-1. README and a three-minute demo](../docs/6-1_readme_and_demo.md) | No code. Follow the guide | 2 h |
| **Together** | [7-13. Shopping assistant](../docs/ai_7-13_assistant.md) | [`assistant.py`](../src/gamerec/ai/assistant.py) (3 blanks) | 3 h |
| **Together** | [7-9. Report: adopt or hold](../docs/ai_7-9_report.md) | [`report.py`](../src/gamerec/ai/report.py) (2 blanks) | 3 h |
| **Recommender** | Recheck the results of week 7. Run the comparison table again from the saved orders. Do the numbers in the report match? | [`comparison.md`](../notes/ai/comparison.md) | 1 h |

Each blank is a line `raise NotImplementedError  # TODO …`. Replace it with your code, then run the tests:

```bash
python scripts/course.py check 8        # the whole week
python scripts/course.py check S-1      # one exercise
```

**Then use it on the data:**

```bash
python scripts/ai_assistant.py requests
python scripts/ai_assistant.py chat
python scripts/ai_assistant.py chat --llm-down
python scripts/ai_compare.py sheet
```

Put `GAMEREC_HOME=sample` in front of a Python command to try it on the invented shop first.

**Write down what you found:** [`mistake_tests.md`](../notes/ai/mistake_tests.md), [`report.md`](../notes/ai/report.md). Each table says which command gives the number.

## 3. Check each other

Read and approve the other’s pull request. [How to do it](../docs/working_together.md) takes five minutes to read.

**The recommender developer checks:**

- [ ] Grade the 30 answers on your own, then compare with the other’s grades. Discuss every difference.

**The AI tools developer checks:**

- [ ] Try to make the assistant recommend a product that does not exist, or save a taste without asking.
- [ ] Let someone else follow the README without your help. Note where they get stuck.

## 4. Done when

- [ ] `python scripts/course.py check 8` passes.
- [ ] No product is recommended that does not exist.
- [ ] No taste is saved without the customer’s yes.
- [ ] The assistant runs behind a login, because it shows reviews.
- [ ] Someone else ran the project in ten minutes with only the README.
- [ ] Every AI feature has a verdict with a number behind it.
- [ ] Each of you explained **the other’s** part in five minutes.
- [ ] The week is recorded in [`06_weekly_record.md`](../project/06_weekly_record.md).

**Interview question:** Where was AI not needed?

---

[← Week 7](week7.md) · [All weeks](README.md) · [Where to go next](../README.md#where-to-go-next)
