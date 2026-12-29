# Week 4: Where do we run it, and when do we compute?

Two decisions this week. Together they set the monthly bill, how fresh the recommendations are, and who gets called at night.

First, where it runs:

| Option | Good | Bad | Rough cost | Choose it when |
| --- | --- | --- | --- | --- |
| Cloud Run | No servers to manage, can stop completely when unused | First request after a pause is slow, less control | About $10 a month for one small instance kept ready, plus use | One or a few services that only answer requests |
| Kubernetes | Runs many services, workers and stores under one set of rules | A lot to learn and keep updated | Google charges [$0.10 an hour per cluster](https://cloud.google.com/kubernetes-engine/pricing), about $72 a month, plus machines. A monthly credit covers one small cluster's fee | Many services, constant load, and people who already know it |
| One virtual machine | Simple and predictable | You handle updates, crashes and growth | A fixed monthly price | A small internal tool or a prototype |

And when we compute the lists:

| Option | Good | Bad | Rough cost | Choose it when |
| --- | --- | --- | --- | --- |
| In advance, stored as lists | Very fast, and still works if the model breaks | Ignores what the person just looked at | One job a day | Tastes change slowly, small team |
| At each request | Uses the basket and the latest click | Strict time limit, and more parts that can fail | Weeks, plus always-on machines | What people want changes within one visit |

L'Oréal runs research models on Cloud Run because [demand jumps and then drops to nothing](https://cloud.google.com/customers/lorealcloudrun). Spotify moved from its own tool to Kubernetes, because [a small team couldn't keep up with a large community](https://kubernetes.io/case-studies/spotify/), and had moved over 150 services when it told the story. For the second question, YouTube [picks and ranks videos live](https://gwern.net/doc/ai/nn/retrieval/2016-covington.pdf), and Netflix [mixes both](https://netflixtechblog.com/system-architectures-for-personalization-and-recommendation-e081aa94b5d8), with stored results as the backup when live computing is too slow.

## The case

An engineer wants Kubernetes "so we're ready for the Christmas rush". There is one service. Upkeep would take half a day a week, which is 5% of what two engineers can do. The shop gets about 5 requests a second on average, and perhaps ten times that on the busiest evening. Do you agree? What would change your mind?

Is "I want to learn it" a good reason to use Kubernetes at a company? What about in your own project? And if somebody just bought a console, is yesterday's list good enough for them?

## Also this week

**When do we roll back?** Only when requests fail, also when answers get slow, or also when the lists look wrong? A machine rarely notices that last one. So who checks it, and how soon after a release?

**What do people see when it breaks?** An error, the last saved list, or bestsellers.

We do the whole deployment together and swap who types at each step, and then each of us deploys once alone. The lists are made in advance and Cloud Run serves them. In the Kubernetes lab, about 4 hours, the same image runs on our own laptops, so we see what Cloud Run does for us. The public version stays where it is. Before the first release, write down one number that means "roll back now", and measure the first request after a pause for the page on speed and cost.

<details>
<summary>How we'd argue it. Decide first, then open.</summary>

Cloud Run for the shop. One service that only answers requests doesn't need a cluster, and even 50 requests a second isn't a large load. Cloud Run adds copies by itself when more people arrive. Move to Kubernetes when there are several services with workers that never stop, or when the company already runs a cluster. Google's own guide says [much the same](https://docs.cloud.google.com/kubernetes-engine/docs/concepts/gke-and-cloud-run). Make the lists in advance, because tastes in games change over weeks, and hide what the customer already bought when you show the list. A possible rule for rolling back: more than 1% of requests fail for five minutes, or one of us finds three nonsense lists among ten test customers.

</details>
