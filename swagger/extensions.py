from flasgger import Swagger
from flask_sqlalchemy import SQLAlchemy
from flask_sqlalchemy import SQLAlchemy
from flasgger import Swagger

db = SQLAlchemy()
swagger = Swagger()

db = SQLAlchemy()

swagger_config = {
    "headers": [],
    "specs": [
        {
            "endpoint": "apispec_1",
            "route": "/apispec_1.json",
            "rule_filter": lambda rule: True,
            "model_filter": lambda tag: True,
        }
    ],
    "static_url_path": "/flasgger_static",
    "swagger_ui": True,
    "specs_route": "/apidocs/",
    "uiversion": 3,
}

swagger_template = {
    "swagger": "2.0",
    "info": {
        "title": "CavernaStore — Documentação de Rotas e API",
        "description": "Catálogo completo de endpoints JSON (`/api/*`) e rotas web da aplicação CavernaStore.",
        "version": "1.0.0",
    },
    "tags": [
        {"name": "API - Produtos", "description": "Endpoints JSON para listar, criar e remover produtos"},
        {"name": "API - Carrinho", "description": "Endpoints JSON para consultar e adicionar itens ao carrinho"},
        {"name": "API - Relatórios", "description": "Endpoints JSON com métricas de clientes e pedidos"},
        {"name": "Rotas Web (HTML)", "description": "Páginas renderizadas da loja e painel administrativo"},
    ],
    "definitions": {
        "ProdutoInput": {
            "type": "object",
            "required": ["nome", "preco", "estoque"],
            "properties": {
                "nome": {"type": "string", "example": "Mancer Shade MK2"},
                "preco": {"type": "number", "format": "float", "example": 199.90},
                "estoque": {"type": "integer", "example": 10},
            },
        },
        "Produto": {
            "type": "object",
            "properties": {
                "id": {"type": "integer", "example": 1},
                "nome": {"type": "string", "example": "Mancer Shade MK2"},
                "preco": {"type": "number", "format": "float", "example": 199.90},
                "estoque": {"type": "integer", "example": 10},
            },
        },
        "RelatorioCliente": {
            "type": "object",
            "properties": {
                "id": {"type": "integer", "example": 1},
                "nome": {"type": "string", "example": "Carlos"},
                "cidade": {"type": "string", "example": "Brasília"},
                "total_pedidos": {"type": "integer", "example": 3},
                "total_mangas": {"type": "integer", "example": 5},
                "total_gasto": {"type": "number", "format": "float", "example": 249.50},
            },
        },
    },
}

swagger = Swagger(config=swagger_config, template=swagger_template)