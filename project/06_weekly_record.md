# Weekly record

**When:** at the end of every week, 10 minutes. Each of you marks the **other’s** work, and you mark shared work together.

**Passed** needs evidence: a number, a link or a command. **Not verified** is an honest answer. A target that is missed on purpose is **Failed**, with one line about the cause.

## Week 1. Understand the whole path first

| Criterion | Result | Evidence |
|---|---|---|
| Both of you can draw the path from data to recommendation without notes. | | |
| The goal page and D-001 to D-003 are agreed. | | |
| `notes/01_data.md` says whether the ratings can be trusted. | | |

**Can each of you explain the other’s part?** Recommender developer: ___ AI tools developer: ___

## Week 2. Data, a fair test and the first score

| Criterion | Result | Evidence |
|---|---|---|
| Two runs give the same numbers. | | |
| A test fails when training data contains anything from the test period. | | |
| Users with few ratings have their own row in `notes/02_baseline.md`. | | |
| The data analysis names three things that could mislead you later. | | |

**Can each of you explain the other’s part?** Recommender developer: ___ AI tools developer: ___

## Week 3. First model and API

| Criterion | Result | Evidence |
|---|---|---|
| The API returns 10 products for a known user, and popular products for an unknown one. | | |
| ALS and the popular list stand in one table, with a 95% interval. | | |
| The tools find a product by words and return its facts and reviews. | | |

**Can each of you explain the other’s part?** Recommender developer: ___ AI tools developer: ___

## Week 4. Online: Docker, Cloud Run and Kubernetes

| Criterion | Result | Evidence |
|---|---|---|
| The public URL works on a phone, and shows only product number, name and score. | | |
| Each of you has deployed alone and rolled back once. | | |
| On Kubernetes the API kept answering while one copy was stopped. | | |
| `project/03_speed_and_cost.md` is filled in. | | |

**Can each of you explain the other’s part?** Recommender developer: ___ AI tools developer: ___

## Week 5. Deep learning, embeddings and review search

| Criterion | Result | Evidence |
|---|---|---|
| Recall@100 of every model stands in one table, on the same users, with new products in their own column. | | |
| The service uses the better list. If the new one is worse, the old one stays, and the decision log says why. | | |
| Review search is compared: words, meaning, and both. | | |

**Can each of you explain the other’s part?** Recommender developer: ___ AI tools developer: ___

## Week 6. Ranking and tastes in words

| Criterion | Result | Evidence |
|---|---|---|
| A table shows whether the ranking model beats the order of the candidates. | | |
| Every line of a taste text has a review behind it. | | |
| A product the LLM invents never reaches the list. | | |
| The A/B test design is written. | | |

**Can each of you explain the other’s part?** Recommender developer: ___ AI tools developer: ___

## Week 7. The agent, and the big comparison

| Criterion | Result | Evidence |
|---|---|---|
| One table shows all four ways with a 95% interval, response time and cost. | | |
| It also says how often the hidden product was among the 20. | | |
| Limits were committed before the results. | | |
| When the LLM is down, the service answers in the order of the ranking model. | | |

**Can each of you explain the other’s part?** Recommender developer: ___ AI tools developer: ___

## Week 8. Assistant, verdict and demo

| Criterion | Result | Evidence |
|---|---|---|
| No product is recommended that does not exist. | | |
| No taste is saved without the customer’s yes. | | |
| The assistant runs behind a login, because it shows reviews. | | |
| Someone else ran the project in ten minutes with only the README. | | |
| Every AI feature has a verdict with a number behind it. | | |

**Can each of you explain the other’s part?** Recommender developer: ___ AI tools developer: ___
