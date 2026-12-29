"""Compare keyword, vector and combined review search on our own questions (7-2).

    python scripts/ai_search_reviews.py --show          # prints results, note the ids of the good reviews
    python scripts/ai_search_reviews.py                 # share of questions with a good review in the top 5

Questions: evals/ai/review_questions.jsonl, one per line:
    {"question": "fun to play alone?", "product_ids": ["..."], "relevant": ["review id", "..."]}
Look at the results of all three modes before you decide which reviews are relevant, otherwise it isn't fair.
"""

import json
from pathlib import Path

from ai_common import files_of, get_embed, need, parser

from gamerec import paths

MODES = ("keyword", "vector", "both")


def main():
    p = parser(__doc__)
    p.add_argument("--questions", type=Path, default=paths.REPO / "evals/ai/review_questions.jsonl")
    p.add_argument("--show", action="store_true")
    args = p.parse_args()
    files = files_of(args)
    from gamerec.ai.formats import load_reviews, load_vectors
    from gamerec.ai.review_search import ReviewSearch, hit_rate

    rows = [json.loads(line) for line in args.questions.read_text(encoding="utf-8").splitlines() if line.strip()]
    vectors, model = load_vectors(need(files.review_vectors, "Run scripts/ai_embed.py reviews --questions with the same file first."), "review_ids")
    store = load_reviews(paths.REVIEWS, product_ids={i for row in rows for i in row["product_ids"]})
    # all modes should search the same reviews, so leave out those without a vector
    store = type(store)(r for r in store.by_id.values() if r.review_id in vectors)
    search = ReviewSearch(store, vectors, get_embed("query", model))
    found = {
        mode: {
            str(n): [r.review_id for r in search.search(row["question"], row["product_ids"], 5, mode)]
            for n, row in enumerate(rows)
        }
        for mode in MODES
    }
    if args.show:
        for n, row in enumerate(rows):
            print(f"\n{row['question']}")
            for review_id in dict.fromkeys(i for mode in MODES for i in found[mode][str(n)]):
                review = store.by_id[review_id]
                print(f"  {review_id}  {review.rating:.0f} stars  {review.title}. {review.text[:150]}")
        return
    relevant = {str(n): set(row["relevant"]) for n, row in enumerate(rows)}
    for mode in MODES:
        print(f"{mode:8} hit rate in top 5: {hit_rate(found[mode], relevant):.2f}  ({len(rows)} questions)")


if __name__ == "__main__":
    main()
