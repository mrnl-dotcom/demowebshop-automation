from selenium.webdriver.common.by import By
from pages.base_page import BasePage


class ReviewsPage(BasePage):

    REVIEWS_URL = "https://demowebshop.tricentis.com/productreviews/43"

    page_title = (By.CSS_SELECTOR, ".page-title")
    review_title_input = (By.ID, "AddProductReview_Title")
    review_text_input = (By.ID, "AddProductReview_ReviewText")
    submit_button = (By.CSS_SELECTOR, ".button-1.write-product-review-button")

    review_items = (By.CSS_SELECTOR, ".product-review-item")
    review_title_field = (By.CSS_SELECTOR, ".review-title")
    review_text_field = (By.CSS_SELECTOR, ".review-text")
    review_rating = (By.CSS_SELECTOR, ".rating")

    def open_reviews(self):
        self.open_url(self.REVIEWS_URL)

    def is_on_reviews_page(self):
        return "/productreviews/43" in self.get_current_url()

    def has_reviews_title(self):
        return "Product reviews for" in self.get_text(self.page_title)

    def fill_review(self, title, text, rate):
        self.write(self.review_title_input, title)
        self.write(self.review_text_input, text)

        rating_locator = (By.ID, f"addproductrating_{rate}")
        self.click(rating_locator)
        self.click(self.submit_button)

    def is_review_added(self, title, text, rate):
        expected_width = f"{int(rate) * 20}%"
        items = self.driver.find_elements(*self.review_items)

        for item in items:
            item_title = item.find_element(*self.review_title_field).text
            item_text = item.find_element(*self.review_text_field).text
            rating_div = item.find_element(*self.review_rating)
            style = rating_div.find_element(By.TAG_NAME, "div").get_attribute("style")
            width = style.split(" ")[1].replace(";", "")

            if (item_title == title
                    and item_text == text
                    and width == expected_width):
                return True
        return False
