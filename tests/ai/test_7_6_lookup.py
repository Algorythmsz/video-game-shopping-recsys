import json

from ai_fakes import CATALOG, review

from gamerec.ai.lookup import (
    MAX_DESCRIPTION,
    find_products,
    product_facts,
    sample_reviews,
    visible_reviews,
)


def ids(reviews):
    return [r.review_id for r in reviews]


def test_visible_without_limits_keeps_everything_in_order():
    assert ids(visible_reviews([review("b"), review("a")])) == ["b", "a"]


def test_a_review_from_the_same_moment_is_already_too_late():
    rows = [review("old", time=99), review("same", time=100), review("new", time=101)]
    assert ids(visible_reviews(rows, before_ms=100)) == ["old"]


def test_time_zero_is_a_limit_too():
    assert visible_reviews([review(time=5)], before_ms=0) == []


def test_hide_needs_both_the_user_and_the_product():
    rows = [review("answer"), review("other user", user="u2"), review("other product", product="g2")]
    assert ids(visible_reviews(rows, hide=("u1", "g1"))) == ["other user", "other product"]


def test_find_counts_different_words():
    # g5 has both words, g1 has both too but a shorter title
    assert find_products(CATALOG, "kart party") == ["g1", "g5"]
    assert find_products(CATALOG, "farm farm farm kart party")[:2] == ["g1", "g5"]


def test_find_ties_use_title_length_then_id():
    assert find_products(CATALOG, "FARM") == ["g3", "g4"]
    twins = {"b": CATALOG["g1"].__class__("b", "Moon"), "a": CATALOG["g1"].__class__("a", "Moon")}
    assert find_products(twins, "moon") == ["a", "b"]


def test_find_respects_k_and_empty_requests():
    assert find_products(CATALOG, "farm", k=1) == ["g3"]
    assert find_products(CATALOG, "") == []
    assert find_products(CATALOG, "zzz") == []


def test_find_matches_whole_words_only():
    assert find_products(CATALOG, "art") == []


def test_facts_keep_order_and_report_unknown_ids():
    facts = product_facts(CATALOG, ["g3", "nope", "g1"])
    assert [p["product_id"] for p in facts["products"]] == ["g3", "g1"]
    assert facts["unknown_ids"] == ["nope"]
    assert set(facts["products"][0]) == {"product_id", "title", "price", "platforms", "description"}
    json.dumps(facts)


def test_an_unknown_price_stays_unknown():
    product = product_facts(CATALOG, ["g4"])["products"][0]
    assert product["price"] is None
    assert product["description"] == "A wheel for racing."
    assert product["platforms"] == ["PC"]


def test_long_descriptions_are_cut():
    long = {"x": CATALOG["g1"].__class__("x", "X", "a" * 999)}
    assert len(product_facts(long, ["x"])["products"][0]["description"]) == MAX_DESCRIPTION


def test_sample_alternates_bad_and_good_newest_first():
    rows = [
        review("good old", rating=5, time=1),
        review("good new", rating=4, time=9),
        review("bad old", rating=1, time=2),
        review("bad new", rating=2, time=8),
        review("mixed", rating=3, time=99),
        review("empty", rating=1, time=100, text="  \n"),
    ]
    assert ids(sample_reviews(rows)) == ["bad new", "good new", "bad old", "good old", "mixed"]
    assert ids(sample_reviews(rows, n=2)) == ["bad new", "good new"]


def test_sample_goes_on_when_one_side_is_used_up():
    rows = [review(f"g{i}", rating=5, time=i) for i in range(3)] + [review("bad", rating=1), review("m", rating=3)]
    assert ids(sample_reviews(rows, n=4)) == ["bad", "g2", "g1", "g0"]


def test_sample_breaks_time_ties_by_id():
    assert ids(sample_reviews([review("b"), review("a")])) == ["a", "b"]
