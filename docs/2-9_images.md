# Exercise 2-9. Pictures of products (about 2 hours)

**You write:** `join_content` and `search_images` in `src/gamerec/images.py`  
**Needed first:** nothing for the tests. The scripts need `scripts/prepare_data.py`, and 7-1 for the training run.  
**Check:** `python scripts/course.py check 2-9`  
**Read first:** the CLIP and SigLIP parts of [Embeddings explained](embeddings.md)

## The idea

CLIP was trained on pictures together with their captions. It puts both in the same space, so "racing wheel with pedals" lands near pictures of racing wheels. You use it twice: as extra knowledge for the Two-Tower model, and to find pictures with words.

## Options

| Model | Good | Bad |
|---|---|---|
| **CLIP ViT-B/32** | Small, works on a laptop, one line to load | English only, older |
| [SigLIP 2](https://huggingface.co/google/siglip2-base-patch16-224) | Usually better, many languages | A little more code. A good second experiment |
| [DINOv3](https://huggingface.co/facebook/dinov3-vitb16-pretrain-lvd1689m) | Very good at looks | Cannot be searched with words |

| How to join text and picture | Good | Bad |
|---|---|---|
| **Side by side, plus a yes/no "has a picture"** | Nothing is lost, and the network learns the weights | Longer vectors |
| Average of the two | Short | Only possible if both have the same length and space |

## Steps

1. Write both functions. (1 h)
2. Compute the vectors for 5,000 products, then search with five phrases. (45 min, mostly waiting)
3. Write two sentences in [`notes/05_candidates.md`](../notes/05_candidates.md): how many links failed, and which search surprised you. (15 min)

```bash
pip install -r requirements-ai.txt -c constraints.txt
python scripts/embed_images.py --max-products 5000
python scripts/embed_images.py --search "racing wheel with pedals"
```

The pictures belong to others. The script keeps only the vectors, never the pictures. The model download and this script were not tried on the real links while the course was built, so report what fails.

**Short on time?** Drop this exercise first. `--content text` works without it.

## Hints

1. Most products will have no picture vector. The network must be able to tell "no picture" from "a picture whose numbers are zero". What is the last column for?
2. If all vectors have length 1, the dot product is the cosine.

## Interview questions

- What can a picture tell you about a game that its description does not? And about a controller?
- Why can you not compare a CLIP vector with a vector from another text model?
