# Week 4: putting it online

*Jan 25 to 31, about 15 hours each*

We deploy now, with a model that's only okay. It's a bit uncomfortable, but deployment is where the surprises are, and we'd rather have them in week 4 than in week 8.

We do the whole week together. One of us types and the other checks, and we swap at every step. At the end each of us deploys once alone, starting from an empty terminal, so that nobody finishes this project having only watched.

There are three steps. First we put the API into a Docker image. Then we run that image on Cloud Run, which gives us a public URL, and practise going back to an older version. After that we run the same image on Kubernetes, in a small cluster on our own laptops. We don't need Kubernetes for one small service and the public one stays on Cloud Run, but a lot of ML teams use it and we want to have seen it work and break.

Read steps 9 and 11 of the [study notes](../study/README.md). The [discussion](../discussions/week4.md) is about where to run things and when to compute them.

## What we need to decide

Which number would make us go back to the old version? Who may call the public URL, and what could that cost us in the worst case? And whose cloud account do we use? Set the budget alert before deploying anything.

## What we build

| Exercise | File | Time |
|---|---|---|
| [1-4 Docker and a check after deploying](../docs/1-4_docker.md) | [`smoke.py`](../src/gamerec/smoke.py) | 3 h |
| [1-5 Cloud Run and a rollback](../docs/1-5_cloud_run.md) | no code | 4 h |
| [1-7 Kubernetes](../docs/1-7_kubernetes.md) | [`app.yaml`](../deploy/kubernetes/app.yaml) | 4 h |
| Speed and cost, one page | [`03_speed_and_cost.md`](../project/03_speed_and_cost.md) | 1.5 h |

The Kubernetes guide starts with a 15-minute check whether a cluster runs on your laptop at all. Do that on the first day.

```bash
python scripts/course.py check 4

docker build -f deploy/Dockerfile -t game-recs .
python scripts/time_requests.py https://<your service>/recommendations/<user>
bash scripts/kind_deploy.sh
python scripts/watch_requests.py http://127.0.0.1:8080/recommendations/<user> --seconds 60
```

When the other person deploys alone, watch and keep quiet, unless something is about to cost money or publish data.

## Done when

- [ ] `python scripts/course.py check 4` passes
- [ ] the public URL works on a phone and only shows product number, name and score
- [ ] each of us has deployed alone and rolled back once
- [ ] on Kubernetes, the API kept answering while one copy was stopped
- [ ] `project/03_speed_and_cost.md` is filled in
- [ ] we can both explain every step
- [ ] the week is in the [weekly record](../project/06_weekly_record.md)

Interview question: why did you deploy before improving the model?

[Week 3](week3.md) · [All weeks](README.md) · [Week 5](week5.md)
