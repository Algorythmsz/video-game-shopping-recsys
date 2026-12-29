"""Trains ALS, compares it with popular products and saves its candidates. (given)

Run: python scripts/train_als.py --reg 10 --alpha 10                  # validation, three settings at most
     python scripts/train_als.py --reg 10 --alpha 10 --period test    # once, with the settings you chose
"""

import argparse
import time

import _setup  # noqa: F401
import pandas as pd

from gamerec.als import build_interactions, fit_als, recommendation_table
from gamerec.metrics import evaluate
from gamerec.periods import TOP_N, as_lists, load_period, save_lists


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--period", choices=["valid", "test"], default="valid")
    parser.add_argument("--factors", type=int, default=64)
    parser.add_argument("--iters", type=int, default=10)
    parser.add_argument("--reg", type=float, default=10.0)
    parser.add_argument("--alpha", type=float, default=10.0)
    parser.add_argument("--like", metavar="PRODUCT_ID", help="also print the 10 products closest to this one")
    args = parser.parse_args()

    period = load_period(args.period)
    data = build_interactions(period.history)
    print(f"{len(data.user_ids):,} users, {len(data.product_ids):,} products, {data.likes.nnz:,} likes", flush=True)
    started = time.perf_counter()
    model = fit_als(data.likes, args.factors, args.iters, args.reg, args.alpha)
    table = recommendation_table(model, data, k=TOP_N)
    print(f"Training and recommending {time.perf_counter() - started:.0f} s, loss {[round(x) for x in model.losses]}")

    if args.like:
        column = data.product_ids.tolist().index(args.like)
        vectors = model.item_factors
        lengths = (vectors**2).sum(1) ** 0.5
        close = pd.Series(vectors @ vectors[column] / (lengths * lengths[column] + 1e-9), data.product_ids)
        print(close.drop(args.like).nlargest(10).round(3).to_string())

    # Same users for both. If ALS has nothing for a user they get popular products, like in the service.
    lists = as_lists(table)
    print(f"{args.period} period, users answered by ALS: {sum(u in lists for u in period.answers):,} of {len(period.answers):,}")
    for name, recs in [("popularity", period.complete({})), ("ALS", period.complete(lists))]:
        scores = {**evaluate(recs, period.answers, 10), **evaluate(recs, period.answers, TOP_N)}
        print(f"  {name:<11}", {key: round(value, 4) for key, value in scores.items()})
    save_lists("als", args.period, table)


if __name__ == "__main__":
    main()
