# Part 4. Final list and cold start

The client in the questions is the invented game shop from the [study plan](README.md#the-case-you-decide-on). Try each decision before you open the answer.

## Step 7. Final list: variety, stock and business rules

Ranking scores each item alone, but people see a list. Ten excellent racing games in a row make a poor page.

**What you need:** hard rules that always apply, soft goals that trade against relevance, and an owner for each rule.

| Option | Good at | Weak at | Choose it when |
| --- | --- | --- | --- |
| Filters | Certain: out of stock, blocked, already seen | No nuance | The item must never appear |
| Spacing rules, such as at most two per creator | Simple, easy to explain | Rules pile up and conflict | First version of variety |
| Score boosts | Quick control, such as freshness | Hidden side effects, rarely removed | Short campaigns with an end date |
| Diversity algorithm | Balances relevance and difference | Harder to explain and tune | Lists feel repetitive after simple rules |
| Whole-page model | Considers what belongs together | Complex, needs much traffic | Large, mature systems |

**The trade-off:** variety usually lowers the predicted score of the list and may still raise what matters. YouTube reported that planning the page around different user intents [raised overall enjoyment by 0.09% and daily active users by 0.05%](https://arxiv.org/html/2405.12327v3) in live tests. Small percentages count at that size and would be invisible in a small app.

**Business view.** Every department will ask for a boost. Each one costs relevance, so ask for an owner, an end date and a measured cost. Paid placement should be labelled. Check the share of views going to small creators or sellers too: if they earn nothing, they leave, and the catalog shrinks.

**How to test it:** turn off one rule at a time and compare. Then look at 20 real lists by eye, since repetition is obvious to a person and invisible in Recall.

**Decide:** marketing wants the games from its campaign in the top three places for everyone. What do you answer?

<details>
<summary>What a strong answer covers</summary>

Do not simply refuse. Offer one labelled place, below the first position, for a fixed period, shown to a share of visitors so its cost can be measured. Leave out people who cannot play the game on their console. State the guardrail that ends it, such as orders per 100 visitors. That turns an argument about opinions into a test with a price.

</details>

## Step 8. New users and new items: the cold start

Models learn from history, so they are weakest exactly where growth happens. The client has 2,000 new visitors every day and 150 new products every week.

**What you need:** a default for people with no history, a path for items with no views, and an agreed cost for learning.

| Option | Helps | Good at | Weak at |
| --- | --- | --- | --- |
| Popular items by country, device or time | New users | Works at once | Same for many, feeds popularity |
| Ask for interests at sign-up | New users | Clear signal | Extra step, some people leave |
| React to the first few actions | New users | Quick, no questions | Needs fresh data within the visit |
| Text, image and category similarity | New items | Works before the first view | Cannot judge quality |
| Reserved slots for new items | New items | Simple and predictable | Some slots are wasted |
| Bandit (tests more where it is unsure) | Both | Spends less on bad items | Harder to build, test and explain |

**The trade-off is explore or exploit:** show what is known to work, or spend some views to learn. Never exploring looks better this week and leaves the system blind next month. Amazon’s authors argue that [when intent is unclear, discovery should be the goal](https://scispace.com/pdf/two-decades-of-recommender-systems-at-amazon-com-3q7ahl8aiw.pdf).

**Business view.** Exploration is a budget, like marketing spend. Agree how many slots it gets, who pays in lost clicks, and what it should return. In finance, do not experiment with products that could harm the customer: explore only among suitable ones.

**How to test it:** report every metric separately for new users and new items. In offline tests, remove some items from training and see whether they can still be recommended.

**Decide:** design the first ten products a brand-new visitor sees, and say how many places go to new products.

<details>
<summary>What a strong answer covers</summary>

Offer a console filter first, because a game for the wrong console is useless. Then mix bestsellers from clearly different genres, so each click teaches something. Reserve about one place in ten for new products, and avoid the first position for a first-time visitor, since that visit decides whether they return. Give the cost in lost orders and the signal that would raise or lower the share.

</details>

---

[← Part 3](part3_candidates_and_ranking.md) · [Study plan](README.md) · [Part 5 →](part5_serving_and_testing.md)
