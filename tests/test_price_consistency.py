import time
from pages.notebooks_page import NotebooksPage
from pages.cart_values_page import CartValuesPage


class TestPriceConsistency:
    """CT - Consistencia de preco entre PDP e Shopping Cart."""

    def test_price_pdp_equals_cart(self, browser):
        """Valida que o preco na PDP e o mesmo no carrinho."""
        notebooks_page = NotebooksPage(browser)

        notebooks_page.open_url("https://demowebshop.tricentis.com/")
        notebooks_page.navigate_to_laptop()

        preco_pdp = notebooks_page.get_product_price()
        notebooks_page.add_to_cart()
        notebooks_page.go_to_cart()

        cart_page = CartValuesPage(browser)
        preco_unitario = cart_page.get_unit_price()
        preco_subtotal = cart_page.get_subtotal()
        preco_total = cart_page.get_order_total()

        assert preco_pdp == preco_unitario, \
            f"PDP={preco_pdp} diferente do unitario={preco_unitario}"
        assert preco_unitario == preco_subtotal, \
            f"Unitario={preco_unitario} diferente do subtotal={preco_subtotal}"
        assert preco_subtotal == preco_total, \
            f"Subtotal={preco_subtotal} diferente do total={preco_total}"

    def test_price_quantity_double_add(self, browser):
        """Valida preco e quantidade ao adicionar o mesmo produto 2 vezes."""
        notebooks_page = NotebooksPage(browser)

        notebooks_page.open_url("https://demowebshop.tricentis.com/")
        notebooks_page.navigate_to_laptop()

        notebooks_page.add_to_cart()
        time.sleep(2)
        notebooks_page.add_to_cart()
        notebooks_page.go_to_cart()

        cart_page = CartValuesPage(browser)
        quantidade = cart_page.get_quantity()
        preco_unitario = cart_page.get_unit_price()
        preco_total = cart_page.get_order_total()

        assert quantidade == 2, \
            f"Quantidade esperada: 2, obtida: {quantidade}"
        assert preco_unitario == "1590.00", \
            f"Preco unitario esperado: 1590.00, obtido: {preco_unitario}"
        assert preco_total == "3180.00", \
            f"Preco total esperado: 3180.00, obtido: {preco_total}"
