from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import Select

from pages.base_page import BasePage


class InventoryPage(BasePage):
    TITLE = (By.CLASS_NAME, "title")
    ITEMS = (By.CLASS_NAME, "inventory_item")
    ITEM_NAMES = (By.CLASS_NAME, "inventory_item_name")
    ITEM_PRICES = (By.CLASS_NAME, "inventory_item_price")
    SORT_DROPDOWN = (By.CLASS_NAME, "product_sort_container")
    CART_BADGE = (By.CLASS_NAME, "shopping_cart_badge")
    CART_LINK = (By.CLASS_NAME, "shopping_cart_link")
    MENU_BUTTON = (By.ID, "react-burger-menu-btn")
    LOGOUT_LINK = (By.ID, "logout_sidebar_link")

    def title(self):
        return self.text_of(self.TITLE)

    def item_count(self):
        return len(self.find_all(self.ITEMS))

    def item_names(self):
        return [el.text for el in self.find_all(self.ITEM_NAMES)]

    def item_prices(self):
        # "$29.99" -> 29.99
        return [float(el.text.replace("$", "")) for el in self.find_all(self.ITEM_PRICES)]

    def sort_by(self, option_value):
        """option_value: 'az', 'za', 'lohi' (price low to high) or 'hilo'."""
        Select(self.find(self.SORT_DROPDOWN)).select_by_value(option_value)

    def add_to_cart(self, product_id):
        """product_id is the product name as the site writes it in button ids, e.g. 'sauce-labs-backpack'."""
        self.click((By.ID, f"add-to-cart-{product_id}"))

    def remove_from_cart(self, product_id):
        self.click((By.ID, f"remove-{product_id}"))

    def cart_count(self):
        """Number on the cart icon; 0 when the badge is not shown."""
        if not self.is_visible(self.CART_BADGE, timeout=1):
            return 0
        return int(self.text_of(self.CART_BADGE))

    def open_cart(self):
        from pages.cart_page import CartPage

        self.click(self.CART_LINK)
        return CartPage(self.driver, self.base_url)

    def logout(self):
        from pages.login_page import LoginPage

        self.click(self.MENU_BUTTON)
        self.click(self.LOGOUT_LINK)
        return LoginPage(self.driver, self.base_url)
