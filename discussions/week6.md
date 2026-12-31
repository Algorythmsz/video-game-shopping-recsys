# Week 6: What may go into a taste text?

With the taste text, we move from "what you bought" to "why you liked it." One wrong sentence in there skews every later recommendation, and the customer may never find out why.

| Option | Good | Bad | Rough cost | Choose it when |
| --- | --- | --- | --- | --- |
| No taste text; pass recent reviews to the AI | Nothing invented, nothing to store | Long input on every request, so slower and more expensive | None to build, more per request | People have few, short reviews |
| Everything the AI infers | Rich, and works from little text | Turns guesses into facts | AI cost per customer | Mistakes are harmless and easy to see |
| Only what a review supports | Every line can be verified | Short text for quiet customers | The above, plus a check | You need to explain recommendations |
| Only what the customer confirmed | The customer stays in control | Questions interrupt, and many ignore them | The above, plus prompt design | A few important facts shared in chat |

You can also give any of these an expiration date so old tastes fade out.

Amazon's shopping assistant remembers [shopping activity and details people share](https://aboutamazon.com/news/retail/amazon-rufus-ai-assistant-personalized-shopping-features), such as children's ages, and you can ask what it remembers and correct it. In 2026, Spotify began a trial that lets listeners [see how it understands their taste and change it](https://newsroom.spotify.com/2026-03-13/taste-profile-beta-announcement/). The video app Kuaishou tested profiles written by AI, and time in the app rose by [0.139% in a seven-day test](https://arxiv.org/abs/2607.15730). And as an example of an expiration date, YouTube history [deletes itself after 36 months](https://blog.google/innovation-and-ai/technology/safety-security/keeping-private-information-private/) by default for new accounts.

## The case

One customer wrote three 5-star reviews. Each of us writes the taste text separately, then we compare.

- A racing game: "My son and I play this every Sunday."
- A farming game: "Perfect after a long shift at the hospital."
- Another racing game: "Finally, cars that feel real."

Is "works in a hospital" a taste? What about "wants to relax in the evening"? And if a list of someone's most-bought genres works just as well as the taste text, what do we need the AI for?

## Also this week

**Accuracy or variety?** Ten racing games may score best and still make a dull page. We could keep the pure order, allow at most three per genre, or reserve two slots for something different.

**LightGBM or a deep ranking model?** LightGBM trains fast and is strong on tabular data. A deep model can learn from raw IDs and sequences but needs more data and tuning. Airbnb gained a lot with boosted trees early on and moved to neural networks [when those gains flattened](https://arxiv.org/abs/1810.09591).

The recommender side trains a small LightGBM model that cuts 100 candidates down to 20 and builds reordering by embedding similarity. The AI side builds the taste text and reordering with one LLM call. In our plan, every taste line cites the review behind it, only uses reviews written before the product we're predicting, and stays empty when there's no evidence. We inspect 20 taste texts together by hand. We also write the A/B test plan now, before we've seen any AI result that could influence it.

<details>
<summary>How we'd argue it. Decide first, then open.</summary>

A fair taste text: "Plays racing games with someone on weekends (review 1). Likes calm games to unwind (review 2). Values realistic driving (review 3)." Leave out the son and the hospital—they describe the person, and the recommender doesn't need them. Choose "only what a review supports," and ask for confirmation before saving anything said in chat. The comparison to watch is taste text versus raw recent reviews. If both perform equally well, drop the taste text and have one fewer component to maintain.

</details>
