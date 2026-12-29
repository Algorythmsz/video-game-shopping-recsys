# Week 1. Understand the whole path first

**Jan 4 to Jan 10** · Recommender developer about 12 h · AI tools developer about 12 h

**By the end of this week:** You can both explain how a recommender works from raw data to the screen, and you have agreed what this project will prove.

Most decisions about a recommender are business decisions before they are technical ones. Making them first saves you from building the wrong thing well.

## 1. Study and decide

**In plain words:** A recommender is a chain. Collect what people did, narrow 26,000 products to a hundred, put the best first, answer in time, and check that it helped.

- **Read:** All 12 steps, in two meetings of two to three hours. Start with the [study guide](../study/README.md)
- **Discuss, 45 minutes:** [Does the shop need a recommender at all?](../discussions/week1.md)
- **Decide before you build:**
  - The goal and one main metric
  - The dates that split the data, the same for everybody
  - What may be public, because the dataset states no licence

## 2. Build

| Who | Exercise | You write | Time |
|---|---|---|---|
| **Recommender** | [0-1. Load the ratings and check them](../docs/0-1_ratings.md) | [`ratings.py`](../src/gamerec/ratings.py) (2 blanks) | 2 h |
| **AI tools** | Write the draft requirements. Each of you writes five requests a customer might make, without showing them. Turn all ten into requirements that can be tested. | [`01_goals.md`](../project/01_goals.md) | 3 h |
| **Together** | Agree on the goal, the metric and the first decisions. Fill in the goal page and the first three rows of the decision log. | [`02_decision_log.md`](../project/02_decision_log.md) | 1.5 h |

Each blank is a line `raise NotImplementedError  # TODO …`. Replace it with your code, then run the tests:

```bash
python scripts/course.py check 1        # the whole week
python scripts/course.py check 0-1      # one exercise
```

**Then use it on the data:**

```bash
python scripts/make_sample_data.py                       # an invented shop, to try things out
GAMEREC_HOME=sample python scripts/prepare_data.py
bash scripts/download_data.sh --ratings-only              # the real ratings, a few MB
bash scripts/download_data.sh                             # reviews and products too, about 1 GB
python scripts/prepare_data.py
```

Put `GAMEREC_HOME=sample` in front of a Python command to try it on the invented shop first.

**Write down what you found:** [`01_data.md`](../notes/01_data.md). Each table says which command gives the number.

## 3. Check each other

Read and approve the other’s pull request. [How to do it](../docs/working_together.md) takes five minutes to read.

**The recommender developer checks:**

- [ ] Read the draft requirements. Can every one be tested with a yes or no?

**The AI tools developer checks:**

- [ ] Run `python scripts/course.py check 0-1`.
- [ ] Pick one user in the ratings file and count the rows by hand. Does the loader return the same number?

## 4. Done when

- [ ] `python scripts/course.py check 1` passes.
- [ ] Both of you can draw the path from data to recommendation without notes.
- [ ] The goal page and D-001 to D-003 are agreed.
- [ ] `notes/01_data.md` says whether the ratings can be trusted.
- [ ] Each of you explained **the other’s** part in five minutes.
- [ ] The week is recorded in [`06_weekly_record.md`](../project/06_weekly_record.md).

**Interview question:** What would you check before you agree to build a recommender for a shop?

---

[All weeks](README.md) · [Week 2 →](week2.md)
