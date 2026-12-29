"""Exercise 2-1. The Two-Tower model: one network for users, one for products.

All indices start at 1. 0 means "padding" or "this product had no likes in training, so its ID means nothing".
"""

from collections.abc import Mapping, Sequence

import numpy as np
import pandas as pd
import torch
import torch.nn.functional as F
from torch import Tensor, nn


def recent_history(user_idx: np.ndarray, item_idx: np.ndarray, time_ms: np.ndarray, max_len: int) -> np.ndarray:
    """For each like, collect the products the same user liked before it. (Provided)

    The input is in ascending order of time_ms. The result is (number of likes, max_len), padded with 0 on the left.
    For likes at the same moment we cannot know which came first, so they are left out.
    """
    result = np.zeros((len(user_idx), max_len), dtype=np.int64)
    likes: dict[int, list[int]] = {}
    times: dict[int, list[int]] = {}
    for row, (user, item, now) in enumerate(zip(user_idx, item_idx, time_ms)):
        items, liked_at = likes.setdefault(user, []), times.setdefault(user, [])
        end = len(items)
        while end > 0 and liked_at[end - 1] == now:
            end -= 1
        past = items[max(0, end - max_len) : end]
        if past:
            result[row, -len(past) :] = past
        items.append(item)
        liked_at.append(now)
    return result


class TwoTower(nn.Module):
    """User tower and product tower. Both output vectors of dimension dim and length 1.

    content_dim is the length of the text (and image) vectors of a product. 0 means the model knows products only by ID.
    """

    def __init__(self, n_users: int, n_items: int, dim: int = 64, hidden: int = 128, content_dim: int = 0):
        super().__init__()
        self.user_embedding = nn.Embedding(n_users + 1, dim, padding_idx=0)
        self.item_embedding = nn.Embedding(n_items + 1, dim, padding_idx=0)
        self.content_layer = nn.Linear(content_dim, dim) if content_dim else None
        self.user_mlp = nn.Sequential(nn.Linear(2 * dim, hidden), nn.ReLU(), nn.Linear(hidden, dim))
        self.item_mlp = nn.Sequential(nn.Linear(dim, hidden), nn.ReLU(), nn.Linear(hidden, dim))

    def history_mean(self, history: Tensor) -> Tensor:
        """Mean of item_embedding over the recently liked products.

        history: (B, L) integers. 0 is padding, so leave it out of both numerator and denominator.
        Returns: (B, dim). A user without any history gets the zero vector (not NaN).
        """
        raise NotImplementedError  # TODO 2-1.1

    def user_vectors(self, user_idx: Tensor, history: Tensor) -> Tensor:
        """Concatenate user_embedding and history_mean in this order and feed them to user_mlp.

        user_idx: (B,), history: (B, L). Returns: (B, dim), where each row has L2 length 1.
        """
        raise NotImplementedError  # TODO 2-1.2

    def item_vectors(self, item_idx: Tensor, content: Tensor | None = None) -> Tensor:
        """Feed the ID vector, plus the content vector if the model uses one, to item_mlp. (Provided)

        item_idx: (B,), content: (B, content_dim). Returns: (B, dim), where each row has L2 length 1.
        A product with index 0 is described by its content alone. This is how a new product gets a vector.
        """
        base = self.item_embedding(item_idx)
        if self.content_layer is not None:
            base = base + self.content_layer(content)
        return F.normalize(self.item_mlp(base), dim=-1)


def in_batch_softmax_loss(user_vecs: Tensor, item_vecs: Tensor, temperature: float) -> Tensor:
    """Softmax loss that uses the other products in the batch as wrong answers.

    The correct product for user i is product i. The score is the dot product divided by temperature.
    user_vecs, item_vecs: (B, dim). Returns: mean loss over the B users (a scalar).
    """
    raise NotImplementedError  # TODO 2-1.3


def recommend_unseen(
    user_vecs: np.ndarray,
    item_vecs: np.ndarray,
    user_ids: Sequence[str],
    product_ids: Sequence[str],
    seen: Mapping[str, set[str]],
    k: int,
) -> dict[str, list[tuple[str, float]]]:
    """Recommend up to k products each user has not rated, as (product_id, score) in descending order of dot product.

    - user_vecs[i] is the vector of user_ids[i], item_vecs[j] that of product_ids[j].
    - A user missing from seen has not rated anything.
    - If there are k or more unseen products, always return k. Otherwise return as many as there are.
    - Scores are Python floats and IDs are Python strings.
    """
    raise NotImplementedError  # TODO 2-1.4


def to_frame(lists: Mapping[str, list[tuple[str, float]]]) -> pd.DataFrame:
    """The result of recommend_unseen as a table: user_id, product_id, rank (from 1), score. (Provided)"""
    rows = [(user, product, rank, score) for user, items in lists.items() for rank, (product, score) in enumerate(items, 1)]
    return pd.DataFrame(rows, columns=["user_id", "product_id", "rank", "score"])
