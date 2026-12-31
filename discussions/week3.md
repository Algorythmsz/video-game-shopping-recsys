# Week 3: What do we show a first-time customer?

A new customer has no history, so the model knows nothing about them. It's also the visit where they decide whether to come back.

| Option | Good | Bad | Rough cost | Choose it when |
| --- | --- | --- | --- | --- |
| Bestsellers | Works right away and is safe | Same for everyone, and hits get even bigger | Hours | You need a default that never fails |
| Bestsellers per console | Avoids games the person can't play | You must know the console | A day | The console is known from the page or a filter |
| Ask a question | A clear signal from the first minute | Some people drop off at the prompt | Days, plus design | One or two answers change the list a lot |
| A varied mix | Every click teaches you something | Several slots are wasted on wrong guesses | Days | People click several things in one visit |

Netflix asks: new members can [choose a few titles they like](https://help.netflix.com/en/node/100639), and if they skip it, they start with popular, varied titles. The clothing service Stitch Fix says it can recommend to customers who [haven't rated any outfits yet](https://newsroom.stitchfix.com/blog/how-we-understand-your-personal-style/) by matching them with similar people. We didn't look up a shop that uses a varied mix.

## The case

The shop tests a question: "Which console do you have, and which game did you love?" Of 100 new visitors who see it, 25 leave right away and 5 of the rest buy. Of 100 who don't see it, 4 buy. Do you keep the question?

Say someone tells you they loved Mario Kart. Did they love racing, Nintendo, or playing with friends? And is it honest to put "Recommended for you" above a bestseller list?

## Also this week

**What does the API return for a customer it doesn't know?** An error, an empty list, or bestsellers flagged as bestsellers. That flag matters later, when we want to know which recommendations actually came from the model.

**What does the API send back?** With only product IDs and scores, the response stays small and safe to publish. Adding the name and price saves the page a second request, but prices go stale. We both rely on this format from now on, so agree on it before either of us writes code. Changing it later costs us both time.

The recommender side builds ALS and an API that returns ten products, with bestsellers for anyone it doesn't know. The AI side builds text embeddings and the tools that look up product facts and reviews.

<details>
<summary>How we'd argue it. Decide first, then open.</summary>

Don't decide yet. Five versus four out of 100 can easily be chance, while 25 people leaving is a clear cost. Try just the console question, as an optional filter people can ignore. It's one tap, and a game for the wrong console is useless. Ask about a favorite game later—for example, after the first purchase. For the API, return bestsellers with a field that marks them as fallbacks, and send product IDs, names, and scores. Look up prices right when you display them.

</details>
