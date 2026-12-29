# 1-5: Cloud Run, and going back

*Week 4, together, about 4 hours. No code. You need 1-3 and 1-4 first, and the made-up recommendation file is fine for a first try. You're done when `python src/gamerec/smoke.py <URL> artifacts/recommendations.jsonl` finds no problems.*

We put the API on the internet, break it on purpose, and go back to the version that worked. One of us types and the other reads the output, and we swap at every step. At the end each of us does it once alone.

One warning first. We checked these commands against the documentation, but nobody has run them on a real Google Cloud project yet. If you get an error, copy the exact message before you try to fix it.

## Why Cloud Run?

| | Good | Bad |
|---|---|---|
| Cloud Run (we use this) | No servers, stops when nobody calls it, public URL right away | The first request after a break is slow |
| Kubernetes on GKE | Full control, good for many services | You pay for machines that sit and wait. We try it on a laptop in [1-7](1-7_kubernetes.md) |
| One virtual machine | Easy to understand | Updates, crashes and certificates are your problem |

## Setting up the project (1 h)

Create a project, link a billing account, and set a budget alert under Billing. The alert only sends you an email, it doesn't stop the charges. Then install the [gcloud CLI](https://cloud.google.com/sdk/docs/install).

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

`--allow-unauthenticated` means anybody can call the URL, so make sure you both want that. `--max-instances 2` keeps the bill small if a lot of requests come in. And the image has the recommendation file inside, so leave the image registry private, which it is by default.

## Breaking it (1 h)

Write down one number that would make you go back. Then deploy something that starts fine but gives wrong answers. For example, comment out the popular fallback in `recommend_for_user`, build it as `v2` and deploy it. Does the smoke test notice? Now go back:

```bash
gcloud run revisions list --region "$REGION" --service game-recs
gcloud run services update-traffic game-recs --region "$REGION" --to-revisions PREVIOUS_REVISION=100
```

Careful, the traffic now stays on that revision. Your next deployment won't get any until you run the same command with `--to-latest`.

## Measuring (1 h)

```bash
python scripts/time_requests.py https://<your service>/recommendations/<a user ID>
```

Leave the service alone for 20 minutes before this, so you also see how long a start from zero takes. Then find the response time, the errors and the number of instances in the Google Cloud console, and fill in [`project/03_speed_and_cost.md`](../project/03_speed_and_cost.md).

## If something goes wrong

| You see | Look here first |
|---|---|
| `exec format error` | You built on a Mac with an Apple chip and left out `--platform linux/amd64` |
| "The container failed to start" | The Cloud Run logs. A missing file or an unfinished TODO stops the server right at the start |
| The smoke test gets 403 | `--allow-unauthenticated` was missing |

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
