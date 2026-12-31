# Weekly record

At the end of every week we take ten minutes for this page. Each of us marks the other one's work, and we do the shared parts together.

"Passed" needs something to back it up, like a number, a link or a command. If we didn't check something, we write "not verified", that's fine. If we missed something, we write "failed" and one line about why, even if we meant to skip it.

## Week 1: how does a recommender work?

| | Result | Evidence |
|---|---|---|
| We can both draw the path from raw data to the screen without notes | | |
| The goal page and D-001 to D-003 are filled in | | |
| `notes/01_data.md` says whether we trust the ratings | | |

Can the recommender side explain the AI part? ___ And the other way round? ___

## Week 2: how do we know a recommendation is good?

| | Result | Evidence |
|---|---|---|
| Two runs give the same numbers | | |
| A test fails if anything from the test period is in the training data | | |
| Users with few ratings have their own row in `notes/02_baseline.md` | | |
| The data page names three things that could mislead us later | | |

Can the recommender side explain the AI part? ___ And the other way round? ___

## Week 3: a first model, and an API around it

| | Result | Evidence |
|---|---|---|
| The API returns 10 products for a known user and popular ones for an unknown user | | |
| ALS and the popular list are in one table, with a 95% interval | | |
| The tools find a product by words and return its facts and reviews | | |

Can the recommender side explain the AI part? ___ And the other way round? ___

## Week 4: putting it online

| | Result | Evidence |
|---|---|---|
| The public URL works on a phone and only shows product number, name and score | | |
| Each of us has deployed alone and rolled back once | | |
| On Kubernetes, the API kept answering while one copy was stopped | | |
| `project/03_speed_and_cost.md` is filled in | | |

Can the recommender side explain the AI part? ___ And the other way round? ___

## Week 5: a neural model, and searching the reviews

| | Result | Evidence |
|---|---|---|
| Recall@100 of every model is in one table, on the same users, with new products in their own column | | |
| The service uses the better list, and the decision log says why | | |
| Review search is compared three ways: words, meaning, both | | |

Can the recommender side explain the AI part? ___ And the other way round? ___

## Week 6: from what people bought to why they liked it

| | Result | Evidence |
|---|---|---|
| A table shows whether the ranking model beats the order it started from | | |
| Every line of a taste text has a review behind it | | |
| A product the LLM made up never gets into the list | | |
| The A/B test page is written | | |
| PostgreSQL and the file return the same lists, and `notes/06_database.md` says which one we'd use | | |

Can the recommender side explain the AI part? ___ And the other way round? ___

## Week 7: is the agent worth it?

| | Result | Evidence |
|---|---|---|
| One table shows all four versions with 95% intervals, response time and cost | | |
| It also says how often the hidden product was among the 20 at all | | |
| The limits were committed before the results | | |
| When the LLM is down, we get the ranking model's order | | |

Can the recommender side explain the AI part? ___ And the other way round? ___

## Week 8: the assistant, the report and the demo

| | Result | Evidence |
|---|---|---|
| No product is recommended that doesn't exist | | |
| No taste is saved unless the customer said yes | | |
| The assistant runs behind a login | | |
| Someone else got the project running in ten minutes with only the README | | |
| Every AI feature has a verdict with a number behind it | | |

Can the recommender side explain the AI part? ___ And the other way round? ___
