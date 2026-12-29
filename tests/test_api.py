import json

import pytest
from fastapi.testclient import TestClient

from gamerec.api import MAX_K, RecommendationStore, create_app, load_store, recommend_for_user

POPULAR = [f"P{number:03d}" for number in range(60)]
OWN = tuple((f"B{number:03d}", 1 - number / 100) for number in range(MAX_K))
ANNA, BEN, CARA, NOBODY = "AEANNA0001", "AEBEN00001", "AECARA0001", "AENOBODY01"


@pytest.fixture
def store():
    titles = {product: f"Game {product}" for product in [*POPULAR, *(product for product, _ in OWN)]}
    return RecommendationStore("als", {ANNA: OWN, BEN: (("P000", 0.9), ("B900", 0.5)), CARA: ()}, list(POPULAR), titles)


@pytest.fixture
def client(store):
    return TestClient(create_app(store), raise_server_exceptions=False)


def test_known_user_gets_own_list_in_order(store):
    assert recommend_for_user(store, ANNA, 2) == ([("B000", 1.0), ("B001", 0.99)], "personal")


def test_short_list_is_filled_with_popular_without_duplicates(store):
    # P000 is already in the list, so we skip it among the popular ones.
    items, source = recommend_for_user(store, BEN, 4)
    assert items == [("P000", 0.9), ("B900", 0.5), ("P001", None), ("P002", None)]
    assert source == "personal"


@pytest.mark.parametrize("user_id", [CARA, NOBODY])
def test_empty_or_unknown_user_gets_popular(store, user_id):
    assert recommend_for_user(store, user_id, 2) == ([("P000", None), ("P001", None)], "popular")


def test_store_is_not_modified(store):
    recommend_for_user(store, NOBODY, 2)[0].append(("X", None))
    recommend_for_user(store, BEN, 10)[0].append(("X", None))
    assert store.popular == POPULAR
    assert len(store.users[BEN]) == 2


def test_endpoint_returns_ten_products_with_names_and_scores(client):
    response = client.get(f"/recommendations/{ANNA}")
    assert response.status_code == 200
    body = response.json()
    assert (body["user_id"], body["source"], body["model"], len(body["items"])) == (ANNA, "personal", "als", 10)
    assert body["items"][1] == {"product_id": "B001", "title": "Game B001", "score": 0.99}


def test_a_product_without_a_name_does_not_break_the_answer(client):
    items = client.get(f"/recommendations/{BEN}").json()["items"]
    assert items[1] == {"product_id": "B900", "title": "", "score": 0.5}


def test_endpoint_falls_back_for_unknown_user(client):
    body = client.get(f"/recommendations/{NOBODY}", params={"k": MAX_K}).json()
    assert body["source"] == "popular"
    assert len(body["items"]) == MAX_K


@pytest.mark.parametrize("k", [0, -1, MAX_K + 1, "abc"])
def test_endpoint_rejects_bad_k(client, k):
    assert client.get(f"/recommendations/{ANNA}", params={"k": k}).status_code == 422


@pytest.mark.parametrize("user_id", ["short", "lowercase-user", "A" * 41])
def test_endpoint_rejects_an_id_that_cannot_exist(client, user_id):
    """UserId already takes care of this, so it passes from the start."""
    assert client.get(f"/recommendations/{user_id}").status_code == 422


def test_load_store_reads_the_file_format(tmp_path):
    """Tests code that's already there, so it passes from the start."""
    path = tmp_path / "recs.jsonl"
    head = {"model": "als", "popular": POPULAR, "titles": {"B1": "Game"}}
    path.write_text(json.dumps(head) + "\n" + json.dumps([ANNA, [["B1", 0.5]]]) + "\n")
    store = load_store(path)
    assert (store.model, store.users, store.titles) == ("als", {ANNA: (("B1", 0.5),)}, {"B1": "Game"})
