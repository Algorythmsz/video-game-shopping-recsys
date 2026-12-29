# Week 5. Deep learning, embeddings and review search

**Feb 1 to Feb 7** · Recommender developer about 12.5 h · AI tools developer about 10.5 h

**By the end of this week:** A neural model can recommend products nobody has rated yet, and reviews can be searched by words and by meaning.

ALS knows products only by their ratings. Descriptions and pictures give new products a chance.

## 1. Study and decide

**In plain words:** The Two-Tower model turns the user and the product into two vectors. A good match gives a high score. The products of the other users in the same batch serve as wrong answers.

- **Read:** Steps 4, 5 and 8 of the [study guide](../study/README.md), and [Embeddings explained](../docs/embeddings.md)
- **Discuss, 45 minutes:** [How does a brand-new game get recommended?](../discussions/week5.md)
- **Decide before you build:**
  - At most three experiments, chosen before the first result
  - What makes you switch the service to the new list

## 2. Build

Install what is new this week:

```bash
pip install -r requirements-models.txt -c constraints.txt
```

| Who | Exercise | You write | Time |
|---|---|---|---|
| **Recommender** | [2-1. Two-Tower model](../docs/2-1_two_tower.md) | [`two_tower.py`](../src/gamerec/two_tower.py) (4 blanks) | 7 h |
| **Recommender** | [3-6. Switch the service to the better list](../docs/3-6_switch_the_service.md) | [`05_candidates.md`](../notes/05_candidates.md) | 1 h |
| **AI tools** | [2-9. Pictures of products](../docs/2-9_images.md) | [`images.py`](../src/gamerec/images.py) (2 blanks) | 2 h |
| **AI tools** | [7-2. Review search](../docs/ai_7-2_review_search.md) | [`review_search.py`](../src/gamerec/ai/review_search.py) (3 blanks) | 4 h |

Each blank is a line `raise NotImplementedError  # TODO …`. Replace it with your code, then run the tests:

```bash
python scripts/course.py check 5        # the whole week
python scripts/course.py check 2-1      # one exercise
```

**Then use it on the data:**

```bash
python scripts/train_two_tower.py --content none
python scripts/train_two_tower.py --content text                # needs exercise 7-1
python scripts/embed_images.py --max-products 5000
python scripts/train_two_tower.py --content text+image
python scripts/compare_candidates.py als two_tower_text
python scripts/ai_embed.py reviews --questions evals/ai/review_questions.jsonl
python scripts/ai_search_reviews.py --show
python scripts/ai_search_reviews.py
```

Put `GAMEREC_HOME=sample` in front of a Python command to try it on the invented shop first.

**Write down what you found:** [`05_candidates.md`](../notes/05_candidates.md), [`search_and_embeddings.md`](../notes/ai/search_and_embeddings.md). Each table says which command gives the number.

## 3. Check each other

Read and approve the other’s pull request. [How to do it](../docs/working_together.md) takes five minutes to read.

**The recommender developer checks:**

- [ ] Search the reviews for “fun with a friend on one screen”. Read the first ten results. How many fit?

**The AI tools developer checks:**

- [ ] Are all models scored on the same users? Find the line that makes sure.
- [ ] Look at the row with only new products. Does the text help there?

## 4. Done when

- [ ] `python scripts/course.py check 5` passes.
- [ ] Recall@100 of every model stands in one table, on the same users, with new products in their own column.
- [ ] The service uses the better list. If the new one is worse, the old one stays, and the decision log says why.
- [ ] Review search is compared: words, meaning, and both.
- [ ] Each of you explained **the other’s** part in five minutes.
- [ ] The week is recorded in [`06_weekly_record.md`](../project/06_weekly_record.md).

**Interview question:** How did you choose the wrong answers for training, and what did pictures add?

---

[← Week 4](week4.md) · [All weeks](README.md) · [Week 6 →](week6.md)
