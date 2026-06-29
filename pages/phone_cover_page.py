from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import Select, WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from pages.base_page import BasePage


class PhoneCoverPage(BasePage):

    PHONE_COVER_URL = "https://demowebshop.tricentis.com/phone-cover"

    manufacturer_select = (By.ID, "product_attribute_80_2_37")
    color_select = (By.ID, "product_attribute_80_1_38")
    add_to_wishlist_button = (By.CSS_SELECTOR, "input[value='Add to wishlist']")
    success_notification = (By.CSS_SELECTOR, ".bar-notification.success")

    def open_phone_cover(self):
        self.open_url(self.PHONE_COVER_URL)

        self.wait.until(
            EC.presence_of_element_located(self.manufacturer_select)
        )

    def select_manufacturer(self, option):
        element = self.driver.find_element(*self.manufacturer_select)
        Select(element).select_by_visible_text(option)

    def select_color(self, option):
        element = self.driver.find_element(*self.color_select)
        Select(element).select_by_visible_text(option)

    def add_to_wishlist(self):
        self.click(self.add_to_wishlist_button)

        self.wait.until(
            EC.visibility_of_element_located(self.success_notification)
        )
