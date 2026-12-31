# Week 2: What counts as "liked"?

The model learns exactly what we call a success. If we pick the wrong signal, it gets very good at the wrong thing.

| Option | Good | Bad | Rough cost | Choose it when |
| --- | --- | --- | --- | --- |
| 4 or 5 stars | Simple, and everyone understands it | People use stars differently, and may rate the delivery | An hour | You need a clear first definition |
| Any review | Most data, since a review usually means the person had the game | Treats a disappointed buyer as a fan | An hour | You want to predict what people buy, not what they enjoy |
| Above the person's own average | Fair to strict and generous raters | Useless for people with one or two reviews | A day | Most people have rated many products |
| What the review says | Separates the game from the delivery, and shows why | Slow, costs AI calls, and can be misread | Days, plus AI cost | Reasons matter more than volume |

Netflix dropped stars and moved to thumbs because [many members were confused about what stars do](https://about.netflix.com/en/news/goodbye-stars-hello-thumbs). In its test, it got 200% more ratings. Steam's Interactive Recommender from 2019 ignored reviews and looked at [how long people play](https://www.pcgamer.com/steams-new-interactive-recommender-uses-machine-learning-not-tags-or-reviews-to-tell-you-what-to-play). And Amazon uses AI to summarize [what verified buyers mention often](https://aboutamazon.com/news/amazon-ai/amazon-improves-customer-reviews-with-generative-ai), though that describes a product and says nothing about a single person's taste.

## The case

Here are two sample reviews of the same game. Who liked it, and which one should the model learn from?

| Reviewer | Stars | Review |
| --- | --- | --- |
| A | 5 | "Arrived in one day, perfect condition. A gift, not opened yet." |
| B | 3 | "200 hours in. Loved every minute until the terrible ending." |

Is a 3-star review a dislike, a weak like, or nothing at all? And if you could show your boss only one number, which one would it be, and what does it hide?

## Also this week

**How do we split the data?** Splitting by date mirrors real life. Holding out each person's last product is easier, but it can leak future data. A random split leaks it for sure.

**Which score do we compare?** Recall@10 asks whether the right product is among the ten, and NDCG@10 also asks how high it is. Recall fits candidate generation; NDCG fits ranking them in order.

We start with 4 or 5 stars as liked and 1 or 2 as disliked. The split follows the dataset's own dates: train before 11 August 2021, tune until 16 July 2022, test after that. If we ever change the definition of "liked", it has to change in the baseline, the metrics, and training all at once. Also, the training set only keeps people with at least five ratings, about 3% of everyone, so we report people with few reviews separately.

<details>
<summary>How we'd argue it. Decide first, then open.</summary>

B is the real fan, and the star rule gets both of them wrong. We'd still start with 4 or 5 stars, because it's clear, cheap, and easy to change later. Leave 3 stars out of both groups. Then read 50 reviews with 5 stars and count how many talk about the game itself. If fewer than about 40 do, the label is too noisy and we should try another one. Reading the text comes back in week 6, where we use it to describe why someone likes something.

</details>
