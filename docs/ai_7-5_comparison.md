# 7-5: The four-way comparison

*Week 7, together, about 2 hours. Code: `same_top5` and `comparison_table` in [`compare.py`](../src/gamerec/ai/compare.py). Tests: `python scripts/course.py check 7-5`. You need the NDCG from 0-3, plus 7-2 and 7-6.*

This is what the whole project has been leading up to, so read this entire page before running anything. The AI side runs the comparison, and the recommender side audits it for fairness.

## How it works

For each customer, we hide the latest product they liked and check where each method ranks it. `pick_users` from week 6 already filtered out customers who can't show a difference—either because the hidden product isn't in the 20 candidates or because they have fewer than 3 usable reviews.

That affects how we report the results. Suppose we have 1,000 test customers: the hidden product is in the top 20 for 200 of them, and 120 of those have enough reviews. Then `share_reached` is 0.12. If the agent gains 0.05 on those 120 customers, the gain across the whole user base is 0.05 * 0.12 = 0.006. We report both numbers—the first shows how well the idea works when it applies, and the second shows what the store would actually feel.

Customers vary much more from each other than the methods do. So we compute the per-customer difference and average it (`paired_bootstrap`); the confidence interval shows how much that average could shift on a different sample of customers. With 300 customers, expect roughly plus or minus 0.04. If the interval includes 0, we haven't proven a difference—though we haven't proven there is none, either.

LLMs also have two biases we need to measure. First, they favor items listed near the top, so we rerun with `--shuffle 1` and check `same_top5` to see how much of the top 5 holds steady. Second, they favor popular products—you'll spot that if `popularity_lift` exceeds the base ranking's, and by comparing `ndcg_popular` against `ndcg_rare`.

## What we decided

| Question | Options | Ours, and why |
|---|---|---|
| Hidden product | Latest liked item in the period, a random one, or all | The latest. It's closest to "what will they like next?" and one per person gives everyone equal weight |
| Metric | Recall@10, NDCG@10, or average rank | NDCG@10. Every method reorders the same 20 items, so rank position is what matters |
| Sample size | 50, 300, or all customers | 50 for debugging, 300 for the final run. You can add more if the interval is too wide, but pick the number before looking at the results |
| Baseline | Only the base ranking, or also the previous step | Both. The agent has to beat the single-call baseline too |

## What to do

The code takes a bit over an hour.

Before running on the test set, record your decision thresholds in `notes/ai/comparison.md`: the minimum gain needed to make it worthwhile, plus the maximum latency and cost we'll accept. The report in 7-9 uses those limits.

Finalize all your choices on `--period valid`. Then run the test evaluation once:

```bash
python scripts/ai_embed.py reviews --period test
python scripts/ai_tastes.py --period test --users 300
for method in ranking embedding one_call agent; do
  python scripts/ai_compare.py run --period test --users 300 --method $method
done
python scripts/ai_compare.py run --period test --users 300 --method one_call --shuffle 1
python scripts/ai_compare.py run --period test --users 300 --method agent --shuffle 1
python scripts/ai_compare.py table --period test
```

If a run gets interrupted, restart it and it will resume where it left off. If you intentionally want to redo a run, delete its file in `results/reordering/`.

If you have an extra hour, try passing the recent reviews directly to the LLM without the taste text. If the score is the same, we never needed the summary step.

## Before you believe the table

The recommender side goes through these:

- [ ] Ranking model and taste text stop at the same `history_end_ms`
- [ ] Every method has the same number of customers (`n`)
- [ ] No prompt was changed after the test run
- [ ] Manually verified for three customers that the agent saw no reviews written after the hidden product

Check `fallback_rate` too. If it's high, you mostly compared the base ranking against itself.

Keep in mind what offline testing can't tell us. A customer might also have loved another item among the 20, so absolute scores are understated for every method. Historical reviews also can't show how users would react to seeing the new ordering live—for that, you need an A/B test.

## If you're stuck

1. For `same_top5`, build a dictionary from the shuffled run first, skipping fallbacks as you go.
2. Rows from two methods can arrive in different orders. Build `{user_id: score}` maps first, then align both into arrays using the same user order.
3. Update `previous` at the end of the loop.

## Interview questions

- Was looking up reviews worth it compared with a single call?
- Why report metrics both for the reached subset and for all users?
- Your confidence interval is -0.01 to 0.05. What do you tell the product manager?
