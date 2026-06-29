import time
from pages.notebooks_page import NotebooksPage
from pages.compare_products_page import CompareProductsPage


class TestClearCompareList:
    """CT - Verificar funcionalidade Clear List na pagina de Compare Products."""

    def test_clear_compare_list(self, browser):
        notebooks_page = NotebooksPage(browser)

        notebooks_page.open_url("https://demowebshop.tricentis.com/")
        notebooks_page.navigate_to_laptop()

        notebooks_page.click(notebooks_page.add_to_compare_button)
        time.sleep(2)

        notebooks_page.open_url("https://demowebshop.tricentis.com/compareproducts")

        compare_page = CompareProductsPage(browser)
        compare_page.click_clear_list()

        message = compare_page.get_no_items_message()

        assert message == "You have no items to compare.", \
            f"Mensagem esperada nao exibida. Obtido: {message}"
        assert not compare_page.is_clear_list_visible(), \
            "Botao Clear List ainda esta visivel"
