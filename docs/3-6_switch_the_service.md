# 3-6: Switching the service to a new list

*Week 5, recommender side, about 1 hour. No code. You need the test lists of the winner from 2-1, or from 3-2 later on.*

This is where having the API read a flat file pays off: a new model just means a new file, with no changes to the API code.

First, though, should we switch? Check the comparison in [`notes/05_candidates.md`](../notes/05_candidates.md). If the new lists aren't better, keep the old ones and record why in the [decision log](../project/02_decision_log.md). Either way, it's an explicit decision.

| | Good | Bad |
|---|---|---|
| New image with the new file, rolled out to everyone at once (we do this) | Simple, and one command rolls back | Everyone gets it at the same moment |
| A small share of traffic first (canary) | Bugs affect fewer users | Requires enough traffic to spot issues, and we have almost none |
| Run both and compare responses (shadow) | Zero user impact | Shows what changed, not whether it's actually better |

```bash
python scripts/train_two_tower.py --content text --period test    # with the settings you chose
python scripts/export_recommendations.py two_tower_text
```

Before deploying, compare the old and new top 10 lists for five users. Would you be happy with them if you were those customers? Then build the image with a new version tag, start it, and run the smoke test just like in [1-5](1-5_docker_compose.md)—whoever didn't drive last time types now. Check `/health` afterward to confirm which model is running, and note the previous version tag in case you need to roll back.

After week 6, you can repeat the process with `ranker`. In [3-7](3-7_postgres.md), you'll switch models in a database instead, without rebuilding the image.

## Interview questions

- How do you find out which model answered a request last Tuesday?
- What do you watch in the first hour after the switch?
