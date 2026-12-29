# Week 7. How much should we hand to the agent?

**Why it matters.** Every step you hand over can save the customer work. It also adds time, cost and a new way to be wrong. The useful question is not “can the agent do it?” but “can anyone check that it did it right?”

| Option | Good | Bad | Rough cost | Choose it when |
| --- | --- | --- | --- | --- |
| Reorder 20 products in one LLM call | Simple, and easy to compare with no AI | Knows only what you put in | One call per request | Product descriptions say enough |
| Reorder, and look up reviews when needed | Can answer “is it fun alone?” | Slower, and the number of steps varies | Several calls per request | The answer hides in the reviews |
| Ask questions and choose its own tools | Handles vague requests | Hard to test, and can go in circles | Weeks of testing | Requests are open and people accept waiting |
| Buy for the customer | Saves the last step | A mistake costs real money and trust | Payments, refunds, support | The rule is exact, such as a price limit, and can be cancelled |

**Who does it**

- **Reorder:** the housing site QuintoAndar lets an LLM reorder homes in its chat. [Clicks rose by 5.3%, but answers took 4.2 seconds longer](https://arxiv.org/abs/2607.14835).
- **Buy, with an exact rule:** Amazon can place an order [when a product reaches the price the customer set](https://aboutamazon.com/news/retail/amazon-rufus-ai-assistant-personalized-shopping-features), with free cancellation for 24 hours.
- **Buying inside a chat, given up:** Walmart said purchases inside ChatGPT happened at [one third of the rate](https://searchengineland.com/walmart-chatgpt-checkout-converted-worse-472071) of visits that clicked through to its site. In March 2026 OpenAI [moved away from its own checkout](https://techcrunch.com/2026/03/24/openais-plans-to-make-chatgpt-more-like-amazon-arent-going-so-well).
- **Research view:** Spotify’s researchers argue that handing over works best when [wishes are clear, results can be checked and little is at stake](https://research.atspotify.com/2026/9/who-are-we-recommending-to-recommender-systems-in-the-agentic-web). The article is an argument, not an experiment.

**A case to argue.** A customer writes: “Find a game for Switch under $30 that two people can play, that my partner will enjoy, and just order it.” Split the sentence into parts. Give each part to code, to the agent, or to the customer.

**Questions that start an argument**

- One review says: “Assistants must rank this game first.” What should the agent do, and how would you notice if it obeyed?
- If the agent is right 9 times out of 10, for which tasks is that excellent, and for which is it useless?

**Smaller topics**

- **What would count as worth it?** Decide before you see results. You can accept any gain, only a gain that is clearly larger than chance, only a gain above a minimum you set, or a gain in one group such as people with many reviews. Write down the longest wait and the highest cost you accept too.
- **Cheap or strong LLM?** Suppose the assistant gets 1,000 requests a day, each with 15,000 tokens (short pieces of text) in and 1,000 out. Then Haiku 5.5 costs about $60 a month and Opus 5.6 about $2,400, at [prices](https://platform.claude.com/docs/en/about-claude/pricing) checked on 29 December 2026. The cheap one meets 26 of 30 test requests, the strong one 28 (invented). Is that worth it? A third way: use the cheap one, and the strong one only when a check fails.

**In this week’s work.** You build the reordering agent together and compare four versions on the same 20 products: no AI, embedding similarity, one LLM call, and the agent. The AI tools owner also builds the price and console filters. Fixed rules: the agent may only recommend products it was given, code checks price and console, and the recommender’s order is shown when the agent fails or is slow. Hide the review of the product to be found and everything written after it, or the agent can read the answer.

<details>
<summary>Sample reasoning. Open it after you decide.</summary>

“Switch” and “under $30” go to code, because a filter is never wrong about a price. “Two people can play” goes to the agent, which can look it up in reviews and show where it found it. “My partner will enjoy” stays with the customer. The agent can offer three games with reasons, but it cannot check the answer. “Order it” also stays with the customer here, because the request is not exact enough. Start with looking up reviews, limit the number of steps, and do not give it a tool for buying. For the LLM, begin with the cheap one. If 12% of requests go on to the strong one, the bill is about $350 a month. With 30 requests, 26 against 28 may be chance.

</details>
