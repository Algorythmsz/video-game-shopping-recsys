import pytest
from ai_fakes import CATALOG

from gamerec.ai.filters import (
    Conditions,
    check_product,
    filter_products,
    platforms_in,
    tighten,
)
from gamerec.ai.formats import Product


@pytest.mark.parametrize(
    "text, expected",
    [
        ("A game for my Switch", ["Nintendo Switch"]),
        ("NINTENDO SWITCH or ps5", ["Nintendo Switch", "PlayStation 5"]),
        ("ps5 or switch, really switch", ["PlayStation 5", "Nintendo Switch"]),
        ("wii u", ["Wii U"]),
        ("wii u and wii", ["Wii U", "Wii"]),
        ("xbox", ["Xbox One", "Xbox Series X & S"]),
        ("xbox one or xbox", ["Xbox One", "Xbox Series X & S"]),
        ("Xbox Series X & S", ["Xbox Series X & S"]),
        ("Mac or PSP", ["Mac", "Sony PSP"]),
        ("upcoming epic games, switching jobs", []),
        ("", []),
    ],
)
def test_platforms_in(text, expected):
    assert platforms_in(text) == expected


def test_aliases_are_plain_text():
    assert platforms_in("c64", {"c.4": ("X",)}) == []


def product(price=20.0, platforms=("PC",)):
    return Product("x", "X", price=price, platforms=platforms)


@pytest.mark.parametrize(
    "item, conditions, expected",
    [
        (product(None, ()), {}, "ok"),
        (product(30.0), {"max_price": 30}, "ok"),
        (product(30.01), {"max_price": 30}, "fails"),
        (product(10.0), {"min_price": 10}, "ok"),
        (product(9.99), {"min_price": 10}, "fails"),
        (product(0.0), {"max_price": 0}, "ok"),
        (product(5.0), {"max_price": 0}, "fails"),
        (product(None), {"max_price": 30}, "unknown"),
        (product(None), {"min_price": 30}, "unknown"),
        (product(), {"platforms": ["PC", "Wii"]}, "ok"),
        (product(), {"platforms": ["Wii"]}, "fails"),
        (product(platforms=()), {"platforms": ["Wii"]}, "unknown"),
        (product(None), {"max_price": 30, "platforms": ["Wii"]}, "fails"),
        (product(99.0, ()), {"max_price": 30, "platforms": ["Wii"]}, "fails"),
        (product(platforms=()), {"max_price": 30, "platforms": ["Wii"]}, "unknown"),
    ],
)
def test_check_product(item, conditions, expected):
    assert check_product(item, Conditions(**conditions)) == expected


def test_filter_keeps_order_and_counts_unknown():
    kept, unknown = filter_products(["g5", "g4", "gone", "g3", "g1"], CATALOG, Conditions(max_price=30))
    assert (kept, unknown) == (["g3", "g1"], 1)


def test_tighten_never_loosens():
    old = Conditions(max_price=30, platforms=["PC"])
    assert tighten(old, Conditions()) == old
    assert tighten(old, Conditions(max_price=99)).max_price == 30
    assert tighten(old, Conditions(max_price=10, platforms=["Wii"])) == Conditions(max_price=10, platforms=["PC"])
    assert tighten(Conditions(), Conditions(platforms=["Switch", "Dreamcast"])).platforms == [
        "Nintendo Switch",
        "Dreamcast",
    ]
