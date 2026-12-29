import pytest

from gamerec.smoke import check_service

KNOWN, UNKNOWN = "AEKNOWN001", "AEUNKNOWN1"


def items(*products):
    return [{"product_id": product, "title": "", "score": None} for product in products]


def run(known=None, unknown=None, status=200):
    """Check a fake service whose normal responses are changed only in part."""
    bodies = {
        KNOWN: {"source": "personal", "items": items("B1", "B2", "B3"), **(known or {})},
        UNKNOWN: {"source": "popular", "items": items("B4", "B5", "B6"), **(unknown or {})},
    }

    def fetch(path):
        user_id = path.removeprefix("/recommendations/").removesuffix("?k=3")
        if user_id == KNOWN and status != 200:
            return status, {}
        return 200, bodies[user_id]

    return check_service(fetch, KNOWN, UNKNOWN, k=3)


def test_healthy_service_has_no_problems():
    assert run() == []


@pytest.mark.parametrize(
    "known",
    [{"source": "popular"}, {"items": items("B1", "B2")}, {"items": items("B1", "B1", "B2")}],
    ids=["wrong_source", "too_few", "duplicates"],
)
def test_reports_a_bad_answer_for_the_known_user(known):
    problems = run(known=known)
    assert len(problems) == 1
    assert KNOWN in problems[0]


def test_unknown_user_must_get_popular():
    problems = run(unknown={"source": "personal"})
    assert len(problems) == 1
    assert UNKNOWN in problems[0]


def test_server_error_is_reported_once():
    problems = run(status=500)
    assert len(problems) == 1
    assert "500" in problems[0]


def test_collects_every_problem():
    assert len(run(known={"source": "popular"}, unknown={"items": []})) == 2
