# Goals and requirements

> We fill this in together in week 1 and delete the gray text afterward. It should fit on one page. `[[...]]` is a blank. Label every number: **[M]** if we measured it (with the command), **[A]** if we assumed it (with a low and a high value), or **[P]** if it's planned.

## The problem

Who has the problem, what happens today, and what do we want to be able to decide at the end? No technology here.

[[Two or three sentences]]

> For example: two customers give the same racing game five stars, one for the driving and one because they play it with a friend. The shop treats them the same. After eight weeks we can say whether reading their reasons leads to better recommendations, and whether that's worth what it costs.

## What customers might ask for

Each of us writes five without showing them to the other developer. The AI side turns all ten into testable requirements.

| # | Request in the customer's words | Requirement | How we test it |
|---|---|---|---|
| 1 | [["A game for Switch under $30 to play with a friend"]] | [[Every result runs on Switch and costs less than $30]] | [[Compare with the product data]] |
| 2 | [[ ]] | [[ ]] | [[ ]] |

## How we measure success

| What | Compared with | Metric | Target |
|---|---|---|---|
| Finding candidates | Popular products, ALS | Recall@100 | [[ ]] |
| Ordering the 20 | The ranking model | NDCG@10, response time, and cost together | Set in week 7, before the results |
| The service | None | p95 response time, error rate | [[ ]] |
| Natural-language requests | Filters only | Share of requests with all conditions met | [[ ]] |

## Limits

We don't handle payments, orders, or real customers, and we make no claims about sales.

We have [[ ]] hours a week for the recommender and [[ ]] for the AI part. We spend nothing on cloud infrastructure and at most [[ ]] on LLM calls.

If time runs out, we drop the image embeddings first and the PostgreSQL exercise second. We keep the evaluation code, the deployment, and the four-way comparison no matter what.

What we can publish: the dataset doesn't come with a license. [[Could be public: product ID, name, and score. Reviews and images only behind a login. Nothing from the dataset on GitHub.]]

## What could go wrong

| Risk | How we notice | What we do |
|---|---|---|
| [[We run out of time]] | [[Two weeks in a row are not finished]] | [[Drop the next item from the list above]] |
| [[ ]] | [[ ]] | [[ ]] |

Agreed by both of us on [[date]].
