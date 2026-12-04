from selenium.webdriver.common.by import By

from pages.base_page import BasePage


class LoginPage(BasePage):
    USERNAME = (By.ID, "user-name")
    PASSWORD = (By.ID, "password")
    LOGIN_BUTTON = (By.ID, "login-button")
    ERROR = (By.CSS_SELECTOR, '[data-test="error"]')

    def open_page(self):
        self.go_to("/")
        return self

    def login(self, username, password):
        """Fill in the form and submit. Returns the product page (only valid if login succeeds)."""
        from pages.inventory_page import InventoryPage

        self.type(self.USERNAME, username)
        self.type(self.PASSWORD, password)
        self.click(self.LOGIN_BUTTON)
        return InventoryPage(self.driver, self.base_url)

    def error_message(self):
        return self.text_of(self.ERROR)
