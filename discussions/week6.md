# Week 6: What may go into a taste text?

With the taste text we go from "what you bought" to "why you like it". One wrong sentence in there bends every later recommendation, and the customer may never find out why.

| Option | Good | Bad | Rough cost | Choose it when |
| --- | --- | --- | --- | --- |
| No taste text, give the AI the recent reviews | Nothing invented, nothing to store | Long input at every request, so slower and more expensive | None to build, more per request | People have few, short reviews |
| Everything the AI infers | Rich, and works from little text | Turns guesses into facts | AI cost per customer | Mistakes are harmless and easy to see |
| Only what a review supports | Every line can be checked | Short text for quiet customers | The above, plus a check | You must explain a recommendation |
| Only what the customer confirmed | The customer stays in control | Questions interrupt, and many ignore them | The above, plus design of the question | Few but important facts, said in a chat |

You can also give any of these an end date, so old tastes disappear.

Amazon's shopping assistant remembers [shopping activity and details people share](https://aboutamazon.com/news/retail/amazon-rufus-ai-assistant-personalized-shopping-features), such as children's ages, and you can ask what it remembers and correct it. In 2026 Spotify began a trial that lets listeners [see how it understands their taste and change it](https://newsroom.spotify.com/2026-03-13/taste-profile-beta-announcement/). The video app Kuaishou tested profiles written by AI, and time in the app rose by [0.139% in a seven-day test](https://arxiv.org/abs/2607.15730). And as an example of an end date, YouTube history [deletes itself after 36 months](https://blog.google/innovation-and-ai/technology/safety-security/keeping-private-information-private/) by default for new accounts.

## The case

One customer wrote three reviews with 5 stars. Each of us writes the taste text alone, then we compare.

- A racing game: "My son and I play this every Sunday."
- A farming game: "Perfect after a long shift at the hospital."
- Another racing game: "Finally, cars that feel real."

Is "works in a hospital" a taste? What about "wants to relax in the evening"? And if a list of somebody's most bought genres works just as well as the taste text, what do we need the AI for?

## Also this week

**Accuracy or variety?** Ten racing games may score best and still make a dull page. We could keep the pure order, allow at most three per genre, or reserve two places for something different.

**LightGBM or a deep ranking model?** LightGBM trains fast and is strong on tables of numbers. A deep model can learn from raw IDs and sequences but needs more data and tuning. Airbnb gained a lot with boosted trees early on and moved to neural networks [when those gains flattened](https://arxiv.org/abs/1810.09591).

The recommender side trains a small LightGBM model that cuts 100 candidates to 20, and builds the reordering by embedding similarity. The AI side builds the taste text and the reordering with one LLM call. In our plan every taste points to the review behind it, only uses reviews written before the product we predict, and stays empty when there's no evidence. We check 20 taste texts together by hand. We also write the A/B test plan now, before we've seen any AI result that could influence it.

<details>
<summary>How we'd argue it. Decide first, then open.</summary>

A fair text: "Plays racing games together with someone at weekends (review 1). Likes calm games to relax (review 2). Values realistic driving (review 3)." Leave out the son and the hospital. They describe the person and the recommendation doesn't need them. Choose "only what a review supports", and ask for a yes before you keep anything said in a chat. The comparison to watch is taste text against the raw recent reviews. If both do equally well, drop the text and have one part less to maintain.

</details>
