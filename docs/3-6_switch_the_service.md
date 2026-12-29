# Exercise 3-6. Switch the service to the better lists (about 2 hours)

**You do:** publish new lists without changing the API.  
**Needed first:** the test lists of the winner, from exercise 2-1 or 3-2.

## Decide first

Look at the comparison in [`notes/05_candidates.md`](../notes/05_candidates.md). **If the new lists are not better, the old ones stay.** Not switching is a result too. Write the decision in the [decision log](../project/02_decision_log.md).

| Way to switch | Good | Bad |
|---|---|---|
| **New image with a new file, all at once** | Simple, and one command goes back | Everybody gets it at the same moment |
| A small share of the traffic first (canary) | Problems reach few people | Needs enough traffic to see anything. We have almost none |
| Both lists next to each other, compare the answers (shadow) | No risk | Tells you what changed, not whether it is better |

## Steps

```bash
python scripts/train_two_tower.py --content text --period test    # with the settings you chose
python scripts/export_recommendations.py two_tower_text
```

1. Compare the top 10 of five users before and after. Would you be happy with the change? (30 min)
2. Build the image as a new version, deploy it and run the smoke test, as in [exercise 1-5](1-5_cloud_run.md). The one who did not type last time types now. (1 h)
3. Open `/health`. It names the model that is running. Note the old revision, so you can go back. (15 min)

After week 6 you can do the same with `ranker`.

## Interview questions

- How do you know which model answered a request last Tuesday?
- What would you watch in the first hour after the switch?
