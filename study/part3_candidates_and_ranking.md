# Part 3. Candidates and ranking

The client in the questions is the invented game shop from the [study plan](README.md#the-case-you-decide-on). Try each decision before you open the answer.

## Step 5. Candidate generation: from everything to a few hundred

The goal is to miss little, cheaply. Exact order comes later. Scoring all 26,000 products with a heavy model on every request is too slow, so a light method first picks a few hundred. YouTube described this [two-stage design, from millions to hundreds to dozens](https://gwern.net/doc/ai/nn/retrieval/2016-covington.pdf), in 2016.

**What you need:** a list of recommendable items, at least one source of candidates, and filters for what must never appear.

| Option | Good at | Weak at | Choose it when |
| --- | --- | --- | --- |
| Popular or trending | New users, no training | Same for everyone | Always, as a source and a fallback |
| Similar items | Easy to explain, computed in advance | Needs shared history per item | E-commerce, “because you watched” |
| Matrix factorization | Strong with little engineering | Cannot place unseen items | First personalised model |
| Two-Tower network | Uses item and user details, fast search | More data and tuning | Many new items, large catalog |
| Sequence model | Reacts to the last few actions | Costlier to train and serve | Interest shifts within a visit |
| Content similarity | Works from day one | More of the same | New items |

Real systems mix several sources, because each one misses different things. Amazon’s item-to-item method stayed useful for two decades partly because [most of the work is done offline and lookups are fast](https://scispace.com/pdf/two-decades-of-recommender-systems-at-amazon-com-3q7ahl8aiw.pdf).

**Business view.** An item that is not a candidate can never be shown, however good the ranking is. So this step quietly decides which sellers, creators or products get a chance.

**How to test it:** Recall@K, where K is the number you pass on. Look at it separately for new users, new items and rare tastes. Compute it over the full catalog, because [scores on a small random sample of items can order models wrongly](https://research.google/pubs/on-sampled-metrics-for-item-recommendation/).

**Decide:** pick two candidate sources for the client’s first release, and justify leaving out the most advanced one.

<details>
<summary>What a strong answer covers</summary>

Bestsellers per console cover new visitors. Matrix factorization or similar items covers people with history. Neither can place the 150 new products a week, so say how those get in ([step 8](part4_final_list_and_cold_start.md)). Leave out the sequence model for now: two engineers and one quarter, and no baseline yet to prove it helps. Name the result that would bring it back.

</details>

You build two of them: [ALS](../docs/1-1_als.md) and [Two-Tower](../docs/2-1_two_tower.md).

## Step 6. Ranking: the best guess first

With only hundreds of items left, you can afford a careful model. It predicts what this person would do with each item, and a formula turns those predictions into one score.

**What you need:** features about the person, the item, the context and their combination, one or more predicted actions, and an agreed formula.

| Option | Good at | Weak at | Choose it when |
| --- | --- | --- | --- |
| Hand-written rules | Transparent, no training | Hard to improve past a point | First weeks |
| Logistic regression | Fast, readable | Needs hand-made feature combinations | Explanation matters most |
| Boosted trees | Strong on tables, quick to train | Large ID features | Default first ranking model |
| Deep network | Learns combinations, uses IDs and text | More data, tuning and serving cost | Trees have stopped improving |
| Multi-task network | Predicts several actions together | Harder to balance and debug | More than one goal matters |

**The formula is the product strategy.** An example is 1 × buys it + 2 × rates it 4 or 5 stars − 5 × sends it back. Those weights say what the company values, so they belong to the business and not only to the engineer. In e-commerce, chance of purchase × margin raises income and can push poor-value items upward. In finance, unsuitable products must be removed first, not merely scored lower.

**Business view.** Booking.com reported that [a better-performing model does not necessarily bring business value](https://blog.acolyer.org/2019/10/07/150-successful-machine-learning-models/). Ask what the extra accuracy would change on screen.

**How to test it:** NDCG@K against the simplest order. Check whether predicted probabilities match reality, because the formula multiplies them. Compare results for new and heavy users separately.

**Decide:** write the client’s scoring formula with at most three terms, and say who may change the weights.

<details>
<summary>What a strong answer covers</summary>

Something like purchase probability, plus a term for a high rating, minus a term for a return. Explain each weight by a business judgement, for example “one return undoes five sales”. The product owner owns the weights, the developer shows the effect offline, and every change goes through a test. Start with boosted trees and say what would justify a deep model. In our own data only ratings exist, so the project’s ranking model has one goal: put products the person later rated 4 or 5 on top.

</details>

---

[← Part 2](part2_data.md) · [Study plan](README.md) · [Part 4 →](part4_final_list_and_cold_start.md)
