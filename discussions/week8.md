# Week 8. Should the shop adopt AI?

**Why it matters.** This is the question the whole project answers: is understanding why people like something worth what it costs? “Not yet, and here is why” can be the most valuable advice.

| Option | Good | Bad | Rough cost | Choose it when |
| --- | --- | --- | --- | --- |
| Adopt | Full benefit, one system | Highest bill, and every mistake reaches everyone | Highest | Clear gain, proven with real customers |
| Adopt with conditions | Pays only where it helps | Two paths to maintain | Middle | The gain is in one place, such as the chat |
| Test more | Replaces guesses with evidence | Delay, and testing costs too | A few weeks | Offline results look good, but no real customer has used it |
| Hold | Money goes to something that works better | You may fall behind | Almost none | A simpler fix gives more |

**Who does it**

- **Adopted after a test:** QuintoAndar’s reordering raised [clicks by 5.3% and scheduled visits by 4.8%](https://arxiv.org/abs/2607.14835).
- **Limited trial:** Netflix described its AI search as an early test for [a small set of members who opt in](https://help.netflix.com/en/node/349963919363172).
- **Stopped, then changed:** after its [weak results inside ChatGPT](https://searchengineland.com/walmart-chatgpt-checkout-converted-worse-472071), Walmart planned to put its own assistant there, with payment in its own system.

**A case to argue.** These results are invented. Each version ordered the same 20 products for the same 300 people. Higher NDCG is better, and every score has a range of about ±0.015.

| Version | NDCG@10 | Slowest 5% of answers take at least | Cost per 1,000 requests |
| --- | --- | --- | --- |
| 1. Recommender only | 0.210 | 0.1 s | almost $0 |
| 2. Embedding similarity | 0.206 | 0.1 s | almost $0 |
| 3. One LLM call | 0.221 | 3 s | $2 |
| 4. Agent that reads reviews | 0.224 | 11 s | $7 |

In a separate test with 30 requests in words, a plain filter page met all conditions in 17, and the assistant in 27. What do you recommend for the home page, and what for the chat?

**Questions that start an argument**

- Amazon says customers who use its assistant are [over 60% more likely to buy](https://aboutamazon.com/news/retail/amazon-rufus-ai-assistant-personalized-shopping-features) on that visit. Why does this not prove that the assistant caused it?
- The boss wants to say “we use AI” in the next presentation. Does that change your advice?

**Smaller topics**

- **What does the test with real customers look like?** Who is in it, which one number decides, and what stops it early?
- **Who owns it afterwards?** Someone must check the costs, wrong answers and complaints every week.

**In this week’s work.** You finish the shopping assistant behind a login, test it with 30 requests that you each grade separately, and write the comparison report. Use the limits you wrote down in week 7, and do not change them now. Give every AI feature its own verdict: adopt, adopt with conditions, or hold.

<details>
<summary>Sample reasoning. Open it after you decide.</summary>

Home page: hold. The gains of 0.011 and 0.014 are no larger than the uncertainty, and nobody waits 3 seconds for a home page. All versions ordered the same people’s lists, so also look at the difference per person, which is a sharper test than two separate ranges. Chat: adopt with conditions. Meeting 27 instead of 17 of 30 requests is a large difference, and people who type a sentence accept a short wait. Conditions: filters stay in code, the recommender’s order is the backup, and a test with real customers comes before everyone gets it. So the AI earned its place in understanding the request, not in reordering the list. That is a good result to tell in an interview.

</details>
