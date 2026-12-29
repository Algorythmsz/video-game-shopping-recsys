import numpy as np
import pandas as pd
import pytest
from helpers import make_ratings

from gamerec.popularity import DAY_MS
from gamerec.ranker import FEATURES, build_features, label_candidates, part_of_user, shared_platform_rate, top_k_per_user

NOW = 1000 * DAY_MS
PRODUCTS = pd.DataFrame(
    {"product_id": ["B1", "B2", "B3"], "platforms": [["PC"], ["Nintendo Switch"], []], "store": ["Sample Works", None, "Sample Works"]}
)
HISTORY = make_ratings([("AE1", "B1", 5, 10 * DAY_MS), ("AE1", "B3", 2, 990 * DAY_MS), ("AE2", "B1", 4, 995 * DAY_MS)])


def make_candidates(rows):
    return pd.DataFrame(rows, columns=["user_id", "product_id", "rank", "score"])


def test_platform_rate_counts_past_products_with_a_shared_platform():
    own = [["PlayStation 4"], ["PC", "Mac"], ["PC"], []]
    assert shared_platform_rate(own, ["PC"]) == pytest.approx(2 / 3)
    assert shared_platform_rate(own, ["PC", "PlayStation 4"]) == 1.0
    assert shared_platform_rate(own, ["Wii"]) == 0.0


@pytest.mark.parametrize("own, candidate", [([], ["PC"]), ([[]], ["PC"]), ([["PC"]], [])])
def test_unknown_is_not_the_same_as_never(own, candidate):
    assert shared_platform_rate(own, candidate) == -1.0


def test_labels_keep_only_users_with_something_to_learn():
    candidates = make_candidates([("AE2", "B1", 1, 0.9), ("AE1", "B2", 2, 0.5), ("AE1", "B1", 1, 0.8), ("AE3", "B1", 1, 0.7)])
    before = candidates.copy()
    got = label_candidates(candidates, {"AE1": {"B2", "B9"}, "AE2": {"B9"}})
    assert got["product_id"].tolist() == ["B1", "B2"]
    assert got["label"].tolist() == [0, 1]
    assert got.index.tolist() == [0, 1]
    pd.testing.assert_frame_equal(candidates, before)


def test_top_k_is_sorted_numbered_and_breaks_ties():
    frame = make_candidates([("AE2", "B1", 9, 0.1), ("AE1", "B3", 1, 0.5), ("AE1", "B2", 2, 0.5), ("AE1", "B1", 3, 0.9)])
    got = top_k_per_user(frame, 2)
    assert got.columns.tolist() == ["user_id", "product_id", "rank", "score"]
    assert got.values.tolist() == [["AE1", "B1", 1, 0.9], ["AE1", "B2", 2, 0.5], ["AE2", "B1", 1, 0.1]]
    assert got.index.tolist() == [0, 1, 2]


def test_features_by_hand():
    candidates = make_candidates([("AE1", "B1", 1, 0.9), ("AE9", "B2", 1, 0.4)]).set_axis([7, 3])
    got = build_features(candidates, HISTORY, PRODUCTS, NOW)
    assert got.columns.tolist() == FEATURES
    assert got.index.tolist() == [7, 3]
    known, new = got.loc[7], got.loc[3]
    assert (known["n_ratings"], known["n_recent"], known["age_days"], known["user_n_ratings"]) == (2, 1, 990, 2)
    assert (known["platform_share"], known["store_share"]) == (1.0, 1.0)
    assert (new["n_ratings"], new["age_days"], new["user_n_ratings"], new["platform_share"]) == (0, -1, 0, -1)


def test_features_refuse_ratings_from_the_future():
    """Tests code that's already there, so it passes from the start."""
    late = make_ratings([("AE1", "B1", 5, NOW)])
    with pytest.raises(ValueError):
        build_features(make_candidates([("AE1", "B1", 1, 0.9)]), late, PRODUCTS, NOW)


def test_users_are_divided_for_good():
    """Tests code that's already there, so it passes from the start."""
    users = [f"AE{number:06d}" for number in range(5000)]
    parts = pd.Series(map(part_of_user, users)).value_counts(normalize=True)
    assert parts[["fit", "stop", "held_out"]].to_numpy() == pytest.approx(np.array([0.6, 0.2, 0.2]), abs=0.03)
    assert [part_of_user(user) for user in users[:50]] == [part_of_user(user) for user in users[:50]]
