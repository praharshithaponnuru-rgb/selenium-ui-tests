"""Actions every page needs. Each helper waits for the element first, so tests never use sleep()."""
import os
import time

from selenium.common.exceptions import TimeoutException
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

# Optional pause in seconds after each action, so you can watch the browser.
# 0 by default, so normal runs and GitHub Actions stay fast.
SLOW_MO = float(os.getenv("SLOW_MO", "0"))

class BasePage:
    def __init__(self, driver, base_url, timeout=10):
        self.driver = driver
        self.base_url = base_url
        self.wait = WebDriverWait(driver, timeout)
    
    def _slow_down(self):
        if SLOW_MO:
            time.sleep(SLOW_MO)

    def go_to(self, path=""):
        self.driver.get(self.base_url + path)

    def find(self, locator):
        return self.wait.until(EC.visibility_of_element_located(locator))

    def find_all(self, locator):
        return self.wait.until(EC.visibility_of_all_elements_located(locator))

    def click(self, locator):
        self.wait.until(EC.element_to_be_clickable(locator)).click()
        self._slow_down()

    def type(self, locator, text):
        field = self.find(locator)
        field.clear()
        field.send_keys(text)
        self._slow_down()

    def text_of(self, locator):
        return self.find(locator).text

    def is_visible(self, locator, timeout=2):
        try:
            WebDriverWait(self.driver, timeout).until(EC.visibility_of_element_located(locator))
            return True
        except TimeoutException:
            return False
