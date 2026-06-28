import time
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import Select
from pages.base_page import BasePage


class ShoppingCartPage(BasePage):

    CART_URL = "https://demowebshop.tricentis.com/cart"

    product_row = (By.CSS_SELECTOR, ".cart-item-row")
    remove_checkbox = (By.CSS_SELECTOR, "input[name='removefromcart']")
    update_cart_button = (By.CSS_SELECTOR, "input[name='updatecart']")
    empty_cart_message = (By.CLASS_NAME, "order-summary-content")

    # Calcular frete
    country_select = (By.ID, "CountryId")
    zip_code_input = (By.ID, "ZipPostalCode")
    estimate_shipping_button = (By.CSS_SELECTOR, "input[name='estimateshipping']")
    shipping_options = (By.CSS_SELECTOR, ".shipping-results")

    def open_cart(self):
        self.open_url(self.CART_URL)

    def has_product_in_cart(self):
        return len(self.driver.find_elements(*self.product_row)) > 0

    def remove_all_products(self):
        products = self.driver.find_elements(*self.remove_checkbox)

        for product in products:
            product.click()

        self.click(self.update_cart_button)

        self.wait.until(
            EC.invisibility_of_element_located(self.product_row)
        )

    def is_cart_empty(self):
        text = self.get_text(self.empty_cart_message)
        return "Your Shopping Cart is empty!" in text

    def clear_cart(self):
        self.open_cart()

        remove_items = self.driver.find_elements(*self.remove_checkbox)

        if len(remove_items) > 0:
            for item in remove_items:
                item.click()

            self.click(self.update_cart_button)

            self.wait.until(
                EC.invisibility_of_element_located(self.product_row)
            )

    # Calcular frete

    def select_country(self, country):
        country_element = self.wait.until(
            lambda driver: driver.find_element(*self.country_select)
        )
        Select(country_element).select_by_visible_text(country)

    def fill_zip_code(self, zip_code):
        self.write(self.zip_code_input, zip_code)

    def estimate_shipping(self):
        self.click(self.estimate_shipping_button)

    def has_shipping_options(self):
        return self.is_visible(self.shipping_options)
