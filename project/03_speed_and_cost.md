# Speed and cost of the first deployment

We measure this together in week 4. One page is enough.

| What | Measured | Command or screen |
|---|---|---|
| First request after 20 quiet minutes | [[ ]] ms | `python scripts/time_requests.py <url>` |
| The next 100: middle value, and p95 | [[ ]] ms, [[ ]] ms | the same |
| Size of the image | [[ ]] MB | `docker images game-recs` |
| Highest memory use | [[ ]] MB | Cloud Run metrics |
| Time to go back to the old version | [[ ]] s | stopwatch |
| Failed requests while a pod was stopped | [[ ]] | `python scripts/watch_requests.py <url>` |

We measured from [[place and network]], so the times include the way over the internet.

## Cost per month

| | Requests a month (assumed) | Cost | Source |
|---|---|---|---|
| Our demo | [[ ]] | [[ ]] | [Cloud Run pricing](https://cloud.google.com/run/pricing) |
| The made-up shop, 40,000 visitors a day | [[ ]] | [[ ]] | |

## What we'd do

- Keep one instance always ready, yes or no? [[ ]]
- We roll back when [[one number]]
- We'd move to Kubernetes when [[ ]]
