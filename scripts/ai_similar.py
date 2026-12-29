"""Show the products closest to a text (exercise 7-1). Look at the results by eye.

python scripts/ai_similar.py "a relaxing farming game"
"""

import numpy as np
from ai_common import files_of, get_embed, need, parser

from gamerec import paths


def main():
    p = parser(__doc__)
    p.add_argument("text")
    args = p.parse_args()
    files_of(args)
    from gamerec.ai.embedding import nearest
    from gamerec.ai.formats import load_products, load_vectors

    vectors, model = load_vectors(need(paths.TEXT_VECTORS, "Run scripts/ai_embed.py products first."))
    catalog, ids = load_products(paths.PRODUCTS), list(vectors)
    query = get_embed("query", model)([args.text])[0]
    for product_id, score in nearest(query, ids, np.stack([vectors[i] for i in ids])):
        print(f"{score:.3f}  {catalog[product_id].title}")


if __name__ == "__main__":
    main()
