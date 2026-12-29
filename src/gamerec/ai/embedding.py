"""Exercise 7-1. Turn product descriptions into vectors and find the products closest to a text."""

import hashlib
from collections.abc import Callable, Sequence

import numpy as np

from gamerec.ai.formats import Product

E5_MODEL = "intfloat/multilingual-e5-small"  # 384 numbers per text, at most 512 tokens, MIT licence
MAX_CHARS = 1500  # roughly what fits into 512 tokens of English

Embed = Callable[[list[str]], np.ndarray]


def product_text(product: Product) -> str:
    """Build the text that represents a product.

    One line per part, in this order: the title, "Platforms: A, B", "Categories: A, B", the features, the
    description. Leave out lines for parts that are empty. Cut the result to MAX_CHARS characters.
    Do not add the price or the store: two games are not similar because they cost the same.
    """
    raise NotImplementedError  # TODO 7-1.1


def mean_pool(token_vectors: np.ndarray, mask: np.ndarray) -> np.ndarray:
    """Turn one vector per token into one vector per text, with length 1.

    token_vectors: (texts, tokens, dim). mask: (texts, tokens), 1 for a real token and 0 for padding.

    - Average only the real tokens, then divide each result by its length.
    - A text without a single real token gives a vector of zeros, not NaN.
    """
    raise NotImplementedError  # TODO 7-1.2


def nearest(query: np.ndarray, ids: Sequence[str], vectors: np.ndarray, k: int = 10) -> list[tuple[str, float]]:
    """Return the k closest ids with their similarity, closest first.

    query has shape (dim,), vectors (len(ids), dim). Both may have any length, so compute the cosine
    similarity. A vector of zeros has similarity 0. On a tie, keep the order of ids.
    """
    raise NotImplementedError  # TODO 7-1.3


def load_e5(kind: str) -> Embed:
    """Load the real model. This is finished code. The first call downloads about 0.5 GB.

    kind is "passage" for things to be found (products, reviews) and "query" for what you search with.
    The model was trained with these words in front of each text and works worse without them.
    """
    import torch
    from transformers import AutoModel, AutoTokenizer

    tokenizer = AutoTokenizer.from_pretrained(E5_MODEL)
    model = AutoModel.from_pretrained(E5_MODEL).eval()

    def embed(texts: list[str], batch_size: int = 32) -> np.ndarray:
        parts = []
        for start in range(0, len(texts), batch_size):
            batch = [f"{kind}: {text}" for text in texts[start : start + batch_size]]
            inputs = tokenizer(batch, padding=True, truncation=True, max_length=512, return_tensors="pt")
            with torch.no_grad():
                tokens = model(**inputs).last_hidden_state
            parts.append(mean_pool(tokens.numpy(), inputs["attention_mask"].numpy()))
        return np.concatenate(parts).astype(np.float32)

    return embed


def embed_with_hash(texts: list[str], dim: int = 256) -> np.ndarray:
    """Counts words. For checking that the code runs without a model. Never use it for results."""
    out = np.zeros((len(texts), dim), dtype=np.float32)
    for row, text in enumerate(texts):
        for word in text.lower().replace(".", " ").replace(",", " ").split():
            out[row, int(hashlib.md5(word.encode()).hexdigest(), 16) % dim] += 1
    return out / np.maximum(np.linalg.norm(out, axis=1, keepdims=True), 1e-9)
