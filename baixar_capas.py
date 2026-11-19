import os
import requests
from app import app, db, Produto

PASTA_CAPAS = os.path.join('static', 'img', 'mangas')
os.makedirs(PASTA_CAPAS, exist_ok=True)

with app.app_context():
    produtos = Produto.query.all()
    print(f"A criar imagens de capa para {len(produtos)} produtos...")

    for produto in produtos:
        nome_ficheiro = f"manga_{produto.id}.jpg"
        caminho_completo = os.path.join(PASTA_CAPAS, nome_ficheiro)
        
        # Vamos usar um serviço de imagens placeholder estilizado com o nome do mangá
        # Isto garante 100% de sucesso sem erros de conexão do host remoto
        termo_url = produto.nome.replace(" ", "+")
        url_placeholder = f"https://placehold.co/300x450/1e1e1e/FFF.jpg?text={termo_url}"
        
        try:
            img_data = requests.get(url_placeholder, timeout=10).content
            with open(caminho_completo, 'wb') as handler:
                handler.write(img_data)
            print(f"Capa gerada com sucesso para: {produto.nome}")
        except Exception as e:
            print(f"Erro ao criar capa para {produto.nome}: {e}")

    print("Processo concluído com sucesso!")