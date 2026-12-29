"""Tests code that's already there, so it passes from the start."""

import pytest
from helpers import make_ratings

from gamerec.periods import eval_cases, load_period
from gamerec.products import as_price, as_text, clean_product, clean_review, main_image, platforms_in, unique_reviews
from gamerec.split import TEST_START, VALID_START


@pytest.mark.parametrize(
    "text, expected",
    [
        ("Video Games | Nintendo 3DS | Games", ["Nintendo 3DS"]),
        ("Invented Racer - Wii U Edition", ["Wii U"]),
        ("Works with Xbox One and PC", ["Xbox One", "PC"]),
        ("PS4 / PS5 headset", ["PlayStation 5", "PlayStation 4"]),
        ("Epic machine", []),  # no "PC" or "Mac" inside other words
    ],
)
def test_platform_names(text, expected):
    assert platforms_in(text) == expected


def test_prices():
    assert as_price("29.99") == 29.99
    assert as_price("$1,299.00") == 1299
    assert [as_price(value) for value in (None, "", "None", "—", 0, "from 14.99", float("nan"))] == [None] * 7


def test_text_fields():
    assert as_text(["A  game.", None, "For two."]) == "A game. For two."
    assert as_text(None) == as_text([]) == ""


def test_product_has_no_field_from_after_the_test_period():
    raw = {"parent_asin": "B1", "title": "Invented Racer", "average_rating": 4.9, "rating_number": 9999,
           "categories": ["Video Games", "Nintendo Switch"], "price": "19.99", "bought_together": ["B2"]}
    assert clean_product(raw) == {
        "product_id": "B1", "title": "Invented Racer", "description": "", "features": "",
        "categories": ["Video Games", "Nintendo Switch"], "platforms": ["Nintendo Switch"], "price": 19.99, "store": None,
    }


def test_main_image():
    images = [{"large": "https://example.com/2.jpg", "variant": "PT01"}, {"large": "https://example.com/1.jpg", "variant": "MAIN"}]
    assert main_image(images) == "https://example.com/1.jpg"
    assert main_image([]) is None and main_image(None) is None


def test_reviews_get_a_stable_id_and_repeats_are_dropped():
    raw = {"user_id": "AE1", "parent_asin": "B1", "rating": 5.0, "title": "Good", "text": "Fun.", "timestamp": 1, "helpful_vote": 7}
    assert clean_review(raw)["review_id"] == clean_review(dict(raw))["review_id"]
    assert "helpful_vote" not in clean_review(raw)
    assert len(list(unique_reviews([raw, dict(raw), {**raw, "text": "Other."}, {**raw, "parent_asin": "B9"}], {"B1"}))) == 2


def test_hidden_product_is_the_latest_liked_one_the_user_did_not_know():
    ratings = make_ratings(
        [
            ("AE1", "B1", 5, VALID_START - 5),
            ("AE1", "B2", 5, VALID_START + 5),
            ("AE1", "B3", 5, TEST_START + 1),
            ("AE1", "B4", 4, TEST_START + 2),
            ("AE1", "B5", 1, TEST_START + 3),  # not liked
            ("AE1", "B2", 5, TEST_START + 4),  # already rated before
        ]
    )
    case = eval_cases(load_period("test", ratings)).to_dict("records")
    assert case == [{"user_id": "AE1", "target_product_id": "B4", "target_time_ms": TEST_START + 2, "history_end_ms": TEST_START}]
