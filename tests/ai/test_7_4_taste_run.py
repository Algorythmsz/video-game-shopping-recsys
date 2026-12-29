import pytest
from ai_fakes import CATALOG, ScriptedLLM, reply, review

from gamerec.ai.formats import EvalCase
from gamerec.ai.llm import LLMError
from gamerec.ai.taste import (
    PROMPT_VERSION,
    ProposedTaste,
    ProposedTastes,
    TasteRun,
    cost_report,
    pick_users,
    summarise_user,
)


def taste(text="co-op", review_id="r1", quote="with friends", polarity="likes"):
    return ProposedTaste(text=text, polarity=polarity, review_id=review_id, quote=quote)


THREE = [review("r1", time=1), review("r2", time=2), review("r3", time=3)]


def answer(*tastes, **changes):
    return reply(ProposedTastes(tastes=list(tastes)), **changes)


def test_too_few_reviews_cost_nothing():
    llm = ScriptedLLM()
    profile, run = summarise_user("u1", THREE, 3, CATALOG, llm)  # r3 is too late
    assert profile.status == run.status == "too_few_reviews"
    assert profile.tastes == () and llm.prompts == []


def test_a_good_reply_becomes_a_profile():
    llm = ScriptedLLM(answer(taste(), taste("horror", quote="never said")))
    profile, run = summarise_user("u1", THREE, 50, CATALOG, llm)
    assert [t.text for t in profile.tastes] == ["co-op"]
    assert (profile.user_id, profile.history_end_ms, profile.status) == ("u1", 50, "ok")
    assert (profile.model, profile.prompt_version) == ("scripted", PROMPT_VERSION)
    assert run == TasteRun("u1", "ok", 100, 10, 1)
    assert llm.prompts[0].startswith("<reviews>") and '"r3"' in llm.prompts[0]


def test_no_tastes_is_an_honest_result():
    profile, run = summarise_user("u1", THREE, 50, CATALOG, ScriptedLLM(answer()))
    assert (profile.status, profile.tastes) == ("ok", ())


def test_a_second_try_and_the_tokens_of_the_first():
    llm = ScriptedLLM(reply(None, "max_tokens", (100, 8000)), answer(taste()))
    profile, run = summarise_user("u1", THREE, 50, CATALOG, llm)
    assert profile.status == "ok"
    assert (run.input_tokens, run.output_tokens) == (200, 8010)


def test_failing_twice_is_failed():
    llm = ScriptedLLM(LLMError("timeout"), reply(None, "refusal"), answer(taste()))
    profile, run = summarise_user("u1", THREE, 50, CATALOG, llm)
    assert (profile.status, run.status, profile.tastes) == ("failed", "failed", ())
    assert run.input_tokens == 100
    assert len(llm.steps) == 1  # the third call was not made


def test_cost_report():
    runs = [
        TasteRun("a", "ok", 1_000_000, 100_000),
        TasteRun("b", "too_few_reviews"),
        TasteRun("c", "failed", 1_000_000, 0),
        TasteRun("d", "ok"),
    ]
    report = cost_report(runs, (0.10, 0.50), 1000)
    assert abs(report["total_usd"] - 0.25) < 1e-9
    assert abs(report["usd_per_user"] - 0.0625) < 1e-9
    assert abs(report["projected_usd"] - 62.5) < 1e-9
    assert abs(report["failure_rate"] - 1 / 3) < 1e-9
    assert set(cost_report([], (1, 1), 5).values()) == {0.0}
    assert cost_report([runs[1]], (1, 1), 5)["failure_rate"] == 0.0


def case(user, target="t"):
    return EvalCase(user, target, 100, 50)


CASES = {u: case(u) for u in ["u5", "u1", "u2", "u3", "u4", "u6", "no candidates"]}
CANDIDATES = {"u1": ["t"], "u2": ["x"], "u3": ["x", "t"], "u4": ["t"], "u5": ["t"], "u6": ["t"], "no case": ["t"]}
READABLE = {"u1", "u2", "u3", "u4", "u5", "no case", "no candidates"}  # u6 wrote too few reviews


def test_only_users_that_can_show_a_difference_are_picked():
    users, share = pick_users(CASES, CANDIDATES, READABLE, 99)
    assert users == ["u1", "u3", "u4", "u5"]
    assert share == pytest.approx(4 / 6)


def test_the_draw_is_repeatable_and_sorted():
    import random

    expected = sorted(random.Random(3).sample(["u1", "u3", "u4", "u5"], 2))
    assert pick_users(CASES, CANDIDATES, READABLE, 2, seed=3) == (expected, pytest.approx(4 / 6))
    draws = {tuple(pick_users(CASES, CANDIDATES, READABLE, 2, seed=s)[0]) for s in range(20)}
    assert len(draws) > 1 and all(list(d) == sorted(d) for d in draws)


def test_nobody_to_compare():
    with pytest.raises(ValueError):
        pick_users({"a": case("a")}, {"b": ["t"]}, {"a", "b"}, 5)
    assert pick_users({"a": case("a")}, {"a": ["x"]}, {"a"}, 5) == ([], 0)
