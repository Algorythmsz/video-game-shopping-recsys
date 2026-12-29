"""Where data and results live. (Provided)

Everything is kept under one folder, the top of the repository by default. To work on the invented sample instead of the
real data, set GAMEREC_HOME=sample in front of a command. The two never mix.
"""

import os
from pathlib import Path

REPO = Path(__file__).resolve().parents[2]
HOME = REPO / os.environ.get("GAMEREC_HOME", ".")

RAW = HOME / "data/raw"  # downloaded files, unchanged
PROCESSED = HOME / "data/processed"  # products.parquet, reviews.parquet, image_links.parquet
ARTIFACTS = HOME / "artifacts"  # models, vectors, candidate lists, the file the API reads
RESULTS = HOME / "results"  # scores that go into the notes

RATINGS = RAW / "ratings_5core.csv.gz"
REVIEWS_RAW = RAW / "Video_Games.jsonl.gz"
PRODUCTS_RAW = RAW / "meta_Video_Games.jsonl.gz"
PRODUCTS = PROCESSED / "products.parquet"
REVIEWS = PROCESSED / "reviews.parquet"
IMAGE_LINKS = PROCESSED / "image_links.parquet"
TEXT_VECTORS = ARTIFACTS / "product_text_vectors.npz"
IMAGE_VECTORS = ARTIFACTS / "product_image_vectors.npz"
RECOMMENDATIONS = ARTIFACTS / "recommendations.jsonl"


def period_dir(period: str) -> Path:
    """Where the files of one period go: artifacts/valid for tuning, artifacts itself for the final test."""
    return ARTIFACTS / "valid" if period == "valid" else ARTIFACTS
