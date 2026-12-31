# Week 4: deploying it

*Jan 25 to 31, about 10 hours each*

We deploy now, with a model that's only okay. It's a bit uncomfortable, but deployment is where the surprises are, and we'd rather hit them in week 4 than in week 8.

We do the whole week together. One of us types and the other checks, and we swap at every step. At the end, each of us deploys once solo, starting from an empty terminal, so nobody finishes this project having only watched.

There are two steps. First, we package the API into a Docker image. Then Docker Compose runs that image locally, and we practice crashing it, releasing a bad version, and rolling back. We start small: no cloud account and no bill. The same image can move to [Cloud Run](../docs/1-5b_cloud_run.md) for a public URL, or to [Kubernetes](../docs/1-7_kubernetes.md). Those guides are optional if we have extra time.

Read steps 9 and 11 of the [study notes](../study/README.md). The [discussion](../discussions/week4.md) is about where to run things and when to compute them.

## What we need to decide

Which metric threshold would make us roll back to the previous version? And when would running Docker Compose locally stop being enough?

## What we build

| Exercise | File | Time |
|---|---|---|
| [1-4 Docker and a check after deploying](../docs/1-4_docker.md) | [`smoke.py`](../src/gamerec/smoke.py) | 3 h |
| [1-5 Docker Compose and a rollback](../docs/1-5_docker_compose.md) | no code | 3 h |
| Speed and cost, one page | [`03_speed_and_cost.md`](../project/03_speed_and_cost.md) | 1.5 h |

Install Docker Desktop on the first day and check that `docker run --rm hello-world` works.

```bash
python scripts/course.py check 4

docker compose -f deploy/compose.yaml up -d --build --wait
python src/gamerec/smoke.py http://127.0.0.1:8080 artifacts/recommendations.jsonl
python scripts/time_requests.py http://127.0.0.1:8080/recommendations/<user>
python scripts/watch_requests.py http://127.0.0.1:8080/recommendations/<user> --seconds 60
```

When your partner deploys solo, watch and stay quiet unless they're about to publish data.

## Done when

- [ ] `python scripts/course.py check 4` passes
- [ ] the API works on a phone on the same Wi-Fi network and only shows product ID, name, and score
- [ ] each of us has deployed solo and rolled back once
- [ ] the API recovered on its own after a crash
- [ ] `project/03_speed_and_cost.md` is filled in
- [ ] we can both explain every step
- [ ] the week is in the [weekly record](../project/06_weekly_record.md)

Interview question: why did you deploy before improving the model?

[Week 3](week3.md) · [All weeks](README.md) · [Week 5](week5.md)
