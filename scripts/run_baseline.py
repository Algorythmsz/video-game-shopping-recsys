"""Choose the best popularity list on the validation period and score it once on the test period. (Provided)

Run: python scripts/run_baseline.py        # needs exercises 0-1 to 0-4
Writes results/baseline.json. Running it twice must give the same file.
"""

import json

import _setup  # noqa: F401

from gamerec import paths
from gamerec.metrics import evaluate
from gamerec.periods import GROUPS, Period, load_period
from gamerec.popularity import popular_products, recommend_popular, well_rated_products

KS = [10, 100]


def rankings(period: Period) -> dict[str, list[str]]:
    ratings = period.history
    return {
        "likes_all": popular_products(ratings),
        "likes_last_365d": popular_products(ratings, last_days=365),
        "likes_last_90d": popular_products(ratings, last_days=90),
        "likes_last_30d": popular_products(ratings, last_days=30),
        "best_rated": well_rated_products(ratings),
    }


def score(period: Period, ranked: list[str]) -> dict:
    lists = {user: recommend_popular(ranked, period.seen.get(user, set()), max(KS)) for user in period.answers}
    result = {key: value for k in KS for key, value in evaluate(lists, period.answers, k).items()}
    group_of = period.groups()
    result["by_history"] = {}
    for group in GROUPS:
        answers = {user: answer for user, answer in period.answers.items() if group_of[user] == group}
        if answers:
            result["by_history"][group] = evaluate(lists, answers, 10)
    return result


def main():
    valid = load_period("valid")
    valid_scores = {name: score(valid, ranked) for name, ranked in rankings(valid).items()}
    best = max(valid_scores, key=lambda name: valid_scores[name]["ndcg@10"])
    test = load_period("test")
    result = {"valid": valid_scores, "chosen": best, "test": score(test, rankings(test)[best])}
    paths.RESULTS.mkdir(parents=True, exist_ok=True)
    out = paths.RESULTS / "baseline.json"
    out.write_text(json.dumps(result, indent=2) + "\n")
    print(out.read_text())


if __name__ == "__main__":
    main()
