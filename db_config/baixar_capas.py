import os
import sys
import requests

BASE_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
if BASE_DIR not in sys.path:
    sys.path.insert(0, BASE_DIR)

from Config import create_app
from swagger import extensions
from database import models

PASTA_CAPAS = os.path.join(BASE_DIR, "static", "img", "mangas")
os.makedirs(PASTA_CAPAS, exist_ok=True)

app = create_app()

with app.app_context():
    produtos = models.Produto.query.all()
    print(f"A criar imagens de capa para {len(produtos)} produtos...")

    for p in produtos:
        nome_ficheiro = f"manga_{p.id}.jpg"
        caminho_completo = os.path.join(PASTA_CAPAS, nome_ficheiro)

        termo_url = p.nome.replace(" ", "+")
        url_placeholder = f"https://placehold.co/300x450/1e1e1e/FFF.jpg?text={termo_url}"

        try:
            resp = requests.get(url_placeholder, timeout=10)
            resp.raise_for_status()
            with open(caminho_completo, "wb") as handler:
                handler.write(resp.content)
            print(f"Capa gerada com sucesso para: {p.nome}")
        except Exception as e:
            print(f"Erro ao criar capa para {p.nome}: {e}")

    print("Processo concluído com sucesso!")