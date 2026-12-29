# Week 1: the whole pipeline, before any code

Jan 4 to 10, about 12 hours each.

Most of this week is reading and talking. We go through all 12 steps of the [study notes](../study/README.md) in two sittings of two to three hours, then decide what this project should show. The only code is the ratings loader.

At some point in the week we also take 45 minutes for the [discussion topic](../discussions/week1.md): does this shop need a recommender at all, or would better search do more?

## To decide

These go into the [decision log](../project/02_decision_log.md) as D-001 to D-003:

- the main metric
- the dates that split the data into training, validation and test
- what we show in public, given that the dataset has no licence

## Work

**Recommender, 2 h.** [Exercise 0-1](../docs/0-1_ratings.md): load the ratings and check them. Two functions in [`ratings.py`](../src/gamerec/ratings.py). The numbers go into [`notes/01_data.md`](../notes/01_data.md).

**AI tools, 3 h.** Draft the requirements in [`project/01_goals.md`](../project/01_goals.md). Each of us writes down five things a customer might ask for, without showing the other. All ten then become requirements we can test.

**Together, 1.5 h.** Finish the goal page and fill in the first three decisions.

```bash
python scripts/course.py check 1

# invented shop
python scripts/make_sample_data.py
GAMEREC_HOME=sample python scripts/prepare_data.py

# real data
bash scripts/download_data.sh --ratings-only    # a few MB, enough for now
bash scripts/download_data.sh                   # everything, about 1 GB
python scripts/prepare_data.py
```

Try the real download on the first day. Nobody has run it yet.

## Review

- Recommender reads the requirements. Anything that can't be answered with yes or no needs rewriting.
- AI tools runs `python scripts/course.py check 0-1`, picks one user and counts their rows in the file by hand. The loader should give the same number.

## Done when

- [ ] `python scripts/course.py check 1` passes
- [ ] we can both draw the path from raw data to the ten products on screen, without notes
- [ ] we can both explain the other's part
- [ ] the goal page and D-001 to D-003 are filled in
- [ ] `notes/01_data.md` says whether we trust the ratings
- [ ] the week is in the [weekly record](../project/06_weekly_record.md)

Interview question to practise: what would you check before agreeing to build a recommender for a shop?

[All weeks](README.md) · [Week 2](week2.md)
