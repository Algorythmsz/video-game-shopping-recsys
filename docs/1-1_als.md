# Exercise 1-1. ALS matrix factorization (about 5 hours)

**What you write:** `solve_factors` and `fit_als` in `src/gamerec/als.py`  
**What it needs first:** Nothing.  
**Check:** `pytest tests/test_als.py`

## The problem

In a table of about 95,000 users by 26,000 products, fewer than 1 in 1,000 cells contain a rating. Among the empty cells, we need to find the ones each user would like.

But an empty cell is ambiguous. The user may not care for the game, may never have heard of it, or may own it and not have written a review. So we do not predict the number of stars. We ask a simpler question, “did this person like it?”, and treat 4 and 5 stars as yes. Data with yes and unknown, but without a clear no, is called implicit feedback.

## Options

| Model | Strength | Weakness |
|---|---|---|
| "Customers who liked this also liked" (item similarity) | Easy to explain, no training | Weak for products with few ratings |
| **ALS** | Strong baseline, few settings, exact steps | Knows only IDs |
| SGD on observed ratings only | Simple to write | Ignores the empty cells, so it learns no ranking |
| Two-Tower network | Takes descriptions, pictures and recent likes | More data and more tuning |

**Why ALS first?** It is the fair opponent for the neural network in week 5, and it gives the service something good to serve in week 4.

## The idea

Represent each user u and each product i as a vector of a few dozen numbers, x_u and y_i, and use the dot product x_u · y_i as the preference score. Users who liked similar games end up with similar vectors, so a game liked by one is recommended to the other.

Empty cells are not thrown away. They go in as "preference 0, but with low confidence".

| Symbol | Meaning | No like | Liked (r = 1) |
|---|---|---|---|
| p_ui | The preference to predict | 0 | 1 |
| c_ui | How much we trust that cell | 1 | 1 + alpha × r |

$$L = \sum_{u,i} c_{ui}\,(p_{ui} - x_u^\top y_i)^2 + \lambda\Big(\sum_u \lVert x_u\rVert^2 + \sum_i \lVert y_i\rVert^2\Big)$$

The sum runs over **every** cell. If you summed only the liked cells, vectors that make every score 1 would be a nearly perfect answer, and the model would learn no ranking.

These vectors are **embeddings**. An embedding turns something into a list of numbers so that similar things sit close together. ALS embeddings are values memorized separately for each ID, based only on who liked what. So ALS knows nothing about what a game is about, and cannot give a useful vector to a new product without likes. In week 5 the [Two-Tower model](2-1_two_tower.md) fills this gap with vectors made from descriptions and pictures. [Embeddings explained](embeddings.md) shows the difference.

## Why alternate

Moving x and y together is a hard problem. With y fixed, it becomes a separate weighted least-squares problem for each x_u. Set the derivative to 0 and the answer comes out directly.

$$x_u = (Y^\top C^u Y + \lambda I)^{-1}\, Y^\top C^u p_u$$

C^u is a matrix with user u's c_ui values on the diagonal. Next, fix x and solve for y with the same formula. Each step moves to an exact minimum, so the loss never goes up. There is no learning rate to tune.

## The trick that makes it fast

Computed literally, the formula multiplies all 26,000 products for every user. Since c = 1 for cells without a like, we can split it.

$$Y^\top C^u Y = Y^\top Y + Y^\top (C^u - I)\, Y$$

The first term is the same for every user, so compute it once. The second term is nonzero only for the products u liked. With vectors of length f, one user costs (number of likes) × f² + f³.

(Source: [Hu, Koren, Volinsky 2008](https://samuel-deng.github.io/math4ml_su24/project/Hu_et_al.pdf))

## From formula to function

| Formula | Function |
|---|---|
| The formula for x_u | `solve_factors(ratings, fixed=Y, ...)` |
| The formula for y_i | The same `solve_factors`. What do you need to flip before passing it in? |
| L | `implicit_loss`, already written |
| Alternating | `fit_als` |

## Work one out by hand

There are two products and vectors of length 1, with y = (1, 2). The user liked only the first one. alpha = 1 and λ = 1.

- Liked cell: c = 2 and p = 1, so 2(1 - x)²
- Empty cell: c = 1 and p = 0, so (0 - 2x)²
- Regularization: x²

Add them up and differentiate to get 7x = 2, so x = 2/7. If you forget the empty cell, you get 2/3. The first test checks exactly this value.

## Steps

1. Solve the example above on paper. (30 minutes)
2. Write `solve_factors`. First copy the formula directly with dense matrices and pass the tests, then switch to a sparse version. (3 hours)
3. Read `implicit_loss`. It is finished, and it is your alarm: it shows whether training works. (30 minutes)
4. Write `fit_als`. If the loss goes up even once, `solve_factors` or the order of the updates is wrong. (1 hour)

## Hints (one at a time, when stuck)

`solve_factors`

1. The stored cells of row u sit between `ratings.indptr[u]` and `ratings.indptr[u + 1]`. Column numbers are in `indices` and values are in `data`.
2. Don't compute the inverse. Use `np.linalg.solve(A, b)`.
3. The right-hand side, YᵀCᵘp, only needs the liked products. Is the weight there c, or c - 1?

`fit_als`

1. Transposing a CSR matrix gives a CSC matrix. The meaning of `indptr` changes, so you need `.tocsr()`.
2. Transpose once at the start, not in every iteration.

## Run it on the data

```bash
python scripts/train_als.py --reg 10 --alpha 10                  # validation period
python scripts/train_als.py --reg 10 --alpha 10 --like PRODUCT_ID # and the 10 products closest to one you know
```

The default settings are starting values, not tuned ones. Choose them in [exercise 1-2](1-2_lists_for_everyone.md).

## When it does not work well

- **New customers and new products:** Without likes the vector is 0, so every score is 0 too. The API answers new customers with popular products.
- **Popularity bias:** Products with many likes get large vectors and are recommended everywhere.
- **Order and context:** It does not see when a game was rated or what came before it.
- **Reasons:** Two people who liked the same racing game look alike, even if one liked the driving and the other liked playing with a friend. This is the gap the taste text tries to close in week 6.
- **Dislikes:** Ratings below 4 stars are only used to avoid recommending the product again.
- **Sensitive to settings:** With careless reg and alpha it can do worse than popularity. On the other hand, a well-tuned ALS is [reported to be highly competitive with newer models](https://arxiv.org/abs/2110.14037), which makes it a good baseline.

## Interview questions

- Why did you treat cells without a like as 0? What goes wrong if you drop them?
- There are 2.4 billion cells. How does `implicit_loss` add them all up without building the table?
- Why ALS instead of SGD? When would SGD be the better choice?
- How do the recommendations change when you increase alpha?
