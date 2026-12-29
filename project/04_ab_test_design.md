# A/B test design

**When:** week 6, before any AI result can influence it. **Length:** one page.

> **This test is planned, not run.** There are no real customers. The page shows how a shop would find out whether a new version is better. Never add results to it.

## 1. Decision and hypothesis

- **Decision:** [[If it works, the shop will ... If not, it will ...]]
- **Hypothesis:** [[Replacing A with B raises one metric by at least this much, because ...]]

## 2. Design

| Item | Choice |
|---|---|
| Who takes part | [[ ]] |
| Assignment | By customer, [[50:50]], so one person always sees the same version |
| One main metric, one value per customer | [[ ]] |
| Must not get worse | Response time, errors, returned products, [[ ]] |
| Smallest change worth acting on | [[amount, and the business reason]] |

## 3. Size and duration

    customers per group ≈ 16 × standard deviation² ÷ smallest change²

The rule of thumb assumes 5% significance and 80% power.

| Input | Value | Label |
|---|---|---|
| Standard deviation per customer | [[ ]] | [A] |
| Customers per group | [[ ]] | calculated |
| New participants a day | [[low / middle / high]] | [A] |
| Duration, in full weeks | [[ ]] | calculated |

> **Example with assumed inputs.** 5% of visitors buy. A share p has the variance p × (1 − p), here 0.0475. To see a rise from 5.0% to 5.5% we need 16 × 0.0475 ÷ 0.005² = 30,400 visitors per group. To see half that rise we need four times as many.

## 4. Fixed before the start

- **Stop early only if** [[something that must not get worse crosses its limit]]. Not because the result already looks good.
- **Check the split first.** If the group sizes differ more than chance allows, find the cause before reading any result.
- **We ship if:** [[ ]]
- **What our offline scores showed, and what they cannot show:** [[ ]]
