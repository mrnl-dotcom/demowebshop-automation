from selenium.webdriver.common.by import By
from pages.base_page import BasePage


class CartValuesPage(BasePage):
    """Page Object para validacoes de valores no carrinho."""

    unit_price = (By.CSS_SELECTOR, ".product-unit-price")
    subtotal_price = (By.CSS_SELECTOR, ".product-subtotal")
    order_total = (By.CSS_SELECTOR, ".product-price.order-total")
    qty_input = (By.CSS_SELECTOR, ".qty-input")

    def get_unit_price(self):
        return self.get_text(self.unit_price)

    def get_subtotal(self):
        return self.get_text(self.subtotal_price)

    def get_order_total(self):
        return self.get_text(self.order_total)

    def get_quantity(self):
        element = self.wait.until(
            lambda driver: driver.find_element(*self.qty_input)
        )
        return int(element.get_attribute("value"))
