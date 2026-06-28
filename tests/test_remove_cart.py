from pages.shopping_cart_page import ShoppingCartPage


class TestRemoveCart:

    def test_remove_product_from_cart(self, cart_with_product):
        cart_page = ShoppingCartPage(cart_with_product)

        cart_page.remove_all_products()

        assert cart_page.is_cart_empty(), \
            "Carrinho nao ficou vazio apos remover o produto"
