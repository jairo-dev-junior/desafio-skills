from database import get_db


class UsuarioModel:
    @staticmethod
    def list_all() -> list[dict]:
        rows = get_db().execute(
            "SELECT id, nome, email FROM usuarios ORDER BY id"
        ).fetchall()
        return [dict(row) for row in rows]

    @staticmethod
    def find_by_id(usuario_id: int) -> dict | None:
        row = get_db().execute(
            "SELECT id, nome, email FROM usuarios WHERE id = ?",
            (usuario_id,),
        ).fetchone()
        return dict(row) if row else None
