# 3-6: Switching the service to a new list

*Week 5, recommender side, about 1 hour. No code. You need the test lists of the winner from 2-1, or from 3-2 later on.*

This is where it pays off that the API only reads a file. A new model means a new file, and the API doesn't change.

But first, should we switch? Look at the comparison in [`notes/05_candidates.md`](../notes/05_candidates.md). If the new lists aren't better, we leave the old ones and write that into the [decision log](../project/02_decision_log.md). Either way it's a decision.

| | Good | Bad |
|---|---|---|
| New image with the new file, for everybody at once (we do this) | Simple, and one command takes you back | Everybody gets it at the same moment |
| A small share of traffic first (canary) | Problems reach few people | You need enough traffic to see anything, and we have almost none |
| Run both and compare the answers (shadow) | No risk | Tells you what changed, not whether it's better |

```bash
python scripts/train_two_tower.py --content text --period test    # with the settings you chose
python scripts/export_recommendations.py two_tower_text
```

Before you deploy, compare the top 10 of five users, old and new. Would you be happy if you were them? Then build the image as a new version, deploy it and run the smoke test, as in [1-5](1-5_cloud_run.md). Whoever didn't type last time types now. Open `/health` afterwards, it says which model is running, and write down the old revision in case you need to go back.

After week 6 you can do the same with `ranker`. In [3-7](3-7_postgres.md) you switch models in a database instead, without a new image.

## Interview questions

- How do you find out which model answered a request last Tuesday?
- What do you watch in the first hour after the switch?
