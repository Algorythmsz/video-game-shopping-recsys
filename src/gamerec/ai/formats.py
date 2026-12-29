"""The data that the recommender part and the AI part exchange. This is finished code.

Both owners work against these shapes. If the other part is not ready, `scripts/make_sample_data.py`
writes invented files in the same format.
"""

import json
from collections import defaultdict
from collections.abc import Iterable, Mapping
from dataclasses import asdict, dataclass, field
from pathlib import Path
from typing import Literal

import numpy as np
import pandas as pd

N_CANDIDATES = 20


@dataclass(frozen=True)
class Product:
    product_id: str
    title: str
    description: str = ""
    features: str = ""
    categories: tuple[str, ...] = ()
    platforms: tuple[str, ...] = ()
    price: float | None = None  # dollars in 2023. None means unknown, not free
    store: str | None = None


@dataclass(frozen=True)
class Review:
    review_id: str
    user_id: str
    product_id: str
    rating: float
    title: str
    text: str
    timestamp_ms: int


@dataclass(frozen=True)
class EvalCase:
    """One test user. The target is the product they liked later, which every method tries to place high."""

    user_id: str
    target_product_id: str
    target_time_ms: int
    history_end_ms: int  # the recommender and the taste text both use only what came before this


@dataclass(frozen=True)
class Taste:
    text: str
    polarity: Literal["likes", "dislikes"]
    review_id: str | None  # None only for a taste that the customer confirmed in the assistant
    quote: str


@dataclass(frozen=True)
class TasteProfile:
    user_id: str
    history_end_ms: int
    status: Literal["ok", "too_few_reviews", "failed"]
    tastes: tuple[Taste, ...] = ()
    model: str = ""
    prompt_version: str = ""


@dataclass(frozen=True)
class Reason:
    text: str
    review_id: str | None = None


@dataclass(frozen=True)
class Ordering:
    """What one method returned for one user."""

    user_id: str
    method: str  # "ranking", "embedding", "one_call" or "agent"
    product_ids: tuple[str, ...]
    reasons: Mapping[str, Reason] = field(default_factory=dict)
    fallback: str | None = None  # why the ranking order was returned instead
    shuffle_seed: int | None = None
    seconds: float = 0.0
    calls: int = 0
    input_tokens: int = 0
    output_tokens: int = 0
    usd: float = 0.0


def _tuple(value) -> tuple[str, ...]:
    return () if value is None else tuple(str(item) for item in value)


def load_products(path: str | Path) -> dict[str, Product]:
    products = {}
    for row in pd.read_parquet(path).to_dict("records"):
        price, store = row["price"], row["store"]
        products[row["product_id"]] = Product(
            row["product_id"],
            row["title"] or "",
            row["description"] or "",
            row["features"] or "",
            _tuple(row["categories"]),
            _tuple(row["platforms"]),
            None if pd.isna(price) else float(price),
            None if pd.isna(store) else store,
        )
    return products


class ReviewStore:
    """Reviews by product and by user. It does not hide anything: see visible_reviews in lookup.py."""

    def __init__(self, reviews: Iterable[Review]):
        self.by_id: dict[str, Review] = {}
        self.by_product: dict[str, list[Review]] = defaultdict(list)
        self.by_user: dict[str, list[Review]] = defaultdict(list)
        for review in reviews:
            self.by_id[review.review_id] = review
            self.by_product[review.product_id].append(review)
            self.by_user[review.user_id].append(review)

    def of_products(self, product_ids: Iterable[str]) -> list[Review]:
        return [review for product_id in product_ids for review in self.by_product.get(product_id, [])]

    def of_user(self, user_id: str) -> list[Review]:
        return list(self.by_user.get(user_id, []))


def load_reviews(
    path: str | Path,
    product_ids: Iterable[str] = (),
    user_ids: Iterable[str] = (),
    newest_per_product: int | None = None,
) -> ReviewStore:
    """Read only the reviews of these products or by these users. All of them would fill the memory."""
    wanted = {"product_id": set(product_ids), "user_id": set(user_ids)}
    filters = [[(column, "in", values)] for column, values in wanted.items() if values]
    if not filters:
        return ReviewStore([])
    columns = ["review_id", "user_id", "product_id", "rating", "title", "text", "timestamp_ms"]
    frame = pd.read_parquet(path, columns=columns, filters=filters).fillna({"title": "", "text": ""})
    if newest_per_product:
        frame = frame.sort_values("timestamp_ms").groupby("product_id").tail(newest_per_product)
    return ReviewStore(
        Review(str(r[0]), str(r[1]), str(r[2]), float(r[3]), r[4], r[5], int(r[6]))
        for r in frame.itertuples(index=False)
    )


def load_cases(path: str | Path) -> dict[str, EvalCase]:
    frame = pd.read_parquet(path)
    if frame["user_id"].duplicated().any():
        raise ValueError("eval_cases must have one row per user")
    if (frame["history_end_ms"] > frame["target_time_ms"]).any():
        raise ValueError("history_end_ms must not be later than target_time_ms")
    return {
        r.user_id: EvalCase(r.user_id, r.target_product_id, int(r.target_time_ms), int(r.history_end_ms))
        for r in frame.itertuples()
    }


def check_candidates(frame: pd.DataFrame) -> pd.DataFrame:
    """Raise ValueError if the hand-over from the ranking model breaks the agreed format."""
    if frame.duplicated(["user_id", "product_id"]).any():
        raise ValueError("a user has the same candidate twice")
    ranks = frame.groupby("user_id")["rank"].agg(lambda r: sorted(r) == list(range(1, N_CANDIDATES + 1)))
    if not ranks.all():
        raise ValueError(f"every user needs ranks 1 to {N_CANDIDATES} without gaps")
    return frame.sort_values(["user_id", "rank"], ignore_index=True)


def load_candidates(path: str | Path) -> dict[str, list[str]]:
    """user_id -> 20 product ids in the order of the ranking model."""
    frame = check_candidates(pd.read_parquet(path))
    return {user_id: list(rows) for user_id, rows in frame.groupby("user_id")["product_id"]}


def load_popularity(path: str | Path) -> dict[str, int]:
    """product_id -> number of training reviews. For the bias check only. Never show it to an LLM."""
    frame = pd.read_parquet(path, columns=["product_id", "popularity"]).drop_duplicates("product_id")
    return dict(zip(frame["product_id"], frame["popularity"].astype(int)))


def save_vectors(path: str | Path, ids: list[str], vectors: np.ndarray, model: str, key: str = "product_ids") -> None:
    """Write the file format that gamerec.images.load_vectors and the Two-Tower model read too."""
    Path(path).parent.mkdir(parents=True, exist_ok=True)
    np.savez_compressed(path, **{key: np.array(ids, dtype=str)}, vectors=vectors.astype(np.float32), model=model)


def load_vectors(path: str | Path, key: str = "product_ids") -> tuple[dict[str, np.ndarray], str]:
    """Return (id -> vector, name of the model that made them)."""
    with np.load(path) as data:
        return dict(zip(data[key].tolist(), data["vectors"])), str(data["model"])


def append_json(path: str | Path, item) -> None:
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("a", encoding="utf-8") as file:
        file.write(json.dumps(asdict(item), ensure_ascii=False) + "\n")


def _rows(path: str | Path) -> list[dict]:
    path = Path(path)
    if not path.exists():
        return []
    with path.open(encoding="utf-8") as file:
        return [json.loads(line) for line in file if line.strip()]


def load_tastes(path: str | Path) -> dict[str, TasteProfile]:
    return {
        row["user_id"]: TasteProfile(**{**row, "tastes": tuple(Taste(**taste) for taste in row["tastes"])})
        for row in _rows(path)
    }


def load_orderings(path: str | Path) -> list[Ordering]:
    return [
        Ordering(
            **{
                **row,
                "product_ids": tuple(row["product_ids"]),
                "reasons": {key: Reason(**reason) for key, reason in row["reasons"].items()},
            }
        )
        for row in _rows(path)
    ]
