# Part 1: Goal and metrics

*The questions are about the [game shop](README.md#the-game-shop) we made up. Try each one before you open our answer.*

## Step 1: Do we need a recommender at all?

A recommender helps when there's more to choose from than people can look through, and when their tastes differ. If one of those isn't true, a simple list does the job.

So before anything else you want the problem in one sentence, what it costs today, who's responsible for the result, and what already exists. Then look at what else could solve it:

| Option | Good at | Weak at | Choose it when |
| --- | --- | --- | --- |
| Better search or navigation | People who know what they want | Discovery | Most visits start with a clear need |
| Hand-picked lists | Brand control, small catalogs | Doesn't scale, same for everyone | A few hundred items |
| Popularity rules | Live in days, strong baseline | Popular items crowd out the rest | There's little data yet |
| Bought service | Fast start, no model team | Less control, running fees, data leaves the company | Recommendation is useful but not what you compete on |
| Built in-house | Fits the business, improves over time | Needs engineers permanently | Recommendation is the product |

Even Google's engineering guide starts with "[Don't be afraid to launch a product without machine learning](https://developers.google.com/machine-learning/guides/rules-of-ml/)". On the other end there's Netflix, which says its recommender influences about 80% of the hours people stream and [estimates that it saves over $1 billion a year](https://gwern.net/doc/reinforcement-learning/exploration/2015-gomezuribe.pdf). That's their own estimate for a subscription business with a huge catalog, so don't expect it anywhere else.

The cheapest test is to ship the simplest version first, like popularity by category. If that changes nothing, a complex model is a risky bet.

**Decide:** should the shop build a recommender this quarter, and what is it worth if 3.3 visitors in 100 buy, up from 3?

<details>
<summary>What we'd expect in an answer</summary>

With 26,000 products and one list for everyone, most of the shop is never seen, and tastes in games differ a lot. The gain is 40,000 × 30 × 0.3% = 3,600 more orders a month, or about $28,800 at $8 each. Hold that against the cost of two engineers. Also say which cheaper things you'd try first, like better search or a bestseller list per console, and what result would make you stop.

</details>

## Step 2: What counts as better?

You'd like one number that you can measure quickly and that's close to the business result. It doesn't exist. So teams work with several levels and check that they move together.

| Level | Examples | You know within | What it can't tell you |
| --- | --- | --- | --- |
| Offline accuracy | Recall@K (did we find it?), NDCG@K (did we put it near the top?) | Minutes | How people react to a list they never saw |
| Offline list quality | Coverage, variety, share of new items | Minutes | Whether people value it |
| Online behaviour | Clicks, watch time, add to basket | Days | Whether they were satisfied |
| Business result | Retention, revenue after returns | Weeks to months | Which change caused it, without a test |
| Guardrails | Response time, complaints, hides, creator share | Hours to weeks | Whether the product is good |

You need one main metric, two or three guardrails that must not get worse, and offline metrics for the daily work.

The trouble is that what's easy to measure often isn't what you care about. YouTube found that ranking by click rate [promotes deceptive videos that people don't finish](https://gwern.net/doc/ai/nn/retrieval/2016-covington.pdf) and moved to expected watch time, which has its own problem, because a long video isn't always a good one. Spotify trained one podcast shelf for long-term listening, where before it had used short-term signals, and [listening from that shelf's recommendations rose 81% over 60 days among affected users](https://arxiv.org/abs/2302.03561v3).

Offline and online also disagree a lot. A [2019 review of field studies](https://arxiv.org/pdf/1908.08328) found that in most comparisons the most accurate offline model didn't win online. So offline scores are good for throwing out bad ideas, but don't promise anybody a result based on them.

How do you test a metric? Look at past launches and check whether the fast metric moved in the same direction as the business result. Then try to think of a way to raise the number while making the product worse. There usually is one.

**Decide:** choose the shop's main metric, a faster stand-in for daily work, and two guardrails with limits.

<details>
<summary>What we'd expect in an answer</summary>

Main metric: orders that aren't sent back, per 100 visitors, because that's what management asked for. Stand-in: products put in the basket per visitor, because returns take weeks to arrive. Guardrails: the share of orders sent back, and profit per visitor, each with a number that stops the launch. Say why clicks alone are a poor choice. A loud cover or a big discount raises them and the match isn't any better. Our own project has no visitors at all, so there we only measure how well we predict later ratings, and we say so.

</details>

---

[Study plan](README.md) · [Part 2 →](part2_data.md)
