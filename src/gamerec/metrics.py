"""0-3: Recall@K, NDCG@K, and comparing two models. We score every model with this file."""

from collections.abc import Mapping, Sequence, Set

import numpy as np
import pandas as pd

from gamerec.ratings import LIKED


def recall_at_k(recommended: Sequence[str], relevant: Set[str], k: int) -> float:
    """How many of the relevant products made it into the top k?

    recommended: recommendations for one user, in rank order and without duplicates.
    relevant: the products this user liked later. If it's empty, return 0.0.
    Divide by the number of relevant products. That isn't k.
    """
    raise NotImplementedError  # TODO 0-3.1


def ndcg_at_k(recommended: Sequence[str], relevant: Set[str], k: int) -> float:
    """Between 0 and 1. The closer the relevant products are to the top, the higher.

    A relevant product is worth 1, others 0. At rank r (from 1), multiply by 1 / log2(r + 1).
    Then divide by the best score you could get with this many relevant products.
    Return 0.0 if relevant is empty.
    """
    raise NotImplementedError  # TODO 0-3.2


def evaluate(
    recommendations: Mapping[str, Sequence[str]], relevant: Mapping[str, Set[str]], k: int
) -> dict[str, float | int]:
    """Compute the scores per user and average them.

    If k is 10, the keys are "recall@10", "ndcg@10", "n_users".
    - Average over all users in relevant. A user who got no recommendations scores 0.
    - Skip users who aren't in relevant, because we don't know their right answers.
    - Raise ValueError if relevant is empty.
    """
    raise NotImplementedError  # TODO 0-3.3


def relevant_products(later: pd.DataFrame, seen: Mapping[str, Set[str]]) -> dict[str, set[str]]:
    """The right answers: what each user liked later and hadn't rated before. (given)

    Users without such a product aren't in it.
    """
    liked = later[later["rating"] >= LIKED]
    answers = liked.groupby("user_id")["product_id"].agg(set).to_dict()
    answers = {user: products - seen.get(user, set()) for user, products in answers.items()}
    return {user: products for user, products in answers.items() if products}


def paired_bootstrap(
    metric_a: np.ndarray, metric_b: np.ndarray, n_resamples: int = 2000, seed: int = 0
) -> tuple[float, float, float]:
    """Mean difference (b - a) and its 95% confidence interval, from one score per user for each model. (given)

    metric_a[i] and metric_b[i] belong to the same user. The users are drawn again with replacement n_resamples times,
    always the same users for both models. If the interval contains 0, this data can't tell us which model is better.
    """
    metric_a, metric_b = np.asarray(metric_a, dtype=float), np.asarray(metric_b, dtype=float)
    if metric_a.shape != metric_b.shape:
        raise ValueError("both metrics need one value for each of the same users")
    difference = metric_b - metric_a  # take the difference first, so the pairs stay together
    rng = np.random.default_rng(seed)
    means = [difference[rng.integers(0, len(difference), len(difference))].mean() for _ in range(n_resamples)]
    low, high = np.quantile(means, [0.025, 0.975])
    return float(difference.mean()), float(low), float(high)
