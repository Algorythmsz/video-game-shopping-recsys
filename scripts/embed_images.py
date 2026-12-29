"""Download product pictures and turn them into CLIP vectors. For exercise 2-9. (Provided)

Run: python scripts/embed_images.py --max-products 5000
     python scripts/embed_images.py --search "racing wheel with pedals"
It takes the products with the most ratings before the validation period first. Some links no longer work. They are counted
and skipped. Pictures are kept only while they are processed. The model is downloaded on first use, about 600 MB.
"""

import argparse
import io
import urllib.request
from concurrent.futures import ThreadPoolExecutor

import _setup  # noqa: F401
import numpy as np
import pandas as pd

from gamerec import paths
from gamerec.images import search_images
from gamerec.periods import load_period

MODEL = "clip-ViT-B-32"
BATCH = 64


def download(url: str):
    from PIL import Image

    try:
        request = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
        with urllib.request.urlopen(request, timeout=20) as response:
            return Image.open(io.BytesIO(response.read())).convert("RGB")
    except (OSError, ValueError):
        return None


def embed(model, max_products: int) -> None:
    links = pd.read_parquet(paths.IMAGE_LINKS).set_index("product_id")["image_url"]
    counts = load_period("valid").history["product_id"].value_counts()
    chosen = [product for product in counts.index if product in links.index][:max_products]
    ids, vectors, failed = [], [], 0
    with ThreadPoolExecutor(8) as pool:
        for start in range(0, len(chosen), BATCH):
            batch = chosen[start : start + BATCH]
            pictures = list(pool.map(download, links[batch]))
            kept = [(product, picture) for product, picture in zip(batch, pictures) if picture is not None]
            failed += len(batch) - len(kept)
            if kept:
                ids += [product for product, _ in kept]
                vectors.append(model.encode([picture for _, picture in kept], normalize_embeddings=True))
            print(f"{start + len(batch):,} of {len(chosen):,}, {failed:,} links failed", flush=True)
    if not ids:
        raise SystemExit("No picture could be downloaded.")
    np.savez(paths.IMAGE_VECTORS, product_ids=np.array(ids), vectors=np.concatenate(vectors).astype("float32"), model=MODEL)
    print(f"Saved {len(ids):,} picture vectors to {paths.IMAGE_VECTORS}")


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--max-products", type=int, default=5000)
    parser.add_argument("--search", metavar="TEXT", help="find pictures with words instead of computing vectors")
    args = parser.parse_args()
    from sentence_transformers import SentenceTransformer

    model = SentenceTransformer(MODEL)
    if not args.search:
        return embed(model, args.max_products)
    saved = np.load(paths.IMAGE_VECTORS)
    titles = pd.read_parquet(paths.PRODUCTS).set_index("product_id")["title"]
    for product, score in search_images(model.encode(args.search), saved["product_ids"], saved["vectors"], 10):
        print(f"{score:.3f}  {product}  {titles.get(product, '')[:80]}")


if __name__ == "__main__":
    main()
