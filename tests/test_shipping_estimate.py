from pages.shopping_cart_page import ShoppingCartPage


class TestShippingEstimate:

    def test_estimate_shipping(self, cart_with_product):
        cart_page = ShoppingCartPage(cart_with_product)

        cart_page.select_country("Brazil")
        cart_page.fill_zip_code("50000000")
        cart_page.estimate_shipping()

        assert cart_page.has_shipping_options(), \
            "Opcoes de frete nao foram exibidas"
