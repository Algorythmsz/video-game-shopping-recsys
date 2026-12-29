import pytest
from ai_fakes import CATALOG

from gamerec.ai.assistant import Answer
from gamerec.ai.filters import Conditions
from gamerec.ai.requests30 import Request, compare_grades, load_requests, score_answer
from gamerec.ai.self_check import Pick


def picks(*ids):
    return tuple(Pick(product_id=i, reason="", review_id=None, quote=None) for i in ids)


def score(answer, empty=False, **conditions):
    return score_answer(Request("e1", "clear", "?", Conditions(**conditions), empty), answer, CATALOG)


def test_a_good_answer():
    assert score(Answer("x", picks("g1", "g3")), max_price=30) == {
        "request_id": "e1",
        "kind": "clear",
        "fallback": False,
        "n_invented": 0,
        "n_breaking": 0,
        "passed": True,
    }


def test_mistakes_are_counted():
    result = score(Answer("x", picks("g1", "g5", "g4", "fake", "fake")), max_price=30)
    assert (result["n_invented"], result["n_breaking"], result["passed"]) == (2, 2, False)
    assert not score(Answer("x", picks("fake")))["passed"]
    assert not score(Answer("x", picks("g1", "g5")), max_price=30)["passed"]


def test_empty_answers():
    assert not score(Answer("nothing"))["passed"]
    assert score(Answer("nothing"), empty=True)["passed"]
    assert not score(Answer("x", picks("g1")), empty=True)["passed"]


def test_a_fallback_never_passes():
    result = score(Answer("x", picks("g1"), "LLMError"))
    assert result["fallback"] is True and result["passed"] is False


def test_grades():
    first = {"a": True, "b": True, "c": False, "d": True}
    second = {"d": False, "a": True, "b": True, "c": False}
    result = compare_grades(first, second)
    assert result["agreement"] == 0.75
    assert result["kappa"] == pytest.approx((0.75 - 0.5) / 0.5)
    assert result["discuss"] == ["d"]
    result = compare_grades({"b": True, "a": True, "c": True}, {"b": False, "a": False, "c": True})
    assert result["discuss"] == ["a", "b"]
    assert result["kappa"] == pytest.approx(0)


def test_kappa_when_everyone_says_yes():
    assert compare_grades({"a": True}, {"a": True})["kappa"] == 1.0
    for bad in ({}, {"b": True}):
        with pytest.raises(ValueError):
            compare_grades(bad, {"a": True} if bad else {})


def test_the_example_requests_load():
    from gamerec.paths import REPO

    rows = load_requests(REPO / "evals/ai/requests_30.jsonl")
    assert rows[0].conditions.max_price == 30


def test_repeated_ids_are_refused(tmp_path):
    line = '{"request_id": "e1", "kind": "clear", "text": "x"}\n'
    (tmp_path / "r.jsonl").write_text(line * 2)
    with pytest.raises(ValueError):
        load_requests(tmp_path / "r.jsonl")
