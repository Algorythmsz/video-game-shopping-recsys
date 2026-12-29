import json

import pytest
from ai_fakes import CATALOG, ScriptedLLM, profile, review, say, turn, use

from gamerec.ai.assistant import (
    FALLBACK_TEXT,
    N_POOL,
    N_SHOWN,
    FindArgs,
    Session,
    TasteArgs,
    answer,
    resolve_pending,
)
from gamerec.ai.filters import Conditions
from gamerec.ai.formats import Ordering, Product
from gamerec.ai.llm import LLMError


def make_session(calls=None, recommended=("g5", "g4", "g3", "g2", "g1"), catalog=CATALOG, tastes=None):
    calls = {} if calls is None else calls

    def recommend(user_id, k):
        calls.setdefault("recommend", []).append((user_id, k))
        return list(recommended)

    def reorder(taste_profile, ids):
        calls.setdefault("reorder", []).append((taste_profile.user_id, list(ids)))
        return Ordering(taste_profile.user_id, "test", tuple(reversed(ids)))

    return Session(tastes or profile("co-op"), catalog, recommend, reorder, lambda q, i: [review("r1", product=i)])


def find(session, words=None, **conditions):
    return session.find(FindArgs(words=words, conditions=Conditions(**conditions)))


def ids(result):
    return [p["product_id"] for p in result["products"]]


# ---- find


def test_without_words_the_recommender_is_asked():
    calls = {}
    session = make_session(calls)
    result = find(session, "  ", max_price=30)
    assert calls["recommend"] == [("u1", N_POOL)]
    assert calls["reorder"] == [("u1", ["g3", "g2", "g1"])]
    assert ids(result) == session.offered == ["g1", "g2", "g3"]
    assert result["n_unknown"] == 1


def test_with_words_the_product_search_is_used():
    calls = {}
    assert ids(find(make_session(calls), "farm")) == ["g4", "g3"]
    assert "recommend" not in calls


def test_nothing_found_means_no_reordering():
    calls = {}
    result = find(make_session(calls), "zzz")
    assert (result["products"], result["n_unknown"]) == ([], 0)
    assert "reorder" not in calls


def test_a_limit_stays_for_the_whole_request():
    session = make_session()
    find(session, max_price=20)
    assert ids(find(session)) == ["g2"]
    assert session.conditions.max_price == 20


def test_offered_grows_without_repeats():
    session = make_session()
    find(session, "farm")
    find(session, "quiet farm kart")
    assert sorted(session.offered) == ["g1", "g3", "g4", "g5"]
    assert session.offered[:2] == ["g4", "g3"]


def test_only_20_are_reordered_and_only_a_few_returned():
    calls, many = {}, {f"p{i:02}": Product(f"p{i:02}", "Game", price=1.0) for i in range(30)}
    session = make_session(calls, recommended=list(many), catalog=many)
    result = find(session)
    assert calls["reorder"][0][1] == list(many)[:20]
    assert ids(result) == session.offered == [f"p{i:02}" for i in range(19, 19 - N_SHOWN, -1)]


# ---- saving a taste


def test_nothing_is_saved_without_a_yes():
    session = make_session()
    before = session.profile
    assert not resolve_pending(session, True)
    session.pending = TasteArgs(text="horror", polarity="dislikes")
    assert not resolve_pending(session, False)
    assert session.profile is before and session.pending is None


def test_a_confirmed_taste_is_added():
    session = make_session(tastes=profile(status="too_few_reviews"))
    session.pending = TasteArgs(text="horror", polarity="dislikes")
    assert resolve_pending(session, True)
    taste = session.profile.tastes[-1]
    assert (taste.text, taste.polarity, taste.review_id, taste.quote) == ("horror", "dislikes", None, "")
    assert session.profile.status == "ok" and session.pending is None


def test_known_tastes_are_not_added_twice():
    session = make_session()
    session.pending = TasteArgs(text=" CO-OP ", polarity="likes")
    assert not resolve_pending(session, True)
    session.pending = TasteArgs(text="co-op", polarity="dislikes")
    assert resolve_pending(session, True)
    assert [t.text for t in session.profile.tastes] == ["co-op", "co-op"]


def test_the_llm_cannot_confirm():
    session = make_session()
    assert set(session.tools()) == {"find_products", "look_up_reviews", "show_products", "propose_taste"}
    llm = ScriptedLLM(
        turn("tool_use", use("propose_taste", text="horror", polarity="dislikes")), turn("end_turn", say("ok"))
    )
    answer(session, ask("no horror"), llm)
    assert len(session.profile.tastes) == 1 and session.pending.text == "horror"


# ---- answer


def ask(words="a game under $30"):
    return [
        {"role": "user", "content": "earlier"},
        {"role": "assistant", "content": "hello"},
        {"role": "user", "content": words},
    ]


def search_step(**conditions):
    return turn("tool_use", use("find_products", words=None, conditions=conditions))


def show_step(*product_ids):
    picks = [{"product_id": i, "reason": "fits", "review_id": None, "quote": None} for i in product_ids]
    return turn("tool_use", use("show_products", picks=picks))


def test_a_complete_answer():
    session, messages = make_session(), ask()
    llm = ScriptedLLM(search_step(max_price=30), show_step("g1"), turn("end_turn", say("Try this.")))
    result = answer(session, messages, llm)
    assert (result.text, [p.product_id for p in result.picks], result.fallback) == ("Try this.", ["g1"], None)
    assert len(messages) == 8
    assert "Nintendo Switch, PC, PlayStation 4" in llm.systems[0]


def test_a_wrong_pick_goes_back_to_the_llm():
    llm = ScriptedLLM(search_step(max_price=30), show_step("g5"), show_step("g3"), turn("end_turn", say("ok")))
    result = answer(make_session(), ask(), llm)
    assert [p.product_id for p in result.picks] == ["g3"]
    error = llm.conversations[2][-1]["content"][0]
    assert error["is_error"] and "g5: not_offered" in error["content"] and "breaks_conditions" in error["content"]


def test_an_answer_without_products_is_not_a_failure():
    result = answer(make_session(), ask(), ScriptedLLM(turn("end_turn", say("Nothing fits."))))
    assert (result.text, result.picks, result.fallback) == ("Nothing fits.", (), None)


def test_the_state_of_the_last_request_is_cleared():
    session = make_session()
    find(session, max_price=1)
    session.offered.append("g2")
    answer(session, ask(), ScriptedLLM(search_step(), turn("end_turn", say("x"))))
    assert session.conditions == Conditions()
    assert len(session.offered) == 5


def test_the_fallback_keeps_what_was_understood():
    session, messages = make_session(), ask()
    llm = ScriptedLLM(search_step(max_price=30, platforms=["Nintendo Switch"]), turn("max_tokens"))
    result = answer(session, messages, llm)
    assert (result.text, result.fallback) == (FALLBACK_TEXT, "max_tokens")
    assert [p.product_id for p in result.picks] == ["g1", "g3"]
    assert result.picks[0].reason == "" and result.picks[0].review_id is None
    assert [m["content"] for m in messages] == ["earlier", "hello"]


def test_the_fallback_without_any_search():
    result = answer(make_session(recommended=["g5", "g5", "g3", "g2", "g1"]), ask(), ScriptedLLM(LLMError("down")))
    assert result.fallback == "LLMError"
    assert [p.product_id for p in result.picks] == ["g5", "g3", "g2"]


def test_the_fallback_survives_a_broken_recommender():
    session = make_session()

    def broken(user_id, k):
        raise ConnectionError

    llm = ScriptedLLM(turn("tool_use", use("find_products", words="farm", conditions={})), LLMError("down"))
    session.recommend = broken
    assert [p.product_id for p in answer(session, ask(), llm).picks] == ["g4", "g3"]


def test_max_turns():
    llm = ScriptedLLM(*[search_step() for _ in range(9)])
    assert answer(make_session(), ask(), llm, max_turns=2).fallback == "max_turns"


def test_reviews_of_unknown_products_cannot_be_read():
    session = make_session()
    llm = ScriptedLLM(
        turn("tool_use", use("look_up_reviews", product_id="g1", question="?")), turn("end_turn", say(""))
    )
    answer(session, ask(), llm)
    result = llm.conversations[1][-1]["content"][0]
    assert result["is_error"] and session.seen_reviews == {}


# ---- the chat page


def test_the_page_needs_a_login(monkeypatch):
    testclient = pytest.importorskip("fastapi.testclient")
    from gamerec.ai.web import create_app

    monkeypatch.delenv("APP_PASSWORD", raising=False)
    with pytest.raises(RuntimeError):
        create_app(make_session, None)
    monkeypatch.setenv("APP_USER", "me")
    monkeypatch.setenv("APP_PASSWORD", "secret")
    llm = ScriptedLLM(
        turn("tool_use", use("propose_taste", text="horror", polarity="dislikes")), turn("end_turn", say("Remember?"))
    )
    client = testclient.TestClient(create_app(make_session, llm))
    for path in ("/", "/docs", "/openapi.json"):
        assert client.get(path).status_code == (401 if path == "/" else 404)
    assert client.get("/", auth=("me", "wrong")).status_code == 401
    assert client.get("/", auth=("me", "secret")).status_code == 200
    body = {"conversation": "12345678", "text": "I hate horror"}
    assert client.post("/chat", json=body).status_code == 401
    reply = client.post("/chat", json=body, auth=("me", "secret")).json()
    assert (reply["text"], reply["pending"], reply["products"]) == ("Remember?", "dislikes: horror", [])
    confirm = {"conversation": "12345678", "yes": True}
    assert client.post("/confirm", json=confirm, auth=("me", "secret")).json() == {"changed": True}
    json.dumps(reply)
