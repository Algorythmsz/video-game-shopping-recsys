# `gamerec/ai`: from taste text to shopping assistant

This folder reads reviews, reorders the 20 candidates of the recommender and answers requests in words. Start with [docs/ai_overview.md](../../../docs/ai_overview.md). It says who builds what, and what to use while the other part is not ready.

## How the files fit together

```mermaid
flowchart LR
  subgraph R[Recommender part]
    C[20 candidates per customer]
  end
  V[Reviews] --> T[taste.py<br>taste text, made in advance]
  V --> S[review_search.py]
  P[Products] --> L[lookup.py]
  P --> E[embedding.py]
  T --> O1[reorder_embedding.py<br>no LLM call]
  E --> O1
  T --> O2[reorder_llm.py<br>one LLM call]
  L --> O2
  T --> O3[agent.py<br>looks up reviews]
  S --> O3
  C --> O1 & O2 & O3
  C --> K[compare.py<br>four-way table]
  O1 & O2 & O3 --> K
  K --> D[report.py<br>adopt or hold]
  A[assistant.py] --> F[filters.py] --> A
  O1 & O2 --> A
  S --> A
  A --> Q[self_check.py] --> W[web.py<br>chat page with login]
```

## Files

"Written by" says who fills in the blanks. "Provided" means there is nothing to fill in.

| File | What it does | Takes in | Gives out | Written by | Tests in `tests/ai/` |
|---|---|---|---|---|---|
| [`formats.py`](formats.py) | The shared data shapes, reading and writing them, checks on the hand-over | Parquet, npz and jsonl files | `Product`, `Review`, `EvalCase`, `TasteProfile`, `Ordering` | Provided | `test_ai_formats.py` |
| [`lookup.py`](lookup.py) | Product facts, title search, which reviews may be read | Products, reviews, a time limit | Facts, product ids, reviews | AI tools, 7-6 | `test_7_6_lookup.py` |
| [`embedding.py`](embedding.py) | Texts to vectors, nearest products | Texts | Vectors of length 1 | AI tools, 7-1 | `test_7_1_embedding.py` |
| [`review_search.py`](review_search.py) | BM25, vector search and both together | A question, product ids | The best reviews | AI tools, 7-2 | `test_7_2_review_search.py` |
| [`taste.py`](taste.py) | Chooses the customers, summarises their reviews as tastes with quotes, checks the quotes, counts the cost | One customer's reviews | `TasteProfile` | AI tools, 7-3 and 7-4 | `test_7_3_taste.py`, `test_7_4_taste_run.py` |
| [`reorder_embedding.py`](reorder_embedding.py) | Reordering 1: closeness to the tastes | Tastes, 20 candidates, vectors | `Ordering` | Recommender, 7-10 | `test_7_10_reorder_embedding.py` |
| [`reorder_llm.py`](reorder_llm.py) | Reordering 2: one LLM call, and the repair of its list | Tastes, 20 candidates | `Ordering` | AI tools, 7-11 | `test_7_11_reorder_llm.py` |
| [`agent.py`](agent.py) | The agent loop, and reordering 3 with review lookups | Tastes, 20 candidates, a search | `Ordering` | Together, 7-7 | `test_7_7_agent.py` |
| [`compare.py`](compare.py) | Compares the four orderings, measures two biases | `Ordering` lists, eval cases | Two tables | Together, 7-5 | `test_7_5_compare.py` |
| [`filters.py`](filters.py) | Price and console conditions | Product ids, `Conditions` | Matching ids, number of unknown ones | AI tools, 7-12 | `test_7_12_filters.py` |
| [`self_check.py`](self_check.py) | Finds invented products, prices and quotes | The planned answer | A list of problems | Recommender, S-1 | `test_s_1_self_check.py` |
| [`assistant.py`](assistant.py) | The shopping assistant with four tools | A request in words | Text, at most 3 products | Together, 7-13 | `test_7_13_assistant.py` |
| [`requests30.py`](requests30.py) | Scores the 30 requests, compares two graders | Answers, grades | Scores, agreement | AI tools, 7-8 | `test_7_8_requests.py` |
| [`report.py`](report.py) | Turns the table into a verdict, makes the blind grading sheet | A table row, your limits | Verdict, sheet and key | Together, 7-9 | `test_7_9_report.py` |
| [`llm.py`](llm.py) | The only file that calls Claude. Counts tokens and money | Prompt | Reply | Provided | `test_ai_formats.py` |
| [`fake_llm.py`](fake_llm.py) | Matches words, so that scripts run without a key. Its results mean nothing | Prompt | Reply | Provided | used by the scripts |
| [`web.py`](web.py) | A small chat page behind a login | `APP_USER`, `APP_PASSWORD` | A web page | Provided | `test_7_13_assistant.py` |

`tests/ai/ai_fakes.py` holds the invented products and a scripted LLM. No test calls a real LLM.

## Scripts

| Script | What it does |
|---|---|
| [`ai_embed.py`](../../../scripts/ai_embed.py) | Products or reviews to vectors |
| [`ai_similar.py`](../../../scripts/ai_similar.py) | Products closest to a text |
| [`ai_search_reviews.py`](../../../scripts/ai_search_reviews.py) | Compares the three kinds of review search |
| [`ai_tastes.py`](../../../scripts/ai_tastes.py) | Makes taste texts, shows them with their quotes, prints the cost |
| [`ai_compare.py`](../../../scripts/ai_compare.py) | Runs the orderings, prints the table, writes the grading sheet |
| [`ai_assistant.py`](../../../scripts/ai_assistant.py) | Chat, 30 requests, chat page |
| [`ai_common.py`](../../../scripts/ai_common.py) | Paths and loading shared by the others |

## What must not go into Git

Reviews, product files, taste texts, answers and grading sheets. They contain text from the dataset, which has no stated licence. The API key and the login do not go in either.

[← All code](../README.md)
