import os

import pytest


@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    """In GitHub Actions only: a test that reaches the stub of an unfinished exercise is skipped, not failed.

    On your own computer such a test fails, so that you see what is still missing.
    """
    outcome = yield
    if os.environ.get("COURSE_CI") and call.excinfo and call.excinfo.errisinstance(NotImplementedError):
        report = outcome.get_result()
        report.outcome = "skipped"
        report.longrepr = (str(item.path), item.location[1] or 0, "Skipped: needs an exercise that is not filled in yet")
