# Embeddings, from IDs to CLIP

*About 30 minutes to read. The first half goes with week 3, the rest with week 5.*

Embeddings show up in almost every part of this project, and the same word covers rather different things. So here's an overview: what they are, which kinds we use where, and how CLIP and SigLIP work. We skip the details of how a transformer turns words into vectors.

An embedding turns a thing into a list of numbers, so that similar things end up close together. The question is what "similar" means, and that depends on what the numbers were learned from.

## Two kinds

| | ID embedding (ALS, Two-Tower with IDs) | Content embedding (text model, CLIP) |
|---|---|---|
| Learned from | who liked what | words or pictures |
| Close together means | the same people liked both | the content is similar |
| A game that came out today | no likes, so its vector is useless | works as soon as there's a description |
| Doesn't see | why two products are similar | quality, popularity, personal taste |

Take a racing wheel and a racing game. In ID space they're close, because the same people buy both. In content space they're further apart, one is a device and the other is software. Neither is wrong, and many shops use both.

## Where we use them

| Week | Embedding | Something to try |
|---|---|---|
| 3 | ALS vectors | `python scripts/train_als.py --like PRODUCT_ID` prints the 10 closest products |
| 3 | Text vectors of descriptions, [7-1](ai_7-1_text_embeddings.md) | Look up the same product. Which list is better, and for what? |
| 5 | Two-Tower, [2-1](2-1_two_tower.md) | Compare IDs only with IDs plus text, on products nobody had rated |
| 5 | CLIP vectors of pictures, [2-9](2-9_images.md) | Find pictures with words |
| 5, 6 | Text vectors for review search and for the taste text | Compare with keyword search on ten questions |

## Dot product or cosine?

The dot product gets bigger when a vector gets longer. In ALS, popular products have long vectors, so the dot product mixes "fits you" with "is popular". Cosine only looks at the direction. Two-Tower and the text models scale every vector to length 1, and then it makes no difference which one you use.

## Contrastive learning

This is the idea behind most of what follows. You take pairs that belong together, pull them close, and push everything else apart. You don't have to collect wrong answers, because the other pairs in the batch do that job:

| | Text 1 | Text 2 | Text 3 |
|---|---|---|---|
| Image 1 | **match** | wrong | wrong |
| Image 2 | wrong | **match** | wrong |
| Image 3 | wrong | wrong | **match** |

Replace the images with customers and the texts with products and you have the table behind `in_batch_softmax_loss` in [2-1](2-1_two_tower.md).

## CLIP

[CLIP](https://arxiv.org/abs/2103.00020) trained an image model and a text model together on 400 million image-text pairs. After that you can compare a picture and a sentence directly.

You can read the table above as a multiple-choice test. Each row asks which of these texts belongs to this image, each column asks it the other way round, and the two losses are averaged. Our Two-Tower loss is the row direction only. CLIP also multiplies the similarities by a scale, which is `1 / temperature`. It starts at temperature 0.07 and learns the value from there.

## SigLIP

[SigLIP](https://arxiv.org/abs/2303.15343) turns it into true or false. For every cell on its own it asks whether this is a match.

| | CLIP | SigLIP |
|---|---|---|
| Function | softmax over a row or column | sigmoid per cell |
| Does one cell depend on the others? | Yes | No |
| Two correct answers in one row | Confusing | Fine |
| Batch size | Wants large batches | Did clearly better below about 16,000 in the paper |
| Extra parameter | Scale | Scale and a bias |

Only N of the N × N cells are matches, so SigLIP starts its bias at -10, which means "probably not a match" until training says otherwise.

Here's one to do on paper. Two pairs, matches have similarity 1 and everything else 0. CLIP with scale 1 gives `-log(e / (e + 1)) = 0.3133` for every row and column. What do you get with scale 10?

One trap to know about: even in a shared space, image vectors and text vectors tend to form two separate groups. It's called the [modality gap](https://arxiv.org/abs/2203.02053). Text usually looks closer to other text than to pictures, so a list that mixes both can end up sorted by type.

## Some models

| Model | Handles | License | Note |
|---|---|---|---|
| [CLIP ViT-B/32](https://huggingface.co/openai/clip-vit-base-patch32) | Images, English text | MIT repository. The model card puts deployed use out of scope | What everybody compares with |
| [SigLIP 2 base](https://huggingface.co/google/siglip2-base-patch16-224) | Images, text in many languages | Apache 2.0 | Good second experiment |
| [DINOv3](https://huggingface.co/facebook/dinov3-vitb16-pretrain-lvd1689m) | Images only | Its own license | Good at looks, no text search |
| [EmbeddingGemma 2](https://huggingface.co/google/embeddinggemma-2) | Text, images, video and audio | Apache 2.0 | One space for everything |
| [jina-clip-v2](https://huggingface.co/jinaai/jina-clip-v2) | Images, long text, 89 languages | CC BY-NC 4.0 | No commercial use |

We checked the licenses on 2026-12-29. You can't compare vectors from different models, so if you switch models you have to compute all of them again.

## To talk about

- Two games have almost the same description, and one is far better. Which embedding notices?
- A shop has great ID vectors. Who or what would still gain from content vectors?
- Why does a bigger batch help contrastive learning, and when could two rows be "wrong answers" by mistake?
