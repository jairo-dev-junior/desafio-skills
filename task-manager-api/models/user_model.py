from database import get_db


class UserModel:
    @staticmethod
    def find_by_id(user_id: int) -> dict | None:
        row = get_db().execute(
            "SELECT id, nome, email FROM usuarios WHERE id = ?",
            (user_id,),
        ).fetchone()
        return dict(row) if row else None
