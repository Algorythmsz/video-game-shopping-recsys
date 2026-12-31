# Part 6: Operations and AI

*The questions are about our sample [game shop](README.md#the-game-shop). Try each one before you open our answer.*

## Step 11: Is it still working?

A recommender degrades even if nobody touches it, because tastes, products, and the business change. It also shapes the data it learns from next.

You need alerts for the service, the data, and the results, a rule for when to retrain, and a rollback path to the previous model that you've actually tested.

| Retraining option | Good at | Weak at | Choose it when |
| --- | --- | --- | --- |
| Manual | Full control | Forgotten in busy weeks | First months |
| On a schedule | Predictable | May be too late or unnecessary | Default |
| When a signal drops | Reacts to change | False alarms, needs reliable monitoring | Monitoring is trusted |
| Continuous | Freshest | Bad data spreads quickly | Freshness clearly pays off |

People click what they're shown, and the model learns from those clicks and shows more of the same. That's the feedback loop. In simulations, training on such data [made users' behavior more alike without making the recommendations more useful](https://arxiv.org/abs/1710.11214v1). A few random or exploratory slots help counter it.

A good average can also hide poor results for specific groups. Check new customers, owners of older consoles, and small game makers separately. Watch out for products that sell well and are regretted later, using returns, complaints, and surveys.

Before launch, decide who gets paged at night, how fast a rollback needs to be, and who can switch the model off. Google's rubric for production ML lists [28 tests and monitoring needs](https://research.google/pubs/the-ml-test-score-a-rubric-for-ml-production-readiness-and-technical-debt-reduction/), and you'll notice how few of them are about the model itself.

Test it by breaking it. Feed in a day of missing data or a bad model and measure how long it takes until someone notices and you're back on the previous version.

**Decide:** Choose three alerts for the shop, the threshold for each, and who acts.

<details>
<summary>What we'd expect in an answer</summary>

One each for service, data, and results. Service: p95 above 200 ms for five minutes—the developer acts. Data: logged product impressions drop well below the same hour last week—the developer acts. Results: orders per 100 visitors fall well below the same weekday, or returns breach the guardrail—the product owner decides on a rollback. Total sales alone is a poor alert because it swings with weekends, holidays, and big releases.

</details>

## Step 12: Where are LLMs and agents worth it?

An LLM helps when people describe what they need in words, or when an item is hard to capture in structured columns. It's a poor replacement for a fast ranker trained on millions of clicks.

| Role | Good at | Weak at | Risk to manage |
| --- | --- | --- | --- |
| Describe items in advance | Tags and summaries, no effect on response time | Cost across a large catalog | Wrong tags |
| Understand a request in plain words | "Something light and short" | Adds latency | Misunderstood conditions |
| Rerank a short list | Uses nuance from a conversation | Slow and costly per request | Unstable order |
| Explain a recommendation | Trust and control | May invent a reason | State only facts from the data |
| Agent that searches, asks, and remembers | Multi-step tasks, lasting preferences | Hardest to test, highest cost | Acting on a wrong memory |

Here's a real example. A Latin American housing marketplace added an LLM reranker to its assistant. In an A/B test, [clicks rose 5.3% and scheduled visits 4.8%, while responses took 4.2 seconds longer on average and inference cost rose about 7%](https://arxiv.org/abs/2607.14835). If you're chatting about your next home, you'll wait 4 seconds. On a home page with a 200 ms budget, that's impossible.

Do you need an agent, or would something simpler do? The only way to know is to add one layer at a time. This is also our project's main comparison in week 7:

| Version | What it adds | What we learn by comparing with the previous version |
| --- | --- | --- |
| 1. Recommender only | Nothing | The baseline |
| 2. Embedding similarity | A text about the person's taste | Whether knowing why someone likes a game helps at all |
| 3. One LLM call | An LLM that reads the taste text and the products | Whether an LLM reads them better than simple similarity |
| 4. Agent | Looking up reviews when something is missing | Whether extra steps are worth the extra time and cost |

All four get the same 20 products, and we report quality, response time, cost, and failures side by side.

From the business side, compare the agent with the cheapest thing that could work, like a filter button, and calculate the cost per successful session—the cost per call looks smaller than the real total. For testing, you need a fixed set of requests with checkable conditions, a count of fabricated items or facts, and repeated runs to see how much the answers vary. After that comes an A/B test.

**Decide:** The shop's CEO wants "an AI agent on the home page." Recommend where to put it, and where not to.

<details>
<summary>What we'd expect in an answer</summary>

Keep it off the home page because of latency and cost. Offer it in a chat for shoppers who describe what they want, like "a game under $30 to play with a friend." Let code check price and console, and only allow the agent to recommend products it was given. An LLM can also run offline, writing taste texts or describing the 150 new products each week, which helps with step 8. Set the pass bar before the trial—for example, the share of requests that satisfy every condition compared with a plain filter—and name the result that would end the experiment.

</details>

---

[← Part 5](part5_serving_and_testing.md) · [Study plan](README.md) · [Week 1 →](../weeks/week1.md)
