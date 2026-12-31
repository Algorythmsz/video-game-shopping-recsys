# 1-5b: Cloud Run, a public URL (optional)

*Optional, about 4 hours. It isn't in the schedule, and nothing depends on it. No code. You need 1-3, 1-4, and 1-5 first, and the sample recommendation file is fine for a first try. You're done when `python src/gamerec/smoke.py <URL> artifacts/recommendations.jsonl` finds no problems.*

In [1-5](1-5_docker_compose.md) the API ran locally. Here we put it on the internet, break it on purpose, and roll back to the version that worked. One of us types while the other reads the output, swapping at every step. At the end, each of us runs through it once solo.

One heads-up first: we checked these commands against the documentation, but nobody has run them on a real Google Cloud project yet. If you hit an error, copy the exact message before trying to fix it.

## Why Cloud Run?

| | Good | Bad |
|---|---|---|
| Docker Compose locally (the default path, [1-5](1-5_docker_compose.md)) | Free, no cloud account needed | No public URL |
| Cloud Run (this guide) | Serverless, scales to zero when idle, public URL right away | Cold starts make the first request after an idle period slow |
| Kubernetes on GKE | Full control, great for multiple services | You pay for idle nodes. You can try it locally in [1-7](1-7_kubernetes.md) |
| Single virtual machine | Easy to understand | Updates, crashes, and TLS certificates are your responsibility |

## Setting up the project (1 h)

Create a project, link a billing account, and set a budget alert under Billing. The alert only sends an email—it doesn't stop charges. Then install the [gcloud CLI](https://cloud.google.com/sdk/docs/install).

```bash
gcloud auth login
export PROJECT_ID=your-project-id REGION=us-central1
gcloud config set project "$PROJECT_ID"
gcloud services enable run.googleapis.com artifactregistry.googleapis.com
gcloud artifacts repositories create games --repository-format docker --location "$REGION"
gcloud iam service-accounts create api-runtime        # the API runs under this name and gets no permissions at all
```

## First deployment (1 h)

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

`--allow-unauthenticated` means anyone can call the URL, so make sure you both want that. `--max-instances 2` caps costs if traffic spikes. Since the image contains the recommendation file, keep the Artifact Registry repository private (the default).

## Breaking it (1 h)

Write down one threshold that would trigger a rollback. Then deploy a version that starts cleanly but returns wrong answers—for example, comment out the popular fallback in `recommend_for_user`, build it as `v2`, and deploy it. Does the smoke test catch it? Now roll back:

```bash
gcloud run revisions list --region "$REGION" --service game-recs
gcloud run services update-traffic game-recs --region "$REGION" --to-revisions PREVIOUS_REVISION=100
```

Be careful: traffic now stays pinned to that revision. Your next deployment won't receive traffic until you run the same command with `--to-latest`.

## Measuring (1 h)

```bash
python scripts/time_requests.py https://<your service>/recommendations/<a user ID>
```

Leave the service idle for 20 minutes before running this so you also measure a cold start from zero. Then check the response times, error counts, and instance count in the Google Cloud console, and fill in [`project/03_speed_and_cost.md`](../project/03_speed_and_cost.md).

## If something goes wrong

| You see | Look here first |
|---|---|
| `exec format error` | You built on an Apple Silicon Mac and omitted `--platform linux/amd64` |
| "The container failed to start" | Cloud Run logs—a missing file or unfinished TODO crashes the server on startup |
| Smoke test returns 403 | `--allow-unauthenticated` was missing |

## Cleaning up

```bash
gcloud run services delete game-recs --region "$REGION"
gcloud artifacts repositories delete games --location "$REGION"
```

## Interview questions

- Why did you deploy before improving the model?
- Why does the API run under an account that has no permissions?
- The smoke test runs when users can already see the new version. How would you change that?

Docs we used: [deploying](https://docs.cloud.google.com/run/docs/deploying), [container requirements](https://docs.cloud.google.com/run/docs/container-contract), [pricing](https://cloud.google.com/run/pricing)
