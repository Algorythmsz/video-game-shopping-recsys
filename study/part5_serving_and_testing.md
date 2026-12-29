# Part 5: Serving and testing

*The questions are about the [game shop](README.md#the-game-shop) we made up. Try each one before you open our answer.*

## Step 9: Getting it to people

Start by asking how fresh a recommendation has to be, because most of the architecture and the cost follow from that. You also need a response-time budget, the peak traffic you expect, and something to show when it all breaks.

| Option | Good at | Weak at | Choose it when |
| --- | --- | --- | --- |
| Batch: compute lists overnight | Cheap, simple, hard to break | Ignores today, wastes work on absent users | Email, slow-moving catalogs |
| On request with stored features | Uses the current context | Needs a fast service | Most feeds and shops |
| On request with live events | Reacts within the visit | Event pipeline, more failure points | Taste shifts by the minute |
| Model updated continuously | Follows trends | Hardest to test and roll back | Very short-lived items, large teams |

Fresh features and a fresh model are two different things. Start with the features, you don't need a new way of training for those. For the model, ByteDance tested on public ad data and accuracy (AUC) went from [79.66 to 79.80 when it synced every 30 minutes, where before it was every 5 hours](https://arxiv.org/abs/2209.07663v2). Whether that pays for all the extra machinery is a business question.

Then there's where it runs. Usually the simplest thing that does the job is the right one.

| Option | Good at | Weak at | Choose it when |
| --- | --- | --- | --- |
| Managed containers, such as Cloud Run | No servers to look after, can scale to zero | Less control, and the first request after a quiet spell can be slow | One or a few services, small team, uneven traffic |
| Kubernetes | Runs many services under one set of rules, with fine control of rollout, scaling and hardware | Upgrades, security and on-call need people who know it, even at low traffic | Many services, steady traffic, special hardware, or a company platform that already runs it |

The shop has two engineers and one service, so managed containers are the place to start. We still want to learn Kubernetes because so many companies run it, but that's a different argument from needing it here.

Slow answers cost money. In a Booking.com experiment, about 30% more latency [cost about 0.5% in conversion](https://blog.acolyer.org/2019/10/07/150-successful-machine-learning-models/). It's a good habit to track the cost per 1,000 recommendations next to accuracy.

To test it, put the expected peak load on it and look at p95, the time that 95% of requests beat. Switch off each dependency and check that people still get a sensible list. And compare the features in training with those in serving for the same request. They often differ and nobody notices.

**Decide:** split the shop's 200 ms across the stages, and choose what users see when the model is down.

<details>
<summary>What we'd expect in an answer</summary>

For example 20 ms for candidates, 40 for features, 60 for ranking and 10 for the final list, with 70 left for the network and surprises. Keep the latest bestseller list in memory as the fallback, because it needs no other service. Lists made in advance are a fair first choice here, since tastes in games change over weeks. Say what would convince you to compute on request, for instance that offline results get better when you include the last few products viewed. An LLM call takes seconds, so it never fits into these 200 ms. It belongs in the chat.

</details>

## Step 10: Did our change cause the result?

There are several kinds of tests and each one catches something else. Run the cheap ones first and only let real users see what survives.

| Test | Question it answers | Who is affected | What it can't show |
| --- | --- | --- | --- |
| Data checks | Is the input complete and sane? | Nobody | Quality of the list |
| Offline evaluation | Is it better on past data? | Nobody | Reaction to new lists |
| Looking at lists by hand | Does it make sense? | Nobody | Scale |
| Shadow: runs unseen beside the old one | Is it stable and fast? | Nobody | User reaction |
| Canary: a few percent of traffic | Does anything break? | Few | Small improvements |
| A/B test: random groups | Did it cause a better result? | Half, often | Long-term effects, unless run longer |
| Interleaving: two rankings mixed in one list | Which ranking do people prefer? | Few | Business impact |

Let's put numbers on an A/B test. The shop wants the share of visitors who buy to go from 3.0% to 3.3%. With the usual settings (5% significance, 80% power) each group needs about 53,200 visitors, so 106,400 in total. Many of the 40,000 daily visitors are the same people coming back, so plan two full weeks, which also gets you two weekends. Then wait for the returns, say 30 days, before you count the orders people kept. To detect half the change you'd need about four times as many people.

A few things go wrong even in good teams. They stop as soon as the result looks good. They test many metrics and report the one that moved. They forget that anything new gets extra attention at first. Or the groups come out uneven and nobody looks: about [6% of Microsoft's A/B tests](https://www.microsoft.com/en-us/research/articles/diagnosing-sample-ratio-mismatch-in-a-b-testing/) had a split that didn't match the plan, and then you can't trust the result.

A test takes time and some people may get a worse product while it runs. So write the launch rule before it starts, and nobody can bargain with the result. Netflix tests typically run [two to six months](https://gwern.net/doc/reinforcement-learning/exploration/2015-gomezuribe.pdf), because retention moves slowly.

**Decide:** write the shop's launch rule in one sentence, including what happens if the main metric rises and a guardrail falls.

<details>
<summary>What we'd expect in an answer</summary>

"After two full weeks and a 30-day wait for returns, launch if kept orders per 100 visitors are significantly higher and neither guardrail has crossed its limit. Otherwise keep the old page." A crossed guardrail blocks the launch even if the main metric wins, and the owner of the guardrail may reopen the question. Also say which gain is the smallest one worth the running cost. That can be a different number from the smallest one you can detect.

</details>

Our project has no real customers, so our A/B test stays on paper. We write that plan together in week 6.

---

[← Part 4](part4_final_list_and_cold_start.md) · [Study plan](README.md) · [Part 6 →](part6_operations_and_ai.md)
