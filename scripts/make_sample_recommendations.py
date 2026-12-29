"""Write an invented recommendation file, so the API and deployment exercises work before any model exists. (Provided)

Run: python scripts/make_sample_recommendations.py
"""

import json
import random
from pathlib import Path

OUT = Path("artifacts/recommendations.jsonl")

if OUT.exists():
    raise SystemExit(f"{OUT} already exists, so it was not overwritten")

rng = random.Random(0)
products = [f"SAMPLE{number:04d}" for number in range(500)]
OUT.parent.mkdir(exist_ok=True)
with open(OUT, "w", encoding="utf-8") as file:
    head = {"model": "sample", "popular": rng.sample(products, 80), "titles": {p: f"Invented game {p[-4:]}" for p in products}}
    file.write(json.dumps(head) + "\n")
    for number in range(1000):
        items = [[product, round(1 - 0.03 * rank, 2)] for rank, product in enumerate(rng.sample(products, 20))]
        file.write(json.dumps([f"SAMPLEUSER{number:04d}", items]) + "\n")
print(f"Saved {OUT} (invented data, users SAMPLEUSER0000 to SAMPLEUSER0999)")
