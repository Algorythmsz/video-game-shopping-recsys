"""Exercise S-1. Check what the assistant is about to say against the real data, before the customer sees it."""

import re
from collections.abc import Collection, Mapping, Sequence

from pydantic import BaseModel, ConfigDict

from gamerec.ai.filters import Conditions, check_product
from gamerec.ai.formats import Product, Review
from gamerec.ai.taste import quote_is_real


class Pick(BaseModel):
    """One product the assistant wants to show."""

    model_config = ConfigDict(extra="forbid")

    product_id: str
    reason: str
    review_id: str | None  # the review that supports the reason, or null
    quote: str | None  # a few words copied from that review, or null


def prices_in(text: str) -> list[float]:
    """Find the dollar amounts in a text, in order: "$29.99, was $1,059" -> [29.99, 1059.0].

    An amount is a dollar sign, optional spaces, digits with optional commas between groups of three, and
    optionally a point with one or two digits. Numbers without a dollar sign are not prices: "4 players", "PS5".
    A point that ends a sentence is not part of the amount: "It costs $30." -> [30.0]
    """
    raise NotImplementedError  # TODO S-1.1


def find_problems(
    picks: Sequence[Pick],
    catalog: Mapping[str, Product],
    offered: Collection[str],
    conditions: Conditions,
    seen_reviews: Mapping[str, Review],
) -> list[tuple[str, str]]:
    """Return every problem as (product_id, kind). An empty list means the answer may be shown.

    offered: product ids that the recommender or the product search returned in this conversation
    seen_reviews: review_id -> review that a tool returned in this conversation

    Go through picks in order. For each pick check in this order and report every kind that applies:
    1. "unknown_product": not in catalog. Then skip the other checks of this pick.
    2. "not_offered": in catalog, but no tool returned it. The LLM knew it from somewhere else.
    3. "repeated": an earlier pick has the same product_id.
    4. "breaks_conditions": check_product does not say "ok".
    5. "wrong_price": reason names a dollar amount that is neither the price of the product nor one of the
       customer's own limits (max_price, min_price). With an unknown price, every other amount is wrong.
       Amounts count as equal if they differ by less than half a cent.
    6. "unread_review": review_id is given but not in seen_reviews, or that review is about another product.
    7. "false_quote": quote is given, but there is no valid review for it (review_id is null or check 6
       failed), or quote_is_real says no.
    """
    raise NotImplementedError  # TODO S-1.2
