from flask import jsonify

from models.usuario_model import UsuarioModel


def listar_usuarios():
    return jsonify({"data": UsuarioModel.list_all()})
