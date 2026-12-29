import numpy as np
import pytest
from helpers import make_ratings

from gamerec.metrics import evaluate, ndcg_at_k, paired_bootstrap, recall_at_k, relevant_products


def test_hand_calculated_example():
    # Ranks 1 and 3 are right. Product 99 would have been right too, but it's missing.
    recommended, relevant = ["B10", "B20", "B30", "B40"], {"B10", "B30", "B99"}
    assert recall_at_k(recommended, relevant, 3) == pytest.approx(2 / 3)
    # DCG = 1 + 1/2, IDCG = 1 + 1/log2(3) + 1/2
    assert ndcg_at_k(recommended, relevant, 3) == pytest.approx(0.70392, abs=1e-5)


def test_items_after_k_do_not_count():
    assert recall_at_k(["B1", "B2", "B3"], {"B3"}, 2) == 0
    assert ndcg_at_k(["B1", "B2", "B3"], {"B3"}, 2) == 0


def test_only_ndcg_rewards_better_order():
    first, last = ["B7", "B1", "B2"], ["B1", "B2", "B7"]
    assert recall_at_k(first, {"B7"}, 3) == recall_at_k(last, {"B7"}, 3) == 1
    assert ndcg_at_k(first, {"B7"}, 3) == pytest.approx(1)
    assert ndcg_at_k(last, {"B7"}, 3) == pytest.approx(0.5)


def test_more_relevant_items_than_k():
    # Both slots are right. There was no room for the third one, and only recall suffers from that.
    assert recall_at_k(["B1", "B2"], {"B1", "B2", "B3", "B4"}, 2) == pytest.approx(0.5)
    assert ndcg_at_k(["B1", "B2"], {"B1", "B2", "B3", "B4"}, 2) == pytest.approx(1)


def test_short_or_empty_inputs():
    assert ndcg_at_k(["B1"], {"B1", "B2"}, 10) == pytest.approx(0.61315, abs=1e-5)
    assert recall_at_k([], {"B1"}, 10) == ndcg_at_k([], {"B1"}, 10) == 0
    assert recall_at_k(["B1"], set(), 10) == ndcg_at_k(["B1"], set(), 10) == 0


def test_evaluate_averages_over_users_with_answers():
    relevant = {"AE1": {"B10"}, "AE2": {"B20"}}
    recommendations = {"AE1": ["B10", "B11"], "AE3": ["B10"]}  # user 2 got no list, and for user 3 we don't know the answer
    assert evaluate(recommendations, relevant, 10) == {
        "recall@10": pytest.approx(0.5),
        "ndcg@10": pytest.approx(0.5),
        "n_users": 2,
    }


def test_evaluate_rejects_no_answers():
    with pytest.raises(ValueError):
        evaluate({"AE1": ["B10"]}, {}, 10)


def test_relevant_products_are_liked_later_and_new_to_the_user():
    """Tests code that's already there, so it passes from the start."""
    later = make_ratings([("AE1", "B1", 5, 1), ("AE1", "B2", 4, 2), ("AE1", "B3", 3, 3), ("AE2", "B1", 5, 4), ("AE3", "B1", 1, 5)])
    assert relevant_products(later, {"AE1": {"B1"}, "AE2": {"B1"}}) == {"AE1": {"B2"}}


def test_constant_difference_has_no_uncertainty():
    """Users can differ a lot, but if the difference is always 0.1 the interval has width 0."""
    a = np.random.default_rng(0).uniform(0, 0.9, 200)
    assert paired_bootstrap(a, a + 0.1) == pytest.approx((0.1, 0.1, 0.1))


def test_interval_width_is_close_to_theory():
    diff = np.random.default_rng(1).normal(0.02, 0.2, 2000)
    base = np.random.default_rng(2).uniform(size=2000)
    mean, low, high = paired_bootstrap(base, base + diff, seed=3)
    assert mean == pytest.approx(diff.mean())
    assert low < mean < high
    assert high - low == pytest.approx(2 * 1.96 * diff.std() / np.sqrt(2000), rel=0.1)


def test_same_seed_gives_same_result():
    a, b = np.random.default_rng(0).uniform(size=(2, 100))
    assert paired_bootstrap(a, b, seed=5) == paired_bootstrap(a, b, seed=5)


def test_different_users_are_rejected():
    with pytest.raises(ValueError):
        paired_bootstrap(np.zeros(3), np.zeros(4))
