from flask import jsonify

from models.task_model import TaskError


def register_error_handlers(app) -> None:
    @app.errorhandler(TaskError)
    def handle_task_error(error):
        return jsonify({"error": str(error)}), error.status_code

    @app.errorhandler(404)
    def handle_not_found(_error):
        return jsonify({"error": "recurso nao encontrado"}), 404

    @app.errorhandler(Exception)
    def handle_unexpected(_error):
        return jsonify({"error": "erro interno"}), 500
