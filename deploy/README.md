# Deployment

We run the recommendation API locally with Docker Compose. The same Docker image works unmodified on Cloud Run and Kubernetes—optional guides are included for both.

```mermaid
flowchart LR
    f[("recommendations.jsonl")] --> image["Image game-recs"]
    api["api.py"] --> image
    image --> compose["Docker Compose: local"]
    image -.-> run["Cloud Run: optional"]
    image -.-> kind["Kubernetes lab: optional"]
```

| File | Purpose | Status |
|---|---|---|
| [`Dockerfile`](Dockerfile) | Packages the FastAPI service alongside a recommendation file | Given |
| [`Dockerfile.dockerignore`](Dockerfile.dockerignore) | Allowlists only four files so reviews and secrets can't leak into the image | Given |
| [`compose.yaml`](compose.yaml) | Local Compose service config: version tag, port mapping, health check, memory limit | Given |
| [`kubernetes/app.yaml`](kubernetes/app.yaml) | Kubernetes manifest: replicas, probes, memory limits, and service routing | Optional (1-7) |
| [`kubernetes/kind.yaml`](kubernetes/kind.yaml) | Local `kind` cluster configuration | Given, optional |
| [`postgres/compose.yaml`](postgres/compose.yaml) | Local PostgreSQL + pgvector container (for exercise 3-7; not wired to the API) | Given |

Guides: [Docker](../docs/1-4_docker.md), [Docker Compose](../docs/1-5_docker_compose.md), [PostgreSQL](../docs/3-7_postgres.md). Optional: [Cloud Run](../docs/1-5b_cloud_run.md), [Kubernetes](../docs/1-7_kubernetes.md).
