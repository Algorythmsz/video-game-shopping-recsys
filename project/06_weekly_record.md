# Weekly record

At the end of each week, we spend ten minutes on this page. Each of us reviews the other developer's work, and we complete the shared parts together.

"Passed" needs evidence—a number, a link, or a command. If we didn't check something, we write "not verified"; that's fine. If we missed something, we write "failed" with a one-line explanation, even if we chose to skip it.

## Week 1: how does a recommender work?

| | Result | Evidence |
|---|---|---|
| We can both draw the path from raw data to the screen without notes | | |
| The goals page and D-001 through D-003 are filled in | | |
| `notes/01_data.md` says whether we trust the ratings | | |

Can the recommender side explain the AI part? ___ And the other way around? ___

## Week 2: how do we know a recommendation is good?

| | Result | Evidence |
|---|---|---|
| Two runs produce identical numbers | | |
| A test fails if any record from the test period appears in the training data | | |
| Users with few ratings have their own row in `notes/02_baseline.md` | | |
| The data page names three things that could mislead us later | | |

Can the recommender side explain the AI part? ___ And the other way around? ___

## Week 3: a first model, and an API around it

| | Result | Evidence |
|---|---|---|
| The API returns 10 products for a known user and popular ones for an unknown user | | |
| ALS and the popularity list are in one table, with a 95% confidence interval | | |
| The tools find a product by keyword and return its details and reviews | | |

Can the recommender side explain the AI part? ___ And the other way around? ___

## Week 4: deploying it

| | Result | Evidence |
|---|---|---|
| The API works on a phone on the same Wi-Fi network and only returns product ID, name, and score | | |
| Each of us has deployed alone and rolled back once | | |
| The API recovered automatically after a crash | | |
| `project/03_speed_and_cost.md` is filled in | | |

Can the recommender side explain the AI part? ___ And the other way around? ___

## Week 5: a neural model, and searching the reviews

| | Result | Evidence |
|---|---|---|
| Recall@100 for every model is in one table, on the same users, with new products in their own column | | |
| The service uses the better list, and the decision log explains why | | |
| Review search is compared three ways: keyword, vector, and both | | |

Can the recommender side explain the AI part? ___ And the other way around? ___

## Week 6: from what people bought to why they liked it

| | Result | Evidence |
|---|---|---|
| A table shows whether the ranking model beats the order it started from | | |
| Every line of a taste text has a review behind it | | |
| A product invented by the LLM never enters the list | | |
| The A/B test plan is written | | |
| PostgreSQL and the file return the same lists, and `notes/06_database.md` says which one we'd use | | |

Can the recommender side explain the AI part? ___ And the other way around? ___

## Week 7: is the agent worth it?

| | Result | Evidence |
|---|---|---|
| One table shows all four versions with 95% confidence intervals, response time, and cost | | |
| It also reports how often the hidden product was among the 20 at all | | |
| The thresholds were committed before seeing the results | | |
| When the LLM is down, we fall back to the ranking model's order | | |

Can the recommender side explain the AI part? ___ And the other way around? ___

## Week 8: the assistant, the report, and the demo

| | Result | Evidence |
|---|---|---|
| No nonexistent product is ever recommended | | |
| No taste is saved unless the customer said yes | | |
| The assistant runs behind a login | | |
| Someone else got the project running in ten minutes using only the README | | |
| Every AI feature has a verdict backed by a number | | |

Can the recommender side explain the AI part? ___ And the other way around? ___
