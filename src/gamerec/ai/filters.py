"""Exercise 7-12. Price and console conditions, enforced by code and not by the LLM."""

import re
from collections.abc import Iterable, Mapping, Sequence
from typing import Literal

from pydantic import BaseModel, ConfigDict

from gamerec.ai.formats import Product
from gamerec.products import PLATFORMS

# What people write -> the names used in Product.platforms. The full names come from the product table.
PLATFORM_ALIASES: dict[str, tuple[str, ...]] = {
    **{name.lower(): (name,) for name in PLATFORMS},
    "switch": ("Nintendo Switch",),
    "3ds": ("Nintendo 3DS",),
    "ps5": ("PlayStation 5",),
    "ps4": ("PlayStation 4",),
    "ps3": ("PlayStation 3",),
    "playstation": ("PlayStation 4", "PlayStation 5"),
    "vita": ("PlayStation Vita",),
    "psp": ("Sony PSP",),
    "xbox series x": ("Xbox Series X & S",),
    "xbox series s": ("Xbox Series X & S",),
    "xbox": ("Xbox One", "Xbox Series X & S"),
    "windows": ("PC",),
}


class Conditions(BaseModel):
    """Conditions the customer stated. null means the customer said nothing about it."""

    model_config = ConfigDict(extra="forbid")

    max_price: float | None = None
    min_price: float | None = None
    platforms: list[str] = []  # any one of these is enough


def platforms_in(text: str, aliases: Mapping[str, Sequence[str]] = PLATFORM_ALIASES) -> list[str]:
    """Find the consoles named in a text. Return the names used in Product.platforms, without repeats.

    - Ignore case. An alias counts only as whole words: "pc" is not in "upcoming".
    - Longer aliases win: "Wii U" means only the Wii U, not the Wii as well. A part of the text that has been
      used for one alias cannot be used again.
    - Return the names in the order in which they appear in the text.
    """
    raise NotImplementedError  # TODO 7-12.1


def check_product(product: Product, conditions: Conditions) -> Literal["ok", "fails", "unknown"]:
    """Does this product meet the conditions?

    - "fails": at least one condition is certainly not met. The price limits themselves are allowed: a game for
      $30.00 meets max_price 30. The platform condition fails if the product has platforms, but none of the wanted.
    - "unknown": nothing fails, but a value that is needed is missing: no price although there is a price
      condition, or no platforms although there is a platform condition.
    - "ok": everything is certainly met. Without conditions every product is ok.
    """
    raise NotImplementedError  # TODO 7-12.2


def filter_products(
    product_ids: Iterable[str], catalog: Mapping[str, Product], conditions: Conditions
) -> tuple[list[str], int]:
    """Return (ids of the products that are "ok", in the same order; number of products that are "unknown").

    Skip ids that are not in catalog. The number lets the assistant say "2 more have no known price" instead of
    hiding them silently or promising a price nobody knows.
    """
    raise NotImplementedError  # TODO 7-12.3


def tighten(old: Conditions, new: Conditions) -> Conditions:
    """Combine two sets of conditions so that nothing the customer said gets lost. This is finished code.

    Without it, an LLM that finds nothing under $30 could search again without the limit.
    Console names go through platforms_in, because an LLM may write "Switch" where the table says "Nintendo Switch".
    """
    wanted = list(dict.fromkeys(name for text in new.platforms for name in platforms_in(text) or [text]))

    def pick(function, a, b):
        return b if a is None else a if b is None else function(a, b)

    if old.platforms and wanted:
        platforms = [p for p in old.platforms if p in wanted] or old.platforms
    else:
        platforms = old.platforms or wanted
    return Conditions(
        max_price=pick(min, old.max_price, new.max_price),
        min_price=pick(max, old.min_price, new.min_price),
        platforms=platforms,
    )
