import pandas as pd
import pytest
from helpers import make_ratings

from gamerec.ratings import load_ratings, summarize_ratings


@pytest.fixture
def file(tmp_path):
    path = tmp_path / "ratings.csv.gz"
    pd.DataFrame(
        [("AE2", "0439394422", 4, 300, "x"), ("AE1", "B00B", 5, 100, "x"), ("AE3", "B00C", 1, 100, "x")],
        columns=["user_id", "parent_asin", "rating", "timestamp", "history"],
    ).to_csv(path, index=False)
    return path


def test_load_renames_and_sorts_by_time(file):
    ratings = load_ratings(file)
    assert ratings.columns.tolist() == ["user_id", "product_id", "rating", "timestamp_ms"]
    assert ratings["user_id"].tolist() == ["AE1", "AE3", "AE2"]
    assert ratings.index.tolist() == [0, 1, 2]


def test_ids_made_of_digits_keep_their_zero(file):
    assert load_ratings(file)["product_id"].tolist()[-1] == "0439394422"


def test_types(file):
    ratings = load_ratings(file)
    assert ratings["rating"].dtype == "float64"
    assert ratings["timestamp_ms"].dtype == "int64"


def test_load_names_the_missing_column(tmp_path):
    path = tmp_path / "broken.csv"
    pd.DataFrame({"user_id": ["AE1"], "rating": [5], "timestamp": [1]}).to_csv(path, index=False)
    with pytest.raises(ValueError, match="parent_asin"):
        load_ratings(path)


def test_summary_matches_hand_calculation():
    summary = summarize_ratings(
        make_ratings(
            [
                ("AE1", "B1", 5, 1628640000000),  # 2021-08-11, midnight in UTC
                ("AE1", "B1", 2, 1628640000001),  # the same product again
                ("AE1", "B2", 4, 1628726399999),  # the last millisecond of that day
                ("AE2", "B1", 3, 1658002729837),
            ]
        )
    )
    assert summary == {
        "n_rows": 4,
        "n_users": 2,
        "n_products": 2,
        "first_day": "2021-08-11",
        "last_day": "2022-07-16",
        "liked_share": pytest.approx(0.5),
        "n_repeats": 1,
    }
