"""0-2: cut the data at two dates, the same for every user."""

import pandas as pd

# The dataset's own cut-off dates, in milliseconds (UTC).
VALID_START = 1628643414042  # 2021-08-11
TEST_START = 1658002729837  # 2022-07-16


def split_by_time(
    ratings: pd.DataFrame, valid_start: int = VALID_START, test_start: int = TEST_START
) -> tuple[pd.DataFrame, pd.DataFrame, pd.DataFrame]:
    """Return (train, valid, test).

    - train: timestamp_ms before valid_start
    - valid: from valid_start on, before test_start
    - test: from test_start on
    - Raise ValueError if valid_start isn't before test_start.
    """
    raise NotImplementedError  # TODO 0-2.1


def check_no_leakage(earlier: pd.DataFrame, later: pd.DataFrame) -> None:
    """Make sure every rating in earlier was written before every rating in later.

    - Raise ValueError if they overlap. The same millisecond is an overlap.
    - Also raise ValueError if one side is empty, because then we haven't checked anything.
    """
    raise NotImplementedError  # TODO 0-2.2
