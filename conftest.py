"""Shared pytest setup: the browser, the site address, and a screenshot on every failure."""

import os
from pathlib import Path

import pytest
from selenium import webdriver

from pages.login_page import LoginPage

BASE_URL = os.getenv("BASE_URL", "https://www.saucedemo.com")
# Headless (no visible window) by default; run with HEADLESS=0 to watch the browser.
HEADLESS = os.getenv("HEADLESS", "1").strip() != "0"


@pytest.fixture
def base_url():
    return BASE_URL


@pytest.fixture
def driver():
    """A fresh Chrome browser for every test, closed again afterwards."""
    options = webdriver.ChromeOptions()
    if HEADLESS:
        options.add_argument("--headless=new")
    options.add_argument("--window-size=1920,1080")
    # Chrome's "password found in a data breach" pop-up would block the page
    # after logging in with the public demo password, so switch it off.
    options.add_argument("--disable-features=PasswordLeakDetection")
    options.add_experimental_option(
        "prefs",
        {
            "credentials_enable_service": False,
            "profile.password_manager_enabled": False,
            "profile.password_manager_leak_detection": False,
        },
    )
    browser = webdriver.Chrome(options=options)
    yield browser
    browser.quit()


@pytest.fixture
def logged_in(driver, base_url):
    """Log in as the standard user and return the product page."""
    return LoginPage(driver, base_url).open_page().login("standard_user", "secret_sauce")


@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    """When a test fails, save a screenshot and attach it to the HTML report."""
    outcome = yield
    report = outcome.get_result()
    if report.when != "call" or not report.failed:
        return
    browser = item.funcargs.get("driver")
    if browser is None:
        return

    Path("screenshots").mkdir(exist_ok=True)
    browser.save_screenshot(f"screenshots/{item.name}.png")

    html_plugin = item.config.pluginmanager.getplugin("html")
    if html_plugin is not None:
        extras = getattr(report, "extras", [])
        extras.append(html_plugin.extras.image(browser.get_screenshot_as_base64(), "Screenshot"))
        report.extras = extras
