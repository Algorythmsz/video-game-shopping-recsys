"""Exercise 1-3. An API that returns recommendations computed in advance.

It uses neither numpy nor pandas, so the deployed image is small and starts fast.
What it shows is public, so it returns only product numbers, names and scores. No reviews, prices or pictures.
"""

import json
import os
from dataclasses import dataclass
from pathlib import Path
from typing import Annotated, Literal

from fastapi import FastAPI, Query
from fastapi import Path as UrlPath
from pydantic import BaseModel

MAX_K = 20
Source = Literal["personal", "popular"]
Scored = tuple[str, float | None]  # (product_id, score). Popular products have no personal score, so None.
UserId = Annotated[str, UrlPath(pattern="^[A-Z0-9]{8,40}$")]  # what a user ID of the dataset looks like


@dataclass(frozen=True)
class RecommendationStore:
    model: str  # the name of the model that made the lists
    users: dict[str, tuple[Scored, ...]]  # user_id -> products in recommended order
    popular: list[str]  # product_id values by popularity, at least twice MAX_K
    titles: dict[str, str]  # product_id -> name


class Item(BaseModel):
    product_id: str
    title: str
    score: float | None


class RecommendationResponse(BaseModel):
    user_id: str
    source: Source
    model: str
    items: list[Item]


def load_store(path: str | Path) -> RecommendationStore:
    """Read the recommendation file line by line, which needs far less memory than reading it whole. (Provided)

    The first line holds model, popular and titles. Every other line is one user: [user_id, [[product_id, score], ...]]
    """
    with open(path, encoding="utf-8") as lines:
        head = json.loads(next(lines))
        if len(set(head["popular"])) < 2 * MAX_K:
            raise ValueError(f"popular needs at least {2 * MAX_K} distinct products")
        ids = {product: product for product in head["titles"]}  # one shared copy of each ID
        users = {}
        for line in lines:
            user_id, items = json.loads(line)
            users[user_id] = tuple((ids.get(product, product), score) for product, score in items)
    return RecommendationStore(head["model"], users, head["popular"], head["titles"])


def recommend_for_user(store: RecommendationStore, user_id: str, k: int) -> tuple[list[Scored], Source]:
    """Return k products with their scores, and where they came from.

    - User with recommendations: the first k in order, source "personal"
    - If there are fewer than k, fill the rest by popularity, with score None. Never include the same product twice.
    - Unknown user or empty recommendation list: the top k by popularity, with score None, source "popular"
    - Do not change the lists in store.
    """
    raise NotImplementedError  # TODO 1-3.1


def create_app(store: RecommendationStore) -> FastAPI:
    app = FastAPI(title="Video game recommendations")

    # Cloud Run reserves some paths that end in z, so we use /health instead of /healthz.
    @app.get("/health")
    def health() -> dict[str, str | int]:
        return {"status": "ok", "model": store.model, "n_users": len(store.users)}

    @app.get("/recommendations/{user_id}")
    def recommendations(
        user_id: UserId,
        k: int = 10,
    ) -> RecommendationResponse:
        """TODO 1-3.2: build the response with recommend_for_user. Take the names from store.titles.

        Reject with 422 if k is less than 1 or greater than MAX_K.
        Do not check with an if. Use Annotated and Query, in the way UserId above does it for the user ID.
        """
        raise NotImplementedError  # TODO 1-3.2

    return app


def app_from_env() -> FastAPI:
    """Entry point called by uvicorn. Reads the recommendation file once, when the server starts. (Provided)"""
    return create_app(load_store(os.environ.get("RECS_PATH", "artifacts/recommendations.jsonl")))
