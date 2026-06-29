from selenium.webdriver.common.by import By
from pages.base_page import BasePage


class SmartphonePage(BasePage):

    SMARTPHONE_URL = "https://demowebshop.tricentis.com/smartphone"

    review_links = (By.CSS_SELECTOR, '[href="/productreviews/43"]')

    def open_smartphone(self):
        self.open_url(self.SMARTPHONE_URL)

    def click_add_review(self):
        """Clica no link 'Add your review' (segundo link de reviews na pagina)."""
        links = self.driver.find_elements(*self.review_links)
        links[1].click()
