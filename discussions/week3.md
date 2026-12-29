# Week 3. What do we show a first-time customer?

**Why it matters.** A new customer has no history, so the model knows nothing. This is also the moment when they decide whether the shop is worth a second visit.

| Option | Good | Bad | Rough cost | Choose it when |
| --- | --- | --- | --- | --- |
| Bestsellers | Works at once, and safe | Same for everyone, and hits get even bigger | Hours | You need a default that never fails |
| Bestsellers per console | Avoids games the person cannot play | You must know the console | A day | The console is known from the page or a filter |
| Ask a question | A clear signal from the first minute | Some people leave at the question | Days, plus design | One or two answers change the list a lot |
| A varied mix | Every click teaches you something | Several places are wasted on wrong guesses | Days | People click several things in one visit |

**Who does it**

- **Ask, or show popular:** Netflix lets new members [choose a few titles they like](https://help.netflix.com/en/node/100639). Those who skip it start with popular and varied titles.
- **Match with similar people:** the clothing service Stitch Fix says it can recommend to clients who [have not rated any outfits yet](https://newsroom.stitchfix.com/blog/how-we-understand-your-personal-style/).
- **A varied mix:** no shop example checked for this one.

**A case to argue.** The shop tests a question: “Which console do you have, and which game did you love?” Of 100 new visitors who see it, 25 leave at once and 5 of the others buy. Of 100 who do not see it, 4 buy. Do you keep the question?

**Questions that start an argument**

- Someone says they loved Mario Kart. Did they love racing, Nintendo, or playing with friends?
- Is it honest to put “Recommended for you” above a bestseller list?

**Smaller topics**

- **What does the API return for an unknown customer?** An error, an empty list, or bestsellers marked as bestsellers. The mark matters later, when you want to know which recommendations came from the model.
- **What does the API send back?** Only product numbers and scores keeps it small and safe to publish. Adding name and price saves the page a second request, but prices go out of date. Two people use this format from now on, so changing it later costs both of you time.

**In this week’s work.** The recommender owner builds ALS and an API that returns ten products, with bestsellers for anyone it does not know. The AI tools owner builds text embeddings and the tools that look up product facts and reviews. The API format is the contract between the two halves, so agree on it before either of you writes code.

<details>
<summary>Sample reasoning. Open it after you decide.</summary>

Do not decide yet. Five against four out of 100 can easily be chance, but 25 people leaving is a clear cost. Try the console question alone, as a filter people may ignore. It is one tap, and a game for the wrong console is useless. Ask about a favourite game later, for example after the first purchase. For the API, return bestsellers with a field that says so, and send product numbers, names and scores. Look up prices at the moment they are shown.

</details>
