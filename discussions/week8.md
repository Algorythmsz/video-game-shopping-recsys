# Week 8: Should the shop adopt AI?

This is what we wanted to find out from the start: is understanding why people like something worth what it costs? "Not yet, and here's why" may turn out to be the most useful thing we can tell a shop.

| Option | Good | Bad | Rough cost | Choose it when |
| --- | --- | --- | --- | --- |
| Adopt | Full benefit, one system | Highest bill, and every mistake reaches everyone | Highest | Clear gain, proven with real customers |
| Adopt with conditions | Pays only where it helps | Two paths to maintain | Middle | The gain is in one place, such as the chat |
| Test more | Replaces guesses with evidence | Delay, and testing costs too | A few weeks | Offline results look good, but no real customer has used it |
| Hold | Money goes to something that works better | You may fall behind | Almost none | A simpler fix gets better results |

QuintoAndar adopted its reordering after a test in which [clicks rose by 5.3% and scheduled visits by 4.8%](https://arxiv.org/abs/2607.14835). Netflix was more careful and described its AI search as an early test for [a small set of members who opt in](https://help.netflix.com/en/node/349963919363172). Walmart changed course after its [weak results inside ChatGPT](https://searchengineland.com/walmart-chatgpt-checkout-converted-worse-472071) and planned to put its own assistant there, with checkout handled in its own system.

## The case

These results are hypothetical. Each version ordered the same 20 products for the same 300 users. Higher NDCG is better, and every score has a margin of about ±0.015.

| Version | NDCG@10 | Slowest 5% of answers take at least | Cost per 1,000 requests |
| --- | --- | --- | --- |
| 1. Recommender only | 0.210 | 0.1 s | almost $0 |
| 2. Embedding similarity | 0.206 | 0.1 s | almost $0 |
| 3. One LLM call | 0.221 | 3 s | $2 |
| 4. Agent that reads reviews | 0.224 | 11 s | $7 |

In a separate test with 30 natural-language requests, a plain filter page met all conditions on 17, while the assistant met all conditions on 27. What do you recommend for the home page, and what for the chat?

Amazon says customers who use its assistant are [over 60% more likely to buy](https://aboutamazon.com/news/retail/amazon-rufus-ai-assistant-personalized-shopping-features) on that visit. Why doesn't that prove that the assistant caused it? And your boss wants to say "we use AI" in the next presentation. Does that change your advice?

## Also this week

**What would the test with real customers look like?** Who is in it, which single metric decides, and what stops it early?

**Who maintains it?** Someone has to monitor costs, bad answers, and complaints every week.

We finish the shopping assistant behind a login, test it with 30 requests that each of us grades independently, and write the comparison report. Use the limits from week 7 as they stand—no changes now. Every AI feature gets its own verdict: adopt, adopt with conditions, or hold.

<details>
<summary>How we'd argue it. Decide first, then open.</summary>

Home page: hold. The gains of 0.011 and 0.014 are within the margin of error, and nobody waits 3 seconds for a home page to load. Since all versions ordered lists for the same users, also look at the per-user difference, which is a sharper test than comparing two separate intervals. Chat: adopt with conditions. Passing 27 of 30 requests where the filter page passed 17 is a big jump, and shoppers who type a full sentence are willing to wait a moment. The conditions: filters stay in code, the recommender's order stays as the fallback, and a live test with real customers runs before rolling it out to everyone. Here, AI paid off for understanding the request, not for reordering the list—a great finding to walk through in an interview.

</details>
