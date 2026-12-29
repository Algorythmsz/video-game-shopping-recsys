# Part 6. Operations and AI

The client in the questions is the invented game shop from the [study plan](README.md#the-case-you-decide-on). Try each decision before you open the answer.

## Step 11. Monitoring, feedback loops and retraining

A recommender gets worse without anyone touching it, because tastes, items and the business change. It also shapes the data it learns from next.

**What you need:** alerts for three layers (service, data, results), a retraining rule, and a tested way back to the previous model.

| Retraining option | Good at | Weak at | Choose it when |
| --- | --- | --- | --- |
| By hand | Full control | Forgotten in busy weeks | First months |
| On a schedule | Predictable | May be too late or unnecessary | Default |
| When a signal drops | Reacts to change | False alarms, needs good monitoring | Monitoring is trusted |
| Continuous | Freshest | Bad data spreads quickly | Freshness clearly pays |

**The feedback loop.** People click what they are shown, the model learns from those clicks, and shows more of the same. In simulations, training on such data [made users’ behaviour more alike without making the recommendations more useful](https://arxiv.org/abs/1710.11214v1). Some random or exploratory slots keep the picture honest.

**Harm can hide in good averages.** Check results per group: new customers, owners of older consoles, small game makers. Watch for recommendations that sell well and are regretted later, and use returns, complaints and surveys as counterweights to sales.

**Business view.** Decide before launch who is called at night, how fast you must roll back, and who may switch the model off. Google’s rubric for production ML lists [28 tests and monitoring needs](https://research.google/pubs/the-ml-test-score-a-rubric-for-ml-production-readiness-and-technical-debt-reduction/), which shows how much of the work is outside the model.

**How to test it:** break it on purpose. Feed in a day of missing data or a bad model, and measure how long detection and rollback take.

**Decide:** choose three alerts for the client, the limit for each, and who acts.

<details>
<summary>What a strong answer covers</summary>

One per layer. Service: p95 above 200 ms for five minutes, developer acts. Data: products shown, as logged, fall well below the same hour last week, developer acts. Results: orders per 100 visitors fall well below the same weekday, or returns pass the guardrail, product owner decides on rollback. Explain why total sales alone is a poor alert: it moves with weekends, holidays and big releases.

</details>

## Step 12. LLMs and agents: where do they earn their cost?

An LLM helps where the need is expressed in words or the item is hard to describe with columns. It is a poor replacement for a fast ranker trained on millions of clicks.

| Role | Good at | Weak at | Risk to manage |
| --- | --- | --- | --- |
| Describe items in advance | Tags and summaries, no effect on response time | Cost across a large catalog | Wrong tags |
| Understand a request in words | “Something light and short” | Adds a wait | Misunderstood conditions |
| Re-rank a short list | Uses nuance from a conversation | Slow and costly per request | Unstable order |
| Explain a recommendation | Trust and control | May invent a reason | State only facts from the data |
| Agent that searches, asks and remembers | Several steps, lasting preferences | Hardest to test, highest cost | Acting on a wrong memory |

**A real trade-off.** A Latin American housing marketplace added an LLM re-ranker to its assistant. In an A/B test, [clicks rose 5.3% and scheduled visits 4.8%, while responses took 4.2 seconds longer on average and inference cost rose about 7%](https://arxiv.org/abs/2607.14835). That wait can be acceptable in a conversation about a home. On a home page with a 200 ms budget it is impossible.

**Is an agent needed, or would something simpler do?** Add one step at a time. Otherwise you cannot say which part helped.

| Version | What it adds | What it shows when compared with the one before |
| --- | --- | --- |
| **1. Recommender only** | Nothing | The baseline |
| **2. Embedding similarity** | A text about the person’s taste | Whether knowing why someone likes a game helps at all |
| **3. One LLM call** | An LLM that reads the taste text and the products | Whether an LLM reads them better than simple similarity |
| **4. Agent** | Looking up reviews when something is missing | Whether extra steps are worth the extra time and cost |

Give all four the same 20 products, and report quality, response time, cost and failures side by side. This is the project’s main comparison, in week 7.

**Business view.** Compare the agent with the cheapest thing that could work, such as a filter button. Calculate cost per successful session, not per call.

**How to test it:** a fixed set of requests with checkable conditions, a count of invented items or facts, and repeated runs to see how much answers vary. Then an A/B test.

**Decide:** the client’s CEO wants “an AI agent on the home page”. Recommend where to put it, and where not to.

<details>
<summary>What a strong answer covers</summary>

Keep it off the home page because of response time and cost. Offer it in a chat for people who say what they want, such as “a game under $30 to play with a friend”. Let code check price and console, and let the agent recommend only products it was given. An LLM can also work in advance, writing taste texts or describing the 150 new products a week, which helps step 8. Set the pass mark before the trial, for example the share of requests that respect every condition compared with a plain filter. Name the result that would end the experiment.

</details>

---

[← Part 5](part5_serving_and_testing.md) · [Study plan](README.md) · [Week 1 →](../weeks/week1.md)
