# The AI part: from taste text to shopping assistant

The recommender knows what people bought. It does not know why they liked it. This part reads the reasons in the reviews, uses them to reorder the 20 candidates, and then checks with numbers whether that was worth the money and the waiting time.

## Who does what

| | Recommender | AI part |
|---|---|---|
| Job | Cuts about 26,000 products to 20 | Reorders the 20 and gives reasons |
| Reads | Ratings, popularity, product vectors | Taste text, product descriptions, reviews |
| A good product is not among the 20 | Its problem | Cannot fix it |
| A good product is among the 20 but low | | Its problem |

The **taste text** is not an agent. An LLM reads a customer's old reviews once, in advance, and the result is stored. Only reordering 3 and the assistant are agents, because only there the LLM decides what to look at next.

## The four orderings you compare

| | What it does | LLM calls per customer |
|---|---|---|
| Ranking | The order of the ranking model. The line to beat | 0 |
| Reordering 1 | Sorts by how close product and taste vectors are | 0 (the taste text exists already) |
| Reordering 2 | One LLM call reads the tastes and all 20 products | 1 |
| Reordering 3 | An agent looks up reviews before it decides | about 2 to 6 |

Every step costs more than the one above, so every step is compared with the one above. "The agent beats the ranking" is not enough if a single call does the same.

## Exercises

| Week | Exercise | Owner | Hours |
|---|---|---|---|
| 3 | [7-1 Text embeddings](ai_7-1_text_embeddings.md) | AI tools | 3 |
| 3 | [7-6 Product tools](ai_7-6_product_tools.md) | AI tools | 4 |
| 5 | [7-2 Review search](ai_7-2_review_search.md) | AI tools | 4 |
| 6 | [7-3 and 7-4 Taste text](ai_7-3_taste_text.md) | AI tools | 4.5 |
| 6 | [7-10 Reordering 1](ai_7-10_reorder_embedding.md) | Recommender | 1 |
| 6 | [7-11 Reordering 2](ai_7-11_reorder_one_call.md) | AI tools | 2.5 |
| 7 | [7-7 Reordering 3, the agent](ai_7-7_agent.md) | **Together** | 3.5 |
| 7 | [7-5 Four-way comparison](ai_7-5_comparison.md) | **Together** | 2 |
| 7 | [7-12 Price and console filters](ai_7-12_filters.md) | AI tools | 2 |
| 8 | [S-1 Self-check](ai_s-1_self_check.md) | Recommender | 1.5 |
| 8 | [7-13 Shopping assistant](ai_7-13_assistant.md) | **Together** | 3 |
| 8 | [7-8 Mistake tests with 30 requests](ai_7-8_mistake_tests.md) | AI tools | 2 |
| 8 | [7-9 Report](ai_7-9_report.md) | **Together** | 3 |

"Together" means one types and the other reads along, and you swap at every TODO. Each file has one owner, so you never edit the same file at the same time.

## Work without waiting for each other

| You need | It is not ready | Use instead |
|---|---|---|
| Products, reviews, the 20 candidates | Weeks 2 to 6 | `GAMEREC_HOME=sample` in front of any command: invented data in the same format |
| The embedding model | No download yet | `python scripts/ai_embed.py products --hash` counts words |
| An LLM key | No key yet, or you want no cost | `--fake` in the scripts. The tests never call an LLM |
| The taste text (for 7-10) | 7-4 is unfinished | The tests bring their own tastes |
| The recommender API (for 7-13) | Not deployed | Without `--api` the assistant reads the saved candidates |

Results from `--hash`, `--fake` and the sample say nothing about quality. They only show that the code runs.

## Rules that keep the comparison honest

1. **Same information.** The ranking model and the taste text both stop at `history_end_ms`.
2. **The answer stays hidden.** The agent cannot read reviews written at or after the moment the customer reviewed the hidden product. This is `visible_reviews` in 7-6.
3. **Some columns are left out on purpose.** `average_rating`, `rating_number`, `bought_together` and `helpful_vote` were collected in 2023. An LLM that sees them is told what became popular later.
4. **Tune on `--period valid`, run `--period test` once.** If you change a prompt after seeing the test result, the test result is no longer a test.
5. **No difference is a result.** Many customers have few reviews, and large services report small gains from taste text. You pass if you can explain what you measured.

## Cost and key

```bash
pip install -r requirements-ai.txt
export ANTHROPIC_API_KEY=...        # never commit it
export GAMEREC_LLM=claude-haiku-5-5 # the default
```

Our estimate with the small default model is about $0.0005 per customer for one call and $0.002 for the agent, so 300 customers stay well under $1. This comes from assumed text lengths, not from a real run. Run 5 customers first, read the printed cost, then multiply. Stay with the small model until the comparison works. Change the model only as an experiment of its own, because it changes cost and quality at once.

Reviews are sent to the LLM provider when you run without `--fake`. Send only what the script sends, and never put reviews into the repository, an issue or a screenshot.

## What was not tested

The code was run on invented data with a fake LLM and word-count vectors. It was not run with a real LLM, the real E5 model or the real Amazon data. Expect to adjust prompts and settings in weeks 6 and 7.
