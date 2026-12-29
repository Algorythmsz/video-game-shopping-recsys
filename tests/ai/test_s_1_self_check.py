import pytest
from ai_fakes import CATALOG, review

from gamerec.ai.filters import Conditions
from gamerec.ai.self_check import Pick, find_problems, prices_in


@pytest.mark.parametrize(
    "text, expected",
    [
        ("$29.99, was $1,059", [29.99, 1059.0]),
        ("It costs $30.", [30.0]),
        ("$ 5 or $5.5!", [5.0, 5.5]),
        ("4 players on PS5, 100% fun", []),
        ("$1,234,567.80", [1234567.8]),
        ("$1000", [1000.0]),
        ("$20, 30 levels", [20.0]),
    ],
)
def test_prices_in(text, expected):
    assert prices_in(text) == expected


def pick(product_id="g1", reason="fun", review_id=None, quote=None):
    return Pick(product_id=product_id, reason=reason, review_id=review_id, quote=quote)


SEEN = {"r1": review("r1"), "r2": review("r2", product="g3", text="So calm")}


def kinds(*picks, conditions=None, offered=tuple(CATALOG)):
    return find_problems(picks, CATALOG, offered, Conditions(**(conditions or {})), SEEN)


def test_a_good_answer_has_no_problems():
    good = pick(reason="Only $29.99, under your $30.", review_id="r1", quote="great  WITH friends")
    assert kinds(good, pick("g3", review_id="r2"), conditions={"max_price": 30}) == []


def test_an_invented_product_skips_the_other_checks():
    assert kinds(pick("g99", "$1", "r9", "x"), pick("g99")) == [("g99", "unknown_product")] * 2


def test_products_must_come_from_a_tool_and_only_once():
    assert kinds(pick(), pick("g3"), pick(), offered=["g3"]) == [
        ("g1", "not_offered"),
        ("g1", "not_offered"),
        ("g1", "repeated"),
    ]


def test_unknown_values_break_conditions():
    assert kinds(pick("g4"), conditions={"max_price": 50}) == [("g4", "breaks_conditions")]
    assert kinds(pick("g2"), conditions={"platforms": ["PC"]}) == [("g2", "breaks_conditions")]


def test_wrong_prices():
    assert kinds(pick(reason="Just $19.99")) == [("g1", "wrong_price")]
    assert kinds(pick(reason="$29.99 instead of $59.99")) == [("g1", "wrong_price")]
    assert kinds(pick("g4", reason="Only $10")) == [("g4", "wrong_price")]
    assert kinds(pick("g3", reason="$30 is above $20"), conditions={"min_price": 20}) == []


def test_reviews_must_have_been_read_and_fit_the_product():
    assert kinds(pick(review_id="r9")) == [("g1", "unread_review")]
    assert kinds(pick(review_id="r2")) == [("g1", "unread_review")]


def test_quotes_need_a_valid_review():
    assert kinds(pick(quote="great with friends")) == [("g1", "false_quote")]
    assert kinds(pick(review_id="r1", quote="great alone")) == [("g1", "false_quote")]
    assert kinds(pick(review_id="r2", quote="So calm")) == [("g1", "unread_review"), ("g1", "false_quote")]


def test_all_problems_come_in_order():
    bad = pick("g2", "$1", "r9", "x")
    found = kinds(bad, conditions={"max_price": 5}, offered=[])
    assert [k for _, k in found] == ["not_offered", "breaks_conditions", "wrong_price", "unread_review", "false_quote"]
