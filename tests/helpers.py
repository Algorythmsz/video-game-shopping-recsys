"""Makes small tables for the tests. The products and users don't exist."""

import pandas as pd


def make_ratings(rows):
    """Ratings from a list of (user_id, product_id, rating, timestamp_ms)."""
    return pd.DataFrame(rows, columns=["user_id", "product_id", "rating", "timestamp_ms"]).astype(
        {"rating": "float64", "timestamp_ms": "int64"}
    )
