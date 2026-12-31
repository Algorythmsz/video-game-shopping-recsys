# Part 1: Goal and metrics

*The questions are about our sample [game shop](README.md#the-game-shop). Try each one before you open our answer.*

## Step 1: Do we need a recommender at all?

A recommender helps when there's more to choose from than people can look through, and when their tastes differ. If one of those isn't true, a simple list does the job.

Before anything else, define the problem in one sentence, estimate what it costs today, name who owns the outcome, and list what already exists. Then look at what else could solve it:

| Option | Good at | Weak at | Choose it when |
| --- | --- | --- | --- |
| Better search or navigation | People who know what they want | Discovery | Most visits start with a clear need |
| Hand-picked lists | Brand control, small catalogs | Doesn't scale, same for everyone | A few hundred items |
| Popularity rules | Live in days, strong baseline | Popular items crowd out the rest | There's little data yet |
| Third-party service | Fast start, no model team | Less control, ongoing fees, data leaves the company | Recommendations help, but aren't what you compete on |
| Built in-house | Fits the business, improves over time | Needs ongoing engineering support | Recommendations are the product |

Even Google's engineering guide starts with "[Don't be afraid to launch a product without machine learning](https://developers.google.com/machine-learning/guides/rules-of-ml/)." At the other extreme, Netflix says its recommender drives about 80% of streamed hours and [estimates that it saves over $1 billion a year](https://gwern.net/doc/reinforcement-learning/exploration/2015-gomezuribe.pdf). That's their own estimate for a subscription business with a huge catalog, so don't expect the same numbers elsewhere.

The cheapest test is to ship the simplest version first, like popularity by category. If that changes nothing, a complex model is a risky bet.

**Decide:** Should the shop build a recommender this quarter, and what is it worth if 3.3 out of 100 visitors buy, up from 3?

<details>
<summary>What we'd expect in an answer</summary>

With 26,000 products and one list for everyone, most of the shop is never seen, and tastes in games differ a lot. The gain is 40,000 × 30 × 0.3% = 3,600 more orders a month, or about $28,800 at $8 each. Weigh that against the cost of two engineers. Also say which cheaper options you'd try first, like better search or a bestseller list per console, and what result would make you stop.

</details>

## Step 2: What counts as better?

Ideally, you'd have one number that is quick to measure and closely tied to the business outcome. That doesn't exist, so teams track metrics at several levels and check that they move together.

| Level | Examples | You know within | What it can't tell you |
| --- | --- | --- | --- |
| Offline accuracy | Recall@K (did we find it?), NDCG@K (did we put it near the top?) | Minutes | How people react to a list they never saw |
| Offline list quality | Coverage, variety, share of new items | Minutes | Whether people value it |
| Online behavior | Clicks, watch time, add to cart | Days | Whether they were satisfied |
| Business result | Retention, revenue after returns | Weeks to months | Which change caused it, without a test |
| Guardrails | Response time, complaints, hides, creator share | Hours to weeks | Whether the product is good |

You need one main metric, two or three guardrails that must not get worse, and offline metrics for daily work.

The trouble is that what's easy to measure often isn't what you care about. YouTube found that ranking by click rate [promotes deceptive videos that people don't finish](https://gwern.net/doc/ai/nn/retrieval/2016-covington.pdf) and moved to expected watch time, which has its own catch: a long video isn't always a good one. Spotify retrained one podcast shelf for long-term listening instead of short-term signals, and [listening from that shelf's recommendations rose 81% over 60 days among affected users](https://arxiv.org/abs/2302.03561v3).

Offline and online results also disagree often. A [2019 review of field studies](https://arxiv.org/pdf/1908.08328) found that in most comparisons, the most accurate offline model didn't win online. Offline scores are useful for filtering out bad ideas, but never promise a business result based on them.

How do you test a metric? Look at past launches and check whether the fast metric moved in the same direction as the business result. Then try to think of a way to raise the number while making the product worse. There usually is one.

**Decide:** Choose the shop's main metric, a faster proxy for daily work, and two guardrails with thresholds.

<details>
<summary>What we'd expect in an answer</summary>

Main metric: orders that aren't returned, per 100 visitors, because that's what management asked for. Proxy: items added to cart per visitor, because returns take weeks to arrive. Guardrails: the share of orders returned and profit per visitor, each with a threshold that stops the launch. Explain why clicks alone are a poor choice: a flashy cover or a steep discount raises clicks without improving the match. Our own project has no visitors at all, so we only measure how well we predict later ratings, and we state that clearly.

</details>

---

[Study plan](README.md) · [Part 2 →](part2_data.md)
