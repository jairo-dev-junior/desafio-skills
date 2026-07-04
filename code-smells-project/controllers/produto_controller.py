from flask import jsonify

from models.produto_model import ProdutoModel


def listar_produtos():
    return jsonify({"data": ProdutoModel.list_all()})
