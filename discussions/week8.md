# Week 8: Should the shop adopt AI?

This is what we wanted to find out from the start: is understanding why people like something worth what it costs? "Not yet, and here's why" may turn out to be the most useful thing we can tell a shop.

| Option | Good | Bad | Rough cost | Choose it when |
| --- | --- | --- | --- | --- |
| Adopt | Full benefit, one system | Highest bill, and every mistake reaches everyone | Highest | Clear gain, proven with real customers |
| Adopt with conditions | Pays only where it helps | Two paths to maintain | Middle | The gain is in one place, such as the chat |
| Test more | Replaces guesses with evidence | Delay, and testing costs too | A few weeks | Offline results look good, but no real customer has used it |
| Hold | Money goes to something that works better | You may fall behind | Almost none | A simpler fix gives more |

QuintoAndar adopted its reordering after a test in which [clicks rose by 5.3% and scheduled visits by 4.8%](https://arxiv.org/abs/2607.14835). Netflix was more careful and described its AI search as an early test for [a small set of members who opt in](https://help.netflix.com/en/node/349963919363172). Walmart changed course after its [weak results inside ChatGPT](https://searchengineland.com/walmart-chatgpt-checkout-converted-worse-472071) and planned to put its own assistant there, with payment in its own system.

## The case

We made these results up. Each version ordered the same 20 products for the same 300 people. Higher NDCG is better, and every score has a range of about ±0.015.

| Version | NDCG@10 | Slowest 5% of answers take at least | Cost per 1,000 requests |
| --- | --- | --- | --- |
| 1. Recommender only | 0.210 | 0.1 s | almost $0 |
| 2. Embedding similarity | 0.206 | 0.1 s | almost $0 |
| 3. One LLM call | 0.221 | 3 s | $2 |
| 4. Agent that reads reviews | 0.224 | 11 s | $7 |

In a separate test with 30 requests in words, a plain filter page met all conditions in 17, and the assistant in 27. What do you recommend for the home page, and what for the chat?

Amazon says customers who use its assistant are [over 60% more likely to buy](https://aboutamazon.com/news/retail/amazon-rufus-ai-assistant-personalized-shopping-features) on that visit. Why doesn't that prove that the assistant caused it? And your boss wants to say "we use AI" in the next presentation. Does that change your advice?

## Also this week

**What would the test with real customers look like?** Who is in it, which one number decides, and what stops it early?

**Who looks after it?** Somebody has to check the costs, wrong answers and complaints every week.

We finish the shopping assistant behind a login, test it with 30 requests that each of us grades alone, and write the comparison report. Use the limits from week 7 as they are, no changes now. Every AI feature gets its own verdict: adopt, adopt with conditions, or hold.

<details>
<summary>How we'd argue it. Decide first, then open.</summary>

Home page: hold. The gains of 0.011 and 0.014 are no larger than the uncertainty, and nobody waits 3 seconds for a home page. All versions ordered lists for the same people, so also look at the difference per person, which is a sharper test than two separate ranges. Chat: adopt with conditions. Meeting 27 of 30 requests where the filter page met 17 is a large difference, and people who type a whole sentence will wait a moment. The conditions: filters stay in code, the recommender's order is the backup, and a test with real customers comes before everyone gets it. So here the AI was worth it for understanding the request, and not for reordering the list. That's a good result to talk about in an interview.

</details>
