# Part 2: Data

*The questions are about our sample [game shop](README.md#the-game-shop). Try each one before you open our answer.*

## Step 3: Which signals do we have?

Most people think of clicks first, but the log you really need is what was shown (impressions). Without it, you can't tell "didn't like it" from "never saw it."

A complete record logs who saw which item, when, in what position, which model version chose it, and what they did next—along with item details and context like device and time. That next action can take many forms:

| Signal | Good at | Weak at | Typical use |
| --- | --- | --- | --- |
| Ratings, likes, "not interested" (explicit) | Clear meaning | Rare, and only some people give them | Checking satisfaction |
| Clicks | Plentiful, instant | Rewards clickbait titles | First stage of ranking |
| Watch time, completion | Shows real interest | Depends on length and autoplay | Video, music |
| Purchase, return, application | Close to the business result | Rare and late | E-commerce, finance |
| Item text, images, category | Works for brand-new items | Says nothing about taste by itself | New items |
| Randomly shown items | Fair view of what people like | Costs some experience today | Unbiased evaluation |

YouTube, for example, trains on [watches rather than ratings](https://gwern.net/doc/ai/nn/retrieval/2016-covington.pdf) because there are far more of them.

The log is also never neutral. People can only react to what the old system chose to show them. The first item gets clicks because it's first. Popular items collect more data and look even better. And users who left aren't in the log anymore, even though they're the ones you'd most like to understand.

Every signal also has a cost. Someone has to build the logging, store the data, protect it, and explain it to users. Collect a signal only when a decision needs it, explain why in plain language, and let people opt out or delete it. Trust is hard to win back once it's gone.

To test your logging, use the app yourself for five minutes and then find every action in the log. Look for missing values, duplicates, clock errors, and bots, and compare daily totals against a number finance already trusts.

**Decide:** The shop only keeps orders and star ratings. List the next three things to log, in order, and what you would deliberately leave out.

<details>
<summary>What we'd expect in an answer</summary>

First, log which products were shown, with position and model version, because you can't evaluate anything else without them. Second, log product page views and add-to-cart events, which show interest far more often than orders do. Third, log returns along with their reasons, since they feed a guardrail. Leave out household details, precise location, and anything sensitive—no decision needs them, and collecting them erodes trust. You could also show random products in a small share of slots and note what that costs. Our own dataset has the same gap: it includes ratings and reviews, but nothing about what people were shown or clicked.

</details>

## Step 4: From raw log to training examples

Here we decide what "liked" means to the model. If the label is wrong, the model will learn the wrong thing reliably.

| Choice | Options | What you trade |
| --- | --- | --- |
| Positive label | Any click / watched past a threshold / weighted mix | More examples, or cleaner meaning |
| Negative label | Shown and ignored / random items / both | Shown items are harder and biased; random items are easier but may include things the person would like |
| Heavy users | Keep all events / limit per user | More data, or a model that serves everyone |
| Time window | Last weeks / last year | Current taste, or more data |
| Split | By date / last item per user / random | By date mirrors real life; the others are convenient but can leak future information |

Leakage happens when the model sees information during training that it wouldn't have at request time. In tests on four public datasets, ignoring the global timeline [made the ranking of models unpredictable](https://arxiv.org/abs/2010.11060v4). An easy-to-miss form is a feature like "total likes" counted up to today rather than up to the moment of the view.

The label is really a business decision expressed as a number. "Bought it" and "gave it 4 or 5 stars" lead to different shops, and a manager should be able to approve the definition in one sentence.

Read 20 examples by hand and ask whether you'd agree that the person liked the item. Add an automated check that no training event occurs after the split date. And if your offline score suddenly jumps, look for leakage before you celebrate.

**Decide:** Define "liked" when all you have are star ratings and review text, say what happens to 3-star ratings, and choose the split.

<details>
<summary>What we'd expect in an answer</summary>

Start with 4 or 5 stars as liked and 1 or 2 as disliked, and leave 3-star ratings out. Be open about where that falls short: some 5-star reviews only praise the shipping, and people use star scales differently. Read 50 reviews to see how often that happens. Split by date, reserving the most recent period for the final test, and note the trade-off: the latest period isn't used for training until you build the final model. Also remember that people write reviews after purchasing, so the review date isn't the day they bought the game.

</details>

---

[← Part 1](part1_goal_and_metrics.md) · [Study plan](README.md) · [Part 3 →](part3_candidates_and_ranking.md)
