# 1-1: ALS

*Week 3, recommender side, about 5 hours. Code: `solve_factors` and `fit_als` in [`als.py`](../src/gamerec/als.py). Tests: `python scripts/course.py check 1-1`*

Picture a table with 95,000 users down the side and 26,000 products across the top. Fewer than 1 in 1,000 cells have a rating in them. Our job is to look at the empty cells and guess which ones the person would like.

The tricky part is that an empty cell doesn't tell us why it's empty. Maybe the user doesn't care for the game, maybe they've never heard of it, or maybe they own it and never wrote a review. So we don't try to predict star ratings. Instead, we ask an easier question—did this person like it?—and treat 4- and 5-star ratings as a yes. Everything else is unknown. Data with positive signals but no explicit negative ones is called implicit feedback.

We'll go through the intuition first, then the formula, and then the trick that makes it fast enough. No proofs here—if you want the full derivation, see [Hu, Koren, and Volinsky, 2008](https://samuel-deng.github.io/math4ml_su24/project/Hu_et_al.pdf).

## Why ALS and not something else?

| | Good | Bad |
|---|---|---|
| "People who liked this also liked" (item similarity) | Easy to explain, nothing to train | Weak for products with few ratings |
| ALS (we start here) | Hard to beat, few settings, every step is exact | Only knows IDs |
| SGD on the ratings we have | Simple to write | Ignores the empty cells, so it never learns to rank |
| Two-Tower network | Can use descriptions, images, and recent likes | Needs more data and more tuning |

It gives us a solid model to deploy in week 4, and it's a strong opponent for the neural network in week 5.

## The idea

Assign every user u and every product i a vector of a few dozen numbers, x_u and y_i. The score is their dot product, x_u · y_i. We train the vectors so that the score is high where people liked a product. Users who liked similar games end up with similar vectors, so a game one of them liked gets recommended to the other.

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

Start with `solve_factors`. Copy the formula with plain dense matrices first and get the tests passing, then switch to the sparse version. This is most of the work—maybe three hours. The formula for y_i uses the same function; you just have to flip something before passing it in.

`implicit_loss` is already written. Read it, since it's how you verify that training works. Then write `fit_als`. If the loss goes up even once, something in `solve_factors` or in the order of updates is wrong.

```bash
python scripts/train_als.py --reg 10 --alpha 10                   # validation period
python scripts/train_als.py --reg 10 --alpha 10 --like PRODUCT_ID # and the 10 products closest to one you know
```

These settings are just a starting point. We tune them in [1-2](1-2_lists_for_everyone.md).

## Where it falls short

New customers and new products have no likes, so their vectors are 0 and so is every score. The API falls back to the popular list for new customers.

Products with many likes get long vectors and show up everywhere. The model also doesn't see when a game was rated or in what order, and anything below 4 stars is only used to avoid recommending it again.

And it can't see reasons. Two people who liked the same racing game look identical to ALS, even if one loves the driving mechanics and the other only plays it for co-op with a friend. That's the gap we go after in week 6.

With careless settings, ALS can perform worse than the popular list. Well tuned, it's [reported to keep up with much newer models](https://arxiv.org/abs/2110.14037).

## If you're stuck

For `solve_factors`:

1. The stored cells of row u sit between `ratings.indptr[u]` and `ratings.indptr[u + 1]`. Column indices are in `indices`, and values are in `data`.
2. Don't compute the matrix inverse directly. Use `np.linalg.solve(A, b)`.
3. The right-hand side, YᵀCᵘp, only needs the liked products. Is the weight there c, or c - 1?

For `fit_als`:

1. Transposing a CSR matrix produces a CSC matrix, where `indptr` means something different. You need `.tocsr()`.
2. Transpose once at the start, not on every iteration.

## Interview questions

- Why did you treat cells without a like as 0? What happens if you drop them?
- There are 2.4 billion cells. How does `implicit_loss` add them up without building the table?
- Why ALS and not SGD? When would you go the other way?
- What happens to the recommendations when you raise alpha?
