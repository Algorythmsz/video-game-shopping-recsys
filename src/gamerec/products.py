"""Turns the raw product and review files into two clean tables. (given)

We drop average_rating, rating_number, bought_together and helpful_vote. They were collected in 2023, after the test
period, so a model or an LLM that sees them knows which products became popular. The price is from 2023 too. We keep it
for the assistant's price filter, but no model may use it as a feature.
"""

import gzip
import hashlib
import json
from collections.abc import Iterable, Iterator
from pathlib import Path

# We look for the platform's name in the categories, and if it's not there, in the title. Longer names come first,
# so that "Nintendo 3DS" isn't read as "Nintendo DS" and "Xbox Series X" isn't read as "Xbox".
PLATFORMS = {
    "Nintendo Switch": ["nintendo switch"],
    "Nintendo 3DS": ["nintendo 3ds", "3ds"],
    "Nintendo DS": ["nintendo ds"],
    "Wii U": ["wii u"],
    "Wii": ["wii"],
    "PlayStation 5": ["playstation 5", "ps5"],
    "PlayStation 4": ["playstation 4", "ps4"],
    "PlayStation 3": ["playstation 3", "ps3"],
    "PlayStation 2": ["playstation 2", "ps2"],
    "PlayStation Vita": ["playstation vita", "ps vita"],
    "Sony PSP": ["sony psp", "psp"],
    "Xbox Series X & S": ["xbox series x", "xbox series s"],
    "Xbox One": ["xbox one"],
    "Xbox 360": ["xbox 360"],
    "PC": ["pc", "windows", "steam"],
    "Mac": ["mac"],
}


def platforms_in(text: str) -> list[str]:
    """The platforms mentioned in a text, as whole words. We cut out each match before we try the shorter names."""
    words = " " + " ".join("".join(c if c.isalnum() else " " for c in text.lower()).split()) + " "
    found = []
    for platform, names in PLATFORMS.items():
        for name in names:
            if f" {name} " in words:
                words = words.replace(f" {name} ", " | ")
                found.append(platform)
                break
    return found


def read_jsonl(path: str | Path) -> Iterator[dict]:
    opener = gzip.open if str(path).endswith(".gz") else open
    with opener(path, "rt", encoding="utf-8") as lines:
        for line in lines:
            if line.strip():
                yield json.loads(line)


def as_text(value) -> str:
    """Descriptions and features come as lists of strings, and sometimes they're empty or missing."""
    if value is None:
        return ""
    parts = value if isinstance(value, list) else [value]
    return " ".join(" ".join(str(part).split()) for part in parts if part)


def as_price(value) -> float | None:
    """Dollars, or None if unknown. Never 0, because then a missing price would pass a filter like "under $30"."""
    try:
        price = float(str(value).replace("$", "").replace(",", ""))
    except ValueError:
        return None
    return price if 0 < price < float("inf") else None


def main_image(images) -> str | None:
    """The link to the main picture. It comes as a list of dictionaries with the sizes thumb, large and hi_res."""
    if isinstance(images, dict):  # some versions of the file have a dictionary of lists
        images = [dict(zip(images, values)) for values in zip(*images.values())]
    images = [image for image in images or [] if isinstance(image, dict)]
    images.sort(key=lambda image: image.get("variant") != "MAIN")
    return next((image["large"] for image in images if image.get("large")), None)


def clean_product(raw: dict) -> dict:
    """One row of products.parquet."""
    categories = [str(name) for name in raw.get("categories") or []]
    title = as_text(raw.get("title"))
    return {
        "product_id": raw["parent_asin"],
        "title": title,
        "description": as_text(raw.get("description")),
        "features": as_text(raw.get("features")),
        "categories": categories,
        "platforms": platforms_in(" | ".join(categories)) or platforms_in(title),
        "price": as_price(raw.get("price")),
        "store": raw.get("store") or None,
    }


def clean_review(raw: dict) -> dict:
    """One row of reviews.parquet. The same review always gets the same review_id."""
    title, text = as_text(raw.get("title")), as_text(raw.get("text"))
    key = "\x1f".join([raw["user_id"], raw["parent_asin"], str(raw["timestamp"]), str(raw["rating"]), title, text])
    return {
        "review_id": "R" + hashlib.blake2b(key.encode(), digest_size=8).hexdigest(),
        "user_id": raw["user_id"],
        "product_id": raw["parent_asin"],
        "rating": float(raw["rating"]),
        "title": title,
        "text": text,
        "timestamp_ms": int(raw["timestamp"]),
    }


def unique_reviews(rows: Iterable[dict], product_ids: set[str]) -> Iterator[dict]:
    """Clean the reviews of these products and drop exact repeats."""
    known: set[str] = set()
    for raw in rows:
        if raw.get("parent_asin") not in product_ids:
            continue
        review = clean_review(raw)
        if review["review_id"] not in known:
            known.add(review["review_id"])
            yield review
