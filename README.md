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
├── pages/                        # Page Objects
│   ├── base_page.py              # Classe base com métodos reutilizáveis
│   ├── login_page.py             # Página de login
│   ├── product_page.py           # Página de produto
│   ├── shopping_cart_page.py     # Página do carrinho de compras
│   └── checkout_page.py          # Página de checkout
├── tests/                        # Testes automatizados
│   ├── conftest.py               # Fixtures do Pytest (setup/teardown)
│   ├── test_remove_cart.py       # CT01 - Remover produto do carrinho
│   ├── test_shipping_estimate.py # CT02 - Estimativa de frete
│   └── test_checkout.py          # CT03 - Checkout completo
├── utils/                        # Utilitários
│   └── driver_factory.py         # Factory para criação do WebDriver
├── .gitignore
├── pytest.ini                    # Configuração do Pytest
├── requirements.txt              # Dependências do projeto
└── README.md
```

## 📋 Cenários de Teste Automatizados

| # | Cenário | Pré-condição | Validação |
|---|---------|--------------|-----------|
| CT01 | Remover produto do carrinho | Usuário logado + produto no carrinho | Carrinho fica vazio após remoção |
| CT02 | Estimativa de frete | Usuário logado + produto no carrinho | Opções de frete são exibidas |
| CT03 | Checkout completo | Usuário logado + produto no carrinho | Pedido finalizado com sucesso |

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

- **Page Object Model (POM):** Cada página do site é representada por uma classe com seus elementos e ações.
- **Factory Pattern:** Criação do WebDriver centralizada em `DriverFactory`.
- **Fixtures (Pytest):** Setup e teardown dos testes com fixtures reutilizáveis.
- **Testes independentes:** Cada teste roda de forma isolada, sem depender de outros.
- **Esperas explícitas:** Uso de `WebDriverWait` para lidar com carregamentos assíncronos.

## 🌐 Aplicação Testada

[Demo Web Shop](https://demowebshop.tricentis.com/) - Aplicação de e-commerce para prática de automação de testes.
