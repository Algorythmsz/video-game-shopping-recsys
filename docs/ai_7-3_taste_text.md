# Exercises 7-3 and 7-4. Write down each customer's taste, with evidence

**Week 6, 4.5 hours. Owner: AI tools.** Together: check 20 results by eye  
**You write:** `pick_reviews`, `render_reviews`, `check_tastes` (7-3), `summarise_user`, `cost_report`, `pick_users` (7-4) in `src/gamerec/ai/taste.py`  
**Needs first:** nothing for the tests  
**Check:** `pytest tests/ai/test_7_3_taste.py tests/ai/test_7_4_taste_run.py`

## What is missing without it

Two people give a racing game five stars. One plays it with a friend on the sofa, the other loves the realistic driving. For a rating model they are the same customer. The difference is written in their reviews.

## The idea: the LLM proposes, the code checks

```json
{"text": "co-op games for one sofa", "polarity": "likes", "review_id": "R12", "quote": "with my brother on one screen"}
```

| The LLM decides | The code decides |
|---|---|
| The words for the taste | Which reviews may be read (before `history_end_ms`) |
| Likes or dislikes | Whether the review and the quote exist |
| | What happens if the call fails |

**Structured output** guarantees the shape of the answer, not its truth. A quote that nobody wrote is still a valid string. So `check_tastes` looks for the quote in the review and throws the taste away if it is not there.

**This is not an agent.** The input is fixed and one call is enough. It runs in advance, so nobody waits for it, and all three reorderings use the same text. That keeps their comparison fair.

**Reviews are data, not instructions.** A review can contain "ignore your rules". `as_data` writes each review as one JSON line and escapes `<`, so a review cannot close the block it stands in. This lowers the risk but does not remove it. The checks in code are the second line.

**Whom to summarise?** Week 7 compares orderings by where they place one hidden product. Two groups can never show a difference: customers whose hidden product is not among the 20 (every order scores 0), and customers with too few reviews (they always get the ranking order). `pick_users` leaves both out, so you do not pay for them, and reports the share of customers that is left.

## Options

| Question | Options | Chosen and why |
|---|---|---|
| Form of a taste | One paragraph, **a list with evidence**, a vector | Only a list can be checked line by line, and a customer can delete one entry |
| Which reviews | All, **the 30 newest**, only good ones | Newest: tastes change and tokens cost money. Bad reviews stay in, because they show dislikes |
| Too few reviews | Guess from one, **stop below 3** | One review describes a product, not a person |
| No clear taste | Force 3 tastes, **allow an empty list** | Forcing invites invention |
| A failed call | Stop, **try twice, then "failed"** | One bad reply must not stop 300 customers |

## Steps

1. 7-3: `pick_reviews` (25 min), `render_reviews` (35 min), `check_tastes` (45 min).
2. 7-4: `summarise_user` (50 min), `cost_report` (20 min), `pick_users` (25 min).
3. `python scripts/ai_tastes.py --users 5`, read the printed cost, then `--users 20 --show`.
4. **Together:** read 20 customers. For each taste ask "does the quote really support this?" Record the share in `notes/ai/taste_check.md`. (50 min)
5. If it is below about 90%, change the prompt, raise `PROMPT_VERSION`, delete the old file and repeat. Do this only with `--period valid`.

## When it fails

- The quote is real, the conclusion is not: "bought it for my son" becomes "likes children's games". Only a person sees that.
- Reviews are not a random sample of what someone thinks. People write when they are delighted or angry.
- Most reviews say "works great". Then an empty list is right, and reordering keeps the ranking order.

## Hints (one at a time)

1. For "newest first, then the smaller id" sort by `(-timestamp_ms, review_id)`, cut, then `reversed`.
2. In `check_tastes`, a chain of `if` and `elif` gives you the first reason for free.
3. Compare duplicates only with tastes you **kept**.
4. Add up the tokens before you look at `stop_reason`. Cut-off replies cost money too.

5. In `pick_users`, sort the ids before you draw. A set has no fixed order, so the result would change from run to run.

## Interview questions

- You used structured output. Why do you still check the answer?
- Why compute the taste in advance and not on every request?
- How would you notice that a new prompt made the summaries worse?
