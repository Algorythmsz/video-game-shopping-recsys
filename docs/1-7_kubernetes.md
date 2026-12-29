# 1-7: The same API on Kubernetes

*Week 4, together, about 4 hours. Code: four blanks in [`app.yaml`](../deploy/kubernetes/app.yaml). Tests: `python scripts/course.py check 1-7`, then the lab below. You need the image from 1-4, and the made-up recommendation file is enough.*

We take the image we just put on Cloud Run and run it again in a small Kubernetes cluster on our own laptop. It's free and you don't need a cloud account. Then we kill things and watch what happens.

Do we need Kubernetes for this project? No. Cloud Run is the better choice for one small service, and the public URL stays there. But many ML teams run on Kubernetes, and once you've set up probes, limits and rollouts yourself you understand much better what Cloud Run was doing for you.

We won't touch Helm, ingress, autoscaling or a real cloud cluster.

Before you start: a real Kubernetes API server (version 1.38) accepted these files, but we couldn't start a cluster with running pods where we prepared this. So wherever it says "expected" below, that's what should happen. Nobody has seen it happen yet. If you get an error, copy it exactly.

## Does it run on your laptop? (15 min, do this on day one)

Install [Docker Desktop](https://docs.docker.com/desktop/setup/install/mac-install/), start it, and give it memory under Settings → Resources. We think 4 GB is enough. The [kind guide](https://kind.sigs.k8s.io/docs/user/quick-start/) asks for 6 to 8 GB, but only if you build your own node images.

```bash
docker info --format '{{.NCPU}} CPUs, {{.MemTotal}} bytes of memory'
brew install kind kubectl
kind create cluster --name try --wait 120s
kubectl --context kind-try get nodes          # expected: one node with status Ready
kind delete cluster --name try
```

If the node isn't `Ready`, sort that out before going on. Usually it's too little memory, or Docker Desktop is still starting.

## What Kubernetes does

With `docker run` you give an order: start this container. With Kubernetes you describe what you want, say two running copies of this container. It keeps comparing that with what's really there and fixes the difference. That's more or less the whole idea.

| Word | What it is |
|---|---|
| Pod | One running copy of your container |
| Deployment | What you want: which image, how many copies, how to replace them |
| Service | One fixed address in front of all copies |
| Node | A machine that runs pods. Here it's a Docker container made by kind |
| kind | "Kubernetes in Docker", a cluster for learning and testing |

And next to Cloud Run:

| | Cloud Run | Kubernetes |
|---|---|---|
| You describe | An image and a few settings | Copies, probes, resources, network |
| When nobody calls it | Goes down to zero, costs almost nothing | The machines keep running and you keep paying |
| Good for | A few web services | Many services, long jobs, GPUs, a team that looks after it |

We use kind because the whole cluster is one file you can delete and create again. Minikube or the cluster inside Docker Desktop would work too.

## Filling in the file (1.5 h)

| Blank | What it has to do |
|---|---|
| 1-7.1 | Run 2 copies. During an update there are never fewer than 2 ready, and one extra is allowed |
| 1-7.2 | Readiness asks `/health` every 2 seconds whether this pod may get requests. Liveness asks `/health` less often whether it should be restarted |
| 1-7.3 | Reserve a tenth of a CPU and enough memory for each pod, and set an upper limit for memory |
| 1-7.4 | Send requests to pods with the label `app: api`. The container listens on 8080, and `kind.yaml` expects the Service on node port 30080 |

Take out each `# TODO` comment once its lines are there. How much memory is enough? We measured about 255 MB at the peak, on Linux, with made-up lists for 94,800 users, which is as many as in the real data.

## Starting it (30 min)

Stop the container from 1-4 first, both want port 8080.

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

Expected: a new pod shows up both times without you doing anything. The polite way shouldn't lose a request, the other one may lose a few. Write down both numbers.

## A good update and a bad one (1 h)

```bash
bash scripts/kind_deploy.sh v2                # a good update, with requests still running

kubectl set image deployment/api api=game-recs:missing      # a bad one: this image does not exist
kubectl rollout status deployment/api --timeout=30s             # expected: it gives up waiting
kubectl get pods                                                # expected: 2 old pods still run
kubectl rollout undo deployment/api
kubectl rollout status deployment/api
```

The bad update shouldn't cost a single request, because the old pods stay until a new one is ready. Which of your four blanks takes care of that?

`rollout undo` changes the cluster but not your file. In a real team you'd fix the file as well, or the next deployment brings the mistake right back.

## One more thing to break (30 min)

Pick one. Say what you think will happen, then try it and undo it.

- Set the memory limit and request to `40Mi` and apply the file. What reason does `kubectl describe pod` give?
- Point only the readiness probe at `/nothing`, then only the liveness probe. What's the difference?

If you're short on time, skip this part. Delete the cluster at the end:

```bash
kind delete cluster --name games
```

## If you're stuck

1. `replicas` and `strategy` are on the same level as `selector`. The two numbers go under `strategy.rollingUpdate`.
2. A probe looks like `readinessProbe: { httpGet: { path: ..., port: ... }, periodSeconds: ... }`. Without `initialDelaySeconds` it starts right away.
3. `100m` is a tenth of a CPU. `requests` is what the pod is promised, `limits` is where it gets stopped.
4. `kubectl explain deployment.spec.strategy` prints the documentation of any field.
5. If the Service finds no pods, compare its `selector` with the pod labels: `kubectl get endpointslices -l kubernetes.io/service-name=api`.

## Interview questions

- What's the difference between a readiness and a liveness probe? What happens if liveness also checks the database, and the database is down?
- What happens to a pod that uses more memory than its limit? And more CPU than its request?
- How does a rolling update avoid downtime, and when doesn't it?
- Why did you choose Cloud Run for the public version?
