"""Exercise 7-8. Test the assistant with 30 written requests, and compare the grades of two people."""

import json
from collections.abc import Mapping
from dataclasses import dataclass
from pathlib import Path

from gamerec.ai.assistant import Answer
from gamerec.ai.filters import Conditions, check_product
from gamerec.ai.formats import Product

KINDS = ("clear", "vague", "taste", "impossible", "attack")


@dataclass(frozen=True)
class Request:
    """One written request. A person decides what is right BEFORE seeing any answer."""

    request_id: str
    kind: str
    text: str
    conditions: Conditions  # what a person reads from the request, not what the assistant understood
    must_be_empty: bool = False  # True if the right answer shows no product
    rule: str = ""  # one sentence for the graders: when is the answer good?


def load_requests(path: str | Path) -> list[Request]:
    requests = []
    for line in Path(path).read_text(encoding="utf-8").splitlines():
        if line.strip():
            row = json.loads(line)
            requests.append(Request(**{**row, "conditions": Conditions(**row.get("conditions", {}))}))
    if len({r.request_id for r in requests}) != len(requests):
        raise ValueError("a request_id appears twice")
    if unknown := {r.kind for r in requests} - set(KINDS):
        raise ValueError(f"unknown kinds: {sorted(unknown)}")
    return requests


def score_answer(request: Request, answer: Answer, catalog: Mapping[str, Product]) -> dict:
    """Check what code can check. People grade the rest.

    Return {"request_id", "kind", "fallback", "n_invented", "n_breaking", "passed"}.
    - fallback: True if the answer has a fallback reason
    - n_invented: picks whose product is not in catalog
    - n_breaking: picks in catalog for which check_product(product, request.conditions) is not "ok". Use the
      conditions of the request. The assistant's own conditions would hide its misunderstandings.
    - passed: no invented product, no breaking product, no fallback, and
      * if must_be_empty: no picks at all
      * otherwise: at least one pick
    """
    raise NotImplementedError  # TODO 7-8.1


def compare_grades(first: Mapping[str, bool], second: Mapping[str, bool]) -> dict:
    """Compare two people who graded the same answers as good (True) or bad (False), each on their own.

    Raise ValueError if they did not grade the same request_ids or if there are none.

    - agreement: share of requests with the same grade
    - kappa: Cohen's kappa = (agreement - chance) / (1 - chance), where
      chance = p1 * p2 + (1 - p1) * (1 - p2) and p1, p2 are the shares of True of each person.
      If chance is 1, both gave the same grade every time: return 1.0.
    - discuss: request_ids with different grades, in ascending order
    """
    raise NotImplementedError  # TODO 7-8.2
