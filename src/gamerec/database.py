"""3-7: keep the recommendation lists and the review vectors in PostgreSQL.

The public API still reads its file. This runs on our own computers, so we can compare the two.
"""

import os
from collections.abc import Iterable, Mapping, Sequence
from pathlib import Path

import numpy as np
import psycopg
from pgvector.psycopg import register_vector

LOCAL_URL = "postgresql://gamerec:gamerec@127.0.0.1:5433/gamerec"  # the one in deploy/postgres/compose.yaml
SCHEMA = Path(__file__).with_name("schema.sql")


def connect(url: str | None = None) -> psycopg.Connection:
    """Open a connection that knows the vector type. (given)

    Every statement is saved at once, unless it's inside `with conn.transaction():`. Then all of it is saved, or nothing.
    """
    conn = psycopg.connect(url or os.environ.get("DATABASE_URL", LOCAL_URL), autocommit=True, connect_timeout=5)
    conn.execute("CREATE EXTENSION IF NOT EXISTS vector")
    register_vector(conn)
    return conn


def create_tables(conn: psycopg.Connection) -> None:
    """Create the tables in schema.sql if they don't exist yet. (given)"""
    conn.execute(SCHEMA.read_text(encoding="utf-8"))


def save_run(conn: psycopg.Connection, model: str, lists: Mapping[str, Sequence[tuple[str, float]]]) -> int:
    """Save the lists of one model as a new run and return its run_id.

    lists: user_id -> [(product_id, score), ...], best first. The first product gets rank 1.
    - The new run isn't active yet, and the runs that are already there don't change.
    - If anything goes wrong, nothing of this run stays in the database, not even its row in model_runs.
    - The real data can have more than a million rows, so load them with COPY and not with one INSERT per row.
    """
    raise NotImplementedError  # TODO 3-7.1


def activate_run(conn: psycopg.Connection, run_id: int) -> None:
    """Make this run the active one. This is how we switch to a new model, and how we go back.

    - Afterwards exactly this run is active.
    - If the run doesn't exist, raise a ValueError, and the run that was active stays active.
    """
    raise NotImplementedError  # TODO 3-7.2


def active_recommendations(conn: psycopg.Connection, user_id: str, k: int) -> list[tuple[str, float]]:
    """The first k (product_id, score) of this user in the active run, best first.

    Return an empty list if the user isn't in it or no run is active.
    user_id comes from outside, so pass it as a parameter and never build it into the SQL text.
    """
    raise NotImplementedError  # TODO 3-7.3


def save_review_vectors(conn: psycopg.Connection, rows: Iterable[tuple[str, str, int, np.ndarray]]) -> None:
    """Replace all review vectors with rows of (review_id, product_id, timestamp_ms, vector). (given)"""
    with conn.transaction(), conn.cursor() as cur:
        cur.execute("TRUNCATE review_vectors")
        with cur.copy("COPY review_vectors (review_id, product_id, timestamp_ms, embedding) FROM STDIN WITH (FORMAT BINARY)") as copy:
            copy.set_types(["text", "text", "int8", "vector"])
            for row in rows:
                copy.write_row(row)


def nearest_reviews(
    conn: psycopg.Connection,
    query: np.ndarray,
    product_ids: Sequence[str],
    k: int = 5,
    before_ms: int | None = None,
) -> list[str]:
    """The ids of the k reviews of these products that are closest to query, closest first.

    - Use the cosine distance of pgvector. On a tie the smaller review_id comes first.
    - before_ms: only reviews written strictly before it. None means no time limit.
    - Return an empty list if product_ids is empty.
    """
    raise NotImplementedError  # TODO 3-7.4
