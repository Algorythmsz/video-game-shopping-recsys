# Part 2: Data

*The questions are about the [game shop](README.md#the-game-shop) we made up. Try each one before you open our answer.*

## Step 3: Which signals do we have?

Most people think of clicks first. But the log you really want is the one of what was shown. Without it you can't tell "didn't like it" from "never saw it".

A complete record says who saw which item, when, in which position, which model version chose it, and what they did next, plus item details and context like device and time. What people did next can be many things:

| Signal | Good at | Weak at | Typical use |
| --- | --- | --- | --- |
| Ratings, likes, "not interested" (explicit) | Clear meaning | Rare, and only some people give them | Checking satisfaction |
| Clicks | Plentiful, instant | Rewards tempting titles | First stage of ranking |
| Watch time, completion | Shows real interest | Depends on length and autoplay | Video, music |
| Purchase, return, application | Close to the business result | Rare and late | E-commerce, finance |
| Item text, images, category | Works for brand-new items | Says nothing about taste by itself | New items |
| Randomly shown items | Fair view of what people like | Costs some experience today | Unbiased evaluation |

YouTube, for example, trains on [watches and not on ratings](https://gwern.net/doc/ai/nn/retrieval/2016-covington.pdf), because there are far more of them.

The log is also never neutral. People can only react to what the old system chose to show them. The first item gets clicks because it's first. Popular items collect more data and look even better. And the people who left aren't in there anymore, although they're the ones you'd most like to understand.

Every signal costs something too. Somebody has to build the logging, store the data, protect it and explain it to users. So collect a signal because a decision needs it, say so in plain words, and let people refuse or delete it. It's hard to win trust back once it's gone.

To test your logging, use the app yourself for five minutes and then find every action in the log. Look for missing values, duplicates, clock errors and bots, and compare daily totals with a number finance already trusts.

**Decide:** the shop only keeps orders and star ratings. List the three things to log next, in order, and what you would deliberately not collect.

<details>
<summary>What we'd expect in an answer</summary>

First, which products were shown, with position and model version, because you can't judge anything else without them. Second, product pages opened and products put in the basket, which show interest far more often than orders do. Third, returns with their reason, because they feed a guardrail. Leave out who else lives in the household, precise location and anything sensitive. No decision needs them, and they cost trust. You could also show random products in a small share of places, and then say what that costs. Our own dataset has the same hole: it has ratings and reviews, but nothing about what people were shown or clicked.

</details>

## Step 4: From raw log to training examples

Here we decide what "liked" means to the model. If the label is wrong, the model will learn the wrong thing perfectly.

| Choice | Options | What you trade |
| --- | --- | --- |
| Positive label | Any click / watched past a threshold / weighted mix | More examples, or cleaner meaning |
| Negative label | Shown and ignored / random items / both | Shown items are harder and biased. Random items are easy and may include things the person would like |
| Heavy users | Keep all events / limit per user | More data, or a model that serves everyone |
| Time window | Last weeks / last year | Current taste, or more data |
| Split | By date / last item per user / random | By date copies real life. The others are convenient and can leak the future |

Leakage is when the model sees something in training that it wouldn't have at the moment of the request. In tests on four public datasets, ignoring the global timeline [made the ranking of models unpredictable](https://arxiv.org/abs/2010.11060v4). A form that's easy to miss is a feature like "total likes" that was counted up to today and not up to the moment of the view.

The label is really a business decision that happens to be written as a number. "Bought it" and "gave it 4 or 5 stars" lead to different shops, and a manager should be able to approve the definition in one sentence.

Read 20 examples by hand and ask whether you'd agree that this person liked it. Add an automatic check that no training event is later than the split date. And if your offline score suddenly jumps, look for leakage before you celebrate.

**Decide:** define "liked" when all you have is stars and review text, say what happens to 3 stars, and choose the split.

<details>
<summary>What we'd expect in an answer</summary>

Start with 4 or 5 stars as liked and 1 or 2 as disliked, and leave 3 out. Be open about where that's weak: some 5-star reviews praise the delivery, and people use stars differently. Read 50 reviews to see how often it happens. Split by date, with the most recent period for the final test, and say what you give up, which is that the last period isn't used for training until the final model. Also remember that people write a review after the purchase, so its date isn't the day they bought the game.

</details>

---

[← Part 1](part1_goal_and_metrics.md) · [Study plan](README.md) · [Part 3 →](part3_candidates_and_ranking.md)
