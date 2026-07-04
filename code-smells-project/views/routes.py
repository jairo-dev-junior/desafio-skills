from flask import Blueprint, jsonify

from controllers.pedido_controller import criar_pedido, listar_pedidos
from controllers.produto_controller import listar_produtos
from controllers.usuario_controller import listar_usuarios


api = Blueprint("api", __name__)


@api.get("/health")
def health():
    return jsonify({"status": "ok", "service": "code-smells-project"})


api.get("/produtos")(listar_produtos)
api.get("/usuarios")(listar_usuarios)
api.get("/pedidos")(listar_pedidos)
api.post("/pedidos")(criar_pedido)
