# Why each technology was chosen

For every part: what else exists, how it differs, why this one, and when to change your mind. Costs and speeds without a source are rough judgement.

## Data and models

| Part | Chosen | Alternatives | Why this one | Change it when |
|---|---|---|---|---|
| Dataset | Amazon Reviews 2023, video games | MovieLens (no reasons), Steam reviews (play time, but one platform), H&M (no reviews), KuaiRand (clicks, but no text) | Ratings, review text, product facts and prices in one place. The project needs reviews, because they hold the reasons | You need clicks or a clear licence |
| Tables | pandas and Parquet | Polars (faster), DuckDB (SQL), Spark (many machines) | 815,000 ratings fit in memory, and everybody knows it | The data no longer fits in memory |
| First model | ALS, written yourself | implicit or LightFM (libraries), item similarity | You learn how it works, and it is a strong baseline | You need it in production quickly. Then take a library |
| Second model | Two-Tower in PyTorch | SASRec (learns the order of purchases), graph networks | Accepts descriptions and pictures, so new products get a chance | The order of purchases turns out to matter |
| Ranking | LightGBM, LambdaRank | XGBoost, CatBoost, DCN (deep) | Trains in seconds on small tables, learns the order directly | You have clicks and millions of rows |
| Pictures | CLIP ViT-B/32 | SigLIP 2, DINOv3 | Small and simple. See [Embeddings explained](embeddings.md) | You want better quality or other languages |

## Service and deployment

| Part | Chosen | Alternatives | Why this one | Change it when |
|---|---|---|---|---|
| API | FastAPI | Flask, Django, gRPC | Checks inputs from type hints and writes its own documentation page | Other services need very fast internal calls |
| When to compute | In advance, one file | On request, or in a database | Fast, and still answers when the model is broken | Tastes change within one visit |
| Package | Docker | Cloud Run buildpacks | The same image runs locally, on Cloud Run and on Kubernetes | Almost never |
| Public service | Cloud Run | GKE, a virtual machine, AWS App Runner | Costs almost nothing without traffic, and gives a URL at once | Several services must run all the time |
| Kubernetes lab | kind | minikube, the cluster in Docker Desktop, GKE | Free, and one file describes the cluster | You want to try a real cluster |

## Search and AI

| Part | Chosen | Alternatives | Why this one | Change it when |
|---|---|---|---|---|
| Keyword search | BM25 | Elasticsearch, SQLite full text | Finds exact words, works in memory, easy to explain | Many users search at once |
| Vector search | FAISS, exact | Approximate index, Qdrant, Milvus, pgvector | 26,000 products are few. Exact search misses nothing | Millions of vectors, or many updates a day |
| Agent | A loop written yourself | LangGraph, vendor agent kits | You see every step, and can limit and test it | The flow gets many branches or must survive restarts |
| Taste text | Written once in advance, with the review behind every line | Give the LLM the latest reviews each time, or fine-tune a model | Shorter prompts, and every claim can be checked | Customers have too few reviews for a summary |
| Order of the 20 | Four ways compared | Trust the LLM | The comparison is the point of the project | |

## Left out on purpose

Feast and Redis (live features), ONNX (faster models), Airflow and MLflow (automatic retraining), Prometheus and Grafana (own monitoring). A real team needs them. Eight weeks do not have room for them, and nothing here changes fast enough to need them yet. See "Where to go next" in the [front README](../README.md#where-to-go-next).
