from flask import Blueprint, render_template, redirect, url_for, request, session, jsonify
from config import Config
from swagger.extensions import db
from database.models import Cliente, Produto, Pedido, ItemPedido

main_bp = Blueprint('main', __name__)
api_bp = Blueprint('api', __name__, url_prefix='/api')


# --- ROTAS WEB (HTML) ---

@main_bp.route(Config.ROUTE_HO)
def home():
    """
    Página inicial com vitrine de produtos
    ---
    tags:
      - Rotas Web (HTML)
    responses:
      200:
        description: Renderiza index.html com os produtos cadastrados
    """
    produtos = Produto.query.all()
    return render_template('index.html', produtos=produtos, Config=Config)


@main_bp.route(Config.ROUTE_PROD)
def produto():
    """
    Página de detalhes do produto
    ---
    tags:
      - Rotas Web (HTML)
    responses:
      200:
        description: Renderiza produto.html
    """
    return render_template('produto.html', Config=Config)


@main_bp.route(Config.ROUTE_CAR)
def carrinho():
    """
    Página do carrinho de compras
    ---
    tags:
      - Rotas Web (HTML)
    responses:
      200:
        description: Renderiza carrinho.html com os itens da sessão
    """
    produto_ids = session.get('carrinho', [])
    produtos_no_carrinho = Produto.query.filter(Produto.id.in_(produto_ids)).all() if produto_ids else []
    return render_template('carrinho.html', produtos=produtos_no_carrinho, Config=Config)


@main_bp.route('/adicionar-carrinho/<int:produto_id>', methods=['POST'])
def adicionar_carrinho(produto_id):
    """
    Adiciona produto à sessão e redireciona para o carrinho
    ---
    tags:
      - Rotas Web (HTML)
    parameters:
      - name: produto_id
        in: path
        type: integer
        required: true
        description: ID do produto
    responses:
      302:
        description: Redireciona para a rota do carrinho
    """
    if 'carrinho' not in session:
        session['carrinho'] = []
    session['carrinho'].append(produto_id)
    session.modified = True
    return redirect(url_for('main.carrinho'))


@main_bp.route(Config.ROUTE_ADMIN, methods=['GET', 'POST'])
def admin():
    """
    Painel administrativo e cadastro de produtos via formulário
    ---
    tags:
      - Rotas Web (HTML)
    parameters:
      - name: nome
        in: formData
        type: string
        required: false
        description: Nome do produto (enviado no POST)
      - name: preco
        in: formData
        type: number
        required: false
        description: Preço unitário (enviado no POST)
      - name: estoque
        in: formData
        type: integer
        required: false
        description: Quantidade em estoque (enviado no POST)
    responses:
      200:
        description: Renderiza admin.html com estatísticas e produtos
      302:
        description: Redireciona após salvar novo produto via POST
    """
    if request.method == 'POST':
        nome = request.form.get('nome')
        preco = request.form.get('preco')
        estoque = request.form.get('estoque')

        if nome and preco and estoque:
            try:
                novo_produto = Produto(nome=nome, preco=float(preco), estoque=int(estoque))
                db.session.add(novo_produto)
                db.session.commit()
            except Exception as e:
                print(f"Erro ao salvar no banco: {e}")
                db.session.rollback()

        return redirect(Config.ROUTE_ADMIN)

    try:
        total_usuarios = Cliente.query.count()
        produtos_cadastrados = Produto.query.order_by(Produto.id.asc()).all()
        total_stock = db.session.query(db.func.sum(Produto.estoque)).scalar() or 0
    except Exception as e:
        print(f"Aviso: Banco de dados indisponível ({e}). Usando dados temporários.")
        total_usuarios = 0
        produtos_cadastrados = []
        total_stock = 0

    stats = {
        "total_vendas": "R$ 0,00",
        "total_usuarios": total_usuarios,
        "produtos_em_stock": total_stock,
        "descontos_ativos": 0
    }

    return render_template('admin.html', stats=stats, produtos=produtos_cadastrados, Config=Config)


@main_bp.route('/admin/produto/deletar/<int:produto_id>', methods=['POST'])
def deletar_produto(produto_id):
    """
    Remove um produto do banco e retorna ao painel admin
    ---
    tags:
      - Rotas Web (HTML)
    parameters:
      - name: produto_id
        in: path
        type: integer
        required: true
        description: ID do produto a remover
    responses:
      302:
        description: Redireciona para o painel administrativo
      404:
        description: Produto não encontrado
    """
    produto_obj = Produto.query.get_or_404(produto_id)
    db.session.delete(produto_obj)
    db.session.commit()
    return redirect(Config.ROUTE_ADMIN)


@main_bp.route('/admin/relatorios')
def relatorios_clientes():
    """
    Página de relatórios de clientes, pedidos e compras
    ---
    tags:
      - Rotas Web (HTML)
    responses:
      200:
        description: Renderiza relatorios.html com os dados agregados
    """
    try:
        relatorio_clientes = db.session.query(
            Cliente.id,
            Cliente.nome,
            Cliente.cidade,
            db.func.count(db.distinct(Pedido.id)).label('total_pedidos'),
            db.func.coalesce(db.func.sum(ItemPedido.quantidade), 0).label('total_mangas'),
            db.func.coalesce(db.func.sum(ItemPedido.quantidade * Produto.preco), 0).label('total_gasto')
        ).outerjoin(Pedido, Cliente.id == Pedido.cliente_id)\
         .outerjoin(ItemPedido, Pedido.id == ItemPedido.pedido_id)\
         .outerjoin(Produto, ItemPedido.produto_id == Produto.id)\
         .group_by(Cliente.id, Cliente.nome, Cliente.cidade).all()

        detalhes_pedidos = db.session.query(
            Pedido.id.label('pedido_id'),
            Cliente.nome.label('cliente_nome'),
            Pedido.data,
            db.func.sum(ItemPedido.quantidade * Produto.preco).label('valor_pedido')
        ).join(Cliente, Pedido.cliente_id == Cliente.id)\
         .join(ItemPedido, Pedido.id == ItemPedido.pedido_id)\
         .join(Produto, ItemPedido.produto_id == Produto.id)\
         .group_by(Pedido.id, Cliente.nome, Pedido.data).all()

    except Exception as e:
        print(f"Erro ao gerar relatórios: {e}")
        relatorio_clientes = []
        detalhes_pedidos = []

    return render_template(
        'relatorios.html',
        relatorio_clientes=relatorio_clientes,
        detalhes_pedidos=detalhes_pedidos,
        Config=Config
    )


# --- ROTAS API (JSON + SWAGGER) ---

@api_bp.route('/produtos', methods=['GET'])
def api_listar_produtos():
    """
    Lista todos os produtos cadastrados
    ---
    tags:
      - API - Produtos
    responses:
      200:
        description: Lista de produtos
        schema:
          type: array
          items:
            $ref: '#/definitions/Produto'
    """
    produtos = Produto.query.all()
    return jsonify([
        {
            "id": p.id,
            "nome": p.nome,
            "preco": float(p.preco),
            "estoque": p.estoque
        }
        for p in produtos
    ]), 200


@api_bp.route('/produtos', methods=['POST'])
def api_criar_produto():
    """
    Cria um novo produto no banco de dados
    ---
    tags:
      - API - Produtos
    parameters:
      - name: body
        in: body
        required: true
        schema:
          $ref: '#/definitions/ProdutoInput'
    responses:
      201:
        description: Produto criado com sucesso
        schema:
          $ref: '#/definitions/Produto'
      400:
        description: Dados inválidos ou ausentes
      500:
        description: Erro ao salvar no banco
    """
    dados = request.get_json(silent=True) or {}
    nome = dados.get('nome')
    preco = dados.get('preco')
    estoque = dados.get('estoque')

    if not nome or preco is None or estoque is None:
        return jsonify({"erro": "Informe 'nome', 'preco' e 'estoque'."}), 400

    try:
        novo_produto = Produto(nome=str(nome), preco=float(preco), estoque=int(estoque))
        db.session.add(novo_produto)
        db.session.commit()
        return jsonify({
            "id": novo_produto.id,
            "nome": novo_produto.nome,
            "preco": float(novo_produto.preco),
            "estoque": novo_produto.estoque
        }), 201
    except Exception as e:
        db.session.rollback()
        return jsonify({"erro": f"Erro ao salvar no banco: {e}"}), 500


@api_bp.route('/produtos/<int:produto_id>', methods=['DELETE'])
def api_deletar_produto(produto_id):
    """
    Remove um produto pelo ID
    ---
    tags:
      - API - Produtos
    parameters:
      - name: produto_id
        in: path
        type: integer
        required: true
        description: ID do produto
    responses:
      200:
        description: Produto removido
      404:
        description: Produto não encontrado
    """
    produto_obj = Produto.query.get_or_404(produto_id)
    db.session.delete(produto_obj)
    db.session.commit()
    return jsonify({"mensagem": "Produto removido com sucesso", "id": produto_id}), 200


@api_bp.route('/carrinho', methods=['GET'])
def api_ver_carrinho():
    """
    Retorna os itens atuais do carrinho na sessão
    ---
    tags:
      - API - Carrinho
    responses:
      200:
        description: Itens no carrinho e total calculado
    """
    produto_ids = session.get('carrinho', [])
    produtos = Produto.query.filter(Produto.id.in_(produto_ids)).all() if produto_ids else []
    total = sum(float(p.preco) for p in produtos)
    return jsonify({
        "itens": [
            {"id": p.id, "nome": p.nome, "preco": float(p.preco)}
            for p in produtos
        ],
        "total": round(total, 2)
    }), 200


@api_bp.route('/carrinho/<int:produto_id>', methods=['POST'])
def api_adicionar_carrinho(produto_id):
    """
    Adiciona um produto ao carrinho na sessão
    ---
    tags:
      - API - Carrinho
    parameters:
      - name: produto_id
        in: path
        type: integer
        required: true
        description: ID do produto a adicionar
    responses:
      200:
        description: Produto adicionado ao carrinho
      404:
        description: Produto não encontrado
    """
    Produto.query.get_or_404(produto_id)
    if 'carrinho' not in session:
        session['carrinho'] = []
    session['carrinho'].append(produto_id)
    session.modified = True
    return jsonify({"mensagem": "Adicionado ao carrinho", "carrinho": session['carrinho']}), 200


@api_bp.route('/relatorios/clientes', methods=['GET'])
def api_relatorios_clientes():
    """
    Retorna o relatório de clientes, pedidos e gastos totais
    ---
    tags:
      - API - Relatórios
    responses:
      200:
        description: Resumo por cliente
        schema:
          type: array
          items:
            $ref: '#/definitions/RelatorioCliente'
    """
    try:
        linhas = db.session.query(
            Cliente.id,
            Cliente.nome,
            Cliente.cidade,
            db.func.count(db.distinct(Pedido.id)).label('total_pedidos'),
            db.func.coalesce(db.func.sum(ItemPedido.quantidade), 0).label('total_mangas'),
            db.func.coalesce(db.func.sum(ItemPedido.quantidade * Produto.preco), 0).label('total_gasto')
        ).outerjoin(Pedido, Cliente.id == Pedido.cliente_id)\
         .outerjoin(ItemPedido, Pedido.id == ItemPedido.pedido_id)\
         .outerjoin(Produto, ItemPedido.produto_id == Produto.id)\
         .group_by(Cliente.id, Cliente.nome, Cliente.cidade).all()

        return jsonify([
            {
                "id": r.id,
                "nome": r.nome,
                "cidade": r.cidade,
                "total_pedidos": r.total_pedidos,
                "total_mangas": int(r.total_mangas),
                "total_gasto": float(r.total_gasto)
            }
            for r in linhas
        ]), 200
    except Exception as e:
        return jsonify({"erro": f"Erro ao gerar relatórios: {e}"}), 500