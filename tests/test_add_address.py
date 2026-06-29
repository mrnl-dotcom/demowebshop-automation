from pages.addresses_page import AddressesPage


class TestAddAddress:
    """CT - Adicionar novo endereco na conta do usuario."""

    def test_add_new_address(self, logged_user):
        addresses_page = AddressesPage(logged_user)

        addresses_page.open_addresses()
        addresses_page.click_add_new()

        addresses_page.fill_address(
            first_name="Marta",
            last_name="Teste",
            email="mnunes@teste.com",
            country="Brazil",
            city="Recife",
            address="Rua Teste Automacao",
            zipcode="50000",
            phone="81999999999"
        )

        addresses_page.save_address()

        assert addresses_page.is_on_addresses_page(), \
            "Nao redirecionou para pagina de enderecos"
        assert addresses_page.is_address_added(
            "Rua Teste Automacao", "Recife", "50000", "Brazil"
        ), "Endereco nao foi cadastrado"
