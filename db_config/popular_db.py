import os
import sys

BASE_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
if BASE_DIR not in sys.path:
    sys.path.insert(0, BASE_DIR)

from Config import create_app
from swagger import db
from database import Cliente, Produto, Pedido, ItemPedido
from datetime import date, timedelta
from decimal import Decimal
import random

app = create_app()

with app.app_context():
    db.create_all()

    print("A limpar dados antigos...")
    ItemPedido.query.delete()
    Pedido.query.delete()
    Produto.query.delete()
    Cliente.query.delete()
    db.session.commit()

    print("A gerar 30 clientes...")
    nomes = [
        "Carlos", "Ana", "Lucas", "Beatriz", "Gabriel", "Mariana", "Matheus", "Larissa", "João", "Fernanda",
        "Rafael", "Juliana", "Bruno", "Camila", "Thiago", "Amanda", "Diego", "Bruna", "Felipe", "Letícia",
        "Marcos", "Patrícia", "Rodrigo", "Vanessa", "Gustavo", "Tatiane", "Daniel", "Carolina", "Renato", "Bianca"
    ]

    cidades = ["Brasília", "Taguatinga", "Ceilândia", "Samambaia", "Águas Claras", "Planaltina", "Gama", "Guará"]

    clientes = []
    for i, nome in enumerate(nomes):
        c = Cliente(nome=f"{nome} Silva {i+1}", cidade=random.choice(cidades))
        db.session.add(c)
        clientes.append(c)
    db.session.commit()

    print("A gerar 30 produtos (Mangás)...")
    titulos_mangas = [
        "Berserk", "One Piece", "Naruto", "Jujutsu Kaisen", "Demon Slayer", "Bleach", "Hunter x Hunter",
        "Chainsaw Man", "Attack on Titan", "Tokyo Revengers", "My Hero Academia", "Death Note", "Fullmetal Alchemist",
        "Dragon Ball", "Black Clover", "Vinland Saga", "Vagabond", "Spy x Family", "Blue Lock", "Dr. Stone",
        "Tokyo Ghoul", "Mob Psycho 100", "Fire Force", "Soul Eater", "Haikyuu", "Promised Neverland", "Gantz",
        "Blame!", "Goodnight Punpun", "Slam Dunk"
    ]

    produtos = []
    for i, titulo in enumerate(titulos_mangas):
        p = Produto(
            nome=f"{titulo} Vol. {random.randint(1, 5)}",
            preco=Decimal(str(round(random.uniform(25.0, 55.0), 2))),
            estoque=random.randint(10, 50)
        )
        db.session.add(p)
        produtos.append(p)
    db.session.commit()

    print("A gerar mais de 100 pedidos e itens...")
    data_inicio = date(2025, 1, 1)

    for _ in range(50):
        cliente_aleatorio = random.choice(clientes)
        dias_aleatorios = random.randint(0, 300)
        data_pedido = data_inicio + timedelta(days=dias_aleatorios)

        ped = Pedido(cliente_id=cliente_aleatorio.id, data=data_pedido)
        db.session.add(ped)
        db.session.commit()

        produtos_pedido = random.sample(produtos, k=random.randint(1, 4))
        for prod in produtos_pedido:
            item = ItemPedido(
                pedido_id=ped.id,
                produto_id=prod.id,
                quantidade=random.randint(1, 3)
            )
            db.session.add(item)

    db.session.commit()
    print("Sucesso! Banco populado com dezenas de clientes, produtos, pedidos e centenas de itens!")