"""Turn products or reviews into vectors (exercise 7-1, used again in 7-2 and 7-10).

    python scripts/ai_embed.py products
    python scripts/ai_embed.py reviews --questions evals/ai/review_questions.jsonl   # week 5, only these products
    python scripts/ai_embed.py reviews --per-product 20                              # week 7, all candidates

Without --questions, reviews are embedded only for products that are a candidate for someone, and only the newest
ones from before the period starts. All 4.6 million would take days on a laptop.
"""

import json
import time
from pathlib import Path

from ai_common import files_of, get_embed, need_handover, parser

from gamerec import paths


def main():
    p = parser(__doc__)
    p.add_argument("what", choices=["products", "reviews"])
    p.add_argument("--questions", type=Path)
    p.add_argument("--per-product", type=int, default=20)
    p.add_argument("--hash", action="store_true", help="count words instead of using the real model")
    args = p.parse_args()
    files = files_of(args)
    from gamerec.ai.embedding import E5_MODEL, product_text
    from gamerec.ai.formats import (
        load_candidates,
        load_cases,
        load_products,
        load_reviews,
        save_vectors,
    )
    from gamerec.ai.lookup import visible_reviews
    from gamerec.split import TEST_START, VALID_START

    if args.what == "products":
        texts = {i: product_text(product) for i, product in load_products(paths.PRODUCTS).items()}
        out = paths.TEXT_VECTORS
    else:
        if args.questions:
            lines = args.questions.read_text(encoding="utf-8").splitlines()
            ids = {i for line in lines if line.strip() for i in json.loads(line)["product_ids"]}
            cutoff = VALID_START if args.period == "valid" else TEST_START
        else:
            need_handover(files)
            ids = {i for ranked in load_candidates(files.candidates).values() for i in ranked}
            cutoff = min(case.history_end_ms for case in load_cases(files.cases).values())
        store, texts, out = load_reviews(paths.REVIEWS, product_ids=ids), {}, files.review_vectors
        for product_id in ids:
            old = visible_reviews(store.of_products([product_id]), before_ms=cutoff)
            for r in sorted(old, key=lambda r: -r.timestamp_ms)[: args.per_product]:
                texts[r.review_id] = f"{r.title}. {r.text}"
    start = time.perf_counter()
    name = "hash" if args.hash else E5_MODEL
    vectors = get_embed("passage", name)(list(texts.values()))
    save_vectors(out, list(texts), vectors, name, f"{args.what[:-1]}_ids")
    print(f"{len(texts)} {args.what}, {vectors.shape[1]} numbers each, {time.perf_counter() - start:.0f} s -> {out}")


if __name__ == "__main__":
    main()
