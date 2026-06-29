from selenium.common import NoSuchElementException
from selenium.webdriver.common.by import By
from pages.base_page import BasePage


class CompareProductsPage(BasePage):

    clear_list_button = (By.CSS_SELECTOR, ".clear-list")
    page_body = (By.CSS_SELECTOR, ".page-body")

    def click_clear_list(self):
        self.click(self.clear_list_button)

    def get_no_items_message(self):
        return self.get_text(self.page_body)

    def is_clear_list_visible(self):
        try:
            self.driver.find_element(*self.clear_list_button)
            return True
        except NoSuchElementException:
            return False
