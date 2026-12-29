import numpy as np
import pytest
from ai_fakes import review

from gamerec.ai.compare import (
    comparison_table,
    ndcg,
    order_everyone,
    same_top5,
    search_for_case,
    shuffled,
)
from gamerec.ai.formats import EvalCase, Ordering, ReviewStore


def case(user, target="t"):
    return EvalCase(user, target, 100, 50)


def row(user, *ids, **changes):
    return Ordering(user, "m", ids, **changes)


def test_same_top5():
    normal = [row("u1", *"abcdefg"), row("u2", *"abcdefg"), row("u3", *"abcdefg"), row("only here", *"abcde")]
    other = [row("u2", *"gfedcba"), row("u1", *"edcbagf"), row("u3", *"abcdefg", fallback="llm_error")]
    # u1: all five stay, u2: c, d and e stay, u3 doesn't count
    assert same_top5(normal, other) == pytest.approx((1 + 3 / 5) / 2)
    assert same_top5(other, normal) == pytest.approx((1 + 3 / 5) / 2)
    assert same_top5(normal, []) is None
    assert same_top5([row("u1", *"abcde", fallback="x")], [row("u1", *"abcde")]) is None


TWO = {"u1": case("u1"), "u2": case("u2")}


def table():
    return comparison_table(
        {
            "ranking": [row("u1", "x", "t"), row("u2", "x", "y", "t")],
            "embedding": [row("u2", "t", "x"), row("u1", "x", "t")],  # another order of users
            "one_call": [
                row("u1", "x", "t", seconds=1.0, usd=0.001, fallback="llm_error"),
                row("u2", "x", "y", "t", seconds=3.0, usd=0.003),
            ],
        },
        TWO,
        share_reached=0.1,
    )


def test_table_scores():
    result = table()
    second = 1 / np.log2(3)
    assert result["method"].tolist() == ["ranking", "embedding", "one_call"]
    assert result["n"].tolist() == [2, 2, 2]
    assert result["ndcg"].tolist() == pytest.approx([(second + 0.5) / 2, (second + 1) / 2, (second + 0.5) / 2])
    assert result["gain_all"].tolist() == pytest.approx([0, 0.025, 0])


def test_table_differences():
    result = table()
    assert result["vs_ranking"].tolist() == pytest.approx([0, 0.25, 0])
    assert result["vs_previous"].tolist() == pytest.approx([0, 0.25, -0.25])
    assert result.loc[1, ["vs_ranking_low", "vs_ranking_high"]].tolist() == pytest.approx([0, 0.5])
    assert result.loc[2, ["vs_previous_low", "vs_previous_high"]].tolist() == pytest.approx([-0.5, 0])
    assert result.loc[0].filter(like="vs_").tolist() == [0] * 6


def test_table_time_cost_and_fallbacks():
    last = table().loc[2]
    assert last["p95_seconds"] == pytest.approx(2.9)
    assert last["usd_per_1000"] == pytest.approx(2.0)
    assert last["fallback_rate"] == 0.5


def test_methods_must_cover_the_same_users():
    with pytest.raises(ValueError):
        comparison_table({"ranking": [row("u1", "t")], "agent": [row("u2", "t")]}, TWO, 1)
    with pytest.raises(ValueError):
        comparison_table({"ranking": [row("u1", "t")], "agent": [row("u1", "t"), row("u1", "t")]}, TWO, 1)


# ---- code that's already there


def test_ndcg():
    assert ndcg(["t"], "t") == 1
    assert ndcg(list("abcdefghi") + ["t"], "t") == pytest.approx(1 / np.log2(11))
    assert ndcg(list("abcdefghij") + ["t"], "t") == 0


def test_the_agent_cannot_find_the_answer():
    rows = [
        review("early answer", "u1", "t", time=10),
        review("answer", "u1", "t", time=100),
        review("later", "u2", "t", time=101),
        review("fine", "u3", "t", time=99),
    ]
    search = search_for_case(ReviewStore(rows), case("u1"))
    assert [r.review_id for r in search("great friends", "t")] == ["fine"]


def test_shuffled_keeps_the_products():
    ids = [str(i) for i in range(20)]
    assert shuffled(ids, "u1", None) == ids
    assert sorted(shuffled(ids, "u1", 1)) == sorted(ids)
    assert shuffled(ids, "u1", 1) == shuffled(ids, "u1", 1) != shuffled(ids, "u2", 1)


def test_order_everyone_measures_each_user():
    times = iter([0.0, 2.0, 5.0, 6.0])
    found = list(order_everyone(["u1", "u2"], lambda u, meter: row(u, "t"), clock=lambda: next(times)))
    assert [r.seconds for r in found] == [2.0, 1.0]
