# Weekly Design Discussions

Each week opens with a structured 45-minute engineering debate before writing code. None of these topics has a single universal answer—the goal is practicing context-dependent architectural reasoning and articulating trade-offs clearly.

| Week | Design Question | Options Evaluated |
| --- | --- | --- |
| [1](week1.md) | Does the store need a recommender at all? | Bestseller list, editorial curation, search & filters, personalized recommendations |
| [2](week2.md) | What defines a positive ("liked") label? | 4–5 stars, any review, above user average, review sentiment |
| [3](week3.md) | What should a first-time visitor see? | Global bestsellers, console-scoped bestsellers, onboarding prompt, diverse mix |
| [4](week4.md) | Where to host, and when to compute lists? | Local, Cloud Run, Kubernetes, VM; offline precomputation vs. online inference |
| [5](week5.md) | How should brand-new games enter recommendations? | Wait for reviews, content features, franchise/genre rules, exploration slots |
| [6](week6.md) | What is permitted inside a user taste text? | None, unconstrained LLM inference, quote-verified claims only, user-confirmed only |
| [7](week7.md) | How much autonomy should the agent have? | Reorder only, review search, tool selection & clarifying questions, purchasing |
| [8](week8.md) | Should the store adopt the AI layer? | Adopt, adopt with conditions, further testing, hold |

## Format

Run each discussion after reviewing that week's [study guide](../study/README.md) steps. Each engineer advocates for a different option—ideally not their personal default—then swaps sides briefly before converging. The implementing engineer brings rough engineering cost estimates; the reviewer highlights failure modes and risks.

Evaluate options across four dimensions: **user impact**, **engineering & compute cost**, **failure modes**, and **verification strategy**. When working solo, write the strongest case for the option you favor least.

Each page includes the options matrix, cited industry examples, a concrete scenario based on the synthetic store (26,000 products, ~150 new/week, 40,000 daily visitors, two engineers), secondary topics, and a collapsed reference take at the bottom.
