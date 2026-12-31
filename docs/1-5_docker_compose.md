# 1-5: Docker Compose and rollbacks

*Week 4, together, about 3 hours. No code. You need 1-3 and 1-4 first, and the sample recommendation file is fine for a first try. You're done when `python src/gamerec/smoke.py http://127.0.0.1:8080 artifacts/recommendations.jsonl` finds no problems, and each of us has rolled back to an older version once.*

In 1-4 we started the container manually. Now we define how it runs in a single file so both of us launch it the exact same way. Then we break it on purpose and roll back to the version that worked. One of us types while the other reads the output, swapping at every step. At the end, each of us runs through it once solo.

## Why Docker Compose?

We want to start small. This costs nothing and needs no cloud account, while still letting us practice the parts that matter: versioning, health checks, a bad release, and rollbacks.

| | Good | Bad |
|---|---|---|
| Docker Compose locally (we use this) | Free, one file, one command | No public URL, and it stops when the laptop sleeps |
| Cloud Run | Public URL, no servers to manage | Needs a billing account. Optional, in [1-5b](1-5b_cloud_run.md) |
| Kubernetes | Multiple replicas, zero-downtime updates | A lot to learn for one service. Optional, in [1-7](1-7_kubernetes.md) |

The Docker image stays the same across all three, so we can move later without changing the API.

## Starting it (30 min)

Stop the container from 1-4 first—both want port 8080. Read [`deploy/compose.yaml`](../deploy/compose.yaml) and explain what each line does. Then:

```bash
python scripts/make_sample_recommendations.py                    # only if you have no recommendation file yet
docker compose -f deploy/compose.yaml up -d --build --wait       # returns when /health answers
python src/gamerec/smoke.py http://127.0.0.1:8080 artifacts/recommendations.jsonl
```

These help when something is wrong, so try them while everything works:

```bash
docker compose -f deploy/compose.yaml ps
docker compose -f deploy/compose.yaml logs api --tail 20
```

## Crashing it (30 min)

Keep requests running in a second terminal:

```bash
python scripts/watch_requests.py http://127.0.0.1:8080/recommendations/SAMPLEUSER0000 --seconds 60
```

Then stop the program inside the container:

```bash
docker compose -f deploy/compose.yaml exec api sh -c 'kill 1'
```

It should restart automatically. Which line in the file takes care of that? Write down how many requests failed—since there's only one replica, some will.

## A bad release and rollback (1 h)

Write down one threshold that would trigger a rollback. Then build a version that starts cleanly but returns wrong answers—for example, comment out the popular fallback in `recommend_for_user`, and release it as `v2`:

```bash
VERSION=v2 docker compose -f deploy/compose.yaml up -d --build --wait
```

Compose reports it as healthy. Does the smoke test catch the bug? Now roll back while requests are still running:

```bash
VERSION=v1 docker compose -f deploy/compose.yaml up -d --no-build --wait
```

`--no-build` is critical: without it, you'd rebuild the broken code and tag it `v1`. And if you omit `VERSION`, it defaults to `v1`, so always pass it explicitly. Undo the code change afterward.

## From a phone, and measuring (1 h)

By default, only your own laptop can reach the API. On a network you trust—at home, for example—open it to other devices:

```bash
BIND=0.0.0.0 VERSION=v1 docker compose -f deploy/compose.yaml up -d --no-build --wait
ipconfig getifaddr en0        # your address in the Wi-Fi, on a Mac
```

Open `http://<that address>:8080/recommendations/SAMPLEUSER0000` on a phone on the same Wi-Fi. It should only show the product ID, title, and score. Afterward, rerun the `v1` rollback command from "A bad release and rollback" without `BIND` to close external access.

```bash
python scripts/time_requests.py http://127.0.0.1:8080/recommendations/SAMPLEUSER0000
docker stats --no-stream
```

Fill in [`project/03_speed_and_cost.md`](../project/03_speed_and_cost.md).

## If something goes wrong

| You see | Look here first |
|---|---|
| `port is already allocated` | Something else is using 8080—often the container from 1-4 |
| `container ... is unhealthy`, or it keeps restarting | `logs api`. A missing file or an unfinished TODO crashes the server on startup |
| `artifacts/recommendations.jsonl` not found while building | Run `make_sample_recommendations.py` |
| The phone can't reach it | Same Wi-Fi? Is the firewall prompting for permission? Some guest networks isolate devices |

## Cleaning up

```bash
docker compose -f deploy/compose.yaml down
```

## Interview questions

- Why did you deploy before improving the model?
- The container was healthy and the answers were wrong. How can that be, and what catches it?
- What would have to change before you'd leave Docker Compose?

Docs we used: [Compose file](https://docs.docker.com/reference/compose-file/services/), [`docker compose up`](https://docs.docker.com/reference/cli/docker/compose/up/)
