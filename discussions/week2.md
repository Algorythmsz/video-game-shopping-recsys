# Week 2. What counts as “liked”?

**Why it matters.** The model learns exactly what you call a success. Pick the wrong signal and it becomes very good at the wrong thing.

| Option | Good | Bad | Rough cost | Choose it when |
| --- | --- | --- | --- | --- |
| 4 or 5 stars | Simple, and everyone understands it | People use stars differently, and may rate the delivery | An hour | You need a clear first definition |
| Any review | Most data, since a review usually means the person had the game | Treats a disappointed buyer as a fan | An hour | You want to predict what people buy, not what they enjoy |
| Above the person’s own average | Fair to strict and generous raters | Useless for people with one or two reviews | A day | Most people have rated many products |
| What the review says | Separates the game from the delivery, and shows why | Slow, costs AI calls, and can be misread | Days, plus AI cost | Reasons matter more than volume |

**Who does it**

- **Simpler than stars:** Netflix replaced stars with thumbs because [many members were confused about what stars do](https://about.netflix.com/en/news/goodbye-stars-hello-thumbs). It reported 200% more ratings in its test.
- **Behaviour, not reviews:** when Steam launched its Interactive Recommender in 2019, it was built on [how long people play, not on tags or review scores](https://www.pcgamer.com/steams-new-interactive-recommender-uses-machine-learning-not-tags-or-reviews-to-tell-you-what-to-play).
- **What the text says:** Amazon uses AI to sum up [what verified buyers mention often](https://aboutamazon.com/news/amazon-ai/amazon-improves-customer-reviews-with-generative-ai) in their reviews. That describes a product, not a person’s taste.

**A case to argue.** Two invented reviews of the same game. Who liked it, and which one should the model learn from?

| Reviewer | Stars | Review |
| --- | --- | --- |
| A | 5 | “Arrived in one day, perfect condition. A gift, not opened yet.” |
| B | 3 | “200 hours in. Loved every minute until the terrible ending.” |

**Questions that start an argument**

- Is a 3-star review a dislike, a weak like, or nothing at all?
- If you may show the boss only one number, which one, and what does it hide?

**Smaller topics**

- **How do we split the data?** By date copies real life. Holding out each person’s last product is easier but can leak the future. A random split leaks it for certain.
- **Which score do we compare?** Recall@10 asks whether the right product is among the ten. NDCG@10 also asks how high it is. Choose Recall for picking candidates and NDCG for ordering them.

**In this week’s work.** This project starts with 4 or 5 stars as liked and 1 or 2 stars as disliked. The split follows the dataset’s own dates: train before 11 August 2021, tune until 16 July 2022, test after that. If you change the definition of liked, change it in the baseline, the metrics and the training together. The training set keeps only people with at least five ratings, about 3% of everyone, so report people with few reviews separately.

<details>
<summary>Sample reasoning. Open it after you decide.</summary>

B is the real fan, and the star rule gets both wrong. Still, start with 4 or 5 stars. It is clear, cheap and easy to change later. Leave 3 stars out of both groups. Read 50 reviews with 5 stars and count how many talk about the game itself. If it is fewer than about 40, the label is too noisy and you should try another one. Keep the idea of reading the text for week 6, where it is used to describe why someone likes something.

</details>
