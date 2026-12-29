# Speed and cost of the first deployment

**When:** week 4, together. **Length:** one page.

| Question | Answer [M] | Command or screen |
|---|---|---|
| First request after 20 quiet minutes | [[ ]] ms | `python scripts/time_requests.py <url>` |
| The next 100: middle value, and p95 | [[ ]] ms, [[ ]] ms | the same |
| Size of the image | [[ ]] MB | `docker images game-recs` |
| Highest memory use | [[ ]] MB | Cloud Run metrics |
| Time to go back to the old version | [[ ]] s | stopwatch |
| Failed requests while a pod was stopped | [[ ]] | `python scripts/watch_requests.py <url>` |

Measured from [[place and network]]. The times include the way over the internet.

## Cost per month

| | Requests a month [A] | Cost | Source |
|---|---|---|---|
| Our demo | [[ ]] | [[ ]] | [Cloud Run pricing](https://cloud.google.com/run/pricing) |
| The invented shop, 40,000 visitors a day | [[ ]] | [[ ]] | |

## What we would do

- **One instance always ready, yes or no?** [[ ]]
- **We roll back when:** [[one number]]
- **We would move to Kubernetes when:** [[ ]]
