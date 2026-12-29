"""Compares two saved candidate lists on the same users. (given)

Run: python scripts/compare_candidates.py als two_tower_text
     python scripts/compare_candidates.py als two_tower_text --period test    # once, at the end
The names are files in artifacts/candidates/<period>/. Only "popular" doesn't need one.
"""

import argparse

import _setup  # noqa: F401
import numpy as np

from gamerec.metrics import paired_bootstrap, recall_at_k
from gamerec.periods import GROUPS, TOP_N, as_lists, load_lists, load_period


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("baseline")
    parser.add_argument("challenger")
    parser.add_argument("--period", choices=["valid", "test"], default="valid")
    parser.add_argument("--k", type=int, default=TOP_N)
    args = parser.parse_args()
    period = load_period(args.period)
    a, b = (period.complete({} if n == "popular" else as_lists(load_lists(n, args.period))) for n in (args.baseline, args.challenger))

    def line(label: str, answers: dict[str, set[str]]) -> None:
        if len(answers) < 2:
            print(f"{label:<34}{len(answers):>8}   too few users")
            return
        first, second = (np.array([recall_at_k(r[u], answers[u], args.k) for u in answers]) for r in (a, b))
        mean, low, high = paired_bootstrap(first, second)
        print(f"{label:<34}{len(answers):>8,}{first.mean():>10.4f}{second.mean():>10.4f}   {mean:+.4f} [{low:+.4f}, {high:+.4f}]")

    print(f"{args.period} period, Recall@{args.k}. A = {args.baseline}, B = {args.challenger}")
    print(f"{'':<34}{'users':>8}{'A':>10}{'B':>10}   B - A with 95% interval")
    line("everybody", period.answers)
    group_of = period.groups()
    for group in GROUPS:
        line(f"users with {group} earlier ratings", {u: x for u, x in period.answers.items() if group_of[u] == group})
    rated = set(period.history["product_id"])
    new = {u: x - rated for u, x in period.answers.items()}
    line("only products never rated before", {u: x for u, x in new.items() if x})


if __name__ == "__main__":
    main()
