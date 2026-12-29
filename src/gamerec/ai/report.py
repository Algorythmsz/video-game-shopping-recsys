"""7-9: from the table of week 7 to a decision. Adopt, adopt with conditions, or hold."""

import random
from collections.abc import Mapping
from dataclasses import dataclass


@dataclass(frozen=True)
class Limits:
    """The limits from week 7. We set them before we saw any results."""

    min_gain: float  # the smallest gain in NDCG that's worth the extra work
    max_p95_seconds: float
    max_usd_per_1000: float


def verdict(row: Mapping[str, float], limits: Limits) -> tuple[str, str]:
    """Decide about one method from its row of comparison_table. Return (verdict, reason).

    Compare with the simpler method above it (vs_previous). If an agent beats the ranking but not the single
    call, we don't need the agent. Check in this order:
    - vs_previous_high < min_gain: ("hold", "gain_too_small"). Not worth it even in the best case.
    - vs_previous_low <= 0: ("hold", "not_proven"). Could be chance. We'd need more users.
    - usd_per_1000 above the limit: ("hold", "too_expensive")
    - p95_seconds above the limit: ("adopt_with_conditions", "compute_in_advance"). Too slow while the customer
      waits, but fine for a list made overnight.
    - vs_previous (the mean) < min_gain: ("adopt_with_conditions", "gain_uncertain")
    - otherwise ("adopt", "worth_it")
    """
    raise NotImplementedError  # TODO 7-9.1


def blind_sheet(
    texts: Mapping[str, Mapping[str, str]], seed: int = 0
) -> tuple[list[dict[str, str]], dict[str, dict[str, str]]]:
    """A grading sheet that hides which method wrote what.

    texts: method -> {user_id: what the grader reads}. Raise ValueError if the methods don't have the same users.

    - Sheet: one dict per user in ascending order: {"user_id", "A", "B", ...} with one letter per method.
      For every user shuffle the methods anew, starting from their order in texts, with one
      rng = random.Random(seed) for the whole sheet (rng.shuffle).
    - Key: user_id -> {"A": method, ...}. Don't look at it until you've graded.
    """
    raise NotImplementedError  # TODO 7-9.2
