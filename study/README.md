# Study first

Before we write any code, we both go through the whole thing once: how a recommender gets built, from "do we even need one" to "is it still working". There are 12 steps. In each one we look at what you need, which options there are, what they cost you, how a business would look at it and how you'd test it, and then we make one decision together.

We won't go through the math here, and you don't have to read papers in full. You learn each algorithm by building it later. If you want to know why we picked a particular tool, that's in [technology choices](../docs/technology_choices.md), and every week also has [something to discuss](../discussions/README.md).

## The whole map

```mermaid
flowchart TB
    s1["1. Business goal: is it worth building?"] --> s2["2. Metrics: what counts as better?"]
    s2 --> s3["3. Data: what did people do?"] --> s4["4. Processing: labels, features, splits"]
    s4 --> s5["5. Candidates: all products to hundreds"] --> s6["6. Ranking: best guess first"] --> s7["7. Final list: variety, stock, rules"]
    s8["8. New customers and new products"] -.-> s5
    s8 -.-> s6
    s8 -.-> s7
    s7 --> s9["9. Serving: fast, cheap, never empty"] --> s10["10. Testing: did it cause the change?"] --> s11["11. Monitoring: is it still working?"]
    s11 -- "new data and results" --> s3
    s12["12. LLMs and agents: help at some steps, at a cost"] -.-> s7
    s12 -.-> s9
```

When people say "the recommender" they usually mean steps 5 to 7. But whether any of it is worth something gets decided in the steps around them.

| File | Steps |
|---|---|
| [`part1_goal_and_metrics.md`](part1_goal_and_metrics.md) | 1 and 2: goal and metrics |
| [`part2_data.md`](part2_data.md) | 3 and 4: data |
| [`part3_candidates_and_ranking.md`](part3_candidates_and_ranking.md) | 5 and 6: candidates and ranking |
| [`part4_final_list_and_cold_start.md`](part4_final_list_and_cold_start.md) | 7 and 8: final list and cold start |
| [`part5_serving_and_testing.md`](part5_serving_and_testing.md) | 9 and 10: serving and testing |
| [`part6_operations_and_ai.md`](part6_operations_and_ai.md) | 11 and 12: operations and AI |

## When to read what

We read everything once in week 1 and come back to the matching steps in the week we build them.

| Week | What it's about | Read again | Decide together | Extra source |
| --- | --- | --- | --- | --- |
| [1](../weeks/week1.md) | The whole pipeline, requirements, first look at the data | All 12 steps | What a good recommendation is, main metric, split dates, what may be public | None |
| [2](../weeks/week2.md) | Splitting, metrics, bestseller baseline | [2](part1_goal_and_metrics.md), [3](part2_data.md), [4](part2_data.md) | What counts as "liked", and the dates that split the data | [Data leakage study](https://arxiv.org/abs/2010.11060v4) |
| [3](../weeks/week3.md) | ALS, recommendation API, text embeddings, product tools | [5](part3_candidates_and_ranking.md), [8](part4_final_list_and_cold_start.md) | What a first-time customer sees, and the API format | [Two decades at Amazon](https://scispace.com/pdf/two-decades-of-recommender-systems-at-amazon-com-3q7ahl8aiw.pdf) |
| [4](../weeks/week4.md) | Docker, public deployment, a first Kubernetes lab | [9](part5_serving_and_testing.md), [11](part6_operations_and_ai.md) | When to roll back, and what people see when it breaks | [Booking.com's lessons](https://blog.acolyer.org/2019/10/07/150-successful-machine-learning-models/) |
| [5](../weeks/week5.md) | Two-Tower, image embeddings, review search | [4](part2_data.md), [5](part3_candidates_and_ranking.md), [8](part4_final_list_and_cold_start.md) | Which experiments to run, three at most | [YouTube's two-stage design](https://gwern.net/doc/ai/nn/retrieval/2016-covington.pdf) |
| [6](../weeks/week6.md) | Ranking with LightGBM, lists in PostgreSQL, taste texts, first two ways to reorder | [6](part3_candidates_and_ranking.md), [7](part4_final_list_and_cold_start.md), [10](part5_serving_and_testing.md), [12](part6_operations_and_ai.md) | What may and may not go into a taste text | [An LLM re-ranker in production](https://arxiv.org/abs/2607.14835) |
| [7](../weeks/week7.md) | The reordering agent and the four-way comparison | [10](part5_serving_and_testing.md), [12](part6_operations_and_ai.md) | What would count as worth it, before we see results, and how much to hand to the agent | [An agent with keyword search only](https://arxiv.org/abs/2602.23368) |
| [8](../weeks/week8.md) | Shopping assistant, tests, report and demo | [1](part1_goal_and_metrics.md), [2](part1_goal_and_metrics.md), [12](part6_operations_and_ai.md) | Adopt, adopt with conditions, or hold | [Offline and online results compared](https://arxiv.org/pdf/1908.08328) |

Week 1 takes each of us about 12 hours: 4 to read, 3 to write down our own answer to every decision, two meetings of an hour, one hour to write the [goals](../project/01_goals.md) and the first three rows of the [decision log](../project/02_decision_log.md) together, and 2 for our own task. For the recommender side that's a first look at the data files, for the AI side a draft of the requirements. After that it's about 2 hours a week, 26 in total.

The first meeting covers steps 1 to 4 and the second one steps 5 to 12. Whoever is going to build a step explains it in plain words, and the other one tries to find holes.

Write your own answer to each decision before you open ours. Short and rough is fine. If you can't settle something, put it in the decision log and come back to it in the week where we build that step.

## When we can start coding

When both of us can do these without notes. Then stop studying, even if it feels early.

- [ ] State the goal, one main metric and two guardrails.
- [ ] Draw the path from all products to the ten on screen, with a rough count at each stage.
- [ ] Explain why data is split by time, and give one example of leakage.
- [ ] Explain why a better offline score may not help the business.
- [ ] Say what a brand-new user sees, and what everyone sees when the model is down.
- [ ] Say how a new model is launched, and what would stop the launch.
- [ ] Agree on the goal page and the first three decisions in the log: the main metric, the split dates and what may be public.

## The same steps in four businesses

What's hard depends a lot on what you're recommending. It's worth asking which of these columns you're in at every step, because a model that's fine in one can be unacceptable in another.

|  | Short video | E-commerce | Film and music streaming | Finance |
| --- | --- | --- | --- | --- |
| Usual goal | People come back, ads get seen | Purchases that are not returned | Subscribers stay | Customers get a suitable product |
| Strongest signal | Watch time, skips, replays | Purchase, basket, return | Finished titles, repeat listening | Holdings and applications, both rare |
| Item lifetime | Hours to days | Months, limited by stock | Years | Years, with changing terms |
| Cost of a bad suggestion | A swipe | A return, lost trust | A wasted evening | Financial harm to the customer |
| The hard part | Freshness and speed | Stock, price, margin | Long-term satisfaction | Suitability and explanation |

## The game shop

All the decisions are about the same client, so the answers build on each other. We made up the shop and all its numbers.

It's an online video game shop with 40,000 visitors a day, 2,000 of them new, and it earns about $8 on each order. It sells 26,000 products and gets about 150 new ones every week. Right now everyone sees the same page, the bestsellers of the last seven days.

Out of 100 visitors, 3 buy something. Out of 100 orders, 8 get sent back. Management wants more sales that customers keep. The team is two engineers for one quarter, and the page has to answer within 200 ms.

## About the sources

When we quote a company there's a link. Most of these are the companies' own reports, so they show what worked there and may not carry over. The YouTube design is from 2016 and the Netflix figures are from 2015. Tables without a link are general engineering judgement.
