# 0-1b: A page about the data

*Week 2, AI side, about 2.5 hours. No code to hand in—fill in the second part of [`notes/01_data.md`](../notes/01_data.md).*

You could make fifty plots of this dataset. We only want to know one thing: what in here could mislead us later?

First, build the clean tables. This needs the full download, about 1 GB, so start it and work on something else while it runs.

```bash
bash scripts/download_data.sh
python scripts/prepare_data.py
```

`prepare_data.py` prints a few coverage numbers—for example, what share of products have a price. Then answer the questions in the note, one or two lines each. Here's what we care about, and why:

| Question | Why |
|---|---|
| How many ratings does the median user have? The median product? | Models degrade quietly for users and products with little history |
| How many ratings are 4 or 5 stars? | That's our definition of "liked" |
| How many users show up for the first time in the test period? | All we can show them is popular products |
| How many products have a platform, a price, a description, or an image? | The filters, embeddings, and assistant rely on them |
| How long is a typical review? | The taste text in week 6 can only be as good as what people actually wrote |

The platform is inferred from the categories, falling back to the title if that fails. Spot-check 20 products by hand to see if the guess is accurate.

After that, read some reviews—thirty 5-star reviews and thirty 1- or 2-star reviews. It takes half an hour and teaches you more than the plots will. Are people talking about the game, or about shipping and delivery?

## What we threw away

`average_rating`, `rating_number`, `bought_together`, and `helpful_vote` aren't in the clean tables. They were collected in 2023, after our test period, so a model that sees them already knows which products became popular. Price is from 2023 as well—we keep it for the price filter, but no model gets to see it.

## Interview questions

- Which column would have given you great scores that were wrong?
- What would a real shop know that this dataset doesn't tell you?
