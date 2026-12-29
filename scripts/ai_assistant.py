"""Talk to the assistant, test it with written requests, or serve the chat page (exercises 7-8 and 7-13).

    python scripts/ai_assistant.py chat --user USER_ID
    python scripts/ai_assistant.py chat --llm-down                # an outage drill, free
    python scripts/ai_assistant.py requests                       # evals/ai/requests_30.jsonl
    APP_USER=... APP_PASSWORD=... python scripts/ai_assistant.py serve

--reorder chooses which ordering of weeks 6 and 7 works inside. Use the one your comparison supports.
"""

import json
from pathlib import Path

from ai_common import files_of, get_embed, get_llm, need_handover, parser

from gamerec import paths


class BrokenLLM:
    model = "broken"

    def ask(self, *args):
        from gamerec.ai.llm import LLMError

        raise LLMError("drill")

    respond = ask


def main():
    p = parser(__doc__)
    p.add_argument("action", choices=["chat", "requests", "serve"])
    p.add_argument("--user", help="default: a customer without reviews")
    p.add_argument("--reorder", choices=["ranking", "embedding", "one_call"], default="ranking")
    p.add_argument("--api", help="address of the recommender API. Default: the saved candidates")
    p.add_argument("--requests", type=Path, default=paths.REPO / "evals/ai/requests_30.jsonl")
    p.add_argument("--fake", action="store_true")
    p.add_argument("--llm-down", action="store_true")
    p.add_argument("--model")
    p.add_argument("--port", type=int, default=8001)
    args = p.parse_args()
    files = files_of(args)
    need_handover(files)
    from gamerec.ai.assistant import Session, answer, resolve_pending
    from gamerec.ai.formats import (
        Ordering,
        TasteProfile,
        load_candidates,
        load_popularity,
        load_products,
        load_reviews,
        load_tastes,
        load_vectors,
    )
    from gamerec.ai.lookup import sample_reviews
    from gamerec.ai.reorder_embedding import order_with_embeddings
    from gamerec.ai.reorder_llm import order_with_one_call
    from gamerec.ai.requests30 import load_requests, score_answer
    from gamerec.ai.review_search import ReviewSearch

    catalog, candidates = load_products(paths.PRODUCTS), load_candidates(files.candidates)
    popularity = load_popularity(files.candidates)
    popular = sorted(popularity, key=popularity.get, reverse=True)
    store = load_reviews(paths.REVIEWS, product_ids=catalog, newest_per_product=20)
    tastes = load_tastes(files.tastes)
    llm = BrokenLLM() if args.llm_down else get_llm(args.fake, args.model)
    search = ReviewSearch(store)
    user = args.user or "new customer"

    def recommend(user_id, k):
        if args.api:
            import httpx

            reply = httpx.get(f"{args.api}/recommendations/{user_id}", params={"k": min(k, 20)}, timeout=3)
            reply.raise_for_status()
            return [item["product_id"] for item in reply.json()["items"]]
        # personal candidates first, then popular products, because filters can remove most of the 20
        return list(dict.fromkeys([*candidates.get(user_id, []), *popular]))[:k]

    if args.reorder == "ranking":

        def reorder(profile, ids):
            return Ordering(profile.user_id, "ranking", tuple(ids))

    elif args.reorder == "embedding":
        vectors, model = load_vectors(paths.TEXT_VECTORS)
        embed = get_embed("query", model)

        def reorder(profile, ids):
            return order_with_embeddings(profile, ids, vectors, embed)

    else:

        def reorder(profile, ids):
            return order_with_one_call(profile, ids, catalog, llm)

    def find_reviews(question, product_id):
        # nothing found: show both sides of the product instead of an empty answer
        return search.search(question, [product_id], 3) or sample_reviews(store.of_products([product_id]), 4)

    def new_session():
        profile = tastes.get(user) or TasteProfile(user, 0, "too_few_reviews")
        return Session(profile, catalog, recommend, reorder, find_reviews)

    if args.action == "serve":
        import uvicorn

        from gamerec.ai.web import create_app

        uvicorn.run(create_app(new_session, llm), host="0.0.0.0", port=args.port)
    elif args.action == "requests":
        out = paths.RESULTS / "assistant/answers.jsonl"
        out.parent.mkdir(parents=True, exist_ok=True)
        rows = []
        for request in load_requests(args.requests):
            result = answer(new_session(), [{"role": "user", "content": request.text}], llm)
            picks = [
                {"title": getattr(catalog.get(x.product_id), "title", None), **x.model_dump()} for x in result.picks
            ]
            rows.append(
                {**score_answer(request, result, catalog), "request": request.text, "rule": request.rule}
                | {"answer": result.text, "picks": picks, "good": None}
            )
            print(f"{request.request_id:4} {request.kind:10} {'passed' if rows[-1]['passed'] else 'FAILED'}")
        out.write_text("".join(json.dumps(row, ensure_ascii=False) + "\n" for row in rows), encoding="utf-8")
        print(f"{sum(r['passed'] for r in rows)} of {len(rows)} passed the checks in code -> {out}")
        print("Each of you now copies this file and fills in good: true or false, without talking about it.")
    else:
        session, messages = new_session(), []
        print("Ask for a game. An empty line ends the conversation.")
        while text := input("> ").strip():
            messages.append({"role": "user", "content": text})
            result = answer(session, messages, llm)
            print(result.text)
            for pick in result.picks:
                product = catalog[pick.product_id]
                price = "price unknown" if product.price is None else f"${product.price:.2f}"
                print(f"  - {product.title} ({price}) {pick.reason}")
                if pick.quote:
                    print(f'      review: "{pick.quote}"')
            if session.pending:
                question = f"  Remember '{session.pending.polarity}: {session.pending.text}'? (y/n) "
                changed = resolve_pending(session, input(question).strip().lower() == "y")
                print("  Saved for this conversation." if changed else "  Not saved.")


if __name__ == "__main__":
    main()
