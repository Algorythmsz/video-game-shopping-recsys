# Part 3: Candidates and ranking

*The questions are about our sample [game shop](README.md#the-game-shop). Try each one before you open our answer.*

## Step 5: From everything to a few hundred

You can't run a heavy model over 26,000 products on every request—it's too slow. Instead, a lightweight method picks a few hundred candidates first. At this stage we only care about not missing good items; the exact order comes later. YouTube described this [two-stage design, from millions to hundreds to dozens](https://gwern.net/doc/ai/nn/retrieval/2016-covington.pdf), in 2016.

| Option | Good at | Weak at | Choose it when |
| --- | --- | --- | --- |
| Popular or trending | New users, no training | Same for everyone | Always, as a source and a fallback |
| Similar items | Easy to explain, computed in advance | Needs shared history per item | E-commerce, "because you watched" |
| Matrix factorization | Strong with little engineering | Can't place unseen items | First personalized model |
| Two-Tower network | Uses item and user details, fast search | More data and tuning | Many new items, large catalog |
| Sequence model | Reacts to the last few actions | Costlier to train and serve | Interest shifts within a visit |
| Content similarity | Works from day one | More of the same | New items |

Real systems mix several of these because each one misses different things. You also need an eligibility list of what can be recommended at all, plus filters for what must never appear. Amazon's item-to-item method stayed useful for two decades, partly because [most of the work happens offline and lookups are fast](https://scispace.com/pdf/two-decades-of-recommender-systems-at-amazon-com-3q7ahl8aiw.pdf).

If an item isn't a candidate, nobody will ever see it, no matter how good the ranking is. This step quietly decides which sellers, creators, or products get a chance.

We evaluate it with Recall@K, where K is the number of candidates passed forward. Check new users, new items, and rare tastes separately. And compute it over the full catalog, because [scores on a small random sample of items can misrank models](https://research.google/pubs/on-sampled-metrics-for-item-recommendation/).

**Decide:** Pick two candidate sources for the shop's first release, and explain why you'd leave out the most advanced one.

<details>
<summary>What we'd expect in an answer</summary>

Bestsellers per console cover new visitors, and matrix factorization or similar items cover people with history. Neither can place the 150 new products each week, so explain how those enter the pool ([step 8](part4_final_list_and_cold_start.md)). Leave out the sequence model for now—there are two engineers, one quarter, and no baseline yet to prove it helps. Name the result that would bring it back.

</details>

We build two of these ourselves: [ALS](../docs/1-1_als.md) and [Two-Tower](../docs/2-1_two_tower.md).

## Step 6: Putting the best guess first

With a few hundred items left, we can afford a heavier model. It predicts what this person would do with each item, and a formula combines those predictions into a single score. To do that, it uses features about the person, the item, the context, and combinations of them.

| Option | Good at | Weak at | Choose it when |
| --- | --- | --- | --- |
| Handwritten rules | Transparent, no training | Hard to improve past a point | First weeks |
| Logistic regression | Fast, readable | Needs manual feature combinations | Explanation matters most |
| Boosted trees | Strong on tabular data, quick to train | Large ID features | Default first ranking model |
| Deep network | Learns combinations, uses IDs and text | More data, tuning, and serving cost | Trees have stopped improving |
| Multi-task network | Predicts several actions together | Harder to balance and debug | More than one goal matters |

The formula deserves more attention than it usually gets. Take 1 × buys it + 2 × rates it 4 or 5 stars − 5 × returns it. Those weights reflect what the company values, so an engineer shouldn't pick them alone. In e-commerce, purchase probability × margin raises revenue, but it can also push poor-value items to the top. In finance, a low score isn't enough for unsuitable products; they have to be filtered out first.

Booking.com reported that [a better-performing model doesn't necessarily bring business value](https://blog.acolyer.org/2019/10/07/150-successful-machine-learning-models/). Always ask what the extra accuracy will actually change on screen.

For testing, compare NDCG@K against the simplest ordering you can think of. Check that predicted probabilities match reality (calibration), because the formula multiplies them, and look at new and heavy users separately.

**Decide:** Write the shop's scoring formula with at most three terms, and say who can change the weights.

<details>
<summary>What we'd expect in an answer</summary>

Something like purchase probability, plus a term for a high rating, minus a term for a return. Justify each weight with a business judgment—for example, "one return undoes five sales." The product owner owns the weights, the developer shows the effect offline, and every change goes through a test. Start with boosted trees and say what would justify a deep model. In our own data there are only ratings, so our ranking model has one goal: push products the person later gave 4 or 5 stars to the top.

</details>

---

[← Part 2](part2_data.md) · [Study plan](README.md) · [Part 4 →](part4_final_list_and_cold_start.md)
