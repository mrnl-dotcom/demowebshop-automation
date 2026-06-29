from selenium.webdriver.common.by import By
from pages.base_page import BasePage


class WishlistPage(BasePage):

    WISHLIST_URL = "https://demowebshop.tricentis.com/wishlist"

    wishlist_items = (By.CSS_SELECTOR, ".cart-item-row")
    product_info = (By.CSS_SELECTOR, ".product")

    def open_wishlist(self):
        self.open_url(self.WISHLIST_URL)

    def is_product_in_wishlist(self, product_name, manufacturer, color):
        items = self.driver.find_elements(*self.wishlist_items)
        for item in items:
            description = item.find_element(*self.product_info).text.splitlines()
            name = description[0]
            mfr = description[1].split(": ")[1] if len(description) > 1 else ""
            clr = description[2].split(": ")[1] if len(description) > 2 else ""

            if (name == product_name
                    and mfr == manufacturer
                    and clr == color):
                return True
        return False
