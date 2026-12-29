"""2-9: product pictures. Join them with the text vectors, and search them with words."""

from collections.abc import Mapping, Sequence

import numpy as np


def join_content(
    product_ids: Sequence[str], text: Mapping[str, np.ndarray], image: Mapping[str, np.ndarray], image_dim: int
) -> np.ndarray:
    """One content vector per product, in the order of product_ids: [text part, image part, has_image].

    - Text and image vectors come in with length 1. Leave them like that, so neither side weighs more.
    - Many products have no picture vector. Fill their image part with zeros and set has_image to 0.0, otherwise 1.0.
    - If a text vector is missing, raise a KeyError with the product ID.
    - Returns: float32, shape (number of products, text_dim + image_dim + 1)
    """
    raise NotImplementedError  # TODO 2-9.1


def search_images(
    query: np.ndarray, product_ids: Sequence[str], vectors: np.ndarray, k: int
) -> list[tuple[str, float]]:
    """Find the pictures closest to a text, as (product_id, cosine similarity) with the best first.

    query is the vector of the text from the same CLIP model. It can have any length above 0. The vectors have length 1.
    Return at most k products.
    """
    raise NotImplementedError  # TODO 2-9.2


def load_vectors(path) -> dict[str, np.ndarray]:
    """Read a vector file (product_ids, vectors, model) as {product_id: vector}. (given)"""
    saved = np.load(path)
    return dict(zip(saved["product_ids"].tolist(), saved["vectors"]))
