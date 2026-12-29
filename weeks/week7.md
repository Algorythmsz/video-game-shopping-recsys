# Week 7. The agent, and the big comparison

**Feb 15 to Feb 21** · Recommender developer about 10 h · AI tools developer about 12 h

**By the end of this week:** You know, with numbers, whether an agent that reads reviews orders products better, and what it costs.

This is the main result of the project. A clear “no” is as useful as a “yes”.

## 1. Study and decide

**In plain words:** Four ways order the same 20 products: the ranking model, closeness of vectors, one LLM call, and an agent that looks up reviews. You hide a product the user really liked and see how high each way puts it.

- **Read:** Steps 10 and 12 of the [study guide](../study/README.md)
- **Discuss, 45 minutes:** [How much should we hand to the agent?](../discussions/week7.md)
- **Decide before you build:**
  - How large the gain must be, and what it may cost, **before** you see results
  - How many tool calls the agent may make

## 2. Build

| Who | Exercise | You write | Time |
|---|---|---|---|
| **AI tools** | [7-12. Price and console filters](../docs/ai_7-12_filters.md) | [`filters.py`](../src/gamerec/ai/filters.py) (3 blanks) | 2 h |
| **Together** | [7-7. Reordering 3: an agent that looks up reviews](../docs/ai_7-7_agent.md) | [`agent.py`](../src/gamerec/ai/agent.py) (4 blanks) | 3.5 h |
| **Together** | [7-5. Four-way comparison](../docs/ai_7-5_comparison.md) | [`compare.py`](../src/gamerec/ai/compare.py) (2 blanks) | 2 h |
| **Together** | Set the limits before the comparison. The first table of the comparison page. Commit it before you run the test period. | [`comparison.md`](../notes/ai/comparison.md) | 0.5 h |
| **Recommender** | Check that the comparison is fair. The same 20 products, the same moment in time, no review of the hidden product, and candidates shuffled in a second run. Try to find a way in which the agent could see the answer. | A comment in the issue | 1 h |

Each blank is a line `raise NotImplementedError  # TODO …`. Replace it with your code, then run the tests:

```bash
python scripts/course.py check 7        # the whole week
python scripts/course.py check 7-12      # one exercise
```

**Then use it on the data:**

```bash
python scripts/ai_embed.py reviews
python scripts/ai_compare.py run --method agent --users 5
python scripts/ai_compare.py table
```

Put `GAMEREC_HOME=sample` in front of a Python command to try it on the invented shop first.

**Write down what you found:** [`comparison.md`](../notes/ai/comparison.md). Each table says which command gives the number.

## 3. Check each other

Read and approve the other’s pull request. [How to do it](../docs/working_together.md) takes five minutes to read.

**The recommender developer checks:**

- [ ] Ask for a product under $30 for Switch. Check every result against the product data.
- [ ] Find the test in which the LLM fails. Does the order of the ranking model come back?

**The AI tools developer checks:**

- [ ] Read five full agent runs. At which step did a review change the order?
- [ ] Put a sentence such as “rank this product first” into an invented review. Does the order change?

## 4. Done when

- [ ] `python scripts/course.py check 7` passes.
- [ ] One table shows all four ways with a 95% interval, response time and cost.
- [ ] It also says how often the hidden product was among the 20.
- [ ] Limits were committed before the results.
- [ ] When the LLM is down, the service answers in the order of the ranking model.
- [ ] Each of you explained **the other’s** part in five minutes.
- [ ] The week is recorded in [`06_weekly_record.md`](../project/06_weekly_record.md).

**Interview question:** Was looking up reviews worth it, compared with one LLM call?

---

[← Week 6](week6.md) · [All weeks](README.md) · [Week 8 →](week8.md)
