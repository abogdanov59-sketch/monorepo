import os

import pytest


def pytest_addoption(parser):
    parser.addoption(
        "--base-url",
        action="store",
        default=None,
        help="Base URL for Selenium tests",
    )


@pytest.fixture(scope="session")
def base_url(pytestconfig):
    value = pytestconfig.getoption("base_url") or os.environ.get("TARGET_URL")
    if value:
        return value
    return "http://localhost:8080"
