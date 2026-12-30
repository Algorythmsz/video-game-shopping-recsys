# Why we picked these tools

For every part of the project there were several tools we could have used. Here's what else exists, why we took this one, and what would make us change our mind. Where we say something is fast or cheap without a source, that's our rough judgement.

## Data and models

| Part | We use | Others | Why | We'd switch when |
|---|---|---|---|---|
| Dataset | Amazon Reviews 2023, video games | MovieLens (no reasons), Steam reviews (play time, but one platform), H&M (no reviews), KuaiRand (clicks, but no text) | Ratings, review text, product facts and prices in one place. We need the reviews, because that's where people say why they like something | We need clicks or a clear license |
| Tables | pandas and Parquet | Polars (faster), DuckDB (SQL), Spark (many machines) | 815,000 ratings fit in memory, and we both know it | The data no longer fits in memory |
| First model | ALS, written by us | implicit or LightFM (libraries), item similarity | We learn how it works, and it's a strong baseline | It has to go into production quickly. Then we'd take a library |
| Second model | Two-Tower in PyTorch | SASRec (learns the order of purchases), graph networks | Accepts descriptions and pictures, so new products get a chance | The order of purchases turns out to matter |
| Ranking | LightGBM, LambdaRank | XGBoost, CatBoost, DCN (deep) | Trains in seconds on small tables, learns the order directly | We have clicks and millions of rows |
| Pictures | CLIP ViT-B/32 | SigLIP 2, DINOv3 | Small and simple. See [embeddings](embeddings.md) | We want better quality or other languages |

## Service and deployment

| Part | We use | Others | Why | We'd switch when |
|---|---|---|---|---|
| API | FastAPI | Flask, Django, gRPC | Checks inputs from type hints and writes its own docs page | Other services need very fast internal calls |
| When to compute | In advance | On request | Fast, and still answers when the model is broken | Tastes change within one visit |
| Where the lists are | One file in the image | PostgreSQL, Redis | Nothing to run or pay for, and hard to break. In [3-7](3-7_postgres.md) we also try PostgreSQL on our own computers | Lists have to change without a deployment |
| Database exercise | PostgreSQL with pgvector, in Docker | SQLite, MySQL, Qdrant | Widely used, and it does tables and vectors in one place | Millions of vectors, or very many searches at once |
| Package | Docker | Cloud Run buildpacks | The same image runs locally, on Cloud Run and on Kubernetes | Almost never |
| Public service | Cloud Run | GKE, a virtual machine, AWS App Runner | Costs almost nothing without traffic, and gives a URL at once | Several services must run all the time |
| Kubernetes lab | kind | minikube, the cluster in Docker Desktop, GKE | Free, and one file describes the cluster | We want to try a real cluster |

## Search and AI

| Part | We use | Others | Why | We'd switch when |
|---|---|---|---|---|
| Keyword search | BM25 | Elasticsearch, SQLite full text | Finds exact words, works in memory, easy to explain | Many users search at once |
| Vector search | NumPy, exact | FAISS, an approximate index, pgvector, Qdrant, Milvus | 26,000 products isn't much, and exact search misses nothing. We try pgvector on the reviews in [3-7](3-7_postgres.md) | Millions of vectors, or many updates a day |
| Agent | A loop we write ourselves | LangGraph, vendor agent kits | We see every step, and we can limit and test it | The flow gets many branches or must survive restarts |
| Taste text | Written once in advance, with the review behind every line | Give the LLM the latest reviews each time, or fine-tune a model | Shorter prompts, and every claim can be checked | Customers have too few reviews for a summary |
| Order of the 20 | Four ways compared | Trust the LLM | Finding out is the point of the project | |

## What we left out

Feast and Redis for live features, ONNX for faster models, Airflow and MLflow for automatic retraining, Prometheus and Grafana for our own monitoring. A real team would need most of these. We don't have room for them in eight weeks, and nothing here changes fast enough to need them yet. They're on the list of [things for later](../README.md#later).
