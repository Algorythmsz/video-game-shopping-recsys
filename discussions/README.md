# Weekly discussion topics

Each week has one question worth arguing about before you build. None has a single right answer. The goal is to be able to say: “I would choose this one **if** the company were in this situation.”

| Week | Question | Options |
| --- | --- | --- |
| 1 | Does the shop need a recommender at all? | Bestseller list, editors, better search and filters, personal recommendations |
| 2 | What counts as “liked”? | 4 or 5 stars, any review, above the person’s own average, what the review says |
| 3 | What do we show a first-time customer? | Bestsellers, bestsellers per console, ask a question, a varied mix |
| 4 | Where do we run it, and when do we compute? | Cloud Run, Kubernetes or a virtual machine; in advance or per request |
| 5 | How does a brand-new game get recommended? | Wait for reviews, use its content, follow the series and genre, reserve a place |
| 6 | What may go into a taste text? | Nothing, everything the AI infers, only what a review supports, only what the customer confirmed |
| 7 | How much should we hand to the agent? | Reorder only, look up reviews, ask and choose its own tools, buy |
| 8 | Should the shop adopt AI? | Adopt, adopt with conditions, test more, hold |

## How to use a topic

**Compare every option with the same four questions:**

1. What gets better for the user?
2. What does it cost in money and development time?
3. What happens when it goes wrong?
4. How would we know it was the right choice?

- **Two people:** each defends a different option, preferably not your favourite. Then swap sides for a few minutes before deciding.
- **Who brings what:** the person who will write the code brings a cost estimate for each option. The other brings one risk for each option.
- **Alone:** write the best case for the option you like least. If you cannot answer it, you are not ready to decide.
- **Time:** about 45 minutes together, after reading that week’s steps in the study guide.

**The client is invented:** an online video game shop with 26,000 products, about 150 new ones a week, 40,000 visitors a day, 2,000 of them new, and two engineers. Everyone sees the same bestseller list. Numbers in the cases are made up. Costs in the option tables are our rough estimates for that team. The company examples are real and linked.

## What each file is for

| File | Question |
| --- | --- |
| `README.md` | This guide: all eight questions and how to discuss them |
| [`week1.md`](week1.md) | Does the shop need a recommender at all? |
| [`week2.md`](week2.md) | What counts as “liked”? |
| [`week3.md`](week3.md) | What do we show a first-time customer? |
| [`week4.md`](week4.md) | Where do we run it, and when do we compute? |
| [`week5.md`](week5.md) | How does a brand-new game get recommended? |
| [`week6.md`](week6.md) | What may go into a taste text? |
| [`week7.md`](week7.md) | How much should we hand to the agent? |
| [`week8.md`](week8.md) | Should the shop adopt AI? |

Every weekly file has the same parts: why it matters, options, real companies, a case to argue, smaller topics, how it connects to that week's code, and sample reasoning in a closed section at the end.
