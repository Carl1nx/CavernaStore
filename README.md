Abaixo está o **README.md** completo e atualizado refletindo a nova estrutura modular da **CavernaStore**, os caminhos de execução ajustados (`Config/`, `API/`, `swagger/`, `database/` e `db_config/`) e o acesso à documentação interativa do Swagger UI.

```markdown
# CavernaStore

Aplicação web de e-commerce especializada em mangás e artigos geek, desenvolvida em Python com **Flask**, **Flask-SQLAlchemy** e documentação interativa via **Swagger UI (Flasgger)**.

---

## Arquitetura do Projeto

O projeto segue uma arquitetura modular dividida por responsabilidades, mantendo a raiz limpa e os módulos organizados em diretórios dedicados:

```text
CavernaStore/
├── API/
│   └── routes.py           # Blueprints (main_bp e api_bp) e docstrings OpenAPI/Swagger
├── Config/
│   └── app.py              # Application Factory (create_app), injeção de paths e static/templates
├── database/
│   └── models.py           # Modelos SQLAlchemy (Cliente, Produto, Pedido, ItemPedido)
├── db_config/
│   ├── popular_db.py       # Script para limpar e popular o banco com clientes, mangás e pedidos
│   └── gerar_capas.py      # Script gerador de imagens de capa em static/img/mangas/
├── swagger/
│   └── extensions.py       # Instâncias compartilhadas (db, swagger) e schemas OpenAPI
├── static/
│   ├── css/                # Folhas de estilo da loja
│   ├── js/                 # Scripts de interface e carrinho
│   └── img/mangas/         # Capas dos produtos geradas localmente
├── templates/
│   └── index.html          # Templates Jinja2 da aplicação web
├── config.py               # Configurações de ambiente, banco de dados e chaves
├── run.py                  # Ponto de entrada para iniciar o servidor Flask
├── requirements.txt        # Dependências do projeto
└── .env                    # Variáveis de ambiente locais

```

---

## Tecnologias Utilizadas

* **Back-end:** Python 3, Flask, Flask-SQLAlchemy, Python-Dotenv
* **Documentação da API:** Flasgger (Swagger UI / OpenAPI 2.0)
* **Banco de Dados:** SQLite / SQLAlchemy ORM
* **Front-end:** HTML5, CSS3, JavaScript, Jinja2
* **Utilitários:** Requests (geração automática de capas placeholder)

---

## Instalação e Configuração

### 1. Clonar o repositório e ativar o ambiente virtual

No Windows (PowerShell), dentro da pasta raiz `CavernaStore`:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1

```

### 2. Instalar as dependências

```powershell
pip install -r requirements.txt

```

### 3. Configurar variáveis de ambiente

Crie um arquivo `.env` na raiz do projeto (caso ainda não exista) com as configurações necessárias, como:

```env
SECRET_KEY=sua_chave_secreta_aqui
SQLALCHEMY_DATABASE_URI=sqlite:///cavernastore.db

```

---

## Preparando o Banco de Dados e Capas

Todos os scripts auxiliares em `db_config/` já ajustam o `sys.path` automaticamente para localizar `Config/app.py`, `swagger/extensions.py` e `database/models.py`.

### 1. Popular o banco de dados

Cria as tabelas e insere 30 clientes, 30 mangás e 50 pedidos com múltiplos itens:

```powershell
.\.venv\Scripts\python.exe .\db_config\popular_db.py

```

### 2. Gerar imagens de capa dos produtos

Baixa e salva as capas (`manga_<id>.jpg`) em `static/img/mangas/` para todos os produtos cadastrados no banco:

```powershell
.\.venv\Scripts\python.exe .\db_config\gerar_capas.py

```

---

## Executando a Aplicação

Inicie o servidor a partir da raiz do projeto:

```powershell
.\.venv\Scripts\python.exe .\run.py

```

* **Loja Web (Front-end):** `http://127.0.0.1:5000/`
* **Documentação Swagger UI:** `http://127.0.0.1:5000/apidocs/`

---

## Endpoints e Tags da API (Swagger)

A documentação interativa em `/apidocs/` organiza todas as rotas nas seguintes categorias:

| Tag | Descrição |
| --- | --- |
| **API - Produtos** | Listagem, consulta, criação, atualização e remoção de mangás no catálogo |
| **API - Carrinho** | Adição, atualização de quantidade, remoção e visualização de itens no carrinho |
| **API - Relatórios** | Consultas analíticas de pedidos e histórico de compras por cliente |
| **Rotas Web (HTML)** | Renderização das páginas da loja via templates Jinja2 |

```

Se você também quiser ajustar o bloco de descrição/metadados dentro de `swagger/extensions.py` (como título, versão e descrição exibidos no topo da página `/apidocs/`), me envie o conteúdo atual dele que eu atualizo junto.

```