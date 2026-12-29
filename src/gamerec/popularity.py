"""0-4: the same popular products for everybody. Every model has to beat this one."""

from collections.abc import Sequence, Set

import pandas as pd

from gamerec.ratings import LIKED

DAY_MS = 24 * 60 * 60 * 1000


def popular_products(ratings: pd.DataFrame, n: int | None = None, last_days: int | None = None) -> list[str]:
    """Return product IDs in descending order of likes (ratings of at least LIKED).

    - Leave out products without a single like.
    - For equal numbers, the smaller product_id comes first.
    - With last_days, count only ratings from the last_days * DAY_MS milliseconds up to the latest rating.
      A rating exactly last_days * DAY_MS older than the latest one is already out.
    - If n is None, return all of them.
    """
    raise NotImplementedError  # TODO 0-4.1


def well_rated_products(ratings: pd.DataFrame, n: int | None = None, strength: float = 20.0) -> list[str]:
    """Return product IDs in descending order of a smoothed average rating.

    score = (sum of the product's ratings + strength * average of all ratings) / (number of its ratings + strength)
    As if every product started with `strength` average ratings, so a single 5-star review doesn't get you to the top.
    For equal scores, the smaller product_id comes first. If n is None, return all of them.
    """
    raise NotImplementedError  # TODO 0-4.2


def recommend_popular(ranked: Sequence[str], seen: Set[str], k: int) -> list[str]:
    """The first k of a ranked list, without products the user has already rated."""
    raise NotImplementedError  # TODO 0-4.3
