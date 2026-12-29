# Week 6. What may go into a taste text?

**Why it matters.** The taste text is where the project moves from “what you bought” to “why you like it”. A wrong sentence in it bends every later recommendation, and the customer may never learn why.

| Option | Good | Bad | Rough cost | Choose it when |
| --- | --- | --- | --- | --- |
| No taste text, give the AI the recent reviews | Nothing invented, nothing to store | Long input at every request, so slower and dearer | None to build, more per request | People have few, short reviews |
| Everything the AI infers | Rich, and works from little text | Turns guesses into facts | AI cost per customer | Mistakes are harmless and easy to see |
| Only what a review supports | Every line can be checked | Short text for quiet customers | The above, plus a check | You must explain a recommendation |
| Only what the customer confirmed | The customer stays in control | Questions interrupt, and many ignore them | The above, plus design of the question | Few but important facts, said in a chat |

Any of these can also have an end date, so that old tastes disappear.

**Who does it**

- **From shopping and chats, visible on request:** Amazon’s shopping assistant remembers [shopping activity and details people share](https://aboutamazon.com/news/retail/amazon-rufus-ai-assistant-personalized-shopping-features), such as children’s ages. Customers can ask what it remembers and correct it.
- **Visible and correctable:** in 2026 Spotify began a trial that lets listeners [see how it understands their taste and change it](https://newsroom.spotify.com/2026-03-13/taste-profile-beta-announcement/).
- **Written automatically:** the video app Kuaishou tested AI-written profiles. Time in the app rose by [0.139% in a seven-day test](https://arxiv.org/abs/2607.15730).
- **End date:** Google set YouTube history to [delete itself after 36 months](https://blog.google/innovation-and-ai/technology/safety-security/keeping-private-information-private/) by default for new accounts.

**A case to argue.** One customer wrote three reviews with 5 stars. Write the taste text yourselves, separately, then compare.

- A racing game: “My son and I play this every Sunday.”
- A farming game: “Perfect after a long shift at the hospital.”
- Another racing game: “Finally, cars that feel real.”

**Questions that start an argument**

- Is “works in a hospital” a taste? What about “wants to relax in the evening”?
- If a list of the person’s most bought genres works as well as the taste text, what is the AI for?

**Smaller topics**

- **Accuracy or variety?** Ten racing games may score best and still make a dull page. You can keep the pure order, allow at most three per genre, or reserve two places for something different.
- **LightGBM or a deep ranking model?** LightGBM trains fast and is strong on tables of numbers. A deep model can learn from raw IDs and sequences, but needs more data and tuning. Airbnb gained early with boosted trees and moved to neural networks [when those gains flattened](https://arxiv.org/abs/1810.09591).

**In this week’s work.** The recommender owner trains a small LightGBM model that cuts 100 candidates to 20, and builds reordering by embedding similarity. The AI tools owner builds the taste text and reordering with one LLM call. The roadmap’s rule is that every taste points to the review behind it, uses only reviews written before the product being predicted, and stays empty without evidence. Together you check 20 taste texts by hand. You also write the A/B test design now, before any AI result can influence it.

<details>
<summary>Sample reasoning. Open it after you decide.</summary>

A fair text: “Plays racing games together with someone at weekends (review 1). Likes calm games to relax (review 2). Values realistic driving (review 3).” Leave out the son and the hospital. They describe the person, not the taste, and the recommendation does not need them. Choose “only what a review supports”, and require a yes for anything said in a chat. The comparison that matters is taste text against the raw recent reviews. If both do equally well, drop the text and keep one part less to maintain.

</details>
