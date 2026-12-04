"""Security checks: pages behind the login must not open for someone who isn't logged in."""

import pytest

from pages.base_page import BasePage
from pages.login_page import LoginPage


@pytest.mark.parametrize("protected_path", ["/inventory.html", "/cart.html", "/checkout-step-one.html"])
def test_protected_page_needs_login(driver, base_url, protected_path):
    BasePage(driver, base_url).go_to(protected_path)

    login_page = LoginPage(driver, base_url)
    assert login_page.is_visible(LoginPage.LOGIN_BUTTON), "Expected to be sent back to the login page"
    assert "when you are logged in" in login_page.error_message()


def test_protected_page_closed_again_after_logout(logged_in, driver, base_url):
    logged_in.logout()
    BasePage(driver, base_url).go_to("/inventory.html")

    login_page = LoginPage(driver, base_url)
    assert "when you are logged in" in login_page.error_message()
