# Running the service

One image, three places to run it: our laptops, Cloud Run, and a small Kubernetes cluster to practise on.

```mermaid
flowchart LR
    f[(recommendations.jsonl)] --> image[Image game-recs]
    api[api.py] --> image
    image --> laptop[Your laptop]
    image --> run[Cloud Run: public]
    image --> kind[kind: Kubernetes lab]
```

| File | What it does | Who |
|---|---|---|
| [`Dockerfile`](Dockerfile) | Builds the image from the API and one recommendation file | Given |
| [`Dockerfile.dockerignore`](Dockerfile.dockerignore) | Only lets four files into the image, so no reviews or keys slip in | Given |
| [`kubernetes/app.yaml`](kubernetes/app.yaml) | How the API runs on Kubernetes: copies, health checks, memory, address | Together (1-7) |
| [`kubernetes/kind.yaml`](kubernetes/kind.yaml) | The local cluster | Given |
| [`postgres/compose.yaml`](postgres/compose.yaml) | A local PostgreSQL with pgvector. The service doesn't use it | Given |

Guides: [Docker](../docs/1-4_docker.md), [Cloud Run](../docs/1-5_cloud_run.md), [Kubernetes](../docs/1-7_kubernetes.md), [PostgreSQL](../docs/3-7_postgres.md).
