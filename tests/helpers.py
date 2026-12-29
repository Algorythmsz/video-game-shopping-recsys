"""Small builders shared by the tests. All products and users are invented."""

import pandas as pd


def make_ratings(rows):
    """Ratings from a list of (user_id, product_id, rating, timestamp_ms)."""
    return pd.DataFrame(rows, columns=["user_id", "product_id", "rating", "timestamp_ms"]).astype(
        {"rating": "float64", "timestamp_ms": "int64"}
    )
