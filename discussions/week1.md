# Week 1. Does the shop need a recommender at all?

**Why it matters.** A recommender needs data, engineers and constant care. If something simpler solves the problem, the best advice is not to build one.

| Option | Good | Bad | Rough cost | Choose it when |
| --- | --- | --- | --- | --- |
| Bestseller list | Ready in days, nothing to train | Same for everyone, and hits stay on top | Days | You have little data, or need a first version to beat |
| Editors choose | Good taste, trust, clear brand | Covers a few games, not 26,000 | A salary every month | The range is small or quality matters most |
| Better search and filters | Helps people who know what they want | Does nothing for people who only browse | Weeks | Many visits start with a game or console in mind |
| Personal recommendations | Different for each person, finds lesser-known games | Needs history, and is hard to fix when wrong | Months, plus upkeep | Choice is huge, tastes differ, and people come back |

**Who does it**

- **Editors:** Apple rebuilt the App Store in 2017 around [stories written by its own editors](https://www.apple.com/au/newsroom/2017/06/apple-unveils-all-new-app-store/).
- **Personal:** Steam says its main banner is [driven by what players spend time and money on](https://partner.steamgames.com/doc/marketing/visibility?l=english), not by its own staff’s choices.
- **Personal, from purchases:** Amazon’s classic method links [products that the same people buy](https://scispace.com/pdf/two-decades-of-recommender-systems-at-amazon-com-3q7ahl8aiw.pdf).

**A case to argue.** Of 100 visitors, 60 search for a particular game. Of those, 15 find nothing, although the shop sells it. The other 40 browse the bestseller list, and one of them buys. The client has one quarter and two engineers. Where do they start?

**Questions that start an argument**

- If the bestseller list already brings most of the sales, is that proof that it works, or proof that nothing else is visible?
- Which result after three months would make you switch the recommender off?

**Smaller topics**

- **Which number shows success?** Clicks are fast but easy to win with a loud cover. Purchases are closer to the business. Purchases the customer keeps are closest, but you wait weeks for returns. On our data we can measure none of these, only whether we predict later ratings.
- **What may we show in public?** The dataset states no licence. You can keep everything behind a login, publish only product number, name and score, or switch the public demo to a clearly licensed set such as [Amazon Berkeley Objects](https://amazon-berkeley-objects.s3.amazonaws.com/index.html), which has no games and no prices. The roadmap suggests the middle option.

**In this week’s work.** You look at the data files and each write five requests a customer might make. Read those ten requests again after the discussion. How many of them would a good filter already answer? Write the goal, the main metric, the split dates and what may be public in the decision log.

<details>
<summary>Sample reasoning. Open it after you decide.</summary>

Start with search. Fifteen visitors in 100 wanted to buy something the shop has and could not find it. Then give browsers a bestseller list per console, which takes days. Build personal recommendations next, and only keep them if they beat that list. For our own project the order is different, because the goal is to learn to build one. Say that openly in interviews: “for this client I would have started with search.”

</details>
