import numpy as np
import pytest

from gamerec.images import join_content, search_images

TEXT = {"B1": np.array([1.0, 0.0]), "B2": np.array([0.0, 1.0])}
IMAGE = {"B2": np.array([0.6, 0.8, 0.0])}


def test_text_and_image_are_put_side_by_side():
    got = join_content(["B2", "B1"], TEXT, IMAGE, image_dim=3)
    assert got.dtype == np.float32
    assert got == pytest.approx(np.array([[0, 1, 0.6, 0.8, 0, 1], [1, 0, 0, 0, 0, 0]]))


def test_a_product_without_text_is_named():
    with pytest.raises(KeyError, match="B9"):
        join_content(["B1", "B9"], TEXT, IMAGE, image_dim=3)


def test_search_puts_the_closest_picture_first():
    vectors = np.array([[1.0, 0.0], [0.6, 0.8], [0.0, 1.0]])
    got = search_images(np.array([0.0, 5.0]), ["B1", "B2", "B3"], vectors, k=2)
    assert [product for product, _ in got] == ["B3", "B2"]
    assert [score for _, score in got] == pytest.approx([1.0, 0.8])  # the length of the query does not matter


def test_search_with_k_larger_than_the_number_of_pictures():
    assert len(search_images(np.array([1.0, 0.0]), ["B1"], np.array([[1.0, 0.0]]), k=5)) == 1
