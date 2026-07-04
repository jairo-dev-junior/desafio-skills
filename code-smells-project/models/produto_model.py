from database import get_db


class ProdutoModel:
    @staticmethod
    def list_all() -> list[dict]:
        rows = get_db().execute(
            "SELECT id, nome, preco, estoque FROM produtos ORDER BY id"
        ).fetchall()
        return [dict(row) for row in rows]

    @staticmethod
    def find_by_id(produto_id: int) -> dict | None:
        row = get_db().execute(
            "SELECT id, nome, preco, estoque FROM produtos WHERE id = ?",
            (produto_id,),
        ).fetchone()
        return dict(row) if row else None

    @staticmethod
    def decrement_stock(produto_id: int, quantidade: int) -> None:
        get_db().execute(
            "UPDATE produtos SET estoque = estoque - ? WHERE id = ?",
            (quantidade, produto_id),
        )
