# Speed and cost of the first deployment

We measure this together in week 4. One page is enough.

| What | Measured | Command or screen |
|---|---|---|
| First request after startup | [[ ]] ms | `python scripts/time_requests.py <url>` |
| Next 100 requests: median and p95 | [[ ]] ms, [[ ]] ms | same command |
| Image size | [[ ]] MB | `docker images game-recs` |
| Memory usage after the requests above | [[ ]] MB | `docker stats --no-stream` |
| Time to roll back to the previous version | [[ ]] s | stopwatch |
| Failed requests during a crash and restart | [[ ]] | `python scripts/watch_requests.py <url>` |

We measured on [[which computer]], on the same machine as the service, so network latency over the internet isn't included. Real users would see higher latency.

## Cost per month

| | Requests per month (assumed) | Cost | Source |
|---|---|---|---|
| Our demo, locally | [[ ]] | $0 | |
| The same on Cloud Run (estimated) | [[ ]] | [[ ]] | [Cloud Run pricing](https://cloud.google.com/run/pricing) |
| The sample shop, 40,000 visitors a day | [[ ]] | [[ ]] | |

## What we'd do

- We roll back when [[one number]]
- We'd move to Cloud Run when [[ ]], and to Kubernetes when [[ ]]
