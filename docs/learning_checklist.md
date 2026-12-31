# Learning & Engineering Skills Checklist

This checklist tracks the hands-on engineering skills, tooling, and system-design concepts practiced across the eight-week project. Check items off as you build, review, and verify them—not just after reading about them.

---

## 1. Python Environment, Tooling & Workflow

- [ ] **Modern Python packaging with `uv`**: Create and manage isolated Python 3.13 environments (`uv venv --python 3.13`, `uv venv --clear`) and install packages with `uv pip install -r ... -c constraints.txt`.
- [ ] **Dependency hygiene**: Separate dependencies by runtime role (`requirements.txt`, `-api`, `-models`, `-db`, `-ai`) to keep container images small, while pinning exact transitive versions in `constraints.txt`.
- [ ] **Git branching & PR discipline**: Work on one feature branch per GitHub issue, keep PRs small and scoped, enforce branch protection on `main` (required review + `course` CI check), and never self-merge.
- [ ] **Local PR verification**: Fetch and test another engineer's PR locally (`git fetch origin pull/<N>/head:pr-<N>`, `git switch pr-<N>`) before approving, and write substantive reviews covering edge cases and readability.
- [ ] **Repository & secret hygiene**: Keep unlicensed datasets, review text, images, `.env` files, and API keys out of Git history, tests, issues, and screenshots; use `Co-authored-by` accurately for paired work.
- [ ] **Contract-driven parallel development**: Work independently across module boundaries using explicit file schemas ([`data_formats.md`](data_formats.md)), synthetic sample data (`GAMEREC_HOME=sample`), and mock modes (`--hash`, `--fake`).
- [ ] **Test-driven verification & CI**: Run targeted and weekly test suites (`pytest`, `scripts/course.py check`), verify hand-calculated fixtures, and maintain CI that tests completed exercises without breaking on in-progress stubs.

## 2. Data Engineering & Leakage Prevention

- [ ] **Defensive data loading**: Preserve string IDs with leading zeros (`parent_asin`), parse 13-digit UTC millisecond timestamps accurately, handle duplicate `(user, item)` pairs deterministically, and validate row/user/item counts against published dataset statistics.
- [ ] **Exploratory data analysis (EDA)**: Quantify rating sparsity, median user/item history, cold-start user rates in the test period, metadata completeness (price, platform, description, image URL), and label noise (e.g., 5-star reviews about shipping rather than gameplay).
- [ ] **Understanding dataset sampling bias**: Explain the trade-off between the full dataset and the 5-core subset (dense history for benchmarking vs. overestimating performance on casual/cold-start users).
- [ ] **Chronological splitting & temporal leakage**: Split ratings strictly by timestamp (train / validation / test) rather than randomly, enforce strict `<` cutoffs (`history_end_ms`, `target_time_ms`), and exclude post-hoc aggregate features collected in 2023 (`average_rating`, `rating_number`, `bought_together`, `helpful_vote`).
- [ ] **Columnar & vector storage formats**: Read and write typed Parquet tables, unit-normalized NumPy `.npz` embedding archives, and streaming JSONL artifacts.

## 3. Evaluation, Metrics & Offline vs. Online Testing

- [ ] **Retrieval & ranking metrics**: Implement `Recall@K` (candidate coverage) and `NDCG@K` (position-sensitive ranking quality) from scratch and understand when each metric is appropriate.
- [ ] **Beyond-accuracy diagnostics**: Measure catalog coverage, item diversity, cold-start slice performance, popularity bias, and LLM position bias (using shuffled candidate seeds).
- [ ] **Statistical significance**: Compute paired bootstrap 95% confidence intervals for model-to-model metric deltas instead of relying on raw point estimates.
- [ ] **Validation vs. test discipline**: Pre-register decision thresholds before seeing test results, tune hyperparameters and prompts exclusively on `valid`, and evaluate on `test` once.
- [ ] **Offline testing vs. online testing**: Clearly articulate what offline evaluation can and cannot prove:
  - *Offline testing* (historical held-out ratings): fast, cheap, reproducible, good for filtering out weak models—but lacks click/impression logs, cannot measure user satisfaction or business lift, and often disagrees with online outcomes.
  - *Online testing* (A/B experiments): measures true causal impact on real traffic, requires choosing a randomization unit, primary business metric (e.g., non-returned orders per visitor), faster proxy metric (e.g., add-to-cart rate), guardrail metrics (return rate, profit, latency), sample size / runtime estimation, and watching for novelty or cannibalization effects.

## 4. Recommender Systems (Two-Stage Architecture)

- [ ] **Baseline-first engineering**: Build and benchmark a simple popularity baseline before training any ML model so every subsequent model has a concrete bar to beat.
- [ ] **Implicit-feedback collaborative filtering (ALS)**: Implement alternating least squares from scratch on sparse CSR matrices, including confidence weighting (`c_ui = 1 + alpha * r`), the `Y^T Y + Y^T (C^u - I) Y` speedup, monotonic loss verification, and top-K scoring with seen-item filtering.
- [ ] **Neural retrieval (Two-Tower in PyTorch)**: Train a dual-encoder model with in-batch softmax contrastive loss, L2-normalized embeddings, and content features (text + image embeddings) to handle cold-start items.
- [ ] **Multimodal embeddings**: Understand ID embeddings vs. content embeddings, dot product vs. cosine similarity, CLIP vs. SigLIP contrastive objectives, and the modality gap; compute and fuse E5 text embeddings and CLIP image embeddings.
- [ ] **Learning-to-rank (LightGBM LambdaRank)**: Train a gradient-boosted ranker to narrow 100 candidates down to the top 20 using user, item, interaction, and candidate-source features.
- [ ] **Cold-start & fallback design**: Design explicit strategies for brand-new users (popular / console-scoped fallback), brand-new items (content embeddings / exploration), and model outages.

## 5. Serving, Deployment, Databases & Operations

- [ ] **Precomputed vs. real-time serving trade-offs**: Understand when offline batch precomputation is preferable (predictable low latency, resilience to model failures) versus when online inference is required (in-session taste shifts).
- [ ] **FastAPI service engineering**: Build a typed REST API with `/health` checks, deterministic fallbacks for unknown users, and strict response schemas that avoid leaking unlicensed fields.
- [ ] **Docker containerization**: Write and audit a minimal `Dockerfile` and allowlist `.dockerignore`, understand layer caching order, bind to `0.0.0.0`, and use `exec` for clean `SIGTERM` shutdowns.
- [ ] **Docker Compose & release discipline**: Run versioned containers with health checks and restart policies, simulate process crashes, deploy an intentionally broken release, catch it with an automated post-deploy smoke test (`smoke.py`), and execute a `--no-build` rollback while monitoring live traffic.
- [ ] **Latency & resource profiling**: Measure API `p50`/`p95` latency (`time_requests.py`), container CPU/memory usage (`docker stats`), and request error rates during restarts/rollbacks (`watch_requests.py`).
- [ ] **PostgreSQL & `pgvector`**: Bulk-load recommendation runs with `COPY`, switch active models atomically inside a database transaction (`one_active_run` unique constraint), inspect query plans with and without indexes via `EXPLAIN ANALYZE`, run exact cosine-distance vector search (`<=>`), and benchmark database serving against in-memory files.
- [ ] *(Optional)* **Cloud Run & Kubernetes (`kind`)**: Deploy the exact same container image to serverless Cloud Run for a public HTTPS endpoint or to a local Kubernetes cluster with multi-replica rolling updates and readiness/liveness probes.

## 6. Retrieval, LLMs & Agentic Systems

- [ ] **Hybrid review retrieval**: Implement and benchmark BM25 lexical search, dense vector search, and hybrid fusion over product reviews.
- [ ] **Quote-grounded offline LLM profiling**: Extract structured user taste texts from historical reviews with an LLM, programmatically verify that every cited quote exists in the source review, and track token usage and USD cost.
- [ ] **Controlled four-way reranking ablation**: Compare four progressively more expensive methods on identical inputs—ranking model (0 LLM calls), embedding similarity (0 calls), single LLM call (1 call), and tool-calling agent (2–6 calls)—evaluating quality, latency, and unit economics.
- [ ] **Custom tool-calling agent loop**: Implement a bounded agent loop from scratch without opaque frameworks, enforcing `max_turns`, lookup caps, schema validation, `stop_reason` checks, safe error masking, prompt-injection blast-radius limits, and automatic fallback to the base ranker.
- [ ] **Deterministic guardrails & self-check**: Enforce hard constraints (price, console) in plain Python rather than trusting the LLM, and run a post-generation verifier (`self_check.py`) to catch hallucinated product IDs, wrong prices, and unverified quotes.
- [ ] **Human & qualitative evaluation**: Build a 30-request evaluation suite covering edge cases, run blind human grading across ranking methods, measure inter-rater agreement, and produce an evidence-backed adopt / adopt-with-conditions / hold recommendation.

## 7. Product Thinking & Technical Communication

- [ ] **Knowing when not to use ML**: Evaluate simpler alternatives first (better search/filters, editorial picks, popularity rules) and articulate when personalization is justified.
- [ ] **Decision records & engineering specs**: Write concise requirements, architecture decision logs (options considered, rationale, reversal triggers), cost/latency budgets, and an online A/B test plan.
- [ ] **Data governance & privacy boundaries**: Separate safe public metadata from unlicensed or user-generated content requiring authentication.
- [ ] **Articulating trade-offs**: Explain end-to-end architecture, failure modes, and design trade-offs clearly—both in weekly partner walkthroughs and in technical interviews.

## 8. Post-Project MLOps & Cloud Scale-Up (Optional)

Extensions to pursue after Week 8 using the same codebase to gain large-scale data, orchestration, and inference-serving experience:

- [ ] **Dedicated real-time model serving**: Export Two-Tower / LightGBM models to ONNX Runtime or deploy them on Triton Inference Server / KServe (equivalent to TF Serving for PyTorch/ONNX) with dynamic batching, model versioning, and load testing.
- [ ] **ML pipeline orchestration & evaluation gates**: Convert the manual `scripts/` workflow into a containerized DAG on Kubeflow Pipelines (local `kind` or serverless Vertex AI Pipelines) or Airflow/Dagster, paired with MLflow tracking and an automated quality gate that promotes a new model only if it beats the current baseline.
- [ ] **Cloud data warehouse feature engineering (BigQuery)**: Load the full 4.6M-row dataset into BigQuery (free sandbox tier) and implement 5-core filtering, chronological splits, and user/item feature tables in SQL instead of pandas.
- [ ] **Distributed batch ETL (Cloud Dataflow / Apache Beam)**: Build and run a one-shot batch ETL pipeline (`GCS → Dataflow → BigQuery`) to clean raw logs and generate training tables at scale (with budget alerts enabled).
- [ ] **Production release & monitoring**: Add automated CI/CD deploys, scheduled retraining, canary rollouts, and latency/drift dashboards (e.g., Prometheus + Grafana).
