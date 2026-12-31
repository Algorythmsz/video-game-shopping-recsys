# Week 6: from what people bought to why they liked it

*Feb 8 to 14, about 13.5 hours for the recommender side and 11.5 for the AI side*

So far, everything we've built relies on ratings, descriptions, and images. Now we get to the reviews.

An LLM reads a customer's past reviews once and summarizes what they like and dislike—something like "likes short co-op games, avoids horror." Every line has to cite the review it's based on; otherwise, it doesn't go in. LLMs are very good at sounding plausible, and a taste someone never actually had would skew every recommendation after it.

Before that can be useful, we need good candidates. A small ranking model takes the 100 products from last week and keeps the top 20.

Then come the first two ways to reorder those 20. The first turns the taste text into an embedding and sorts by similarity, with no LLM involved at query time. The second shows the LLM the taste text and the 20 products and asks for a new order.

The recommender side also puts the finished lists into PostgreSQL and switches between two models there. It's separate from the rest, so nothing waits for it.

This is also the first week that costs money for LLM calls. It should only be a few cents, but run five customers first and check the printed cost.

Read steps 6, 7, 10, and 12 of the [study notes](../study/README.md). The [discussion](../discussions/week6.md) is about what should be allowed in a taste text.

## What we need to decide

What do we allow in a taste text, and what do we leave out? What happens with users who only wrote one or two reviews? And how much are we willing to spend on LLM calls?

## What we build

The database exercise needs a new package and Docker:

```bash
uv pip install -r requirements-db.txt -c constraints.txt
docker compose -f deploy/postgres/compose.yaml up -d --wait
```

| | Exercise | File | Time |
|---|---|---|---|
| Recommender | [3-2 Ranking model](../docs/3-2_ranking.md) | [`ranker.py`](../src/gamerec/ranker.py) | 4 h |
| Recommender | [7-10 Reordering 1, by similarity](../docs/ai_7-10_reorder_embedding.md) | [`reorder_embedding.py`](../src/gamerec/ai/reorder_embedding.py) | 1 h |
| Recommender | [3-7 Lists in PostgreSQL](../docs/3-7_postgres.md) | [`database.py`](../src/gamerec/database.py) | 4 h |
| AI tools | [7-3 and 7-4 Taste text](../docs/ai_7-3_taste_text.md) | [`taste.py`](../src/gamerec/ai/taste.py) | 4.5 h |
| AI tools | [7-11 Reordering 2, one LLM call](../docs/ai_7-11_reorder_one_call.md) | [`reorder_llm.py`](../src/gamerec/ai/reorder_llm.py) | 2.5 h |
| Together | A/B test design, one page | [`04_ab_test_design.md`](../project/04_ab_test_design.md) | 1 h |

```bash
python scripts/course.py check 6

python scripts/rank_candidates.py --candidates two_tower_text
python scripts/rank_candidates.py --candidates two_tower_text --period test    # once
python scripts/export_recommendations.py ranker

python scripts/use_database.py lists
python scripts/use_database.py activate 1
python scripts/use_database.py time

python scripts/ai_tastes.py --users 5              # look at the cost before you go on
python scripts/ai_tastes.py --users 20 --show
python scripts/ai_compare.py run --method embedding --users 50
python scripts/ai_compare.py run --method one_call --users 5
```

We write the A/B test page now, before there's an AI result that could influence it. It's a plan for a shop with real customers. We won't run it.

If we fall behind, the database exercise is the first thing to cut this week. Results go into [`notes/06_ranking.md`](../notes/06_ranking.md), [`notes/06_database.md`](../notes/06_database.md), [`notes/ai/taste_check.md`](../notes/ai/taste_check.md), and [`notes/ai/comparison.md`](../notes/ai/comparison.md).

For the review, the recommender side reads ten taste texts alongside the reviews they came from and flags any claim the review doesn't support. They also verify that no review is newer than `history_end_ms`. The AI side checks the top three features the ranking model relies on, asks whether they make sense for a game shop, and runs Reordering 1 for five users to see if they agree with the order. They also switch the database to another model run and back.

## Done when

- [ ] `python scripts/course.py check 6` passes
- [ ] a table shows whether the ranking model beats the order it started from
- [ ] every line of a taste text has a review behind it
- [ ] a product the LLM invents never gets into the list
- [ ] the A/B test page is written
- [ ] PostgreSQL and the file return the same lists, and `notes/06_database.md` says which one we'd use
- [ ] we can both explain what the other developer did
- [ ] the week is in the [weekly record](../project/06_weekly_record.md)

Interview question: why does the LLM only get 20 candidates?

[Week 5](week5.md) · [All weeks](README.md) · [Week 7](week7.md)
