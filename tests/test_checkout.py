from pages.checkout_page import CheckoutPage


class TestCheckout:

    def test_checkout_order(self, cart_with_product):
        checkout_page = CheckoutPage(cart_with_product)

        checkout_page.complete_checkout()

        assert checkout_page.is_order_completed(), \
            "Pedido nao foi finalizado com sucesso"
