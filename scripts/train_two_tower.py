"""Train the Two-Tower model and save its candidates. (Provided)

Run: python scripts/train_two_tower.py --content none                 # knows products only by their ID
     python scripts/train_two_tower.py --content text                 # needs exercise 7-1
     python scripts/train_two_tower.py --content text+image           # needs exercises 7-1 and 2-9
Add --period test once at the end, with the settings you chose. Names: two_tower_none, two_tower_text, two_tower_text+image
"""

import argparse

import _setup  # noqa: F401
import numpy as np
import pandas as pd
import torch

from gamerec import paths
from gamerec.images import join_content, load_vectors
from gamerec.metrics import evaluate
from gamerec.periods import TOP_N, as_lists, load_period, save_lists
from gamerec.ratings import LIKED
from gamerec.two_tower import TwoTower, in_batch_softmax_loss, recent_history, recommend_unseen, to_frame


def load_content(kind: str) -> dict[str, np.ndarray]:
    needed = [paths.TEXT_VECTORS] + ([paths.IMAGE_VECTORS] if kind == "text+image" else [])
    for path in needed:
        if not path.exists():
            raise SystemExit(f"{path} is missing. See exercise {'7-1' if path == paths.TEXT_VECTORS else '2-9'}.")
    text = load_vectors(paths.TEXT_VECTORS)
    if kind == "text":
        return text
    image = load_vectors(paths.IMAGE_VECTORS)
    ids = list(text)
    return dict(zip(ids, join_content(ids, text, image, len(next(iter(image.values()))))))


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--content", choices=["none", "text", "text+image"], required=True)
    parser.add_argument("--period", choices=["valid", "test"], default="valid")
    parser.add_argument("--epochs", type=int, default=5)
    parser.add_argument("--batch-size", type=int, default=1024)
    parser.add_argument("--dim", type=int, default=64)
    parser.add_argument("--history", type=int, default=20)
    parser.add_argument("--temperature", type=float, default=0.1)
    parser.add_argument("--lr", type=float, default=1e-3)
    parser.add_argument("--hide-id", type=float, default=0.3, help="share of training rows in which the ID is hidden, so the model also learns from content alone")
    parser.add_argument("--seed", type=int, default=0)
    args = parser.parse_args()
    torch.manual_seed(args.seed)

    period = load_period(args.period)
    likes = period.history[period.history["rating"] >= LIKED].sort_values("timestamp_ms", kind="stable")
    content = load_content(args.content) if args.content != "none" else {}
    if content:
        likes = likes[likes["product_id"].isin(content.keys())]
    user_ids, user_idx = np.unique(likes["user_id"].to_numpy(dtype=str), return_inverse=True)
    trained_ids, item_idx = np.unique(likes["product_id"].to_numpy(dtype=str), return_inverse=True)
    user_idx, item_idx = user_idx + 1, item_idx + 1

    # Products without a like in training have no ID vector. With content they can still be recommended, with index 0.
    product_ids = np.array([*trained_ids, *sorted(set(content) - set(trained_ids))])
    product_idx = torch.tensor([*range(1, len(trained_ids) + 1), *[0] * (len(product_ids) - len(trained_ids))])
    matrix = torch.from_numpy(np.stack([content[p] for p in product_ids])) if content else None
    print(f"{len(likes):,} likes, {len(user_ids):,} users, {len(trained_ids):,} products with likes, {len(product_ids) - len(trained_ids):,} without", flush=True)

    users, items = torch.from_numpy(user_idx), torch.from_numpy(item_idx)
    history = torch.from_numpy(recent_history(user_idx, item_idx, likes["timestamp_ms"].to_numpy(), args.history))
    model = TwoTower(len(user_ids), len(trained_ids), dim=args.dim, content_dim=0 if matrix is None else matrix.shape[1])
    optimizer = torch.optim.Adam(model.parameters(), lr=args.lr)
    for epoch in range(1, args.epochs + 1):
        total, batches = 0.0, torch.randperm(len(users)).split(args.batch_size)
        for rows in batches:
            ids = items[rows]
            if matrix is None:
                item_vecs = model.item_vectors(ids)
            else:
                hidden = torch.rand(len(ids)) < args.hide_id
                item_vecs = model.item_vectors(ids.masked_fill(hidden, 0), matrix[ids - 1])
            loss = in_batch_softmax_loss(model.user_vectors(users[rows], history[rows]), item_vecs, args.temperature)
            optimizer.zero_grad()
            loss.backward()
            optimizer.step()
            total += loss.item()
        print(f"epoch {epoch} loss {total / len(batches):.4f}", flush=True)

    latest = np.zeros((len(user_ids), args.history), dtype=np.int64)
    for row, liked in pd.Series(item_idx).groupby(user_idx - 1):
        recent = liked.to_numpy()[-args.history :]
        latest[row, -len(recent) :] = recent
    with torch.no_grad():
        user_vecs = model.user_vectors(torch.arange(1, len(user_ids) + 1), torch.from_numpy(latest)).numpy()
        item_vecs = model.item_vectors(product_idx, matrix).numpy()

    # The validation run needs lists only for the judged users. The test run writes them for everybody, for the service.
    wanted = np.arange(len(user_ids)) if args.period == "test" else np.flatnonzero(np.isin(user_ids, list(period.answers)))
    parts = []
    for start in range(0, len(wanted), 1000):  # in pieces, to save memory
        rows = wanted[start : start + 1000]
        parts.append(to_frame(recommend_unseen(user_vecs[rows], item_vecs, user_ids[rows], product_ids, period.seen, TOP_N)))
    table = pd.concat(parts, ignore_index=True)
    scores = {k: v for n in (10, TOP_N) for k, v in evaluate(period.complete(as_lists(table)), period.answers, n).items()}
    print(f"{args.period} period", {key: round(value, 4) for key, value in scores.items()})
    save_lists(f"two_tower_{args.content}", args.period, table)


if __name__ == "__main__":
    main()
