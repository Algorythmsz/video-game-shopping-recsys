import random

import pytest

from gamerec.ai.report import Limits, blind_sheet, verdict

LIMITS = Limits(min_gain=0.01, max_p95_seconds=2.0, max_usd_per_1000=5.0)
GOOD = {"vs_previous": 0.03, "vs_previous_low": 0.01, "vs_previous_high": 0.05, "p95_seconds": 2.0, "usd_per_1000": 5.0}


@pytest.mark.parametrize(
    "changes, expected",
    [
        ({}, ("adopt", "worth_it")),
        ({"vs_previous_high": 0.009, "vs_previous_low": -1}, ("hold", "gain_too_small")),
        ({"vs_previous_high": 0.01, "vs_previous": 0.01}, ("adopt", "worth_it")),
        ({"vs_previous_low": 0.0}, ("hold", "not_proven")),
        ({"vs_previous_low": -0.01, "usd_per_1000": 99}, ("hold", "not_proven")),
        ({"usd_per_1000": 5.01, "p95_seconds": 9}, ("hold", "too_expensive")),
        ({"p95_seconds": 2.1, "vs_previous": 0.005}, ("adopt_with_conditions", "compute_in_advance")),
        ({"vs_previous": 0.009, "vs_previous_low": 0.001}, ("adopt_with_conditions", "gain_uncertain")),
    ],
)
def test_verdict(changes, expected):
    assert verdict(GOOD | changes, LIMITS) == expected


TEXTS = {m: {f"u{i}": f"{m} {i}" for i in range(12)} for m in ("ranking", "one_call", "agent")}


def test_sheet_and_key_belong_together():
    sheet, key = blind_sheet(TEXTS, seed=1)
    assert [row["user_id"] for row in sheet] == sorted(TEXTS["agent"])
    for row in sheet:
        assert list(row) == ["user_id", "A", "B", "C"]
        letters = key[row["user_id"]]
        assert sorted(letters.values()) == sorted(TEXTS)
        assert all(row[letter] == TEXTS[method][row["user_id"]] for letter, method in letters.items())
    assert len({tuple(k.values()) for k in key.values()}) > 2


def test_sheet_is_repeatable():
    assert blind_sheet(TEXTS, 1) == blind_sheet(TEXTS, 1) != blind_sheet(TEXTS, 2)
    rng, order = random.Random(1), list(TEXTS)
    rng.shuffle(order)
    assert list(blind_sheet(TEXTS, 1)[1]["u0"].values()) == order


def test_sheet_needs_the_same_users():
    with pytest.raises(ValueError):
        blind_sheet({"a": {"u1": "x"}, "b": {"u2": "x"}})
