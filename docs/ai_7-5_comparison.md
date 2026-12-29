# Exercise 7-5. The four-way comparison

**Week 7, 2 hours. Together.** The recommender owner checks that it is fair, the AI tools owner runs it  
**You write:** `same_top5`, `comparison_table` in `src/gamerec/ai/compare.py`  
**Needs first:** 0-3 (your NDCG), 7-2, 7-6  
**Check:** `pytest tests/ai/test_7_5_compare.py`

This is the heart of the project. Read this page to the end before you run anything.

## Who can show a difference at all?

`pick_users` from week 6 decided whom you compare. You hide the latest product each customer liked and see where each version places it. Two groups can never show a difference:

- The hidden product is not among the 20. Every order scores 0.
- The customer has fewer than 3 usable reviews. Every version returns the ranking order.

Say 1,000 test customers, the product is among the 20 for 200 of them, and 120 of those have enough reviews. Only 120 are worth paying for. `share_reached` is 0.12. If the agent gains 0.05 on them, the gain for all customers is 0.05 * 0.12 = 0.006. **Report both numbers.** The first says how good the idea is, the second what the shop would feel.

## Compare the same people

Customers differ much more from each other than versions do. So compute the difference **per customer** and average those (`paired_bootstrap`). The interval says how far the average could move with other customers. With 300 customers we expect roughly plus or minus 0.04. This is an estimate, not a measurement. If the interval contains 0, you have not shown a difference, and you have not shown that there is none either.

## Two known biases

| Bias | How you see it |
|---|---|
| The LLM favours what is listed first | Run again with `--shuffle 1`. `same_top5` is the share of the top 5 that stays |
| The LLM favours famous products | `popularity_lift` above the ranking's value, and `ndcg_popular` against `ndcg_rare` |

## Options

| Question | Options | Chosen and why |
|---|---|---|
| Hidden product | **Latest liked one in the test period**, a random one, all | Closest to "what will they like next". One per person keeps people equal |
| Score | Recall@10, **NDCG@10**, average rank | The same 20 products are reordered, so the position matters |
| Number of customers | 50, **300**, all | 50 to find bugs, 300 for the result. If the interval is too wide, add more, but decide the number before you look |
| Compared with | Only the ranking, **also the step above** | The agent must beat the single call, not only the ranking |

## Steps

1. `same_top5` (20 min), `comparison_table` (50 min).
2. **Before the test run, write down in `notes/ai/comparison.md`:** which gain would be worth it, the highest acceptable waiting time and cost. Exercise 7-9 uses these limits.
3. Finish all choices on `--period valid`. Then once, for the test:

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

A stopped run continues where it ended. To repeat a run on purpose, delete its file in `results/reordering/`.

**Optional, about 1 hour:** give the LLM the recent reviews directly instead of the taste text. If the result is the same, the summary step is not needed.

## Checklist for the recommender owner

- [ ] Ranking model and taste text stop at the same `history_end_ms`.
- [ ] Every method has the same number of customers (`n`).
- [ ] No prompt was changed after the test run.
- [ ] For three customers you looked up by hand that the agent saw no review from after the hidden one.

## When it fails

- `fallback_rate` is high. Then you mostly compared the ranking with itself.
- The hidden product is not the only good answer. The customer may have loved another one of the 20. All versions suffer equally, so the comparison holds, but the absolute values are too low.
- Past reviews say nothing about how customers would react to seeing the new order. That needs an A/B test.

## Hints (one at a time)

1. For `same_top5`, build a dictionary of the shuffled run first and leave the fallbacks out while you do it.
2. The rows of two methods can come in a different order. Build `{user_id: score}` first, then one array in the same user order.
3. Update `previous` at the end of the loop.

## Interview questions

- Was looking up reviews worth it compared with a single call?
- Why do you report the result for a part of the users and for all users?
- Your interval is -0.01 to 0.05. What do you tell the product manager?
