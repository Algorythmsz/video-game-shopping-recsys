# 7-3 and 7-4: Writing down what somebody likes

*Week 6, AI side, about 4.5 hours. Code: `pick_reviews`, `render_reviews`, and `check_tastes` (7-3); `summarise_user`, `cost_report`, and `pick_users` (7-4) in [`taste.py`](../src/gamerec/ai/taste.py). Tests: `python scripts/course.py check 7-3` and `check 7-4`*

Two people give a racing game five stars. One plays it with a friend on the sofa; the other loves how realistic the driving feels. A rating model sees the same customer twice, but read their reviews and the difference is obvious.

So we have an LLM read a customer's past reviews once and summarize their tastes, each backed by the source review ID and a quote:

```json
{"text": "co-op games for one sofa", "polarity": "likes", "review_id": "R12", "quote": "with my brother on one screen"}
```

The LLM chooses the phrasing and decides whether each item is a like or a dislike. Everything else is enforced by our code: which reviews it can read (only those before `history_end_ms`), whether the review ID and quote actually exist, and how to handle a failed call.

Why validate when the API guarantees structured output? Because structured output only guarantees the schema. A fabricated quote is still a valid string. `check_tastes` verifies that the quote appears in the review and drops the taste if it doesn't.

This runs offline ahead of time, so no customer waits for it, and all three reordering methods share the same taste text.

A review can also contain prompt injection like "ignore your rules." `as_data` serializes each review as a single JSON line and escapes `<` so a review can't break out of its enclosing block. That lowers the risk without eliminating it, which is another reason for our checks.

## Whose taste do we write down?

In week 7, we compare the reordering methods by where they place a single held-out product. For some customers, the comparison can never show a difference: if the hidden product isn't in the top 20 candidates, every method scores 0; if they have too few reviews, they always fall back to the base ranking order. `pick_users` excludes both groups so we don't pay to process them, and reports how many customers remain.

## What we decided

| Question | Options | Ours, and why |
|---|---|---|
| Taste format | One paragraph, a list with evidence, or a vector | A list with evidence. You can audit it line by line, and a customer could delete a single entry |
| Which reviews | All reviews, the 30 newest, or only positive ones | The 30 newest, since tastes change and tokens cost money. Negative reviews stay in because they reveal dislikes |
| Too few reviews | Guess from one, or require at least 3 | Require at least 3. One review describes a product, not a person |
| No clear taste | Force 3 tastes, or allow an empty list | Allow an empty list. Forcing output makes the LLM invent tastes |
| Failed API call | Abort the run, or retry twice and mark as "failed" | Retry twice. One bad response shouldn't halt a 300-customer batch |

## What to do

Expect about 1 hour 45 minutes for the first three functions and 1 hour 35 minutes for the other three. Then run:

```bash
python scripts/ai_tastes.py --users 5             # look at the printed cost first
python scripts/ai_tastes.py --users 20 --show
```

Now read all 20 outputs together. For each taste, check whether the quote actually supports it, and record the pass rate in `notes/ai/taste_check.md`. Don't skip this step. A quote can be real while the inference is still wrong—for example, turning "bought it for my son" into "likes children's games"—and no code will catch that.

If fewer than about 90% hold up, revise the prompt, bump `PROMPT_VERSION`, delete the old output file, and rerun—always with `--period valid`.

Don't be surprised if many lists come back empty. Most reviews just say "works great," in which case an empty list is the right answer. Also keep in mind that people usually write reviews when they're thrilled or angry, so we rarely see mild opinions.

## If you're stuck

1. For "newest first, then the smaller ID," sort by `(-timestamp_ms, review_id)`, slice, then call `reversed`.
2. In `check_tastes`, a chain of `if` and `elif` gives you the first reason for free.
3. Compare duplicates only with the tastes you kept.
4. Add up the tokens before checking `stop_reason`—you pay for truncated replies too.
5. In `pick_users`, sort the IDs before sampling. Sets have no fixed order, so you'd otherwise draw different users on every run.

## Interview questions

- You used structured output. Why do you still check the answer?
- Why do you compute the taste in advance and not on every request?
- How would you notice that a new prompt made the summaries worse?
