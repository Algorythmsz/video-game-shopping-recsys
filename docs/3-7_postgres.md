# 3-7: The lists in PostgreSQL

*Week 6, recommender side, about 4 hours. Code: `save_run`, `activate_run`, `active_recommendations` and `nearest_reviews` in [`database.py`](../src/gamerec/database.py). Tests: `python scripts/course.py check 3-7`. You need Docker from 1-4. For real data you also need the file for the API, and the review vectors from 7-2.*

Our service reads a file, and to change the lists we build and deploy a new image. That's fine for us. In a company the lists usually sit in a database, so a new model can go live, and go back, without a deployment. We want to have done that once, and to measure what it costs us in speed.

PostgreSQL can also store vectors if you add the extension pgvector. So the same database can do the vector part of the review search.

This runs on our own computers only. The public API keeps its file, and the comparison in week 7 uses the search from 7-2. If this exercise isn't finished, nothing else has to wait.

## What we decided

| Question | Options | Ours, and why |
|---|---|---|
| Database | SQLite, PostgreSQL, a vector database such as Qdrant | PostgreSQL. It's widely used, and one database does lists and vectors |
| A new model | Overwrite the old rows, or keep every run | Keep every run and mark one as active. Going back is then one small change |
| Loading | One `INSERT` per row, or `COPY` | `COPY`. It's made for many rows |
| Vector search | Exact, or approximate with an HNSW index | Exact. We only compare the reviews of a few products, and an approximate search can miss some |
| What's in there | Everything, or only what we look up | IDs, ranks, scores and vectors. No review texts |
| Where | Cloud SQL, or Docker on our computers | Docker. A database in the cloud costs money even when nobody uses it |

The tables are in [`schema.sql`](../src/gamerec/schema.sql). They're finished, but read them first and say why `recommendations` has three columns in its primary key.

## What to do

```bash
uv pip install -r requirements-db.txt -c constraints.txt
docker compose -f deploy/postgres/compose.yaml up -d --wait
python scripts/course.py check 3-7
```

The tests need the running database. They use their own tables and delete them afterwards, so they don't touch what you loaded.

Write the four functions in order, about two and a half hours together. Then load the lists the API uses, switch, and compare:

```bash
python scripts/use_database.py lists
python scripts/use_database.py runs
python scripts/use_database.py activate 1
python scripts/use_database.py time
python scripts/use_database.py reviews      # needs the review vectors and questions from 7-2
```

Export another model, load it as run 2, switch to it and go back. How long did that take, compared with the rollback in week 4?

Now find out what the index does. Open the database with

```bash
docker compose -f deploy/postgres/compose.yaml exec db psql -U gamerec
```

and look at the plan with and without the primary key. `ROLLBACK` puts it back.

```sql
EXPLAIN ANALYZE SELECT * FROM recommendations WHERE run_id = 1 AND user_id = '<a user>';
BEGIN;
ALTER TABLE recommendations DROP CONSTRAINT recommendations_pkey;
EXPLAIN ANALYZE SELECT * FROM recommendations WHERE run_id = 1 AND user_id = '<a user>';
ROLLBACK;
```

The numbers go into [`notes/06_database.md`](../notes/06_database.md). The file will probably win on speed, because it's already in the memory of the program. That's a result too. The question is what you get for the extra time.

When you're done, `docker compose -f deploy/postgres/compose.yaml down` stops the database and keeps the data.

## If you're stuck

1. `INSERT ... RETURNING run_id` gives you the new number right away.
2. `with conn.transaction():` saves everything inside it or nothing. Where does it have to start so a failed run leaves no trace?
3. In psycopg, `cur.copy("COPY ... FROM STDIN")` gives you an object with `write_row`.
4. The index `one_active_run` never allows two active runs, not even for a moment. So which update comes first?
5. An `UPDATE` tells you in `rowcount` how many rows it changed.
6. `= ANY(%s)` takes a Python list. The cosine distance in pgvector is `<=>`, and small means close.

## Interview questions

- Why didn't you use a database for the public service, and when would you?
- What does a transaction protect you from when you switch models?
- When is pgvector enough, and when would you take a separate vector database?
- When does an approximate index pay off, and what do you lose?
