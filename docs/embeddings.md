# Embeddings, from IDs to CLIP

*About 30 minutes to read. The first half goes with week 3, the rest with week 5.*

Embeddings show up in almost every part of this project, and the same word covers fairly different things. Here's an overview: what embeddings are, which kinds we use where, and how CLIP and SigLIP work. We'll skip the mechanics of how a transformer turns words into vectors.

An embedding turns an item into a list of numbers so that similar items end up close together. The real question is what "similar" means—and that depends on what the numbers were learned from.

## Two kinds

| | ID embedding (ALS, Two-Tower with IDs) | Content embedding (text model, CLIP) |
|---|---|---|
| Learned from | who liked what | text or images |
| Close together means | the same people liked both | the content is similar |
| A game that came out today | no likes yet, so its vector is useless | works as soon as there's a description |
| Doesn't see | why two products are similar | quality, popularity, personal taste |

Take a racing wheel and a racing game. In ID space they're close, because the same people buy both. In content space they're farther apart: one is hardware and the other is software. Neither view is wrong, and many stores use both.

## Where we use them

| Week | Embedding | Something to try |
|---|---|---|
| 3 | ALS embeddings | `python scripts/train_als.py --like PRODUCT_ID` prints the 10 closest products |
| 3 | Text embeddings of descriptions, [7-1](ai_7-1_text_embeddings.md) | Look up the same product. Which list is better, and for what? |
| 5 | Two-Tower, [2-1](2-1_two_tower.md) | Compare IDs only against IDs plus text on products nobody has rated |
| 5 | CLIP image embeddings, [2-9](2-9_images.md) | Search images using text |
| 5, 6 | Text embeddings for review search and taste text | Compare with keyword search on ten questions |

## Dot product or cosine?

The dot product grows as a vector gets longer. In ALS, popular products tend to have longer vectors, so the dot product blends "fits you" with "is popular." Cosine similarity only looks at direction. Two-Tower and the text models normalize every vector to length 1, at which point dot product and cosine similarity give the exact same result.

## Contrastive learning

This is the idea behind most of what follows. You take pairs that belong together, pull them close, and push everything else apart. You don't have to collect wrong answers, because the other pairs in the batch do that job:

| | Text 1 | Text 2 | Text 3 |
|---|---|---|---|
| Image 1 | **match** | wrong | wrong |
| Image 2 | wrong | **match** | wrong |
| Image 3 | wrong | wrong | **match** |

Replace the images with customers and the texts with products and you have the table behind `in_batch_softmax_loss` in [2-1](2-1_two_tower.md).

## CLIP

[CLIP](https://arxiv.org/abs/2103.00020) trained an image model and a text model together on 400 million image-text pairs. After that, you can compare an image and a sentence directly.

You can think of the table above as a multiple-choice test. Each row asks which text belongs to a given image, each column asks the reverse, and the two losses are averaged. Our Two-Tower loss uses the row direction only. CLIP also multiplies the similarities by a scale (`1 / temperature`), starting at temperature 0.07 and learning the value from there.

## SigLIP

[SigLIP](https://arxiv.org/abs/2303.15343) turns that test into true-or-false questions. For every cell on its own, it asks whether the pair is a match.

| | CLIP | SigLIP |
|---|---|---|
| Function | softmax over a row or column | sigmoid per cell |
| Does one cell depend on the others? | Yes | No |
| Two correct answers in one row | Confusing | Fine |
| Batch size | Wants large batches | Performed clearly better below about 16,000 in the paper |
| Extra parameter | Scale | Scale and a bias |

Only N of the N × N cells are matches, so SigLIP starts its bias at -10, meaning "probably not a match" until training says otherwise.

Try this one on paper: suppose you have two pairs, where matches have similarity 1 and non-matches have similarity 0. CLIP with scale 1 gives `-log(e / (e + 1)) = 0.3133` for every row and column. What do you get with scale 10?

One trap to know about: even in a shared space, image vectors and text vectors tend to cluster into two separate groups—a phenomenon called the [modality gap](https://arxiv.org/abs/2203.02053). Text usually looks closer to other text than to images, so a list that mixes both can end up sorted by modality.

## Some models

| Model | Handles | License | Note |
|---|---|---|---|
| [CLIP ViT-B/32](https://huggingface.co/openai/clip-vit-base-patch32) | Images, English text | MIT repository. The model card puts deployed use out of scope | The standard baseline |
| [SigLIP 2 base](https://huggingface.co/google/siglip2-base-patch16-224) | Images, text in many languages | Apache 2.0 | Good second experiment |
| [DINOv3](https://huggingface.co/facebook/dinov3-vitb16-pretrain-lvd1689m) | Images only | Its own license | Strong visual similarity, no text search |
| [EmbeddingGemma 2](https://huggingface.co/google/embeddinggemma-2) | Text, images, video, and audio | Apache 2.0 | One space for everything |
| [jina-clip-v2](https://huggingface.co/jinaai/jina-clip-v2) | Images, long text, 89 languages | CC BY-NC 4.0 | No commercial use |

We checked these licenses on 2026-12-29. You can't compare vectors from different models, so switching models means recomputing every embedding.

## To talk about

- Two games have almost the same description, and one is far better. Which embedding notices?
- A store has great ID embeddings. Who or what would still benefit from content embeddings?
- Why does a larger batch help contrastive learning, and when could two rows be treated as "wrong answers" by mistake?
