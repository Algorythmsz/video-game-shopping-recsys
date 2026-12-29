"""Exercise 7-6. Look up product facts and reviews. Both the agent and the assistant call these functions."""

import re
from collections.abc import Iterable, Mapping, Sequence

from gamerec.ai.formats import Product, Review

MAX_DESCRIPTION = 300


def words_of(text: str) -> list[str]:
    """Lower-case words and numbers. "Mario Kart 8!" -> ["mario", "kart", "8"]. This is finished code."""
    return re.findall(r"\w+", text.lower())


def visible_reviews(
    reviews: Iterable[Review],
    before_ms: int | None = None,
    hide: tuple[str, str] | None = None,
) -> list[Review]:
    """Return the reviews that may be read at this moment, in the same order.

    - before_ms: keep only reviews posted strictly before it. None means no time limit.
    - hide: (user_id, product_id). Leave out every review by this user of this product.
      None hides nothing.

    In the comparison of week 7, this one function decides whether the AI can read the answer.
    """
    raise NotImplementedError  # TODO 7-6.1


def find_products(catalog: Mapping[str, Product], words: str, k: int = 10) -> list[str]:
    """Find products whose title contains words of the request. Return at most k product ids.

    - Split both sides with words_of. A product's score is how many different words of the request
      are in its title. Leave out products with score 0.
    - Highest score first. On a tie the title with fewer words comes first, then the smaller product_id.
    - An empty request returns [].
    """
    raise NotImplementedError  # TODO 7-6.2


def product_facts(catalog: Mapping[str, Product], product_ids: Sequence[str]) -> dict:
    """Return what is known about these products, ready to send to an LLM.

    {"products": [{"product_id", "title", "price", "platforms", "description"}, ...],
     "unknown_ids": [...]}

    - Keep the order of product_ids. An id that is not in catalog goes to unknown_ids and nowhere else.
      Do not raise and do not guess: the LLM has to learn that the product does not exist.
    - price is None if unknown. Never replace it with 0.
    - platforms is a list.
    - description is the first MAX_DESCRIPTION characters of the description. If the description is empty,
      use features instead.
    """
    raise NotImplementedError  # TODO 7-6.3


def sample_reviews(reviews: Iterable[Review], n: int = 6) -> list[Review]:
    """Pick at most n reviews that show both sides of a product.

    - Leave out reviews whose text is only whitespace.
    - Three groups: bad (rating 2 or lower), good (4 or higher), mixed (the rest).
      Inside each group the newest comes first, and on equal times the smaller review_id.
    - Take one from bad, one from good, one from bad, one from good, and so on. When one of the two is used
      up, go on with the other. Use mixed only after both are used up.
    """
    raise NotImplementedError  # TODO 7-6.4
