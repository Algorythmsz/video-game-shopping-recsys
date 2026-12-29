"""Makes up a small game shop in the same file format as the real data. (given)

Run: python scripts/make_sample_data.py
     GAMEREC_HOME=sample python scripts/prepare_data.py

None of the products, customers and reviews exist. With this you can try the whole project before the real download.
The customers have reasons for what they like, and their reviews say so. The scores tell you nothing about the real data.
"""

import argparse
import csv
import gzip
import json
import random
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DAY = 24 * 60 * 60 * 1000
START, END = 1514764800000, 1693526400000  # 2018-01-01 to 2023-09-01

PLATFORMS = {
    "Nintendo Switch": ["Video Games", "Nintendo Switch"],
    "PlayStation 4": ["Video Games", "PlayStation 4"],
    "PlayStation 5": ["Video Games", "PlayStation 5"],
    "Xbox One": ["Video Games", "Xbox One"],
    "PC": ["Video Games", "PC"],
    "Nintendo 3DS": ["Video Games", "Legacy Systems", "Nintendo Systems", "Nintendo 3DS"],
}
# kind -> (what the product says about itself, words for titles)
GAMES = {
    "racing": ("A racing game with city tracks, drifting and tuned cars.", ["Turbo Lane", "Apex Drift", "Neon Circuit"]),
    "farming": ("A calm farming game. Grow crops, raise animals and befriend the village.", ["Maple Farm", "Quiet Acres", "Harvest Row"]),
    "horror": ("A horror game in an abandoned hospital. Hide, listen and survive.", ["Hollow Ward", "Pale Corridor", "Static Night"]),
    "platformer": ("A colourful platform game with short levels and tight jumps.", ["Pip and the Clouds", "Bounce Street", "Lantern Leap"]),
    "strategy": ("A turn-based strategy game with deep planning and long campaigns.", ["Iron Borders", "Crown of Ash", "Nine Harbours"]),
    "roleplay": ("A long role-playing game with many side stories and party members.", ["Ember Saga", "The Tide Oath", "Wander Glass"]),
    "party": ("A party game with quick rounds for one to four players on one screen.", ["Couch Clash", "Snack Panic", "Four Corners"]),
}
ACCESSORIES = {
    "wheel": ("A steering wheel with pedals and force feedback for racing games.", ["GripForce Wheel", "TrackPro Wheel"]),
    "controller": ("A wireless controller with a long battery life.", ["PadOne Controller", "SoftGrip Controller"]),
    "headset": ("A light headset with a clear microphone.", ["ClearCall Headset", "NightWave Headset"]),
}
# reason -> (kinds it leads to, features that match it, sentences for good reviews)
REASONS = {
    "together": (["party", "racing", "platformer"], "Split screen for two players on one sofa.",
                 ["My brother and I played it on one screen all weekend.", "Great to play together with friends on the sofa.", "We take turns and laugh a lot. Two players on one screen works well."]),
    "realism": (["racing", "wheel"], "Realistic handling and detailed car physics.",
                ["The driving feels real, every car handles differently.", "I like how realistic the steering is.", "You can feel the weight of the car in every corner."]),
    "relaxing": (["farming", "platformer"], "No timers and no pressure. Play at your own pace.",
                 ["So relaxing after work, no pressure at all.", "I love that nothing rushes you.", "Calm music and small goals. I play it to wind down."]),
    "story": (["roleplay", "horror"], "A story of 40 hours with well-written characters.",
              ["The story kept me awake until three.", "Characters I still think about weeks later.", "I bought it for the plot and was not disappointed."]),
    "challenge": (["strategy", "platformer", "horror"], "Hard mode for experienced players.",
                  ["Finally a game that is hard but fair.", "I failed twenty times and loved it.", "You have to plan every move, just what I wanted."]),
}
COMPLAINTS = {
    "horror": "Far too scary for me, I stopped after an hour.",
    "strategy": "Too slow, I spent more time in menus than playing.",
    "party": "Boring when you play alone.",
    "roleplay": "Too much grinding before the story starts.",
    "racing": "All tracks look the same after a while.",
    "farming": "Nothing happens. I fell asleep.",
    "platformer": "Too short, I finished it in one evening.",
    "wheel": "The pedals slide around on the floor.",
    "controller": "The left stick started drifting after two months.",
    "headset": "It hurts my ears after an hour.",
}
NEUTRAL = ["Arrived on time.", "Works as described.", "Good value for the money.", "Bought it as a present."]


def make_id(rng: random.Random, start: str, length: int) -> str:
    return start + "".join(rng.choices("ABCDEFGHJKLMNPQRSTUVWXYZ0123456789", k=length - len(start)))


def make_products(rng: random.Random, n: int) -> list[dict]:
    products = []
    for number in range(n):
        accessory = rng.random() < 0.15
        kind = rng.choice(list(ACCESSORIES if accessory else GAMES))
        about, names = (ACCESSORIES if accessory else GAMES)[kind]
        platform = rng.choices(list(PLATFORMS), [30, 25, 12, 15, 12, 6])[0]
        fitting = [reason for reason, (kinds, _, _) in REASONS.items() if kind in kinds]
        reasons = rng.sample(fitting, k=min(len(fitting), rng.choice([1, 1, 2]))) if fitting else []
        products.append(
            {
                "id": make_id(rng, "B0", 10),
                "title": f"{rng.choice(names)} {number % 9 + 1} - {platform}",
                "kind": kind,
                "platform": platform,
                "reasons": reasons,
                "about": about,
                "price": None if rng.random() < 0.25 else round(rng.uniform(8, 70), 2),
                "store": rng.choice(["Example Forge", "Sample Works", "Mockingbird Games", "Placeholder Studio"]),
                "released": int(rng.uniform(START - 400 * DAY, END - 60 * DAY)),
                "fame": rng.paretovariate(1.2),
            }
        )
    return products


def as_metadata(product: dict) -> dict:
    features = [REASONS[reason][1] for reason in product["reasons"]] + [f"For {product['platform']}."]
    return {
        "main_category": "Video Games",
        "title": product["title"],
        "average_rating": 4.0,
        "rating_number": 1,
        "features": features,
        "description": [product["about"]] if hash_share(product["id"]) < 0.9 else [],
        "price": product["price"],
        "images": [],
        "videos": [],
        "store": product["store"],
        "categories": PLATFORMS[product["platform"]] + (["Accessories"] if product["kind"] in ACCESSORIES else ["Games"]),
        "details": {},
        "parent_asin": product["id"],
        "bought_together": None,
    }


def hash_share(text: str) -> float:
    """A fixed number between 0 and 1 for a text, the same on every computer."""
    return random.Random(text).random()


def make_reviews(rng: random.Random, products: list[dict], n_users: int) -> list[dict]:
    reviews = []
    for _ in range(n_users):
        user = make_id(rng, "AE", 28)
        reason, platform = rng.choice(list(REASONS)), rng.choice(list(PLATFORMS)[:5])
        dislikes = rng.choice([kind for kind in GAMES if kind not in REASONS[reason][0]])
        joined = rng.uniform(START, END - 200 * DAY)
        times = sorted(rng.uniform(joined, min(END, joined + 900 * DAY)) for _ in range(rng.choice([5, 5, 6, 7, 8, 10, 14, 20])))
        bought: set[str] = set()
        for time in times:
            choice = [p for p in products if p["released"] < time and p["id"] not in bought]
            if not choice:
                continue
            weights = [
                p["fame"] * (6 if p["platform"] == platform else 0.4) * (8 if reason in p["reasons"] else 1) for p in choice
            ]
            product = rng.choices(choice, weights)[0]
            bought.add(product["id"])
            if product["kind"] == dislikes or rng.random() < 0.1:
                stars, text = rng.choice([1, 2, 2]), COMPLAINTS[product["kind"]]
            elif reason in product["reasons"]:
                stars, text = rng.choice([5, 5, 5, 4]), rng.choice(REASONS[reason][2])
            else:
                stars, text = rng.choice([3, 4, 4, 5]), rng.choice(NEUTRAL)
            reviews.append(
                {
                    "rating": float(stars),
                    "title": {1: "Not for me", 2: "Disappointed", 3: "It is fine", 4: "Good", 5: "Love it"}[stars],
                    "text": text,
                    "images": [],
                    "asin": product["id"],
                    "parent_asin": product["id"],
                    "user_id": user,
                    "timestamp": int(time),
                    "helpful_vote": 0,
                    "verified_purchase": True,
                }
            )
    return reviews


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--users", type=int, default=3000)
    parser.add_argument("--products", type=int, default=600)
    parser.add_argument("--seed", type=int, default=0)
    args = parser.parse_args()
    rng = random.Random(args.seed)
    products = make_products(rng, args.products)
    reviews = make_reviews(rng, products, args.users)

    out = ROOT / "sample/data/raw"
    out.mkdir(parents=True, exist_ok=True)
    with gzip.open(out / "Video_Games.jsonl.gz", "wt", encoding="utf-8") as file:
        file.writelines(json.dumps(review) + "\n" for review in reviews)
    with gzip.open(out / "meta_Video_Games.jsonl.gz", "wt", encoding="utf-8") as file:
        file.writelines(json.dumps(as_metadata(product)) + "\n" for product in products)
    with gzip.open(out / "ratings_5core.csv.gz", "wt", encoding="utf-8", newline="") as file:
        writer = csv.writer(file)
        writer.writerow(["user_id", "parent_asin", "rating", "timestamp"])
        writer.writerows([r["user_id"], r["parent_asin"], r["rating"], r["timestamp"]] for r in reviews)
    print(f"Invented {len(products):,} products, {args.users:,} customers and {len(reviews):,} reviews in {out.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
