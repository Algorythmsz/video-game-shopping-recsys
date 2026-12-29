"""Exercise 7-2. Search reviews by keyword (BM25), by meaning (vectors) and by both."""

import math
from collections import Counter
from collections.abc import Mapping, Sequence
from typing import Literal

import numpy as np

from gamerec.ai.embedding import Embed
from gamerec.ai.formats import Review, ReviewStore
from gamerec.ai.lookup import visible_reviews, words_of

K1, B = 1.5, 0.75


def bm25_scores(query: str, texts: Sequence[str], k1: float = K1, b: float = B) -> np.ndarray:
    """Score every text for the query with BM25. Return an array of len(texts).

    Split with words_of. For each different word w of the query:
        idf(w)  = ln(1 + (N - n + 0.5) / (n + 0.5))      N texts, n of them contain w
        part(w) = idf(w) * f * (k1 + 1) / (f + k1 * (1 - b + b * length / average_length))
    where f is how often w occurs in the text and length is its number of words.
    The score is the sum of part(w). A text without any query word scores 0.
    Return an empty array for no texts, and zeros if all texts are empty.
    """
    raise NotImplementedError  # TODO 7-2.1


def fuse(rankings: Sequence[Sequence[str]], k: int = 60) -> list[str]:
    """Combine several ranked lists of ids into one with reciprocal rank fusion.

    An id gets 1 / (k + rank) from every list it is in, with rank starting at 1. Highest sum first.
    On a tie, the id that appears first when you read the lists one after another comes first.
    """
    raise NotImplementedError  # TODO 7-2.2


class ReviewSearch:
    """Search inside the reviews of a few given products.

    vectors: review_id -> vector made with load_e5("passage"). embed_query: load_e5("query").
    Both are needed only for the modes "vector" and "both".
    """

    def __init__(
        self,
        store: ReviewStore,
        vectors: Mapping[str, np.ndarray] | None = None,
        embed_query: Embed | None = None,
    ):
        self.store, self.vectors, self.embed_query = store, vectors or {}, embed_query

    def search(
        self,
        query: str,
        product_ids: Sequence[str],
        k: int = 5,
        mode: Literal["keyword", "vector", "both"] = "keyword",
        before_ms: int | None = None,
        hide: tuple[str, str] | None = None,
    ) -> list[Review]:
        """Return the k best reviews of these products, best first.

        1. Take the reviews of product_ids from the store and keep those that visible_reviews allows.
           Do this BEFORE scoring. If you filter the top k afterwards, too few results are left, and the
           hidden review has already changed the word statistics.
        2. keyword: score "title. text" with bm25_scores and leave out reviews that score 0.
           vector: cosine similarity between the query vector and self.vectors. All vectors have length 1.
           Leave out reviews without a vector.
           In both modes, on a tie keep the order of the store.
        3. both: fuse the complete keyword list and the complete vector list, in this order.
        """
        raise NotImplementedError  # TODO 7-2.3


def hit_rate(found: Mapping[str, Sequence[str]], relevant: Mapping[str, set[str]]) -> float:
    """Share of questions with at least one relevant review among those found. This is finished code."""
    return sum(bool(set(found[q]) & relevant[q]) for q in relevant) / len(relevant)
