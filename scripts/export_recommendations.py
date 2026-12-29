"""Publish a saved list: write it in the file format the API reads. (Provided)

Run: python scripts/export_recommendations.py als
     python scripts/export_recommendations.py ranker
The name is a file in artifacts/candidates/test/. Output: artifacts/recommendations.jsonl. The API needs no change.
"""

import argparse
import json
from pathlib import Path

import _setup  # noqa: F401
import pandas as pd

from gamerec import paths
from gamerec.api import MAX_K
from gamerec.periods import load_lists, load_period


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("name")
    parser.add_argument("--out", type=Path, default=paths.RECOMMENDATIONS)
    args = parser.parse_args()
    period = load_period("test")
    lists = load_lists(args.name, "test")
    lists = lists[lists["rank"] <= MAX_K].sort_values(["user_id", "rank"])
    popular = period.popular[: 4 * MAX_K]
    shown = set(lists["product_id"]) | set(popular)
    names = pd.read_parquet(paths.PRODUCTS, columns=["product_id", "title"]) if paths.PRODUCTS.exists() else pd.DataFrame({"product_id": [], "title": []})
    titles = {product: title for product, title in zip(names["product_id"], names["title"]) if product in shown}
    if missing := len(shown - set(titles)):
        print(f"{missing:,} of {len(shown):,} products have no name. Run scripts/prepare_data.py to get the names.")
    args.out.parent.mkdir(parents=True, exist_ok=True)
    with open(args.out, "w", encoding="utf-8") as file:
        file.write(json.dumps({"model": args.name, "popular": popular, "titles": {p: titles.get(p, "") for p in sorted(shown)}}) + "\n")
        for user, rows in lists.groupby("user_id", sort=False):
            items = [[product, round(score, 4)] for product, score in zip(rows["product_id"], rows["score"].tolist())]
            file.write(json.dumps([user, items], separators=(",", ":")) + "\n")
    print(f"Saved {args.out}: {lists['user_id'].nunique():,} users, {args.out.stat().st_size / 1e6:.1f} MB")


if __name__ == "__main__":
    main()
