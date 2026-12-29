"""Checks the hand-over between the two parts. All of it is finished code and passes from the start."""

import pandas as pd
import pytest
from ai_fakes import CATALOG, profile, review

from gamerec.ai import formats
from gamerec.ai.llm import Meter


def candidates(ids=None, ranks=None):
    ids = ids or [f"p{i}" for i in range(20)]
    return pd.DataFrame({"user_id": "u", "product_id": ids, "rank": ranks or list(range(1, 21)), "score": 1.0})


def test_candidates_are_checked():
    assert formats.check_candidates(candidates()[::-1])["product_id"].iloc[0] == "p0"
    with pytest.raises(ValueError):
        formats.check_candidates(candidates(ranks=list(range(20))))
    with pytest.raises(ValueError):
        formats.check_candidates(candidates(ids=["p0"] * 20))


def test_cases_must_not_use_the_future(tmp_path):
    row = {"user_id": "u", "target_product_id": "t", "target_time_ms": 5, "history_end_ms": 6}
    pd.DataFrame([row]).to_parquet(tmp_path / "c.parquet")
    with pytest.raises(ValueError):
        formats.load_cases(tmp_path / "c.parquet")


def test_products_and_reviews_survive_a_round_trip(tmp_path):
    pd.DataFrame([vars(p) for p in CATALOG.values()]).to_parquet(tmp_path / "p.parquet")
    assert formats.load_products(tmp_path / "p.parquet") == CATALOG
    rows = [review("a", time=1), review("b", "u2", time=2), review("c", "u2", "g2", time=3)]
    pd.DataFrame([vars(r) for r in rows]).to_parquet(tmp_path / "r.parquet")
    load = formats.load_reviews
    assert list(load(tmp_path / "r.parquet", product_ids=["g1"]).by_id) == ["a", "b"]
    assert set(load(tmp_path / "r.parquet", ["g2"], ["u1"]).by_id) == {"a", "c"}
    assert list(load(tmp_path / "r.parquet", ["g1"], newest_per_product=1).by_id) == ["b"]
    assert load(tmp_path / "r.parquet").by_id == {}


def test_tastes_and_orderings_survive_a_round_trip(tmp_path):
    formats.append_json(tmp_path / "t.jsonl", profile("a", "-b"))
    assert formats.load_tastes(tmp_path / "t.jsonl") == {"u1": profile("a", "-b")}
    ordering = formats.Ordering("u1", "agent", ("a", "b"), {"a": formats.Reason("why", "r1")})
    formats.append_json(tmp_path / "o.jsonl", ordering)
    assert formats.load_orderings(tmp_path / "o.jsonl") == [ordering]


def test_the_meter_counts_money():
    from ai_fakes import ScriptedLLM, reply, turn

    llm = ScriptedLLM(reply(None, tokens=(1_000_000, 0)), turn("end_turn"))
    llm.model = "claude-haiku-5-5"
    meter = Meter(llm)
    meter.ask("", "", None)
    meter.respond("", [], [])
    assert (meter.calls, meter.input_tokens, meter.output_tokens) == (2, 1_000_100, 10)
    assert meter.usd() == pytest.approx(0.100015)
