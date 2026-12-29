# Exercise 1-7. The API on Kubernetes (about 4 hours)

**What you write:** Four blanks in [`deploy/kubernetes/app.yaml`](../deploy/kubernetes/app.yaml)  
**What it needs first:** The image from exercise 1-4. The invented recommendation file is enough.  
**Check:** `python scripts/course.py check 1-7`, then the lab below

You run the same image as on Cloud Run, this time in a small Kubernetes cluster on your own computer. It is free and needs no cloud account. The public URL stays on Cloud Run.

> **Not run yet.** The files were checked by a real Kubernetes API server (version 1.38), and it accepted them. A cluster with running pods could not be started where this exercise was built. The results described in the lab are therefore what should happen, not what was seen. Do the quick check first, and copy any error message exactly as it appears.

## Quick check on a Mac (15 minutes)

Install [Docker Desktop](https://docs.docker.com/desktop/setup/install/mac-install/), start it, and give it memory under **Settings → Resources**. 4 GB should be enough for this lab, which is an estimate. The [kind guide](https://kind.sigs.k8s.io/docs/user/quick-start/) asks for 6 GB, and recommends 8 GB, only for building your own node images.

```bash
docker info --format '{{.NCPU}} CPUs, {{.MemTotal}} bytes of memory'
brew install kind kubectl
kind create cluster --name try --wait 120s
kubectl --context kind-try get nodes          # expected: one node with status Ready
kind delete cluster --name try
```

If the node is not `Ready`, solve this before you go on. Usual causes are too little memory and a Docker Desktop that is still starting.

## The idea

With `docker run` you give an order: start this container. With Kubernetes you describe a goal: two copies of this container should be running. It keeps comparing the goal with reality and repairs the difference.

| Word | Meaning |
|---|---|
| Pod | One running copy of your container |
| Deployment | The goal: which image, how many copies, how to replace them |
| Service | One fixed address in front of all copies |
| Node | A machine that runs pods. Here it is one Docker container, made by kind |
| kind | "Kubernetes in Docker": a cluster for learning and testing |

## Choices

| | Cloud Run | Kubernetes |
|---|---|---|
| You describe | An image and a few settings | Copies, probes, resources and network |
| Without traffic | Scales to zero and costs almost nothing | The machines keep running, and you pay for them |
| Good for | One or a few web services | Many services, long-running jobs, GPUs, a team that runs the platform |

**For this project Cloud Run stays the better choice.** You do this lab because many ML teams run on Kubernetes, and because probes, resource limits and rollouts explain what Cloud Run does for you.

**Why kind?** Minikube and the cluster built into Docker Desktop work too. kind keeps the cluster in one file that you can delete and create again.

## Steps

### 1. Fill in the file (1 hour 30 minutes)

| Blank | What it must do |
|---|---|
| 1-7.1 | Run 2 copies. During an update, never have fewer than 2 ready. One extra copy is allowed |
| 1-7.2 | **Readiness** asks `/health` every 2 seconds: may this pod get requests? **Liveness** asks `/health` less often: should this pod be restarted? |
| 1-7.3 | Reserve a tenth of a CPU and enough memory for each pod, and set an upper limit for memory |
| 1-7.4 | Send requests to the pods with the label `app: api`. The container listens on 8080, and `kind.yaml` expects the Service on node port 30080 |

Remove each `# TODO` comment when its lines are in place. How much memory? With invented lists for 94,800 users, the size of the real data, the server used about 255 MB at its peak in our measurement on Linux.

### 2. Start it (30 minutes)

Stop the container from exercise 1-4 first, because both use port 8080.

```bash
python scripts/make_sample_recommendations.py      # only if you have no recommendation file yet
bash scripts/kind_deploy.sh
python src/gamerec/smoke.py http://127.0.0.1:8080 artifacts/recommendations.jsonl
```

Look around. This is where you look when something is wrong:

```bash
kubectl config use-context kind-games     # so the commands below reach this cluster
kubectl get pods -o wide
kubectl describe deployment api
kubectl logs -l app=api --tail 20
```

### 3. Kill a pod (30 minutes)

Keep requests running in a second terminal, and watch the pods in a third with `kubectl get pods -w`.

```bash
python scripts/watch_requests.py http://127.0.0.1:8080/recommendations/SAMPLEUSER0000 --seconds 120
```

```bash
kubectl get pods                              # copy one pod name
kubectl delete pod <name>                     # it gets time to finish
kubectl delete pod <name of the other> --grace-period=0 --force     # it does not
```

Expected: a new pod appears each time without your help. The first way should lose no request. The second may lose a few. Write down both numbers.

### 4. Update, break it, go back (1 hour)

```bash
bash scripts/kind_deploy.sh v2                # a good update, with requests still running

kubectl set image deployment/api api=game-recs:missing      # a bad one: this image does not exist
kubectl rollout status deployment/api --timeout=30s             # expected: it gives up waiting
kubectl get pods                                                # expected: 2 old pods still run
kubectl rollout undo deployment/api
kubectl rollout status deployment/api
```

The bad update should not cost a single request, because the old pods stay until a new one is ready. Which of your four blanks is responsible for that?

`rollout undo` changes the cluster, not your file. In a real team you would also change the file, or the next deployment brings the mistake back.

### 5. One more fault (30 minutes)

Choose one, predict the result, then try it and undo it.

- Set the memory limit and request to `40Mi` and apply the file. What does `kubectl describe pod` give as the reason?
- Point only the readiness probe at `/nothing`. Then only the liveness probe. How do the two differ?

Remove the cluster when you are finished:

```bash
kind delete cluster --name games
```

## Short on time?

Stop after step 4. Step 5 is the part to drop.

## Hints (take one at a time when stuck)

1. `replicas` and `strategy` are on the same level as `selector`. The two numbers go under `strategy.rollingUpdate`.
2. A probe has the form `readinessProbe: { httpGet: { path: ..., port: ... }, periodSeconds: ... }`. If `initialDelaySeconds` is missing, it starts at once.
3. `100m` means a tenth of a CPU. `requests` is what the pod is promised, `limits` is where it is stopped.
4. `kubectl explain deployment.spec.strategy` prints the documentation of any field.
5. If the Service has no pods behind it, compare its `selector` with the labels of the pods: `kubectl get endpointslices -l kubernetes.io/service-name=api`.

## Interview questions

- What is the difference between a readiness and a liveness probe? What happens if liveness also checks the database, and the database is down?
- What happens to a pod that uses more memory than its limit? And more CPU than its request?
- How does a rolling update avoid downtime, and when does it not?
- Why did you choose Cloud Run for the public version?
