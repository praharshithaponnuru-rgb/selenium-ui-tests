"""Login tests, data-driven: every case comes from data/login_cases.json."""

import json
from pathlib import Path

import pytest

from pages.login_page import LoginPage

CASES = json.loads((Path(__file__).parent.parent / "data" / "login_cases.json").read_text())


@pytest.mark.parametrize("case", CASES, ids=[c["id"] for c in CASES])
def test_login(driver, base_url, case):
    login_page = LoginPage(driver, base_url).open_page()
    inventory = login_page.login(case["username"], case["password"])

    if case["expected_error"] is None:
        assert inventory.title() == "Products"
    else:
        assert case["expected_error"] in login_page.error_message()


@pytest.mark.smoke
def test_logout_returns_to_login_page(logged_in):
    login_page = logged_in.logout()
    assert login_page.is_visible(LoginPage.LOGIN_BUTTON)
