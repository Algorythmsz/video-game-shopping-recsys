"""Run the orderings and compare them (exercises 7-5, 7-7, 7-10 and 7-11).

    python scripts/ai_compare.py run --method embedding --users 50
    python scripts/ai_compare.py run --method one_call --users 50 --shuffle 1    # for the bias check
    python scripts/ai_compare.py table
    python scripts/ai_compare.py sheet --users 20       # orders with reasons, without the method names

Choose prompts and settings with the default --period valid. Run --period test once, at the end.
Finished users are saved and skipped, so a run that stops can be started again.
"""

import json
import random

from ai_common import choose_users, files_of, get_embed, get_llm, parser

from gamerec import paths


def main():
    p = parser(__doc__)
    p.add_argument("action", choices=["run", "table", "sheet"])
    p.add_argument("--method", choices=["ranking", "embedding", "one_call", "agent"])
    p.add_argument("--users", type=int, default=50)
    p.add_argument("--shuffle", type=int, help="list the candidates in a random order, with this seed")
    p.add_argument("--fake", action="store_true")
    p.add_argument("--allow-missing", action="store_true", help="count users whose taste call failed as fallbacks")
    p.add_argument("--model")
    args = p.parse_args()
    files = files_of(args)
    from gamerec.ai import compare
    from gamerec.ai.agent import order_with_agent
    from gamerec.ai.formats import (
        Ordering,
        TasteProfile,
        append_json,
        load_orderings,
        load_popularity,
        load_products,
        load_reviews,
        load_tastes,
        load_vectors,
    )
    from gamerec.ai.reorder_embedding import order_with_embeddings
    from gamerec.ai.reorder_llm import order_with_one_call

    cases, candidates, users, share_reached = choose_users(files, args.users)
    catalog = load_products(paths.PRODUCTS)

    def file_of(method, seed):
        return files.results / f"{method}{'' if seed is None else f'_shuffle{seed}'}.jsonl"

    if args.action == "run":
        if args.method is None:
            p.error("run needs --method")
        out, llm = file_of(args.method, args.shuffle), None
        done = {row.user_id for row in load_orderings(out)}
        todo = [u for u in users if u not in done]
        tastes = {} if args.method == "ranking" else load_tastes(files.tastes)
        if missing := [u for u in todo if args.method != "ranking" and u not in tastes]:
            if not args.allow_missing:
                p.exit(1, f"{len(missing)} users have no taste profile. Run ai_tastes.py with --users {args.users}.\n")
            tastes |= {u: TasteProfile(u, cases[u].history_end_ms, "failed") for u in missing}

        def shown(user_id):
            return compare.shuffled(candidates[user_id], user_id, args.shuffle)

        if args.method == "ranking":

            def order_one(user_id, meter):
                return Ordering(user_id, "ranking", tuple(candidates[user_id]))

        elif args.method == "embedding":
            vectors, model = load_vectors(paths.TEXT_VECTORS)
            embed = get_embed("query", model)
            embed(["warm up"])  # loading the model must not count as the time of the first user

            def order_one(user_id, meter):
                return order_with_embeddings(tastes[user_id], candidates[user_id], vectors, embed)

        elif args.method == "one_call":
            llm = get_llm(args.fake, args.model)

            def order_one(user_id, meter):
                return order_with_one_call(tastes[user_id], candidates[user_id], catalog, meter, shown(user_id))

        else:
            llm = get_llm(args.fake, args.model)
            store = load_reviews(paths.REVIEWS, product_ids={i for u in todo for i in candidates[u]})
            options = {}
            if files.review_vectors.exists():
                vectors, model = load_vectors(files.review_vectors, "review_ids")
                options = {"vectors": vectors, "embed_query": get_embed("query", model)}
                options["embed_query"](["warm up"])

            def order_one(user_id, meter):
                search = compare.search_for_case(store, cases[user_id], **options)
                return order_with_agent(tastes[user_id], candidates[user_id], catalog, meter, search, shown(user_id))

        usd, fallbacks = 0.0, 0
        for ordering in compare.order_everyone(todo, order_one, llm, args.shuffle):
            append_json(out, ordering)
            usd, fallbacks = usd + ordering.usd, fallbacks + (ordering.fallback is not None)
        print(f"{len(todo)} users, {fallbacks} fallbacks, ${usd:.3f} -> {out}")
        return

    everyone = {m: load_orderings(file_of(m, None)) for m in compare.METHODS}
    everyone = {m: rows for m, rows in everyone.items() if rows}
    if not everyone:
        p.exit(1, "nothing to compare yet. Use run first.\n")
    users = sorted(set.intersection(*({r.user_id for r in rows} for rows in everyone.values())))
    runs = {m: [r for r in rows if r.user_id in set(users)] for m, rows in everyone.items()}
    print(f"{len(users)} users have a result from every method that was run: {', '.join(runs)}")
    if args.action == "table":
        table = compare.comparison_table(runs, cases, share_reached)
        print(f"Reordering can reach {share_reached:.1%} of the {args.period} users (see pick_users).\n")
        print(table.round(4).T.to_string(header=False))
        shuffled = {m: load_orderings(file_of(m, 1)) for m in runs}
        popularity = load_popularity(files.candidates)
        print("\n" + compare.bias_table(runs, shuffled, candidates, popularity, cases).round(3).to_string(index=False))
        table.to_csv(files.results / "table.csv", index=False)
        return
    from gamerec.ai.report import blind_sheet

    tastes = load_tastes(files.tastes)
    some = sorted(random.Random(0).sample(users, min(20, len(users))))

    def text(row):
        lines = [
            catalog[i].title + (f" ({row.reasons[i].text})" if i in row.reasons else "") for i in row.product_ids[:5]
        ]
        return "\n".join(lines)

    sheet, key = blind_sheet({m: {r.user_id: text(r) for r in rows if r.user_id in some} for m, rows in runs.items()})
    for row in sheet:
        profile = tastes.get(row["user_id"])
        row["tastes"] = [f"{t.polarity}: {t.text}" for t in profile.tastes] if profile else []
    (files.results / "sheet.json").write_text(json.dumps(sheet, indent=1, ensure_ascii=False), encoding="utf-8")
    (files.results / "sheet_key.json").write_text(json.dumps(key, indent=1), encoding="utf-8")
    print(f"Grade {files.results / 'sheet.json'} first. Open sheet_key.json only afterwards.")


if __name__ == "__main__":
    main()
