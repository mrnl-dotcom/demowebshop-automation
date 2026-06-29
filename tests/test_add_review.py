from pages.reviews_page import ReviewsPage


class TestAddReview:
    """CT - Adicionar review a um produto."""

    def test_add_product_review(self, logged_user):
        reviews_page = ReviewsPage(logged_user)
        reviews_page.open_reviews()

        assert reviews_page.is_on_reviews_page(), \
            "Nao esta na pagina de reviews"
        assert reviews_page.has_reviews_title(), \
            "Titulo da pagina de reviews nao encontrado"

        reviews_page.fill_review(
            title="Otimo produto",
            text="Produto atende muito bem as expectativas",
            rate="4"
        )

        assert reviews_page.is_review_added(
            "Otimo produto",
            "Produto atende muito bem as expectativas",
            "4"
        ), "Review nao foi adicionada"
