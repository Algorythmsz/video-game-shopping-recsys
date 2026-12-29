# Part 2. Data

The client in the questions is the invented game shop from the [study plan](README.md#the-case-you-decide-on). Try each decision before you open the answer.

## Step 3. Data: which signals exist, and what is missing?

The most important data is the log of what was **shown**, not only what was clicked. Without it, you cannot tell “disliked” from “never seen”.

**What you need:** who saw which item, when, in which position, chosen by which model version, and what they did next. Add item details and the context, such as device and time.

| Signal | Good at | Weak at | Typical use |
| --- | --- | --- | --- |
| Ratings, likes, “not interested” (explicit) | Clear meaning | Rare, and only some people give them | Checking satisfaction |
| Clicks | Plentiful, instant | Rewards tempting titles | First stage of ranking |
| Watch time, completion | Shows real interest | Depends on length and autoplay | Video, music |
| Purchase, return, application | Close to the business result | Rare and late | E-commerce, finance |
| Item text, images, category | Works for brand-new items | Says nothing about taste by itself | New items |
| Randomly shown items | Fair view of what people like | Costs some experience today | Unbiased evaluation |

YouTube trains on [watches rather than ratings](https://gwern.net/doc/ai/nn/retrieval/2016-covington.pdf) because there are far more of them.

**What distorts the log**

- **Selection:** people react only to what the old system chose to show.
- **Position:** the first item gets clicks because it is first.
- **Popularity:** popular items gather more data and look even better.
- **Survival:** people who left are missing, and they are the ones you wanted to understand.

**Business view.** Each signal has a price: building the logging, storing it, protecting it, and explaining it to users. Collect a signal because a decision needs it, say so in plain words, and give people a way to refuse or erase it. Trust lost here is hard to buy back.

**How to test it:** use the app yourself for five minutes, then find every action in the log. Check missing values, duplicates, clock errors and bot traffic. Compare daily totals with a number finance already trusts.

**Decide:** the client keeps only orders and star ratings. List the three things to log next, in order, and what you would deliberately not collect.

<details>
<summary>What a strong answer covers</summary>

First, which products were shown, with position and model version, because nothing else can be judged without them. Second, product pages opened and products put in the basket, which show interest far more often than orders do. Third, returns with their reason, which feed a guardrail. Leave out who else lives in the household, precise location and anything sensitive: no decision needs them, and they cost trust. Mention showing random products in a small share of places, and what that costs. Our own dataset has the same gap. It holds ratings and reviews, but not what people were shown or clicked.

</details>

## Step 4. Processing: from raw log to training examples

This step decides what the model believes “liked” means. A wrong label is learned perfectly.

**What you need:** a definition of a positive example, a rule for negatives, features that exist at the moment of the request, and a split that imitates real use.

| Choice | Options | Trade-off |
| --- | --- | --- |
| Positive label | Any click / watched past a threshold / weighted mix | More examples, or cleaner meaning |
| Negative label | Shown and ignored / random items / both | Shown items are harder and biased. Random items are easy and may include things the person would like |
| Heavy users | Keep all events / limit per user | More data, or a model that serves everyone |
| Time window | Last weeks / last year | Current taste, or more data |
| Split | By date / last item per user / random | By date copies real life. The others are convenient and can leak the future |

**Leakage** means the model sees something in training that it would not have at request time. Tests on four public datasets showed that ignoring the global timeline [makes the ranking of models unpredictable](https://arxiv.org/abs/2010.11060v4). A common hidden form is a feature such as “total likes”, counted up to today instead of up to the moment of the view.

**Business view.** The label is a business choice written as a number. “Bought it” and “gave it 4 or 5 stars” create different shops. A manager should approve the definition in one sentence.

**How to test it:** read 20 examples by hand and ask “would I agree this person liked it?” Add an automatic check that no training event is later than the split date. If the offline score jumps suspiciously, look for leakage before celebrating.

**Decide:** define “liked” when all you have is stars and review text, say what happens to 3 stars, and choose the split.

<details>
<summary>What a strong answer covers</summary>

Start with 4 or 5 stars as liked and 1 or 2 stars as disliked, and leave 3 stars out. Admit the weak spots: some 5-star reviews praise the delivery, and people use stars differently. Read 50 reviews to see how often that happens. Split by date, with the most recent period for the final test. State what you give up: the last period is not used for training until the final model. Note that a review is written after the purchase, so its date is not the day the person bought the game.

</details>

---

[← Part 1](part1_goal_and_metrics.md) · [Study plan](README.md) · [Part 3 →](part3_candidates_and_ranking.md)
