# Selenium UI Testing Portfolio

Automated end-to-end UI tests written in Python (`selenium` + `pytest`) for the [Sauce Demo](https://www.saucedemo.com) practice web shop, built with the **Page Object Model**, data-driven test cases, a self-contained HTML report with screenshots of failures, and a GitHub Actions CI pipeline that runs the full suite in headless Chrome on every push.

[![Run UI Tests](https://github.com/praharshithaponnuru-rgb/selenium-ui-tests/actions/workflows/ui-tests.yml/badge.svg)](https://github.com/praharshithaponnuru-rgb/selenium-ui-tests/actions/workflows/ui-tests.yml)

---

## What this project demonstrates

- **Page Object Model**: each page (login, products, cart, checkout) is a class that holds its locators and actions, so a change to the site is fixed in one place, not in every test
- **Explicit waits** (`WebDriverWait`) in one shared base page, with no `sleep()` anywhere
- **Data-driven testing**: the login cases live in `data/login_cases.json`, so a new case is a new JSON entry, not new code
- **pytest parametrization** for sorting and checkout form validation
- **Positive and negative tests**: successful login and purchase, plus locked-out users, wrong passwords and missing form fields
- **Access-control checks**: protected pages must send a user who is not logged in back to the login page, including after logout
- **Fixtures** for the browser and for a logged-in session
- **Screenshot on failure**, attached to the HTML report (`pytest-html`)
- A working **CI/CD pipeline** (GitHub Actions) that runs everything in headless Chrome and uploads the report

---

## Test coverage

| Area | File | Tests |
| --- | --- | --- |
| Login (6 cases from JSON) and logout | `tests/test_login.py` | 7 |
| Access control without login | `tests/test_access_control.py` | 4 |
| Product list, sorting, cart badge, cart contents | `tests/test_inventory.py` | 7 |
| End-to-end purchase, price total, form validation | `tests/test_checkout.py` | 5 |

---

## Project structure

```
.
├── conftest.py                 # browser fixture, logged-in fixture, screenshot on failure
├── pytest.ini                  # test settings and HTML report options
├── requirements.txt
├── data/
│   └── login_cases.json        # data-driven login test cases
├── pages/                      # Page Object Model
│   ├── base_page.py            # shared waits and actions
│   ├── login_page.py
│   ├── inventory_page.py
│   ├── cart_page.py
│   └── checkout_page.py
├── tests/
│   ├── test_login.py
│   ├── test_access_control.py
│   ├── test_inventory.py
│   └── test_checkout.py
└── .github/workflows/
    └── ui-tests.yml            # CI pipeline definition
```

---

## Running the tests locally

1. Install Google Chrome, then the Python dependencies:
   ```bash
   pip install -r requirements.txt
   ```

2. Run the whole suite (headless by default):
   ```bash
   pytest
   ```

3. Watch the browser while the tests run:
   ```bash
   HEADLESS=0 pytest                  # macOS / Linux
   $env:HEADLESS="0"; pytest          # Windows PowerShell
   ```

4. Run only the quick smoke tests:
   ```bash
   pytest -m smoke
   ```

5. Open `report.html` in a browser to see the results. Screenshots of failed tests are in `screenshots/` and inside the report.

The site's login details (`standard_user` / `secret_sauce`) are public demo credentials published on the Sauce Demo login page, so they are kept in the test data.

---

## Continuous Integration

Every push to `main` and every pull request triggers [`.github/workflows/ui-tests.yml`](.github/workflows/ui-tests.yml), which:

1. Checks out the code on a fresh Ubuntu runner
2. Sets up Python 3.12
3. Installs the dependencies
4. Runs the full suite in headless Chrome
5. Uploads the HTML report and any failure screenshots as a downloadable artifact

Check the [Actions tab](https://github.com/praharshithaponnuru-rgb/selenium-ui-tests/actions) to see the latest run.
