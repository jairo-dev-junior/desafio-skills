from flask import jsonify, request

from models.task_model import TaskModel
from services.task_validation_service import validate_create_payload


def list_tasks():
    return jsonify({"data": TaskModel.list_all()})


def create_task():
    payload = request.get_json(silent=True) or {}
    task = TaskModel.create(validate_create_payload(payload))
    return jsonify({"data": task}), 201


def complete_task(task_id: int):
    task = TaskModel.mark_done(task_id)
    return jsonify({"data": task})
