from selenium.webdriver.common.by import By
from pages.base_page import BasePage


class LoginPage(BasePage):

    BASE_URL = "https://demowebshop.tricentis.com/"

    login_link = (By.CLASS_NAME, "ico-login")
    email_input = (By.ID, "Email")
    password_input = (By.ID, "Password")
    login_button = (By.CSS_SELECTOR, "input[value='Log in']")
    account_email = (By.CLASS_NAME, "account")

    def open_home(self):
        self.open_url(self.BASE_URL)

    def login(self, email, password):
        self.click(self.login_link)
        self.write(self.email_input, email)
        self.write(self.password_input, password)
        self.click(self.login_button)

    def is_logged(self):
        return self.wait.until(
            lambda driver: len(driver.find_elements(*self.account_email)) > 0
        )
