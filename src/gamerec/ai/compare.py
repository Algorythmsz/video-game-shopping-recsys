"""7-5: compare the four orderings, with the same users, candidates and information."""

import dataclasses
import random
import time
from collections.abc import Callable, Mapping, Sequence

import numpy as np
import pandas as pd

from gamerec.ai.agent import SearchReviews
from gamerec.ai.formats import EvalCase, Ordering, ReviewStore
from gamerec.ai.llm import Meter
from gamerec.ai.review_search import ReviewSearch
from gamerec.metrics import ndcg_at_k, paired_bootstrap

METHODS = ("ranking", "embedding", "one_call", "agent")
K = 10


def ndcg(product_ids: Sequence[str], target: str) -> float:
    """The NDCG from 0-3 with one right product: 1 / log2(position + 1), or 0 below position 10."""
    return ndcg_at_k(product_ids, {target}, K)


def same_top5(normal: Sequence[Ordering], shuffled_run: Sequence[Ordering]) -> float | None:
    """How much of the top 5 stays if the prompt lists the same candidates in random order?

    normal and shuffled_run hold the orderings of one method, one per user, not always for the same users.

    - Compare only users that are in both. Leave out users with a fallback in either run. A fallback returns the
      ranking order, so it looks perfectly stable, but no LLM decided anything.
    - Per user: the number of products that are in both top 5, divided by 5. The position inside the top 5 does
      not matter.
    - Return the average over the users, or None if no user is left. 1.0 means the order in the prompt doesn't matter.
    """
    raise NotImplementedError  # TODO 7-5.1


def comparison_table(
    orderings: Mapping[str, Sequence[Ordering]], cases: Mapping[str, EvalCase], share_reached: float
) -> pd.DataFrame:
    """One row per method, in the order of the mapping.

    orderings: method -> one Ordering per user. Raise ValueError if a method has a user twice or if the methods
    don't cover exactly the same users.

    Columns:
    - method, n (number of users)
    - ndcg: mean ndcg() on these users
    - vs_ranking, vs_ranking_low, vs_ranking_high: paired_bootstrap (gamerec.metrics) of this method
      against "ranking": mean difference and 95% interval. Users must be in the same order in both lists
    - vs_previous, vs_previous_low, vs_previous_high: the same against the row above. It shows what this one
      extra step brought.
      For the row "ranking" all three vs_ranking values are 0.0. For the first row vs_previous is 0.0 too.
    - gain_all: vs_ranking times share_reached. That's the gain over all test users, because nothing
      changes for the others
    - p95_seconds: 95% point of seconds (np.percentile)
    - usd_per_1000: mean usd times 1000
    - fallback_rate: share of orderings with a fallback reason
    """
    raise NotImplementedError  # TODO 7-5.2


# ---------------------------------------------------------------- running the methods (given)


def search_for_case(store: ReviewStore, case: EvalCase, k: int = 3, **options) -> SearchReviews:
    """The review search the agent may use for one test user.

    It hides everything from the moment the user reviewed the target, and their own review of it.
    """
    search = ReviewSearch(store, **options)
    mode = "both" if options.get("vectors") else "keyword"
    hide = (case.user_id, case.target_product_id)
    return lambda question, product_id: search.search(
        question, [product_id], k, mode, before_ms=case.target_time_ms, hide=hide
    )


def shuffled(product_ids: Sequence[str], user_id: str, seed: int | None) -> list[str]:
    """The order in which the candidates are listed in the prompt. None keeps the ranking order."""
    if seed is None:
        return list(product_ids)
    return random.Random(f"{seed}-{user_id}").sample(list(product_ids), len(product_ids))


def order_everyone(
    users: Sequence[str],
    order_one: Callable[[str, Meter | None], Ordering],
    llm=None,
    shuffle_seed: int | None = None,
    clock: Callable[[], float] = time.perf_counter,
):
    """Yield one finished Ordering per user with its time, tokens and cost."""
    for user_id in users:
        meter = Meter(llm) if llm else None
        start = clock()
        ordering = order_one(user_id, meter)
        yield dataclasses.replace(
            ordering,
            seconds=clock() - start,
            shuffle_seed=shuffle_seed,
            calls=meter.calls if meter else 0,
            input_tokens=meter.input_tokens if meter else 0,
            output_tokens=meter.output_tokens if meter else 0,
            usd=meter.usd() if meter else 0.0,
        )


def bias_table(
    normal: Mapping[str, Sequence[Ordering]],
    shuffled_runs: Mapping[str, Sequence[Ordering]],
    candidates: Mapping[str, Sequence[str]],
    popularity: Mapping[str, int],
    cases: Mapping[str, EvalCase],
) -> pd.DataFrame:
    """LLM rankers like what's listed first and what's famous. One row per method.

    - same_top5: see above.
    - popularity_lift: average popularity percentile of the top 5 minus that of all 20 candidates. If it's
      higher than for "ranking", the method likes famous products more than the ranking model does.
    - ndcg_popular, ndcg_rare: ndcg for targets above, and at or below, the median popularity of the targets.
    """
    median = np.median([popularity.get(cases[r.user_id].target_product_id, 0) for r in next(iter(normal.values()))])
    table = []
    for method, rows in normal.items():
        lift, popular, rare = [], [], []
        for row in rows:
            ids = list(candidates[row.user_id])
            percentile = pd.Series([popularity.get(i, 0) for i in ids], index=ids).rank(pct=True)
            lift.append(percentile[list(row.product_ids[:5])].mean() - percentile.mean())
            target = cases[row.user_id].target_product_id
            (popular if popularity.get(target, 0) > median else rare).append(ndcg(row.product_ids, target))
        table.append(
            {
                "method": method,
                "same_top5": same_top5(rows, shuffled_runs.get(method, ())),
                "popularity_lift": float(np.mean(lift)),
                "ndcg_popular": float(np.mean(popular)) if popular else None,
                "ndcg_rare": float(np.mean(rare)) if rare else None,
            }
        )
    return pd.DataFrame(table)
