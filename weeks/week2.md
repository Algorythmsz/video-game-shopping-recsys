# Week 2. Data, a fair test and the first score

**Jan 11 to Jan 17** · Recommender developer about 11.5 h · AI tools developer about 8.5 h

**By the end of this week:** You have a fair way to score any recommender, and the score of a very simple one.

If the test is wrong, every later number is wrong too. That is why this part is never dropped.

## 1. Study and decide

**In plain words:** Train on the past and test on the future. Then recommend the same popular products to everybody. That simple list is hard to beat, and every later model has to.

- **Read:** Steps 2, 3 and 4 of the [study guide](../study/README.md)
- **Discuss, 45 minutes:** [What counts as “liked”?](../discussions/week2.md)
- **Decide before you build:**
  - Whether 4 and 5 stars count as liked
  - How you treat 5-star reviews that are about the delivery

## 2. Build

The recommender developer starts exercise 1-1 this week if time is left, because week 3 is full.

| Who | Exercise | You write | Time |
|---|---|---|---|
| **Recommender** | [0-2. Split by date without leaks](../docs/0-2_split.md) | [`split.py`](../src/gamerec/split.py) (2 blanks) | 3 h |
| **Recommender** | [0-4. Popular products and the first score](../docs/0-4_popularity.md) | [`popularity.py`](../src/gamerec/popularity.py) (3 blanks) | 2 h |
| **AI tools** | [0-1b. Data analysis on one page](../docs/0-1b_data_analysis.md) | [`01_data.md`](../notes/01_data.md) | 2.5 h |
| **AI tools** | [0-3. Recall@K and NDCG@K](../docs/0-3_metrics.md) | [`metrics.py`](../src/gamerec/metrics.py) (3 blanks) | 3 h |

Each blank is a line `raise NotImplementedError  # TODO …`. Replace it with your code, then run the tests:

```bash
python scripts/course.py check 2        # the whole week
python scripts/course.py check 0-2      # one exercise
```

**Then use it on the data:**

```bash
python scripts/run_baseline.py        # run it twice. The results must be the same
```

Put `GAMEREC_HOME=sample` in front of a Python command to try it on the invented shop first.

**Write down what you found:** [`02_baseline.md`](../notes/02_baseline.md), [`01_data.md`](../notes/01_data.md). Each table says which command gives the number.

## 3. Check each other

Read and approve the other’s pull request. [How to do it](../docs/working_together.md) takes five minutes to read.

**The recommender developer checks:**

- [ ] Work out Recall@10 and NDCG@10 for one invented user on paper, and compare them with the code.
- [ ] Read the data analysis and name the finding that worries you most.

**The AI tools developer checks:**

- [ ] Put one rating from the test period into the training table. The leak check must fail.
- [ ] Read the split code. Which line keeps the future out?

## 4. Done when

- [ ] `python scripts/course.py check 2` passes.
- [ ] Two runs give the same numbers.
- [ ] A test fails when training data contains anything from the test period.
- [ ] Users with few ratings have their own row in `notes/02_baseline.md`.
- [ ] The data analysis names three things that could mislead you later.
- [ ] Each of you explained **the other’s** part in five minutes.
- [ ] The week is recorded in [`06_weekly_record.md`](../project/06_weekly_record.md).

**Interview question:** Why is hiding each user’s last product not enough to prevent leaks?

---

[← Week 1](week1.md) · [All weeks](README.md) · [Week 3 →](week3.md)
