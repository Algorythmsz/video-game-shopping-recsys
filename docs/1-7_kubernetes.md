# 1-7: The same API on Kubernetes (optional)

*Optional, about 4 hours. It isn't in the schedule, and nothing depends on it. Code: four blanks in [`app.yaml`](../deploy/kubernetes/app.yaml). Tests: `python scripts/course.py check 1-7`, then the lab below. You need the image from 1-4, and the sample recommendation file is enough.*

We take the same image we ran with Docker Compose and deploy it in a small local Kubernetes cluster on our laptop. It's free and requires no cloud account. Then we deliberately break things and watch how Kubernetes responds.

Do we need Kubernetes for this project? No. Docker Compose is plenty for one small service running locally, and for a public URL Cloud Run would be the simpler choice. Still, many ML teams run on Kubernetes, and it gives us something Compose can't: rolling out a new version with zero downtime.

We won't touch Helm, ingress, autoscaling, or a real cloud cluster.

Before you start: a real Kubernetes API server (version 1.38) validated these manifests, but we couldn't spin up a cluster with running pods where this guide was prepared. So wherever it says "expected" below, that's what should happen—nobody has observed it live yet. If you hit an error, copy the exact message.

## Does it run on your laptop? (15 min, do this on day one)

Install [Docker Desktop](https://docs.docker.com/desktop/setup/install/mac-install/), start it, and allocate memory under Settings → Resources. We expect 4 GB to be enough; the [kind guide](https://kind.sigs.k8s.io/docs/user/quick-start/) asks for 6 to 8 GB, but only if you build your own node images.

```bash
docker info --format '{{.NCPU}} CPUs, {{.MemTotal}} bytes of memory'
brew install kind kubectl
kind create cluster --name try --wait 120s
kubectl --context kind-try get nodes          # expected: one node with status Ready
kind delete cluster --name try
```

If the node isn't `Ready`, sort that out before going on. Usually it's too little memory, or Docker Desktop is still starting.

## What Kubernetes does

With `docker run`, you issue an imperative command: start this container. With Kubernetes, you declare the state you want—say, two running copies of this container. It continuously compares that desired state against reality and reconciles any difference. That's more or less the core idea.

| Term | What it is |
|---|---|
| Pod | One running copy of your container |
| Deployment | Your desired state: which image, how many replicas, and how to roll out updates |
| Service | A stable network address in front of all replicas |
| Node | A machine that runs pods—here, a Docker container managed by kind |
| kind | "Kubernetes in Docker," a local cluster for learning and testing |

And compared with Cloud Run:

| | Cloud Run | Kubernetes |
|---|---|---|
| You describe | An image and a few settings | Replicas, probes, resource limits, networking |
| When idle | Scales down to zero, costing almost nothing | Nodes keep running and billing continues |
| Good for | A few web services | Many services, long-running jobs, GPUs, and a team maintaining it |

We use kind because the whole cluster is defined in one file that you can tear down and recreate at will. Minikube or Docker Desktop's built-in cluster would work too.

## Filling in the file (1.5 h)

| Blank | What it has to do |
|---|---|
| 1-7.1 | Run 2 replicas. During an update, never drop below 2 ready pods, and allow at most 1 extra |
| 1-7.2 | Readiness checks `/health` every 2 seconds to decide whether this pod should receive traffic. Liveness checks `/health` less often to decide whether it should be restarted |
| 1-7.3 | Request a tenth of a CPU and enough memory for each pod, and set an upper limit on memory |
| 1-7.4 | Route traffic to pods with the label `app: api`. The container listens on 8080, and `kind.yaml` expects the Service on node port 30080 |

Remove each `# TODO` comment once you fill in its lines. How much memory is enough? We measured about 255 MB peak on Linux with synthetic sample lists for 94,800 users—the same count as in the real dataset.

## Starting it (30 min)

Stop the service from 1-5 first with `docker compose -f deploy/compose.yaml down`, since both use port 8080.

```bash
python scripts/make_sample_recommendations.py      # only if you have no recommendation file yet
bash scripts/kind_deploy.sh
python src/gamerec/smoke.py http://127.0.0.1:8080 artifacts/recommendations.jsonl
```

These are the commands you'll use when something is wrong, so try them now while everything works:

```bash
kubectl config use-context kind-games     # so the commands below reach this cluster
kubectl get pods -o wide
kubectl describe deployment api
kubectl logs -l app=api --tail 20
```

## Killing a pod (30 min)

Keep requests running in a second terminal, and watch the pods in a third with `kubectl get pods -w`.

```bash
python scripts/watch_requests.py http://127.0.0.1:8080/recommendations/SAMPLEUSER0000 --seconds 120
```

```bash
kubectl get pods                              # copy one pod name
kubectl delete pod <name>                     # it gets time to finish
kubectl delete pod <name of the other> --grace-period=0 --force     # it does not
```

Expected: a replacement pod starts automatically both times. The graceful delete shouldn't drop a single request; the forced delete may drop a few. Record both numbers.

## A good update and a bad one (1 h)

```bash
bash scripts/kind_deploy.sh v2                # a good update, with requests still running

kubectl set image deployment/api api=game-recs:missing      # a bad one: this image does not exist
kubectl rollout status deployment/api --timeout=30s             # expected: it gives up waiting
kubectl get pods                                                # expected: 2 old pods still run
kubectl rollout undo deployment/api
kubectl rollout status deployment/api
```

The bad update shouldn't drop a single request, because the old pods stay up until a new one becomes ready. Which of your four blanks enforces that?

`rollout undo` updates the cluster state, not your YAML file. On a real team you'd fix the manifest too, or the next deployment will bring the bug right back.

## One more thing to break (30 min)

Pick one. Predict what will happen, then try it and undo the change.

- Set the memory limit and request to `40Mi` and apply the file. What reason does `kubectl describe pod` report?
- Point only the readiness probe at `/nothing`, then only the liveness probe. What's the difference?

If you're short on time, skip this part. Delete the cluster when you're done:

```bash
kind delete cluster --name games
```

## If you're stuck

1. `replicas` and `strategy` sit at the same indentation level as `selector`. The two numbers go under `strategy.rollingUpdate`.
2. A probe looks like `readinessProbe: { httpGet: { path: ..., port: ... }, periodSeconds: ... }`. Without `initialDelaySeconds`, probing starts right away.
3. `100m` is a tenth of a CPU. `requests` is what the pod is guaranteed, and `limits` is the cap where it gets throttled or killed.
4. `kubectl explain deployment.spec.strategy` prints the documentation for any field.
5. If the Service finds no pods, compare its `selector` with the pod labels: `kubectl get endpointslices -l kubernetes.io/service-name=api`.

## Interview questions

- What's the difference between a readiness and a liveness probe? What happens if liveness also checks the database, and the database is down?
- What happens to a pod that uses more memory than its limit? And more CPU than its request?
- How does a rolling update avoid downtime, and when doesn't it?
- Why isn't Kubernetes your normal way to run the service?
