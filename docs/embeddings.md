# Embeddings explained: from IDs to CLIP

A reading of about 30 minutes, beside week 3 and week 5. An embedding turns a thing into a list of numbers, so that similar things sit close together. What "similar" means depends on what the numbers were learned from.

## Two kinds

| | ID embedding (ALS, Two-Tower with IDs) | Content embedding (text model, CLIP) |
|---|---|---|
| Learns from | who liked what | words or pictures |
| "Close" means | the same people liked both | the content is similar |
| A game that came out today | has no likes, so its vector is useless | works as soon as there is a description |
| What it misses | why two products are similar | quality, popularity and personal taste |

A racing wheel and a racing game are close in ID space, because the same people buy both. In content space they are further apart: one is a device, the other is software. Many shops use both kinds.

## Where each one appears in this project

| Week | Embedding | Try this |
|---|---|---|
| 3 | ALS vectors | `python scripts/train_als.py --like PRODUCT_ID` prints the 10 closest products |
| 3 | Text vectors of descriptions, [exercise 7-1](ai_7-1_text_embeddings.md) | Look up the same product. Which list is better, and for what? |
| 5 | Two-Tower, [exercise 2-1](2-1_two_tower.md) | Compare IDs only with IDs plus text on products nobody had rated |
| 5 | CLIP vectors of pictures, [exercise 2-9](2-9_images.md) | Find pictures with words |
| 5, 6 | Text vectors for search and for the taste text | Compare with keyword search on ten questions |

## Dot product or cosine?

The dot product grows with the length of a vector. In ALS, popular products get long vectors, so the dot product mixes "fits you" with "is popular". Cosine looks only at the direction. Two-Tower and the text models scale every vector to length 1, and then both are the same.

## Contrastive learning in one table

Training pulls matching pairs together and pushes the rest apart. Nobody has to collect wrong answers, because the other pairs in the batch serve as wrong answers.

| | Text 1 | Text 2 | Text 3 |
|---|---|---|---|
| Image 1 | **match** | wrong | wrong |
| Image 2 | wrong | **match** | wrong |
| Image 3 | wrong | wrong | **match** |

Replace images with customers and texts with products, and this is the table behind `in_batch_softmax_loss` in [exercise 2-1](2-1_two_tower.md).

## CLIP: a multiple-choice question

[CLIP](https://arxiv.org/abs/2103.00020) trained an image model and a text model together on 400 million image-text pairs. Afterwards a picture and a sentence can be compared directly.

Each row asks "which of these texts belongs to this image?" and each column asks the reverse. The two losses are averaged. The Two-Tower loss is the row direction only. CLIP multiplies similarities by a scale, which is `1 / temperature`. It starts at temperature 0.07 and learns the value.

## SigLIP: many true-or-false questions

[SigLIP](https://arxiv.org/abs/2303.15343) asks about each cell on its own: "is this a match?"

| | CLIP | SigLIP |
|---|---|---|
| Function | softmax over a row or column | sigmoid per cell |
| Does a cell depend on the others? | Yes | No |
| Two correct answers in one row | Confusing | Fine |
| Batch size | Wants large batches | Did clearly better below about 16,000 in the paper |
| Extra parameter | Scale | Scale and a bias |

Only N of the N × N cells are matches, so SigLIP starts its bias at -10. That means "probably not a match" until training says otherwise.

**Try it on paper.** Two pairs, where matches have similarity 1 and everything else 0. CLIP with scale 1 gives `-log(e / (e + 1)) = 0.3133` for every row and column. What does it give with scale 10?

**One trap.** Image vectors and text vectors tend to form two separate groups even in a shared space. This is the [modality gap](https://arxiv.org/abs/2203.02053). Text usually looks closer to text than to pictures, so a list that mixes both can be ordered by type instead of meaning.

## Models worth knowing

| Model | Handles | License | Note |
|---|---|---|---|
| [CLIP ViT-B/32](https://huggingface.co/openai/clip-vit-base-patch32) | Images, English text | MIT repository. The model card puts deployed use out of scope | The reference point |
| [SigLIP 2 base](https://huggingface.co/google/siglip2-base-patch16-224) | Images, text in many languages | Apache 2.0 | A good second experiment |
| [DINOv3](https://huggingface.co/facebook/dinov3-vitb16-pretrain-lvd1689m) | Images only | Its own license | Good at looks, cannot search by text |
| [EmbeddingGemma 2](https://huggingface.co/google/embeddinggemma-2) | Text, images, video and audio | Apache 2.0 | One space for everything |
| [jina-clip-v2](https://huggingface.co/jinaai/jina-clip-v2) | Images, long text, 89 languages | CC BY-NC 4.0 | No commercial use |

Licenses checked on 2026-12-29. Vectors from different models cannot be compared. If you change the model, rebuild every vector.

## Questions for the two of you

- Two games have almost the same description, and one is far better. Which embedding notices?
- A shop has great ID vectors. Which customers or products would still gain from content vectors?
- Why does a larger batch help contrastive learning, and when could two rows be "wrong answers" by mistake?
