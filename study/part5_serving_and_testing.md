# Part 5. Serving and testing

The client in the questions is the invented game shop from the [study plan](README.md#the-case-you-decide-on). Try each decision before you open the answer.

## Step 9. Serving: fast, affordable, never empty

The first question is how fresh a recommendation must be. Freshness decides the architecture and most of the cost.

**What you need:** a response-time budget, expected peak traffic, a freshness target and a fallback.

| Option | Good at | Weak at | Choose it when |
| --- | --- | --- | --- |
| Batch: compute lists overnight | Cheap, simple, hard to break | Ignores today, wastes work on absent users | Email, slow-moving catalogs |
| On request with stored features | Uses the current context | Needs a fast service | Most feeds and shops |
| On request with live events | Reacts within the visit | Event pipeline, more failure points | Taste shifts by the minute |
| Model updated continuously | Follows trends | Hardest to test and roll back | Very short-lived items, large teams |

These are two separate choices: how fresh the **features** are, and how fresh the **model** is. Start with the features, because they need no new way of training. For model freshness, ByteDance’s test on public ad data moved accuracy (AUC) from [79.66 to 79.80 when it synced every 30 minutes instead of every 5 hours](https://arxiv.org/abs/2209.07663v2). Whether a gain that size pays for the extra machinery is a business question.

**Where it runs** is a third choice, and the simplest option that meets the need usually wins.

| Option | Good at | Weak at | Choose it when |
| --- | --- | --- | --- |
| Managed containers, such as Cloud Run | No servers to look after, can scale to zero | Less control, and the first request after a quiet spell can be slow | One or a few services, small team, uneven traffic |
| Kubernetes | Runs many services under one set of rules, with fine control of rollout, scaling and hardware | Upgrades, security and on-call need people who know it, even at low traffic | Many services, steady traffic, special hardware, or a company platform that already runs it |

For the client, two engineers with one service should start with managed containers. Learning Kubernetes is still useful for an engineer, because many companies run it. Keep “worth learning” and “worth running here” as separate arguments.

**Business view.** Slow answers cost money. In a Booking.com experiment, about 30% more latency [cost about 0.5% in conversion](https://blog.acolyer.org/2019/10/07/150-successful-machine-learning-models/). Track cost per 1,000 recommendations next to accuracy.

**How to test it:** load-test at expected peak and look at p95, the time that 95% of requests beat. Then switch off each dependency and check that people still get a sensible list. Compare features in training with features in serving for the same request, because silent differences are common.

**Decide:** split the client’s 200 ms across the stages, and choose what users see when the model is down.

<details>
<summary>What a strong answer covers</summary>

For example 20 ms for candidates, 40 for features, 60 for ranking and 10 for the final list, with 70 left for the network and surprises. Keep the most recent bestseller list in memory as the fallback, because it needs no other service. Lists made in advance are a fair first choice here, because tastes in games change over weeks. Say what evidence would justify computing on request: for instance, recommendations improve offline when the last few products viewed are included. An LLM call takes seconds, so it never fits in these 200 ms. It belongs in the chat.

</details>

## Step 10. Testing: did the change cause the result?

Each kind of test catches a different problem. Run the cheap ones first, and let only survivors reach real users.

| Test | Question it answers | Who is affected | What it cannot show |
| --- | --- | --- | --- |
| Data checks | Is the input complete and sane? | Nobody | Quality of the list |
| Offline evaluation | Is it better on past data? | Nobody | Reaction to new lists |
| Looking at lists by hand | Does it make sense? | Nobody | Scale |
| Shadow: runs unseen beside the old one | Is it stable and fast? | Nobody | User reaction |
| Canary: a few percent of traffic | Does anything break? | Few | Small improvements |
| A/B test: random groups | Did it cause a better result? | Half, often | Long-term effects, unless run longer |
| Interleaving: two rankings mixed in one list | Which ranking do people prefer? | Few | Business impact |

**An A/B test in numbers.** The client wants the share of visitors who buy to rise from 3.0% to 3.3%. With the usual settings (5% significance, 80% power), each group needs about 53,200 visitors, 106,400 in total. Many of the 40,000 daily visitors are the same people coming back, so plan two full weeks, which also covers two weekends. Then wait for returns to come in, for example 30 days, before you count orders that were kept. Detecting half the change needs about four times as many people.

**Mistakes that fool good teams**

- Stopping as soon as the result looks good.
- Testing many metrics and reporting the one that moved.
- Ignoring uneven groups. About [6% of Microsoft’s A/B tests](https://www.microsoft.com/en-us/research/articles/diagnosing-sample-ratio-mismatch-in-a-b-testing/) had a split that did not match the plan, a sign that the result cannot be trusted.
- Forgetting that new things get extra attention at first.

**Business view.** A test costs time and exposes people to a possibly worse product. Write the launch rule before the start, so nobody bargains with the result. Netflix tests typically run [two to six months](https://gwern.net/doc/reinforcement-learning/exploration/2015-gomezuribe.pdf) because retention moves slowly.

**Decide:** write the client’s launch rule in one sentence, including what happens if the main metric rises and a guardrail falls.

<details>
<summary>What a strong answer covers</summary>

“After two full weeks and a 30-day wait for returns, launch if kept orders per 100 visitors are significantly higher and neither guardrail has crossed its limit. Otherwise keep the old page.” A crossed guardrail blocks the launch even if the main metric wins, and the owner of the guardrail may reopen the question. Say which smallest gain is worth the running cost, not only which gain is detectable.

</details>

This project has no real customers, so its A/B test stays a plan. You write that plan together in week 6.

---

[← Part 4](part4_final_list_and_cold_start.md) · [Study plan](README.md) · [Part 6 →](part6_operations_and_ai.md)
