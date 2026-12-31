# AI modules

This subpackage handles review search, taste extraction, LLM-based reranking of the recommender's 20 candidates, and natural-language shopping requests. If you're new to this track, read the [AI overview](../../../docs/ai_overview.md) first—it also explains how to run everything independently when the recommender side isn't ready yet.

## How the modules connect

```mermaid
flowchart LR
  subgraph R["Recommender part"]
    C["20 candidates per customer"]
  end
  V["Reviews"] --> T["taste.py<br/>taste text, precomputed"]
  V --> S["review_search.py"]
  P["Products"] --> L["lookup.py"]
  P --> E["embedding.py"]
  T --> O1["reorder_embedding.py<br/>no LLM call"]
  E --> O1
  T --> O2["reorder_llm.py<br/>one LLM call"]
  L --> O2
  T --> O3["agent.py<br/>looks up reviews"]
  S --> O3
  C --> O1
  C --> O2
  C --> O3
  C --> K["compare.py<br/>four-way table"]
  O1 --> K
  O2 --> K
  O3 --> K
  K --> D["report.py<br/>adopt or hold"]
  A["assistant.py"] --> F["filters.py"]
  F --> A
  O1 --> A
  O2 --> A
  S --> A
  A --> Q["self_check.py"]
  Q --> W["web.py<br/>chat page with login"]
```

## Module reference

| File | Purpose | Inputs | Outputs | Owner | Tests in `tests/ai/` |
|---|---|---|---|---|---|
| [`formats.py`](formats.py) | Shared data classes, serialization, and schema validation | Parquet, NPZ, JSONL files | `Product`, `Review`, `EvalCase`, `TasteProfile`, `Ordering` | Given | `test_ai_formats.py` |
| [`lookup.py`](lookup.py) | Product lookup, title search, and timestamp-gated review access | Products, reviews, cutoff time | Product facts, IDs, visible reviews | AI tools, 7-6 | `test_7_6_lookup.py` |
| [`embedding.py`](embedding.py) | Text-to-vector encoding and nearest-neighbor product search | Text strings | Unit-normalized vectors | AI tools, 7-1 | `test_7_1_embedding.py` |
| [`review_search.py`](review_search.py) | BM25, dense vector, and hybrid review retrieval | Query, product IDs | Top matching reviews | AI tools, 7-2 | `test_7_2_review_search.py` |
| [`taste.py`](taste.py) | Selects users, extracts quote-backed tastes, verifies quotes, tracks cost | A user's past reviews | `TasteProfile` | AI tools, 7-3 & 7-4 | `test_7_3_taste.py`, `test_7_4_taste_run.py` |
| [`reorder_embedding.py`](reorder_embedding.py) | Reordering 1: cosine similarity to taste embeddings | Tastes, 20 candidates, vectors | `Ordering` | Recommender, 7-10 | `test_7_10_reorder_embedding.py` |
| [`reorder_llm.py`](reorder_llm.py) | Reordering 2: single LLM call plus output validation/repair | Tastes, 20 candidates | `Ordering` | AI tools, 7-11 | `test_7_11_reorder_llm.py` |
| [`agent.py`](agent.py) | Core tool-calling agent loop and Reordering 3 with review lookups | Tastes, 20 candidates, search | `Ordering` | Together, 7-7 | `test_7_7_agent.py` |
| [`compare.py`](compare.py) | Evaluates all four ranking methods and checks for position/popularity bias | `Ordering` lists, eval cases | Two comparison tables | Together, 7-5 | `test_7_5_compare.py` |
| [`filters.py`](filters.py) | Deterministic price and console filtering | Product IDs, `Conditions` | Matching IDs, unknown count | AI tools, 7-12 | `test_7_12_filters.py` |
| [`self_check.py`](self_check.py) | Catches hallucinated products, wrong prices, and unverified quotes | Draft response | List of issues | Recommender, S-1 | `test_s_1_self_check.py` |
| [`assistant.py`](assistant.py) | Natural-language shopping assistant with four tools | User request | Reply text + up to 3 products | Together, 7-13 | `test_7_13_assistant.py` |
| [`requests30.py`](requests30.py) | Scores the 30 eval requests and measures inter-rater agreement | Replies, grades | Summary scores, agreement | AI tools, 7-8 | `test_7_8_requests.py` |
| [`report.py`](report.py) | Applies decision thresholds to produce a verdict; generates blind grading sheet | Comparison row, thresholds | Verdict, grading sheet & key | Together, 7-9 | `test_7_9_report.py` |
| [`llm.py`](llm.py) | Sole module that calls the Claude API; tracks token usage and USD cost | Prompt | Response | Given | `test_ai_formats.py` |
| [`fake_llm.py`](fake_llm.py) | Deterministic keyword-matching stub for running scripts without an API key | Prompt | Response | Given | Used by scripts |
| [`web.py`](web.py) | Minimal login-gated chat UI for the shopping assistant | `APP_USER`, `APP_PASSWORD` | Web app | Given | `test_7_13_assistant.py` |

Unit tests run against synthetic products and a scripted mock LLM in `tests/ai/ai_fakes.py`—no test calls a real LLM API.

## Scripts

| Script | Purpose |
|---|---|
| [`ai_embed.py`](../../../scripts/ai_embed.py) | Encodes products or reviews into text embeddings |
| [`ai_similar.py`](../../../scripts/ai_similar.py) | Finds the products closest to a query string |
| [`ai_search_reviews.py`](../../../scripts/ai_search_reviews.py) | Compares BM25, vector, and hybrid review search |
| [`ai_tastes.py`](../../../scripts/ai_tastes.py) | Generates taste texts, inspects supporting quotes, and reports API cost |
| [`ai_compare.py`](../../../scripts/ai_compare.py) | Runs all four ranking methods, prints metrics, and writes the blind grading sheet |
| [`ai_assistant.py`](../../../scripts/ai_assistant.py) | Launches interactive chat, runs the 30 eval requests, or starts the web UI |
| [`ai_common.py`](../../../scripts/ai_common.py) | Shared path and artifact loading utilities |

## Keep out of Git

Reviews, product metadata, taste texts, assistant replies, and grading sheets all contain text from an unlicensed dataset. Never commit them, and keep API keys and login credentials out of version control as well.

[← All code](../README.md)
