from flask import jsonify, request

from models.pedido_model import DomainError, PedidoModel


def listar_pedidos():
    return jsonify({"data": PedidoModel.list_all()})


def criar_pedido():
    payload = request.get_json(silent=True) or {}
    usuario_id = payload.get("usuario_id")
    itens = payload.get("itens")

    if not isinstance(usuario_id, int):
        raise DomainError("usuario_id deve ser inteiro")
    if not isinstance(itens, list):
        raise DomainError("itens deve ser uma lista")

    normalized_items = []
    for item in itens:
        produto_id = item.get("produto_id") if isinstance(item, dict) else None
        quantidade = item.get("quantidade") if isinstance(item, dict) else None
        if not isinstance(produto_id, int) or not isinstance(quantidade, int):
            raise DomainError("produto_id e quantidade devem ser inteiros")
        if quantidade <= 0:
            raise DomainError("quantidade deve ser positiva")
        normalized_items.append({"produto_id": produto_id, "quantidade": quantidade})

    pedido = PedidoModel.create(usuario_id, normalized_items)
    return jsonify({"data": pedido}), 201
