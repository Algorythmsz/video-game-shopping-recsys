"""Summarise customers as tastes (exercises 7-3 and 7-4).

    python scripts/ai_tastes.py --users 20            # a small start on the validation users
    python scripts/ai_tastes.py --users 20 --show     # print tastes with their quotes, to check them by eye
    python scripts/ai_tastes.py --period test --users 300

Only users who can show a difference in week 7 are summarised (pick_users, exercise 7-4).
"""

from ai_common import choose_users, files_of, get_llm, parser

from gamerec import paths


def main():
    p = parser(__doc__)
    p.add_argument("--users", type=int, default=20)
    p.add_argument("--fake", action="store_true", help="no key and no cost")
    p.add_argument("--model")
    p.add_argument("--show", action="store_true")
    args = p.parse_args()
    files = files_of(args)
    from gamerec.ai.formats import load_products, load_reviews, load_tastes
    from gamerec.ai.llm import PRICES
    from gamerec.ai.taste import build_profiles, cost_report

    cases, _, users, _ = choose_users(files, args.users)
    catalog, store = load_products(paths.PRODUCTS), load_reviews(paths.REVIEWS, user_ids=users)
    if args.show:
        tastes = load_tastes(files.tastes)
        for user_id in (u for u in users if u in tastes):
            print(f"\n{user_id} ({tastes[user_id].status})")
            for taste in tastes[user_id].tastes:
                review = store.by_id[taste.review_id]
                print(f'  {taste.polarity}: {taste.text}\n    [{review.rating:.0f} stars] "{taste.quote}"')
        return
    llm = get_llm(args.fake, args.model)
    ends = {user_id: cases[user_id].history_end_ms for user_id in users}
    runs = build_profiles(ends, store, catalog, llm, files.tastes)
    count = {s: sum(r.status == s for r in runs) for s in ("ok", "too_few_reviews", "failed")}
    print(f"{count}, {sum(r.n_rejected for r in runs)} tastes rejected -> {files.tastes}")
    for name, value in cost_report(runs, PRICES.get(llm.model, (0, 0)), 100_000).items():
        print(f"{name:14} {value:.4f}")


if __name__ == "__main__":
    main()
