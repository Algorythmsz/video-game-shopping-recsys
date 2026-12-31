"""1-4: check right after deploying that the URL answers properly.

python src/gamerec/smoke.py http://127.0.0.1:8080 artifacts/recommendations.jsonl
"""

import json
import sys
import urllib.error
import urllib.request
from collections.abc import Callable

Fetch = Callable[[str], tuple[int, dict]]  # path -> (HTTP status code, JSON body)


def check_service(fetch: Fetch, known_user: str, unknown_user: str, k: int = 10) -> list[str]:
    """Call /recommendations/{user_id}?k={k} for both users and return a list of sentences, one per problem.

    For each user, check that:
    - The status code is 200. If not, skip the other checks for that user.
    - items has k entries, and no product_id appears twice.
    - source is "personal" for known_user and "popular" for unknown_user.

    Don't stop at the first problem, collect them all. If there are none, return an empty list.
    Put the user_id in every sentence, so we know which request it was.
    """
    raise NotImplementedError  # TODO 1-4.1


def http_fetch(base_url: str) -> Fetch:
    """A fetch over real HTTP. (given) The first request is a cold start, so give it time."""

    def fetch(path: str) -> tuple[int, dict]:
        try:
            with urllib.request.urlopen(base_url.rstrip("/") + path, timeout=60) as response:
                return response.status, json.load(response)
        except urllib.error.HTTPError as error:
            return error.code, {}

    return fetch


def main(base_url: str, recommendations: str) -> int:
    with open(recommendations, encoding="utf-8") as lines:
        next(lines)  # the first line describes the file
        known_user = json.loads(next(lines))[0]
    problems = check_service(http_fetch(base_url), known_user, unknown_user="UNKNOWNUSER0000")
    for problem in problems:
        print("Failed:", problem, file=sys.stderr)
    print("Check finished:", "no problems" if not problems else f"{len(problems)} problem(s)")
    return int(bool(problems))


if __name__ == "__main__":
    sys.exit(main(sys.argv[1], sys.argv[2]))
