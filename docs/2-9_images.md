# 2-9: Product pictures

*Week 5, AI side, about 2 hours. Code: `join_content` and `search_images` in [`images.py`](../src/gamerec/images.py). Tests: `python scripts/course.py check 2-9`. The scripts need `prepare_data.py`, and 7-1 for the training run.*

If we run out of time this week, this is the exercise we drop. Two-Tower works without it.

CLIP was trained on pictures together with their captions, and it puts both into the same space. So the text "racing wheel with pedals" lands near pictures of racing wheels. We use that in two ways, as extra information for Two-Tower, and to search pictures with words. The background is in the CLIP part of [embeddings](embeddings.md).

| Model | Good | Bad |
|---|---|---|
| CLIP ViT-B/32 (we use this) | Small, runs on a laptop, loads with one line | English only, and older |
| [SigLIP 2](https://huggingface.co/google/siglip2-base-patch16-224) | Usually better, many languages | A bit more code. Good second experiment |
| [DINOv3](https://huggingface.co/facebook/dinov3-vitb16-pretrain-lvd1689m) | Very good at how things look | You can't search it with words |

We also have to put the text vector and the picture vector together somehow. You could average them, but that only works if both have the same length and come from the same space, and ours don't. So we put them side by side and add one more number that says whether there's a picture at all. The vectors get longer, but nothing is lost and the network can work out how much to trust each part.

## What to do

Write both functions, about an hour. Then compute the vectors for 5,000 products and search with five phrases:

```bash
uv pip install -r requirements-ai.txt -c constraints.txt
python scripts/embed_images.py --max-products 5000
python scripts/embed_images.py --search "racing wheel with pedals"
```

Write two sentences in [`notes/05_candidates.md`](../notes/05_candidates.md), one on how many links were dead and one on the search that surprised you.

The pictures aren't ours, so the script only keeps the vectors. We haven't tried the script or the model download with the real links yet.

## If you're stuck

1. Most products won't have a picture vector. The network needs to tell "no picture" from "a picture whose numbers happen to be zero". That's what the last column is for.
2. If all vectors have length 1, the dot product is the cosine.

## Interview questions

- What can a picture tell you about a game that the description doesn't? And about a controller?
- Why can't you compare a CLIP vector with one from a different text model?
