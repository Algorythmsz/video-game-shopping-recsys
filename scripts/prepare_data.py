"""Turn the raw files into the tables everybody works with. (Provided)

Run: python scripts/prepare_data.py            # after scripts/download_data.sh, takes some minutes
     GAMEREC_HOME=sample python scripts/prepare_data.py

Writes data/processed/: products.parquet, reviews.parquet and image_links.parquet, only for the products in the ratings file.
"""

import _setup  # noqa: F401
import pandas as pd
import pyarrow as pa
import pyarrow.parquet as pq

from gamerec import paths
from gamerec.products import clean_product, main_image, read_jsonl, unique_reviews

BATCH = 100_000
REVIEW_SCHEMA = pa.schema(
    [(name, pa.string()) for name in ("review_id", "user_id", "product_id")]
    + [("rating", pa.float64()), ("title", pa.string()), ("text", pa.string()), ("timestamp_ms", pa.int64())]
)


def main():
    for path in (paths.RATINGS, paths.PRODUCTS_RAW, paths.REVIEWS_RAW):
        if not path.exists():
            raise SystemExit(f"{path} is missing. Run bash scripts/download_data.sh first.")
    wanted = set(pd.read_csv(paths.RATINGS, usecols=["parent_asin"], dtype=str)["parent_asin"])
    paths.PROCESSED.mkdir(parents=True, exist_ok=True)

    products, links = {}, {}
    for raw in read_jsonl(paths.PRODUCTS_RAW):
        product_id = raw.get("parent_asin")
        if product_id in wanted and product_id not in products:
            products[product_id] = clean_product(raw)
            links[product_id] = main_image(raw.get("images"))
    table = pd.DataFrame(products.values())
    table["price"] = table["price"].astype("float64")
    table.to_parquet(paths.PRODUCTS, index=False)
    images = pd.DataFrame({"product_id": links.keys(), "image_url": links.values()}).dropna()
    images.to_parquet(paths.IMAGE_LINKS, index=False)

    total, batch = 0, []
    with pq.ParquetWriter(paths.REVIEWS, REVIEW_SCHEMA) as writer:  # in pieces, because the text does not fit in memory well
        for review in unique_reviews(read_jsonl(paths.REVIEWS_RAW), wanted):
            batch.append(review)
            if len(batch) == BATCH:
                writer.write_table(pa.Table.from_pylist(batch, REVIEW_SCHEMA))
                total, batch = total + len(batch), []
                print(f"{total:,} reviews", flush=True)
        if batch:
            writer.write_table(pa.Table.from_pylist(batch, REVIEW_SCHEMA))

    print(f"Products: {len(table):,} of {len(wanted):,} in the ratings file. Reviews: {total + len(batch):,}")
    print("Share of products with")
    print(f"  a price        {table['price'].notna().mean():.1%}")
    print(f"  a platform     {table['platforms'].map(len).gt(0).mean():.1%}")
    print(f"  a description  {table['description'].ne('').mean():.1%}")
    print(f"  a picture link {len(images) / len(table):.1%}")
    print("Write these four numbers in notes/01_data.md. Every later step depends on them.")


if __name__ == "__main__":
    main()
