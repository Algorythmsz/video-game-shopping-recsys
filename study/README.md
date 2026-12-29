# Study first: how a recommender is built

Before any code, both of you go through the whole pipeline once. A recommender is a chain of 12 decisions, and most of them are business decisions before they are technical ones. For each step you learn what is needed, the options, the trade-offs, the business view and how to test it. Then you make one decision together.

For why this project chose a particular tool, see [Why each technology was chosen](../docs/technology_choices.md). Every week also has [one question to argue about](../discussions/README.md).

## The plan: one week of overview, then a little each week

| Week | Focus | Read | Decide together | Extra source |
| --- | --- | --- | --- | --- |
| [1](../weeks/week1.md) | The whole pipeline, requirements, first look at the data | All 12 steps, overview | What a good recommendation is, main metric, split dates, what may be public | None |
| [2](../weeks/week2.md) | Data, splitting, metrics, bestseller baseline | [2](part1_goal_and_metrics.md), [3](part2_data.md), [4](part2_data.md) | What counts as “liked”, and the dates that split the data | [Data leakage study](https://arxiv.org/abs/2010.11060v4) |
| [3](../weeks/week3.md) | Matrix factorization (ALS), recommendation API, text embeddings, product tools | [5](part3_candidates_and_ranking.md), [8](part4_final_list_and_cold_start.md) | What a first-time customer sees, and the API format | [Two decades at Amazon](https://scispace.com/pdf/two-decades-of-recommender-systems-at-amazon-com-3q7ahl8aiw.pdf) |
| [4](../weeks/week4.md) | Docker, public deployment, a first Kubernetes lab, all done together | [9](part5_serving_and_testing.md), [11](part6_operations_and_ai.md) | When to roll back, and what people see when it breaks | [Booking.com’s lessons](https://blog.acolyer.org/2019/10/07/150-successful-machine-learning-models/) |
| [5](../weeks/week5.md) | Two-Tower, image embeddings, review search | [4](part2_data.md), [5](part3_candidates_and_ranking.md), [8](part4_final_list_and_cold_start.md) | Which experiments to run, three at most | [YouTube’s two-stage design](https://gwern.net/doc/ai/nn/retrieval/2016-covington.pdf) |
| [6](../weeks/week6.md) | Ranking with LightGBM, taste texts, first two ways to reorder | [6](part3_candidates_and_ranking.md), [7](part4_final_list_and_cold_start.md), [10](part5_serving_and_testing.md), [12](part6_operations_and_ai.md) | What may and may not go into a taste text | [An LLM re-ranker in production](https://arxiv.org/abs/2607.14835) |
| [7](../weeks/week7.md) | The reordering agent and the four-way comparison | [10](part5_serving_and_testing.md), [12](part6_operations_and_ai.md) | What would count as worth it, before seeing results, and how much to hand to the agent | [An agent with keyword search only](https://arxiv.org/abs/2602.23368) |
| [8](../weeks/week8.md) | Shopping assistant, tests, report and demo | [1](part1_goal_and_metrics.md), [2](part1_goal_and_metrics.md), [12](part6_operations_and_ai.md) | Adopt, adopt with conditions, or hold | [Offline and online results compared](https://arxiv.org/pdf/1908.08328) |

**After week 1 you have** the agreed [goals](../project/01_goals.md) and the first three rows of the [decision log](../project/02_decision_log.md).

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

Steps 5 to 7 are what people usually call “the recommender”. The steps around them decide whether it is worth anything.

## What each file is for

| File | What you study |
|---|---|
| [`part1_goal_and_metrics.md`](part1_goal_and_metrics.md) | Steps 1 and 2: goal and metrics |
| [`part2_data.md`](part2_data.md) | Steps 3 and 4: data |
| [`part3_candidates_and_ranking.md`](part3_candidates_and_ranking.md) | Steps 5 and 6: candidates and ranking |
| [`part4_final_list_and_cold_start.md`](part4_final_list_and_cold_start.md) | Steps 7 and 8: final list and cold start |
| [`part5_serving_and_testing.md`](part5_serving_and_testing.md) | Steps 9 and 10: serving and testing |
| [`part6_operations_and_ai.md`](part6_operations_and_ai.md) | Steps 11 and 12: operations and AI |

## Hours

|  | Each of you |
| --- | --- |
| Week 1 | 12 h: read the guide (4 h), write your own answer to each decision (3 h), two meetings (2 h), write the goal page and the decision log together (1 h), your own task (2 h) |
| Weeks 2 to 8, study part of each week | 2 h: reread the steps and the source (1 h 15 min), meet (45 min) |
| Whole study | 26 h |

You both write code, in separate areas. The recommender owner builds the models, the ranking and the API. The AI tools owner builds the metrics, taste texts, review search and product tools. Your own task in week 1 is a first look at the data files for the recommender owner, and the draft requirements for the AI tools owner.

In week 1, the first meeting covers steps 1 to 4 and the second covers steps 5 to 12. For each step, the person who will build it explains it in plain words, the other one challenges it, and both agree. The rest of weeks 2 to 8 is for building and for testing each other’s work.

Record decisions in the project’s decision log, and the goal on the one-page goal document. Try each decision before opening “What a strong answer covers”.

## Enough to start coding

Stop studying when both of you can do these without notes:

- [ ] State the goal, one main metric and two guardrails.
- [ ] Draw the path from all products to the ten on screen, with a rough count at each stage.
- [ ] Explain why data is split by time, and give one example of leakage.
- [ ] Explain why a better offline score may not help the business.
- [ ] Say what a brand-new user sees, and what everyone sees when the model is down.
- [ ] Say how a new model is launched, and what would stop the launch.
- [ ] Agree the goal page and the first three decisions in the log: the main metric, the split dates and what may be public.

**You do not need** to derive the maths, know every model, or read papers in full. You will learn each algorithm by building it.

**Stop after week 1.** Short, rough answers are enough in week 1. If a question is still open, write it in the decision log and settle it in the week that builds that step.

## The same steps, four businesses

|  | Short video | E-commerce | Film and music streaming | Finance |
| --- | --- | --- | --- | --- |
| Usual goal | People come back, ads get seen | Purchases that are not returned | Subscribers stay | Customers get a suitable product |
| Strongest signal | Watch time, skips, replays | Purchase, basket, return | Finished titles, repeat listening | Holdings and applications, both rare |
| Item lifetime | Hours to days | Months, limited by stock | Years | Years, with changing terms |
| Cost of a bad suggestion | A swipe | A return, lost trust | A wasted evening | Financial harm to the customer |
| So the hard part is | Freshness and speed | Stock, price, margin | Long-term satisfaction | Suitability and explanation |

Ask “which column are we in?” at every step. The same model can be right in one column and unacceptable in another.

## The case you decide on

Every decision uses one fictional client, so your answers build on each other. **All figures are invented for the exercise.**

- An online video game shop with 40,000 visitors a day, 2,000 of them new. It earns about $8 on each order.
- It sells 26,000 products, and about 150 new ones arrive each week.
- Today everyone sees the same page: the bestsellers of the last seven days.
- Of every 100 visitors, 3 buy something. Of every 100 orders, 8 are sent back. Management wants more sales that customers keep.
- The team is two engineers for one quarter. The page must answer within 200 ms.

## Sources

Company claims are linked where they appear. Most are the companies’ own reports, so read them as evidence of what worked there, not as a promise. The YouTube design is from 2016 and the Netflix figures from 2015. Tables without a link are general engineering judgement.
