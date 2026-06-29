from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import Select
from pages.base_page import BasePage


class AddressesPage(BasePage):

    ADDRESSES_URL = "https://demowebshop.tricentis.com/customer/addresses"
    ADD_ADDRESS_URL = "https://demowebshop.tricentis.com/customer/addressadd"

    page_title = (By.CSS_SELECTOR, ".page-title")
    add_new_button = (By.CSS_SELECTOR, "input[value='Add new']")
    address_items = (By.CSS_SELECTOR, ".section.address-item")
    address_field = (By.CSS_SELECTOR, ".address1")
    city_zip_field = (By.CSS_SELECTOR, ".city-state-zip")
    country_field = (By.CSS_SELECTOR, ".country")

    # Formulario de novo endereco
    first_name_input = (By.ID, "Address_FirstName")
    last_name_input = (By.ID, "Address_LastName")
    email_input = (By.ID, "Address_Email")
    country_select = (By.ID, "Address_CountryId")
    city_input = (By.ID, "Address_City")
    address1_input = (By.ID, "Address_Address1")
    zip_input = (By.ID, "Address_ZipPostalCode")
    phone_input = (By.ID, "Address_PhoneNumber")
    save_button = (By.CSS_SELECTOR, ".button-1.save-address-button")

    def open_addresses(self):
        self.open_url(self.ADDRESSES_URL)

    def click_add_new(self):
        """Navega direto para a pagina de adicionar endereco."""
        self.open_url(self.ADD_ADDRESS_URL)

    def fill_address(self, first_name, last_name, email, country,
                     city, address, zipcode, phone):
        self.write(self.first_name_input, first_name)
        self.write(self.last_name_input, last_name)
        self.write(self.email_input, email)

        country_element = self.wait.until(
            lambda driver: driver.find_element(*self.country_select)
        )
        Select(country_element).select_by_visible_text(country)

        self.write(self.city_input, city)
        self.write(self.address1_input, address)
        self.write(self.zip_input, zipcode)
        self.write(self.phone_input, phone)

    def save_address(self):
        self.click(self.save_button)

    def is_on_addresses_page(self):
        return "/customer/addresses" in self.get_current_url()

    def is_address_added(self, address_value, city_value, zipcode_value, country_value):
        items = self.driver.find_elements(*self.address_items)
        for item in items:
            addr = item.find_element(*self.address_field).text
            city_zip = item.find_element(*self.city_zip_field).text
            country = item.find_element(*self.country_field).text

            city = city_zip.split(",")[0].strip()
            zipcode = city_zip.split(",")[1].strip() if "," in city_zip else ""

            if (addr == address_value
                    and city == city_value
                    and zipcode == zipcode_value
                    and country == country_value):
                return True
        return False
