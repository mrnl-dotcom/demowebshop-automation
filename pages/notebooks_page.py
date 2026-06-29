from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from pages.base_page import BasePage


class NotebooksPage(BasePage):

    NOTEBOOKS_URL = "https://demowebshop.tricentis.com/notebooks"

    computers_link = (By.LINK_TEXT, "Computers")
    notebooks_link = (By.LINK_TEXT, "Notebooks")
    product_laptop = (By.CSS_SELECTOR, 'a[href="/141-inch-laptop"]')
    add_to_compare_button = (By.CSS_SELECTOR, ".button-2.add-to-compare-list-button")
    add_to_cart_button = (By.ID, "add-to-cart-button-31")
    product_price = (By.CSS_SELECTOR, ".price-value-31")
    cart_link = (By.CSS_SELECTOR, ".cart-label")
    success_notification = (By.CSS_SELECTOR, ".bar-notification.success")
    compare_link = (By.CSS_SELECTOR, ".bar-notification a")

    def navigate_to_laptop(self):
        """Navega: Computers > Notebooks > 14.1-inch Laptop."""
        self.click(self.computers_link)
        self.click(self.notebooks_link)
        self.click(self.product_laptop)

    def get_product_price(self):
        return self.get_text(self.product_price)

    def add_to_compare_list(self):
        self.click(self.add_to_compare_button)

        self.wait.until(
            EC.visibility_of_element_located(self.success_notification)
        )

    def click_compare_link(self):
        """Clica no link da notificacao para ir a pagina de comparacao."""
        self.wait.until(
            EC.visibility_of_element_located(self.success_notification)
        )
        self.click(self.compare_link)

    def add_to_cart(self):
        self.click(self.add_to_cart_button)

        self.wait.until(
            EC.visibility_of_element_located(self.success_notification)
        )

    def go_to_cart(self):
        self.click(self.cart_link)
