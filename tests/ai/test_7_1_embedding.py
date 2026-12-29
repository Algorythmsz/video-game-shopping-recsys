import numpy as np
import pytest

from gamerec.ai.embedding import MAX_CHARS, mean_pool, nearest, product_text
from gamerec.ai.formats import Product


def test_product_text_has_one_line_per_part():
    product = Product("x", "Kart", "Fun.", "2 players", ("Games", "Racing"), ("Switch", "PC"), 9.99, "Shop")
    assert product_text(product) == "Kart\nPlatforms: Switch, PC\nCategories: Games, Racing\n2 players\nFun."


def test_empty_parts_leave_no_empty_lines():
    assert product_text(Product("x", "Kart")) == "Kart"


def test_product_text_is_cut():
    assert len(product_text(Product("x", "Kart", "a" * 9999))) == MAX_CHARS


def test_padding_does_not_change_a_vector():
    tokens = np.array([[[3.0, 0.0], [0.0, 4.0], [99.0, 99.0]]])
    pooled = mean_pool(tokens, np.array([[1, 1, 0]]))
    assert pooled == pytest.approx(np.array([[0.6, 0.8]]))


def test_every_vector_has_length_one_and_empty_texts_are_zero():
    tokens = np.random.default_rng(0).normal(size=(3, 4, 5))
    mask = np.array([[1, 1, 1, 1], [1, 0, 0, 0], [0, 0, 0, 0]])
    lengths = np.linalg.norm(mean_pool(tokens, mask), axis=1)
    assert lengths == pytest.approx([1, 1, 0])


def test_nearest_ignores_the_length_of_vectors():
    vectors = np.array([[10.0, 10.0], [0.1, 0.0], [0.0, 5.0]])
    found = nearest(np.array([2.0, 0.0]), ["long", "right", "wrong"], vectors, k=2)
    assert [i for i, _ in found] == ["right", "long"]
    assert [s for _, s in found] == pytest.approx([1.0, 2**-0.5])


def test_nearest_handles_zeros_and_ties():
    vectors = np.array([[0.0, 0.0], [-1.0, 0.0], [1.0, 0.0], [2.0, 0.0]])
    found = nearest(np.array([1.0, 0.0]), ["zero", "opposite", "b", "a"], vectors)
    assert [i for i, _ in found] == ["b", "a", "zero", "opposite"]
    assert found[2][1] == 0
    assert all(s == 0 for _, s in nearest(np.zeros(2), ["x"], np.ones((1, 2))))
