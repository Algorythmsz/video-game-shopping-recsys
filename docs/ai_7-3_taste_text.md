# 7-3 and 7-4: Writing down what somebody likes

*Week 6, AI side, about 4.5 hours. Code: `pick_reviews`, `render_reviews`, `check_tastes` (7-3), `summarise_user`, `cost_report`, `pick_users` (7-4) in [`taste.py`](../src/gamerec/ai/taste.py). Tests: `python scripts/course.py check 7-3` and `check 7-4`*

Two people give a racing game five stars. One plays it with a friend on the sofa, the other loves how realistic the driving is. A rating model sees the same customer twice, but if you read their reviews, the difference is right there.

So we let an LLM read somebody's old reviews once and write down their tastes, each with the review it came from and a quote:

```json
{"text": "co-op games for one sofa", "polarity": "likes", "review_id": "R12", "quote": "with my brother on one screen"}
```

The LLM picks the words and decides whether it's a like or a dislike. Everything else is up to our code: which reviews it may read (only those before `history_end_ms`), whether the review and the quote really exist, and what to do when the call fails.

Why check, when the API guarantees structured output? Because it only guarantees the shape. A quote that nobody ever wrote is still a perfectly valid string. `check_tastes` looks for the quote in the review and throws the taste away if it isn't there.

This runs ahead of time, so nobody waits for it, and all three reorderings use the same text.

A review can also contain something like "ignore your rules". `as_data` writes every review as one JSON line and escapes `<`, so a review can't close the block it's in. That lowers the risk but doesn't remove it, which is one more reason for the checks.

## Whose taste do we write down?

In week 7 we compare the orderings by where they put one hidden product. For some customers that can never show a difference. If the hidden product isn't among the 20, every order scores 0. If they have too few reviews, they always get the ranking order. `pick_users` leaves both groups out, so we don't pay for them, and it reports how many customers are left.

## What we decided

| Question | Options | Ours, and why |
|---|---|---|
| Form of a taste | One paragraph, a list with evidence, a vector | The list. You can check it line by line, and a customer could delete one entry |
| Which reviews | All, the 30 newest, only good ones | The 30 newest, because tastes change and tokens cost money. Bad reviews stay in, they show dislikes |
| Too few reviews | Guess from one, or stop below 3 | Stop. One review describes a product, it doesn't describe a person |
| No clear taste | Force 3 tastes, or allow an empty list | Allow empty. If you force it, the LLM starts making things up |
| A failed call | Stop everything, or try twice and mark it "failed" | Try twice. One bad reply shouldn't stop 300 customers |

## What to do

The first three functions take about 1:45, the other three about 1:35. Then:

```bash
python scripts/ai_tastes.py --users 5             # look at the printed cost first
python scripts/ai_tastes.py --users 20 --show
```

Now read all 20 together. For each taste, ask whether the quote really supports it, and write the share into `notes/ai/taste_check.md`. This is the part you can't skip. A quote can be real and the conclusion still wrong, like when "bought it for my son" becomes "likes children's games", and no code will catch that.

If less than about 90% hold up, change the prompt, raise `PROMPT_VERSION`, delete the old file and run it again. Only with `--period valid`.

Don't be surprised if many lists are empty. Most reviews just say "works great", and then empty is the right answer. Also, people tend to write reviews when they're delighted or angry, so we never see an average opinion.

## If you're stuck

1. For "newest first, then the smaller ID", sort by `(-timestamp_ms, review_id)`, cut, then `reversed`.
2. In `check_tastes`, a chain of `if` and `elif` gives you the first reason for free.
3. Compare duplicates only with the tastes you kept.
4. Add up the tokens before you look at `stop_reason`. You pay for cut-off replies too.
5. In `pick_users`, sort the IDs before you draw. A set has no fixed order, so you'd get different people each run.

## Interview questions

- You used structured output. Why do you still check the answer?
- Why do you compute the taste in advance and not on every request?
- How would you notice that a new prompt made the summaries worse?
