import tracemalloc

import numpy as np
from helpers import make_ratings
from scipy import sparse

from gamerec.als import build_interactions, fit_als, recommend_top_k, recommendation_table

ITEMS = np.array([[3.0], [1.0], [4.0], [2.0]])  # for a user vector of 1, the score order is 2, 0, 3, 1


def as_lists(result):
    return [list(map(int, columns)) for columns in result]


def test_orders_by_score():
    seen = sparse.csr_array((2, 4))
    result = recommend_top_k(np.array([[1.0], [-1.0]]), ITEMS, seen, k=3)
    assert as_lists(result) == [[2, 0, 3], [1, 3, 0]]


def test_long_list_is_fully_sorted():
    scores = np.random.default_rng(0).permutation(5000).astype(float)
    result = recommend_top_k(np.ones((1, 1)), scores[:, None], sparse.csr_array((1, 5000)), k=1000)
    assert [scores[column] for column in result[0]] == list(range(4999, 3999, -1))


def test_skips_seen_items_and_returns_fewer_when_needed():
    seen = sparse.csr_array([[0, 0, 5, 0], [1, 1, 1, 0], [1, 1, 1, 1]])
    result = recommend_top_k(np.ones((3, 1)), ITEMS, seen, k=2)
    assert as_lists(result) == [[0, 3], [3], []]


def test_k_can_exceed_the_number_of_items():
    result = recommend_top_k(np.ones((1, 1)), ITEMS, sparse.csr_array((1, 4)), k=99)
    assert as_lists(result) == [[2, 0, 3, 1]]


def test_batch_size_does_not_change_the_result():
    rng = np.random.default_rng(0)
    users, items = rng.normal(size=(7, 3)), rng.normal(size=(20, 3))
    seen = sparse.csr_array(rng.random((7, 20)) < 0.3)
    whole = recommend_top_k(users, items, seen, k=5, batch_size=100)
    assert as_lists(recommend_top_k(users, items, seen, k=5, batch_size=3)) == as_lists(whole)


def test_scores_are_computed_in_batches():
    users, items = np.ones((5000, 2)), np.random.default_rng(0).normal(size=(2000, 2))
    tracemalloc.start()
    recommend_top_k(users, items, sparse.csr_array((5000, 2000)), k=5, batch_size=100)
    peak = tracemalloc.get_traced_memory()[1]
    tracemalloc.stop()
    assert peak < 30e6  # the full score matrix is 80 MB


def test_learns_two_taste_groups():
    # Users 0 to 9 like products 0 to 9, users 10 to 19 like products 10 to 19. Each of them has one left to discover.
    rows = [
        (f"AE{u:02d}", f"B{i:02d}", 5, 0)
        for u in range(20)
        for i in range(20)
        if u // 10 == i // 10 and u % 10 != i % 10
    ]
    rows.append(("AE99", "B00", 1, 0))  # a user with a rating but no like
    data = build_interactions(make_ratings(rows))
    model = fit_als(data.likes, n_factors=4, n_iters=10, reg=0.1, alpha=10.0)
    table = recommendation_table(model, data, k=1)
    assert dict(zip(table["user_id"], table["product_id"])) == {f"AE{u:02d}": f"B{u:02d}" for u in range(20)}
    assert set(table["rank"]) == {1}
