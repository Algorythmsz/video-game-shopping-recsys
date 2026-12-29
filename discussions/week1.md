# Week 1: Does the shop need a recommender at all?

A recommender needs data, engineers and somebody who keeps looking after it. If something simpler solves the problem, you'd do the shop a favour by not building one.

| Option | Good | Bad | Rough cost | Choose it when |
| --- | --- | --- | --- | --- |
| Bestseller list | Ready in days, nothing to train | Same for everyone, and hits stay on top | Days | You have little data, or need a first version to beat |
| Editors choose | Good taste, trust, clear brand | Covers a few games, not 26,000 | A salary every month | The range is small or quality matters most |
| Better search and filters | Helps people who know what they want | Does nothing for people who only browse | Weeks | Many visits start with a game or console in mind |
| Personal recommendations | Different for each person, finds lesser-known games | Needs history, and is hard to fix when wrong | Months, plus upkeep | Choice is huge, tastes differ, and people come back |

You can find companies for each of these. Apple rebuilt the App Store in 2017 around [stories written by its own editors](https://www.apple.com/au/newsroom/2017/06/apple-unveils-all-new-app-store/). Steam went the other way and says its main banner is [driven by what players spend time and money on](https://partner.steamgames.com/doc/marketing/visibility?l=english), and not by what its staff picks. Amazon's classic method links [products that the same people buy](https://scispace.com/pdf/two-decades-of-recommender-systems-at-amazon-com-3q7ahl8aiw.pdf).

## The case

Out of 100 visitors, 60 search for a particular game. 15 of those find nothing, although the shop sells it. The other 40 browse the bestseller list, and one of them buys. The shop has one quarter and two engineers. Where do they start?

If you need something to argue about: the bestseller list already brings most of the sales. Does that prove it works, or only that nothing else is visible? And which result after three months would make you switch the recommender off?

## Also this week

**Which number shows success?** Clicks come fast, but a loud cover is enough to win them. Purchases are closer to the business. Purchases the customer keeps are closest, and you wait weeks for those. On our data we can't measure any of them, only whether we predict later ratings.

**What may we show in public?** The dataset doesn't come with a license. We could keep everything behind a login, publish only product number, name and score, or use a clearly licensed set for the public demo, such as [Amazon Berkeley Objects](https://amazon-berkeley-objects.s3.amazonaws.com/index.html), which has no games and no prices. Our plan assumes the middle one.

This week we look at the data files, and each of us writes five requests a customer might make. Read those ten again after the discussion. How many would a good filter already answer? Then write the goal, the main metric, the split dates and what may be public into the decision log.

<details>
<summary>How we'd argue it. Decide first, then open.</summary>

Start with search. 15 visitors in 100 wanted to buy something the shop has and couldn't find it. Then give the people who browse a bestseller list per console, which takes days. Build personal recommendations after that, and only keep them if they beat that list. In our own project the order is different because we want to learn how to build one. Say that openly in interviews: "for this shop I'd have started with search."

</details>
