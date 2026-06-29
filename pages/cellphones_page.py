from pages.base_page import BasePage


class CellphonesPage(BasePage):

    PHONE_COVER_URL = "https://demowebshop.tricentis.com/phone-cover"
    SMARTPHONE_URL = "https://demowebshop.tricentis.com/smartphone"

    def open_phone_cover(self):
        self.open_url(self.PHONE_COVER_URL)

    def open_smartphone(self):
        self.open_url(self.SMARTPHONE_URL)
