import pytest
from utils.driver_factory import DriverFactory
from pages.login_page import LoginPage
from pages.product_page import ProductPage
from pages.shopping_cart_page import ShoppingCartPage


@pytest.fixture
def browser():
    """Browser sem login. Para testes que nao precisam de autenticacao."""
    driver = DriverFactory.create_driver()

    yield driver

    driver.quit()


@pytest.fixture
def logged_user(browser):
    """Browser com usuario logado."""
    login_page = LoginPage(browser)

    login_page.open_home()
    login_page.login(
        email="mnunes@teste.com",
        password="123456"
    )

    assert login_page.is_logged(), "Usuario nao realizou login"

    yield browser


@pytest.fixture
def cart_with_product(logged_user):
    """Carrinho com produto adicionado (login + produto no cart)."""
    cart_page = ShoppingCartPage(logged_user)
    cart_page.clear_cart()

    product_page = ProductPage(logged_user)
    product_page.open()
    product_page.add_to_cart()

    cart_page.open_cart()

    assert cart_page.has_product_in_cart(), \
        "Produto nao foi adicionado ao carrinho"

    yield logged_user
