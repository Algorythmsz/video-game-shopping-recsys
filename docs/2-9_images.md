# 2-9: Product images

*Week 5, AI side, about 2 hours. Code: `join_content` and `search_images` in [`images.py`](../src/gamerec/images.py). Tests: `python scripts/course.py check 2-9`. The scripts need `prepare_data.py`, and 7-1 for the training run.*

If we run short on time this week, this is the exercise we cut—Two-Tower works fine without it.

CLIP was trained on images paired with their captions, mapping both into the same vector space. As a result, the text "racing wheel with pedals" lands close to images of racing wheels. We use this in two ways: as extra input for Two-Tower, and to search product images with text. For background, see the CLIP section in [embeddings](embeddings.md).

| Model | Good | Bad |
|---|---|---|
| CLIP ViT-B/32 (we use this) | Small, runs on a laptop, loads in one line | English only, and older |
| [SigLIP 2](https://huggingface.co/google/siglip2-base-patch16-224) | Generally stronger, multilingual | Slightly more code; good second experiment |
| [DINOv3](https://huggingface.co/facebook/dinov3-vitb16-pretrain-lvd1689m) | Strong visual similarity | No text search |

We also need to combine the text vector and the image vector. Averaging only works when both vectors share the same length and embedding space, and ours don't. Instead, we concatenate them and append one extra flag indicating whether an image exists at all. The combined vector is longer, but no information is lost and the network can learn how much to trust each part.

## What to do

Writing both functions takes about an hour. Then compute image embeddings for 5,000 products and test five search phrases:

```bash
uv pip install -r requirements-ai.txt -c constraints.txt
python scripts/embed_images.py --max-products 5000
python scripts/embed_images.py --search "racing wheel with pedals"
```

Add two sentences to [`notes/05_candidates.md`](../notes/05_candidates.md): one noting how many image URLs were dead, and one describing a search result that surprised you.

We don't own the images, so the script only saves the embeddings. We haven't tested the script or the model download against the live image URLs yet.

## If you're stuck

1. Most products won't have an image vector. The network needs to distinguish "no image" from "an image whose vector happens to be all zeros." That's what the final column is for.
2. When all vectors have length 1, dot product equals cosine similarity.

## Interview questions

- What can an image tell you about a game that the description doesn't? What about a controller?
- Why can't you compare a CLIP vector with one from a different text model?
