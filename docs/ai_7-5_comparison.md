# 7-5: The four-way comparison

*Week 7, together, about 2 hours. Code: `same_top5` and `comparison_table` in [`compare.py`](../src/gamerec/ai/compare.py). Tests: `python scripts/course.py check 7-5`. You need the NDCG from 0-3, plus 7-2 and 7-6.*

This is what the whole project has been leading up to, so please read the page to the end before you run anything. The AI side runs the comparison and the recommender side checks that it's fair.

## How it works

For every customer we hide the latest product they liked and look at where each version puts it. `pick_users` from week 6 already dropped the customers who can't show a difference, meaning the hidden product isn't among the 20 or they have fewer than 3 usable reviews.

That changes how we have to report the result. Say we have 1,000 test customers, the product is among the 20 for 200 of them, and 120 of those have enough reviews. Then `share_reached` is 0.12. If the agent gains 0.05 on those 120, the gain over everybody is 0.05 * 0.12 = 0.006. We report both. The first number says how good the idea is, and the second is what the shop would notice.

Customers differ from each other much more than the versions do. So we take the difference per customer and average that (`paired_bootstrap`), and the interval tells us how far that average could move with other customers. With 300 customers we'd guess about plus or minus 0.04. If the interval contains 0 we haven't shown a difference, but we haven't shown that there's none, either.

LLMs also have two habits we need to check. They like whatever is listed first, so we run everything again with `--shuffle 1`, and `same_top5` tells us how much of the top 5 stays the same. And they like famous products. You'll see that in `popularity_lift` when it's higher than the ranking's, and by comparing `ndcg_popular` with `ndcg_rare`.

## What we decided

| Question | Options | Ours, and why |
|---|---|---|
| Hidden product | The latest liked one in the period, a random one, all | The latest. It's closest to "what will they like next", and one per person means everybody counts the same |
| Score | Recall@10, NDCG@10, average rank | NDCG@10. All versions reorder the same 20, so the position is what matters |
| How many customers | 50, 300, all | 50 to find bugs, 300 for the result. You can add more if the interval is too wide, but settle on a number before you look |
| Compared with | Only the ranking, or also the step above | Both. The agent has to beat the single call too |

## What to do

The code takes a bit over an hour.

Before the test run, write into `notes/ai/comparison.md` how big a gain has to be to be worth it, and the longest wait and highest cost we'd accept. The report in 7-9 uses those limits.

Finish all your choices on `--period valid`. Then run the test, once:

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

If a run stops, start it again and it continues where it ended. If you really want to repeat one, delete its file in `results/reordering/`.

If you have an hour left, give the LLM the recent reviews directly and leave out the taste text. If the result is the same, we never needed the summary.

## Before you believe the table

The recommender side goes through these:

- [ ] Ranking model and taste text stop at the same `history_end_ms`
- [ ] Every method has the same number of customers (`n`)
- [ ] No prompt was changed after the test run
- [ ] For three customers you looked up by hand that the agent saw no review from after the hidden one

Look at `fallback_rate` as well. If it's high, you mostly compared the ranking with itself.

And there are things this can't tell us. The customer may have loved another one of the 20, so the absolute numbers are too low for all versions. Old reviews also can't show how people would react to actually seeing the new order. For that you'd need an A/B test.

## If you're stuck

1. For `same_top5`, build a dictionary of the shuffled run first and leave the fallbacks out while you do it.
2. The rows of two methods can come in a different order. Build `{user_id: score}` first, then one array in the same user order.
3. Update `previous` at the end of the loop.

## Interview questions

- Was looking up reviews worth it compared with a single call?
- Why do you report the result for some of the users and for all of them?
- Your interval is -0.01 to 0.05. What do you tell the product manager?
