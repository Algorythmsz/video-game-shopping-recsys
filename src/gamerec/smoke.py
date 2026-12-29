"""Exercise 1-4. Check right after a deployment that the URL answers properly.

python src/gamerec/smoke.py https://... artifacts/recommendations.jsonl
"""

import json
import sys
import urllib.error
import urllib.request
from collections.abc import Callable

Fetch = Callable[[str], tuple[int, dict]]  # path -> (HTTP status code, JSON body)


def check_service(fetch: Fetch, known_user: str, unknown_user: str, k: int = 10) -> list[str]:
    """Call /recommendations/{user_id}?k={k} for both users and return the problems as a list of sentences.

    For each user, check that:
    - The status code is 200. If not, skip the other checks for that user.
    - items has k entries, and no product_id appears twice.
    - source is "personal" for known_user and "popular" for unknown_user.

    Do not stop at the first problem. Collect them all. With no problems, the list is empty.
    Put the user_id in every sentence, so you can tell which request has the problem.
    """
    raise NotImplementedError  # TODO 1-4.1


def http_fetch(base_url: str) -> Fetch:
    """A fetch that uses real HTTP. (Provided) The first request is a cold start, so wait generously."""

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
