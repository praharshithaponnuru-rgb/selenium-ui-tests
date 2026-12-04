from selenium.webdriver.common.by import By

from pages.base_page import BasePage


class CartPage(BasePage):
    CART_ITEMS = (By.CLASS_NAME, "cart_item")
    ITEM_NAMES = (By.CLASS_NAME, "inventory_item_name")
    CHECKOUT_BUTTON = (By.ID, "checkout")

    def item_names(self):
        if not self.is_visible(self.CART_ITEMS):
            return []
        return [el.text for el in self.find_all(self.ITEM_NAMES)]

    def checkout(self):
        from pages.checkout_page import CheckoutPage

        self.click(self.CHECKOUT_BUTTON)
        return CheckoutPage(self.driver, self.base_url)
