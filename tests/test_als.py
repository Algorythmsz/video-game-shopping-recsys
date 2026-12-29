import tracemalloc

import numpy as np
import pytest
from helpers import make_ratings
from scipy import sparse

from gamerec.als import build_interactions, fit_als, implicit_loss, solve_factors


def slow_loss(ratings, x, y, reg, alpha):
    """The loss exactly as defined, cell by cell. Slow, but easy to check."""
    total = reg * ((x**2).sum() + (y**2).sum())
    for u in range(ratings.shape[0]):
        for i in range(ratings.shape[1]):
            r = ratings[u, i]
            total += (1 + alpha * r) * (float(r > 0) - x[u] @ y[i]) ** 2
    return total


@pytest.fixture
def small():
    rng = np.random.default_rng(1)
    ratings = sparse.csr_array(rng.poisson(0.5, size=(6, 8)).astype(float))
    return ratings, rng.normal(size=(6, 3)), rng.normal(size=(8, 3))


def test_build_separates_likes_from_seen():
    """Tests code that's already there, so it passes from the start."""
    ratings = make_ratings([("AE7", "B30", 5, 1), ("AE7", "B30", 4, 2), ("AE7", "B10", 2, 3), ("AE5", "B10", 5, 4)])
    data = build_interactions(ratings)
    assert data.user_ids.tolist() == ["AE5", "AE7"]
    assert data.product_ids.tolist() == ["B10", "B30"]
    assert data.likes.toarray().tolist() == [[1, 0], [0, 1]]
    assert data.seen.toarray().tolist() == [[1, 0], [1, 1]]


def test_solve_matches_hand_calculation():
    # Two products, only the first is liked. Minimize 2 * (1 - x)^2 + 1 * (0 - 2x)^2 + 1 * x^2.
    ratings = sparse.csr_array([[1.0, 0.0]])
    x = solve_factors(ratings, np.array([[1.0], [2.0]]), reg=1.0, alpha=1.0)
    assert x == pytest.approx(np.array([[2 / 7]]))


def test_solve_finds_the_minimum(small):
    ratings, _, y = small
    x = solve_factors(ratings, y, reg=0.5, alpha=3.0)
    best = slow_loss(ratings, x, y, reg=0.5, alpha=3.0)
    rng = np.random.default_rng(2)
    for _ in range(20):
        moved = x + rng.normal(scale=1e-3, size=x.shape)
        assert slow_loss(ratings, moved, y, reg=0.5, alpha=3.0) > best


def test_solve_gives_zero_to_a_row_without_likes(small):
    _, _, y = small
    ratings = sparse.csr_array((2, 8))
    assert solve_factors(ratings, y, reg=0.5, alpha=3.0) == pytest.approx(np.zeros((2, 3)))


def test_loss_matches_the_definition(small):
    ratings, x, y = small
    expected = slow_loss(ratings, x, y, reg=0.5, alpha=3.0)
    assert implicit_loss(ratings, x, y, reg=0.5, alpha=3.0) == pytest.approx(expected)


def test_loss_does_not_build_the_full_matrix():
    ratings = sparse.random_array((5000, 4000), density=1e-4, format="csr", rng=0)
    x, y = np.ones((5000, 4)), np.ones((4000, 4))
    tracemalloc.start()
    implicit_loss(ratings, x, y, reg=1.0, alpha=1.0)
    peak = tracemalloc.get_traced_memory()[1]
    tracemalloc.stop()
    assert peak < 15e6  # the full matrix takes 20 MB even as bool


def test_fit_lowers_the_loss_every_iteration(small):
    ratings, _, _ = small
    model = fit_als(ratings, n_factors=3, n_iters=8, reg=0.5, alpha=3.0, seed=0)
    assert model.user_factors.shape == (6, 3)
    assert model.item_factors.shape == (8, 3)
    assert len(model.losses) == 8
    assert all(b <= a + 1e-9 for a, b in zip(model.losses, model.losses[1:]))
    assert model.losses[-1] < model.losses[0]
    assert model.losses[-1] == pytest.approx(
        slow_loss(ratings, model.user_factors, model.item_factors, reg=0.5, alpha=3.0)
    )


def test_fit_is_reproducible(small):
    ratings, _, _ = small
    first, second = (fit_als(ratings, n_factors=3, n_iters=2, seed=7) for _ in range(2))
    assert np.array_equal(first.item_factors, second.item_factors)


def test_fit_converges_to_a_point_both_updates_agree_on(small):
    # Once it has converged, solving either side again shouldn't change anything.
    ratings, _, _ = small
    model = fit_als(ratings, n_factors=2, n_iters=500, reg=0.5, alpha=3.0)
    users = solve_factors(ratings, model.item_factors, reg=0.5, alpha=3.0)
    items = solve_factors(ratings.T.tocsr(), model.user_factors, reg=0.5, alpha=3.0)
    assert users == pytest.approx(model.user_factors, abs=1e-3)
    assert items == pytest.approx(model.item_factors, abs=1e-3)
