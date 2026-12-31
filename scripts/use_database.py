"""Load our results into PostgreSQL and compare it with the files (3-7). (given)

    python scripts/use_database.py lists               # saves artifacts/recommendations.jsonl as a new run
    python scripts/use_database.py runs                # which runs are there
    python scripts/use_database.py activate 2          # switch to run 2, or go back to it
    python scripts/use_database.py time                # looks up the same users in the file and in the database
    python scripts/use_database.py reviews             # loads the review vectors from 7-2 and compares both searches

Start the database first: docker compose -f deploy/postgres/compose.yaml up -d --wait
"""

import json
import random
import statistics
import sys
import time
from pathlib import Path

import numpy as np
import psycopg
from ai_common import files_of, get_embed, need, parser

from gamerec import paths
from gamerec.database import (
    activate_run,
    active_recommendations,
    connect,
    create_tables,
    nearest_reviews,
    save_review_vectors,
    save_run,
)


def read_lists():
    from gamerec.api import load_store

    return load_store(need(paths.RECOMMENDATIONS, "Run scripts/export_recommendations.py first."))


def timed(function, *args):
    start = time.perf_counter()
    result = function(*args)
    return result, (time.perf_counter() - start) * 1000


def show_times(name: str, ms: list[float]) -> None:
    print(f"{name:10} median {statistics.median(ms):.3f} ms, p95 {statistics.quantiles(ms, n=20)[-1]:.3f} ms")


def show_runs(conn) -> None:
    query = """SELECT run_id, model, created_at, active, (SELECT count(*) FROM recommendations r WHERE r.run_id = m.run_id)
               FROM model_runs m ORDER BY run_id"""
    for run_id, model, created, active, rows in conn.execute(query):
        print(f"{run_id:4}  {model:20} {created:%Y-%m-%d %H:%M}  {rows:>10,} rows{'  <- active' if active else ''}")


def compare_lookups(conn, n: int) -> None:
    users = read_lists().users
    chosen = random.Random(0).sample(sorted(users), min(n, len(users)))
    from_file, file_ms = zip(*(timed(lambda u: list(users.get(u, ())[:10]), user) for user in chosen))
    active_recommendations(conn, chosen[0], 10)  # the first query also has to be planned
    from_db, db_ms = zip(*(timed(active_recommendations, conn, user, 10) for user in chosen))
    same = sum(a == b for a, b in zip(from_file, from_db))
    print(f"{same} of {len(chosen)} users get the same list. It should be all of them, if the active run came from this file.")
    show_times("file", file_ms)
    show_times("database", db_ms)


def compare_review_search(conn, args) -> None:
    from gamerec.ai.formats import load_reviews, load_vectors

    files = files_of(args)
    vectors, model = load_vectors(need(files.review_vectors, "Run scripts/ai_embed.py reviews --questions first (7-2)."), "review_ids")
    lines = need(args.questions, "You write this file in 7-2.").read_text(encoding="utf-8").splitlines()
    questions = [json.loads(line) for line in lines if line.strip()]
    store = load_reviews(paths.REVIEWS, product_ids={i for q in questions for i in q["product_ids"]})
    reviews = [r for r in store.by_id.values() if r.review_id in vectors]
    save_review_vectors(conn, ((r.review_id, r.product_id, r.timestamp_ms, vectors[r.review_id]) for r in reviews))
    print(f"Loaded {len(reviews):,} review vectors")
    embed, file_ms, db_ms, same = get_embed("query", model), [], [], 0

    def in_memory(query, product_ids):
        ids = sorted(r.review_id for r in store.of_products(product_ids) if r.review_id in vectors)
        if not ids:
            return []
        scores = np.array([vectors[i] for i in ids]) @ query
        return [ids[i] for i in np.argsort(-scores, kind="stable")[:5]]

    for question in questions:
        query = embed([question["question"]])[0]
        a, ms = timed(in_memory, query, question["product_ids"])
        file_ms.append(ms)
        b, ms = timed(nearest_reviews, conn, query, question["product_ids"], 5)
        db_ms.append(ms)
        # Compare the scores and not the ids, because reviews with the same score can swap places.
        scores = [[float(vectors[i] @ query) for i in found] for found in (a, b)]
        same += len(a) == len(b) and np.allclose(*scores, atol=1e-5)
    print(f"{same} of {len(questions)} questions get an equally good top 5. It should be all of them.")
    if len(questions) > 1:
        show_times("memory", file_ms)
        show_times("pgvector", db_ms)


def main():
    p = parser(__doc__)
    p.add_argument("what", choices=["lists", "runs", "activate", "time", "reviews"])
    p.add_argument("run_id", type=int, nargs="?")
    p.add_argument("--n", type=int, default=1000, help="how many users to look up, at least 2")
    p.add_argument("--questions", type=Path, default=paths.REPO / "evals/ai/review_questions.jsonl")
    args = p.parse_args()
    if args.what == "activate" and args.run_id is None:
        p.error("activate needs a run number, see: python scripts/use_database.py runs")
    try:
        conn = connect()
    except psycopg.OperationalError as error:
        sys.exit(f"No database. Start it with: docker compose -f deploy/postgres/compose.yaml up -d --wait\n{error}")
    with conn:
        create_tables(conn)
        if args.what == "lists":
            store = read_lists()
            run_id, ms = timed(save_run, conn, store.model, store.users)
            conn.execute("ANALYZE recommendations")  # so PostgreSQL knows how big the table is now
            print(f"Saved {store.model} as run {run_id} in {ms / 1000:.1f} s. Switch with: python scripts/use_database.py activate {run_id}")
        elif args.what == "runs":
            show_runs(conn)
        elif args.what == "activate":
            try:
                _, ms = timed(activate_run, conn, args.run_id)
            except ValueError as error:
                sys.exit(f"Could not switch to run {args.run_id}: {error}")
            print(f"Run {args.run_id} is active now. That took {ms:.1f} ms.")
        elif args.what == "time":
            compare_lookups(conn, args.n)
        else:
            compare_review_search(conn, args)


if __name__ == "__main__":
    main()
