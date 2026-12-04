import re

from selenium.webdriver.common.by import By

from pages.base_page import BasePage


class CheckoutPage(BasePage):
    # Step 1: your information
    FIRST_NAME = (By.ID, "first-name")
    LAST_NAME = (By.ID, "last-name")
    POSTAL_CODE = (By.ID, "postal-code")
    CONTINUE_BUTTON = (By.ID, "continue")
    ERROR = (By.CSS_SELECTOR, '[data-test="error"]')
    # Step 2: overview
    ITEM_PRICES = (By.CLASS_NAME, "inventory_item_price")
    ITEM_TOTAL = (By.CLASS_NAME, "summary_subtotal_label")
    FINISH_BUTTON = (By.ID, "finish")
    # Step 3: confirmation
    COMPLETE_HEADER = (By.CLASS_NAME, "complete-header")

    def fill_information(self, first_name, last_name, postal_code):
        self.type(self.FIRST_NAME, first_name)
        self.type(self.LAST_NAME, last_name)
        self.type(self.POSTAL_CODE, postal_code)
        self.click(self.CONTINUE_BUTTON)
        return self

    def error_message(self):
        return self.text_of(self.ERROR)

    def item_prices(self):
        return [float(el.text.replace("$", "")) for el in self.find_all(self.ITEM_PRICES)]

    def item_total(self):
        # "Item total: $39.98" -> 39.98
        return float(re.search(r"\$([\d.]+)", self.text_of(self.ITEM_TOTAL)).group(1))

    def finish(self):
        self.click(self.FINISH_BUTTON)
        return self

    def confirmation_text(self):
        return self.text_of(self.COMPLETE_HEADER)
