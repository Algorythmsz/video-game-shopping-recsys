# Week 2: how do we know a recommendation is good?

*Jan 11 to 17, about 11.5 hours for the recommender side and 8.5 for the AI side*

Before we train anything, we need a way to score it—and we need to trust that score. That takes up most of this week. Everything we claim later, including whether the agent is any good, is measured with the code we write now, so we don't skip this even if we fall behind.

The idea is simple. We train on the past and test on the future. If someone liked a game in August 2022, a model that only knows what happened through July should place it near the top of their list. The easy way to get this wrong is to let a bit of the future slip into training. The scores look great and mean nothing.

Then we need something to beat. We recommend the same popular products to everybody, which takes no machine learning at all and is surprisingly hard to beat.

Read steps 2, 3, and 4 of the [study notes](../study/README.md) first, then do the [discussion](../discussions/week2.md) on what "liked" should mean.

## What we need to decide

Do 4 and 5 stars count as liked? And what do we do with a 5-star review that only says the package arrived early?

## What we build

On the recommender side, [exercise 0-2](../docs/0-2_split.md) splits the data by date (3 h, [`split.py`](../src/gamerec/split.py)) and [exercise 0-4](../docs/0-4_popularity.md) builds the popular list and its score (2 h, [`popularity.py`](../src/gamerec/popularity.py)). If there's time left, start on ALS (1-1), because week 3 is busy.

On the AI side, [exercise 0-3](../docs/0-3_metrics.md) implements the metrics, Recall@K and NDCG@K (3 h, [`metrics.py`](../src/gamerec/metrics.py)). [Exercise 0-1b](../docs/0-1b_data_analysis.md) is a one-page look at the data (2.5 h, no code to turn in).

```bash
python scripts/course.py check 2       # tests for this week
python scripts/run_baseline.py         # run it twice, the numbers have to match
```

`run_baseline.py` needs all four exercises. Prefixing it with `GAMEREC_HOME=sample` runs it on the sample shop. The results go into [`notes/02_baseline.md`](../notes/02_baseline.md) and [`notes/01_data.md`](../notes/01_data.md).

For the review, the recommender side calculates Recall@10 and NDCG@10 for one sample user on paper and compares the results with the code. They also read the data page and point out which finding worries them most. The AI side sneaks one rating from the test period into the training table—which must make the leak check fail—and finds the line in the split code that keeps future data out.

## Done when

- [ ] `python scripts/course.py check 2` passes
- [ ] two runs give the same numbers
- [ ] a test fails if anything from the test period is in the training data
- [ ] users with few ratings have their own row in `notes/02_baseline.md`
- [ ] the data page names three things that could mislead us later
- [ ] we can both explain what the other developer did
- [ ] the week is in the [weekly record](../project/06_weekly_record.md)

Interview question: why isn't it enough to hide each user's last product?

[Week 1](week1.md) · [All weeks](README.md) · [Week 3](week3.md)
