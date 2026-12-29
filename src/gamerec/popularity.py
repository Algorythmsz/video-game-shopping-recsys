"""Exercise 0-4. Recommend the same popular products to everybody. The opponent every model has to beat."""

from collections.abc import Sequence, Set

import pandas as pd

from gamerec.ratings import LIKED

DAY_MS = 24 * 60 * 60 * 1000


def popular_products(ratings: pd.DataFrame, n: int | None = None, last_days: int | None = None) -> list[str]:
    """Return product IDs in descending order of likes (ratings of at least LIKED).

    - Leave out products without a single like.
    - For equal numbers, the smaller product_id comes first.
    - With last_days, count only ratings from the last_days * DAY_MS milliseconds up to the latest rating.
      A rating exactly last_days * DAY_MS older than the latest one no longer counts.
    - If n is None, return all of them.
    """
    raise NotImplementedError  # TODO 0-4.1


def well_rated_products(ratings: pd.DataFrame, n: int | None = None, strength: float = 20.0) -> list[str]:
    """Return product IDs in descending order of a smoothed average rating.

    score = (sum of the product's ratings + strength * average of all ratings) / (number of its ratings + strength)
    It is as if every product started with `strength` average ratings, so one 5-star review is not enough for the top.
    For equal scores, the smaller product_id comes first. If n is None, return all of them.
    """
    raise NotImplementedError  # TODO 0-4.2


def recommend_popular(ranked: Sequence[str], seen: Set[str], k: int) -> list[str]:
    """From a ranked list, pick the first k while skipping products the user has already rated."""
    raise NotImplementedError  # TODO 0-4.3
