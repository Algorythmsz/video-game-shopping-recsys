"""2-1: Two-Tower, one network for users and one for products.

Indices start at 1. A 0 means padding, or a product that had no likes in training, so its ID tells us nothing.
"""

from collections.abc import Mapping, Sequence

import numpy as np
import pandas as pd
import torch
import torch.nn.functional as F
from torch import Tensor, nn


def recent_history(user_idx: np.ndarray, item_idx: np.ndarray, time_ms: np.ndarray, max_len: int) -> np.ndarray:
    """For each like, the products the same user liked before it. (given)

    The input is in ascending order of time_ms. The result is (number of likes, max_len), padded with 0 on the left.
    If two likes have the same time we don't know which came first, so we leave them out.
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
    """The user tower and the product tower. Both return vectors with dim numbers and length 1.

    content_dim is the length of the text (and image) vectors of a product. With 0 the model only knows product IDs.
    """

    def __init__(self, n_users: int, n_items: int, dim: int = 64, hidden: int = 128, content_dim: int = 0):
        super().__init__()
        self.user_embedding = nn.Embedding(n_users + 1, dim, padding_idx=0)
        self.item_embedding = nn.Embedding(n_items + 1, dim, padding_idx=0)
        self.content_layer = nn.Linear(content_dim, dim) if content_dim else None
        self.user_mlp = nn.Sequential(nn.Linear(2 * dim, hidden), nn.ReLU(), nn.Linear(hidden, dim))
        self.item_mlp = nn.Sequential(nn.Linear(dim, hidden), nn.ReLU(), nn.Linear(hidden, dim))

    def history_mean(self, history: Tensor) -> Tensor:
        """Average item_embedding over the recently liked products.

        history: (B, L) integers. 0 is padding, so it mustn't count in the numerator or the denominator.
        Returns: (B, dim). A user without any history gets zeros, no NaN.
        """
        raise NotImplementedError  # TODO 2-1.1

    def user_vectors(self, user_idx: Tensor, history: Tensor) -> Tensor:
        """Concatenate user_embedding and history_mean, in this order, and send them through user_mlp.

        user_idx: (B,), history: (B, L). Returns: (B, dim), where each row has L2 length 1.
        """
        raise NotImplementedError  # TODO 2-1.2

    def item_vectors(self, item_idx: Tensor, content: Tensor | None = None) -> Tensor:
        """Send the ID vector, plus the content vector if there is one, through item_mlp. (given)

        item_idx: (B,), content: (B, content_dim). Returns: (B, dim), where each row has L2 length 1.
        For index 0 only the content counts. That's how a new product gets a vector.
        """
        base = self.item_embedding(item_idx)
        if self.content_layer is not None:
            base = base + self.content_layer(content)
        return F.normalize(self.item_mlp(base), dim=-1)


def in_batch_softmax_loss(user_vecs: Tensor, item_vecs: Tensor, temperature: float) -> Tensor:
    """Softmax loss, with the other products in the batch as wrong answers.

    The right product for user i is product i. The score is the dot product divided by temperature.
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
    - If a user isn't in seen, they haven't rated anything.
    - If there are k or more unseen products, return exactly k. Otherwise all there are.
    - Return plain Python floats and strings.
    """
    raise NotImplementedError  # TODO 2-1.4


def to_frame(lists: Mapping[str, list[tuple[str, float]]]) -> pd.DataFrame:
    """recommend_unseen as a table: user_id, product_id, rank (from 1), score. (given)"""
    rows = [(user, product, rank, score) for user, items in lists.items() for rank, (product, score) in enumerate(items, 1)]
    return pd.DataFrame(rows, columns=["user_id", "product_id", "rank", "score"])
