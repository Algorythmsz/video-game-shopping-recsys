# Goals and requirements

**When:** week 1, together. **Length:** one page after you delete the guidance.

> `[[...]]` marks a blank. Numbers carry a label: **[M]** measured, with the command. **[A]** assumed, with a low and a high value. **[P]** planned, not done.

## 1. Problem and goal

Who has the problem, what happens today, and what can we decide at the end? Name no technology.

[[Two or three sentences]]

> **Example.** Two customers give the same racing game five stars, one for the driving and one for playing with a friend. The shop treats them the same. After eight weeks we can say whether reading their reasons leads to better recommendations, and whether that is worth its cost.

## 2. Requests customers might make

Each of you writes five, without showing them first. The AI tools developer turns all ten into requirements that can be tested.

| # | Request in the customer's words | Requirement | How we test it |
|---|---|---|---|
| 1 | [["A game for Switch under $30 to play with a friend"]] | [[Every result runs on Switch and costs less than $30]] | [[Compare with the product data]] |
| 2 | [[ ]] | [[ ]] | [[ ]] |

## 3. How we measure success

| What | Compared with | Metric | Target |
|---|---|---|---|
| Finding candidates | Popular products, ALS | Recall@100 | [[ ]] |
| Ordering the 20 | The ranking model | NDCG@10, response time and cost together | Set in week 7, before the results |
| The service | None | p95 response time, error rate | [[ ]] |
| Requests in words | Filters only | Share of requests with all conditions met | [[ ]] |

## 4. Limits

- **Not included:** payment, orders, real customers, claims about sales.
- **Hours a week:** recommender developer [[ ]], AI tools developer [[ ]]
- **Spending limit:** [[cloud]] and [[LLM calls]]
- **First thing we drop:** picture vectors. Then the Kubernetes lab. **Never dropped:** the evaluation code, the deployment, the four-way comparison.
- **What may be public:** the dataset states no licence. [[Public: product number, name and score. Reviews and pictures only behind a login. Nothing from the dataset on GitHub.]]

## 5. Three biggest risks

| Risk | How we notice | What we do |
|---|---|---|
| [[We run out of time]] | [[Two weeks in a row are not finished]] | [[Drop the next item from section 4]] |
| [[ ]] | [[ ]] | [[ ]] |

**Agreed by both on:** [[date]]
