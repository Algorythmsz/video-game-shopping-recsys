"""One place that decides who is judged on what, so that every model is compared in the same way. (Provided)

period   the model may learn from    it is judged on
valid    train                       valid     use it as often as you like to choose settings
test     train and valid             test      use it once, at the end
"""

from dataclasses import dataclass

import numpy as np
import pandas as pd

from gamerec import paths
from gamerec.metrics import relevant_products
from gamerec.popularity import popular_products, recommend_popular
from gamerec.ratings import LIKED, load_ratings, seen_products
from gamerec.split import TEST_START, VALID_START, check_no_leakage, split_by_time

TOP_N = 100  # candidates saved per user
GROUPS = ["0", "1-4", "5-9", "10+"]  # number of ratings the model could learn from


@dataclass(frozen=True)
class Period:
    name: str
    history: pd.DataFrame  # ratings before history_end_ms
    later: pd.DataFrame  # ratings of the judged period
    history_end_ms: int
    seen: dict[str, set[str]]
    answers: dict[str, set[str]]  # user -> products liked later and not rated before
    popular: list[str]

    def complete(self, lists: dict[str, list[str]], k: int = TOP_N) -> dict[str, list[str]]:
        """One list for every judged user. Users the model cannot answer get popular products, as in the service."""
        return {
            user: lists.get(user) or recommend_popular(self.popular, self.seen.get(user, set()), k)
            for user in self.answers
        }

    def groups(self) -> dict[str, str]:
        """Which group of GROUPS each judged user belongs to."""
        sizes = np.array([len(self.seen.get(user, ())) for user in self.answers])
        names = np.select([sizes == 0, sizes < 5, sizes < 10], GROUPS[:3], GROUPS[3])
        return dict(zip(self.answers, names.tolist()))


def load_period(name: str, ratings: pd.DataFrame | None = None) -> Period:
    if ratings is None:
        if not paths.RATINGS.exists():
            raise SystemExit(f"{paths.RATINGS} is missing. Run scripts/download_data.sh or scripts/make_sample_data.py first.")
        ratings = load_ratings(paths.RATINGS)
    train, valid, test = split_by_time(ratings)
    check_no_leakage(train, valid)
    check_no_leakage(valid, test)
    if name == "valid":
        history, later, end = train, valid, VALID_START
    elif name == "test":
        history, later, end = pd.concat([train, valid]), test, TEST_START
    else:
        raise ValueError(f"period must be valid or test, not {name}")
    seen = seen_products(history)
    return Period(name, history, later, end, seen, relevant_products(later, seen), popular_products(history))


def eval_cases(period: Period) -> pd.DataFrame:
    """One hidden product per user for the reordering comparison: the latest one they liked in the period.

    Columns: user_id, target_product_id, target_time_ms, history_end_ms
    """
    later = period.later[period.later["rating"] >= LIKED].sort_values("timestamp_ms", kind="stable")
    known = [product in period.seen.get(user, ()) for user, product in zip(later["user_id"], later["product_id"])]
    last = later[~np.array(known, dtype=bool)].drop_duplicates("user_id", keep="last")
    return pd.DataFrame(
        {
            "user_id": last["user_id"],
            "target_product_id": last["product_id"],
            "target_time_ms": last["timestamp_ms"],
            "history_end_ms": period.history_end_ms,
        }
    ).sort_values("user_id", ignore_index=True)


def save_lists(name: str, period: str, frame: pd.DataFrame) -> None:
    """Save candidates (user_id, product_id, rank from 1, score) as artifacts/candidates/<period>/<name>.parquet."""
    path = paths.ARTIFACTS / f"candidates/{period}/{name}.parquet"
    path.parent.mkdir(parents=True, exist_ok=True)
    frame[["user_id", "product_id", "rank", "score"]].to_parquet(path, index=False)
    print(f"Saved {len(frame):,} candidates for {frame['user_id'].nunique():,} users to {path.relative_to(paths.HOME)}")


def load_lists(name: str, period: str) -> pd.DataFrame:
    path = paths.ARTIFACTS / f"candidates/{period}/{name}.parquet"
    if not path.exists():
        raise SystemExit(f"{path} is missing. Train {name} with --period {period} first.")
    return pd.read_parquet(path)


def as_lists(frame: pd.DataFrame) -> dict[str, list[str]]:
    """{user_id: [product_id, ...]} in rank order, the form metrics.evaluate expects."""
    return frame.sort_values(["user_id", "rank"]).groupby("user_id")["product_id"].agg(list).to_dict()


def popular_frame(period: Period, users: list[str], k: int) -> pd.DataFrame:
    """Popular products in the candidate format, for users the model cannot answer. The score only keeps the order."""
    rows = [
        (user, product, rank, float(-rank))
        for user in users
        for rank, product in enumerate(recommend_popular(period.popular, period.seen.get(user, set()), k), 1)
    ]
    return pd.DataFrame(rows, columns=["user_id", "product_id", "rank", "score"])
