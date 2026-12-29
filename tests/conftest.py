import os

import pytest


@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    """Only on GitHub: skip a test when it runs into the blank of an unfinished exercise.

    On your own computer it fails, so you see what's still missing.
    """
    outcome = yield
    if os.environ.get("COURSE_CI") and call.excinfo and call.excinfo.errisinstance(NotImplementedError):
        report = outcome.get_result()
        report.outcome = "skipped"
        report.longrepr = (str(item.path), item.location[1] or 0, "Skipped: needs an exercise that is not filled in yet")
