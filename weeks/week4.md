# Week 4. Online: Docker, Cloud Run and Kubernetes

**Jan 25 to Jan 31** · Recommender developer about 15 h · AI tools developer about 15 h

**By the end of this week:** Anyone can open a URL and get recommendations, and you have run the same service on Kubernetes.

Deploying early shows problems that a notebook hides. Every later model only replaces one file of a service that already runs.

## 1. Study and decide

**In plain words:** The service does not think when a request arrives. It looks up a list that was computed earlier, so it is fast and rarely breaks.

- **Read:** Steps 9 and 11 of the [study guide](../study/README.md)
- **Discuss, 45 minutes:** [Where do we run it, and when do we compute?](../discussions/week4.md)
- **Decide before you build:**
  - One number that makes you go back to the old version
  - Who may call the public URL, and what that could cost
  - Whose cloud account pays, and the budget alert

## 2. Build

**You do everything this week together.** One types, the other checks, and you swap at every step. At the end each of you deploys once alone, from an empty terminal. Do the 15-minute Kubernetes quick check on the first day.

| Who | Exercise | You write | Time |
|---|---|---|---|
| **Together** | [1-4. Docker and a deployment check](../docs/1-4_docker.md) | [`smoke.py`](../src/gamerec/smoke.py) (1 blank) | 3 h |
| **Together** | [1-5. Cloud Run and a rollback](../docs/1-5_cloud_run.md) | No code. Follow the guide | 4 h |
| **Together** | [1-7. The API on Kubernetes](../docs/1-7_kubernetes.md) | [`app.yaml`](../deploy/kubernetes/app.yaml) (4 blanks) | 4 h |
| **Together** | Measure speed and cost. One page: response times, memory, cost a month, and when you would choose something else. | [`03_speed_and_cost.md`](../project/03_speed_and_cost.md) | 1.5 h |

Each blank is a `# TODO` in the file. Replace it, then run the tests:

```bash
python scripts/course.py check 4        # the whole week
python scripts/course.py check 1-4      # one exercise
```

**Commands you will need:**

```bash
docker build -f deploy/Dockerfile -t game-recs .
python scripts/time_requests.py https://<your service>/recommendations/<user>
bash scripts/kind_deploy.sh
python scripts/watch_requests.py http://127.0.0.1:8080/recommendations/<user> --seconds 60
```

## 3. Check each other

Read and approve the other’s pull request. [How to do it](../docs/working_together.md) takes five minutes to read.

**The recommender developer checks:**

- [ ] Watch the other deploy alone. Say nothing unless something would cost money or publish data.

**The AI tools developer checks:**

- [ ] Watch the other deploy alone. Say nothing unless something would cost money or publish data.

## 4. Done when

- [ ] `python scripts/course.py check 4` passes.
- [ ] The public URL works on a phone, and shows only product number, name and score.
- [ ] Each of you has deployed alone and rolled back once.
- [ ] On Kubernetes the API kept answering while one copy was stopped.
- [ ] `project/03_speed_and_cost.md` is filled in.
- [ ] Each of you explained **the other’s** part in five minutes.
- [ ] The week is recorded in [`06_weekly_record.md`](../project/06_weekly_record.md).

**Interview question:** Why did you deploy before improving the model?

---

[← Week 3](week3.md) · [All weeks](README.md) · [Week 5 →](week5.md)
