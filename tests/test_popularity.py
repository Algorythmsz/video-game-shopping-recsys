from helpers import make_ratings

from gamerec.popularity import DAY_MS, popular_products, recommend_popular, well_rated_products


def ratings_of(rows):
    """From (product_id, rating, day)."""
    return make_ratings([(f"AE{number}", product, rating, day * DAY_MS) for number, (product, rating, day) in enumerate(rows)])


def test_popular_counts_likes_not_ratings():
    ratings = ratings_of([("B1", 2, 0)] * 5 + [("B3", 4, 0)] * 2 + [("B2", 5, 0)] * 2 + [("B4", 5, 0)] * 3)
    assert popular_products(ratings) == ["B4", "B2", "B3"]
    assert popular_products(ratings, n=1) == ["B4"]


def test_last_days_looks_back_from_the_latest_rating():
    ratings = ratings_of([("B1", 5, 7)] * 5 + [("B2", 5, 8)] * 2 + [("B3", 5, 9), ("B9", 1, 10)])
    assert popular_products(ratings, last_days=2) == ["B3"]  # B2 is exactly two days older than the latest rating
    assert popular_products(ratings, last_days=3) == ["B2", "B3"]
    assert popular_products(ratings, last_days=4) == ["B1", "B2", "B3"]


def test_smoothing_distrusts_a_single_review():
    ratings = ratings_of([("B1", 5, 0)] + [("B2", 5, 0)] * 60 + [("B2", 4, 0)] * 40 + [("B3", 1, 0)] * 50 + [("B3", 5, 0)] * 50)
    assert well_rated_products(ratings, strength=0) == ["B1", "B2", "B3"]
    assert well_rated_products(ratings, strength=20) == ["B2", "B1", "B3"]
    assert well_rated_products(ratings, n=2, strength=20) == ["B2", "B1"]


def test_recommend_skips_seen_and_keeps_order():
    assert recommend_popular(["B5", "B3", "B9", "B1"], seen={"B3"}, k=2) == ["B5", "B9"]
    assert recommend_popular(["B5", "B3"], seen={"B5"}, k=10) == ["B3"]
