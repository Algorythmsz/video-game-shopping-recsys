# Week 5. How does a brand-new game get recommended?

**Why it matters.** A model that learns from ratings cannot see a game nobody has rated. If it is never shown, it never gets rated. New games are often the ones the shop most wants to sell.

| Option | Good | Bad | Rough cost | Choose it when |
| --- | --- | --- | --- | --- |
| Wait for reviews | Free, and never recommends an unknown | New games stay hidden, and small ones for good | None | Few new products, or a front page that already shows them |
| Use its description and pictures | Works on the first day | Knows what a game is about, not whether it is good | 1 to 2 weeks | Descriptions are good and new products are many |
| Follow the series and genre | Easy to explain: “you liked part 2” | Useless for original games | Days | Many new products are sequels |
| Reserve a place for new games | Every new game gets a fair start | That place sells less at first | Days, plus lost sales | You can measure how people react |

**Who does it**

- **A fair start:** Steam’s queue for new releases puts [the games seen least since release](https://partner.steamgames.com/doc/marketing/visibility?l=english) first.
- **Text and pictures:** eBay finds related listings with [text and image embeddings together](https://innovation.ebayinc.com/stories/beyond-words-how-multimodal-embeddings-elevate-ebays-product-recommendations/), and reported up to 15.9% more clicks. That result covers all listings, not new ones only.
- **Measured effect of exploring:** Google showed that giving unknown items some room [pays off over the long term](https://arxiv.org/abs/2305.07764v2).

**A case to argue.** A sequel comes out on Friday. Its description is close to the first part, so the model puts it at the top for 8,000 fans. By Saturday it has three reviews with an average of 2 stars. Keep it there, move it down, or remove it?

**Questions that start an argument**

- Is a game that looks like your favourite a good recommendation, or just more of the same?
- A publisher offers to pay for the reserved place. What do you say, and what do you tell the customer?

**Smaller topics**

- **Learn only from IDs, or also from content?** With IDs only, Two-Tower is strong for known products and blind to new ones. Adding text and pictures helps new products, but it is more work and may add little for the rest. Report both groups separately.
- **How should the assistant search reviews?** Keyword search (BM25) finds exact words such as “co-op” and is easy to debug. Vector search finds the same idea in other words, such as “played it with my brother”, but may return things that only sound similar. Using both costs more work. In two studies an agent with keyword search [came close to a system with vector search](https://arxiv.org/abs/2602.23368) or [was generally more accurate](https://arxiv.org/abs/2605.15184). Neither tested shopping reviews.
- **Which three experiments?** You have time for about three. Choose them before you see the first result.

**In this week’s work.** The recommender owner builds Two-Tower, and the service switches to the better model’s lists. The AI tools owner builds image embeddings for the first 5,000 products and the review search. Together you compare ALS, Two-Tower with IDs, and Two-Tower with content. Keep some products out of the training, and check whether they can still be recommended.

<details>
<summary>Sample reasoning. Open it after you decide.</summary>

Combine two options. Use the content to decide who might like a new game, and give new games one place in ten until each has been shown, say, 500 times. For the sequel, move it down but do not remove it. Three reviews are too few to judge, yet 8,000 fans are too many to test on. Show it to 500 of them first. For review search, start with keywords, because names and features matter in games. Add vectors only if they find useful reviews that keywords miss on your own ten test questions.

</details>
