# Week 6. Ranking and tastes in words

**Feb 8 to Feb 14** · Recommender developer about 9.5 h · AI tools developer about 11.5 h

**By the end of this week:** Every test user has 20 good candidates and, where reviews allow it, a short text that says what they like and why.

This is where the project moves from what people bought to why they liked it.

## 1. Study and decide

**In plain words:** A small ranking model cuts 100 candidates to 20. An LLM reads a person’s older reviews once and writes down their taste, with the review behind every line.

- **Read:** Steps 6, 7, 10 and 12 of the [study guide](../study/README.md)
- **Discuss, 45 minutes:** [What may go into a taste text?](../discussions/week6.md)
- **Decide before you build:**
  - What may and may not go into a taste text
  - What happens with users who have too few reviews
  - A spending limit for LLM calls

## 2. Build

| Who | Exercise | You write | Time |
|---|---|---|---|
| **Recommender** | [3-2. A small ranking model](../docs/3-2_ranking.md) | [`ranker.py`](../src/gamerec/ranker.py) (3 blanks) | 4 h |
| **Recommender** | [7-10. Reordering 1: closeness to the taste](../docs/ai_7-10_reorder_embedding.md) | [`reorder_embedding.py`](../src/gamerec/ai/reorder_embedding.py) (2 blanks) | 1 h |
| **AI tools** | [7-3. Taste text: read and check the reviews](../docs/ai_7-3_taste_text.md) | [`taste.py`](../src/gamerec/ai/taste.py) (3 blanks) | 2 h |
| **AI tools** | [7-4. Taste text: one LLM call per customer](../docs/ai_7-3_taste_text.md) | [`taste.py`](../src/gamerec/ai/taste.py) (3 blanks) | 2.5 h |
| **AI tools** | [7-11. Reordering 2: one LLM call](../docs/ai_7-11_reorder_one_call.md) | [`reorder_llm.py`](../src/gamerec/ai/reorder_llm.py) (3 blanks) | 2.5 h |
| **Together** | Design the A/B test. Write it before any AI result can influence it. The test is planned, not run. | [`04_ab_test_design.md`](../project/04_ab_test_design.md) | 1 h |

Each blank is a line `raise NotImplementedError  # TODO …`. Replace it with your code, then run the tests:

```bash
python scripts/course.py check 6        # the whole week
python scripts/course.py check 3-2      # one exercise
```

**Then use it on the data:**

```bash
python scripts/rank_candidates.py --candidates two_tower_text
python scripts/rank_candidates.py --candidates two_tower_text --period test    # once
python scripts/export_recommendations.py ranker
python scripts/ai_compare.py run --method embedding --users 50
python scripts/ai_tastes.py --users 5
python scripts/ai_tastes.py --users 20 --show
python scripts/ai_compare.py run --method one_call --users 5
```

Put `GAMEREC_HOME=sample` in front of a Python command to try it on the invented shop first.

**Write down what you found:** [`06_ranking.md`](../notes/06_ranking.md), [`comparison.md`](../notes/ai/comparison.md), [`taste_check.md`](../notes/ai/taste_check.md). Each table says which command gives the number.

## 3. Check each other

Read and approve the other’s pull request. [How to do it](../docs/working_together.md) takes five minutes to read.

**The recommender developer checks:**

- [ ] Read ten taste texts next to the reviews behind them. Mark every claim the review does not support.
- [ ] Is any review newer than `history_end_ms`?

**The AI tools developer checks:**

- [ ] Which three features does the ranking model use most? Does that make sense for a game shop?
- [ ] Run reordering 1 for five users. Would you agree with the new order?

## 4. Done when

- [ ] `python scripts/course.py check 6` passes.
- [ ] A table shows whether the ranking model beats the order of the candidates.
- [ ] Every line of a taste text has a review behind it.
- [ ] A product the LLM invents never reaches the list.
- [ ] The A/B test design is written.
- [ ] Each of you explained **the other’s** part in five minutes.
- [ ] The week is recorded in [`06_weekly_record.md`](../project/06_weekly_record.md).

**Interview question:** Why does the LLM get only 20 candidates and not all products?

---

[← Week 5](week5.md) · [All weeks](README.md) · [Week 7 →](week7.md)
