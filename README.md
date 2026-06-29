# 🧪 Automação de Testes - Demo Web Shop

Projeto de automação de testes web utilizando Selenium WebDriver com Python, aplicando o padrão Page Object Model (POM).

## 🚀 Tecnologias e Ferramentas

- **Linguagem:** Python 3.12
- **Framework de Testes:** Pytest
- **Automação Web:** Selenium WebDriver
- **Gerenciamento de Driver:** webdriver-manager

## 📁 Estrutura do Projeto

```
demowebshop_automation/
├── pages/                            # Page Objects
│   ├── base_page.py                  # Classe base com métodos reutilizáveis
│   ├── login_page.py                 # Página de login
│   ├── product_page.py              # Página de produto (laptop)
│   ├── shopping_cart_page.py        # Carrinho de compras
│   ├── checkout_page.py             # Página de checkout
│   ├── notebooks_page.py            # Navegação e PDP de notebooks
│   ├── cart_values_page.py          # Validações de valores no carrinho
│   ├── compare_products_page.py     # Página de comparação de produtos
│   ├── cellphones_page.py           # Navegação de celulares
│   ├── phone_cover_page.py          # Produto Phone Cover
│   ├── smartphone_page.py           # Produto Smartphone
│   ├── wishlist_page.py             # Página de wishlist
│   ├── reviews_page.py              # Página de reviews
│   └── addresses_page.py            # Página de endereços
├── tests/                            # Testes automatizados
│   ├── conftest.py                   # Fixtures (setup/teardown)
│   ├── test_remove_cart.py           # Remover produto do carrinho
│   ├── test_shipping_estimate.py    # Estimativa de frete
│   ├── test_checkout.py             # Checkout completo
│   ├── test_clear_compare_list.py   # Clear list na comparação
│   ├── test_price_consistency.py    # Consistência de preço PDP/Cart
│   ├── test_add_wishlist.py         # Adicionar produto na wishlist
│   ├── test_add_review.py           # Adicionar review
│   └── test_add_address.py          # Adicionar novo endereço
├── utils/
│   └── driver_factory.py            # Factory para criação do WebDriver
├── .gitignore
├── pytest.ini
├── requirements.txt
└── README.md
```

## 📋 Cenários de Teste Automatizados

| # | Cenário | Pré-condição | Validação |
|---|---------|--------------|-----------|
| CT01 | Remover produto do carrinho | Login + produto no carrinho | Carrinho fica vazio |
| CT02 | Estimativa de frete | Login + produto no carrinho | Opções de frete exibidas |
| CT03 | Checkout completo | Login + produto no carrinho | Pedido finalizado com sucesso |
| CT04 | Clear list (Compare Products) | Produto adicionado à comparação | Mensagem "no items" + botão some |
| CT05 | Preço PDP = Preço Carrinho | Produto adicionado ao cart | Valores iguais em todas as áreas |
| CT06 | Preço/quantidade (2x mesmo produto) | Produto adicionado 2x | Qtd=2, total=3180.00 |
| CT07 | Adicionar produto na wishlist | Login + navegação celulares | Produto aparece na wishlist |
| CT08 | Adicionar review | Login + navegação celulares | Review aparece na lista |
| CT09 | Adicionar novo endereço | Login | Endereço cadastrado com sucesso |

## ⚙️ Como Executar

### Pré-requisitos

- Python 3.11+
- Google Chrome instalado

### Instalação

```bash
# Clonar o repositório
git clone <url-do-repositorio>
cd demowebshop_automation

# Criar ambiente virtual
python3 -m venv venv
source venv/bin/activate  # Linux/Mac
# venv\Scripts\activate   # Windows

# Instalar dependências
pip install -r requirements.txt
```

### Executar os testes

```bash
# Executar todos os testes
pytest

# Executar um teste específico
pytest tests/test_checkout.py

# Executar com output detalhado
pytest -v -s
```

## 🏗️ Padrões e Boas Práticas

- **Page Object Model (POM):** Cada página é uma classe com elementos e ações.
- **Factory Pattern:** Criação do WebDriver centralizada.
- **Fixtures (Pytest):** Setup e teardown reutilizáveis.
- **Testes independentes:** Cada teste roda isolado, sem depender de outros.
- **Esperas explícitas:** WebDriverWait para lidar com carregamentos assíncronos.

## 🌐 Aplicação Testada

[Demo Web Shop](https://demowebshop.tricentis.com/) - Aplicação de e-commerce para prática de automação de testes.
