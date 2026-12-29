# Week 4. Where do we run it, and when do we compute?

**Why it matters.** This decides the monthly bill, how fresh the recommendations are, and who gets called at night.

**Choice A: where it runs**

| Option | Good | Bad | Rough cost | Choose it when |
| --- | --- | --- | --- | --- |
| Cloud Run | No servers to manage, can stop completely when unused | First request after a pause is slow, less control | About $10 a month for one small instance kept ready, plus use | One or a few services that only answer requests |
| Kubernetes | Runs many services, workers and stores under one set of rules | A lot to learn and keep updated | Google charges [$0.10 an hour per cluster](https://cloud.google.com/kubernetes-engine/pricing), about $72 a month, plus machines. A monthly credit covers one small cluster’s fee | Many services, constant load, and people who already know it |
| One virtual machine | Simple and predictable | You handle updates, crashes and growth | A fixed monthly price | A small internal tool or a prototype |

**Choice B: when we compute**

| Option | Good | Bad | Rough cost | Choose it when |
| --- | --- | --- | --- | --- |
| In advance, stored as lists | Very fast, and still works if the model breaks | Ignores what the person just looked at | One job a day | Tastes change slowly, small team |
| At each request | Uses the basket and the latest click | Strict time limit, and more parts that can fail | Weeks, plus always-on machines | What people want changes within one visit |

**Who does it**

- **Cloud Run:** L’Oréal runs research models there because [demand jumps and then drops to nothing](https://cloud.google.com/customers/lorealcloudrun).
- **Kubernetes:** Spotify moved from its own tool, because [a small team could not keep up with a large community](https://kubernetes.io/case-studies/spotify/). It had moved over 150 services when it told the story.
- **Both ways of computing:** Netflix describes [mixing them](https://netflixtechblog.com/system-architectures-for-personalization-and-recommendation-e081aa94b5d8), with stored results as the backup when live computing is too slow.
- **At each request:** YouTube [picks and ranks videos live](https://gwern.net/doc/ai/nn/retrieval/2016-covington.pdf).

**A case to argue.** An engineer wants Kubernetes “so we are ready for the Christmas rush”. There is one service. Upkeep would take half a day a week, which is 5% of what two engineers can do. The shop gets about 5 requests a second on average, and perhaps ten times that on the busiest evening. Do you agree? What would change your mind?

**Questions that start an argument**

- Is “I want to learn it” a good reason to use Kubernetes at a client? And in your own project?
- Someone just bought a console. Is yesterday’s list good enough for them?

**Smaller topics**

- **When do we roll back?** Only when requests fail, also when answers get slow, or also when the lists look wrong. The third kind is the one a machine rarely notices. Who checks it, and how soon after a release?
- **What do people see when it breaks?** An error, the last saved list, or bestsellers.

**In this week’s work.** You do the whole deployment together and swap who types at each step. Then each of you deploys once alone. The lists are made in advance and served from Cloud Run. The 4-hour Kubernetes lab runs the same image on your own computer and shows what Cloud Run does for you. The public version stays on Cloud Run. Before the first release, write down one number that means “roll back now”. Measure the first request after a pause for the one-page note on speed and cost.

<details>
<summary>Sample reasoning. Open it after you decide.</summary>

Cloud Run for the client. One service that only answers requests does not need a cluster, and even 50 requests a second is not a large load. Cloud Run adds copies by itself when more people arrive. Move to Kubernetes when there are several services with workers that never stop, or when the company already runs a cluster. Google’s own guide says [much the same](https://docs.cloud.google.com/kubernetes-engine/docs/concepts/gke-and-cloud-run). Make lists in advance, because tastes in games change over weeks, and hide what the customer already bought when the list is shown. A possible rule for rolling back: more than 1% of requests fail for five minutes, or either of you finds three nonsense lists among ten test customers.

</details>
