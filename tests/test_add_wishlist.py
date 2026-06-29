from pages.phone_cover_page import PhoneCoverPage
from pages.wishlist_page import WishlistPage


class TestAddWishlist:
    """CT - Adicionar produto na wishlist."""

    def test_add_product_to_wishlist(self, logged_user):
        phone_cover_page = PhoneCoverPage(logged_user)
        phone_cover_page.open_phone_cover()
        phone_cover_page.select_manufacturer("Apple")
        phone_cover_page.select_color("Blue")
        phone_cover_page.add_to_wishlist()

        wishlist_page = WishlistPage(logged_user)
        wishlist_page.open_wishlist()

        assert wishlist_page.is_product_in_wishlist(
            "Phone Cover", "Apple", "Blue"
        ), "Produto nao foi adicionado na wishlist"
