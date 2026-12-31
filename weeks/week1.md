# Week 1: how does a recommender work?

*Jan 4 to 10, about 12 hours each*

We won't write much code this week. Before we build anything, we want to walk through the whole pipeline once—from raw ratings to the ten products on screen—and agree on what this project is supposed to show.

At a high level, a recommender is not complicated. You collect what people did, narrow thousands of products down to a hundred or so, put the best ones on top, return them quickly, and check whether it helped. The hard part is all the choices along the way: what counts as "liked"? What do you show someone who's new? How do you know it got better? Our [study notes](../study/README.md) walk through this in 12 steps, with the options for each one. We read them in two sittings of two to three hours and discuss each step before moving on.

After that, we spend 45 minutes on the first [discussion](../discussions/week1.md), which asks whether the shop needs a recommender in the first place. Maybe better search would do more.

We aren't looking at how individual models work yet. ALS comes in week 3 and the neural model in week 5.

## What we need to decide

By Sunday, we need a main metric, the dates that split the data into training, validation, and test, and an answer to what we can show publicly since the dataset has no license. They go into the [decision log](../project/02_decision_log.md) as D-001, D-002, and D-003. The study notes and the discussion cover all three.

## What we build

The recommender side does [exercise 0-1](../docs/0-1_ratings.md) (2 h): loading the ratings and checking whether they make sense. It's two functions in [`ratings.py`](../src/gamerec/ratings.py), and the numbers go into [`notes/01_data.md`](../notes/01_data.md).

The AI side drafts the requirements in [`project/01_goals.md`](../project/01_goals.md) (3 h). For that, each of us writes down five things a customer might ask the assistant, without showing the other developer. Together, those ten become the requirements. Then we finish the goal page and the decisions together (1.5 h).

If you haven't set up your computer yet, do the [setup](../docs/working_together.md#setup) first. It creates the virtual environment that all commands in this course run in.

These are the commands:

```bash
python scripts/course.py check 1                # tests for this week

# made-up shop, no download
python scripts/make_sample_data.py
GAMEREC_HOME=sample python scripts/prepare_data.py

# real data
bash scripts/download_data.sh --ratings-only    # a few MB, enough for now
bash scripts/download_data.sh                   # everything, about 1 GB
python scripts/prepare_data.py
```

The first command fails right away, and it's supposed to. You'll see five failed tests and `NotImplementedError  # TODO 0-1.1` or `0-1.2`, because the two functions in `ratings.py` are still empty. Write `load_ratings` first and most of them pass; then implement `summarize_ratings`. The other weeks start the same way.

Try the real download on the first day. We've only used sample data so far, so if something is broken, we want to know early.

Once both parts are done, we swap. The recommender side reads the requirements and flags anything that can't be answered with yes or no. The AI side runs the tests, picks one user, and counts their ratings in the file by hand to verify that the loader returns the same number.

## Done when

- [ ] `python scripts/course.py check 1` passes
- [ ] we can both draw the path from raw data to the screen without notes
- [ ] we can both explain what the other developer did
- [ ] the goal page and D-001 to D-003 are filled in
- [ ] `notes/01_data.md` says whether we trust the ratings
- [ ] the week is in the [weekly record](../project/06_weekly_record.md)

Interview question to practice: what would you check before agreeing to build a recommender for a shop?

[All weeks](README.md) · [Week 2](week2.md)
