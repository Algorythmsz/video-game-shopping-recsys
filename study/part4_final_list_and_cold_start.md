# Part 4: Final list and cold start

*The questions are about our sample [game shop](README.md#the-game-shop). Try each one before you open our answer.*

## Step 7: From scores to a page

The ranking model scores each item on its own, but people see a list. Ten excellent racing games in a row still make a poor page. So after ranking comes another step, with hard rules that always apply and softer goals you balance against relevance.

| Option | Good at | Weak at | Choose it when |
| --- | --- | --- | --- |
| Filters | Hard guarantees: out of stock, blocked, already seen | No nuance | The item must never appear |
| Spacing rules, such as at most two per creator | Simple, easy to explain | Rules pile up and conflict | First version of variety |
| Score boosts | Quick control, such as freshness | Hidden side effects, rarely removed | Short campaigns with an end date |
| Diversity algorithm | Balances relevance and difference | Harder to explain and tune | Lists still feel repetitive after simple rules |
| Whole-page model | Considers what belongs together | Complex, needs high traffic | Large, mature systems |

More variety usually lowers the list's predicted score, yet it can still produce a better list. YouTube reported that planning the page around different user intents [raised overall enjoyment by 0.09% and daily active users by 0.05%](https://arxiv.org/html/2405.12327v3) in live tests. At their scale that's huge; in a small app you'd never be able to detect it.

In a company, every department will eventually ask for a boost. Each one costs relevance, so require an owner, an end date, and a measured cost, and label paid placement clearly. Also watch how many views go to smaller creators or sellers—if they earn nothing, they leave, shrinking what you can recommend.

To test, turn off one rule at a time and compare. And inspect 20 real lists yourself. Repetition jumps out right away and doesn't show up in Recall at all.

**Decide:** Marketing wants the games from its campaign in the top three slots for everyone. What do you answer?

<details>
<summary>What we'd expect in an answer</summary>

Don't just refuse. Offer one labeled slot below the first position for a fixed period, shown to a share of visitors so you can measure what it costs. Exclude people who can't play the game on their console. Name the guardrail that ends the campaign early, such as orders per 100 visitors. That moves the conversation away from opinions because the campaign now has a measured price.

</details>

## Step 8: New users and new items

Models learn from history, so they're weakest exactly where a shop grows. Ours gets 2,000 new visitors every day and 150 new products every week, with no history for any of them. This is the cold-start problem.

| Option | Helps | Good at | Weak at |
| --- | --- | --- | --- |
| Popular items by country, device, or time | New users | Works immediately | Same for many users, reinforces popularity bias |
| Ask for interests at sign-up | New users | Clear signal | Extra friction, some people drop off |
| React to the first few actions | New users | Quick, no questions | Needs fresh data within the visit |
| Text, image, and category similarity | New items | Works before the first view | Can't judge quality |
| Reserved slots for new items | New items | Simple and predictable | Some slots are wasted |
| Bandit (tests more where it is unsure) | Both | Spends less on bad items | Harder to build, test, and explain |

Behind this is the explore-exploit trade-off. You can show what's known to work, or spend some impressions to learn something new. If you never explore, this week looks better, but next month you still know nothing about your new products. Amazon's authors argue that [when intent is unclear, discovery should be the goal](https://scispace.com/pdf/two-decades-of-recommender-systems-at-amazon-com-3q7ahl8aiw.pdf).

It helps to treat exploration like a budget, much like marketing. Agree on how many slots it gets, who absorbs the lost clicks, and what it needs to deliver in return. In finance, you'd only explore among suitable products—never ones that could harm the customer.

Report every metric separately for new users and new items. In an offline test, you can hold some items out of training and see whether they still get recommended.

**Decide:** Design the first ten products a brand-new visitor sees, and say how many slots go to new products.

<details>
<summary>What we'd expect in an answer</summary>

Offer a console filter first, because a game for the wrong console is useless. Then mix bestsellers from clearly different genres so each click teaches you something. Reserve about one slot in ten for new products, but not the first position for a first-time visitor, since that visit decides whether they come back. State what it costs in lost orders and which signal would raise or lower that share.

</details>

---

[← Part 3](part3_candidates_and_ranking.md) · [Study plan](README.md) · [Part 5 →](part5_serving_and_testing.md)
