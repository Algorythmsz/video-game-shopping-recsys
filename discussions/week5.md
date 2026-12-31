# Week 5: How does a brand-new game get recommended?

A model that learns from ratings can't see a game nobody has rated. If it's never shown, it never gets rated either. And new games are often exactly what the shop wants to sell.

| Option | Good | Bad | Rough cost | Choose it when |
| --- | --- | --- | --- | --- |
| Wait for reviews | Free, and never recommends an unknown | New games stay hidden, and small ones may stay hidden forever | None | Few new products, or a front page that already shows them |
| Use descriptions and images | Works from day one | Knows what a game is about, not whether it's good | 1 to 2 weeks | Descriptions are good and there are many new products |
| Follow the series and genre | Easy to explain: "you liked part 2" | Useless for original games | Days | Many new products are sequels |
| Reserve a slot for new games | Every new game gets a fair start | That slot converts less at first | Days, plus lost sales | You can measure how people react |

Steam has a queue for new releases that puts [the games seen least since release](https://partner.steamgames.com/doc/marketing/visibility?l=english) first. eBay finds related listings with [text and image embeddings together](https://innovation.ebayinc.com/stories/beyond-words-how-multimodal-embeddings-elevate-ebays-product-recommendations/) and reported up to 15.9% more clicks, though that was across all listings, so we don't know how much came from new ones. Google showed that giving unknown items some room [pays off over the long term](https://arxiv.org/abs/2305.07764v2).

## The case

A sequel comes out on Friday. Its description closely matches the first game, so the model puts it at the top for 8,000 fans. By Saturday it has three reviews with an average of 2 stars. Do you keep it there, move it down, or remove it?

Also: a publisher offers to pay for the reserved slot. What do you say, and what do you tell the customer? And is a game that looks just like your favorite a good recommendation, or just more of the same?

## Also this week

**Learn only from IDs, or also from content?** With IDs only, Two-Tower is strong for known products and blind to new ones. Text and images help the new ones, but they take more work and may add little for the rest. So report both groups separately.

**How should the assistant search reviews?** Keyword search (BM25) finds exact words like "co-op" and is easy to debug. Vector search finds the same idea in other words, like "played it with my brother", but sometimes returns things that only sound similar. Using both is more work. In two studies, an agent with keyword search [came close to a system with vector search](https://arxiv.org/abs/2602.23368) or [was generally more accurate](https://arxiv.org/abs/2605.15184). Neither of them tested shopping reviews.

**Which three experiments?** We have time for about three, so choose them before you see the first result.

The recommender side builds Two-Tower, and the service switches to whichever model has the better lists. The AI side builds image embeddings for the first 5,000 products and the review search. Then we compare ALS, Two-Tower with IDs, and Two-Tower with content. Hold some products out of training and check whether they can still be recommended.

<details>
<summary>How we'd argue it. Decide first, then open.</summary>

Combine two options. Use the content to decide who might like a new game, and give new games one slot out of ten until each has been shown, say, 500 times. Move the sequel down, but don't remove it. Three reviews are too few to judge it, and 8,000 fans are too many to test it on, so show it to 500 of them first. For review search, start with keywords, because names and features matter in games. Add vectors only if they find useful reviews that keywords miss on our own ten test questions.

</details>
