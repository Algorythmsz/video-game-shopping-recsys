# Part 5: Serving and testing

*The questions are about our sample [game shop](README.md#the-game-shop). Try each one before you open our answer.*

## Step 9: Getting it to people

Start by asking how fresh a recommendation needs to be, because most of the architecture and cost follow from that. You also need a latency budget, an estimate of peak traffic, and a fallback to show when things break.

| Option | Good at | Weak at | Choose it when |
| --- | --- | --- | --- |
| Batch: compute lists overnight | Cheap, simple, hard to break | Ignores today's activity, wastes work on inactive users | Email, slow-moving catalogs |
| On request with stored features | Uses current context | Needs a fast service | Most feeds and shops |
| On request with live events | Reacts within the visit | Event pipeline, more failure points | Taste shifts by the minute |
| Model updated continuously | Follows trends | Hardest to test and roll back | Very short-lived items, large teams |

Fresh features and a fresh model are two different things. Start with the features—you don't need a new training pipeline for those. For the model, ByteDance tested on public ad data and saw accuracy (AUC) rise from [79.66 to 79.80 when syncing every 30 minutes instead of every 5 hours](https://arxiv.org/abs/2209.07663v2). Whether that pays for all the extra machinery is a business question.

Next is where the service runs. Usually, the simplest option that does the job is the right one.

| Option | Good at | Weak at | Choose it when |
| --- | --- | --- | --- |
| Managed containers, such as Cloud Run | No servers to manage, scales to zero | Less control, and cold starts after idle periods can be slow | One or a few services, small team, uneven traffic |
| Kubernetes | Runs many services under one set of rules, with fine control of rollouts, scaling, and hardware | Upgrades, security, and on-call need people who know it, even at low traffic | Many services, steady traffic, special hardware, or an existing company platform |

The shop has two engineers and one service, so managed containers are the right place to start. We still want to learn Kubernetes because so many companies run it, but that's a different reason from needing it here.

Slow responses cost money. In a Booking.com experiment, about 30% more latency [cost about 0.5% in conversion](https://blog.acolyer.org/2019/10/07/150-successful-machine-learning-models/). It's a good habit to track cost per 1,000 recommendations alongside accuracy.

To test it, run the expected peak load and check p95—the latency that 95% of requests stay under. Switch off each dependency one by one and confirm users still get a sensible list. And compare training features with serving features for the same request; they often drift apart without anyone noticing.

**Decide:** Split the shop's 200 ms budget across the stages, and choose what users see when the model is down.

<details>
<summary>What we'd expect in an answer</summary>

For example: 20 ms for candidates, 40 ms for features, 60 ms for ranking, and 10 ms for the final list, leaving 70 ms for the network and headroom. Keep the latest bestseller list in memory as the fallback because it needs no external service. Precomputed lists are a reasonable first choice here, since tastes in games change over weeks. Say what would convince you to compute on request—for instance, if offline results improve when you include the last few products viewed. An LLM call takes seconds, so it never fits inside this 200 ms budget; it belongs in the chat.

</details>

## Step 10: Did our change cause the result?

Different tests catch different problems. Run the cheap ones first, and only expose real users to what passes.

| Test | Question it answers | Who is affected | What it can't show |
| --- | --- | --- | --- |
| Data checks | Is the input complete and sane? | Nobody | Quality of the list |
| Offline evaluation | Is it better on past data? | Nobody | Reaction to new lists |
| Manual list checks | Does it make sense? | Nobody | Scale |
| Shadow: runs unseen beside the old version | Is it stable and fast? | Nobody | User reaction |
| Canary: a few percent of traffic | Does anything break? | Few | Small improvements |
| A/B test: random groups | Did it cause a better result? | Often half | Long-term effects, unless run longer |
| Interleaving: two rankings mixed in one list | Which ranking do people prefer? | Few | Business impact |

Let's put numbers on an A/B test. The shop wants the share of visitors who buy to go from 3.0% to 3.3%. With standard settings (5% significance, 80% power), each group needs about 53,200 visitors, or 106,400 in total. Many of the 40,000 daily visitors are repeat visitors, so plan for two full weeks, which also covers two weekends. Then wait for returns—say 30 days—before counting the orders people kept. To detect half that lift, you'd need about four times as many people.

A few mistakes trip up even strong teams: stopping as soon as a result looks good, testing many metrics and reporting only the one that moved, forgetting that anything new gets extra attention at first, or skipping a check on whether the groups came out even. About [6% of Microsoft's A/B tests](https://www.microsoft.com/en-us/research/articles/diagnosing-sample-ratio-mismatch-in-a-b-testing/) had a split that didn't match the plan, which makes the result untrustworthy.

A test takes time, and some people may get a worse experience while it runs. Write the launch rule before the test starts so nobody can bargain with the results afterward. Netflix tests typically run [two to six months](https://gwern.net/doc/reinforcement-learning/exploration/2015-gomezuribe.pdf) because retention moves slowly.

**Decide:** Write the shop's launch rule in one sentence, including what happens if the main metric rises and a guardrail falls.

<details>
<summary>What we'd expect in an answer</summary>

"After two full weeks and a 30-day wait for returns, launch if kept orders per 100 visitors are significantly higher and neither guardrail has crossed its limit; otherwise, keep the old page." A breached guardrail blocks the launch even if the main metric wins, and only the guardrail's owner can reopen the decision. Also name the smallest gain worth the ongoing running cost—that can be a different number from the smallest gain you can detect.

</details>

Our project has no real customers, so our A/B test stays on paper. We write that plan together in week 6.

---

[← Part 4](part4_final_list_and_cold_start.md) · [Study plan](README.md) · [Part 6 →](part6_operations_and_ai.md)
