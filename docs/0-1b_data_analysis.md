# 0-1b: A page about the data

*Week 2, AI side, about 2.5 hours. No code to hand in, you fill in the second part of [`notes/01_data.md`](../notes/01_data.md).*

You could make fifty plots of this dataset. We only want to know one thing: what in here could mislead us later?

First build the clean tables. This needs the full download, about 1 GB, so start it and do something else.

```bash
bash scripts/download_data.sh
python scripts/prepare_data.py
```

`prepare_data.py` prints a few shares, for example how many products have a price. Then answer the questions in the note, one or two lines each. These are the ones we care about, and why:

| Question | Why |
|---|---|
| How many ratings does the median user have? The median product? | Models get quietly bad for people and products with little history |
| How many ratings are 4 or 5 stars? | That's our definition of "liked" |
| How many users show up for the first time in the test period? | All we can show them is popular products |
| How many products have a platform, a price, a description, a picture? | The filters, the embeddings and the assistant need them |
| How long is a normal review? | The taste text in week 6 can only be as good as what people wrote |

The platform is guessed from the categories, and from the title if that fails. Take 20 products and check by hand if the guess is right.

After that, read some reviews. Thirty with 5 stars, thirty with 1 or 2. It takes half an hour and you'll learn more than from the plots. Are people talking about the game, or about the delivery?

## What we threw away

`average_rating`, `rating_number`, `bought_together` and `helpful_vote` aren't in the clean tables. They were collected in 2023, after our test period, so a model that sees them already knows which products became popular. The price is from 2023 as well. We keep it for the price filter, but no model gets to see it.

## Interview questions

- Which column would have given you great scores that were wrong?
- What would a real shop know that this dataset doesn't tell you?
