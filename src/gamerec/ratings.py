"""Exercise 0-1. Load the ratings and check whether they can be trusted."""

from pathlib import Path

import pandas as pd

LIKED = 4.0  # 4 or 5 stars count as "liked"
SOURCE_COLUMNS = {
    "user_id": "user_id",
    "parent_asin": "product_id",  # the source says to use the parent ID: colours and editions share one
    "rating": "rating",
    "timestamp": "timestamp_ms",
}


def load_ratings(path: str | Path) -> pd.DataFrame:
    """Read the ratings file (CSV, may be compressed) and give it the column names of this project.

    - Keep only the columns in SOURCE_COLUMNS, in that order, under their new names.
    - If a column is missing, raise a ValueError that contains its original name.
    - user_id and product_id are strings, also when an ID consists only of digits, such as "0439394422".
    - rating is a float and timestamp_ms an int64.
    - Sort by ascending timestamp_ms. For equal times, keep the order of the file. Number the index from 0.
    """
    raise NotImplementedError  # TODO 0-1.1


def summarize_ratings(ratings: pd.DataFrame) -> dict[str, int | float | str]:
    """Summarize the ratings.

    Keys: n_rows, n_users, n_products, first_day, last_day, liked_share, n_repeats
    - first_day and last_day are UTC dates written as "2021-08-11".
    - liked_share is the share of ratings that are at least LIKED.
    - n_repeats is the number of rows whose (user_id, product_id) already appeared in an earlier row.
    """
    raise NotImplementedError  # TODO 0-1.2


def seen_products(ratings: pd.DataFrame) -> dict[str, set[str]]:
    """All products each user has rated, liked or not. They are not recommended again. (Provided)"""
    return ratings.groupby("user_id")["product_id"].agg(set).to_dict()
