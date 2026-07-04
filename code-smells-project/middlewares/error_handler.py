from flask import jsonify

from models.pedido_model import DomainError


def register_error_handlers(app) -> None:
    @app.errorhandler(DomainError)
    def handle_domain_error(error):
        return jsonify({"error": str(error)}), error.status_code

    @app.errorhandler(404)
    def handle_not_found(_error):
        return jsonify({"error": "recurso nao encontrado"}), 404

    @app.errorhandler(Exception)
    def handle_unexpected_error(_error):
        return jsonify({"error": "erro interno"}), 500
