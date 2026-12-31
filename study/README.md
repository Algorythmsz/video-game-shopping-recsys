# System Design Study Guide

Before writing production code, both engineers walk through the complete lifecycle of a recommendation system—from business justification to post-launch monitoring—structured into 12 steps. Each step examines prerequisites, architectural options, engineering trade-offs, business framing, and evaluation strategy, concluding with a concrete design decision.

Mathematical derivations are deferred to the implementation guides. For tool selection rationale, see [Technology Choices](../docs/technology_choices.md); for weekly trade-off debates, see [Weekly Discussions](../discussions/README.md).

## End-to-End Architecture Map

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

While "the recommender" typically refers to steps 5–7, whether the system creates real business value is largely determined by the surrounding steps.

| File | Coverage |
|---|---|
| [`part1_goal_and_metrics.md`](part1_goal_and_metrics.md) | Steps 1–2: Business goal and metrics |
| [`part2_data.md`](part2_data.md) | Steps 3–4: Data collection, labels, and splitting |
| [`part3_candidates_and_ranking.md`](part3_candidates_and_ranking.md) | Steps 5–6: Candidate generation and ranking |
| [`part4_final_list_and_cold_start.md`](part4_final_list_and_cold_start.md) | Steps 7–8: Post-processing, diversity, and cold start |
| [`part5_serving_and_testing.md`](part5_serving_and_testing.md) | Steps 9–10: Serving architecture and online A/B testing |
| [`part6_operations_and_ai.md`](part6_operations_and_ai.md) | Steps 11–12: Monitoring, operations, and LLM/agent layers |

## Reading & Decision Schedule

All 12 steps are read once in Week 1, then revisited alongside the corresponding implementation weeks.

| Week | Focus | Revisit | Joint Decisions | Reference Reading |
| --- | --- | --- | --- | --- |
| [1](../weeks/week1.md) | Full pipeline, requirements, initial data audit | All 12 steps | Success definition, primary metric, split dates, public data scope | — |
| [2](../weeks/week2.md) | Chronological split, metrics, popularity baseline | [2](part1_goal_and_metrics.md), [3](part2_data.md), [4](part2_data.md) | Positive-label threshold and train/val/test split dates | [Data leakage study](https://arxiv.org/abs/2010.11060v4) |
| [3](../weeks/week3.md) | ALS, API, text embeddings, product tools | [5](part3_candidates_and_ranking.md), [8](part4_final_list_and_cold_start.md) | Cold-start visitor experience and API contract | [Two decades at Amazon](https://scispace.com/pdf/two-decades-of-recommender-systems-at-amazon-com-3q7ahl8aiw.pdf) |
| [4](../weeks/week4.md) | Docker, Docker Compose deployment | [9](part5_serving_and_testing.md), [11](part6_operations_and_ai.md) | Rollback triggers and outage fallback behavior | [Booking.com's lessons](https://blog.acolyer.org/2019/10/07/150-successful-machine-learning-models/) |
| [5](../weeks/week5.md) | Two-Tower, image embeddings, review search | [4](part2_data.md), [5](part3_candidates_and_ranking.md), [8](part4_final_list_and_cold_start.md) | Experiment plan (capped at three runs) | [YouTube's two-stage design](https://gwern.net/doc/ai/nn/retrieval/2016-covington.pdf) |
| [6](../weeks/week6.md) | LightGBM ranker, PostgreSQL, taste texts, Reordering 1 & 2 | [6](part3_candidates_and_ranking.md), [7](part4_final_list_and_cold_start.md), [10](part5_serving_and_testing.md), [12](part6_operations_and_ai.md) | Grounding rules for taste texts | [An LLM re-ranker in production](https://arxiv.org/abs/2607.14835) |
| [7](../weeks/week7.md) | Reordering agent and four-way comparison | [10](part5_serving_and_testing.md), [12](part6_operations_and_ai.md) | Pre-registered adoption thresholds and agent autonomy limits | [An agent with keyword search only](https://arxiv.org/abs/2602.23368) |
| [8](../weeks/week8.md) | Shopping assistant, evaluation suite, report, demo | [1](part1_goal_and_metrics.md), [2](part1_goal_and_metrics.md), [12](part6_operations_and_ai.md) | Final verdict: adopt, adopt with conditions, or hold | [Offline and online results compared](https://arxiv.org/pdf/1908.08328) |

Week 1 allocates ~12 hours per engineer (4 h reading, 3 h written decision notes, two 1-hour syncs covering steps 1–4 and 5–12, 1 h drafting [goals](../project/01_goals.md) and decisions D-001–D-003 in the [decision log](../project/02_decision_log.md), and 2 h individual work). Weeks 2–8 allocate ~2 hours per week (~26 hours total).

## Readiness Checklist

Proceed to implementation once both engineers can complete these without notes:

- [ ] State the business objective, primary metric, and two guardrail metrics.
- [ ] Diagram the funnel from full catalog to top-10 displayed items with stage-by-stage counts.
- [ ] Explain chronological splitting and give a concrete example of temporal data leakage.
- [ ] Explain why offline metric improvements frequently fail to translate into online business lift.
- [ ] Define fallback behavior for both brand-new users and service/model outages.
- [ ] Outline a safe model rollout plan and explicit rollback triggers.
- [ ] Finalize `project/01_goals.md` and decision log entries D-001 through D-003.

## Domain Trade-Off Matrix

Recommendation design depends heavily on product domain; an effective strategy in one column can be unacceptable in another.

| Dimension | Short Video | E-Commerce | Media Streaming | Finance |
| --- | --- | --- | --- | --- |
| Primary goal | Return visits, ad impressions | Non-returned purchases | Subscriber retention | Suitable financial products |
| Strongest signal | Watch time, skips, replays | Purchases, add-to-cart, returns | Completions, repeat plays | Holdings, applications (sparse) |
| Item lifetime | Hours to days | Months (inventory-bound) | Years | Years (changing terms) |
| Cost of a bad pick | One swipe | Return cost and lost trust | Wasted evening | Direct financial harm |
| Core challenge | Freshness and latency | Inventory, price, margin | Long-term satisfaction | Suitability and explainability |

## The game shop

All study prompts reference a consistent synthetic store scenario so design decisions compound across steps:

- **Scale**: 40,000 daily visitors (2,000 new), 26,000 video game products (~150 added weekly), ~$8 profit per order.
- **Current baseline**: Global 7-day bestseller list shown to all visitors; 3% conversion rate, 8% return rate.
- **Constraints**: Objective is increasing non-returned orders; team of two engineers for one quarter; 200 ms page-response latency budget.

## Source Notes

Company case studies link to primary publications and reflect each organization's specific context (note: YouTube's two-stage paper is from 2016; Netflix's figures are from 2015). Uncited comparison tables reflect general engineering judgment.
