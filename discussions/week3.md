# Week 3: What do we show a first-time customer?

A new customer has no history, so the model knows nothing about them. It's also the visit where they decide whether to come back.

| Option | Good | Bad | Rough cost | Choose it when |
| --- | --- | --- | --- | --- |
| Bestsellers | Works at once, and safe | Same for everyone, and hits get even bigger | Hours | You need a default that never fails |
| Bestsellers per console | Avoids games the person can't play | You must know the console | A day | The console is known from the page or a filter |
| Ask a question | A clear signal from the first minute | Some people leave at the question | Days, plus design | One or two answers change the list a lot |
| A varied mix | Every click teaches you something | Several places are wasted on wrong guesses | Days | People click several things in one visit |

Netflix asks: new members can [choose a few titles they like](https://help.netflix.com/en/node/100639), and if they skip it they start with popular and varied ones. The clothing service Stitch Fix says it can recommend to customers who [haven't rated any outfits yet](https://newsroom.stitchfix.com/blog/how-we-understand-your-personal-style/) by matching them with similar people. We didn't look up a shop that uses a varied mix.

## The case

The shop tests a question: "Which console do you have, and which game did you love?" Of 100 new visitors who see it, 25 leave at once and 5 of the others buy. Of 100 who don't see it, 4 buy. Do you keep the question?

Say somebody tells you they loved Mario Kart. Did they love racing, Nintendo, or playing with friends? And is it honest to put "Recommended for you" above a bestseller list?

## Also this week

**What does the API return for a customer it doesn't know?** An error, an empty list, or bestsellers that are marked as bestsellers. The mark matters later, when we want to know which recommendations came from the model.

**What does the API send back?** With only product numbers and scores it stays small and safe to publish. Adding name and price saves the page a second request, but prices go out of date. We both use this format from now on, so agree on it before either of us writes code. Changing it later costs us both time.

The recommender side builds ALS and an API that returns ten products, with bestsellers for anyone it doesn't know. The AI side builds text embeddings and the tools that look up product facts and reviews.

<details>
<summary>How we'd argue it. Decide first, then open.</summary>

Don't decide yet. Five against four out of 100 can easily be chance, but 25 people leaving is a clear cost. Try only the console question, as a filter people may ignore. It's one tap, and a game for the wrong console is useless. Ask about a favourite game later, for example after the first purchase. For the API, return bestsellers with a field that says so, and send product numbers, names and scores. Look up prices at the moment you show them.

</details>
