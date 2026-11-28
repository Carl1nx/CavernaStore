# 📑 Documentação Técnica — CavernaStore

---

## 1. Visão Geral do Sistema

O **CavernaStore** é uma plataforma web de e-commerce e gestão especializada na venda de mangás. O sistema foi desenvolvido utilizando **Flask (Python)** no backend, **SQLAlchemy ORM** para persistência de dados relacional, **Flasgger (Swagger UI)** para documentação interativa da API e **Jinja2 + HTML5 + CSS3 + JavaScript (Dark Theme)** no frontend.

---

## 2. Arquitetura da Aplicação

O projeto utiliza uma estrutura modular organizada por pastas e responsabilidades, com `create_app()` em `Config/app.py`, injeção de diretórios no `sys.path` e caminhos explícitos para `templates/` e `static/` na raiz do projeto:

```text
CavernaStore/
├── API/
│   └── routes.py           # Blueprints (main_bp e api_bp), rotas e docstrings OpenAPI/Swagger
├── Config/
│   └── app.py              # Fábrica create_app(), ajuste de sys.path, extensões e blueprints
├── database/
│   └── models.py           # Modelos SQLAlchemy (Cliente, Produto, Pedido, ItemPedido)
├── db_config/
│   ├── popular_db.py       # Script para limpar e popular o banco com dados iniciais
│   └── gerar_capas.py      # Script para gerar capas locais em static/img/mangas/
├── swagger/
│   └── extensions.py       # Instâncias compartilhadas (db, swagger) e schemas OpenAPI
├── static/
│   ├── css/                # Folhas de estilo da interface
│   ├── js/                 # Scripts de interação e carrinho
│   └── img/mangas/         # Capas dos produtos geradas localmente (manga_<id>.jpg)
├── templates/
│   └── index.html          # Templates Jinja2 da aplicação web
├── config.py               # Configurações da aplicação e conexão de banco de dados
├── run.py                  # Ponto de entrada que carrega Config/app.py e inicia o servidor
└── .env                    # Variáveis de ambiente locais