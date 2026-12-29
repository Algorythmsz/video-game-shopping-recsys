"""1-1 and 1-2: matrix factorization (ALS), and a list for every user.

Notation: r_ui = 1 if user u gave product i 4 or 5 stars, else 0. p_ui = (r_ui > 0), c_ui = 1 + alpha * r_ui
Loss: sum_{all u, i} c_ui * (p_ui - x_u · y_i)^2 + reg * (sum |x_u|^2 + sum |y_i|^2)
"""

from dataclasses import dataclass

import numpy as np
import pandas as pd
from scipy import sparse

from gamerec.ratings import LIKED


@dataclass(frozen=True)
class Interactions:
    user_ids: np.ndarray  # row number -> user_id
    product_ids: np.ndarray  # column number -> product_id
    likes: sparse.csr_array  # 1 where the user gave at least LIKED stars (used for training)
    seen: sparse.csr_array  # 1 where the user gave any rating (used to remove products already rated)


@dataclass(frozen=True)
class ALSModel:
    user_factors: np.ndarray  # (n_users, n_factors)
    item_factors: np.ndarray  # (n_items, n_factors)
    losses: list[float]  # the loss recorded at each iteration


def build_interactions(ratings: pd.DataFrame) -> Interactions:
    """Turn the ratings into two (users x products) sparse matrices. (given)"""
    rows, user_ids = pd.factorize(ratings["user_id"], sort=True)
    cols, product_ids = pd.factorize(ratings["product_id"], sort=True)
    shape = (len(user_ids), len(product_ids))

    def to_matrix(values) -> sparse.csr_array:
        matrix = sparse.coo_array((values, (rows, cols)), shape=shape).tocsr()  # csr adds up repeated pairs
        matrix.eliminate_zeros()
        matrix.data[:] = 1.0  # so we set them back to 1
        return matrix

    return Interactions(
        user_ids=np.asarray(user_ids),
        product_ids=np.asarray(product_ids),
        likes=to_matrix((ratings["rating"] >= LIKED).to_numpy(dtype=np.float64)),
        seen=to_matrix(np.ones(len(ratings))),
    )


def solve_factors(
    ratings: sparse.csr_array, fixed: np.ndarray, reg: float, alpha: float
) -> np.ndarray:
    """Keep `fixed` as it's and find, for each row of ratings, the vector with the smallest loss.

    ratings: (n_rows, n_cols) 1 for a like. Cells that aren't stored are 0.
    fixed: (n_cols, n_factors) vectors of the other side
    Returns: (n_rows, n_factors)

    - Cells without a like count in the loss as well (p = 0, c = 1).
    - A row without any like gets the zero vector.
    - Don't make ratings dense, it won't fit in memory.
    """
    raise NotImplementedError  # TODO 1-1.1


def implicit_loss(
    ratings: sparse.csr_array,
    user_factors: np.ndarray,
    item_factors: np.ndarray,
    reg: float,
    alpha: float,
) -> float:
    """Compute the loss at the top of this file exactly, over all (user, product) pairs. (given)

    A full n_users x n_items array would need about 19 GB here. So we first treat every cell as empty. The sum of
    (0 - x·y)^2 over all cells then follows from X^T X and Y^T Y, which are only f x f. After that we correct the
    liked cells.
    """
    cells = ratings.tocoo()
    scores = np.einsum("ij,ij->i", user_factors[cells.row], item_factors[cells.col])
    if_all_empty = np.sum((user_factors.T @ user_factors) * (item_factors.T @ item_factors))
    correction = np.sum((1 + alpha * cells.data) * (1 - scores) ** 2 - scores**2)
    penalty = reg * (np.sum(user_factors**2) + np.sum(item_factors**2))
    return float(if_all_empty + correction + penalty)


def fit_als(
    ratings: sparse.csr_array,
    n_factors: int = 64,
    n_iters: int = 10,
    reg: float = 10.0,
    alpha: float = 10.0,
    seed: int = 0,
) -> ALSModel:
    """Take turns: solve for the user vectors, then for the product vectors.

    - Start the product vectors with small normal values (standard deviation 0.01) from np.random.default_rng(seed).
    - One iteration = update the user vectors, then the product vectors, then record the loss.
    - losses has length n_iters. The same seed gives the same result.
    """
    raise NotImplementedError  # TODO 1-1.2


def recommend_top_k(
    user_factors: np.ndarray,
    item_factors: np.ndarray,
    seen: sparse.csr_array,
    k: int,
    batch_size: int = 1024,
) -> list[np.ndarray]:
    """For each user, pick up to k column numbers in descending order of score (dot product).

    - Leave out everything stored in seen.
    - If fewer than k products are left, return only those.
    - Only build the scores of batch_size users at a time.
    - k can be larger than the number of products.
    """
    raise NotImplementedError  # TODO 1-2.1


def recommendation_table(model: ALSModel, interactions: Interactions, k: int) -> pd.DataFrame:
    """Columns user_id, product_id, rank (from 1), score. Users without a like aren't in it. (given)"""
    rows = np.flatnonzero(np.diff(interactions.likes.indptr) > 0)
    top = recommend_top_k(model.user_factors[rows], model.item_factors, interactions.seen[rows], k)
    sizes = [len(columns) for columns in top]
    row_of, columns = np.repeat(rows, sizes), np.concatenate(top)
    return pd.DataFrame(
        {
            "user_id": interactions.user_ids[row_of],
            "product_id": interactions.product_ids[columns],
            "rank": np.concatenate([np.arange(1, size + 1) for size in sizes]),
            "score": np.einsum("ij,ij->i", model.user_factors[row_of], model.item_factors[columns]),
        }
    )
