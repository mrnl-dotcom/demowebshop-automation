from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC

from pages.base_page import BasePage


class ProductPage(BasePage):

    PRODUCT_URL = "https://demowebshop.tricentis.com/141-inch-laptop"

    add_to_cart_button = (By.CSS_SELECTOR, "input[value='Add to cart']")
    cart_quantity = (By.CLASS_NAME, "cart-qty")
    success_notification = (By.CSS_SELECTOR, ".bar-notification.success")

    def open(self):
        self.open_url(self.PRODUCT_URL)

    def add_to_cart(self):
        self.click(self.add_to_cart_button)

        self.wait.until(
            EC.visibility_of_element_located(self.success_notification)
        )
