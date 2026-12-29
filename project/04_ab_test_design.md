# A/B test plan

> We plan this test but don't run it, because we have no real customers. It shows how a shop would find out whether a new version is better. We write it in week 6, before we've seen any AI result that could influence it. No results on this page, ever.

## What it should decide

If it works, the shop will [[ ]]. If it doesn't, [[ ]].

We expect that replacing [[A]] with [[B]] raises [[one metric]] by at least [[amount]], because [[ ]].

## The setup

| | Choice |
|---|---|
| Who takes part | [[ ]] |
| How we split | By customer, [[50:50]], so one person always sees the same version |
| One main metric, one value per customer | [[ ]] |
| Must not get worse | Response time, errors, returned products, [[ ]] |
| Smallest change worth acting on | [[amount, and the business reason]] |

## How many people, and how long

    customers per group ≈ 16 × standard deviation² ÷ smallest change²

That's a rule of thumb for 5% significance and 80% power.

| Input | Value | Where it comes from |
|---|---|---|
| Standard deviation per customer | [[ ]] | assumed |
| Customers per group | [[ ]] | calculated |
| New participants a day | [[low / middle / high]] | assumed |
| Duration, in full weeks | [[ ]] | calculated |

> An example with assumed inputs: 5% of visitors buy. A share p has the variance p × (1 − p), here 0.0475. To see a rise from 5.0% to 5.5% we need 16 × 0.0475 ÷ 0.005² = 30,400 visitors per group. To see half that rise we need four times as many.

## Rules we fix before the start

We only stop early if [[something that must not get worse crosses its limit]]. A result that already looks good is no reason to stop.

First we check the split. If the group sizes differ more than chance allows, we find out why before we read any result.

We ship if [[ ]].

What our offline scores showed, and what they can't tell us: [[ ]]
