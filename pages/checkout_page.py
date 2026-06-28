import time
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import Select
from pages.base_page import BasePage


class CheckoutPage(BasePage):

    # Cart
    terms_checkbox = (By.ID, "termsofservice")
    checkout_button = (By.ID, "checkout")

    # Billing Address
    billing_address_select = (By.ID, "billing-address-select")
    billing_country = (By.ID, "BillingNewAddress_CountryId")
    billing_city = (By.ID, "BillingNewAddress_City")
    billing_address1 = (By.ID, "BillingNewAddress_Address1")
    billing_zip = (By.ID, "BillingNewAddress_ZipPostalCode")
    billing_phone = (By.ID, "BillingNewAddress_PhoneNumber")
    billing_continue = (By.CSS_SELECTOR, "input[onclick='Billing.save()']")

    # Shipping
    shipping_continue = (By.CSS_SELECTOR, "input[onclick='Shipping.save()']")

    # Shipping Method
    shipping_method_continue = (By.CSS_SELECTOR, "input[onclick='ShippingMethod.save()']")

    # Payment Method
    payment_method_continue = (By.CSS_SELECTOR, "input[onclick='PaymentMethod.save()']")

    # Payment Info
    payment_info_continue = (By.CSS_SELECTOR, "input[onclick='PaymentInfo.save()']")

    # Confirm Order
    confirm_order_button = (By.CSS_SELECTOR, "input[onclick='ConfirmOrder.save()']")

    # Order Completed
    order_completed_section = (By.CSS_SELECTOR, ".section.order-completed")

    def _wait_step_load(self):
        """Espera a transicao AJAX entre passos do checkout."""
        time.sleep(1)

    def accept_terms(self):
        self.click(self.terms_checkbox)

    def click_checkout(self):
        self.click(self.checkout_button)

    def _has_saved_address(self):
        """Verifica se ja existe um endereco salvo no billing."""
        elements = self.driver.find_elements(*self.billing_address_select)
        return len(elements) > 0 and elements[0].is_displayed()

    def fill_billing_address(self, country="Brazil", city="Recife",
                             address="Rua Teste 123", zipcode="50000000",
                             phone="81999999999"):
        """Preenche os campos obrigatorios do billing address."""
        country_element = self.wait.until(
            EC.presence_of_element_located(self.billing_country)
        )
        Select(country_element).select_by_visible_text(country)

        time.sleep(0.5)

        self.write(self.billing_city, city)
        self.write(self.billing_address1, address)
        self.write(self.billing_zip, zipcode)
        self.write(self.billing_phone, phone)

    def continue_billing(self):
        self._wait_step_load()

        if not self._has_saved_address():
            self.fill_billing_address()

        self.click(self.billing_continue)

    def continue_shipping(self):
        self._wait_step_load()
        self.click(self.shipping_continue)

    def continue_shipping_method(self):
        self._wait_step_load()
        self.click(self.shipping_method_continue)

    def continue_payment_method(self):
        self._wait_step_load()
        self.click(self.payment_method_continue)

    def continue_payment_info(self):
        self._wait_step_load()
        self.click(self.payment_info_continue)

    def confirm_order(self):
        self._wait_step_load()
        self.click(self.confirm_order_button)

    def is_order_completed(self):
        return self.is_visible(self.order_completed_section)

    def complete_checkout(self):
        """Executa todo o fluxo de checkout de uma vez."""
        self.accept_terms()
        self.click_checkout()
        self.continue_billing()
        self.continue_shipping()
        self.continue_shipping_method()
        self.continue_payment_method()
        self.continue_payment_info()
        self.confirm_order()
