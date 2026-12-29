# 1-1: ALS

*Week 3, recommender side, about 5 hours. Code: `solve_factors` and `fit_als` in [`als.py`](../src/gamerec/als.py). Tests: `python scripts/course.py check 1-1`*

Picture a table with 95,000 users down the side and 26,000 products across the top. Fewer than 1 in 1,000 cells have a rating in them. Our job is to look at the empty cells and guess which ones the person would like.

The annoying part is that an empty cell doesn't tell us why it's empty. Maybe they don't care for the game, maybe they've never heard of it, maybe they own it and never wrote a review. So we don't try to predict stars. We ask an easier question, did this person like it, and take 4 and 5 stars as a yes. Everything else is unknown. This kind of data, with a yes but no clear no, is called implicit feedback.

We go through the idea first, then the formula, then the trick that makes it fast enough. There are no proofs here. If you want the full derivation, it's in [Hu, Koren and Volinsky, 2008](https://samuel-deng.github.io/math4ml_su24/project/Hu_et_al.pdf).

## Why ALS and not something else?

| | Good | Bad |
|---|---|---|
| "People who liked this also liked" (item similarity) | Easy to explain, nothing to train | Weak for products with few ratings |
| ALS (we start here) | Hard to beat, few settings, every step is exact | Only knows IDs |
| SGD on the ratings we have | Simple to write | Ignores the empty cells, so it never learns to rank |
| Two-Tower network | Can use descriptions, pictures and recent likes | Needs more data and more tuning |

It gives us something decent to put online in week 4, and it's a fair opponent for the neural network in week 5.

## The idea

Give every user u and every product i a vector of a few dozen numbers, x_u and y_i. The score is their dot product, x_u · y_i. Train the vectors so that the score is high where people liked something. Users who liked similar games end up with similar vectors, and then a game that one of them liked gets recommended to the other.

What about the empty cells? We don't throw them away. We say "probably not interested, but we're not sure":

| Symbol | Meaning | No like | Liked (r = 1) |
|---|---|---|---|
| p_ui | What we want to predict | 0 | 1 |
| c_ui | How much we trust that cell | 1 | 1 + alpha × r |

$$L = \sum_{u,i} c_{ui}\,(p_{ui} - x_u^\top y_i)^2 + \lambda\Big(\sum_u \lVert x_u\rVert^2 + \sum_i \lVert y_i\rVert^2\Big)$$

The sum goes over every single cell. If you only summed the liked ones, the model could make every score 1 and get an almost perfect loss without learning anything about ranking.

By the way, these vectors are embeddings. They're memorized per ID and only reflect who liked what. ALS has no clue what a game is about, and a new product without likes gets nothing useful. That's what we try to fix in week 5 with [Two-Tower](2-1_two_tower.md), and [embeddings](embeddings.md) explains the difference.

## Where the "alternating" comes from

Moving x and y at the same time is hard. But if you hold y still, each x_u becomes a separate weighted least-squares problem. Set the derivative to 0 and you can write down the answer:

$$x_u = (Y^\top C^u Y + \lambda I)^{-1}\, Y^\top C^u p_u$$

C^u is a diagonal matrix with user u's c_ui values. Then you hold x still and solve for y with the same formula, and go back and forth. Every step lands exactly on a minimum, so the loss can't go up, and there's no learning rate to fiddle with.

## Making it fast

If you compute that formula as written, you multiply all 26,000 products for every user. But c is 1 for every cell without a like, so you can split it:

$$Y^\top C^u Y = Y^\top Y + Y^\top (C^u - I)\, Y$$

The first part is the same for everybody, so you compute it once. The second part is zero except for the products u liked. With vectors of length f, one user now costs (number of likes) × f² + f³.

## Try it on paper first

Two products, vectors of length 1, y = (1, 2). The user liked only the first one. alpha = 1 and λ = 1.

- The liked cell has c = 2 and p = 1, which gives 2(1 - x)²
- The empty cell has c = 1 and p = 0, which gives (0 - 2x)²
- Regularization adds x²

Add them up, differentiate, and you get 7x = 2, so x = 2/7. If you forget the empty cell you get 2/3. The first test checks this exact value.

## Writing it

Start with `solve_factors`. Copy the formula with plain dense matrices first and get the tests to pass, then switch to the sparse version. This is most of the work, maybe three hours. The formula for y_i uses the same function, you just have to flip something before you pass it in.

`implicit_loss` is already written. Read it, because it's how you find out whether training works. Then write `fit_als`. If the loss goes up even once, something in `solve_factors` or in the order of the updates is wrong.

```bash
python scripts/train_als.py --reg 10 --alpha 10                   # validation period
python scripts/train_als.py --reg 10 --alpha 10 --like PRODUCT_ID # and the 10 products closest to one you know
```

The settings here are just a place to start. We choose them in [1-2](1-2_lists_for_everyone.md).

## Where it falls short

New customers and new products have no likes, so their vectors are 0 and so is every score. The API gives new customers the popular list.

Products with many likes get long vectors and show up everywhere. The model also doesn't see when a game was rated or what came before it, and anything below 4 stars is only used to not recommend it again.

And it can't see reasons. Two people who liked the same racing game look the same to it, even if one likes the driving and the other plays it with a friend. That's the gap we go after in week 6.

With careless settings ALS can do worse than the popular list. Well tuned, it's [reported to keep up with much newer models](https://arxiv.org/abs/2110.14037).

## If you're stuck

For `solve_factors`:

1. The stored cells of row u sit between `ratings.indptr[u]` and `ratings.indptr[u + 1]`. Column numbers are in `indices`, values in `data`.
2. Don't compute the inverse. Use `np.linalg.solve(A, b)`.
3. The right-hand side, YᵀCᵘp, only needs the liked products. Is the weight there c, or c - 1?

For `fit_als`:

1. If you transpose a CSR matrix you get a CSC matrix, and `indptr` means something else. You need `.tocsr()`.
2. Transpose once at the start, not in every iteration.

## Interview questions

- Why did you treat cells without a like as 0? What happens if you drop them?
- There are 2.4 billion cells. How does `implicit_loss` add them up without building the table?
- Why ALS and not SGD? When would you go the other way?
- What happens to the recommendations when you raise alpha?
