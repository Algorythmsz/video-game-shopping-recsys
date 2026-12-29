"""Exercise 7-10. Reordering 1: sort the candidates by how close they are to the taste text. No LLM call."""

from collections.abc import Mapping, Sequence

import numpy as np

from gamerec.ai.embedding import Embed
from gamerec.ai.formats import Ordering, TasteProfile

DISLIKE_WEIGHT = 0.5  # a first guess. Choose it on the validation users, never on the test users


def taste_scores(likes: np.ndarray, dislikes: np.ndarray, products: np.ndarray, weight: float) -> np.ndarray:
    """Score each product against the tastes. All vectors have length 1.

    likes: (n_likes, dim), dislikes: (n_dislikes, dim), products: (n_products, dim). likes or dislikes may
    have 0 rows.

    score = (similarity to the closest like) - weight * (similarity to the closest dislike)
    A part with no rows counts as 0.

    Why not embed the whole summary at once? "Avoids horror" and "loves horror" land close together,
    because an embedding mostly captures the subject. So dislikes get their own vectors and are subtracted.
    """
    raise NotImplementedError  # TODO 7-10.1


def order_with_embeddings(
    profile: TasteProfile,
    ranked_ids: Sequence[str],
    vectors: Mapping[str, np.ndarray],
    embed_query: Embed,
    weight: float = DISLIKE_WEIGHT,
) -> Ordering:
    """Reorder ranked_ids by taste_scores, highest first. On a tie, keep the ranking order.

    - If profile.status is not "ok", return the ranking order with the status as fallback.
      If there are no tastes, use the fallback "no_tastes".
    - Embed the tastes with embed_query([text, ...]), likes and dislikes separately. Do not call it with an
      empty list.
    - A product without a vector goes to the end, in the ranking order.
      If no product has one, use the fallback "no_vectors".
    - method is "embedding". You may leave seconds at 0: order_everyone in compare.py measures it.
    """
    raise NotImplementedError  # TODO 7-10.2
