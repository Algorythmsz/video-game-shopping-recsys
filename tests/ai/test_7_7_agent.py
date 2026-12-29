import json

import pytest
from ai_fakes import CATALOG, ScriptedLLM, profile, review, say, turn, use
from pydantic import BaseModel

from gamerec.ai.agent import (
    MAX_QUOTE_CHARS,
    AgentStopped,
    LookUpArgs,
    ReorderTask,
    Tool,
    ToolError,
    order_with_agent,
    run_agent,
    run_tool,
)
from gamerec.ai.formats import Reason
from gamerec.ai.llm import LLMError


class Number(BaseModel):
    n: int


def half(arguments):
    if arguments.n < 0:
        raise ToolError("use a positive number")
    if arguments.n % 2:
        raise RuntimeError("secret path /home/x")
    return {"half": arguments.n // 2, "word": "café"}


TOOLS = {"half": Tool("half", "Half of n.", Number, half)}

# ---- the loop


def test_run_tool():
    text, failed = run_tool(TOOLS, "half", {"n": 4})
    assert (json.loads(text), failed) == ({"half": 2, "word": "café"}, False)
    assert "café" in text


def test_run_tool_reports_every_failure():
    assert run_tool(TOOLS, "nope", {}) == ("unknown tool: nope", True)
    text, failed = run_tool(TOOLS, "half", {"n": "many"})
    assert failed and text.startswith("invalid arguments: ")
    assert run_tool(TOOLS, "half", {"n": -1}) == ("use a positive number", True)
    assert run_tool(TOOLS, "half", {"n": 3}) == ("the tool failed", True)


def ask(words="hi"):
    return [{"role": "user", "content": words}]


def test_the_loop_ends_with_the_text():
    messages, llm = ask(), ScriptedLLM(turn("end_turn", say("a"), say("b")))
    assert run_agent("sys", messages, TOOLS, llm) == "ab"
    assert messages[-1]["role"] == "assistant"
    assert llm.systems == ["sys"]
    assert llm.tools[0][0]["name"] == "half" and "input_schema" in llm.tools[0][0]


def test_all_results_go_into_one_message():
    first = turn("tool_use", say("hm"), use("half", "a", n=4), use("half", "b", n=-1))
    messages, llm = ask(), ScriptedLLM(first, turn("end_turn", say("done")))
    assert run_agent("s", messages, TOOLS, llm) == "done"
    assert [m["role"] for m in messages] == ["user", "assistant", "user", "assistant"]
    assert messages[1]["content"] is first.content
    results = messages[2]["content"]
    assert [(r["type"], r["tool_use_id"], r["is_error"]) for r in results] == [
        ("tool_result", "a", False),
        ("tool_result", "b", True),
    ]
    assert len(llm.conversations[1]) == 3


def test_a_cut_off_reply_runs_nothing():
    calls = []
    tools = {"t": Tool("t", "", Number, lambda a: calls.append(a) or {})}
    messages = ask()
    with pytest.raises(AgentStopped, match="max_tokens"):
        run_agent("s", messages, tools, ScriptedLLM(turn("max_tokens", use("t", n=1))))
    assert calls == [] and len(messages) == 1


def test_the_loop_gives_up_after_max_turns():
    llm = ScriptedLLM(*[turn("tool_use", use("half", n=2)) for _ in range(5)])
    with pytest.raises(AgentStopped, match="max_turns"):
        run_agent("s", ask(), TOOLS, llm, max_turns=3)
    assert len(llm.conversations) == 3


def test_is_done_saves_the_last_call():
    llm = ScriptedLLM(turn("tool_use", use("half", n=2)))
    messages = ask()
    assert run_agent("s", messages, TOOLS, llm, is_done=lambda: True) == ""
    assert messages[-1]["role"] == "user"


# ---- looking up reviews

FOUND = [review("r7", product="g1", rating=4.0, text="x" * 999), review("r8", product="g1", text="fun alone")]


def make_task(budget=2, found=FOUND, asked=None):
    def search(question, product_id):
        if asked is not None:
            asked.append((question, product_id))
        return found

    return ReorderTask({"P1": "g1", "P2": "g2"}, search, budget)


def test_look_up_returns_reviews_and_remembers_them():
    asked = []
    task = make_task(asked=asked)
    result = task.look_up(LookUpArgs(label="P1", question="alone?"))
    assert asked == [("alone?", "g1")]
    assert result["lookups_left"] == task.budget == 1
    assert result["reviews"][1] == {"review_id": "r8", "stars": 5, "text": "fun alone"}
    assert len(result["reviews"][0]["text"]) == MAX_QUOTE_CHARS
    assert set(task.seen) == {"r7", "r8"}


def test_look_up_limits():
    task = make_task(budget=1, found=[])
    with pytest.raises(ToolError, match="unknown label: P9"):
        task.look_up(LookUpArgs(label="P9", question="?"))
    assert task.budget == 1
    task.look_up(LookUpArgs(label="P1", question="?"))
    assert task.budget == 0
    with pytest.raises(ToolError, match="no lookups left"):
        task.look_up(LookUpArgs(label="P9", question="?"))


# ---- reordering 3

IDS = ["g1", "g2", "g3", "g4"]


def finish(*labels, reasons=()):
    rows = [{"label": a, "reason": b, "review_id": c} for a, b, c in reasons]
    return turn("tool_use", use("finish", order=list(labels), reasons=rows))


def look(label="P1"):
    return turn("tool_use", use("look_up_reviews", label=label, question="?"))


def order(llm, tastes=None, **options):
    return order_with_agent(tastes or profile("co-op"), IDS, CATALOG, llm, lambda q, i: FOUND, **options)


def test_the_agent_looks_up_then_decides():
    reasons = [("P1", "read", "r8"), ("P2", "wrong product", "r8"), ("P3", "never read", "r99"), ("P4", "own", None)]
    llm = ScriptedLLM(look(), finish("P2", "P1", "P4", "P3", reasons=[*reasons, ("P9", "x", None)]))
    ordering = order(llm)
    assert ordering.product_ids == ("g2", "g1", "g4", "g3")
    assert ordering.reasons == {
        "g1": Reason("read", "r8"),
        "g2": Reason("wrong product"),
        "g3": Reason("never read"),
        "g4": Reason("own"),
    }
    assert (ordering.method, ordering.fallback) == ("agent", None)
    assert "at most 5 lookups" in llm.systems[0]
    assert llm.conversations[0][0]["content"].startswith("<tastes>")


def test_the_agent_uses_shown_ids_but_repairs_with_the_ranking():
    llm = ScriptedLLM(finish("P1", "P3"))
    assert order(llm, shown_ids=IDS[::-1]).product_ids == ("g4", "g2", "g1", "g3")


def test_too_few_labels_go_back_to_the_agent():
    llm = ScriptedLLM(finish("P2"), finish("P2", "P1", "P3", "P4"))
    assert order(llm).product_ids[0] == "g2"
    assert llm.conversations[1][-1]["content"][0]["is_error"]


@pytest.mark.parametrize(
    "steps, reason",
    [
        ([LLMError("x")], "LLMError"),
        ([turn("refusal")], "refusal"),
        ([turn("end_turn", say("P1 is best"))], "not_finished"),
        ([look() for _ in range(9)], "max_turns"),
    ],
)
def test_every_failure_gives_the_ranking_order(steps, reason):
    ordering = order(ScriptedLLM(*steps), shown_ids=IDS[::-1])
    assert (ordering.product_ids, ordering.fallback, ordering.method) == (tuple(IDS), reason, "agent")


def test_the_number_of_turns_depends_on_the_budget():
    llm = ScriptedLLM(*[look() for _ in range(9)])
    assert order(llm, budget=1).fallback == "max_turns"
    assert len(llm.conversations) == 4


@pytest.mark.parametrize("tastes, reason", [(profile("a", status="failed"), "failed"), (profile(), "no_tastes")])
def test_without_tastes_the_agent_does_not_start(tastes, reason):
    assert order(ScriptedLLM(), tastes).fallback == reason
