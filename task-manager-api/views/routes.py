from flask import Blueprint, jsonify

from controllers.task_controller import complete_task, create_task, list_tasks


api = Blueprint("api", __name__)


@api.get("/health")
def health():
    return jsonify({"status": "ok", "service": "task-manager-api"})


api.get("/tasks")(list_tasks)
api.post("/tasks")(create_task)
api.patch("/tasks/<int:task_id>/complete")(complete_task)
