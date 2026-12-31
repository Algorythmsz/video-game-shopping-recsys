# 7-12: Price and console filters

*Week 7, AI side, about 2 hours. Code: `platforms_in`, `check_product`, and `filter_products` in [`filters.py`](../src/gamerec/ai/filters.py). Tests: `python scripts/course.py check 7-12`*

"Under $30" is either true or false. An LLM gets that right most of the time, and the one time it slips up, someone ends up with a $45 game in their cart. An `if` statement in Python gets it right every time and costs nothing.

The LLM still has a job to do here: it parses "around thirty bucks, for my Switch" into `max_price: 30, platforms: ["Switch"]`, and our code takes over from there. `tighten`, which is already implemented, preserves constraints for the entire request so the LLM can't quietly drop one when nothing matches.

The filter returns one of three statuses:

| Product | Condition: at most $30, Nintendo Switch | Result |
|---|---|---|
| $30.00, Switch | Both conditions met (the upper limit is inclusive) | ok |
| $35, console unknown | Price definitely exceeds the limit | fails |
| No price, Switch | Can't tell whether price fits | unknown |

We don't show the unknown items, but we count them so the assistant can tell the customer, "2 more have no listed price."

## What we decided

| Question | Options | Ours, and why |
|---|---|---|
| Who parses the request | Regex/rules, or the LLM | The LLM. People phrase constraints in too many ways |
| Who enforces the limit | The LLM, or code | Code, because constraints must hold every time |
| Unknown price | Treat as matching, hide silently, or return a third status | A third status. Treating it as matching breaks a promise, and hiding it conceals missing data |
| "Xbox" | Ask a follow-up, pick one console, or include all current Xbox consoles | All current Xbox consoles. Better to return one extra option than none |

## What to do

Expect about an hour and a half for the functions. Then check the real dataset to count how many products have a price and how many have a console, and write both numbers down. If most products lack a price, the price filter won't be very useful.

Note that prices are from 2023 (as the UI discloses) and may belong to a different edition of the same product. Also, a Switch controller will pass the console filter since the filter doesn't distinguish games from accessories.

## If you're stuck

1. Build a single regex of all platform names—longest first—wrapped in `\b` boundaries. `re.findall` never matches the same slice of text twice.
2. `if conditions.max_price` is wrong for 0. Compare with `is not None`.
3. A definite "fails" overrides "unknown," so don't return "unknown" too early.

## Interview questions

- Which parts of a request belong to the LLM, and which to code?
- What do you do with missing values in a filter, and who should decide that?
