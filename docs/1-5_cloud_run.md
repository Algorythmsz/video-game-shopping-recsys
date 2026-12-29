# Exercise 1-5. Deployment to Cloud Run (about 4 hours)

**You do:** put the API online by hand, break it on purpose and go back.  
**Needed first:** exercises 1-3 and 1-4. The invented recommendation file is fine for a first try.  
**Check:** `python src/gamerec/smoke.py <URL> artifacts/recommendations.jsonl` reports no problems.

One of you types, the other reads the output and checks. Swap at every step. At the end each of you deploys once alone.

> **Not run yet.** The commands were checked against the documentation. They have not been run on a real Google Cloud project. If you get an error, copy the message exactly.

## Options

| | Good | Bad |
|---|---|---|
| **Cloud Run** | No servers, stops when nobody asks, a public URL at once | The first request after a pause is slow |
| Kubernetes on GKE | Full control, many services | You pay for machines that wait. You try it locally in [exercise 1-7](1-7_kubernetes.md) |
| One virtual machine | Simple to understand | Updates, crashes and certificates are your job |

## Steps

### 1. Prepare the project (1 hour)

Create a project, link a billing account and set a budget alert under Billing. **The alert only sends a message. It does not stop charges.** Install the [gcloud CLI](https://cloud.google.com/sdk/docs/install).

```bash
gcloud auth login
export PROJECT_ID=your-project-id REGION=us-central1
gcloud config set project "$PROJECT_ID"
gcloud services enable run.googleapis.com artifactregistry.googleapis.com
gcloud artifacts repositories create games --repository-format docker --location "$REGION"
gcloud iam service-accounts create api-runtime        # the API runs under this name and gets no permissions at all
```

### 2. First deployment (1 hour)

```bash
IMAGE=$REGION-docker.pkg.dev/$PROJECT_ID/games/api:v1
gcloud auth configure-docker "$REGION-docker.pkg.dev"
docker build --platform linux/amd64 -f deploy/Dockerfile -t "$IMAGE" .
docker push "$IMAGE"

gcloud run deploy game-recs --region "$REGION" --image "$IMAGE" \
  --service-account "api-runtime@$PROJECT_ID.iam.gserviceaccount.com" \
  --allow-unauthenticated --min-instances 0 --max-instances 2 --memory 1Gi

python src/gamerec/smoke.py <the URL it printed> artifacts/recommendations.jsonl
```

- `--allow-unauthenticated` lets anyone call the URL. Decide together that this is what you want.
- `--max-instances 2` keeps the bill small when many requests arrive.
- The image contains the recommendation file, so keep the image registry private. It is private by default.

### 3. Break it and go back (1 hour)

Before you start, write down one number that means "roll back now". Then deploy a version that starts but answers wrongly: comment out the popular fallback in `recommend_for_user`, build it as `v2` and deploy it. Does the smoke test notice?

```bash
gcloud run revisions list --region "$REGION" --service game-recs
gcloud run services update-traffic game-recs --region "$REGION" --to-revisions PREVIOUS_REVISION=100
```

While traffic is fixed like this, the next deployment gets none either. When you are done, use `--to-latest`.

### 4. Measure and look (1 hour)

```bash
python scripts/time_requests.py https://<your service>/recommendations/<a user ID>
```

Wait 20 minutes without requests first, so you also see a start from zero. Open the service in the Google Cloud console and find response time, errors and number of instances. Fill in [`project/03_speed_and_cost.md`](../project/03_speed_and_cost.md).

## Where people get stuck

| Symptom | Check first |
|---|---|
| `exec format error` | You built on an Apple chip without `--platform linux/amd64` |
| "The container failed to start" | The Cloud Run logs. A missing file or an open TODO stops the server at the start |
| The smoke test gets 403 | `--allow-unauthenticated` was missing |

## When you are finished with it

```bash
gcloud run services delete game-recs --region "$REGION"
gcloud artifacts repositories delete games --location "$REGION"
```

## Interview questions

- Why did you deploy before improving the model?
- Why does the API run under an account without permissions?
- The smoke test runs after users can already see the new version. How would you change that?

References: [deploying](https://docs.cloud.google.com/run/docs/deploying), [container requirements](https://docs.cloud.google.com/run/docs/container-contract), [pricing](https://cloud.google.com/run/pricing)
