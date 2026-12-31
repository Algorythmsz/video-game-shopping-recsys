# Technology Choices

This document summarizes the key tooling and architecture decisions across the project, the alternatives evaluated, and the conditions under which a production team would switch. Performance and cost notes without citations reflect engineering estimates.

## Data & Modeling

| Component | Chosen | Alternatives | Rationale | Switch Trigger |
|---|---|---|---|---|
| Dataset | Amazon Reviews 2023 (Video Games) | MovieLens (no review text), Steam (single platform), H&M (no reviews), KuaiRand (clicks only) | Combines ratings, review text, product metadata, and prices—essential for testing review-grounded reranking | Click/impression logs or a permissive redistribution license are required |
| Dataframes & Storage | pandas + Parquet | Polars, DuckDB, Spark | 815K ratings fit comfortably in memory; low friction for both engineers | Dataset exceeds single-machine memory |
| First Retrieval Model | ALS (from scratch) | `implicit`, LightFM, item-item similarity | Strong collaborative baseline while building intuition for sparse matrix factorization | Fast production delivery is prioritized over learning |
| Second Retrieval Model | Two-Tower (PyTorch) | SASRec (sequential), GNNs | Incorporates text and image embeddings to support cold-start items | Sequential purchase order proves critical |
| Ranking Model | LightGBM (LambdaRank) | XGBoost, CatBoost, DCN | Trains in seconds on tabular features and optimizes ranking order directly | Millions of rows with dense click/impression logs |
| Image Embeddings | CLIP ViT-B/32 | SigLIP 2, DINOv3 | Compact, widely understood multimodal baseline (see [`embeddings.md`](embeddings.md)) | Higher visual accuracy or multilingual support is needed |

## Serving & Infrastructure

| Component | Chosen | Alternatives | Rationale | Switch Trigger |
|---|---|---|---|---|
| API Framework | FastAPI | Flask, Django, gRPC | Built-in type-hint validation and automatic OpenAPI docs | Low-latency internal service-to-service RPC |
| Scoring Strategy | Offline batch precomputation | Real-time online inference | Predictable low latency and resilience to training/model failures | User preferences shift significantly within a single session |
| Recommendation Store | JSONL artifact bundled in image | PostgreSQL, Redis | Zero runtime dependencies and simple rollbacks; PostgreSQL is explored separately in [3-7](3-7_postgres.md) | Recommendations must update independently of container releases |
| Database Lab | PostgreSQL + `pgvector` (Docker) | SQLite, MySQL, Qdrant | Industry-standard RDBMS supporting both relational tables and vector search in one engine | Tens of millions of vectors or high concurrent vector QPS |
| Packaging | Docker | Cloud Run buildpacks | Identical runtime across laptops, Cloud Run, and Kubernetes | Rarely |
| Local Orchestration | Docker Compose | Cloud Run, GKE, VM | Zero cloud cost; single config for versioning, health checks, and rollbacks | External users need a public URL (see optional [Cloud Run](1-5b_cloud_run.md) guide) |
| Kubernetes Lab (Optional) | `kind` | minikube, Docker Desktop K8s, GKE | Free, declarative local cluster in one config file | Testing against a managed cloud cluster |

## Retrieval & AI Layer

| Component | Chosen | Alternatives | Rationale | Switch Trigger |
|---|---|---|---|---|
| Lexical Search | BM25 (in-memory) | Elasticsearch, SQLite FTS | Exact keyword matching with zero external infrastructure and clear scoring | High concurrent search traffic or large document indexes |
| Vector Search | Exact NumPy cosine search | FAISS, HNSW/ANN, pgvector, Qdrant, Milvus | At 26K products, exact search is fast with zero recall loss; `pgvector` is benchmarked in [3-7](3-7_postgres.md) | Millions of vectors or frequent real-time index updates |
| Agent Orchestration | Custom Python loop (~25 lines) | LangGraph, vendor agent SDKs | Full visibility into every turn, strict cost/step caps, and straightforward unit testing | Complex multi-branch workflows or durable resumable state |
| User Taste Representation | Precomputed, quote-backed taste text | Passing raw reviews per request; fine-tuning | Shorter prompts and programmatic verification of every claim | Too few reviews per user to form a meaningful summary |
| Reranking Strategy | Controlled four-way ablation | Defaulting to an LLM | Measuring whether LLM complexity pays off is the core objective | — |

## Deliberately Omitted

Feature stores (Feast/Redis), ONNX model optimization, workflow orchestrators and experiment trackers (Airflow/MLflow), and observability stacks (Prometheus/Grafana) are out of scope for an eight-week build. See the [backlog of future work](../README.md#later) for prioritized next steps.
