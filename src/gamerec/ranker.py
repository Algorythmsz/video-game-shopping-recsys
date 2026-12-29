"""Exercise 3-2. A small ranking model that cuts 100 candidates to 20.

Every feature is computed from ratings before one moment, history_end_ms. Never from the price or anything else that was
collected later.
"""

import hashlib
from collections.abc import Mapping, Sequence

import numpy as np
import pandas as pd

from gamerec.popularity import DAY_MS
from gamerec.ratings import LIKED

FEATURES = [
    "candidate_rank",  # position in the list of the candidate model
    "candidate_score",
    "n_ratings",  # how often the product was rated before
    "n_recent",  # the same, last 90 days only
    "liked_rate",  # smoothed share of likes
    "age_days",  # days since the first rating, -1 for a product without any
    "user_n_ratings",
    "platform_share",  # share of the user's past products on the same platform
    "store_share",  # share of the user's past products from the same maker
]


def shared_platform_rate(own: Sequence[Sequence[str]], candidate: Sequence[str]) -> float:
    """Share of a user's past products that run on at least one platform of the candidate.

    own: the platforms of each past product, for example [["PlayStation 4"], ["PC", "Mac"], []]
    candidate: the platforms of one candidate.

    - A past product without a known platform is left out of both numerator and denominator.
    - If the candidate has no known platform, or no past product has one, return -1.0 ("unknown"). That is not the same
      as 0.0, which means "this user never bought anything for this platform".
    """
    raise NotImplementedError  # TODO 3-2.1


def label_candidates(candidates: pd.DataFrame, answers: Mapping[str, set[str]]) -> pd.DataFrame:
    """Prepare training rows: which candidates did the user really like later?

    - Add the column label: 1 if product_id is in answers[user_id], else 0.
    - Keep only users with at least one 1. From the others the model cannot learn an order.
    - Sort by user_id, then rank, and number the index from 0. Do not change candidates itself.
    """
    raise NotImplementedError  # TODO 3-2.2


def top_k_per_user(frame: pd.DataFrame, k: int) -> pd.DataFrame:
    """Keep the k best rows per user by score and number them.

    - Returns the columns user_id, product_id, rank, score. rank runs from 1 without gaps.
    - Sorted by user_id, then rank. For equal scores, the smaller product_id comes first. Index from 0.
    - A user with fewer than k rows keeps them all.
    """
    raise NotImplementedError  # TODO 3-2.3


def part_of_user(user_id: str) -> str:
    """Divide the validation users for good: 60% to train on, 20% to stop training in time, 20% held out. (Provided)

    The held-out users are the only ones on whom scores and prompts may be tuned later.
    """
    number = int(hashlib.sha256(user_id.encode()).hexdigest(), 16) % 10
    return "fit" if number < 6 else "stop" if number < 8 else "held_out"


def build_features(
    candidates: pd.DataFrame, history: pd.DataFrame, products: pd.DataFrame, history_end_ms: int
) -> pd.DataFrame:
    """The columns of FEATURES, with the rows and index of candidates. (Provided)

    candidates: user_id, product_id, rank, score. history: ratings before history_end_ms.
    products: products.parquet. The platforms of a product are compared with shared_platform_rate.
    """
    if (history["timestamp_ms"] >= history_end_ms).any():
        raise ValueError("history contains ratings from after history_end_ms")
    info = products.set_index("product_id")
    product, user = candidates["product_id"], candidates["user_id"]

    by_product = history.groupby("product_id")
    count = by_product.size()
    recent = history[history["timestamp_ms"] >= history_end_ms - 90 * DAY_MS].groupby("product_id").size()
    likes = (history["rating"] >= LIKED).groupby(history["product_id"]).sum()
    average = float((history["rating"] >= LIKED).mean())
    n = product.map(count).fillna(0)
    age = (history_end_ms - product.map(by_product["timestamp_ms"].min())) / DAY_MS

    platforms = info["platforms"].map(tuple).to_dict()
    past = history[history["user_id"].isin(set(user))]
    own_platforms = past["product_id"].map(lambda p: platforms.get(p, ())).groupby(past["user_id"]).agg(list).to_dict()
    own_stores = past["product_id"].map(info["store"]).groupby(past["user_id"]).agg(list).to_dict()

    cache: dict[tuple, float] = {}  # a user has 100 candidates but only a few different platforms among them

    def platform_share(user_id: str, product_id: str) -> float:
        key = (user_id, platforms.get(product_id, ()))
        if key not in cache:
            cache[key] = shared_platform_rate(own_platforms.get(user_id, []), key[1])
        return cache[key]

    def store_share(user_id: str, store) -> float:
        own = own_stores.get(user_id)
        return own.count(store) / len(own) if own and isinstance(store, str) else -1.0

    return pd.DataFrame(
        {
            "candidate_rank": candidates["rank"].astype(float),
            "candidate_score": candidates["score"].astype(float),
            "n_ratings": n.astype(float),
            "n_recent": product.map(recent).fillna(0).astype(float),
            "liked_rate": (product.map(likes).fillna(0).astype(float) + 20 * average) / (n + 20),
            "age_days": age.fillna(-1),
            "user_n_ratings": user.map(history.groupby("user_id").size()).fillna(0).astype(float),
            "platform_share": [platform_share(u, p) for u, p in zip(user, product)],
            "store_share": [store_share(u, s) for u, s in zip(user, product.map(info["store"]))],
        },
        index=candidates.index,
    )[FEATURES]


def train_ranker(fit_x: pd.DataFrame, fit: pd.DataFrame, stop_x: pd.DataFrame, stop: pd.DataFrame, seed: int = 0):
    """Train LightGBM to put liked products first (LambdaRank). (Provided)

    fit and stop are results of label_candidates: rows of one user are next to each other, and each user is one group.
    Training stops when NDCG@10 on the stop users no longer rises.
    """
    import lightgbm as lgb  # imported here, so the exercises above work without LightGBM

    def dataset(x, rows, reference=None):
        groups = rows.groupby("user_id", sort=False).size().to_numpy()
        return lgb.Dataset(x[FEATURES], rows["label"], group=groups, reference=reference)

    params = {
        "objective": "lambdarank",
        "metric": "ndcg",
        "eval_at": [10],
        "learning_rate": 0.05,
        "num_leaves": 15,
        "min_data_in_leaf": 100,
        "lambda_l2": 1.0,
        "seed": seed,
        "deterministic": True,
        "force_col_wise": True,
        "verbosity": -1,
    }
    train = dataset(fit_x, fit)
    return lgb.train(
        params, train, num_boost_round=500, valid_sets=[dataset(stop_x, stop, train)],
        callbacks=[lgb.early_stopping(30, verbose=False)],
    )
