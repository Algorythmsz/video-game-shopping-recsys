# The AI part

The recommender knows what people bought, but it has no idea why they liked it. In this part we read the reasons out of the reviews, use them to reorder the 20 candidates, and then measure whether that was worth the money and the waiting.

The recommender cuts 26,000 products down to 20. If a good product doesn't make it into the 20, nothing in this part can fix that. If it's in there but too far down, that's our job.

We keep saying "taste text". That's a short list of what a customer likes and dislikes, which an LLM writes once from their old reviews and we store. It isn't an agent. The only agents here are reordering 3 and the assistant, because there the LLM decides for itself what to look at next.

## Four ways to order the 20

| | What happens | LLM calls per customer |
|---|---|---|
| Ranking | We keep the order of the ranking model | 0 |
| Reordering 1 | Sort by how close the product vector is to the taste vectors | 0, the taste text already exists |
| Reordering 2 | One LLM call reads the tastes and all 20 products | 1 |
| Reordering 3 | An agent looks up reviews before it decides | about 2 to 6 |

Every row costs more than the one above it, so that's what we compare it with. If the agent beats the ranking but a single call does just as well, we don't need the agent.

## The exercises

| Week | Exercise | Who | Hours |
|---|---|---|---|
| 3 | [7-1 Text embeddings](ai_7-1_text_embeddings.md) | AI | 3 |
| 3 | [7-6 Product tools](ai_7-6_product_tools.md) | AI | 4 |
| 5 | [7-2 Review search](ai_7-2_review_search.md) | AI | 4 |
| 6 | [7-3 and 7-4 Taste text](ai_7-3_taste_text.md) | AI | 4.5 |
| 6 | [7-10 Reordering 1](ai_7-10_reorder_embedding.md) | Recommender | 1 |
| 6 | [7-11 Reordering 2](ai_7-11_reorder_one_call.md) | AI | 2.5 |
| 7 | [7-7 Reordering 3, the agent](ai_7-7_agent.md) | Together | 3.5 |
| 7 | [7-5 Four-way comparison](ai_7-5_comparison.md) | Together | 2 |
| 7 | [7-12 Price and console filters](ai_7-12_filters.md) | AI | 2 |
| 8 | [S-1 Self-check](ai_s-1_self_check.md) | Recommender | 1.5 |
| 8 | [7-13 Shopping assistant](ai_7-13_assistant.md) | Together | 3 |
| 8 | [7-8 Mistake tests with 30 requests](ai_7-8_mistake_tests.md) | AI | 2 |
| 8 | [7-9 Report](ai_7-9_report.md) | Together | 3 |

For the shared ones, one of us types, the other reads along, and we swap at every TODO.

## If something isn't ready yet

You never have to wait for the other side.

| You need | Use this for now |
|---|---|
| Products, reviews, the 20 candidates | Put `GAMEREC_HOME=sample` in front of any command. It's made-up data in the same format |
| The embedding model | `python scripts/ai_embed.py products --hash` just counts words |
| An LLM key, or you don't want to pay | `--fake` in the scripts. The tests never call an LLM anyway |
| The taste text for 7-10 | The tests bring their own |
| The deployed API for 7-13 | Leave out `--api` and the assistant reads the saved candidates |

Whatever numbers come out of `--hash`, `--fake` or the sample data, they only show that the code runs.

## Keeping it fair

It's surprisingly easy to make the AI look good by accident, so there are a few rules.

The ranking model and the taste text both stop at `history_end_ms`, so both know the same things. The agent can't read reviews written at or after the moment the customer reviewed the hidden product (`visible_reviews` in 7-6 takes care of that). We also leave out `average_rating`, `rating_number`, `bought_together` and `helpful_vote`. They were collected in 2023, and an LLM that sees them basically gets told what became popular later.

Tune on `--period valid`, run `--period test` once. If you change a prompt after looking at the test result, it isn't a test anymore.

It's quite possible that we find no difference. Many customers have few reviews, and even large services report small gains from taste text. That's a fine result as long as we can explain what we measured.

## Key and cost

```bash
uv pip install -r requirements-ai.txt -c constraints.txt
export ANTHROPIC_API_KEY=...        # never commit it
export GAMEREC_LLM=claude-haiku-5-5 # the default
```

With the small default model we estimate about $0.0005 per customer for one call and $0.002 for the agent, so 300 customers should stay well under $1. We worked that out from assumed text lengths, so run 5 customers first, look at the printed cost and multiply. Stay with the small model until the comparison works. A bigger one changes cost and quality at the same time, so treat that as its own experiment.

Without `--fake`, the reviews go to the LLM provider. Don't send more than the script does, and keep reviews out of the repo, the issues and any screenshots.

## Not tested yet

All of this has only run on made-up data, with a fake LLM and word-count vectors. We haven't run it with a real LLM, the real E5 model or the real Amazon data. Expect to change prompts and settings in weeks 6 and 7.
