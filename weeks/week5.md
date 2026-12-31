# Week 5: a neural model, and searching the reviews

*Feb 1 to 7, about 12.5 hours for the recommender side and 10.5 for the AI side*

ALS only knows a product through its ratings. A game that came out last week has none, so ALS will never suggest it. This week we try to fix that with a model that also looks at the description and product image.

It's called Two-Tower because it has two halves: one turns the user into a vector, and the other turns the product into a vector. If they point in a similar direction, that's a match. To train it, you need negative examples too, and there's a neat trick for that: for each user in a batch, all the other users' products count as wrong answers.

It may not beat ALS. That happens, especially on a dataset this size. In that case, the old lists stay in the service and we document why.

On the AI side, we build review search, which the agent will need in week 7. You can search by exact words (BM25) or by meaning (embeddings), and we compare both.

Read steps 4, 5, and 8 of the [study notes](../study/README.md) and the rest of [embeddings](../docs/embeddings.md), including the part on CLIP and SigLIP. The [discussion](../discussions/week5.md) is about how a brand-new game gets recommended.

## What we need to decide

Which experiments do we run? Three at most, and we pick them before seeing the first result. We also need to agree on what has to happen before the service switches to the new list.

## What we build

```bash
uv pip install -r requirements-models.txt -c constraints.txt
```

| | Exercise | File | Time |
|---|---|---|---|
| Recommender | [2-1 Two-Tower](../docs/2-1_two_tower.md) | [`two_tower.py`](../src/gamerec/two_tower.py) | 7 h |
| Recommender | [3-6 Switch the service](../docs/3-6_switch_the_service.md) | no code | 1 h |
| AI tools | [2-9 Product images](../docs/2-9_images.md) | [`images.py`](../src/gamerec/images.py) | 2 h |
| AI tools | [7-2 Review search](../docs/ai_7-2_review_search.md) | [`review_search.py`](../src/gamerec/ai/review_search.py) | 4 h |

```bash
python scripts/course.py check 5

python scripts/train_two_tower.py --content none
python scripts/train_two_tower.py --content text                # needs 7-1
python scripts/embed_images.py --max-products 5000
python scripts/train_two_tower.py --content text+image
python scripts/compare_candidates.py als two_tower_text

python scripts/ai_embed.py reviews --questions evals/ai/review_questions.jsonl    # you write this file in 7-2
python scripts/ai_search_reviews.py --show
python scripts/ai_search_reviews.py
```

If we fall behind, the images are the first thing to cut. Two-Tower runs fine with text only. The results go into [`notes/05_candidates.md`](../notes/05_candidates.md) and [`notes/ai/search_and_embeddings.md`](../notes/ai/search_and_embeddings.md).

For the review, the recommender side searches for "fun with a friend on one screen", reads the first ten results, and counts how many actually fit. The AI side finds the line that guarantees all models are scored on the same users and checks whether text helps in the new-products-only column.

## Done when

- [ ] `python scripts/course.py check 5` passes
- [ ] Recall@100 of every model is in one table, on the same users, with new products in their own column
- [ ] the service uses the better list, and the decision log says why
- [ ] review search is compared three ways: words, meaning, both
- [ ] we can both explain what the other developer did
- [ ] the week is in the [weekly record](../project/06_weekly_record.md)

Interview question: how did you choose the negative examples for training, and what did the images add?

[Week 4](week4.md) · [All weeks](README.md) · [Week 6](week6.md)
