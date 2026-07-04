from database import get_db
from models.user_model import UserModel


VALID_PRIORITIES = {"low", "medium", "high"}
VALID_STATUSES = {"open", "done"}


class TaskError(Exception):
    status_code = 400


class TaskNotFoundError(TaskError):
    status_code = 404


class TaskModel:
    @staticmethod
    def list_all() -> list[dict]:
        rows = get_db().execute(
            """
            SELECT t.id, t.titulo, t.descricao, t.status, t.prioridade,
                   t.usuario_id, u.nome AS usuario_nome
            FROM tarefas t
            JOIN usuarios u ON u.id = t.usuario_id
            ORDER BY t.id
            """
        ).fetchall()
        return [dict(row) for row in rows]

    @staticmethod
    def create(payload: dict) -> dict:
        user = UserModel.find_by_id(payload["usuario_id"])
        if not user:
            raise TaskError("usuario nao encontrado")
        if payload["prioridade"] not in VALID_PRIORITIES:
            raise TaskError("prioridade invalida")

        db = get_db()
        cursor = db.execute(
            """
            INSERT INTO tarefas (titulo, descricao, status, prioridade, usuario_id)
            VALUES (?, ?, ?, ?, ?)
            """,
            (
                payload["titulo"],
                payload.get("descricao", ""),
                "open",
                payload["prioridade"],
                payload["usuario_id"],
            ),
        )
        db.commit()
        return TaskModel.find_by_id(cursor.lastrowid)

    @staticmethod
    def find_by_id(task_id: int) -> dict:
        row = get_db().execute(
            """
            SELECT id, titulo, descricao, status, prioridade, usuario_id
            FROM tarefas
            WHERE id = ?
            """,
            (task_id,),
        ).fetchone()
        if not row:
            raise TaskNotFoundError("tarefa nao encontrada")
        return dict(row)

    @staticmethod
    def mark_done(task_id: int) -> dict:
        TaskModel.find_by_id(task_id)
        db = get_db()
        db.execute(
            "UPDATE tarefas SET status = ? WHERE id = ?",
            ("done", task_id),
        )
        db.commit()
        return TaskModel.find_by_id(task_id)
