"""Needs the database from deploy/postgres/compose.yaml. Every test gets its own empty tables and removes them afterwards,
so the lists you loaded yourself stay as they are."""

import uuid

import numpy as np
import psycopg
import pytest
from psycopg import sql

from gamerec.database import (
    activate_run,
    active_recommendations,
    connect,
    create_tables,
    nearest_reviews,
    save_review_vectors,
    save_run,
)

OLD = {"ANNA": [("P1", 0.9), ("P2", 0.8), ("P3", 0.7)], "BEN": [("P2", 0.5)]}
NEW = {"ANNA": [("P9", 0.6), ("P1", 0.4)]}


@pytest.fixture
def conn():
    try:
        connection = connect()
    except psycopg.OperationalError as error:
        pytest.fail(f"No database. Start it with: docker compose -f deploy/postgres/compose.yaml up -d --wait\n{error}", pytrace=False)
    schema = sql.Identifier(f"test_{uuid.uuid4().hex}")
    with connection:
        connection.execute(sql.SQL("CREATE SCHEMA {}").format(schema))
        try:
            connection.execute(sql.SQL("SET search_path TO {}, public").format(schema))
            create_tables(connection)
            yield connection
        finally:
            connection.execute(sql.SQL("DROP SCHEMA {} CASCADE").format(schema))


def active_runs(conn):
    return [run_id for (run_id,) in conn.execute("SELECT run_id FROM model_runs WHERE active")]


def test_saved_run_has_every_row_and_is_not_active(conn):
    run_id = save_run(conn, "als", OLD)
    rows = conn.execute("SELECT user_id, rank, product_id, score FROM recommendations WHERE run_id = %s ORDER BY user_id, rank", [run_id])
    assert rows.fetchall() == [("ANNA", 1, "P1", 0.9), ("ANNA", 2, "P2", 0.8), ("ANNA", 3, "P3", 0.7), ("BEN", 1, "P2", 0.5)]
    assert conn.execute("SELECT model, active FROM model_runs").fetchall() == [("als", False)]


def test_a_failed_run_leaves_nothing_behind(conn):
    # The second product has no score, which the table doesn't allow.
    with pytest.raises(psycopg.Error):
        save_run(conn, "broken", {"ANNA": [("P1", 0.9), ("P2", None)]})
    assert conn.execute("SELECT count(*) FROM model_runs").fetchone() == (0,)
    assert conn.execute("SELECT count(*) FROM recommendations").fetchone() == (0,)


def test_switch_to_a_new_run_and_back(conn):
    old, new = save_run(conn, "als", OLD), save_run(conn, "ranker", NEW)
    for run_id, best in [(old, ("P1", 0.9)), (new, ("P9", 0.6)), (old, ("P1", 0.9))]:
        activate_run(conn, run_id)
        assert active_runs(conn) == [run_id]
        assert active_recommendations(conn, "ANNA", 1) == [best]


def test_activating_the_active_run_again_changes_nothing(conn):
    run_id = save_run(conn, "als", OLD)
    activate_run(conn, run_id)
    activate_run(conn, run_id)
    assert active_runs(conn) == [run_id]


def test_unknown_run_is_an_error_and_the_old_one_stays(conn):
    run_id = save_run(conn, "als", OLD)
    activate_run(conn, run_id)
    with pytest.raises(ValueError):
        activate_run(conn, run_id + 100)
    assert active_runs(conn) == [run_id]


def test_recommendations_come_in_order_and_at_most_k(conn):
    activate_run(conn, save_run(conn, "als", OLD))
    assert active_recommendations(conn, "ANNA", 2) == [("P1", 0.9), ("P2", 0.8)]
    assert active_recommendations(conn, "BEN", 10) == [("P2", 0.5)]


def test_no_list_means_an_empty_answer(conn):
    run_id = save_run(conn, "als", OLD)
    assert active_recommendations(conn, "ANNA", 5) == []  # nothing is active yet
    activate_run(conn, run_id)
    assert active_recommendations(conn, "NOBODY", 5) == []


def test_sql_in_a_user_id_is_only_text(conn):
    activate_run(conn, save_run(conn, "als", OLD))
    assert active_recommendations(conn, "x' OR '1'='1", 5) == []


@pytest.fixture
def reviews(conn):
    # Compared with the query (1, 0): r2 and r3 point the same way, r1 is a bit off, r4 is at a right angle.
    rows = [("r1", "P1", 100, [0.8, 0.6]), ("r3", "P1", 200, [1, 0]), ("r2", "P2", 300, [5, 0]), ("r4", "P1", 50, [0, 1])]
    save_review_vectors(conn, [(*row, np.array(vector, dtype=np.float32)) for *row, vector in rows])
    return conn


QUERY = np.array([1, 0], dtype=np.float32)


def test_nearest_reviews_by_direction_and_not_by_length(reviews):
    assert nearest_reviews(reviews, QUERY, ["P1", "P2"], 3) == ["r2", "r3", "r1"]


def test_nearest_reviews_filters_before_it_takes_k(reviews):
    assert nearest_reviews(reviews, QUERY, ["P1"], 2) == ["r3", "r1"]
    assert nearest_reviews(reviews, QUERY, ["P1", "P2"], 2, before_ms=200) == ["r1", "r4"]  # r3 was written at exactly 200
    assert nearest_reviews(reviews, QUERY, ["P1"], 2, before_ms=0) == []


def test_nearest_reviews_without_products(reviews):
    assert nearest_reviews(reviews, QUERY, []) == []
    assert nearest_reviews(reviews, QUERY, ["UNKNOWN"]) == []
