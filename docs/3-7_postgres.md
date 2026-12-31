# 3-7: The lists in PostgreSQL

*Week 6, recommender side, about 4 hours. Code: `save_run`, `activate_run`, `active_recommendations`, and `nearest_reviews` in [`database.py`](../src/gamerec/database.py). Tests: `python scripts/course.py check 3-7`. You need Docker from 1-4. For real data, you also need the API recommendation file and the review embeddings from 7-2.*

Our service reads from a flat file, so updating lists means building and deploying a new image. That works fine for us. At a company, recommendation lists usually live in a database so a new model can go live—and roll back—without a deployment. We want to build that workflow once and measure what it costs in latency.

PostgreSQL can also store vectors once you enable the `pgvector` extension, letting the same database handle the vector search portion of review search.

This runs locally only. The API keeps reading its flat file, and the week 7 comparison still uses the search index from 7-2. If this exercise isn't finished yet, nothing else is blocked.

## What we decided

| Question | Options | Ours, and why |
|---|---|---|
| Database | SQLite, PostgreSQL, or a dedicated vector database such as Qdrant | PostgreSQL: widely used, and handles both tables and vectors in one place |
| A new model | Overwrite old rows, or keep every run | Keep every run and mark one as active—rolling back is then a single update |
| Bulk loading | One `INSERT` per row, or `COPY` | `COPY`, which is built for bulk inserts |
| Vector search | Exact, or approximate with an HNSW index | Exact: we only scan reviews for a handful of products, and approximate search can miss matches |
| What's stored | Everything, or only what we query | IDs, ranks, scores, and embeddings—no review text |
| Where | Cloud SQL, or Docker locally | Docker: a managed cloud database bills you even while idle |

The schema is in [`schema.sql`](../src/gamerec/schema.sql). It's already written, so read it first and explain why `recommendations` has three columns in its primary key.

## What to do

```bash
uv pip install -r requirements-db.txt -c constraints.txt
docker compose -f deploy/postgres/compose.yaml up -d --wait
python scripts/course.py check 3-7
```

The tests require the running database. They create their own temporary tables and drop them afterward, leaving your loaded data untouched.

Write the four functions in order (about two and a half hours total). Then load the lists the API uses, activate the run, and benchmark it:

```bash
python scripts/use_database.py lists
python scripts/use_database.py runs
python scripts/use_database.py activate 1
python scripts/use_database.py time
python scripts/use_database.py reviews      # needs the review vectors and questions from 7-2
```

Export another model, load it as run 2, switch to it, and roll back to run 1. How long did that take compared with the rollback in week 4?

Now see what the index actually does. Open a database shell with

```bash
docker compose -f deploy/postgres/compose.yaml exec db psql -U gamerec
```

and compare the query plan with and without the primary key. `ROLLBACK` restores the constraint.

```sql
EXPLAIN ANALYZE SELECT * FROM recommendations WHERE run_id = 1 AND user_id = '<a user>';
BEGIN;
ALTER TABLE recommendations DROP CONSTRAINT recommendations_pkey;
EXPLAIN ANALYZE SELECT * FROM recommendations WHERE run_id = 1 AND user_id = '<a user>';
ROLLBACK;
```

Record the numbers in [`notes/06_database.md`](../notes/06_database.md). The flat file will probably win on latency since it's already in application memory—and that's a useful finding too. The real question is what you gain in exchange for that extra latency.

When you're done, `docker compose -f deploy/postgres/compose.yaml down` stops the database while preserving the data.

## If you're stuck

1. `INSERT ... RETURNING run_id` returns the new ID right away.
2. `with conn.transaction():` commits everything inside it or rolls back completely. Where should it start so a failed run leaves no partial rows?
3. In psycopg, `cur.copy("COPY ... FROM STDIN")` returns an object with `write_row`.
4. The `one_active_run` index never allows two active runs, not even momentarily. Which update has to run first?
5. An `UPDATE` exposes how many rows it changed via `rowcount`.
6. `= ANY(%s)` accepts a Python list. Cosine distance in pgvector is `<=>`, where smaller means closer.

## Interview questions

- Why doesn't your service use a database, and when would you switch?
- What does a transaction protect you from when switching models?
- When is pgvector enough, and when would you use a dedicated vector database?
- When does an approximate index pay off, and what do you give up?
