import numpy as np
import pytest
from ai_fakes import profile

from gamerec.ai.reorder_embedding import order_with_embeddings, taste_scores

NONE = np.zeros((0, 2))
AXES = np.eye(2)


def test_the_closest_like_counts_not_the_average():
    products = np.array([[1.0, 0.0], [0.6, 0.8]])
    assert taste_scores(AXES, NONE, products, 0.5) == pytest.approx([1.0, 0.8])


def test_dislikes_are_subtracted():
    assert taste_scores(NONE, AXES[:1], AXES, 0.5) == pytest.approx([-0.5, 0.0])
    assert taste_scores(AXES[1:], AXES[:1], AXES, 2.0) == pytest.approx([-2.0, 1.0])


VECTORS = {"a": np.array([1.0, 0.0]), "b": np.array([0.0, 1.0]), "c": np.array([0.0, 1.0])}


def embed(texts):
    assert texts, "do not embed an empty list"
    return np.array([{"race": [1.0, 0.0], "farm": [0.0, 1.0]}[t] for t in texts])


def test_order_follows_the_tastes_and_keeps_ties():
    ordering = order_with_embeddings(profile("farm"), ["a", "c", "b"], VECTORS, embed)
    assert ordering.product_ids == ("c", "b", "a")
    assert (ordering.method, ordering.user_id, ordering.fallback) == ("embedding", "u1", None)


def test_only_dislikes():
    assert order_with_embeddings(profile("-farm"), ["b", "a", "c"], VECTORS, embed).product_ids == ("a", "b", "c")


def test_the_weight_is_used():
    tastes, ids = profile("farm", "-farm"), ["a", "b"]
    assert order_with_embeddings(tastes, ids, VECTORS, embed, weight=0.5).product_ids == ("b", "a")
    assert order_with_embeddings(tastes, ids, VECTORS, embed, weight=2).product_ids == ("a", "b")


def test_products_without_a_vector_go_last():
    ordering = order_with_embeddings(profile("race"), ["y", "b", "x", "a"], VECTORS, embed)
    assert ordering.product_ids == ("a", "b", "y", "x")


@pytest.mark.parametrize(
    "tastes, reason",
    [
        (profile(status="too_few_reviews"), "too_few_reviews"),
        (profile("race", status="failed"), "failed"),
        (profile(), "no_tastes"),
    ],
)
def test_fallback_is_the_ranking_order(tastes, reason):
    ordering = order_with_embeddings(tastes, ["b", "a"], VECTORS, embed)
    assert (ordering.product_ids, ordering.fallback) == (("b", "a"), reason)


def test_no_vectors_at_all():
    ordering = order_with_embeddings(profile("race"), ["y", "x"], VECTORS, embed)
    assert (ordering.product_ids, ordering.fallback) == (("y", "x"), "no_vectors")
