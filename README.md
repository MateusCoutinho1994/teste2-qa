# teste2-qa
Este projeto contém automações web para o sistema **[BugBank](https://bugbank.netlify.app/)** utilizando **Playwright** em **Python**.  
O objetivo é demonstrar boas práticas em automação de testes.

## Estrutura do Projeto

teste2-qa/
├── pages/ # Page Objects (mapeamento das telas)
│ └── login_page.py
├── tests/ # Casos de teste com Pytest
│ └── test_login.py
├── conftest.py # Configurações e fixtures do Pytest
├── requirements.txt # Dependências do projeto
└── README.md # Documentação

---

## Pré-requisitos

- [Python 3.10+](https://www.python.org/downloads/) instalado e configurado no PATH  
- [Git](https://git-scm.com/downloads) instalado  
- [VS Code](https://code.visualstudio.com/) (opcional, mas recomendado)  

---

## Configuração do Ambiente

1. Clone o repositório:
   git clone https://github.com/seu-usuario/teste2-qa.git
   cd teste2-qa

2. Crie e ative um ambiente virtual:
    python -m venv venv
    .\venv\Scripts\activate   # Windows
    source venv/bin/activate  # Linux/Mac

3. Instale as dependências:
    pip install -r requirements.txt

4. Instale os navegadores do Playwright:
    playwright install

---

## Executando os Testes

1. Rodar todos os testes:

    pytest -s -v


2. Rodar um teste específico:

    pytest tests/test_login.py -s -v




