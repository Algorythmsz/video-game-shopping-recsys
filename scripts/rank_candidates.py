"""Trains the ranking model, cuts 100 candidates to 20, and writes the files the AI part starts from. (given)

Run: python scripts/rank_candidates.py --candidates two_tower_text                  # trains on validation users
     python scripts/rank_candidates.py --candidates two_tower_text --period test    # once: uses the trained model

Validation: writes artifacts/valid/, only for users the model wasn't trained on. That's where you tune prompts and settings.
Test: writes artifacts/eval_cases.parquet and artifacts/candidates_top20.parquet for every test user, and the list
"ranker" for the service. docs/data_formats.md explains the columns.
"""

import argparse

import _setup  # noqa: F401
import numpy as np
import pandas as pd

from gamerec import paths
from gamerec.metrics import ndcg_at_k, paired_bootstrap
from gamerec.periods import Period, as_lists, eval_cases, load_lists, load_period, popular_frame, save_lists
from gamerec.ranker import FEATURES, build_features, label_candidates, part_of_user, top_k_per_user, train_ranker

K = 20
MODEL = paths.ARTIFACTS / "ranker.txt"


def write_handover(period: Period, ranked: pd.DataFrame, users: set[str]) -> None:
    """eval_cases.parquet and candidates_top20.parquet for these users. Users without candidates get popular products."""
    cases = eval_cases(period)
    cases = cases[cases["user_id"].isin(users)].reset_index(drop=True)
    missing = sorted(set(cases["user_id"]) - set(ranked["user_id"]))
    top = pd.concat([ranked[ranked["user_id"].isin(set(cases["user_id"]))], popular_frame(period, missing, K)], ignore_index=True)
    top["popularity"] = top["product_id"].map(period.history["product_id"].value_counts()).fillna(0).astype("int64")
    folder = paths.period_dir(period.name)
    folder.mkdir(parents=True, exist_ok=True)
    cases.to_parquet(folder / "eval_cases.parquet", index=False)
    top.sort_values(["user_id", "rank"]).to_parquet(folder / "candidates_top20.parquet", index=False)
    pairs = set(zip(top["user_id"], top["product_id"]))
    found = np.mean([pair in pairs for pair in zip(cases["user_id"], cases["target_product_id"])]) if len(cases) else 0
    print(f"Wrote {len(cases):,} cases to {folder.relative_to(paths.HOME)}. The hidden product is among the {K} for {found:.1%} of them.")


def compare(period: Period, before: pd.DataFrame, after: pd.DataFrame, users: list[str]) -> None:
    lists = [period.complete(as_lists(frame), K) for frame in (before[before["rank"] <= K], after)]
    a, b = (np.array([ndcg_at_k(r[u], period.answers[u], 10) for u in users]) for r in lists)
    mean, low, high = paired_bootstrap(a, b)
    print(f"NDCG@10 on {len(users):,} users: candidate order {a.mean():.4f}, ranking model {b.mean():.4f}, "
          f"difference {mean:+.4f} [{low:+.4f}, {high:+.4f}]")


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--candidates", required=True, help="a saved list, such as als or two_tower_text")
    parser.add_argument("--period", choices=["valid", "test"], default="valid")
    parser.add_argument("--seed", type=int, default=0)
    args = parser.parse_args()
    period = load_period(args.period)
    products = pd.read_parquet(paths.PRODUCTS)
    candidates = load_lists(args.candidates, args.period)

    def features(rows: pd.DataFrame) -> pd.DataFrame:
        return build_features(rows, period.history, products, period.history_end_ms)

    if args.period == "valid":
        rows = label_candidates(candidates, period.answers)
        parts = rows["user_id"].map(part_of_user)
        fit, stop = (rows[parts == part].reset_index(drop=True) for part in ("fit", "stop"))
        if fit.empty or stop.empty:
            raise SystemExit("No liked product is among the candidates, so there is nothing to learn from.")
        print(f"Training on {fit['user_id'].nunique():,} users, stopping on {stop['user_id'].nunique():,}")
        model = train_ranker(features(fit), fit, features(stop), stop, args.seed)
        MODEL.parent.mkdir(parents=True, exist_ok=True)
        model.save_model(MODEL, num_iteration=model.best_iteration)
        gain = pd.Series(model.feature_importance("gain"), FEATURES).sort_values(ascending=False)
        print(f"{model.best_iteration} trees. Share of the gain per feature:\n{(gain / max(gain.sum(), 1)).round(3).to_string()}")
        judged = [user for user in period.answers if part_of_user(user) == "held_out"]
        chosen = candidates[candidates["user_id"].isin(judged)]
    else:
        import lightgbm as lgb

        if not MODEL.exists():
            raise SystemExit("Train the model first: the same command without --period test.")
        model, judged, chosen = lgb.Booster(model_file=MODEL), list(period.answers), candidates

    scored = []
    users = chosen["user_id"].unique()
    for start in range(0, len(users), 10_000):  # in pieces, to save memory
        rows = chosen[chosen["user_id"].isin(set(users[start : start + 10_000]))]
        scored.append(rows.assign(score=model.predict(features(rows))))
    ranked = top_k_per_user(pd.concat(scored, ignore_index=True), K)
    compare(period, candidates, ranked, judged)
    write_handover(period, ranked, set(judged))
    if args.period == "test":
        save_lists("ranker", "test", ranked)


if __name__ == "__main__":
    main()
