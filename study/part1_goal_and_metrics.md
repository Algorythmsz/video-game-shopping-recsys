# Part 1. Goal and metrics

The client in the questions is the invented game shop from the [study plan](README.md#the-case-you-decide-on). Try each decision before you open the answer.

## Step 1. Business goal: is a recommender needed at all?

A recommender helps when people face more choices than they can look through and their tastes differ. If either is missing, a simple list does the job.

**What you need:** the problem in one sentence, what it costs today, who owns the result, and what already exists.

| Option | Good at | Weak at | Choose it when |
| --- | --- | --- | --- |
| Better search or navigation | People who know what they want | Discovery | Most visits start with a clear need |
| Hand-picked lists | Brand control, small catalogs | Does not scale, same for everyone | A few hundred items |
| Popularity rules | Live in days, strong baseline | Popular items crowd out the rest | There is little data yet |
| Bought service | Fast start, no model team | Less control, running fees, data leaves the company | Recommendation is useful but not what you compete on |
| Built in-house | Fits the business, improves over time | Needs engineers permanently | Recommendation is the product |

**Business view.** Google’s own engineering guide opens with “[Don’t be afraid to launch a product without machine learning](https://developers.google.com/machine-learning/guides/rules-of-ml/)”. At the other extreme, Netflix says its recommender influences about 80% of hours streamed and [estimates it saves over $1 billion a year](https://gwern.net/doc/reinforcement-learning/exploration/2015-gomezuribe.pdf). That is the company’s own estimate for a subscription business with a huge catalog, so it is not a forecast for anyone else.

**How to test it:** before building, ship the simplest version, such as popularity by category. If that moves nothing, a complex model is a risky bet.

**Decide:** should the client build a recommender this quarter, and what is it worth if 3.3 visitors in 100 buy instead of 3?

<details>
<summary>What a strong answer covers</summary>

With 26,000 products and one list for everyone, most of the range is never seen, and tastes in games differ widely. The gain means 40,000 × 30 × 0.3% = 3,600 more orders a month, or about $28,800 at $8 each. Compare that with the cost of two engineers. Also name the cheaper alternatives you would try first, such as better search or a bestseller list per console, and what result would make you stop.

</details>

## Step 2. Metrics: what counts as better?

No single number is both fast to measure and close to the business result. So teams use a ladder, and check that the rungs move together.

**What you need:** one main metric, two or three guardrails that must not get worse, and offline metrics for daily work.

| Level | Examples | You know within | What it cannot tell you |
| --- | --- | --- | --- |
| Offline accuracy | Recall@K (did we find it?), NDCG@K (did we put it near the top?) | Minutes | How people react to a list they never saw |
| Offline list quality | Coverage, variety, share of new items | Minutes | Whether people value it |
| Online behaviour | Clicks, watch time, add to basket | Days | Whether they were satisfied |
| Business result | Retention, revenue after returns | Weeks to months | Which change caused it, without a test |
| Guardrails | Response time, complaints, hides, creator share | Hours to weeks | Whether the product is good |

**The trade-off: easy to measure or worth measuring.** YouTube found that ranking by click rate [promotes deceptive videos that people do not finish](https://gwern.net/doc/ai/nn/retrieval/2016-covington.pdf), and moved to expected watch time. Watch time has its own weakness: long is not the same as valuable. Spotify trained one podcast shelf for long-term listening instead of short-term signals, and [listening from that shelf’s recommendations rose 81% over 60 days among affected users](https://arxiv.org/abs/2302.03561v3).

**Offline and online often disagree.** A [2019 review of field studies](https://arxiv.org/pdf/1908.08328) found that in most comparisons the most accurate offline model did not win online. Use offline scores to discard bad ideas, not to promise results.

**How to test a metric:** look at past launches. Did the fast metric move in the same direction as the business result? Then ask how someone could raise the number while making the product worse.

**Decide:** choose the client’s main metric, a faster stand-in for daily work, and two guardrails with limits.

<details>
<summary>What a strong answer covers</summary>

Main metric: orders that are not sent back, per 100 visitors, because that is what management asked for. Stand-in: products put in the basket per visitor, because returns take weeks to arrive. Guardrails: the share of orders sent back, and profit per visitor. Give each guardrail a number that stops the launch. Say why clicks alone are a poor choice: a loud cover or a big discount raises them without a better match. Our own project has no visitors, so there we measure only how well we predict later ratings, and say so.

</details>

---

[Study plan](README.md) · [Part 2 →](part2_data.md)
